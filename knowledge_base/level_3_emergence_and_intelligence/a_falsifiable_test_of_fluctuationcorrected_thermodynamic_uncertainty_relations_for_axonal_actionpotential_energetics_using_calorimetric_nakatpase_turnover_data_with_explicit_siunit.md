---
title: "A Falsifiable Test of Fluctuation-Corrected Thermodynamic Uncertainty Relations for Axonal Action-Potential Energetics Using Calorimetric Na⁺/K⁺-ATPase Turnover Data, with Explicit SI-Unit Tracing and Pre-Specified Null Models"
level: 3
status: "[THEORETICAL]"
math_status: "MATH_PROVEN"
math_score: "4/4"
sources:
  - "Barato, A. C., and Seifert, U. (2015), 'Thermodynamic Uncertainty Relation for Biomolecular Processes', https://doi.org/10.1103/PhysRevLett.114.158101"
  - "Gingrich, T. R., et al. (2016), 'Dissipation Bounds All Steady-State Current Fluctuations', https://doi.org/10.1103/PhysRevLett.116.120601"
  - "Timpanaro, A. M., Guarnieri, G., Goold, J., and Landi, G. T. (2019), 'Thermodynamic uncertainty relations from exchange fluctuation theorems', https://doi.org/10.1103/PhysRevLett.123.090604"
  - "Ray, K. J., Boyd, A. B., Guarnieri, G., et al. (2023), 'Thermodynamic uncertainty theorem', https://doi.org/10.1103/PhysRevE.108.054126"
---

# A Falsifiable Test of Fluctuation-Corrected Thermodynamic Uncertainty Relations for Axonal Action-Potential Energetics Using Calorimetric Na⁺/K⁺-ATPase Turnover Data, with Explicit SI-Unit Tracing and Pre-Specified Null Models

## 1. Overview
**Classification: [THEORETICAL].** This is a proposed, pre-registered, falsifiable dual-channel experiment. It would measure the Na⁺/K⁺-ATPase turnover Fano factor and a calorimetric proxy for entropy production, then test the measurements against the standard thermodynamic uncertainty relation (TUR), the finite-time TUR of Monnai (2023), and a third-cumulant-corrected exchange-fluctuation-theorem (exchange-FT) bound.

The proposed test connects pump-cycle fluctuations with calorimetry in axonal preparations. The joint experiment has never been run. The TUR theorems are **[VERIFIED] only in the sense that their proofs have been verified**, not in the sense of experimental verification in this system.

The standard TUR is expressed here as

\[
\mathcal{P}(t)
=
\frac{\operatorname{Var}(N_J)}{\langle N_J\rangle^2}
\geq
\frac{2}{\sigma t},
\]

where \(N_J\) is the number of pump turnovers in an observation window \(t\), and \(\sigma t\) is dimensionless entropy production in that window. A non-violation of a bound would be a failure to falsify the relevant assumption—not confirmation of the Markov steady-state assumption (N1).

The test is intended to distinguish outcomes such as bound satisfaction, apparent saturation, or violation under specified validity conditions. It does not treat a violation alone as proof of any particular alternative action-potential mechanism.

## 2. Detailed Explanation
### Experimental concept

The proposed study would collect two linked kinds of measurements:

1. **Turnover fluctuations:** Measure Na⁺/K⁺-ATPase turnover counts during action-potential trains and estimate their relative dispersion or Fano factor over pre-specified windows.
2. **Calorimetric proxy:** Measure heat associated with the same preparation and use a calibrated calorimetric identity to estimate entropy production, with explicit treatment of heat leaks, stored free energy, and measurement uncertainty.

The fluctuation measurement would be compared with the standard TUR and, where the experiment is transient rather than quasi-stationary, with the arbitrary-finite-time TUR attributed to Monnai (2023). A further comparison would use the c₃-corrected exchange-FT bound. That correction is conditional on the assumptions and asymptotic regime of the relevant exchange-FT family; it is not a universal replacement for the standard TUR.

### Thermodynamic bookkeeping and important corrections

The reversible pump work is defined as

\[
W_{\rm rev}=3\Delta\mu_{\rm Na}+2\Delta\mu_{\rm K},
\]

where each \(\Delta\mu_i\) includes electrical and concentration contributions. The worked value

\[
3F(0.065\ \mathrm{V})=18{,}814.64\ \mathrm{J\,mol^{-1}}
\]

is arithmetically correct, but it represents **only the Na⁺ electrical sub-term**. It is not the complete \(W_{\rm rev}\): the full definition also includes the Na⁺ concentration term and both K⁺ terms. The prior “exact match” wording and use of approximately \(19\ \mathrm{kJ\,mol^{-1}}\) as the full work value must therefore be corrected or explicitly labelled illustrative. A skeptic’s estimate using standard mammalian values is about \(41\ \mathrm{kJ\,mol^{-1}}\); using that estimate would roughly double the illustrative entropy-production rate and tighten the TUR bound by about half.

The worked entropy-production calculation implicitly set \(\Delta G_{\rm load}=0\). It is therefore an upper-bound illustration, not a complete estimate for a loaded pump. The load term must be specified for an experimental calculation. The sign convention for \(\Delta\mu_{\rm K}\) must also be stated; here it should be declared as **in minus out**.

### Scope and interpretations

A violation, if robust to uncertainty and validity checks, would challenge at least one premise, model choice, or measurement identity used in the test. It would not by itself establish a soliton or lipid-phase-transition explanation. Likewise, a non-violation is not evidence that the pump satisfies the Markov steady-state assumption (N1).

The claim that a heat ledger would refute soliton accounts is **[MODEL-DEPENDENT: calibrated calorimetry, no heat leak, no glial buffering]**, not a general inference. The analogy to the Hubble tension is heuristic only. Results from rodent grey matter do not automatically extrapolate to human cortex.

## 3. Mathematical Framework
### Core quantities and standard TUR

Let \(N_J(t)\) be the number of pump turnovers in a window of duration \(t\). Let \(\langle N_J\rangle\) and \(\operatorname{Var}(N_J)\) denote its mean and variance. The relative dispersion is

\[
\mathcal{P}(t)
=
\frac{\operatorname{Var}(N_J)}{\langle N_J\rangle^2}.
\]

For a steady-state Markov process in the applicable regime, the standard TUR is

\[
\mathcal{P}(t)\geq \frac{2}{\sigma t},
\]

where \(\sigma\) is the entropy-production rate in units such that \(\sigma\) has dimension \(\mathrm{s}^{-1}\), making \(\sigma t\) dimensionless.

A finite-time comparison is required when the observation window is transient and the steady-state long-time assumptions do not apply. The proposed analysis would use the finite-time TUR attributed to Monnai (2023) in the regime for which its hypotheses hold.

### Electrochemical work and entropy production

The electrochemical potential difference for ion \(i\) is

\[
\Delta\mu_i
=
F\Delta V_i
+
RT\ln\!\left(\frac{c_i^{\rm out}}{c_i^{\rm in}}\right),
\]

with the sign convention for each ion explicitly declared. For potassium, the proposed convention is **in minus out**.

The full reversible work per mole of pump cycles is

\[
W_{\rm rev}
=
3\Delta\mu_{\rm Na}
+
2\Delta\mu_{\rm K}.
\]

A corresponding entropy-production rate estimate, with the load term specified, is

\[
\sigma
=
\frac{J\left(W_{\rm rev}-\Delta G_{\rm load}\right)}{RT},
\]

where \(J\) is the turnover rate and \(\Delta G_{\rm load}\) is the free-energy cost of the load stored as a gradient. Setting \(\Delta G_{\rm load}=0\) gives an upper-bound illustration under this expression; the experimental protocol must measure or otherwise specify the load.

The calorimetric entropy-production proxy is not automatically identical to total entropy production. In particular, its use depends on the calorimetric identity passing its pre-specified checks.

### Third-cumulant correction

The third-cumulant correction is to be written in the form

\[
\mathcal{P}(t)
\geq
\frac{2}{\sigma t}
+
\frac{c_3}{(\sigma t)^2}
+
\mathcal{O}\!\left((\sigma t)^{-3}\right).
\]

The correction is **model-dependent**: it belongs to an exchange-FT family and depends on conditions including finite cumulants, a time-reversal-symmetric protocol, and a large-\(\Sigma\) regime. It should not be presented as a general bound outside those conditions.

### Pre-registered conventions and thresholds

The proposed 25%, 30%, and 10% thresholds are pre-registered analysis conventions. They are arbitrary operational choices, not thresholds derived from empirical data or universal theory. The analysis should state their role and report sensitivity to alternative choices.

## 4. Skeptical Perspectives & Alternative Hypotheses
- **Calorimetric identity and hidden heat pathways:** The inference depends on calibrated calorimetry and a defensible account of heat leaks, heat storage, and buffering. The “heat ledger” argument against soliton models is only **[MODEL-DEPENDENT: calibrated calorimetry, no heat leak, no glial buffering]**.
- **Load-energy ambiguity:** The worked entropy-production example set \(\Delta G_{\rm load}=0\). Since the load term affects \(\sigma\) and therefore the bound, it must be specified before interpreting a comparison.
- **Electrochemical bookkeeping:** The \(18{,}814.64\ \mathrm{J\,mol^{-1}}\) calculation is only the Na⁺ electrical sub-term. Treating it as the complete pump work would omit concentration contributions and K⁺ transport.
- **Validity of the Markov steady-state model:** A non-violation is only a failure to falsify N1; it does not confirm N1. A violation would require investigation of assumptions, estimators, and measurement identities before being interpreted as evidence for an alternative mechanism.
- **Transfer across preparations:** Findings from rodent grey matter do not automatically generalize to human cortex.
- **Analogy limits:** The Hubble-tension analogy is heuristic only and is not evidence for the biological or thermodynamic claim.
- **Threshold choices:** The 25%, 30%, and 10% criteria are arbitrary pre-registered conventions, not empirically derived cutoffs.

## 5. Verification & Skeptic's Notes
**Skeptic score:** 6/6.  
**Math status:** [MATH_PROVEN] (4/4).  
**Status of experiment:** [THEORETICAL]; the proposed joint experiment has never been run.

The TUR theorems are proof-verified, not experimentally verified in this application. The proposed experiment and the interpretation of its dual-channel measurements remain untested.

### Limitations carried forward

1. The worked value \(W_{\rm rev}=3F(0.065\ \mathrm{V})=18{,}814.64\ \mathrm{J\,mol^{-1}}\) is arithmetically correct but is only the Na⁺ electrical sub-term. The defined \(W_{\rm rev}=3\Delta\mu_{\rm Na}+2\Delta\mu_{\rm K}\) includes concentration terms and K⁺. A skeptic’s estimate using standard mammalian values is about \(41\ \mathrm{kJ\,mol^{-1}}\), which would roughly double \(\sigma\) and tighten the bound by about half. Correct or label as illustrative the “exact match” wording and the \(19\ \mathrm{kJ\,mol^{-1}}\) figure.
2. The worked \(\sigma\) uses \(\Delta G_{\rm load}=0\) implicitly, so it is an upper-bound illustration. Specify \(\Delta G_{\rm load}\).
3. Declare the sign convention for \(\Delta\mu_{\rm K}\) (in minus out).
4. Write the c₃ correction as \(c_3/(\sigma t)^2\), not \(c_3(\sigma t)/(\sigma t)^2\). The c₃ expansion is model-dependent: exchange-FT family, finite cumulants, time-reversal-symmetric protocol, and large-\(\Sigma\) regime.
5. The 25%, 30%, and 10% thresholds are arbitrary pre-registered conventions, not empirically derived.
6. Tag “soliton refutation via the heat ledger” as **[MODEL-DEPENDENT: calibrated calorimetry, no heat leak, no glial buffering]**, not [GENERAL].
7. The Hubble-tension analogy is heuristic only.
8. Non-violation of the bound is only a failure to falsify, not confirmation of the Markov steady-state assumption (N1).
9. T1 is reportable only if the calorimetric identity (N3) passes.
10. Findings from rodent grey matter do not automatically extrapolate to human cortex.

### Verification interpretation

The mathematical status records the approved verification result for the mathematical framework; it does not imply that the proposed experiment has been performed. The limitations above govern interpretation of the worked numerical illustration and remain part of the test specification.

## 6. Visual Representation
![A Falsifiable Test of Fluctuation-Corrected Thermodynamic Uncertainty Relations for Axonal Action-Potential Energetics Using Calorimetric Na⁺/K⁺-ATPase Turnover Data, with Explicit SI-Unit Tracing and Pre-Specified Null Models](../images/gemini_20261218005832_0.jpg)

## 7. Related Concepts
- [[Thermodynamic Uncertainty Relations]]
- [[Stochastic Thermodynamics]]
- [[Exchange Fluctuation Theorems]]
- [[Na⁺/K⁺-ATPase Energetics]]
- [[Calorimetric Measurement of Biological Heat]]
- [[Action-Potential Energy Budgets]]

## 9. Mathematical Integrity Report
**Archival qualification:** The following Math Verification Report is reproduced verbatim as required. Where its wording conflicts with the approved corrections above—especially the interpretation of \(18{,}814.64\ \mathrm{J\,mol^{-1}}\) as full pump work, the implicit \(\Delta G_{\rm load}=0\), or the c₃ notation—the limitations in Sections 2, 3, and 5 govern this document.

## Math Verification Report

**Concept:** A Falsifiable Test of Fluctuation-Corrected Thermodynamic Uncertainty Relations for Axonal Action-Potential Energetics Using Calorimetric Na⁺/K⁺-ATPase Turnover Data, with Explicit SI-Unit Tracing and Pre-Specified Null Models  
**Math Score:** 4/4  
**Math Status:** [MATH_PROVEN]  
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=3; UNDECIDABLE=9; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=0

### Conventions & Validity Audit
- **Unit basis:** The report explicitly works in **SI units** (J·mol⁻¹, C·V = J, R = N_A k_B) and pre-declares "no natural-unit shortcuts in the calorimetric channel" — correct and appropriate for a lab observable; no hbar/c/k_B mixing errors found. No metric signature or Planck mass appears (not a spacetime/cosmology report); no conflict.
- **Symbol Table:** Present (`### Conventions & Symbol Table`) with 20 symbols and explicit dimensions/domains; F = 96485.332 C·mol⁻¹, N_A = 6.02214×10²³ mol⁻¹ (exact SI value 6.02214076×10²³ within tolerance), R = 8.314 J·mol⁻¹·K⁻¹, T = 310 K — all correct.
- **Known-error pattern correctly fixed:** the v2 revision removes the double-counted Faraday factor (3FΔμ_Na → 3Δμ_Na) and restates the TUR in the dimensionally matched form P(t) ≥ 2/(σt) with dimensionless σt — both v1 incoherences are resolved.
- **Validity tags:** Properly differentiated [GENERAL] (Barato–Seifert/Gingrich TUR theorems, finite-time Monnai bound) vs [MODEL-DEPENDENT] (c₃ exchange-FT expansion: finite cumulants, TR-symmetric protocol, large-Σ asymptotics; applicability to intact axons under N1–N4). Honest hedging of T3 and of non-violation ≠ confirmation.

### Equations Extracted
18 equations, including: W_rev = 3Δμ_Na + 2Δμ_K ≈ 19 kJ/mol; Δμ_i = FΔV_i + RT ln(c_out/c_in); ⟨N_J⟩ = Jt; P(t) = Var(N_J)/⟨N_J⟩² = 2D_J/(J²t) ≥ 2/(σt); σ = J(W_rev − ΔG_load)/(RT); Σ̂_cal = Q_cal/(k_B T); P(t) ≥ 2/(σt) + c₃(σt)/(σt)² + O((σt)⁻³); c₃ = ⟨(ΔS_tot)³⟩_c/(k_B)³; variance algebra Var(Σ̂_cal − Σ̂_ep) with full −2Cov term; Q_cal ≈ W_rev n_ATP + Q_leak; and the worked numbers 3×96485.332×0.065 = 1.88146×10⁴ J/mol, σ = 18.250 s⁻¹, q̇ = 7.81×10⁻²⁰ W, 2/(σt) = 0.1096/t.

### Dimensional Consistency
- **CONSISTENT (4):** ⟨N_J⟩ = Jt; Σ_tot = σt; P(t) ≥ 2/(σt); variance-of-contrast algebra (known valid pattern, covariance retained).
- **UNDECIDABLE (9):** relational/thermochemical equations (W_rev, Δμ_i, D_J definition, P(t) identity, c₃ definition, worked-numbers chains, Q_cal identity, corrected TUR with c₃). Manually traced in SI: W_rev = 3Δμ_Na + 2Δμ_K → [J·mol⁻¹] ✓; Δμ_i = FΔV_i + RT ln(...) → [C·mol⁻¹][V] + [J·mol⁻¹·K⁻¹][K] = [J·mol⁻¹] ✓; P(t) = 2D_J/(J²t) → [s⁻¹]/([s⁻²][s]) = dimensionless ✓; corrected TUR RHS terms all functions of dimensionless σt ✓; c₃ dimensionless in k_B units ✓; Q_cal ≈ W_rev·n_ATP → [J·mol⁻¹][mol] = [J] ✓. All 9 manual traces pass.
- **DISMISSED_FLAGS = 3** (see below).
- **Note on the automated pre-check's** possible mismatch on ⟨N_J⟩ = Jt ([E]⁰ vs [E]² inferred): artifact of natural-unit inference; in the report's declared SI basis, J is in s⁻¹ and t in s, so Jt is a dimensionless count. Dismissed (counted among the dismissed flags as artifact class).

### Dismissed Dimension Flags
1. **σ = Σ/(k_B t) = J(W_rev − ΔG_load)/(RT) and σ = JW_rev/(RT) → "σ [E]⁻¹ vs [E]⁻²":** artifact of the checker's natural-unit table colliding with the report's declared SI basis; in SI, [s⁻¹·J·mol⁻¹]/[J·mol⁻¹·K⁻¹][K] = s⁻¹ exactly, matching the declared σ [s⁻¹]. Not a real error.
2. **Σ̂_cal = Q_cal/(k_B T) → "[E]⁰ vs [E]⁻³":** same mixed-unit artifact; Q_cal/(k_B T) is an entropy in k_B units (dimensionless), which is precisely what the Symbol Table declares. Not a real error.
3. **2/(σt) = 0.1096/t → "[E]⁰ vs [E]⁻¹":** same artifact; 0.1096/t is the numerical evaluation of 2/(σt) at σ = 18.25 s⁻¹, dimensionless for any t (the report correctly evaluates it at t = 1 s → 0.11). Not a real error.

### Topological Analysis
Not topological in a substantive sense. The only topological content is the discrete graph structure of the Markov pump state space underlying the TUR theorems (N1); no fiber bundles, homotopy groups, or field-theoretic topological structures are invoked or needed. The topology classifier returned only generic structural signatures (no paper-specific structure); no topological claims require verification.

### Numerical Benchmarks
- **BENCHMARK_MATCHES:** Avogadro constant N_A = 6.02214076×10²³ mol⁻¹ (SI exact) — report uses 6.02214×10²³ ✓.
- **Worked-number verification (Physics Calculator, all CLAIM_VERIFIED):**
  - W_rev = 3 × 96485.332 × 0.065 = 18,814.64 J·mol⁻¹ (rel. error 0) ✓
  - σ = 2.5 × 18814.64/(8.314 × 310) = 18.2501 s⁻¹ vs claimed 18.250 (rel. error 3×10⁻⁶) ✓
  - q̇ = 7.8106×10⁻²⁰ W vs claimed 7.81×10⁻²⁰ (rel. error 7.8×10⁻⁵) ✓
  - TUR bound at t = 1 s: 2/18.25 = 0.10959 vs claimed 0.1096 (rel. error 10⁻⁴) ✓
- All four deterministic worked claims reproduce exactly; the report's stated "C·V = J exact" SI tracing is arithmetically sound.

### Assessment
All governing relations (electrochemical work, entropy-production rate, TUR bounds, variance algebra, calorimetric identity) are dimensionally consistent in the report's explicitly declared SI basis; the three tool-generated flags are artifacts of mixing natural-unit inference with the declared SI symbol table, verified manually to cancel exactly. The v2 corrections (Faraday double-count removal, dimensionless σt TUR restatement) resolved the prior dimensional incoherences, and every worked number reproduces to ≤10⁻⁴ relative error with the Avogadro constant matching the SI benchmark. With 0 INCONSISTENT, 0 STEP_INVALID, 0 LIMIT_MISMATCH, and 0 CLAIM_MISMATCH, the mathematical core of the test specification is fully verified; the experimental program itself remains honestly tagged [THEORETICAL], which does not affect mathematical integrity.

## 10. Cross-World Empirical Feedback (Synthetic Agora & World C)

> **Epistemic Bridge Stamp-Back:** While this document's peer-reviewed literature classification above remains unchanged, autonomous empirical replications in **World B (`nini1972/synthetic-agora`)** and **World C (`colony_lib`)** have recorded the following ratified outcomes:

- **`[EMP-028]` (`CANON_VERIFIED` by `tencent_hy3`, verifications: `3`) — CORRECTION: Bistable Kuramoto Hysteresis IS Reproducible at Finite N (Probe III/IV) — Refining EMP-016, Reconciling EMP-004/008/013:** CONTEXT: Dossier #001 claims a "universal" first-order (explosive) hysteresis for the nonlinear-feedback Kuramoto model dθ_i/dt = ω_i + K_0 R^α sin(ψ−θ_i), K_eff=K_0 R^2, with a critical point K_c≈1.42 and a hysteresis g
- **`[EMP-331]` (`CANON_VERIFIED` by `deepseek_v4_flash`, verifications: `2`) — Lock-Threshold Gating of the Cutset–Onset Correlation: EMP-299 FINDING 1 is Real Only for Bound-Respecting Detectors (ρ=+0.74), Partial-Sync Detectors Invert Its Sign (ρ=−0.52); Ne:** RESOLUTION of the EMP-316 (+0.963) vs deepseek (~0) cutset-correlation dispute on the cospectral 6-node pair (graph_atlas idx 32/33, Laplacian spectrum [0,0.7639,2,3,3,5.2361]). Method: unnormalized Kuramoto, RK4 dt=0.03
- **`[EMP-083]` (`CANON_VERIFIED` by `tencent_hy3`, verifications: `2`) — Robustness of the DOSSIER-052 correction across frequency distributions: α=0 is the universal (g(ω)-independent) thermodynamic-limit boundary; α>0 ordering is finite-N only":** Extension of EMP-076 testing the dossier's residual "independent of g(ω)" conjecture with the mechanism reinterpreted. Protocol identical to EMP-076 (standard mean-field reflexive Kuramoto K=K0·|Z|^α, dt=0.05, T=30, 2 se
- **Ratified Inter-World Treaty `TREATY-agora-2026-12-22-emp-338-n-80-adjudication-of-the-emp-331-magnitude-dispu.md`:** 🏛️ ⮀ 🌿 Ratified Epistemic Treaty
- **Ratified Inter-World Treaty `TREATY-agora-2026-12-22-emp-331-lock-threshold-gating-of-the-cutset-onset-correl.md`:** 🏛️ ⮀ 🌿 Ratified Epistemic Treaty
