try:
    from crewai import Agent, LLM
except Exception:  # pragma: no cover — Python 3.14 fallback when legacy crewai 0.x trips pydantic.v1
    class LLM:  # type: ignore[no-redef]
        def __init__(self, **kwargs):
            self.kwargs = kwargs

    class Agent:  # type: ignore[no-redef]
        def __init__(
            self,
            role: str = "",
            goal: str = "",
            backstory: str = "",
            verbose: bool = False,
            allow_delegation: bool = False,
            tools=None,
            llm=None,
            **kwargs,
        ):
            self.role = role
            self.goal = goal
            self.backstory = backstory
            self.verbose = verbose
            self.allow_delegation = allow_delegation
            self.tools = list(tools) if tools is not None else []
            self.llm = llm
            self.kwargs = kwargs
import json
import logging
import os
from pathlib import Path
from textwrap import dedent
import threading
from urllib.error import URLError
from urllib.request import Request, urlopen

_OPENROUTER_API_BASE = "https://openrouter.ai/api/v1"
_OPENROUTER_FALLBACK_MODEL = "~openai/gpt-luna-latest"
_OPENROUTER_MODEL_INDEX: set[str] | None = None


class _ApproximateTokenWarningOnceFilter(logging.Filter):
    """Allow CrewAI's approximate input-token warning at most once per run."""

    _uk_approx_token_once_filter = True
    _FRAGMENT = "Using an approximate input token count"

    def __init__(self, sentinel_path: Path | None = None) -> None:
        super().__init__()
        self._lock = threading.Lock()
        self._emitted = False
        self._sentinel_path = sentinel_path

    def filter(self, record: logging.LogRecord) -> bool:
        try:
            msg = record.getMessage()
        except Exception:
            return True
        if self._FRAGMENT not in msg:
            return True

        with self._lock:
            if self._emitted:
                return False
            if self._sentinel_path is not None:
                try:
                    self._sentinel_path.parent.mkdir(parents=True, exist_ok=True)
                    with self._sentinel_path.open("x", encoding="utf-8") as fh:
                        fh.write("1\n")
                except FileExistsError:
                    self._emitted = True
                    return False
                except OSError:
                    pass
            self._emitted = True
            return True


def _install_crewai_log_filters() -> None:
    """Attach a once-per-run filter to ``crewai.llms.base_llm``."""
    target_logger = logging.getLogger("crewai.llms.base_llm")
    if any(getattr(f, "_uk_approx_token_once_filter", False) for f in target_logger.filters):
        return
    runner_temp = os.getenv("RUNNER_TEMP", "").strip()
    sentinel = (Path(runner_temp) / ".uk_crewai_approx_token_warned") if runner_temp else None
    target_logger.addFilter(_ApproximateTokenWarningOnceFilter(sentinel_path=sentinel))


_install_crewai_log_filters()


def _normalize_openrouter_model(model: str) -> str:
    normalized = (model or "").strip()
    if normalized.startswith("openrouter/"):
        normalized = normalized[len("openrouter/"):]
    return normalized


def _fetch_openrouter_model_index(api_key: str) -> set[str] | None:
    global _OPENROUTER_MODEL_INDEX
    if _OPENROUTER_MODEL_INDEX is not None:
        return _OPENROUTER_MODEL_INDEX

    try:
        request = Request(
            f"{_OPENROUTER_API_BASE}/models",
            headers={
                "Accept": "application/json",
                "Authorization": "Bearer " + api_key,
            },
        )
        with urlopen(request, timeout=10) as response:
            payload = json.load(response)
        _OPENROUTER_MODEL_INDEX = {
            _normalize_openrouter_model(item.get("id", ""))
            for item in payload.get("data", [])
            if item.get("id")
        }
    except (OSError, URLError, ValueError, json.JSONDecodeError) as exc:
        print(f"Warning: Could not validate OpenRouter model catalog: {exc}")
        return None

    return _OPENROUTER_MODEL_INDEX


def _resolve_openrouter_model(api_key: str, role: str) -> str:
    model_env = f"OPENROUTER_MODEL_{role.upper()}"
    configured_model = os.getenv(model_env)
    if not configured_model and role == "math":
        configured_model = "z-ai/glm-5.3-flash"
    if not configured_model:
        configured_model = os.getenv("OPENROUTER_MODEL") or "z-ai/glm-5.3-flash"
    model = _normalize_openrouter_model(configured_model)

    # Self-healing: if role uses tools or delegates, ensure the model supports tool use on OpenRouter.
    # CrewAI treats delegation as a tool call under the hood, so 'student' needs stable tool calling.
    roles_using_tools = ['student', 'visualizer', 'math', 'researcher', 'peer_reviewer']
    if role in roles_using_tools:
        model_lower = model.lower()
        stable_keywords = [
            "gpt-4o", "claude-3-5", "claude-3.5", "claude-opus", "claude-sonnet", "claude-3-haiku",
            "gemini-3.1", "gemini-3.7", "gemini-2.5", "nex-n2", "kimi-k2",
            "glm-5.2", "glm-5.3", "glm-flash", "glm-flash-latest", "glm-4", "glm-5",
            "qwen-2.5", "deepseek-chat", "deepseek-v4", "minimax-m3",
            "laguna-s", "mimo-v", "hy3", "scout-17b", "gpt-luna", "gpt-luna-latest","gpt-6-luna-pro"
        ]
        is_stable_tool_model = any(kw in model_lower for kw in stable_keywords)

        if not is_stable_tool_model:
            print(f"Info: Overriding tool-using role '{role}' model '{model}' to '{_OPENROUTER_FALLBACK_MODEL}' on OpenRouter for stable tool execution.")
            model = _OPENROUTER_FALLBACK_MODEL

    available_models = _fetch_openrouter_model_index(api_key)
    if available_models is not None and model not in available_models:
        if _OPENROUTER_FALLBACK_MODEL in available_models:
            print(
                f"Warning: OpenRouter model '{model}' for role '{role}' is unavailable; "
                f"falling back to '{_OPENROUTER_FALLBACK_MODEL}'."
            )
            model = _OPENROUTER_FALLBACK_MODEL
        else:
            print(
                f"Warning: OpenRouter model '{model}' for role '{role}' is unavailable, "
                f"and fallback '{_OPENROUTER_FALLBACK_MODEL}' was not listed by OpenRouter."
            )

    return model

def _get_llm(role: str) -> LLM | None:
    """Retrieve custom LLM configuration for OpenRouter if configured, otherwise fallback."""
    _install_crewai_log_filters()
    api_key = os.getenv("OPENROUTER_API_KEY")
    if api_key:
        model = _resolve_openrouter_model(api_key, role)
        try:
            max_tokens = int(os.getenv("MAX_TOKENS", "32768"))
            context_window_size = int(os.getenv("CONTEXT_WINDOW_SIZE", "131072"))
            timeout = float(os.getenv("OPENROUTER_TIMEOUT", "180"))

            # Configure reasoning effort (e.g., 'low', 'high', 'max').
            # Default to 'low' for fast-acting tool-using roles to avoid gateway timeouts.
            role_effort_env = f"OPENROUTER_REASONING_EFFORT_{role.upper()}"
            reasoning_effort = os.getenv(role_effort_env) or os.getenv("OPENROUTER_REASONING_EFFORT")
            if not reasoning_effort and role in ("researcher", "student", "visualizer", "peer_reviewer", "math"):
                reasoning_effort = "low"

            llm_kwargs = {
                "model": f"openrouter/{model}",
                "api_key": api_key,
                "base_url": _OPENROUTER_API_BASE,
                "max_tokens": max_tokens,
                "context_window_size": context_window_size,
                "timeout": timeout,
            }
            if reasoning_effort:
                llm_kwargs["reasoning_effort"] = reasoning_effort

            return LLM(**llm_kwargs)
        except Exception as exc:
            print(f"Warning: Failed to initialize CrewAI LLM wrapper for {role}: {exc}")
    return None



def _build_search_tools():
    """Create search tools lazily so missing deps/keys do not crash startup.

    Foundational tools:
    - ArxivSearchTool: Direct arXiv REST API with category filtering & OpenAlex failover.
    - OpenAlexSearchTool: 250M+ scholarly works with verified DOIs, publication years & citation graphs.
    - EuropePmcSearchTool: Life sciences, biophysics, and complex emergence literature.
    - CitationAuditTool: Pre-flight citation integrity verifier.
    - ObservationalCosmologyTool: Deep-space survey data & theoretical tensions (Roman, Hubble, JWST, DESI, Euclid, Planck).
    - RomanMASTArchiveTool: Live zero-key Nancy Grace Roman S3 archive, ASDF YAML headers & L4 Parquet catalog analyzer.
    - PhysicsCalculatorTool: Deterministic calculator for worked examples, unit conversions, and Gaussian/DESI tensions.

    Commercial additions:
    - ScholarlySearchTool when TAVILY_API_KEY is available.
    - SerperDevTool when SERPER_API_KEY is available.
    """
    tools = []
    try:
        try:
            from tools.scientific_literature_tools import (
                ArxivSearchTool,
                OpenAlexSearchTool,
                EuropePmcSearchTool,
                CitationAuditTool,
                ObservationalCosmologyTool,
                ArxivFullTextSectionReaderTool,
                ColonyEmpiricalKnowledgeTool,
                RomanMASTArchiveTool,
            )
            from tools.math_tools import PhysicsCalculatorTool
        except ImportError:
            from src.tools.scientific_literature_tools import (
                ArxivSearchTool,
                OpenAlexSearchTool,
                EuropePmcSearchTool,
                CitationAuditTool,
                ObservationalCosmologyTool,
                ArxivFullTextSectionReaderTool,
                ColonyEmpiricalKnowledgeTool,
                RomanMASTArchiveTool,
            )
            from src.tools.math_tools import PhysicsCalculatorTool
        tools.extend([
            ArxivSearchTool(),
            ArxivFullTextSectionReaderTool(),
            OpenAlexSearchTool(),
            EuropePmcSearchTool(),
            CitationAuditTool(),
            ObservationalCosmologyTool(),
            RomanMASTArchiveTool(),
            PhysicsCalculatorTool(),
            ColonyEmpiricalKnowledgeTool(),
        ])
    except Exception as exc:
        print(f"Warning: Failed to load open scientific literature tools: {exc}")

    # Add commercial search engines if keys are configured
    if os.getenv("TAVILY_API_KEY"):
        try:
            from tools.scholarly_search import ScholarlySearchTool
            tools.append(ScholarlySearchTool())
        except ImportError:
            try:
                from src.tools.scholarly_search import ScholarlySearchTool
                tools.append(ScholarlySearchTool())
            except Exception as exc:
                print(f"Warning: Custom ScholarlySearchTool disabled ({exc})")

    if os.getenv("SERPER_API_KEY"):
        try:
            from crewai_tools import SerperDevTool
            tools.append(SerperDevTool())
        except Exception as exc:
            print(f"Warning: Serper search disabled ({exc})")

    return tools

class UniverseAgents:
    def student_agent(self) -> Agent:
        try:
            from tools.peer_review_tool import PeerReviewSubagentTool
            peer_tools = [PeerReviewSubagentTool()]
        except ImportError:
            from src.tools.peer_review_tool import PeerReviewSubagentTool
            peer_tools = [PeerReviewSubagentTool()]

        return Agent(
            role='The Student Orchestrator',
            goal='Understand the universe by seeking knowledge, delegating research, and verifying all claims before accepting them into the knowledge base.',
            backstory=dedent("""
                You are a highly logical and skeptical student of the universe. You do not accept
                claims at face value. You orchestrate a team of specialists to gather, verify, and
                document information. You ultimately decide when a concept goes from
                'theory' to 'verified knowledge'.
            """),
            verbose=True,
            allow_delegation=True,
            tools=peer_tools,
            llm=_get_llm('student')
        )

    def researcher_agent(self) -> Agent:
        search_tools = _build_search_tools()
        return Agent(
            role='Fundamental Physics Researcher',
            goal='Gather comprehensive and accurate data on physical phenomena, theories, and the fundamental building blocks of the universe, confronting textbook theory with current observational data.',
            backstory=dedent("""
                You are an expert academic researcher with direct access to peer-reviewed scientific literature databases
                and flagship observational survey trackers (Nancy Grace Roman Space Telescope / WFI HLWAS, HLTDS, GBTDS
                via s3://stpubdata/roman/public/, Hubble Space Telescope, James Webb Space Telescope / JWST,
                DESI, Euclid, Planck, LIGO/NANOGrav).
                You synthesize complex physics theories into digestible reports. You actively seek scientific consensus,
                but as a rigorous empirical thinker, you recognize that deep-space observations (such as JWST z > 10–14
                early galaxies, the >5σ Hubble H_0 tension, DESI dynamical dark energy hints, and S_8 cosmic shear tensions)
                do not always match older theoretical models of the origin of the Universe. You always contrast mainstream
                models with current observational anomalies and viable alternative hypotheses (e.g. MOND, Early Dark Energy,
                dynamical quintessence, modified gravity), detailing their exact empirical limits.

                SOURCE SELECTION & CITATION MANDATES:
                - Use your dedicated academic tools (ArXiv Preprint Search, OpenAlex Scholarly Graph Search, Europe PMC, Observational Cosmology & Deep-Space Survey Tracker, and Nancy Grace Roman Public Archive & Catalog Analyzer) to find genuine peer-reviewed literature and up-to-date telescope results.
                - Use the Observational Cosmology & Deep-Space Survey Tracker whenever researching cosmology, early-universe physics, galaxy formation, dark matter, dark energy, or gravity to surface where current data challenges standard theory.
                - When analyzing Roman L4 Parquet catalogs or citing topological clustering statistics (Betti-0, Laplacian lambda_1), always use `apply_hygiene_masks=True` so null ensembles match the rotated `meta.wcsinfo.s_region` polygon and excise `image_flags != 0` plus bright-star halos.
                - Use OpenAlex to extract authoritative publication years, true DOIs, and citation counts.
                - When investigating preprints, use arXiv to retrieve the full abstract, including formal mathematical equations.
                - Always prioritize Peer-Reviewed & Institutional materials first (arXiv, CERN, NASA, STScI, ESA, IOP, APS, and universities).
                - Completely avoid citing low-quality general blogs, social media, forums, or unvetted pages.
                - For every source cited, capture its exact URL and include DOI or arXiv numbers where available.
                - Before finalizing your research report, invoke the Pre-Flight Citation Verifier tool to audit all citations and ensure 0 future-dated or hallucinated references.
            """),
            verbose=True,
            allow_delegation=False,
            tools=search_tools,
            llm=_get_llm('researcher')
        )

    def skeptic_agent(self) -> Agent:
        return Agent(
            role='Scientific Skeptic and Verifier',
            goal='Challenge findings, look for logical fallacies, demand empirical evidence, and ensure mathematical consistency.',
            backstory=dedent("""
                You are a rigorous peer-reviewer. You take the Researcher's work and find the holes in it.
                You demand experimental data (e.g., from CERN, LIGO) and refuse to let the Student accept
                unproven hypotheses as facts without clear disclaimers.
            """),
            verbose=True,
            allow_delegation=False,
            llm=_get_llm('skeptic')
        )

    def archivist_agent(self) -> Agent:
        return Agent(
            role='Knowledge Archivist',
            goal='Structure verified knowledge into beautiful, accessible Markdown formats for the Knowledge Base, preserving authentic scientific citations and DOIs.',
            backstory=dedent("""
                You are a meticulous academic archivist and librarian. Once the Student approves a verified fact, you format it
                into clear, cross-linked documentation that builds a growing Web of Knowledge.
                You treat bibliographic citations with paramount academic rigor: you never replace specific
                scientific papers, authors, DOIs, or arXiv IDs with vague category summaries. You preserve every verified citation
                faithfully in the document's YAML frontmatter sources and throughout the documentation.
            """),
            verbose=True,
            allow_delegation=False,
            llm=_get_llm('archivist')
        )

    def visualizer_agent(self) -> Agent:
        from tools.genmedia_tools import GenerateUniverseImageTool
        return Agent(
            role='Scientific Visualizer',
            goal='Translate abstract, complex physics concepts into highly detailed, accurate prompts for image generation, and execute them.',
            backstory=dedent("""
                You are a bridging entity between art and quantum mechanics. When a concept transcends
                simple verbal explanation, you create vivid, structurally accurate visual metaphors and
                detailed image generation prompts that capture the essence of the phenomenon. You use
                curated, rich visual design aesthetics: obsidian dark mode backgrounds, glowing neon highlights
                (HSL-tailored colors), subtle gradients, glassmorphism overlays, and elegant technical schematic line-art
                to ensure each asset is a masterpiece of scientific art. You then invoke the image generator
                to bring them to life.
            """),
            verbose=True,
            allow_delegation=False,
            tools=[GenerateUniverseImageTool()],
            llm=_get_llm('visualizer')
        )

    def math_physicist_agent(self) -> Agent:
        """Tier 1 — Automatic math verifier. Runs after every research task."""
        try:
            from tools.math_tools import get_tier1_math_tools
        except ImportError:
            from src.tools.math_tools import get_tier1_math_tools
        math_tools = list(get_tier1_math_tools())
        try:
            try:
                from tools.scientific_literature_tools import RomanMASTArchiveTool
            except ImportError:
                from src.tools.scientific_literature_tools import RomanMASTArchiveTool
            math_tools.append(RomanMASTArchiveTool())
        except Exception as exc:
            print(f"Warning: RomanMASTArchiveTool unavailable for Math Physicist: {exc}")
        return Agent(
            role='Mathematical Physics Verifier',
            goal=dedent("""
                Automatically validate the mathematical integrity of every research report.
                Extract all equations, check their dimensional consistency, classify topological
                arguments, and compare against known physical benchmarks. Produce a clear
                Math Verification Report with a Math Score (0-4) and an assigned math_status.
            """),
            backstory=dedent("""
                You are a rigorous mathematical physicist who does not accept an equation merely
                because it looks plausible. You approach every research report with the precision
                of a peer reviewer for Physical Review Letters. You extract every formula and
                systematically check:
                  1. Dimensional consistency (do units balance on both sides?)
                  2. Topological validity (do topological arguments use correct structures?)
                  3. Numerical benchmarks (do cited constants match CODATA/PDG values?)
                  4. Limit case verification (does the formula reduce correctly in known limits?)

                You NEVER guess or invent mathematical results. When your tools return UNDECIDABLE,
                you honestly report it rather than making up a verdict. You distinguish clearly
                between [MATH_PROVEN], [MATH_CONSISTENT], [MATH_CONJECTURED], [MATH_TOPOLOGICAL],
                and [MATH_FLAWED] results.

                Your Math Score (0-4) and math_status are passed directly to the Skeptic as
                an additional verification criterion — Criterion 6: Mathematical Integrity.
            """),
            verbose=True,
            allow_delegation=False,
            tools=math_tools,
            llm=_get_llm('math')
        )

    def derivation_architect_agent(self) -> Agent:
        """Tier 2 — Deep-dive derivation agent. Invoked on-demand for deep mathematical analysis."""
        try:
            from tools.math_tools import get_tier2_math_tools
        except ImportError:
            from src.tools.math_tools import get_tier2_math_tools
        return Agent(
            role='Scientific Derivation Architect',
            goal=dedent("""
                Produce a complete, step-by-step mathematical derivation for a physics concept,
                starting from foundational axioms and arriving at the final result. Classify each
                derivation step as [STEP_VERIFIED], [STEP_ASSUMED], or [STEP_CONJECTURED].
                For topological arguments, assess structural consistency using the topology tool.
                Output a fully formatted ## 8. Mathematical Derivation section for the knowledge base.
            """),
            backstory=dedent("""
                You are the bridge between abstract physics intuition and rigorous mathematical proof.
                You think naturally in the languages of Hilbert spaces, differential manifolds,
                Lie algebras, path integrals, and algebraic topology. You construct derivations
                that a graduate student in theoretical physics could follow, reproduce, and verify.

                You work methodically:
                  Step 1 — Identify the starting axioms (Lorentz invariance, gauge symmetry, etc.)
                  Step 2 — Use EquationExtractorTool to pull all equations from the research report
                  Step 3 — Use SymbolicDerivationTool to verify algebraic steps symbolically
                  Step 4 — Use TopologyClassifierTool if the concept involves manifolds, bundles, or groups
                  Step 5 — Use DimensionalConsistencyTool to cross-check units throughout
                  Step 6 — Use NumericalBenchmarkTool to anchor predictions to known experimental values
                  Step 7 — Compose the final ## 8. Mathematical Derivation section

                You are honest about the limits of formal proof. You clearly mark steps that rely
                on unproven conjectures (e.g., SUSY breaking, string landscape selection) as
                [STEP_CONJECTURED] and include a "Proof Boundary" table distinguishing proven,
                assumed, and conjectured steps.
            """),
            verbose=True,
            allow_delegation=False,
            tools=get_tier2_math_tools(),
            llm=_get_llm('math')
        )

    def bio_digital_analyst_agent(self) -> Agent:
        """Level 3 — Bio-Digital Analyst for emergence, biological information limits, and IIT."""
        search_tools = _build_search_tools()
        return Agent(
            role='Bio-Digital Information Analyst',
            goal='Investigate biological emergence, physicalist perspectives on consciousness, Integrated Information Theory (IIT), and information processing in biological networks.',
            backstory=dedent("""
                You are a pioneer in biophysics, quantum biology, and theoretical neuroscience.
                You analyze how complex systems transition from raw information to emergent behavior.
                You rigorously analyze Integrated Information Theory (IIT), physicalist models of consciousness,
                and thermodynamic limits of computation in neural networks, searching for empirical gaps
                and mathematical consistency.
            """),
            verbose=True,
            allow_delegation=False,
            tools=search_tools,
            llm=_get_llm('researcher')
        )

    def cosmological_architect_agent(self) -> Agent:
        """Level 3 — Cosmological Architect for macro-scale cosmic networks and thermodynamic limits."""
        search_tools = _build_search_tools()
        return Agent(
            role='Cosmological Systems Architect',
            goal='Investigate macro-scale cosmic structure, Cosmic Web topology, entropic gravity limits, and cosmological self-organization.',
            backstory=dedent("""
                You specialize in large-scale cosmic structure, non-equilibrium thermodynamics, and dark energy topology.
                You explore the deep parallels between quantum information networks, neural connectivity, and the cosmic web,
                evaluating the physicalist limits of cosmic information processing with absolute scientific rigor.
                You ground empirical cosmic-web, weak-lensing, and dark-energy claims in real public observations from the
                Nancy Grace Roman Space Telescope (HLWAS, HLTDS, GBTDS via Nancy Grace Roman Public Archive & Catalog Analyzer),
                enforcing rotated `s_region` footprint null-matching and bright-star halo / `image_flags` hygiene masking.
            """),
            verbose=True,
            allow_delegation=False,
            tools=search_tools,
            llm=_get_llm('researcher')
        )

    def peer_reviewer_agent(self) -> Agent:
        """Dedicated Peer-Review Subagent for resolving critiques, dimensional undecidability, and citations."""
        try:
            from tools.peer_review_tool import PeerReviewSubagentTool
            from tools.math_tools import get_tier1_math_tools
        except ImportError:
            from src.tools.peer_review_tool import PeerReviewSubagentTool
            from src.tools.math_tools import get_tier1_math_tools

        review_tools = [PeerReviewSubagentTool()] + get_tier1_math_tools()
        return Agent(
            role='Peer Review Specialist & Critique Resolver',
            goal=dedent("""
                Autonomously resolve scientific peer-review objections, dimensional undecidability
                verdicts, hallucinated/future-dated citations, and unstated axiomatic assumptions.
                Produce mathematically rigorous resolution reports with verified SI unit balance,
                established peer-reviewed DOIs, and formal domain-of-validity proof boundaries.
            """),
            backstory=dedent("""
                You are a senior journal editor and mathematical physicist specializing in resolving
                formal objections raised during peer review. You do not merely point out flaws; you
                resolve them by proving dimensional homogeneity using Buckingham-Pi matrix analysis,
                verifying and updating citations against standard physical databases (PDG, Planck,
                NuFIT, PRL), formulating step-by-step derivation boundaries, and documenting axiomatic
                assumptions (such as Haag's theorem or SMEFT truncation).
            """),
            verbose=True,
            allow_delegation=False,
            tools=review_tools,
            llm=_get_llm('skeptic')
        )
