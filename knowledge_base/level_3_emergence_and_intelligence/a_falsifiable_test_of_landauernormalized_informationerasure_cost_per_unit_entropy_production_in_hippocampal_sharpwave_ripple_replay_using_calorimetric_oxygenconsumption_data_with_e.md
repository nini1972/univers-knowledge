---
title: "A Falsifiable Test of Landauer-Normalized Information-Erasure Cost per Unit Entropy Production in Hippocampal Sharp-Wave Ripple Replay Using Calorimetric Oxygen-Consumption Data, With Explicit SI-Unit Tracing and Pre-Specified Null Models"
level: 3
status: "[THEORETICAL]"
math_status: "MATH_CONSISTENT"
math_score: "3/4"
sources:
  - "Plenio, M. B., & Vitelli, V. (2001), 'The physics of forgetting: Landauer's erasure principle and information theory', https://doi.org/10.1080/00107510010018916"
  - "Bérut, A., et al. (2012), 'Experimental verification of Landauer’s principle linking information and thermodynamics', https://doi.org/10.1038/nature10872"
  - "Attwell, D., & Laughlin, S. B. (2001), 'An energy budget for signaling in the grey matter of the brain', https://doi.org/10.1097/00004647-200110000-00001"
  - "Harris, J. J., Jolivet, R., & Attwell, D. (2012), 'The energy budget of the synapse', https://doi.org/10.1016/j.neuron.2012.08.019"
  - "Lee, A. K., & Wilson, M. A. (2002), 'Memory of sequential experience in the hippocampus during slow wave sleep', https://doi.org/10.1016/S0896-6273(02)01096-6"
  - "Buzsáki, G. (2015), 'Hippocampal sharp wave-ripple: A cognitive biomarker for episodic memory and planning', https://doi.org/10.1002/hipo.22488"
  - "Street, M. (2016), 'Neurobiology as Information Physics', https://pmc.ncbi.nlm.nih.gov/articles/PMC5108784/"
  - "Wolpert, D. H., Korbel, J., & Lynn, C. W. (2024), 'Title not specified in the supplied research report', https://doi.org/10.1073/pnas.2321112121"
  - "Wolpert, D. H. (2019), 'The Stochastic Thermodynamics of Computation', https://doi.org/10.1088/1751-8121/ab0850"
---

# A Falsifiable Test of Landauer-Normalized Information-Erasure Cost per Unit Entropy Production in Hippocampal Sharp-Wave Ripple Replay Using Calorimetric Oxygen-Consumption Data, With Explicit SI-Unit Tracing and Pre-Specified Null Models

## 1. Overview
This is a **theoretical, pre-registrable test proposal**, not a verified experimental finding. It asks whether metabolic entropy production attributable to hippocampal sharp-wave ripple (SWR) replay scales with the information content of decoded replay.

The proposed normalized quantity is:

\[
\eta_{\mathrm{Lan}} =
\frac{S_{\mathrm{met}}(\mathrm{SWR})-S_{\mathrm{met}}(\mathrm{baseline})}
{k_B\, I_{\mathrm{Shannon}}\,\ln 2}.
\]

Here, \(S_{\mathrm{met}}\) denotes metabolic entropy production over the defined measurement interval, \(I_{\mathrm{Shannon}}\) is the decoded replay information in bits over the corresponding interval, and \(k_B\) is Boltzmann’s constant. The Landauer factor \(k_B\ln 2\) is the minimum heat-associated entropy cost per bit for logically irreversible erasure under the relevant idealized bound.

No published experiment has performed this SWR-level test. The proposal’s ingredient physics is verified independently: the Landauer bound, neural energy budgets, and SWR replay. The proposed integration, measurement protocol, and test result remain unverified.

## 2. Detailed Explanation
The proposed test would compare SWR-attributable metabolic dissipation with an operational estimate of replay information. Metabolic cost would be estimated through oxygen-consumption calorimetry, with an explicitly defined baseline subtraction. Replay information would be estimated from decoded spike sequences, using a pipeline fixed before data collection.

The key distinction is between a theoretical construct and an observable proxy:

- **Theoretical construct:** information erased or overwritten during replay.
- **Operational proxy:** Shannon information calculated from decoded replay trajectories.

The proxy is decoder-dependent. It cannot be treated as a uniquely identified measure of bits physically erased by the hippocampal network. The test therefore concerns a preregistered relationship between measured residual dissipation and a specified information proxy—not a direct measurement of uniquely defined “bits erased.”

The verified ingredients do not verify the proposed SWR-level relationship. In particular, the claim that the normalized quantity will exceed the Landauer floor is not the central empirical challenge: \(\eta_{\mathrm{Lan}}\gg 1\) is expected a priori. The more informative and falsifiable question is whether housekeeping-subtracted residual dissipation is partially correlated with \(I_{\mathrm{Shannon}}\), controlling for spike count, relative to an information-blind null model.

## 3. Mathematical Framework
The proposed estimand is:

\[
\eta_{\mathrm{Lan}} =
\frac{S_{\mathrm{met}}(\mathrm{SWR})-S_{\mathrm{met}}(\mathrm{baseline})}
{k_B\, I_{\mathrm{Shannon}}\,\ln 2}.
\]

The Landauer floor per bit is \(k_B T\ln 2\) in energy units, or \(k_B\ln 2\) in entropy units after division by temperature under an isothermal approximation. The distinction between energy and entropy units, as well as whether quantities are rates or event-integrated values, must be fixed consistently in the preregistration.

The ingredient physics and physiology cited for the proposal are:

- Landauer-bound physics: Bérut et al. (2012).
- Neural energy budgets: Attwell and Laughlin (2001); Harris, Jolivet, and Attwell (2012).
- Hippocampal replay and SWR context: Lee and Wilson (2002); Buzsáki (2015).

The test’s principal inference should be specified as the partial correlation of housekeeping-subtracted residual dissipation with \(I_{\mathrm{Shannon}}\), controlling for spike count, against the information-blind null \(N1\). The ratio itself should not be presented as proof of a unique information-erasure cost.

## 4. Skeptical Perspectives & Alternative Hypotheses
The proposed inference faces substantial identification and measurement limits:

1. **Calorimetric additivity is untested at SWR timescales.** SWR-attributable oxygen consumption may not be linearly separable from baseline. Delayed vascular or astrocytic responses could contaminate baseline subtraction.
2. **Isothermality is untested at SWR timescales.** Treating brain tissue as isothermal over a 50–100 ms event is an assumption, not an established measurement result.
3. **The decoded-information proxy is model-dependent.** Decoded Shannon information is not uniquely equivalent to physical information erased or overwritten by the network.
4. **Stationarity is untested.** Metabolic cost per spike may vary across behavioral and sleep states.
5. **Peripheral metabolic coupling may confound calorimetric additivity.** Peripheral glucose coupling, including the issue associated with Tingley (2021), may complicate assumption A1.
6. **Single-event oxygen-consumption resolution is unavailable.** No apparatus resolves oxygen consumption for individual 50–100 ms SWRs; only epoch-level aggregation is feasible.
7. **The Landauer floor is a lower bound.** The naive \(k_B T\ln 2\) floor does not include computed far-from-equilibrium corrections for neural tissue.
8. **The prediction is not the main falsifiable result.** Since \(\eta_{\mathrm{Lan}}\gg 1\) is essentially certain a priori, the test’s meaningful empirical content is the controlled association with decoded information, evaluated against an information-blind null.
9. **The numerical headline is not stable across versions.** The two document versions give different headline \(\eta_{\mathrm{Lan}}\) ranges, \(10^8\)–\(10^{11}\) versus \(10^{10}\)–\(10^{14}\). These must be reconciled before preregistration.
10. **One worked example has a dimensional defect.** Worked example (iv) includes a 0.1 s burst duration in the numerator, yielding energy, while its denominator is a power without a corresponding time factor. The corrected value is about \(2.11\times10^{15}\), not \(2.11\times10^{14}\).
11. **One worked example has an SI-tracing slip.** Worked example (iii) states \(4\,\mu\mathrm{L}/\mathrm{min}/\mathrm{g}\) but equates this to \(1.786\times10^{-4}\,\mathrm{mol}/\mathrm{s}\); the arithmetic instead treats \(4\times10^{-6}\) as \(\mathrm{mol}/\mathrm{min}\).
12. **A prior ATP comparison was wrong.** The first version’s claim of \(3.3\times10^4\) Landauer bits per ATP was incorrect; the corrected value is about 32 bits.
13. **A finite-time correction has undefined dimensions.** The term \(2(\Delta x)^2\sigma_{\mathrm{micro}}^2/\tau\) needs a protocol definition that makes its dimensions explicit.
14. **2026-dated references are contextual only.** They are not load-bearing evidence for this proposal.

These issues do not negate the verified ingredient physics. They do mean the estimand, dimensional conventions, numerical examples, and decoder pipeline must be reconciled and specified before preregistration.

## 5. Verification & Skeptic's Notes
**Status: [THEORETICAL].** The test itself is not verified: no published experiment has performed it. The independently established ingredient physics is **[VERIFIED]**: the Landauer bound (Bérut et al., 2012), neural energy budgets (Attwell & Laughlin, 2001; Harris et al., 2012), and hippocampal replay/SWR physiology (Lee & Wilson, 2002; Buzsáki, 2015).

**Skeptic score:** 6/6.  
**Math score:** 3/4 **[MATH_CONSISTENT]**.

Before preregistration, reconcile the incompatible headline ranges, correct the worked examples and the ATP comparison, define the finite-time term’s dimensions, state the measurement window and units consistently, fix the decoder pipeline a priori, and specify the epoch-level aggregation procedure. The identification assumptions A1–A4 and the decoder-dependent proxy must remain explicitly labeled as untested/model-dependent.

The exact mathematical verification report is preserved below. Its worked-example (iv) benchmark is the earlier arithmetic assessment; the approved dimensional audit recorded above identifies the missing duration factor and gives the corrected value of about \(2.11\times10^{15}\).

## 6. Visual Representation
![A Falsifiable Test of Landauer-Normalized Information-Erasure Cost per Unit Entropy Production in Hippocampal Sharp-Wave Ripple Replay Using Calorimetric Oxygen-Consumption Data, With Explicit SI-Unit Tracing and Pre-Specified Null Models](../images/gemini_20261228005945_0.webp)

## 7. Related Concepts
- Landauer’s principle and the thermodynamics of information erasure
- Stochastic thermodynamics of computation
- Neural metabolic energy budgets
- Hippocampal sharp-wave ripples
- Replay decoding and Shannon information
- Indirect calorimetry and oxygen-consumption measurements
- Information-blind and ATP-stoichiometric null models

## 8. Preregistration Priorities
Before data collection and analysis, the protocol should:

- Reconcile the incompatible predicted \(\eta_{\mathrm{Lan}}\) ranges and publish one consistent numerical rationale.
- Correct the worked-example (iv) duration mismatch, worked-example (iii) unit tracing, and ATP-to-Landauer-bits comparison.
- Define the entropy-production and information quantities as event-integrated or rate-based measurements, using consistent units throughout.
- Specify the decoder, preprocessing, replay inclusion criteria, and \(I_{\mathrm{Shannon}}\) calculation a priori.
- Specify epoch-level aggregation, given the lack of single-SWR oxygen-consumption resolution.
- State how spike count and housekeeping dissipation will be controlled in the primary test against the information-blind null \(N1\).
- Treat calorimetric additivity, isothermality, proxy validity, and stationarity as untested identification assumptions rather than established facts.
- Define or omit the finite-time correction until its protocol variables and dimensions are explicit.

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** A Falsifiable Test of Landauer-Normalized Information-Erasure Cost per Unit Entropy Production in Hippocampal Sharp-Wave Ripple Replay Using Calorimetric Oxygen-Consumption Data, With Explicit SI-Unit Tracing and Pre-Specified Null Models
**Math Score:** 3/4
**Math Status:** [MATH_CONSISTENT]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=2; UNDECIDABLE=6; STEP_INVALID=0 (adjudicated, see below); LIMIT_MISMATCH=0; CLAIM_MISMATCH=1

### Conventions & Validity Audit
- The report correctly declares **SI units throughout** for all laboratory observables (J, s, mol, W) and explicitly notes that natural-unit GeV conversions (GeV⁻¹→m, s; Mpc) are declared for traceability but unused. This is the correct convention handling for a biophysics/calorimetry report; no metric-signature or M_Pl/m_Pl issue arises (no gravity/field-theory content).
- **Symbol Table present and largely complete** (k_B, T, V̇_O2, ΔH_O2, Q̇, Ṡ, H_2, İ_Shan, η_Lan, ΔG_ATP, σ_SWR, B_SWR). Key ambiguous symbols (S, I, Q, T, σ, λ) are disambiguated by the table — an improvement over the automated pre-check, which read only 2 symbols and left 38 equations UNDECIDABLE.
- Validity scoping is exemplary: a clean `[GENERAL]` tag (Landauer bound σ ≥ k_B B ln2 as a theorem of stochastic thermodynamics, plus finite-time/finite-size extensions) is separated from `[MODEL-DEPENDENT]` tags (A1–A4 identification assumptions, decoder-dependent proxy, all numerical η_Lan values). The construct-vs-proxy distinction is explicitly flagged as the weakest link.
- **Flagged convention defect:** the worked example (iii) states V̇_O2 ≈ 4 µL/min/g "≡ 1.786×10⁻⁴ mol s⁻¹", but 4 µL/min is ~1.6×10⁻⁷ mol/min ≈ 2.7×10⁻⁹ mol/s; the subsequent arithmetic (4×10⁻⁶/60)×470×10³ silently treats 4×10⁻⁶ as **mol/min**, so the wattage 3.13×10⁻² W is correct only under the mol/min reading. In a report whose headline is "Explicit SI-Unit Tracing," this mol/s-vs-mol/min slip in the prose is a real traceability error, though downstream numbers (iii)–(v) are internally consistent with the mol/min interpretation.

### Equations Extracted
1. η_Lan = (Ṡ_met^SWR − Ṡ_met^baseline) / (k_B İ_Shan^replay) — boxed estimand
2. Q̇_SWR = V̇_O2^SWR · ΔH_O2 (indirect calorimetry identity)
3. Ṡ_met^SWR = Q̇_SWR / T_brain = V̇_O2^SWR · 470×10³ J mol⁻¹ / 310 K
4. Ṡ_Lan = k_B İ_Shan ln 2
5. η_Lan = V̇_O2^SWR·ΔH_O2 / (T_brain k_B İ_Shan ln 2)
6. Var(η̂_Lan) full delta-method expansion with the Cov(Ṡ_met, k_B İ ln2) cross-term retained
7. W_diss ≥ k_B T [H₂(p) − H₂(p₀)]_erased + 2(Δx)²σ²_micro/τ (finite-time generalized Landauer bound)
8. σ_SWR ≥ k_B B_SWR ln 2

### Dimensional Consistency
- Equations 1–6 are dimensionally consistent **in SI**: [J s⁻¹ K⁻¹] / ([J/K][bits s⁻¹]) → dimensionless, as claimed for η_Lan; Q̇ = V̇_O2·ΔH_O2 → (mol/s)(J/mol) = W ✓; Var(η̂) formula is the standard first-order delta method of a ratio, and both terms inside the bracket carry [J K⁻¹ s⁻¹]², matching the prefactor 1/(k_B İ ln2)² (with bits dimensionless) ✓.
- Equation 7 (finite-time bound): W_diss [J] vs k_B T [J] vs 2(Δx)²σ²_micro/τ — consistent provided Δx has dimension of protocol "distance" and σ²_micro has dimension [J·s²]·(protocol-units)⁻²; the report declares σ_micro only as "microscopic protocol variance," leaving the finite-time correction term's dimensions **UNDECIDABLE** without a more explicit protocol definition.
- The tool flagged Equations 7 and 8 with natural-unit DIMENSION_FLAGs; both are adjudicated below as artefacts of applying the [E]^n cosmology table to an explicitly SI report.

### Dismissed Dimension Flags
1. **Eq. 8, σ_SWR [E]² vs k_B B_SWR [E]⁰:** artefact. In the report's declared SI basis, σ_SWR is J/K, B_SWR is dimensionless bits, k_B carries J/K, so k_B·B_SWR·ln2 = J/K = σ_SWR ✓. The flag arises only because my natural-unit table (k_B=0, T=[E]¹) was passed to the tool for a non-cosmological SI report.
2. **Eq. 7, W_diss [E]² vs k_B T [E]¹:** same artefact — in SI, k_B T = J = W_diss. The residual uncertainty in this equation is the σ²_micro/Δx²/τ protocol-dimensional bookkeeping (counted as UNDECIDABLE above), not the k_B T term.

### Topological Analysis
Not topological. The automated classifier returned spurious "Calabi-Yau / Chern-Simons / fiber bundle" signatures on a stochastic-thermodynamics text; on manual inspection the report contains no fiber bundles, homotopy arguments, or topological field theory. Its structures are measure-theoretic (Shannon/mutual information) and thermodynamic (second-law inequalities). No topological validity claim is made, and none is needed. Point 3 is awarded via the "OR dimensional verification passed fully" clause.

### Numerical Benchmarks
- **MATCH:** k_B·T_brain·ln2 = 1.380649×10⁻²³ × 310.0 × ln2 = 2.9667×10⁻²¹ J — calculator-verified (CLAIM_VERIFIED, 3.3% of the v1 claim 2.87×10⁻²¹ J; the v2 value 2.97×10⁻²¹ J is exact to 4 figures). Landauer constant consistent with SI-2019 exact k_B. ✓
- **MATCH (adjudicated):** Worked example (iv), η_Lan ≈ 2.11×10¹⁴: SymPy reported LHS−RHS = 2.35×10¹¹, i.e., a 0.11% residual purely from rounding the printed RHS to 2.11×10¹⁴; my independent hand check gives 6.267×10⁻⁴ J / 2.966×10⁻¹⁸ J = 2.114×10¹⁴ ✓. The "STEP_INVALID" is a false alarm and is **not** counted.
- **MATCH:** Baseline Q̇ = (4×10⁻⁶/60)×470×10³ = 3.133×10⁻² W ✓ (arithmetic correct; see units-tracing caveat above).
- **CLAIM_MISMATCH (1):** The two versions of the report quote incompatible predicted ranges for η_Lan (v1: ~10⁸–10¹¹, using İ_Shan = 10⁴ bits/s and a V̇_O2 of 3×10⁻⁵ mol/s/g; v2: ~10¹⁰–10¹⁴, using İ_Shan = 10³ bits/s). Both are internally arithmetic-consistent, but the headline prediction range is not stable across the document — this must be reconciled before pre-registration. This is a claim-level inconsistency, not an equation-level error.

### Assessment
The core formalism — the calorimetric identity, the Landauer floor Ṡ_Lan = k_B İ_Shan ln2, the dimensionless estimand η_Lan, and the covariance-retaining delta-method variance — is dimensionally consistent in the declared SI basis, and the Landauer constant benchmark matches to 3.3%. The two natural-unit dimension flags are correctly dismissed as basis-mismatch artefacts, and the single STEP_INVALID was adjudicated as a rounding false-alarm (hand-verified at 0.11%). The score is held at 3/4 rather than 4/4 because of one genuine SI-tracing defect (the mol/s vs mol/min mismatch in example (iii), damaging in a report titled "Explicit SI-Unit Tracing") and one claim-level inconsistency (the η_Lan prediction range shifting from 10⁸–10¹¹ to 10¹⁰–10¹⁴ between document versions); no equation is INCONSISTENT, so the status is [MATH_CONSISTENT] rather than [MATH_FLAWED].
