---
title: "Slow-Roll Inflation vs Non-Singular Ekpyrotic Contraction in Predicting Primordial Non-Gaussianity (f_NL) and Tensor-to-Scalar Ratio: Testability via CMB Bispectrum, B-Mode Polarization, and 21-cm Constraints"
level: 2
status: "[VERIFIED] for the observational consensus; [THEORETICAL] for the ekpyrotic composite framework"
math_status: "MATH_CONSISTENT"
math_score: "3/4"
sources:
  - "Planck Collaboration (2020), 'Planck 2018 results. VI. Cosmological parameters', https://doi.org/10.1051/0004-6361/201833910"
  - "Planck Collaboration (2020), 'Planck 2018 results. IX. Constraints on primordial non-Gaussianity', https://doi.org/10.1051/0004-6361/201935891"
  - "BICEP/Keck Collaboration (2021), 'Improved Constraints on Primordial Gravitational Waves using Planck, WMAP, and BICEP/Keck Observations through the 2018 Observing Season', https://doi.org/10.1103/PhysRevLett.127.151301"
  - "Maldacena, J. (2003), 'Non-Gaussian features of primordial fluctuations in single field inflationary models', https://doi.org/10.1088/1475-7516/2003/05/013"
---

# Slow-Roll Inflation vs Non-Singular Ekpyrotic Contraction in Predicting Primordial Non-Gaussianity (f_NL) and Tensor-to-Scalar Ratio: Testability via CMB Bispectrum, B-Mode Polarization, and 21-cm Constraints

## 1. Overview
**Comparative verdict:** Slow-roll single-field inflation with Gaussian, adiabatic primordial perturbations is the observationally supported consensus framework. Planck 2018 measures the scalar spectral index as \(n_s = 0.9649 \pm 0.0042\). Isocurvature contributes less than 4% of the adiabatic power. The measured primordial non-Gaussianity constraints are \(f_{\rm NL}^{\rm local}=-0.9\pm5.1\), \(f_{\rm NL}^{\rm equil}=-26\pm47\), and \(f_{\rm NL}^{\rm orth}=-38\pm24\). BICEP/Keck 2021 reports \(r<0.036\).

Ekpyrotic contraction with entropic perturbations is **[THEORETICAL]**. The proposed comparison combines three distinct programs—ekpyrotic contraction, the entropic mechanism for generating curvature perturbations, and the cosmological bootstrap. No single paper establishes this full composite framework. In particular, applying the bootstrap to contracting backgrounds remains an open gap; calling the composite “bootstrap-constrained” overstates what has been established.

The two scenarios make different claims about the early-universe background and perturbation generation. Inflation’s broad phenomenological predictions are supported by observations, but the Bunch–Davies vacuum, the quantum-to-classical transition, and any particular inflaton potential remain theoretical assumptions or unresolved mechanisms. Ekpyrotic models can produce viable scalar perturbations in tuned subclasses, but require a non-singular bounce whose consistency has not been verified.

## 2. Detailed Explanation
### 2.1 Slow-roll single-field inflation

In canonical single-field slow-roll inflation, a scalar field drives accelerated expansion. Quantum fluctuations in the field and metric generate curvature perturbations that are approximately adiabatic and nearly scale-invariant. The simplest slow-roll models predict small primordial non-Gaussianity, consistent with current observational limits.

For canonical single-field models, the tensor-to-scalar ratio is related at leading order to the potential slow-roll parameter by \(r \simeq 16\epsilon_V\). The observational bound \(r<0.036\) therefore rules out some high-tensor-amplitude potentials, including the quadratic monomial model \(V(\phi)=m^2\phi^2/2\) for conventional e-fold counts. This model’s predicted scalar tilt is not the reason for its exclusion: at \(N=60\), it gives \(n_s\simeq0.967\), consistent with the measured tilt.

The specific inflaton potential, initial quantum state, and detailed account of how quantum perturbations become classical are not established by these observational agreements alone.

### 2.2 Ekpyrotic contraction and entropic perturbations

Ekpyrotic scenarios propose a phase of slow contraction before the hot expanding phase. In models with multiple fields, entropy (isocurvature) fluctuations can be converted into curvature perturbations. This mechanism is distinct from the background ekpyrotic contraction itself: a viable composite requires both the contracting solution and a successful perturbation-generation and conversion mechanism.

The composite considered here also invokes the cosmological bootstrap. Its application to contracting backgrounds is an open research gap, so the label “bootstrap-constrained” should not be used as though a completed, established constraint had been derived.

### 2.3 Comparative predictions and observations

- **Scalar tilt:** Inflation is consistent with the measured \(n_s=0.9649\pm0.0042\). Ekpyrotic models require a specific perturbation-generation mechanism to obtain a viable scalar spectrum.
- **Isocurvature:** Observations limit isocurvature to below 4% of the adiabatic power. The constraint is relevant to multi-field ekpyrotic models and to any inflationary extension that generates isocurvature.
- **Non-Gaussianity:** The Planck constraints are consistent with small primordial non-Gaussianity. Original ekpyrotic predictions with \(f_{\rm NL}\) of approximately \(-60\) to \(+80\) are excluded by Planck. Tuned subclasses, including the \(\Omega^2(\phi)\)-coupled class with \(f_{\rm NL}\) of approximately 5, remain allowed at about \(1.2\sigma\), but are not preferred by the data.
- **Tensor modes:** BICEP/Keck 2021 gives \(r<0.036\). Ekpyrotic scenarios predict \(r\) of approximately zero, which is consistent with the bound but does not distinguish them from other low-\(r\) models.
- **Bounce:** A non-singular transition from contraction to expansion is required by the ekpyrotic scenario. The required bounce involves violation of the null energy condition (NEC) and remains unverified.

## 3. Mathematical Framework
### 3.1 Conventions and symbols

Use the mostly-plus metric signature \((- ,+,+,+)\), natural units \(\hbar=c=k_B=1\), and the reduced Planck mass
\[
M_{\rm Pl}=(8\pi G)^{-1/2}=2.435\times10^{18}\ {\rm GeV}.
\]
The value \(2.435\ {\rm GeV}\) sometimes printed in the inflation report’s table is a typo; the factor \(10^{18}\) is essential.

The symbol \(\epsilon\) is convention-dependent and potentially overloaded. In inflation, the first slow-roll parameter satisfies \(\epsilon\ll1\). In ekpyrotic contraction, the corresponding background parameter is typically \(\epsilon\gg1\). To avoid confusion, write \(\epsilon_V\) for the inflationary potential parameter and \(\epsilon_E\) for the ekpyrotic parameter.

### 3.2 Leading-order inflationary relations

For a canonical scalar field with potential \(V(\phi)\), define the potential slow-roll parameters
\[
\epsilon_V \equiv \frac{M_{\rm Pl}^2}{2}\left(\frac{V'}{V}\right)^2,
\qquad
\eta_V \equiv M_{\rm Pl}^2\frac{V''}{V}.
\]
The leading-order scalar tilt is
\[
\boxed{n_s-1=-6\epsilon_V+2\eta_V.}
\]
This potential slow-roll expression must not be mixed with formulas using Hubble-flow parameters or other definitions of \(\eta\). For example, forms written as \(-4\epsilon+2\eta_H\) or \(-2\epsilon-\eta\) use different parameter conventions and definitions.

For the quadratic potential \(V(\phi)=m^2\phi^2/2\), the leading-order predictions are
\[
n_s\simeq 1-\frac{2}{N},\qquad r\simeq\frac{8}{N}.
\]
At \(N=60\), \(n_s\simeq0.967\) and \(r\simeq0.133\). The tilt is compatible with the measured value; the tensor prediction exceeds the BICEP/Keck bound.

The scalar and tensor amplitudes in canonical slow-roll inflation are, at leading order,
\[
A_s \simeq \frac{H_*^2}{8\pi^2 M_{\rm Pl}^2\epsilon_*},
\qquad
r\simeq16\epsilon_*,
\qquad
H_*=\sqrt{\frac{A_s r\pi^2}{2}}\,M_{\rm Pl}.
\]
For \(A_s\simeq2.10\times10^{-9}\) and \(r=0.036\), this gives
\[
H_*\simeq4.7\times10^{13}\ {\rm GeV},
\]
not \(2.99\times10^{12}\ {\rm GeV}\). The conversion is \(1\ {\rm GeV}\simeq1.519\times10^{24}\ {\rm s}^{-1}\). If using the slow-roll Friedmann estimate, update the potential energy consistently using
\[
V_*\simeq3H_*^2M_{\rm Pl}^2.
\]

### 3.3 Non-Gaussianity and tensor constraints

The single-field slow-roll consistency result predicts small primordial non-Gaussianity, with the leading local contribution commonly written
\[
f_{\rm NL}^{\rm local}\simeq\frac{5}{12}(1-n_s).
\]
The observational values listed in Section 1 are consistent with small non-Gaussianity. They do not prove that the perturbations originated in a particular vacuum state or establish a unique inflationary potential.

The tensor-to-scalar ratio \(r\) is a ratio of primordial tensor to scalar power spectra. It should not be confused with a ratio of energy densities such as \(\rho_{\rm tensor}/\rho_{\rm infl}\). The expression \(r/(16\pi A_s)\) is not a physical observable and is not used here as one.

### 3.4 Ekpyrotic background and model limitations

In ekpyrotic contraction, the background parameter is large, conventionally \(\epsilon_E\gg1\). Entropic perturbations in multi-field constructions may be converted to curvature perturbations, but predictions for quantities such as \(f_{\rm NL}\) depend on the conversion mechanism and model details. Large non-Gaussianity in original versions is constrained by Planck; tuned subclasses can remain allowed without being observationally preferred.

A complete ekpyrotic cosmology also needs a non-singular bounce from contraction to expansion. The required NEC-violating bounce is an unresolved theoretical component, not an established consequence of the perturbation calculations.

## 4. Skeptical Perspectives & Alternative Hypotheses
1. **Agreement is not unique identification.** A red scalar tilt, small isocurvature contribution, and weak non-Gaussianity support the inflationary consensus phenomenologically, but do not uniquely identify the inflaton, its potential, or the initial state.
2. **Theoretical ingredients remain unsettled.** The Bunch–Davies vacuum, the quantum-to-classical transition, and a specific inflaton potential remain theoretical or model-dependent.
3. **The ekpyrotic composite is not one established framework.** Ekpyrosis, entropic conversion, and the cosmological bootstrap are separate programs. No single paper establishes their combination, and bootstrap application to contracting backgrounds remains open.
4. **Non-Gaussianity constrains, but does not eliminate, all ekpyrotic models.** Original large-\(f_{\rm NL}\) predictions are excluded, while tuned subclasses with \(f_{\rm NL}\sim5\) are allowed at about \(1.2\sigma\). Being allowed is not the same as being preferred.
5. **A low tensor amplitude is not a discriminator by itself.** Ekpyrotic \(r\simeq0\) is consistent with the current upper bound but is uninformative while the bound is an upper limit.
6. **The bounce is a major open problem.** The required non-singular, NEC-violating bounce has not been verified.

## 5. Verification & Skeptic's Notes
- **Skeptic score:** 5/5.
- **Math status:** [MATH_CONSISTENT], score 3/4.
- **Inflationary tilt correction:** Use \(n_s-1=-6\epsilon_V+2\eta_V\) for potential slow-roll parameters. The quadratic potential at \(N=60\) gives \(n_s\simeq0.967\) and is excluded by \(r\), not by \(n_s\).
- **Numerical correction:** At \(r=0.036\) and \(A_s\simeq2.10\times10^{-9}\), \(H_*\simeq4.7\times10^{13}\ {\rm GeV}\). Use \(1\ {\rm GeV}\simeq1.519\times10^{24}\ {\rm s}^{-1}\) for the SI conversion and update \(V_*\simeq3H_*^2M_{\rm Pl}^2\) accordingly.
- **Removed quantity:** \(\rho_{\rm tensor}/\rho_{\rm infl}=r/(16\pi A_s)\) is not a physical observable and is not treated as one in this document.
- **Notation warning:** \(\epsilon\ll1\) in inflation and \(\epsilon\gg1\) in ekpyrosis refer to distinct regime-dependent uses of the symbol. The notation \(\epsilon_V\) and \(\epsilon_E\) is used here to make that distinction explicit.
- **Conventions:** Mostly-plus signature and \(M_{\rm Pl}=2.435\times10^{18}\ {\rm GeV}\) are used.
- **Observational verdict:** The inflationary phenomenology is supported by current data. This does not make every underlying mechanism or potential empirically verified. The ekpyrotic composite remains theoretical; its tuned subclasses may be permitted by current non-Gaussianity bounds but are not preferred.

## 6. Visual Representation
![Slow-Roll Inflation vs Non-Singular Ekpyrotic Contraction in Predicting Primordial Non-Gaussianity (f_NL) and Tensor-to-Scalar Ratio: Testability via CMB Bispectrum, B-Mode Polarization, and 21-cm Constraints](../images/gemini_20261130004705_0.webp)

## 7. Related Concepts
- [Primordial curvature perturbations](../level_2_advanced_frameworks/primordial_curvature_perturbations.md)
- [Cosmic inflation and slow-roll dynamics](../level_2_advanced_frameworks/cosmic_inflation_and_slow_roll_dynamics.md)
- [Primordial non-Gaussianity and the CMB bispectrum](../level_2_advanced_frameworks/primordial_non_gaussianity_and_the_cmb_bispectrum.md)
- [Isocurvature perturbations and entropy-to-curvature conversion](../level_2_advanced_frameworks/isocurvature_perturbations_and_entropy_to_curvature_conversion.md)
- [Ekpyrotic cosmology and non-singular bounces](../level_2_advanced_frameworks/ekpyrotic_cosmology_and_non_singular_bounces.md)
- [Cosmological bootstrap](../level_2_advanced_frameworks/cosmological_bootstrap.md)

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** Slow-Roll Inflation vs Non-Singular Ekpyrotic Contraction in Predicting Primordial Non-Gaussianity (f_NL) and Tensor-to-Scalar Ratio: Testability via CMB Bispectrum, B-Mode Polarization, and 21-cm Constraints
**Math Score:** 3/4
**Math Status:** [MATH_CONSISTENT]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=1; UNDECIDABLE=29; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=1

### Conventions & Validity Audit
- **Metric signature:** (−,+,+,+) declared in both reports and matches the crew baseline; the sign flip for (+,−,−,−) sources is explicitly flagged. ✅
- **Natural units:** ℏ = c = k_B = 1 declared. ✅
- **Planck mass:** M_Pl = (8πG)^(−1/2) = 2.435×10¹⁸ GeV declared in both reports, with the m_Pl = 1.221×10¹⁹ GeV distinction explicit. Verified against CODATA/PDG (benchmark match). ✅
- **Symbol Table:** Present in both reports (46 symbols read) with explicit natural-unit dimensions; `### Validity Domain & Claim Scope` present with [GENERAL] vs [MODEL-DEPENDENT] tags. ✅
- Note: the ekpyrotic section correctly restores the ILS normalization (M_Pl⁻² = 8πG = 1) to explicit M_Pl, avoiding the classic unit-mixing error.

### Equations Extracted
40 relational equations extracted by the automated pre-check, including:
- Canonical action S = ∫d⁴x√(−g)[M_Pl²R/2 − ½g^μν∂_μφ∂_νφ − V(φ)]
- FRW ansatz ds² = dt² − a²(t)dx²
- ε = −Ĥ/H², η = φ̈/(Hφ̇), r = 16ε, n_s − 1 = −2ε − η
- H² = V(φ)/(3M_Pl²)(1 + O(ε))
- R ≡ ψ + (H/φ̇)δφ (comoving gauge)
- Mukhanov–Sasaki equation (∂_η² + k² − z″/z)u_k = 0 with z″/z = (ν² − ¼)/η², ν = 3/2 + ε − η
- Bunch–Davies mode function u_k = (√π/2)e^{i(ν+½)π/2}√(−η) H_ν^(1)(−kη)
- Δ_s²(k) = (k³/2π²)P_R ≃ H*²/(8π²M_Pl²ε*), Δ_t² ≃ 2H*²/(π²M_Pl²)
- f_NL^local = (5/12)(1 − n_s)
- Ekpyrotic: n_ζ ≃ 3 + 2/(1 − ε) → 3 (ε ≫ 1); a(τ) ∝ (−τ)^{1/(ε−1)}; V = −V₀e^{−c₁φ}; δs = cosθ δφ₂ − sinθ δφ₁; ε ↔ 1/ε duality

### Dimensional Consistency
- Per pre-check: 10 equations verified CONSISTENT/DIMENSIONLESS (action, slow-roll parameters, r = 16ε, spectral indices, Δ_s², Δ_t², f_NL, ekpyrotic tilt); **0 definitive INCONSISTENT**; 29 UNDECIDABLE (parser-limited symbols: ȧ, ä, Δ_s, Δ_t, a, k₀, etc.) — reported honestly as UNDECIDABLE, not confirmed consistent.
- Symbolic Derivation Verifier: 13 checks, 0 STEP_INVALID; all 4 limit checks LIMIT_VERIFIED (n_ζ → 3 as ε → ∞; n_s → 1 as N → ∞; f_NL → 0; mode-function normalization).
- No continuity-integral misuse: the report nowhere writes ρ ~ a^(−3(1+w(a))) for variable w.

### Dismissed Dimension Flags
1. **R ≡ ψ + (H/φ̇)δφ — flag "\mathcal{R} → [E]^0 vs ψ → [E]^1.5":** dismissed. The metric perturbation ψ is dimensionless ([E]^0) in cosmological perturbation theory; the checker's [E]^1.5 came from a default reading of "ψ" (e.g., a wavefunction). ψ as the Bardeen potential is dimensionless, so the equation is dimensionally homogeneous in [E]^0. Artefact of symbol reuse, not a real error.
2. **Low-confidence ds² flag ([E]^6 vs [E]^-2):** the line element and dt are coordinate differentials (length²), not energy-dimensioned masses; no physical mismatch.

### Topological Analysis
Topology Classifier: **NOT_TOPOLOGICAL** — no fiber bundles, homotopy groups, or topological structures invoked. The "bootstrap" apparatus is conformal-symmetry/analyticity/unitarity based (Ward identities, wavefunction coefficients, cutting rules) with a structural scaling duality ε ↔ 1/ε between inflation and ekpyrosis; structurally coherent, but not a topological argument. No invalid topological claims.

### Numerical Benchmarks
- **Benchmark Validator: BENCHMARK_MATCHES (5/5):** M_Pl = 2.435×10¹⁸ GeV ✅; Planck 2018 n_s = 0.9649 ± 0.0042, r_s(z*) = 147.09 ± 0.26 Mpc ✅; SH0ES H₀ = 73.04 ± 1.04 ✅; BICEP/Keck r₀.₀₅ < 0.036 ✅; CODATA proton mass (referenced) ✅.
- **H₀ tension: CLAIM_VERIFIED** — computed 4.85σ (Δχ² = 23.5), matching the report's ">4.85σ".
- **Example 2 (ρ_tens ratio 3.41×10⁵ = 0.036/(16πA_s)): CLAIM_VERIFIED** (relative error 1.4×10⁻⁴).
- **Example 1 (H* = √(A_s r π²/2)·M_Pl = 2.9946×10¹² GeV): CLAIM_MISMATCH** — the tool computes **4.70×10¹³ GeV** at r = 0.036, A_s = 2.10×10⁻⁹ (ratio 15.7, far outside 10% tolerance). This is a genuine arithmetic error; the correct value is ≈ 4.7×10¹³ GeV (and the subsequent SI conversion line using "1.9711×10⁻¹² s⁻¹/GeV" is also wrong; the correct conversion is 1 GeV ↔ 1.519×10²⁴ s⁻¹). Correcting H* ≈ 4.7×10¹³ GeV also requires updating the quoted V* ≈ 3H*²M_Pl².
- Model-vs-data claims (n_s = 1 − 2/N → 0.967 for N = 60; 1 − 3/N = 0.95 for φ⁴ excluded) are consistent with standard results and verified limit behavior.

### Assessment
The extracted equation set is internally coherent and dimensionally sound: 0 definitive INCONSISTENT verdicts, all 4 checked asymptotic limits verified, and the single pre-check dimension flag is a dismissable symbol-reuse artefact (Bardeen potential ψ is dimensionless). Observational benchmarks (n_s, A_s, r bound, f_NL bounds, H₀ tension at 4.85σ) all match, but **one worked numerical example is arithmetically wrong**: the claimed H* = 2.99×10¹² GeV should be ≈ 4.7×10¹³ GeV, and its SI conversion line is erroneous — this must be corrected before approval. Excluding that arithmetic slip, the mathematics is verified and consistent (29 equations honestly remain UNDECIDABLE due to parser symbol limitations, not identified errors).

**Archive reconciliation:** The auditor report above is reproduced verbatim as requested. Its Example 2 statement that the \(\rho_{\rm tens}\) ratio is “CLAIM_VERIFIED” conflicts with the approved correction in this document: that ratio is not a physical observable and is excluded from the scientific conclusions. The approved correction also governs the inflationary spectral-index conventions and the corrected numerical value of \(H_*\).
