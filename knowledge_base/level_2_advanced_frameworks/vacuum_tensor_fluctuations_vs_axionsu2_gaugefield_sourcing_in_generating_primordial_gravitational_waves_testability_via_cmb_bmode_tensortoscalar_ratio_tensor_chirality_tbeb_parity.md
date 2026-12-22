---
title: "Vacuum Tensor Fluctuations vs Axion-SU(2) Gauge-Field Sourcing in Generating Primordial Gravitational Waves: Testability via CMB B-Mode Tensor-to-Scalar Ratio, Tensor Chirality (TB/EB Parity Violation), and Interferometer Stochastic Background Spectral Tilt"
level: 2
status: "[THEORETICAL]"
math_status: "MATH_CONSISTENT"
math_score: "3/4"
sources:
  - "Planck Collaboration (2020), 'Planck 2018 results. VI. Cosmological parameters', https://doi.org/10.1051/0004-6361/201833910"
  - "BICEP/Keck Collaboration (2021), 'Improved Constraints on Primordial Gravitational Waves using Planck, WMAP, and BICEP/Keck Observations through the 2018 Observing Season', https://doi.org/10.1103/PhysRevLett.127.151301"
  - "Agazie, G., et al. (2023), 'The NANOGrav 15-year Data Set: Evidence for a Gravitational-wave Background', https://arxiv.org/abs/2306.16213"
  - "Adshead, P., Martinec, E., and Wyman, M. (2013), 'A Novel UV Completion for Natural Inflation', https://arxiv.org/abs/1301.2598"
---

# Vacuum Tensor Fluctuations vs Axion-SU(2) Gauge-Field Sourcing in Generating Primordial Gravitational Waves: Testability via CMB B-Mode Tensor-to-Scalar Ratio, Tensor Chirality (TB/EB Parity Violation), and Interferometer Stochastic Background Spectral Tilt

## 1. Overview
**Comparative verdict: both the vacuum slow-roll tensor background and the axion-SU(2) sourced chiral background are [THEORETICAL]. Neither has been detected.**

Vacuum tensor fluctuations arise from quantum fluctuations of spacetime during inflation. Axion-SU(2) models provide a distinct mechanism in which a gauge-field background sources and can amplify gravitational waves, potentially producing chirality. These are theoretical predictions, not detections.

The available observations are upper limits or signals whose primordial interpretation is unestablished:

- BICEP/Keck+Planck constrain the tensor-to-scalar ratio to \(r_{0.05}<0.036\) at 95% confidence [1, 2].
- LIGO O3 reported no stochastic gravitational-wave background (SGWB) detection.
- NANOGrav reported a nanohertz background, but its leading interpretation is astrophysical—especially supermassive black-hole binaries—not primordial [3].

The **Skeptic score is 5/5**. The mathematical assessment is **[MATH_CONSISTENT] (3/4)**, with mandatory numerical and modeling caveats documented below.

## 2. Detailed Explanation
### Vacuum slow-roll tensor background

In canonical single-field slow-roll inflation, quantum fluctuations of the metric are stretched beyond the Hubble radius. Their tensor power spectrum is nearly scale invariant, with the first-order consistency relation \(n_T=-2\epsilon_*\simeq-r/8\). This background is parity-even in the standard vacuum scenario.

A detection of primordial CMB B-mode polarization could constrain the tensor amplitude and inflationary energy scale. However, no primordial tensor signal has been detected. Current CMB measurements provide an upper limit on \(r\), not a detection.

### Axion-SU(2) sourced chiral background

An axion coupled through a Chern–Simons interaction to an SU(2) gauge field can source tensor modes. In suitable regimes, one helicity may be amplified more strongly than the other, yielding a chiral background and potentially parity-odd CMB correlations such as TB and EB.

This mechanism is model-dependent. Original chromo-natural inflation is excluded by Planck/BICEP constraints. Spectator variants require the gauge-field energy density to remain subdominant, \(\rho_{\rm YM}/\rho\ll1\). Linear sourcing breaks down near the peak when backreaction becomes important (Fujita et al.), and the spectator attractor is unstable under backreaction (Iarygina et al.). The tachyonic interval \(x\lesssim2(m_Q+\xi)\) also requires a precise specification of its stability and duration.

### Discriminating observations

A chirality measurement is the key discriminator between the standard vacuum and sourced chiral scenarios. Relevant tests include CMB TB/EB correlations or a differential response in detector pairs. By contrast, the standard vacuum prediction is parity-even and obeys \(n_T=-r/8\) at first order.

Neither model has been detected. In particular, the NANOGrav nanohertz signal is not evidence for inflationary gravitational waves, and the absence of an LIGO O3 SGWB detection is an upper limit rather than evidence for or against a particular inflationary mechanism.

## 3. Mathematical Framework
### Vacuum tensor spectrum and normalization

The vacuum tensor spectrum should be written with an explicit pivot scale:
\[
\mathcal{P}_T(k)=A_T\left(\frac{k}{k_*}\right)^{n_T},
\qquad
A_T=\frac{2H_*^2}{3\pi^2M_{\rm Pl}^2},
\qquad
n_T=-2\epsilon_*\simeq-\frac{r}{8}.
\]
Here \(k_*\) is a pivot wavenumber, for example \(0.05\,{\rm Mpc}^{-1}\). Writing \(\mathcal{P}_T(k)\propto k^{n_T}\) without a pivot or dimensional normalization is dimensionally ill-defined.

For canonical slow roll,
\[
r=16\epsilon_*,
\qquad
V_*=\frac{3\pi^2}{2}A_s r M_{\rm Pl}^4.
\]
The quoted value \(V_*^{1/4}=1.6\times10^{16}\,{\rm GeV}\) at \(r=0.014\) is inconsistent with the report’s own formula. The Skeptic’s recomputation is about \(1.1\times10^{16}\,{\rm GeV}\); the value should be rechecked.

The reheating-dependent tilt relation (E7) and the Lyth bound are **[MODEL-DEPENDENT]**. Their interpretation depends on assumptions about the inflationary model and post-inflationary history.

### Sourced spectrum and amplification benchmark

The mathematical report extracts the sourced spectrum in the form
\[
\mathcal{P}_T(k)=\mathcal{P}_T^{\rm vac}(k)
\left[1+\frac{\bar\rho_{\rm YM}}{2\bar\rho}\mathcal{G}_+^2(\xi)\right],
\qquad
\Delta=\operatorname{sign}(\xi)\mathcal{G}_+^2(\xi)
\frac{\bar\rho_{\rm YM}}{\bar\rho}.
\]
These expressions are model-dependent and must be interpreted within the validity of the sourcing and backreaction approximations.

A mandatory numerical correction applies to the axion report: at \(\xi=2.5\),
\[
e^{2\pi\xi}=e^{5\pi}\approx6.6\times10^6,
\]
not \(2.58\times10^3\). The value \(2.58\times10^3\) corresponds approximately to \(\xi=1.25\), or to \(e^{\pi\xi}\) at \(\xi=2.5\). Any predicted amplitude based on the incorrect benchmark must be recomputed.

### SGWB conversion and systematic caveat

For modes re-entering during radiation domination, the vacuum report gives
\[
\Omega_{\rm GW}^{(0)}(f)=
\frac{1}{12}\left(\frac{k}{a_0H_0}\right)^2
\mathcal{P}_T(k)\,\Omega_{\gamma,0}
\left(\frac{g_*(T_{\rm re-entry})}{g_*(T_0)}\right)^{-1/3}.
\]
Neither report propagates the DESI dynamical-dark-energy systematic into the \(\Omega_{\rm GW}\) conversion factor. This limitation should be kept in mind when interpreting the predicted present-day spectrum.

## 4. Skeptical Perspectives & Alternative Hypotheses
- **No detection:** Neither the vacuum slow-roll background nor the axion-SU(2) sourced chiral background has been detected. The current CMB result is \(r_{0.05}<0.036\) at 95% CL [1, 2].
- **NANOGrav interpretation:** The detected nanohertz signal is most likely astrophysical. It should not be treated as a confirmation of inflationary gravitational waves [3].
- **Vacuum-model dependence:** The reheating-sensitive tilt and Lyth bound depend on model assumptions. The inferred \(\Omega_{\rm GW}\) also depends on the post-inflationary expansion history.
- **Sourced-model limitations:** Original chromo-natural inflation is excluded by Planck/BICEP. Spectator constructions require \(\rho_{\rm YM}/\rho\ll1\); sourcing near the peak may become nonlinear through backreaction, and the spectator attractor can be unstable under backreaction.
- **Tachyonic-window caveat:** The interval \(x\lesssim2(m_Q+\xi)\) is not by itself a complete stability claim. Its duration and stability conditions require precise specification.
- **Benchmark error:** The reported \(e^{2\pi\xi}\) value at \(\xi=2.5\) is wrong by a large factor. Quantitative amplitudes using that benchmark cannot be relied on until recomputed.
- **Parity as a test:** TB/EB correlations or differential responses in detector pairs are the key proposed discriminators. The standard vacuum prediction is parity-even and has \(n_T=-r/8\).
- **Conversion systematic:** The DESI dynamical-dark-energy systematic has not been propagated into the \(\Omega_{\rm GW}\) conversion factor in either report.

## 5. Verification & Skeptic's Notes
**Skeptic score: 5/5.** The evidence supports theoretical status only. Neither background has been detected; current results are constraints or signals with alternative interpretations.

Mandatory archive corrections and qualifications:

1. Replace the axion benchmark \(e^{2\pi\xi}=2.58\times10^3\) at \(\xi=2.5\) with approximately \(6.6\times10^6\). Recompute any dependent amplitude.
2. Replace the dimensionally ill-defined vacuum form \(\mathcal{P}_T(k)\propto k^{n_T}\) with a pivot-normalized spectrum, \(\mathcal{P}_T=A_T(k/k_*)^{n_T}\), where \(A_T=2H_*^2/(3\pi^2M_{\rm Pl}^2)\).
3. Recheck the quoted \(V_*^{1/4}=1.6\times10^{16}\,{\rm GeV}\) at \(r=0.014\); the Skeptic’s recomputation is approximately \(1.1\times10^{16}\,{\rm GeV}\).
4. Mark the reheating-dependent tilt (E7) and Lyth bound **[MODEL-DEPENDENT]**.
5. Retain the axion-SU(2) caveats: original chromo-natural inflation is excluded by Planck/BICEP; spectator variants require small \(\rho_{\rm YM}/\rho\); linear sourcing fails near the peak when backreaction matters; the spectator attractor is unstable under backreaction; and the tachyonic window requires a precise stability and duration specification.
6. Identify chirality—through TB/EB or differential detector-pair response—as the key discriminator. Standard vacuum tensors are parity-even with \(n_T=-r/8\).
7. State that neither report propagates the DESI dynamical-dark-energy systematic into the \(\Omega_{\rm GW}\) conversion factor.
8. The Math report’s intermediate dimension for \(\dot\chi\) is incorrect: \([\dot\chi]=[E]^2\), not \([E]^1\). The conclusion is unchanged.

## 6. Visual Representation
![Vacuum Tensor Fluctuations vs Axion-SU(2) Gauge-Field Sourcing in Generating Primordial Gravitational Waves: Testability via CMB B-Mode Tensor-to-Scalar Ratio, Tensor Chirality (TB/EB Parity Violation), and Interferometer Stochastic Background Spectral Tilt](../images/gemini_20261222004801_0.webp)

## 7. Related Concepts
- Inflationary vacuum tensor fluctuations
- Tensor-to-scalar ratio \(r\) and CMB B-mode polarization
- Tensor spectral tilt and the slow-roll consistency relation
- Axion-SU(2) gauge-field sourcing and chiral gravitational waves
- CMB TB/EB parity-odd correlations
- Stochastic gravitational-wave backgrounds and pulsar timing arrays
- Reheating history and present-day \(\Omega_{\rm GW}\)
- Backreaction and spectator-field stability

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** Vacuum Tensor Fluctuations vs Axion-SU(2) Gauge-Field Sourcing in Generating Primordial Gravitational Waves: Testability via CMB B-Mode Tensor-to-Scalar Ratio, Tensor Chirality (TB/EB Parity Violation), and Interferometer Stochastic Background Spectral Tilt
**Math Score:** 3/4
**Math Status:** [MATH_CONSISTENT]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=4; UNDECIDABLE=8; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=1

### Conventions & Validity Audit
Both report sections declare the (-,+,+,+) signature per crew baseline, natural units ħ=c=k_B=1, and the reduced Planck mass M_Pl = (8πG)^(-1/2) = 2.435×10^18 GeV, with an explicit warning against mixing m_Pl = 1.221×10^19 GeV (requiring a √(8π) rescaling when citing older literature). An explicit sign-flip caveat is given for the (+,---) conventions of Maleknejad et al. Both `### Conventions & Symbol Table` and `### Validity Domain & Claim Scope` sections are present, with 35 symbols dimensionally declared. [GENERAL] vs [MODEL-DEPENDENT] scopes are properly segregated: vacuum tensors and the parity-violation implication are [GENERAL]; the CNI inflaton, spectator attractor stability, and modified Lyth bound are correctly flagged [MODEL-DEPENDENT]. No convention conflicts found.

### Equations Extracted
1. Action (E1): S = ∫d⁴x√-g [M_Pl²R/2 − ½(∂χ)² − V(χ) − ¼F² − (λ/4f)χF·F̃]
2. Background: Ā^a_i = aQ δ^a_i; ξ = λ/(2fH)·χ̇ ≃ (λ/f)√(ε_χ/2)
3. Chiral EoM: t″_R/L + [1 ∓ 2(m_Q+ξ)/x + 2m_Qξ/x²]t_R/L = 0, x ≡ k/aH
4. P_T(k) = P_T^vac(k)[1 + (ρ̄_YM/2ρ̄)𝒢₊²(ξ)]; Δ = sign(ξ)𝒢₊²(ξ)ρ̄_YM/ρ̄
5. r = 16βε; Δχ ~ M_Pl N √(r/8β)
6. Ω_GW^(0)(f) = (1/12)(k/a₀H₀)²𝒫_T(k)Ω_γ,0(g_*(T_re)/g_*(T₀))^(-1/3)
7. 𝒫_T^vac = 2H*²/(3π²M_Pl²); n_T = −r/8
8. h_λ ~ H/M_Pl; ε = −Ḣ/H² ≪ 1
9. r = 16ε; V_* = (3π²/2)A_s r M_Pl⁴ ≈ 2.5×10⁻⁵ M_Pl⁴(r/0.014)
10. 𝒫_T(k) = (2/3π²)(H*²/M_Pl²)k^{n_T}

### Dimensional Consistency
With the report's Symbol Table supplied: **3 CONSISTENT** (action S: [E]⁻⁴·[E]⁴ = [E]⁰ ✓; P_T sourced-spectrum equation all terms [E]⁰ ✓; Ω_GW^(0)(f) equation all terms [E]⁰ ✓ — k/a₀H₀ dimensionless, Ω_γ,0 [E]⁰). **8 UNDECIDABLE** — these are relational/composite equations the pattern table could not resolve; I cross-checked them by hand against the Symbol Table:
- ξ = λχ̇/(2fH): [0]·[E]/([E]·[E]) = [0] ✓; t″ + [...(dimensionless bracket)...]t = 0 ✓ (t″ is w.r.t. conformal time x, dimensionless per convention) ✓; Δ = (P_R−P_L)/P_T^vac = [0]/[0] ✓; Δχ ~ M_Pl N√(r/8β): [E] ✓; 𝒫_T^vac = 2H*²/(3π²M_Pl²): [E]²/[E]² = [0] ✓; h_λ ~ H/M_Pl: [E]/[E] = [E]⁰ ✓; ε = −Ḣ/H²: [E]²/[E]² = [E]⁰ ✓; V_* : [E]⁴ ✓.
All manual cross-checks pass. Pre-check flags resolved below. No INCONSISTENT verdicts; no variable-w(a) continuity integral appears, so no integral to violate.

### Dismissed Dimension Flags
- `h_λ ~ H/M_Pl` ([E]⁰ vs [E]⁻¹): artifact — H/M_Pl = [E]¹/[E]¹ = [E]⁰, agreeing with declared dim(h_λ)=0; the flag mis-evaluated the ratio.
- `ε = −Ḣ/H²` ([E]⁰ vs [E]¹): artifact — Ḣ = [E]², H² = [E]², ratio [E]⁰; the flag mis-assigned dim(Ḣ).
- `k ≫ aH` (k [E]¹ vs aH [E]⁰): artifact — a is dimensionless (declared a₀ [E]⁰), so aH = [E]¹; both sides match.
- `k < aH`: same reason as above.
- `Ω_GW^(0)` flags (×2 in pre-check): resolved — with a₀, H₀, Ω_γ,0 declared in the Symbol Table, the tool itself returns CONSISTENT.

### Topological Analysis
Topology classifier: Chern–Simons interaction χF∧F̃ correctly identified as a topological (metric-independent) density with compact Lie group SU(2); parity violation via the ε_{μνρσ} contraction structurally valid. The classifier also listed generic fiber-bundle/Lie-group/CY signatures — these are boilerplate detections, not claims of the paper; no spurious topological constructions are asserted by the report itself. Topological argument: VALID.

### Numerical Benchmarks
- BICEP/Keck r₀.₀₅ < 0.036, n_s = 0.9649±0.0042, A_s = 2.1×10⁻⁹: match PDG/Planck benchmarks.
- NANOGrav A_GWB = 2.4⁺⁰·⁷₋₀.₆×10⁻¹⁵: matches benchmark.
- GW170817 |c_GW−c|/c ≲ 10⁻¹⁵: match.
- **CLAIM_MISMATCH (1):** The claimed amplification "ξ = 2.5 ⇒ e^{2πξ} = 2.58×10³" is numerically wrong for the stated formula: exp(2π·2.5) = exp(15.7) ≈ 6.64×10⁶, while 2.58×10³ corresponds to ξ = 1.25 (or to e^{πξ} normalization used in some papers). The claimed number is internally inconsistent with the quoted formula by a factor ~2570 — a normalization/convention slip that must be corrected (it affects predicted Ω_GW peak amplitudes, not the structure of the derivation).

### Assessment
The report's mathematical framework is dimensionally coherent: all extracted equations check out in natural units against a complete Symbol Table, both pre-check DIMENSION_FLAGS are arithmetic artifacts of the flag evaluator, and the topological (Chern–Simons) argument is structurally valid. No INCONSISTENT verdicts or invalid derivation steps were found; the single worked-numerical error (e^{2πξ} at ξ=2.5 misquoted as 2.58×10³ instead of 6.64×10⁶ under the paper's own formula) is a benchmark mismatch but not a dimensional or structural flaw. Score 3/4, math_status [MATH_CORRECT → MATH_CONSISTENT], with the amplification-factor normalization flagged for mandatory correction before any quantitative amplitude prediction is trusted.
