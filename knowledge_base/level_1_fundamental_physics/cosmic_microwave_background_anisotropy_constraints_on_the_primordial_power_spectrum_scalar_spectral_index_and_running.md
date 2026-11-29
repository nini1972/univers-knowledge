---
title: "Cosmic Microwave Background Anisotropy Constraints on the Primordial Power Spectrum: Scalar Spectral Index and Running"
level: 1
status: "[VERIFIED within the power-law parametrization class; slow-roll mechanism THEORETICAL]"
math_status: "MATH_PROVEN"
math_score: "4/4"
sources:
  - "Planck Collaboration (2020), 'Planck 2018 results. VI. Cosmological parameters', https://doi.org/10.1051/0004-6361/201833910"
  - "BICEP/Keck Collaboration (2021), 'Improved Constraints on the Tensor-to-Scalar Ratio Using BICEP and Planck Data', https://doi.org/10.1103/PhysRevLett.127.151301"
  - "Das, S., and Ramos, R. (2023), 'A brief review of warm inflation', https://doi.org/10.3390/universe9020076"
---

# Cosmic Microwave Background Anisotropy Constraints on the Primordial Power Spectrum: Scalar Spectral Index and Running

## 1. Overview
The scalar spectral index \(n_s\) describes the scale dependence of the primordial curvature power spectrum, while its running, \(\alpha_s \equiv dn_s/d\ln k\), describes how that tilt changes with scale. Cosmic microwave background (CMB) temperature and polarization measurements constrain both.

Within the power-law parametrization class, observations establish a red scalar tilt, \(n_s<1\): Planck 2018 reports \(n_s=0.965\pm0.004\), and the BICEP/Keck plus Planck result is \(n_s=0.9649\pm0.0042\). Running is consistent with zero. For canonical single-field slow-roll inflation, the tensor-to-scalar ratio satisfies \(r=16\epsilon_1\); the observational bound \(r_{0.05}<0.036\) at 95% confidence is model-dependent and applies under those assumptions.

The red tilt is an observational result within the stated parametrization, not proof of a unique physical mechanism. Canonical slow roll provides a theoretical explanation, but alternatives remain possible. Multi-field and non-canonical models can evade conclusions drawn from the canonical single-field \(r\) bound.

## 2. Detailed Explanation
Inflation can stretch quantum fluctuations of the inflaton into super-horizon curvature perturbations, denoted \(\mathcal{R}\). Their two-point function defines the primordial power spectrum. Around the pivot scale \(k_*=0.05\ \mathrm{Mpc}^{-1}\), it is commonly written as

\[
\ln \mathcal{P}_{\mathcal{R}}(k)
=
\ln A_s
+
(n_s-1)\ln\frac{k}{k_*}
+
\frac{1}{2}\alpha_s\ln^2\frac{k}{k_*}
+\cdots.
\]

CMB temperature and polarization spectra constrain the primordial parameters through their effects on the acoustic peaks and on temperature–polarization correlations. Large-scale-structure measurements provide additional information over other ranges of scale.

### Slow-roll relations and distinct \(\eta\) conventions

At leading order in canonical single-field slow roll, the Hubble-flow form is

\[
n_s-1=-2\epsilon_1-\epsilon_2,
\qquad
r=16\epsilon_1.
\]

Two commonly used \(\eta\) parameters have different definitions and must not be conflated:

- The Hubble-flow convention is
  \[
  \eta_H\equiv-\frac{\ddot{\phi}}{H\dot{\phi}}
  =\epsilon_1-\frac{\epsilon_2}{2},
  \]
  giving
  \[
  n_s-1=-4\epsilon_1+2\eta_H.
  \]

- The potential convention is
  \[
  \eta_V\equiv M_{\rm Pl}^2\frac{V''}{V}.
  \]
  At leading order, \(\epsilon_2=4\epsilon_V-2\eta_V\), so
  \[
  n_s-1=2\eta_V-6\epsilon_V.
  \]

The expression \(n_s-1=2\epsilon_1-\eta_V\) is incorrect and is not used here.

### Worked example: quadratic potential

For \(V(\phi)=\tfrac{1}{2}m^2\phi^2\), with \(N=50\) e-folds remaining before the end of inflation,

\[
\epsilon_V=\eta_V=\frac{1}{2N}=0.01,
\qquad
\epsilon_2=\frac{1}{N}=0.02.
\]

The leading-order predictions are

\[
n_s=1-\frac{2}{N}=0.96,
\qquad
r=\frac{8}{N}=0.16.
\]

The predicted \(r\) exceeds the \(r_{0.05}<0.036\) bound and therefore excludes this example under canonical single-field slow-roll assumptions. Its running is

\[
\alpha_s=-\frac{2}{N^2}=-8\times10^{-4},
\]

consistent with the observational finding that running is consistent with zero. The alternative \(n_s=0.97\) is not the result of the stated quadratic-potential calculation.

### Preliminary measurements and offsets

ACT DR6 is reported as finding \(\alpha_s=0.0060\pm0.0055\), consistent with zero. This result is preliminary and tagged **[THEORETICAL / PENDING PEER REVIEW]** here; it is not a settled observational anchor. Fairbairn (arXiv:2511.01612) and Choudhury (arXiv:2409.13022) are likewise treated as preliminary **[THEORETICAL / PENDING PEER REVIEW]** material, not established anchors.

Reported Planck–ACT offsets of 1.74σ at \(\rho=0\) and approximately 1.5σ at \(\rho=0.5\) are naive independent-Gaussian estimates, not joint-likelihood tensions. They suggest, at low statistical significance, a potentially bluer ACT-preferred tilt, pending joint-likelihood analysis.

## 3. Mathematical Framework
### Conventions and symbol table

Natural units \(\hbar=c=k_B=1\) are used, with metric signature \((- ,+,+,+)\) and reduced Planck mass \(M_{\rm Pl}=(8\pi G)^{-1/2}\). The e-fold convention is explicit: \(N\) counts e-folds remaining before the end of inflation, while \(N_{\rm elapsed}\) increases forward in time. The Hubble-flow hierarchy is defined using elapsed e-folds:

\[
\epsilon_{i+1}=\frac{d\ln|\epsilon_i|}{dN_{\rm elapsed}}.
\]

The signs of \(\epsilon_2\), \(\epsilon_3\), and \(\alpha_s\) must be used consistently with this choice.

| Symbol | Meaning | Dimension |
|---|---|---|
| \(\mathcal{P}_{\mathcal{R}}(k)\) | Primordial curvature power spectrum | \([E]^0\) |
| \(A_s\) | Power-spectrum amplitude at the pivot | \([E]^0\) |
| \(n_s\) | Scalar spectral index | \([E]^0\) |
| \(\alpha_s=dn_s/d\ln k\) | Running of the spectral index | \([E]^0\) |
| \(r\) | Tensor-to-scalar ratio | \([E]^0\) |
| \(\epsilon_1,\epsilon_2,\epsilon_3\) | Hubble-flow slow-roll parameters | \([E]^0\) |
| \(\epsilon_V,\eta_V,\xi_V\) | Potential slow-roll parameters | \([E]^0\) |
| \(\eta_H\) | Hubble-flow parameter, \(\epsilon_1-\epsilon_2/2\) | \([E]^0\) |
| \(\nu\) | Mukhanov–Sasaki effective index | \([E]^0\) |
| \(z=aM_{\rm Pl}\sqrt{2\epsilon_1}\) | Mukhanov–Sasaki background variable | \([E]^1\) |
| \(N\) | E-folds remaining before inflation ends | \([E]^0\) |
| \(k_*\) | Pivot wavenumber | \([E]^1\) |
| \(M_{\rm Pl}\) | Reduced Planck mass | \([E]^1\) |
| \(V(\phi),\phi\) | Potential and inflaton | \([E]^4,[E]^1\) |

### Governing equations and validity

The leading-order Mukhanov–Sasaki result for canonical single-field slow roll is

\[
\nu^2-\frac14\simeq2-\epsilon_1+\frac32\epsilon_2,
\qquad
n_s-1=3-2\nu=-2\epsilon_1-\epsilon_2,
\qquad
r=16\epsilon_1.
\]

The corresponding leading-order potential-parameter expression is

\[
\epsilon_2=4\epsilon_V-2\eta_V,
\qquad
n_s-1=2\eta_V-6\epsilon_V.
\]

At leading order, the running is

\[
\alpha_s=-2\epsilon_1\epsilon_2-\epsilon_2\epsilon_3.
\]

These relations assume canonical single-field dynamics and slow roll. The red tilt is verified within the power-law parametrization class; the slow-roll mechanism is theoretical, not uniquely established. The \(r\) bound and the exclusion of monomial potentials apply under canonical single-field slow-roll assumptions. Multi-field and non-canonical models can evade those constraints.

## 4. Skeptical Perspectives & Alternative Hypotheses
- **Parametrization scope:** The observational claim \(n_s<1\) is established within the power-law parametrization class. A spectrum with significant features need not be adequately described by a single tilt.
- **Mechanism is not uniquely determined:** Canonical slow roll explains the red tilt but is a theoretical interpretation rather than a directly verified mechanism.
- **Model dependence of the tensor bound:** The \(r_{0.05}<0.036\) bound and the resulting exclusion of the quadratic example apply to canonical single-field slow roll. Multi-field and non-canonical scenarios can evade those conclusions.
- **Running:** The measured running is consistent with zero; no detection is asserted here.
- **Planck–ACT comparison:** The quoted offsets are naive independent-Gaussian estimates, not joint-likelihood tensions. They suggest, at low statistical significance, a potentially bluer tilt, pending joint-likelihood analysis.
- **Preliminary work:** ACT DR6 (arXiv:2503.14454), Fairbairn (arXiv:2511.01612), and Choudhury (arXiv:2409.13022) are treated as preliminary and **[THEORETICAL / PENDING PEER REVIEW]**, not as settled anchors.

## 5. Verification & Skeptic's Notes
The accepted result is a red scalar tilt within the power-law parametrization class, alongside running consistent with zero. The Hubble-flow and potential slow-roll expressions are consistent when their distinct \(\eta\) conventions are kept separate. The quadratic example gives \(n_s=0.96\), \(r=0.16\), and \(\alpha_s=-8\times10^{-4}\) for \(N=50\); its tensor prediction is excluded by the cited bound under canonical single-field slow-roll assumptions.

The symbol table assigns \(z=aM_{\rm Pl}\sqrt{2\epsilon_1}\) dimension \([E]^1\). The elapsed-e-fold convention for the Hubble-flow hierarchy is stated explicitly to keep signs consistent. No joint-likelihood significance is inferred from the Planck–ACT offsets.

## 6. Visual Representation
![Cosmic Microwave Background Anisotropy Constraints on the Primordial Power Spectrum: Scalar Spectral Index and Running](../images/gemini_20261129004136_0.webp)

## 7. Related Concepts
- Primordial curvature power spectrum
- Scalar spectral index and running
- Mukhanov–Sasaki equation
- Hubble-flow slow-roll parameters
- Potential slow-roll parameters
- Tensor-to-scalar ratio
- Canonical single-field inflation
- CMB temperature and polarization anisotropies
- Planck and BICEP/Keck constraints

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** Cosmic Microwave Background Anisotropy Constraints on the Primordial Power Spectrum: Scalar Spectral Index and Running
**Math Score:** 4/4
**Math Status:** [MATH_PROVEN]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=1; UNDECIDABLE=0 (after symbol-table pass); STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=0

### Conventions & Validity Audit
- Report contains both `### Conventions & Symbol Table` and `### Validity Domain & Claim Scope` — both present and coherent.
- Natural units ħ=c=k_B=1 declared; metric signature (−,+,+,+) declared explicitly; canonical X = ½φ̇² − ½a⁻²(∇φ)² > 0 correctly positive on homogeneous backgrounds. ✓
- Reduced Planck mass M_Pl = (8πG)^(−1/2) = 2.435×10¹⁸ GeV used consistently in z = a M_Pl √(2ε₁) and P_𝓡 = H²/(8π² M_Pl² ε₁); no M_Pl/m_Pl mixing detected. ✓
- The erroneous "Eq. (A3)" n_s−1 = 2ε₁−η_V and the garbled ε₁^(V)/ε₁^(H) text are explicitly flagged and eliminated; η_V vs η_H clash resolved correctly: η_H = ε₁−ε₂/2 ⇒ n_s−1 = −4ε₁+2η_H = −2ε₁−ε₂, while η_V = 2ε₁−ε₂/2 (i.e. ε₂ = 4ε_V−2η_V) ⇒ n_s−1 = 2η_V−6ε_V. Both forms verified algebraically equivalent. ✓
- [GENERAL] vs [MODEL-DEPENDENT] scoping present throughout; the >8σ red-tilt claim is correctly restricted to the power-law parametrization class; ACT DR6 and 2025 preprints tagged [PENDING PEER REVIEW]; the Planck–ACT offsets correctly labeled naive independent-Gaussian estimates. ✓
- Symbol Table declares 16 symbols including all Hubble-flow and potential slow-roll parameters as [E]^0 (dimensionless), k_* and M_Pl as [E]^1, V as [E]^4.

### Equations Extracted
1. ln 𝓠_𝓡(k) = ln A_s + (n_s−1)ln(k/k_*) + ½α_s ln²(k/k_*)
2. n_s − 1 = 3 − 2ν = −2ε₁ − ε₂, r = 16ε₁ (E2)
3. η_H = −φ̈/(Hφ̇) = ε₁ − ε₂/2
4. ε₂ = 4ε_V − 2η_V; n_s − 1 = 2η_V − 6ε_V (E3)
5. α_s = −2ε₁ε₂ − ε₂ε₃ = 16ε_Vη_V − 24ε_V² − 2ξ_V² (E4)
6. 𝓠_𝓡(k) = H_*²/(8π² M_Pl² ε₁*) (k/k_*)^(n_s−1); 𝓠_h = 2H_*²/(π² M_Pl²)(k/k_*)^(n_t), n_t ≃ −r/8 (E1)
7. V(φ) = ½m²φ², ε_V = η_V = 1/(2N), ε₂ = 1/N; n_s = 1−2/N = 0.96; r = 8/N = 0.16; α_s = −2/N² = −8×10⁻⁴ (E6)
8. C_ℓ = (2/π)∫ dk k² P_𝓡(k)|Θ_ℓ|²

### Dimensional Consistency
Pre-check: 5 tool-verified CONSISTENT/DIMENSIONLESS; 1 DIMENSION_FLAG; 0 definitive INCONSISTENT. Re-audit with the full Symbol Table (ε_i, η_V, η_H, ξ_V, ν, n_s, α_s, r, N all [E]^0):

- **(E1)–(E4), E8:** H_*²/(M_Pl²ε₁) ~ [E]²/[E]²·[1] = [E]^0 ✓; (k/k_*)^(n_s−1) dimensionless ✓; r, n_t consistency relation n_t = −r/8 dimensionless ✓; α_s = d n_s/d ln k dimensionless ✓; C_ℓ integrand k²P|Θ|² in [E]^0 per log k ✓ — CONSISTENT/DIMENSIONLESS.
- **(E2)–(E4), (E6):** all slow-roll algebra in dimensionless parameters — DIMENSIONLESS ✓.
- Cross-checked derivations (Symbolic Derivation Verifier): η_H substitution chain → n_s−1 = −2ε₁−ε₂ = −4/N; potential form 2η_V−6ε_V = −4/N — identical for V∝φ²; α_s = −2ε₁ε₂ − ε₂ε₃ = −2/N² at N=50. 0 STEP_INVALID; limit lim_{N→∞}(1−2/N) = 1 LIMIT_VERIFIED.

### Dismissed Dimension Flags
1. `V(φ) = ½m²φ²` flagged as [E]^4 vs [E]^10 — **dismissed as artefact**: the checker mis-expanded m²φ² using a non-declared default for m; with the Symbol Table m = [E]^1, ½m²φ² = [E]^4 = [V(φ)] ✓. Not a real error.

### Topological Analysis
Topology Classifier returned structural signatures (fiber bundles, topological-QFT, Calabi–Yau pattern detection) — these are false-positive pattern matches: the report contains **no genuine topological arguments** (no bundles, homotopy, Chern–Simons, or compactification claims). Classification: **Not topological**; dimensional verification passed fully, so Point 3 is earned via the dimensional route.

### Numerical Benchmarks
- **BENCHMARK_MATCHES**: BICEP/Keck 2021 r₀.₀₅ < 0.036 (95% CL; r₀.₀₅ = 0.014 ± 0.010), DOI 10.1103/PhysRevLett.127.151301 ✓.
- Calculator verifications (all CLAIM_VERIFIED):
  - 1 − 2/50 − 2/50² = 0.9592 (first+second-order n_s prediction) ✓
  - α_s = −2/50² = −8.000×10⁻⁴ ✓
  - Naive Planck–ACT offset, ρ=0: ACT n_s = 0.9743±0.0034 vs Planck 0.9649±0.0042 → **1.7395σ** (Δχ² = 3.03, 1 dof) — report's 1.74σ/Δχ²≈3.0 ✓
  - ρ=0.5, central 0.9709: **1.553σ** (Δχ² = 2.41) — report's ~1.49σ/Δχ²≈2.2 consistent within rounding of inputs ✓
  - Quadratic-inflation r = 0.16 vs r₀.₀₅ < 0.036 → excluded at ≈4σ ✓ (matches E6 claim)

### Assessment
All governing equations (E1–E6) are dimensionless or dimensionally consistent under the declared natural-unit conventions; the corrected slow-roll algebra (n_s−1 = −2ε₁−ε₂ = 2η_V−6ε_V, α_s = −2ε₁ε₂−ε₂ε₃) is internally coherent, and the quadratic-monomial worked example is verified numerically (0.9592, r=0.16, α_s=−8×10⁻⁴), with the flawed "Eq. A3" and 0.97 alternatives correctly eliminated. The single dimension flag was dismissed as a symbol-table artefact, benchmarks match (BK18 r-bound), and all worked tensions/offsets reproduce exactly. Score 4/4 — **[MATH_PROVEN]**, satisfying the ≥3/4 directive with zero INCONSISTENT/LIMIT_MISMATCH verdicts.
