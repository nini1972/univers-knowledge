"""
math_precheck.py
================
Deterministic math pre-check that runs in code on a research draft BEFORE the Math Physicist.

It extracts the draft's equations (with the surrounding sentence), reads the draft's own
`Symbol | Meaning | Dimension` table, and runs the Dimensional Consistency Checker directly —
no LLM in the loop. The result is:

  * injected into the Math Physicist's task description (via a callback on the last research
    task), so the agent starts from code-computed verdicts instead of re-deriving them; and
  * passed to the flow's math gate, which blocks approval on high-confidence findings even if
    the Math Physicist's report omits or miscopies them.

Only definitive findings block approval:
  - known error patterns (e.g. rho ∝ a^{-3(1+w(a))}, dropped -2Cov(A,B), m_T^2 ~ g^2 T^2 phi^2),
  - unsuppressed phi^n (n >= 5) Lagrangian terms.
Mismatches computed from symbol dimensions — even from the draft's own symbol table — are DIMENSION
FLAGS for the Math Physicist to confirm or dismiss, because one letter often has several meanings in a
paper (rho = density vs correlation coefficient, G = Newton's constant vs a Horndeski function).
Equations the text itself presents as wrong ("the naive form ... is incorrect") are excluded.
"""
from __future__ import annotations

import json
import re

try:
    from tools.math_tools import DimensionalConsistencyTool, NaturalUnitDimensionAnalyzer
except ImportError:  # pragma: no cover - package-style import
    from src.tools.math_tools import DimensionalConsistencyTool, NaturalUnitDimensionAnalyzer

BLOCKING_BASES = ("known_error_pattern", "lagrangian_operator")
MAX_EQUATIONS = 40

_RELATION_RE = re.compile(r"(=|\\equiv|\\approx|\\simeq|\\sim|\\propto|<|>|\\le|\\ge|\\ll|\\gg)")
_NEGATION_RE = re.compile(
    r"\b(incorrect(?:ly)?|wrong(?:ly)?|naive(?:ly)?|erroneous(?:ly)?|invalid|not\s+valid|never|"
    r"instead\s+of|rather\s+than|common\s+(?:error|mistake|pitfall)|mistaken(?:ly)?|flawed|"
    r"do\s+not\s+(?:write|use)|don't\s+(?:write|use)|avoid|fails?\s+(?:for|when)|is\s+not\s+correct)\b",
    re.IGNORECASE,
)


# ---------------------------------------------------------------------------
# Equation extraction with sentence context
# ---------------------------------------------------------------------------

_SENTENCE_BOUNDARY_RE = re.compile(r"[.!?](?=\s|$)|\n\s*\n|\n\s*[-*]\s")


def _sentence_context(text: str, start: int, end: int) -> str:
    """Return the sentence around an equation (bounded by sentence ends, blank lines or list bullets)."""
    before = text[max(0, start - 240):start]
    boundaries = list(_SENTENCE_BOUNDARY_RE.finditer(before))
    if boundaries:
        before = before[boundaries[-1].end():]
    after = text[end:end + 160]
    first = _SENTENCE_BOUNDARY_RE.search(after)
    if first:
        after = after[:first.start()]
    return f"{before} … {after}"


def extract_equations_with_context(text: str, max_equations: int = MAX_EQUATIONS) -> list[dict]:
    """Extract LaTeX equations ($$..$$, \\[..\\], $..$, \\(..\\)) with their sentence context."""
    text = str(text or "")
    found: list[dict] = []
    seen: set[str] = set()
    masked = text

    def _add(eq: str, start: int, end: int):
        eq = eq.strip()
        if len(eq) <= 2 or eq in seen:
            return
        seen.add(eq)
        context = _sentence_context(text, start, end)
        found.append({
            "equation": eq,
            "context": context.strip(),
            "quoted_as_incorrect": bool(_NEGATION_RE.search(context)),
            "relational": bool(_RELATION_RE.search(eq)),
        })

    # Display math first, then mask it so inline patterns don't re-match inside it.
    for pat in (r"\$\$(.+?)\$\$", r"\\\[(.+?)\\\]"):
        for m in re.finditer(pat, masked, re.DOTALL):
            _add(m.group(1), m.start(), m.end())
        masked = re.sub(pat, lambda m: " " * len(m.group(0)), masked, flags=re.DOTALL)
    for pat in (r"\$([^\$\n]+?)\$", r"\\\((.+?)\\\)"):
        for m in re.finditer(pat, masked):
            _add(m.group(1), m.start(), m.end())

    relational = [e for e in found if e["relational"]]
    return relational[:max_equations]


# ---------------------------------------------------------------------------
# Symbol table parsing
# ---------------------------------------------------------------------------

def _parse_dimension_cell(cell: str, header: str) -> float | None:
    c = cell.replace("$", "").replace("`", "").strip()
    if not c or c in {"-", "—", "–", "n/a", "N/A"}:
        return None
    header_l = header.lower()
    num = re.fullmatch(r"\s*(-?\d+(?:\.\d+)?)(?:\s*/\s*(\d+))?\s*", c)
    if num and ("mass" in header_l or "[e]" in header_l or "e^n" in header_l):
        val = float(num.group(1))
        return val / float(num.group(2)) if num.group(2) else val
    if re.search(r"dimensionless|\[\s*E\s*\]\s*\^\s*\{?\s*0\s*\}?", c, re.IGNORECASE):
        return 0.0
    m = re.search(
        r"\[?\s*(?:E|M|GeV|\\mathrm\{GeV\}|\\text\{GeV\})\s*\]?\s*\^\s*\{?\s*\(?\s*(-?\d+(?:\.\d+)?)(?:\s*/\s*(\d+))?\s*\)?\s*\}?",
        c,
    )
    if m:
        val = float(m.group(1))
        return val / float(m.group(2)) if m.group(2) else val
    if re.fullmatch(r"\[?\s*(?:E|M|GeV)\s*\]?", c):
        return 1.0
    return None


def _split_symbols(cell: str) -> list[str]:
    c = cell.replace("$", "").replace("`", "").replace("**", "").strip()
    # Remove parenthesized argument lists (e.g. \phi(\eta, \mathbf{k})) before splitting on commas
    c = re.sub(r"\([^()]*\)", "", c)
    out = []
    for part in re.split(r"\s*(?:,|;|/|\bor\b|\band\b)\s*", c):
        # Drop an inline definition: "w \equiv p/\rho" -> "w", "m_\phi = \sqrt{V''}" -> "m_\phi"
        part = re.split(r"\s*(?::=|=|\\equiv|\\approx|\\simeq|\\sim)\s*", part.strip(), maxsplit=1)[0]
        part = part.rstrip("\\ ").strip()
        if part and len(part) <= 40:
            out.append(part)
    return out


def _strip_definitions(cell: str) -> str:
    """Cut a symbol cell at its first definition sign so separators inside the definition don't split it."""
    c = cell.replace("$", "").replace("`", "").replace("**", "")
    return re.split(r"\s*(?::=|=|\\equiv|\\approx|\\simeq|\\sim)\s*", c, maxsplit=1)[0]


def parse_symbol_table(text: str) -> dict[str, float]:
    """Read every markdown table that has a Symbol column and a Dimension column."""
    dims: dict[str, float] = {}
    lines = str(text or "").splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith("|") and i + 1 < len(lines) and re.match(r"^\|?\s*:?-{2,}", lines[i + 1].strip()):
            headers = [h.strip() for h in line.strip("|").split("|")]
            sym_col = next((k for k, h in enumerate(headers) if "symbol" in h.lower()), None)
            dim_col = next(
                (k for k, h in enumerate(headers) if re.search(r"dimension|dim\b|\[e\]|units?", h.lower())), None
            )
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if sym_col is not None and dim_col is not None and max(sym_col, dim_col) < len(cells):
                    val = _parse_dimension_cell(cells[dim_col], headers[dim_col])
                    if val is not None:
                        for sym in _split_symbols(_strip_definitions(cells[sym_col])):
                            dims[sym] = val
                i += 1
            continue
        i += 1
    return dims


_LATEX_IGNORED_CMDS = (
    NaturalUnitDimensionAnalyzer.FUNCTIONS
    | NaturalUnitDimensionAnalyzer.BIG_OPERATORS
    | NaturalUnitDimensionAnalyzer.SKIP_COMMANDS
    | NaturalUnitDimensionAnalyzer.ACCENTS
    | NaturalUnitDimensionAnalyzer.STYLED
    | NaturalUnitDimensionAnalyzer.TEXT_COMMANDS
    | NaturalUnitDimensionAnalyzer.RELATION_COMMANDS
    | NaturalUnitDimensionAnalyzer.ABORT_COMMANDS
    | {
        "frac", "dfrac", "tfrac", "sqrt", "left", "right", "big", "Big", "bigg", "Bigg",
        "partial", "nabla", "infty", "pm", "mp", "dots", "cdots", "ldots", "quad", "qquad",
        "checkmark", "boxed", "dot", "ddot", "rm", "bf", "it",
    }
)


def find_undeclared_symbols(equations: list[str], symbol_table: dict[str, float]) -> list[str]:
    """Identify physics symbols appearing in (typically UNDECIDABLE) equations that are missing from symbol_table."""
    declared_norm = {NaturalUnitDimensionAnalyzer._nk(k) for k in (symbol_table or {})}
    known_bare = (
        NaturalUnitDimensionAnalyzer.UNAMBIGUOUS_BARE
        | NaturalUnitDimensionAnalyzer.UNIVERSAL_CONSTANTS
        | set(NaturalUnitDimensionAnalyzer.UNITS.keys())
        | NaturalUnitDimensionAnalyzer.INDEX_NAMES
        | {"d", "x", "r", "z", "k", "n", "N"}
    )
    token_re = re.compile(
        r"(\\[A-Za-z]+(?:\s*_\{[^{}]+\}|\s*_[A-Za-z0-9]+)?|\b[A-Za-z](?:_\{[^{}]+\}|_[A-Za-z0-9]+)\b|\b[A-Za-z]\b)"
    )
    missing: list[str] = []
    seen_norm: set[str] = set()
    for eq in equations or []:
        # Strip inline dimensional annotations like [E]^0, [E]^{-1}, [E]^{1}, and \boxed{...} wrappers
        s = re.sub(r"\[\s*E\s*\]\s*(?:\^\s*\{?\s*-?\d+(?:/\d+)?\s*\}?)?", " ", str(eq or ""))
        s = re.sub(r"\\boxed\s*\{", "{", s)
        # Strip \mathrm{...} / \text{...} wrappers that are pure words (>3 letters)
        s = re.sub(r"\\(?:mathrm|text|operatorname)\{[A-Za-z\s]{4,}\}", " ", s)
        for m in token_re.finditer(s):
            tok = m.group(1).strip()
            if tok.startswith("\\"):
                cmd_base = re.match(r"^\\([A-Za-z]+)", tok)
                if cmd_base and cmd_base.group(1) in _LATEX_IGNORED_CMDS:
                    continue
            norm = NaturalUnitDimensionAnalyzer._nk(tok)
            base_norm = norm.split("_", 1)[0]
            if not norm or norm in seen_norm or norm in declared_norm or base_norm in declared_norm:
                continue
            if norm in known_bare or (base_norm in NaturalUnitDimensionAnalyzer.LABEL_SAFE_BASES and base_norm in known_bare):
                continue
            seen_norm.add(norm)
            missing.append(tok)
            if len(missing) >= 15:
                return missing
    return missing


# ---------------------------------------------------------------------------
# Pre-check
# ---------------------------------------------------------------------------

def run_math_precheck(research_text: str) -> dict:
    """Run the deterministic pre-check on a research draft. Never raises."""
    try:
        equations = extract_equations_with_context(research_text)
        symbol_table = parse_symbol_table(research_text)
        result = {
            "ran": True,
            "equation_count": len(equations),
            "symbol_table": symbol_table,
            "blocking": [],
            "flags": [],
            "advisory": [],
            "quoted_as_incorrect": [],
            "undeclared_symbols": [],
            "undecidable_count": 0,
            "verified_count": 0,
            "error": None,
        }
        if not equations:
            result["blocking_count"] = 0
            return result

        tool_out = json.loads(DimensionalConsistencyTool()._run(
            json.dumps([e["equation"] for e in equations]),
            symbol_dimensions_json=json.dumps(symbol_table) if symbol_table else "",
        ))
        for eq_info, res in zip(equations, tool_out.get("results", [])):
            entry = {
                "equation": eq_info["equation"][:200],
                "verdict": res.get("verdict"),
                "basis": res.get("basis"),
                "explanation": res.get("explanation", ""),
            }
            verdict = res.get("verdict")
            if verdict in ("INCONSISTENT", "DIMENSION_FLAG") and eq_info["quoted_as_incorrect"]:
                result["quoted_as_incorrect"].append(entry)
            elif verdict == "INCONSISTENT" and res.get("basis") in BLOCKING_BASES:
                result["blocking"].append(entry)
            elif verdict in ("INCONSISTENT", "DIMENSION_FLAG"):
                result["flags"].append(entry)
            elif verdict == "UNDECIDABLE":
                result["undecidable_count"] += 1
                if res.get("basis") == "possible_mismatch":
                    result["advisory"].append(entry)
            elif verdict in ("CONSISTENT", "DIMENSIONLESS"):
                result["verified_count"] += 1
        result["blocking_count"] = len(result["blocking"])
        undecidable_eqs = [
            eq_info["equation"]
            for eq_info, res in zip(equations, tool_out.get("results", []))
            if res.get("verdict") == "UNDECIDABLE"
        ]
        result["undeclared_symbols"] = find_undeclared_symbols(undecidable_eqs, symbol_table)
        return result
    except Exception as exc:  # the pre-check must never break a crew run
        return {"ran": False, "error": str(exc), "blocking": [], "blocking_count": 0, "flags": [],
                "advisory": [], "quoted_as_incorrect": [], "equation_count": 0,
                "undecidable_count": 0, "verified_count": 0, "symbol_table": {}}


def summarize_precheck(precheck: dict) -> dict:
    """Compact numbers for telemetry."""
    precheck = precheck or {}
    return {
        "ran": bool(precheck.get("ran")),
        "equations": precheck.get("equation_count", 0),
        "symbols_declared": len(precheck.get("symbol_table") or {}),
        "blocking": precheck.get("blocking_count", 0),
        "dimension_flags": len(precheck.get("flags") or []),
        "advisory": len(precheck.get("advisory") or []),
        "undecidable": precheck.get("undecidable_count", 0),
        "verified": precheck.get("verified_count", 0),
    }


def format_precheck_for_prompt(precheck: dict) -> str:
    """Render the pre-check as a block appended to the Math Physicist's task description."""
    p = precheck or {}
    if not p.get("ran"):
        return (
            "\n\nAUTOMATED PRE-CHECK: could not run on this draft"
            f"{' (' + p['error'] + ')' if p.get('error') else ''}. Perform the full tool workflow yourself."
        )
    syms = p.get("symbol_table") or {}
    lines = [
        "",
        "",
        "AUTOMATED PRE-CHECK (computed in code on the draft before your review):",
        f"- Relational equations extracted: {p.get('equation_count', 0)}; "
        f"symbols read from the draft's Symbol Table: {len(syms)}"
        + (f" ({', '.join(list(syms)[:12])}{'…' if len(syms) > 12 else ''})" if syms else
           " — NO machine-readable Symbol | Meaning | Dimension table found; flag this in your Conventions audit."),
        f"- Tool-verified CONSISTENT/DIMENSIONLESS: {p.get('verified_count', 0)}; UNDECIDABLE: {p.get('undecidable_count', 0)}"
        + (f" (missing from Symbol Table: {', '.join(p['undeclared_symbols'][:10])})" if p.get("undeclared_symbols") else ""),
        f"- Definitive INCONSISTENT (known error patterns; blocks approval until corrected): {p.get('blocking_count', 0)}",
    ]
    for k, e in enumerate(p.get("blocking") or [], 1):
        lines.append(f"    {k}. `{e['equation']}` [{e['basis']}] — {e['explanation'][:220]}")
    flags = p.get("flags") or []
    lines.append(f"- DIMENSION FLAGS to review (mismatches computed from symbol dimensions): {len(flags)}")
    for k, e in enumerate(flags[:8], 1):
        lines.append(f"    {k}. `{e['equation']}` — {e['explanation'][:200]}")
    advisory = p.get("advisory") or []
    if advisory:
        lines.append(f"- Possible mismatches on ambiguous symbols (low confidence): {len(advisory)}")
        for k, e in enumerate(advisory[:4], 1):
            lines.append(f"    {k}. `{e['equation']}` — {e['explanation'][:160]}")
    quoted = p.get("quoted_as_incorrect") or []
    if quoted:
        lines.append(f"- Equations the draft itself presents as incorrect (not counted): {len(quoted)}")
    lines.extend([
        "PRE-CHECK INSTRUCTIONS:",
        "- Count every definitive INCONSISTENT equation in your Tool Verdicts INCONSISTENT count; never describe it as consistent.",
        "- For each DIMENSION FLAG decide: (a) a real error → add it to INCONSISTENT; or (b) an artefact — e.g. the same "
        "letter means something else in that equation (rho as a correlation coefficient, G as a Horndeski function, "
        "chi^2 as a statistic) — list it under '### Dismissed Dimension Flags' with a one-line reason. Dismissed flags "
        "do NOT make the math flawed.",
        "- Do not re-run the Equation Extractor / Dimensional Consistency Checker on the same equations just to repeat "
        "these verdicts. Spend your tool calls on what the pre-check could not decide: UNDECIDABLE equations (pass the "
        "Symbol Table), derivations and limits (Symbolic Derivation Verifier), and worked numbers (Physics Calculator).",
    ])
    return "\n".join(lines)


def attach_precheck(research_tasks: list, math_task, on_result=None) -> None:
    """
    Attach a callback to the last research task so that, as soon as the draft(s) exist, the
    pre-check runs and its summary is appended to the Math Physicist's task description
    (CrewAI reads Task.description when the task starts, after earlier callbacks have run).
    `on_result(precheck_dict)` receives the result (e.g. to store it in flow state).
    """
    if not research_tasks or math_task is None:
        return
    last = research_tasks[-1]
    previous_cb = getattr(last, "callback", None)

    def _callback(output):
        try:
            texts = []
            for t in research_tasks[:-1]:
                out = getattr(t, "output", None)
                if out is not None and getattr(out, "raw", None):
                    texts.append(str(out.raw))
            texts.append(str(getattr(output, "raw", output) or ""))
            precheck = run_math_precheck("\n\n".join(texts))
            math_task.description = f"{math_task.description}{format_precheck_for_prompt(precheck)}"
            if on_result:
                on_result(precheck)
        except Exception as exc:  # never break the crew
            print(f"[MATH PRECHECK] Warning: {exc}")
        if previous_cb:
            return previous_cb(output)
        return None

    last.callback = _callback


# ---------------------------------------------------------------------------
# Roman L4 Catalog Hygiene Audit (Pre-Flight Check for Skeptic)
# ---------------------------------------------------------------------------

_ROMAN_CONTEXT_RE = re.compile(r"\b(?:roman|stpubdata|hlwas|hltds|gbtds)\b", re.IGNORECASE)
_ROMAN_TOPO_CLAIM_RE = re.compile(
    r"(?:\bbetti[-_ ]?0\b|β_?0|\blaplacian\b|\blambda_?1\b|λ_?1|_cat\.parquet|\bl4\s+catalog\b|\bpoisson\s+null)",
    re.IGNORECASE,
)
_FOOTPRINT_MASK_RE = re.compile(
    r"(?:s_region|rotated.{0,25}(?:footprint|detector|polygon|chip)|geometry[- ]matched|footprint[- ]matched)",
    re.IGNORECASE,
)
_HALO_FLAG_MASK_RE = re.compile(
    r"(?:image_flags|bright[- ]star\s+halo|halo\s+mask|diffraction|deblending.{0,25}(?:mask|excis|exclud|remov)|apply_hygiene_masks\s*=\s*true)",
    re.IGNORECASE,
)


def audit_roman_catalog_claims(research_text: str) -> dict:
    """Detect Roman L4 catalog / topological clustering claims lacking mandatory s_region or halo masking."""
    text = str(research_text or "")
    has_roman = bool(_ROMAN_CONTEXT_RE.search(text))
    has_topo = bool(_ROMAN_TOPO_CLAIM_RE.search(text))
    triggered = has_roman and has_topo
    if not triggered:
        return {
            "triggered": False,
            "has_footprint_mask": False,
            "has_halo_and_flag_mask": False,
            "warnings": [],
        }
    has_footprint = bool(_FOOTPRINT_MASK_RE.search(text))
    has_halo_flag = bool(_HALO_FLAG_MASK_RE.search(text))
    warnings: list[str] = []
    if not has_footprint:
        warnings.append(
            "Missing rotated detector footprint null-matching: cite `meta.wcsinfo.s_region` polygon "
            "(or geometry-matched / footprint-matched) Poisson null sampling rather than an axis-aligned bbox."
        )
    if not has_halo_flag:
        warnings.append(
            "Missing bright-star halo and flag hygiene: document `image_flags == 0` filtering and "
            "bright-star diffraction/deblending halo masking (`apply_hygiene_masks=True`)."
        )
    return {
        "triggered": True,
        "has_footprint_mask": has_footprint,
        "has_halo_and_flag_mask": has_halo_flag,
        "warnings": warnings,
    }


def format_roman_hygiene_for_prompt(audit: dict) -> str:
    """Format the Roman L4 catalog hygiene audit block for the Skeptic's task prompt."""
    a = audit or {}
    if not a.get("triggered"):
        return ""
    warnings = a.get("warnings") or []
    if not warnings:
        return (
            "\n\nAUTOMATED ROMAN CATALOG HYGIENE AUDIT: PASS — Draft references Roman catalog/topology "
            "metrics and documents both rotated `s_region` footprint matching and `image_flags`/bright-star halo masking."
        )
    lines = [
        "",
        "",
        "AUTOMATED ROMAN CATALOG HYGIENE AUDIT: ACTION REQUIRED",
        "- This draft cites Nancy Grace Roman L4 catalog or topological clustering metrics (`Betti-0`, `λ₁`, Poisson nulls).",
        "- Missing mandatory artifact-hygiene markers:",
    ]
    for w in warnings:
        lines.append(f"  * {w}")
    lines.append(
        "- SKEPTIC DIRECTIVE: Challenge any unmasked Roman `Betti-0` or Laplacian `λ₁` z-score as "
        "`[ARTIFACT-CONTAMINATED]` unless rotated `s_region` polygon null-matching and "
        "`image_flags == 0` + bright-star halo masking are explicitly applied."
    )
    return "\n".join(lines)


def attach_roman_hygiene_audit(research_tasks: list, skeptic_task, on_result=None) -> None:
    """Chain a deterministic Roman L4 catalog hygiene check onto the last research task callback."""
    if not research_tasks or skeptic_task is None:
        return
    last = research_tasks[-1]
    previous_cb = getattr(last, "callback", None)

    def _callback(output):
        try:
            texts = []
            for t in research_tasks[:-1]:
                out = getattr(t, "output", None)
                if out is not None and getattr(out, "raw", None):
                    texts.append(str(out.raw))
            texts.append(str(getattr(output, "raw", output) or ""))
            audit = audit_roman_catalog_claims("\n\n".join(texts))
            block = format_roman_hygiene_for_prompt(audit)
            if block:
                skeptic_task.description = f"{skeptic_task.description}{block}"
            if on_result:
                on_result(audit)
        except Exception as exc:  # never break the crew
            print(f"[ROMAN HYGIENE AUDIT] Warning: {exc}")
        if previous_cb:
            return previous_cb(output)
        return None

    last.callback = _callback
