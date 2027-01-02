try:
    from crewai import Task
except Exception:  # pragma: no cover — Python 3.14 fallback when legacy crewai 0.x trips pydantic.v1
    class Task:  # type: ignore[no-redef]
        def __init__(
            self,
            description: str = "",
            expected_output: str = "",
            agent=None,
            context=None,
            async_execution: bool = False,
            callback=None,
            output=None,
            **kwargs,
        ):
            self.description = description
            self.expected_output = expected_output
            self.agent = agent
            self.context = context
            self.async_execution = async_execution
            self.callback = callback
            self.output = output
            self.kwargs = kwargs
from textwrap import dedent

try:
    from conventions import CANONICAL_CONVENTIONS_HEADER, get_conventions_prompt_block
except ImportError:
    from src.conventions import CANONICAL_CONVENTIONS_HEADER, get_conventions_prompt_block

class UniverseTasks:
    def determine_next_topic_task(self, agent, current_index):
        return Task(
            description=dedent(f"""
                Review the knowledge base summary of already covered concepts below:
                ---
                {current_index}
                ---
                Based on what is already known, identify ONE logical next concept in fundamental physics
                or cosmology that is currently missing and should form the foundation of our next learning step.
                Do NOT suggest a topic that is already explicitly listed in the summary.
                Your response must ONLY be the name of the concept, so it can be passed directly to the Researcher.
                For example: "Dark Matter" or "The Higgs Boson".
            """),
            expected_output="A single string containing the exact name of the next concept to research.",
            agent=agent
        )

    def determine_next_level2_topic_task(self, agent, current_index):
        return Task(
            description=dedent(f"""
                Review the knowledge base summary of already covered concepts below, including all Level 1 and Level 2 entries:
                ---
                {current_index}
                ---
                Choose the NEXT Level 2 debate topic that builds on existing Level 1 foundations and is not already in the summary.
                Select exactly two competing theories/frameworks that should be compared in a rigorous debate.
                Return ONLY valid JSON with these keys:
                {{
                  "theory_a": "...",
                  "theory_b": "...",
                  "concept_name": "..."
                }}
                Constraints:
                - Do not reuse a concept already listed in the summary.
                - concept_name should be a concise debate title for the two selected theories.
            """),
            expected_output='A JSON object containing theory_a, theory_b, and concept_name.',
            agent=agent
        )

    def determine_next_level3_topic_task(self, agent, current_index):
        return Task(
            description=dedent(f"""
                Review the complete knowledge base summary across Level 1, Level 2, and Level 3:
                ---
                {current_index}
                ---
                Select the NEXT Level 3 research topic focusing on Emergence, Intelligence, and Cosmological Architecture.
                Target themes:
                - Integrated Information Theory (IIT) vs. Physicalist Emergence
                - The 'Hard Problem' of Consciousness from Physicalist Principles
                - Quantum Coherence and Information Limits in Biological Systems
                - Cosmic Web Topology and Macro-Scale Self-Organization
                - Thermodynamic Bounds of Neural and Cosmic Computation

                Return ONLY valid JSON with these keys:
                {{
                  "focus_area": "...",
                  "concept_name": "..."
                }}
                Constraints:
                - Do not suggest a concept that is already listed in the summary.
                - concept_name must be a clear, formal academic topic title.
            """),
            expected_output='A JSON object containing focus_area and concept_name.',
            agent=agent
        )

    def research_concept_task(self, agent, concept, async_execution=False, level: int = 1):
        conventions_block = get_conventions_prompt_block(level=level)
        return Task(
            description=dedent(f"""
                Research the following concept thoroughly: {concept}.
                You must gather information from at least 3 independent scientific sources.
                Synthesize the current understanding, proposed mechanisms, and any mathematical
                frameworks associated with this concept.

                SEARCH STRATEGY & SPECIFICITY INSTRUCTIONS:
                - Use your dedicated academic tools:
                  * ArXiv Preprint Search: to find preprints and read complete abstracts with formal mathematical formulas.
                  * OpenAlex Scholarly Graph Search: to find highly-cited peer-reviewed papers, authentic DOIs, and verified publication years.
                  * Observational Cosmology & Deep-Space Survey Tracker: to retrieve flagship telescope data (Nancy Grace Roman Space Telescope, Hubble/HST, JWST, DESI, Euclid, Planck, NANOGrav/LIGO) with quantitative central values, error bars, and covariance matrices.
                  * Nancy Grace Roman Public Archive & Catalog Analyzer: to query live zero-key Roman L2/L3/L4 metadata (s3://stpubdata/roman/public/, 53+ in-orbit commissioning programs across HLWAS, HLTDS, and GBTDS) and compute hygiene-masked L4 Parquet ellipticity, Betti-0, and k-NN Laplacian lambda_1 benchmarks. Whenever citing Roman catalog clustering or topology z-scores, ALWAYS use `apply_hygiene_masks=True` (rotated `meta.wcsinfo.s_region` polygon null-matching + `image_flags == 0` + bright-star halo masking).
                  * Physics Calculator & Tension Evaluator: to deterministically compute any worked numerical example, GeV^-1 to meter/second conversion, or Gaussian/DESI tension (sigma / delta_chi2) before writing the number into your draft.
                  * Europe PMC Literature Search: to cross-reference open-access peer-reviewed literature and biophysics.
                  * Colony & Agora Empirical Discovery Search: to cross-reference autonomous numerical simulations, CANON_VERIFIED scaling laws, and REFUTED hypotheses from World A (evolution_sandbox) and World B (synthetic-agora).
                - When searching, generate highly specific queries. Append terms like "review article", "recent advances", "experimental constraints", or "mathematical framework" (e.g., "{concept} experimental constraints" or "{concept} review article").
                - Run the Pre-Flight Citation Verifier tool on your draft to audit all citations, ensuring 0 future-dated years, 0 unresolvable DOIs, and 0 placeholder sources before submitting.

                CRITICAL REQUIREMENTS - Your research report MUST satisfy these 5 criteria:
                1. Cite at least 3 independent scientific/academic sources with clear references.
                2. Highlight skepticism, empirical gaps, limitations, and observational tensions (such as JWST high-redshift galaxy anomalies, the Hubble H_0 tension, or DESI dynamical dark energy where relevant), explicitly comparing the mainstream model with at least one alternative counter-hypothesis and describing current experimental bounds.
                3. Include mathematical grounding, equations, or LaTeX formulas (e.g. $E=mc^2$) explaining the underlying physics, structured with the required `### Conventions & Symbol Table`, `### Validity Domain & Claim Scope` (tagging claims as `[GENERAL]` or `[MODEL-DEPENDENT: ...]`), and `### Governing Equations & Observables` inside `## 3. Mathematical Framework`.
                4. Classify the status clearly as either [VERIFIED] or [THEORETICAL] with rigorous justification.
                5. Include a "Visual Grounding" section with a highly detailed, 1-paragraph visual description or image generation prompt for a schematic diagram representing the concept.
            """) + conventions_block,
            expected_output="A comprehensive research report detailing the concept, citing at least 3 scientific sources, including a Conventions & Symbol Table, [GENERAL] vs [MODEL-DEPENDENT] claim tags, observational tensions, alternative hypotheses, math formulas, status, limitations, and a visual description.",
            agent=agent,
            async_execution=async_execution
        )

    def targeted_micro_revision_task(self, agent, concept, original_draft, feedback_dict, level: int = 1):
        """Perform an in-place micro-revision on an existing research draft to fix specific defects without regenerating from scratch."""
        reason_code = feedback_dict.get("reason_code", "")
        rationale = feedback_dict.get("detailed_rationale", "")
        agent_needs = feedback_dict.get("agent_needs", {})
        follow_up = feedback_dict.get("follow_up_questions", [])
        conventions_block = get_conventions_prompt_block(level=level)

        needs_str = ""
        if isinstance(agent_needs, dict):
            researcher_needs = agent_needs.get("researcher_needs", [])
            math_needs = agent_needs.get("math_needs", [])
            if researcher_needs:
                needs_str += "\n- Researcher Specific Needs:\n  * " + "\n  * ".join(str(n) for n in researcher_needs)
            if math_needs:
                needs_str += "\n- Mathematical Specific Needs:\n  * " + "\n  * ".join(str(m) for m in math_needs)

        questions_str = "\n".join(f"- {q}" for q in follow_up) if follow_up else "None specified."

        return Task(
            description=dedent(f"""
                Perform an in-place TARGETED MICRO-REVISION for the concept: {concept}.

                You are provided with the existing research draft below:
                ---
                {original_draft}
                ---

                The Student Orchestrator and Verification Team reviewed this draft and identified specific localized defects:
                - Primary Defect Reason: {reason_code}
                - Scientific Rationale: {rationale}
                {needs_str}
                - Direct Questions to Resolve:
                {questions_str}

                MICRO-REVISION DIRECTIVES:
                1. DO NOT discard or regenerate the entire report from scratch. Preserve all verified sections, established citations, and overall structure.
                2. Target and correct ONLY the identified flaws:
                   - If mathematical, dimensional, or worked-arithmetic errors were identified, use the "Physics Calculator & Tension Evaluator" tool to recompute exact numerical values and conversions, correct the specific formulas in standard LaTeX ($...$ or $$...$$), and reconcile them with `### Conventions & Symbol Table`.
                   - If citations or empirical bounds were insufficient, insert authentic academic citations (using ArXiv/OpenAlex/Europe PMC) or clarify experimental bounds.
                   - If category errors or unjustified assumptions were flagged, refine the definitions, `[GENERAL]` vs `[MODEL-DEPENDENT: ...]` claim tags, and explicit proof boundaries.
                3. Return the COMPLETE revised draft incorporating these targeted corrections.
            """) + conventions_block,
            expected_output=f"The complete revised research report for {concept} with targeted corrections addressing all identified feedback.",
            agent=agent
        )

    def verify_research_task(self, agent, concept, context=None):
        return Task(
            description=dedent(f"""
                Review the research report on: {concept}.
                Apply the strict Verification Protocol to evaluate the findings.

                {CANONICAL_CONVENTIONS_HEADER}

                EPISTEMIC & CONVENTION AUDIT DIRECTIVES:
                - Verify that model-dependent predictions are explicitly tagged `[MODEL-DEPENDENT: ...]` with their required stability/kinetic/identification assumptions rather than asserted as `[GENERAL]` truths.
                - Check that the report's equations and units match the declared `### Conventions & Symbol Table` and the Math Physicist's verification report.
                - Where Roman (HLWAS/HLTDS/GBTDS), JWST, HST, DESI, Euclid, or Planck catalog clustering or persistent-homology `z`-scores are cited, verify rotated `s_region` footprint null-matching and `image_flags == 0` + bright-star halo masking before accepting the claim as cosmological rather than `[ARTIFACT-CONTAMINATED]`.

                You MUST fill out and include this exact markdown checklist and score at the end of your report:

                Verification Checklist:
                - [ ] Criterion 1: Source Consensus (at least 3 independent sources cited)
                - [ ] Criterion 2: Skepticism & Gaps (limitations/contradictions and `[GENERAL]` vs `[MODEL-DEPENDENT]` boundaries highlighted)
                - [ ] Criterion 3: Mathematical Grounding (concept is grounded in mathematical formulas or LaTeX equations with a consistent Symbol Table)
                - [ ] Criterion 4: Status Classification (clearly classified as [VERIFIED] or [THEORETICAL])
                - [ ] Criterion 5: Visual Grounding (detailed visual/image prompt description included)
                - [ ] Criterion 6: Mathematical Integrity (Math Physicist's Math Score is at least 3/4 OR math_status is [MATH_TOPOLOGICAL] or [MATH_CONJECTURED] with clear justification)

                Verification Score: X/6

                Replace [ ] with [x] for each criterion that is successfully met. Compute and output the final score (e.g., Score: 5/6 or 6/6).
                If the concept relies on unproven hypotheses, explicitly flag it as [THEORETICAL] and do not let the Student accept it as [VERIFIED].
                If the Math Physicist's report is not yet available in context, mark Criterion 6 as [ ] (unchecked) and note it as PENDING.
            """),
            expected_output="A comprehensive verification report concluding with the completed 6-point Verification Checklist and final Verification Score.",
            agent=agent,
            context=context
        )

    def math_verification_task(self, agent, concept, context=None):
        """Tier 1 â€” Automatic math verification task. Inserted after research, before skeptic."""
        return Task(
            description=dedent(f"""
                Perform a rigorous mathematical integrity check on the research report for: {concept}.

                {CANONICAL_CONVENTIONS_HEADER}

                You MUST execute the following steps in order using your tools:

                STEP 1 â€” Extract equations & audit Conventions/Symbol Table:
                Use the "Equation Extractor" tool by passing ONLY the mathematical equations and formula blocks ($$...$$ and $...$) from the research context (keep the input under 4,000 characters; do NOT copy-paste the entire narrative prose or bibliography). Also inspect whether the report includes `### Conventions & Symbol Table` and `### Validity Domain & Claim Scope` (flagging any missing or conflicting metric signature, Planck mass M_Pl vs m_Pl, or unit conventions).

                STEP 2 â€” Check dimensional consistency & symbolic derivations/limits:
                Pass the JSON output from Step 1 directly to the "Dimensional Consistency Checker" tool, and ALWAYS pass the report's Symbol Table as `symbol_dimensions_json` (e.g. {{"\\phi": 1, "V": 4, "\\lambda": 0, "n_B": 3, "T": 1}}) â€” ambiguous letters (p, P, k, s, n, R, G, V, T, H, \\lambda) only get a definitive verdict when declared. If the report includes a continuity/ODE integral (e.g. variable-w(a) dark energy density), a contrast variance expansion, or an asymptotic limit claim (e.g. a->0, a->1, k->0), verify it with the "Symbolic Derivation Verifier" tool (`derivation_steps` written as 'LHS = RHS', and/or `limits_json`). Pass only exact symbolic derivation steps to "Symbolic Derivation Verifier", and use "Physics Calculator & Tension Evaluator" (`verify_claim`) for rounded numerical checks.

                STEP 3 â€” Classify topological structures:
                Use the "Topology Classifier" tool with the concept name and a concise summary (under 1,500 characters) of the geometric, symmetry, and topological structures in the research context.

                STEP 4 â€” Validate numerical benchmarks & worked claims:
                Use the "Numerical Benchmark Validator" tool with the concept name and the equation JSON from Step 1. If the report includes a specific worked numerical calculation (e.g. a horizon/patch length in meters, a baryon yield n_B/s, or a sigma/delta_chi2 tension), verify it with the "Physics Calculator & Tension Evaluator" tool (`verify_claim`, `tension_sigma`, or `delta_chi2_w0wa`).

                STEP 5 â€” Compute the Math Score and assign math_status (GLOBAL COHERENCE RULE):
                - Global Coherence Rule: Your overall verdict MUST be the logical conjunction of your itemized equation checks. NEVER state in your summary that "all equations are dimensionally consistent" if you or a tool identified an itemized dimensional mismatch, missing covariance term, or erroneous integral (e.g., writing rho ~ a^(-3(1+w(a))) for variable w(a)). Report any `UNDECIDABLE` equations honestly as `UNDECIDABLE`.
                - Two levels of tool verdict: `INCONSISTENT` comes from known error patterns and is definitive. `DIMENSION_FLAG` is a mismatch computed from symbol dimensions and needs your judgment, because one letter often has several meanings in a paper (rho as energy density vs a correlation coefficient, G as Newton's constant vs a Horndeski function, chi as a field vs the chi^2 statistic). For each flag: if it is a real error, count it as INCONSISTENT; if it is an artefact of symbol reuse, dismiss it under `### Dismissed Dimension Flags` with a one-line reason. Dismissed flags do NOT make the math flawed â€” but you must not dismiss a flag whose symbols really carry the declared meaning.
                Award 1 point for each criterion met:
                  - Point 1: At least 1 equation was successfully extracted (Step 1)
                  - Point 2: All extracted equations are CONSISTENT or DIMENSIONLESS (Step 2) with coherent conventions (dismissed flags allowed), OR math is purely topological
                  - Point 3: Topological structures are VALID (Step 3), OR dimensional verification passed fully
                  - Point 4: At least 1 numerical benchmark MATCHES (Step 4), OR concept is theoretical with no experimental values

                Assign math_status based on results:
                  [MATH_PROVEN]      â€” Score 4/4, all steps verified
                  [MATH_CONSISTENT]  â€” Score 2-3/4, no INCONSISTENT verdicts (dismissed flags allowed)
                  [MATH_CONJECTURED] â€” Has unproven assumptions clearly flagged
                  [MATH_TOPOLOGICAL] â€” Primarily topological, structurally valid
                  [MATH_FLAWED]      â€” Any INCONSISTENT verdict (including confirmed flags) or broken mathematical derivation detected
                  [MATH_PENDING]     â€” No equations found at all

                STEP 6 â€” Write the Math Verification Report:
                Format your output EXACTLY as:

                ## Math Verification Report

                **Concept:** {concept}
                **Math Score:** X/4
                **Math Status:** [MATH_???]
                **Tool Verdicts:** INCONSISTENT=<n>; DISMISSED_FLAGS=<n>; UNDECIDABLE=<n>; STEP_INVALID=<n>; LIMIT_MISMATCH=<n>; CLAIM_MISMATCH=<n>
                (INCONSISTENT = definitive verdicts + flags you confirmed as real errors; use 0 when a tool was not run. This line is machine-read:
                any INCONSISTENT, STEP_INVALID or LIMIT_MISMATCH on the paper's equations blocks approval.)

                ### Conventions & Validity Audit
                (audit of metric signature, unit basis, Planck mass convention, symbol table, and `[GENERAL]` vs `[MODEL-DEPENDENT]` validity conditions)

                ### Equations Extracted
                (list equations found, or "None found")

                ### Dimensional Consistency
                (per-equation verdict from tool + natural-unit/SI check)

                ### Dismissed Dimension Flags
                (each dismissed DIMENSION_FLAG with a one-line reason, or "None")

                ### Topological Analysis
                (topology type and structural assessment, or "Not topological")

                ### Numerical Benchmarks
                (benchmark matches and values, or "Not applicable")

                ### Assessment
                (2-3 sentence narrative summary of mathematical integrity obeying the Global Coherence Rule)
            """),
            expected_output=dedent(f"""
                A Math Verification Report for {concept} with:
                - Math Score (X/4)
                - math_status ([MATH_PROVEN/CONSISTENT/CONJECTURED/TOPOLOGICAL/FLAWED/PENDING])
                - Conventions & Validity Audit
                - Dimensional consistency results per equation
                - Topological structure classification
                - Numerical benchmark comparison
            """),
            agent=agent,
            context=context
        )

    def derivation_deep_dive_task(self, agent, concept, research_text, context=None):
        """Tier 2 â€” On-demand deep-dive derivation task for the Derivation Architect."""
        return Task(
            description=dedent(f"""
                Produce a complete step-by-step mathematical derivation for: {concept}.

                You have access to the full research report text below:
                ---
                {research_text[:3000]}
                ---

                You MUST work through these steps with your tools:

                STEP 1: Extract all equations using "Equation Extractor" on the research text above.

                STEP 2: For each major equation, attempt symbolic verification using "Symbolic Derivation Verifier".
                Structure your derivation steps as a JSON list:
                ["axiom_or_equation_1", "intermediate_step_2", "result_3"]
                Pass this to the tool and record [STEP_VERIFIED], [STEP_ASSUMED], or [STEP_CONJECTURED] for each.

                STEP 3: If topological structures are present, run "Topology Classifier".

                STEP 4: Cross-check dimensional consistency with "Dimensional Consistency Checker".

                STEP 5: Anchor numerical predictions with "Numerical Benchmark Validator".

                STEP 6: Compose the final output using EXACTLY this format:

                ## 8. Mathematical Derivation

                ### Starting Axioms
                - [AXIOM] (list the fundamental principles this derivation starts from)

                ### Step-by-Step Derivation

                **Step 1** [STEP_VERIFIED/ASSUMED/CONJECTURED]: (description and equation)
                **Step 2** [STEP_VERIFIED/ASSUMED/CONJECTURED]: (description and equation)
                (continue for all steps...)

                ### Final Result
                (The key equation or conclusion with LaTeX formatting)

                ### Proof Boundary
                | Category | Count | Interpretation |
                |---|---|---|
                | Proven steps | N | Verified by sympy or known physics identity |
                | Assumed steps | N | Plausible but not fully verified symbolically |
                | Conjectured steps | N | Relies on unproven physical hypothesis |

                ### Mathematical Status
                **{concept}** receives: `[MATH_???]`

                (2-3 sentence explanation of why this status was assigned and what would be needed to upgrade it)
            """),
            expected_output=dedent(f"""
                A complete ## 8. Mathematical Derivation section for {concept} including:
                - Starting axioms
                - Step-by-step derivation with [STEP_VERIFIED/ASSUMED/CONJECTURED] labels
                - Final result in LaTeX
                - Proof Boundary table
                - Final math_status with justification
            """),
            agent=agent,
            context=context
        )


    def student_evaluation_task(self, agent, concept, context=None):
        return Task(
            description=dedent(f"""
                Assess the Researcher's report, the Math Physicist's verification, and the Skeptic's audit on: {concept}.
                Decide if this concept has passed the Verification Threshold.

                VERIFICATION THRESHOLD RULES:
                1. Check the Skeptic's Verification Score (out of 6). If the score is less than 4 out of 6 (4/6), you MUST reject the concept.
                2. Check the Math Physicist's report. If math_status is [MATH_FLAWED] or dimensional consistency fails, you MUST reject the concept.
                3. Epistemic Status & Caveat Synthesis Rule: Per protocol, unproven hypotheses with sound mathematical models and clear caveats MUST be approved as [THEORETICAL] or [CONJECTURED]. When the Skeptic's Verification Score is >= 4/6 AND the Math Physicist's math_status is [MATH_PROVEN] or [MATH_CONSISTENT] (Math Score >= 3/4), you SHOULD approve the concept and incorporate any localized prose corrections, sign-convention clarifications, or methodological caveats noted by the Skeptic or Math Physicist directly into summary_for_archivist. Do NOT reject solely because direct experimental confirmation is absent or because the Skeptic documented constructive caveats.

                STANDARD REASON CODES:
                - Approved:
                  * "empirically_verified": Grounded in direct experimental or observational confirmation (CERN, LIGO, Planck, etc.).
                  * "theoretically_sound_conjecture": Internally consistent, mathematically sound model approved with appropriate caveats.
                - Rejected:
                  * "insufficient_skeptic_score": Skeptic verification score is below 4/6.
                  * "mathematical_flaw_or_inconsistency": Dimensional failure, unit mismatch, or algebraic error identified by the Math Physicist.
                  * "ontological_category_error": Incompatible mathematical/physical domains unified without justification.
                  * "unfalsifiable_or_unmeasurable_scale": Effect sizes predicted are physically unmeasurable without a feasible experimental protocol.
                  * "insufficient_independent_sources": Fewer than 3 peer-reviewed/academic sources cited.
                  * "missing_empirical_anchoring": Mainstream/theoretical claims asserted as proven fact without experimental constraints.
                  * "logical_fallacy_or_speculation": Unfounded speculation or metaphysical assertions without physics grounding.

                Return ONLY valid JSON with this exact schema:
                {{
                  "status": "approved" | "rejected",
                  "reason_code": "one_of_the_standard_codes_above",
                  "epistemic_status": "[VERIFIED]" | "[THEORETICAL]" | "[CONJECTURED]",
                  "confidence_score": 0.85,
                  "summary_for_archivist": "non-empty summary when approved",
                  "detailed_rationale": "A 2-3 sentence explanation of your scientific judgment and reasons for this decision.",
                  "agent_needs": {{
                    "researcher_needs": ["Actionable guidance or literature needs for Researcher on retry"],
                    "math_needs": ["Mathematical clarifications, unit conventions, or proofs required"],
                    "human_advisor_needed": false,
                    "professor_question": "Optional concrete question for the Professor if human_advisor_needed is true"
                  }},
                  "follow_up_questions": ["question 1", "question 2"]
                }}
                Rules:
                - If approved: status must be "approved" and summary_for_archivist must be non-empty.
                - If rejected: status must be "rejected", agent_needs must specify what specialist agents need to fix, and follow_up_questions must contain at least one concrete question.
                - Set human_advisor_needed to true and provide professor_question if repeated fundamental contradictions require human operator guidance.
                - Do not include markdown code fences or extra commentary.
            """),
            expected_output="A strict JSON object containing status, reason_code, epistemic_status, confidence_score, summary_for_archivist, detailed_rationale, agent_needs, and follow_up_questions.",
            agent=agent,
            context=context
        )

    def student_level2_debate_evaluation_task(self, agent, concept, context=None):
        return Task(
            description=dedent(f"""
                Assess the comparative Level 2 debate report, math verification, and skeptic review on: {concept}.

                CRITICAL RULE: Check the Skeptic's Verification Score. If the score is less than 4 out of 5 (4/5) (or 4/6), you MUST reject the debate concept.

                Decision policy for Level 2 debates:
                - Approve when the report is rigorous, source-grounded, mathematically coherent, and transparent about uncertainty.
                - When the Skeptic's Verification Score meets the threshold (>= 4/5 or >= 4/6) AND the Math Physicist's math_status is [MATH_PROVEN] or [MATH_CONSISTENT] (Math Score >= 3/4), you SHOULD approve the debate and explicitly incorporate any localized sign-convention corrections, stability conditions, or parameter-range caveats into summary_for_archivist rather than rejecting the manuscript.
                - Assign epistemic_status based on evidence strength:
                  * Use [VERIFIED] when the comparative analysis is grounded in experimentally confirmed physics (e.g. observed parameters, confirmed predictions).
                  * Use [THEORETICAL] when both theories genuinely lack direct experimental confirmation or observational support.
                  * Most L2 debates compare well-established frameworks with empirical grounding â€” these should be [VERIFIED].
                - Reject ONLY for fundamental quality failures (Skeptic score < 4, Math Status [MATH_FLAWED], fewer than 3 independent sources, or missing core theoretical comparison).
                - "lack_of_experimental_confirmation" alone is NOT a valid rejection reason for Level 2 debates.

                STANDARD REASON CODES:
                - Approved: "comparative_consensus_reached", "theoretically_sound_conjecture"
                - Rejected: "insufficient_skeptic_score", "mathematical_flaw_or_inconsistency", "insufficient_independent_sources", "missing_critical_comparisons", "logical_fallacy_or_speculation"

                Return ONLY valid JSON with this exact schema:
                {{
                  "status": "approved" | "rejected",
                  "reason_code": "one_of_the_standard_codes_above",
                  "epistemic_status": "[VERIFIED]" | "[THEORETICAL]" | "[CONJECTURED]",
                  "confidence_score": 0.85,
                  "summary_for_archivist": "non-empty when approved",
                  "detailed_rationale": "A 2-3 sentence explanation of the comparative debate verdict and rationale.",
                  "agent_needs": {{
                    "researcher_needs": ["Missing comparison points or source requirements on retry"],
                    "math_needs": ["Mathematical derivations needed for comparison"],
                    "human_advisor_needed": false,
                    "professor_question": "Optional concrete question for the Professor if human_advisor_needed is true"
                  }},
                  "follow_up_questions": ["question 1", "question 2"]
                }}
                Rules:
                - If approved: status must be "approved" and summary_for_archivist must be non-empty.
                - If rejected: status must be "rejected" and follow_up_questions must contain at least one concrete question.
                - Do not include markdown code fences or extra commentary.
            """),
            expected_output="A strict JSON object containing status, reason_code, epistemic_status, confidence_score, summary_for_archivist, detailed_rationale, agent_needs, and follow_up_questions.",
            agent=agent,
            context=context
        )

    def student_level3_evaluation_task(self, agent, concept, context=None):
        return Task(
            description=dedent(f"""
                Assess the Level 3 Emergence & Intelligence research, math verification, and skeptic audit on: {concept}.

                CRITICAL RULE: Check the Skeptic's Verification Score (out of 6). If the score is less than 4 out of 6 (4/6), you MUST reject the concept.

                Decision policy for Level 3 Emergence & Consciousness:
                - Apply the 'Logical Skeptic' audit: filter out pure metaphysical speculation, requiring grounding in physicalist principles, information theory, or biophysics.
                - Recognize that the 'Hard Problem' of consciousness and IIT remain active frontiers; require clear demarcation between [VERIFIED] physical mechanisms vs [THEORETICAL] hypotheses.
                - When the Skeptic's Verification Score is >= 4/6 AND the Math Physicist's math_status is [MATH_PROVEN] or [MATH_CONSISTENT] (Math Score >= 3/4), you SHOULD approve the concept as [THEORETICAL] and synthesize any methodological limitations, causal-DAG assumptions, or proxy-measurement caveats noted by the Skeptic directly into summary_for_archivist rather than rejecting the manuscript.
                - Check for ontological category errors (e.g. conflating statistical information manifolds with physical spacetime metrics without signature matching).
                - Check for unfalsifiable effect scales (e.g. predictions of 10^-25 effects that lack any conceivable measurement protocol).
                - Reject ONLY for fundamental failures (Skeptic score < 4/6, Math Status [MATH_FLAWED], ontological category errors, or ungrounded metaphysical claims).

                STANDARD REASON CODES:
                - Approved: "physicalist_emergence_grounded", "theoretically_sound_conjecture"
                - Rejected: "insufficient_skeptic_score", "ontological_category_error", "unfalsifiable_or_unmeasurable_scale", "mathematical_flaw_or_inconsistency", "insufficient_independent_sources", "logical_fallacy_or_speculation"

                Return ONLY valid JSON with this exact schema:
                {{
                  "status": "approved" | "rejected",
                  "reason_code": "one_of_the_standard_codes_above",
                  "epistemic_status": "[VERIFIED]" | "[THEORETICAL]" | "[CONJECTURED]",
                  "confidence_score": 0.85,
                  "summary_for_archivist": "non-empty when approved",
                  "detailed_rationale": "A 2-3 sentence explanation of the Level 3 evaluation verdict and scientific reasoning.",
                  "agent_needs": {{
                    "researcher_needs": ["Clarifications or empirical limits needed for Researcher on retry"],
                    "math_needs": ["Dimensional, topological, or formal proofs required"],
                    "human_advisor_needed": false,
                    "professor_question": "Optional concrete question for the Professor if human_advisor_needed is true"
                  }},
                  "follow_up_questions": ["question 1", "question 2"]
                }}
                Rules:
                - If approved: status must be "approved" and summary_for_archivist must be non-empty.
                - If rejected: status must be "rejected" and follow_up_questions must contain at least one concrete question.
                - Do not include markdown code fences or extra commentary.
            """),
            expected_output="A strict JSON object containing status, reason_code, epistemic_status, confidence_score, summary_for_archivist, detailed_rationale, agent_needs, and follow_up_questions.",
            agent=agent,
            context=context
        )

    def debate_theories_task(self, agent, theory_a, theory_b, context=None):
        return Task(
            description=dedent(f"""
                Conduct a rigorous comparative debate between "{theory_a}" and "{theory_b}".

                {CANONICAL_CONVENTIONS_HEADER}

                Evaluate both theories based on:
                1. Mathematical consistency (unifying both theories under a single shared metric signature, unit basis, and Symbol Table, and referencing the Math Physicist's verification report).
                2. Alignment with existing empirical data (e.g., General Relativity, Quantum Mechanics, Roman HLWAS/HLTDS/GBTDS, Planck, DESI, JWST, HST, Euclid, LIGO/GW170817) with explicit quantitative observables (such as $c_s^2$, $w(a)$, $f\\sigma_8(z)$, or $S_8$), verifying `s_region` + bright-star halo masking whenever catalog clustering / persistent-homology `z`-scores are cited.
                3. Major flaws, stability conditions, or unprovable assumptions in each â€” explicitly distinguishing `[GENERAL]` results from `[MODEL-DEPENDENT: ...]` parameterizations.
                Highlight which theory (if either) has stronger current consensus.
                Assign status based on evidence: use [VERIFIED] if the analysis is grounded in experimentally confirmed physics, or [THEORETICAL] only if both theories genuinely lack any direct experimental support.

                You MUST include this exact markdown checklist and score at the end of your debate report:

                Verification Checklist:
                - [ ] Criterion 1: Multi-source Integration (at least 3 independent sources compared)
                - [ ] Criterion 2: Mathematical Consistency (rigorous comparative math review in LaTeX under shared conventions)
                - [ ] Criterion 3: Empirical Core (quantitative empirical data alignment and gaps scrutinized)
                - [ ] Criterion 4: Transparency & Gaps (`[GENERAL]` vs `[MODEL-DEPENDENT]` assumptions flagged)
                - [ ] Criterion 5: Comparative Consensus (clear statement of current consensus status)

                Verification Score: X/5

                Replace [ ] with [x] for each criterion that is successfully met. Compute and output the final score.
            """),
            expected_output="A structured debate report comparing both theories, concluding with the completed 5-point Verification Checklist and final Verification Score.",
            agent=agent,
            context=context
        )

    def generate_visual_concept_task(self, agent, concept):
        return Task(
            description=dedent(f"""
                Read the final verified summary for the concept: {concept}.
                Create a highly detailed, 1-paragraph image generation prompt that accurately
                visualizes the core physical mechanisms of this concept.

                VISUAL STYLING GUIDELINES:
                - Use a cinematic deep-space aesthetic with a premium dark mode obsidian backdrop.
                - Use vibrant, curated neon HSL highlights (e.g. quantum cyan, stellar ultraviolet, glowing nebular violet, and supernova orange).
                - Use technical schematic line-art, glassmorphism lenses, and geometric overlay patterns to give a premium, scientific look.
                - Avoid generic flat designs; make the scene feel immersive, layered, and multi-dimensional.
                - Create a vivid, structurally accurate visual metaphor representing the quantum/cosmological phenomenon.

                You MUST use the 'Generate Universe Image' tool to actually create the image.
                Pass your detailed prompt to the tool.

                If the tool returns a normal file path, your final output must be exactly:
                `![{concept}](<the path returned by the tool>)`

                If the tool returns a value that starts with `GENMEDIA_UNAVAILABLE:`, do NOT fabricate a file path.
                In that case, your final output must be exactly:
                `[VISUAL_PENDING: <the full tool message>]`
            """),
            expected_output="Either a markdown image tag with a real generated path, or a VISUAL_PENDING marker with a concrete unavailability reason.",
            agent=agent
        )

    def document_knowledge_task(self, agent, output_path, include_visual=True, approved_summary=None, math_status=None, math_score=None, math_report=None, research_report=None):
        from pathlib import Path
        repo_root = Path(__file__).resolve().parent.parent
        template_file = repo_root / "knowledge_base" / "templates" / "concept_template.md"
        template_content = ""

        target_level = 1
        if "level_3" in str(output_path):
            target_level = 3
        elif "level_2" in str(output_path):
            target_level = 2

        if template_file.exists():
            template_content = template_file.read_text(encoding="utf-8")
        else:
            template_content = dedent(f"""
                ---
                title: "{{Concept Name}}"
                level: {target_level}
                status: "[VERIFIED] or [THEORETICAL]"
                sources:
                  - "Author et al. (Year), 'Paper Title', https://doi.org/..."
                  - "Author et al. (Year), 'Paper Title', https://arxiv.org/abs/..."
                  - "Author et al. (Year), 'Paper Title', https://doi.org/..."
                ---

                # {{Concept Name}}

                ## 1. Overview
                ...
                ## 2. Detailed Explanation
                ...
                ## 3. Mathematical Framework
                ...
                ## 4. Skeptical Perspectives & Alternative Hypotheses
                ...
                ## 5. Verification & Skeptic's Notes
                ...
                ## 6. Visual Representation
                ...
                ## 7. Related Concepts
                ...
            """).strip()

        summary_source = "Take the final approved summary from the Student."
        if approved_summary:
            summary_source = dedent(f"""
                Use the following approved Student summary as the authoritative final content:
                ---
                {approved_summary}
                ---
            """).strip()

        visual_source = "and the generated image tag or [VISUAL_PENDING: ...] placeholder from the Visualizer"
        visual_insert = "and INSERT the Markdown image tag or the [VISUAL_PENDING: ...] placeholder generated by the Visualizer directly into section '## 5. Visual Representation' (or '## 6. Visual Representation' depending on the template layout) instead of using a fake or template URL."
        if not include_visual:
            visual_source = ""
            visual_insert = "If no image tag is available, section '## 5. Visual Representation' must contain either a text description of the visualization or the raw image placeholder."

        # Build explicit math field instructions from pre-parsed values
        if math_status and math_score is not None:
            math_yaml_instruction = dedent(f"""
                IMPORTANT â€” Math YAML fields are already known. Use these EXACT values verbatim:
                  math_status: "{math_status}"
                  math_score: "{math_score}/4"
                Do NOT change or omit these values.
            """).strip()
        else:
            math_yaml_instruction = dedent("""
                For math_status: extract it from the Math Physicist's Math Verification Report in context.
                Use [MATH_PENDING] if the report is not available.
                For math_score: extract the Math Score (e.g., "3/4") from the Math Physicist's report.
                Use "0/4" if not available.
            """).strip()

        # Build explicit math report instructions
        if math_report:
            math_report_instruction = dedent(f"""
                IMPORTANT â€” Use this exact Math Physicist's verification report verbatim for Section '## 9. Mathematical Integrity Report':
                ---
                {math_report}
                ---
            """).strip()
        else:
            math_report_instruction = dedent("""
                For section ## 9. Mathematical Integrity Report: copy the Math Physicist's full verification report from context.
                If no math report is available, write "[MATH_PENDING â€” will be populated by math_enrichment.py]".
            """).strip()

        # Build explicit citation preservation instructions
        if research_report:
            research_context = research_report[:12000]
            citation_instruction = dedent(f"""
                IMPORTANT â€” SOURCE CITATION PRESERVATION MANDATE:
                The specialist research report contains authentic scientific sources, papers, author names, DOIs, arXiv IDs, and publication years:
                ---
                {research_context}
                ---
                In the YAML frontmatter `sources:` list, you MUST extract and preserve the exact verified citations found in the research report above.
                - Each source line MUST be formatted as: `"Author(s) (Year), 'Title', DOI or arXiv URL"`
                  For example:
                  sources:
                    - "Eisenstein, D. J., et al. (2005), 'Detection of the Baryon Acoustic Peak in the Large-Scale Correlation Function of SDSS Luminous Red Galaxies', https://doi.org/10.1086/466512"
                    - "Planck Collaboration (2020), 'Planck 2018 results. VI. Cosmological parameters', https://doi.org/10.1051/0004-6361/201833910"
                    - "Author et al. (Year), 'Title', https://arxiv.org/abs/..."
                - Do NOT condense or generalize sources into generic descriptions like 'Empirical observations' or 'Cosmological models'.
                - Ensure all entries in `sources:` are enclosed in double quotes to prevent YAML formatting errors.
                - You must include at least 3 distinct verified sources.
            """).strip()
        else:
            citation_instruction = dedent("""
                IMPORTANT â€” SOURCE CITATION PRESERVATION MANDATE:
                In the YAML frontmatter `sources:` list, you MUST list specific authentic academic sources:
                - Format each source as: `"Author(s) (Year), 'Title', DOI or arXiv URL"`
                - Do NOT use generic placeholder categories like 'Empirical observations'.
                - Ensure all entries in `sources:` are enclosed in double quotes.
                - List at least 3 distinct verified sources.
            """).strip()

        return Task(
            description=dedent(f"""
                {summary_source} {visual_source}

                You MUST format the final output strictly following this exact template. Fill in all placeholder values (such as {{Concept Name}}, the level, the status, and sources list).

                CRITICAL STRUCTURE INSTRUCTIONS:
                1. You must include the complete YAML frontmatter block starting and ending with '---' containing: title, level: {target_level}, status, sources, math_status, and math_score.
                2. Use `level: {target_level}` in the frontmatter verbatim.
                3. {math_yaml_instruction}
                4. {citation_instruction}
                5. You must use the EXACT headings, numbering, and titles as defined in the template below. Do NOT omit any headings, and do NOT alter their names/numbers.
                6. {visual_insert}
                7. Do NOT wrap the entire output in markdown code fences like '```markdown'. Output raw markdown content directly.
                8. {math_report_instruction}

                TEMPLATE LAYOUT TO STRICTLY ADHERE TO:
                {template_content}
            """),
            expected_output=f"A fully formatted Markdown document saved directly to {output_path} following the exact template layout, starting with '---' frontmatter including math_status and math_score.",
            agent=agent
        )
