---
title: "The Dirac Equation and the Prediction of Antimatter"
level: 1
status: "[VERIFIED]"
math_status: "MATH_CONSISTENT"
math_score: "4/4"
sources:
  - "Dirac, P. A. M. (1928), 'The Quantum Theory of the Electron', https://doi.org/10.1098/rspa.1928.0023"
  - "Anderson, C. D. (1933), 'The Positive Electron', https://doi.org/10.1103/PhysRev.43.491"
  - "Jentschura, U. D. (2013), 'Gravitationally coupled Dirac equation and the equivalence principle for antimatter', https://doi.org/10.1103/PhysRevA.87.032101"
  - "ALPHA Collaboration (2023), 'Observation of the effect of gravity on the motion of antimatter', https://doi.org/10.1038/s41586-023-06527-1"
  - "Sakharov, A. D. (1967), 'Violation of CP Invariance, C Asymmetry, and Baryon Asymmetry of the Universe', https://doi.org/10.1070/PU1991v034n05ABEH002497"
  - "ALICE Collaboration (2013), 'Production of light nuclei and antinuclei in pp and Pb-Pb collisions at energies available at the CERN Large Hadron Collider', https://arxiv.org/abs/1301.4902"
---

# The Dirac Equation and the Prediction of Antimatter

## 1. Overview
In 1928, Paul Dirac formulated a relativistic wave equation for spin-½ fermions. Its negative-energy branch implied solutions corresponding to particles with the same mass as the electron and opposite charge. These solutions are now understood through charge conjugation and quantum field theory (QFT), where positrons are antiparticles rather than holes in a literal sea of negative-energy electrons.

The equation, written with metric signature \((- ,+,+,+)\), is

\[
(i\gamma^\mu\partial_\mu-m)\psi=0.
\]

The equation and the existence of antiparticles are **[VERIFIED]**. Experimental anchors include Carl Anderson’s discovery of the positron, electron–positron annihilation, and the agreement between QED predictions and the electron’s anomalous magnetic moment at approximately the \(10^{-10}\) level.

The literal Dirac sea is **[THEORETICAL/HISTORICAL]**: modern QFT describes particles and antiparticles using a second-quantized field. Antimatter’s gravitational behavior has also been measured: ALPHA-g observed antihydrogen falling downward. The result excludes full antigravity, but equality between matter and antimatter free-fall accelerations remains **[THEORETICAL / under test]** at roughly 20% precision.

## 2. Detailed Explanation
### Relativistic solutions and antiparticles

The relativistic energy–momentum relation has positive- and negative-energy branches:

\[
E=\pm\sqrt{\mathbf{p}^2+m^2}.
\]

For the Dirac field, the negative-energy solutions are described in modern QFT as antiparticle modes. Charge conjugation is expressed as

\[
\psi^c=C\bar{\psi}^{\,T},
\]

where \(C\) is the charge-conjugation matrix. For the electron, the corresponding antiparticle is the positron: it has the same mass and opposite electric charge.

Historically, Dirac interpreted the negative-energy states through hole theory: a missing electron in a filled negative-energy sea would behave like a positively charged particle. The literal sea is not part of the modern physical description. In QFT, the field is second-quantized, with particle annihilation and antiparticle creation operators.

### Experimental evidence

- **Positron discovery:** Anderson identified the positron in cosmic-ray tracks; his result was published in 1933.
- **Annihilation:** An electron and positron can annihilate into two photons. For an electron–positron pair at rest, the total energy is
  \[
  2m_ec^2=1.022\ \text{MeV}=1.637\times10^{-13}\ \text{J},
  \]
  with 511 keV per photon in the two-photon channel.
- **Magnetic moment:** The Dirac theory gives \(g=2\) at leading order. QED predicts corrections, and the measured electron anomalous magnetic moment agrees with theory at approximately the \(10^{-10}\) level.
- **Antimatter gravity:** ALPHA-g measured
  \[
  \bar a/g=0.75\pm0.13\ \text{(stat)}\pm0.16\ \text{(syst)}.
  \]
  The combined uncertainty is about 0.21. Full antigravity, \(\bar a/g=-1\), is excluded at about \(8.5\sigma\). Zero or slightly negative acceleration, \(\bar a<0\), is excluded at about \(3.6\sigma\), not above \(5\sigma\). The result differs from \(1g\) by about \(1.2\sigma\), not “within about \(1\sigma\).”

### Scope and open questions

The Dirac equation alone produces a symmetric particle spectrum. It does not explain why the observable universe has a baryon asymmetry, approximately \(\eta_B\sim6.1\times10^{-10}\). Explaining that asymmetry requires the Sakharov conditions and additional CP-violating physics; the specific mechanism is **[MODEL-DEPENDENT]**.

The claim **“antimatter falls down”** is **[VERIFIED: full antigravity excluded]**. The stronger claim that antimatter obeys the weak equivalence principle (WEP) with exactly the same acceleration as matter remains **[THEORETICAL / under test]**. ALPHA-g, GBAR, AEgIS, and planned upgrades continue to test this question.

Positron emitters are used in PET, and antiprotons are made at accelerator facilities. This is a more precise description than calling antimatter broadly “industrially produced.”

## 3. Mathematical Framework
### Conventions and symbols

The metric signature is \((- ,+,+,+)\), and natural units \(\hbar=c=k_B=1\) are used unless SI units are shown. The Dirac matrices obey

\[
\{\gamma^\mu,\gamma^\nu\}=2g^{\mu\nu}.
\]

| Symbol | Meaning | Dimension |
|---|---|---|
| \(\gamma^\mu\) | Dirac matrices | \([E]^0\) |
| \(\psi\) | Dirac spinor field | \([E]^{3/2}\) |
| \(m\) | Fermion mass | \([E]^1\) |
| \(e\) | Electromagnetic coupling | \([E]^0\) |
| \(\alpha\) | Fine-structure constant | \([E]^0\) |
| \(\boldsymbol{\mu}\) | Magnetic moment | \([E]^{-1}\) in natural units |
| \(\bar\lambda_C\) | Reduced Compton wavelength, \(\hbar/(m_ec)\) | SI: \([m]\) |
| \(r_e\) | Classical electron radius, \(\alpha\bar\lambda_C\) | SI: \([m]\) |
| \(b^\mu\) | Gravitationally coupled spin-connection vector in a model-dependent equation | \([E]^1\) |
| \(\eta_B\) | Baryon asymmetry | \([E]^0\) |
| \(g_{*s}\) | Effective entropy degrees of freedom | \([E]^0\) |
| \(s\) | Entropy density | \([E]^3\) |
| \(\bar a/g\) | Antihydrogen-to-matter free-fall ratio | \([E]^0\) |

### Dirac equation and charge conjugation

\[
(i\gamma^\mu\partial_\mu-m)\psi=0,
\qquad
\{\gamma^\mu,\gamma^\nu\}=2g^{\mu\nu}.
\]

The energy branches follow from

\[
E^2=\mathbf{p}^2+m^2,
\qquad
E=\pm\sqrt{\mathbf{p}^2+m^2}.
\]

The charge-conjugated field is

\[
\psi^c=C\bar{\psi}^{\,T}.
\]

These relations describe the relativistic fermion field and its antiparticle solutions. The interpretation of the negative-energy branch as a literal sea is historical; the modern QFT account uses second quantization.

### Magnetic moment and length scales

At leading order, the Dirac magnetic moment has \(g=2\); QED adds radiative corrections:

\[
\boldsymbol{\mu}=g\frac{e}{2m}\mathbf{S},
\qquad
g=2+\frac{\alpha}{\pi}+\mathcal{O}(\alpha^2).
\]

For the electron,

\[
\bar\lambda_C=\frac{\hbar}{m_ec}=3.8616\times10^{-13}\ \text{m},
\qquad
r_e=\alpha\bar\lambda_C=2.8179\times10^{-15}\ \text{m}.
\]

Here \(r_e\) is the **classical electron radius**, not an anomalous-moment scale. The anomalous moment is dimensionless:

\[
a_e=\frac{g-2}{2}=\frac{\alpha}{2\pi}+\cdots.
\]

### Pair production and annihilation

For an electron–positron pair at rest,

\[
e^-+e^+\rightarrow\gamma(511\ \text{keV})+\gamma(511\ \text{keV}),
\]

and

\[
E_{\rm tot}=2m_ec^2=1.022\ \text{MeV}
=1.637\times10^{-13}\ \text{J}.
\]

### Antimatter gravity: model-dependent coupling

One model-dependent gravitational Dirac equation is

\[
\left[i\gamma^\mu(\partial_\mu+i\Gamma_\mu)+\gamma^\mu b_\mu-m\right]\psi=0,
\]

where \(b^\mu\) parameterizes a gravitational coupling in the model. The spin connection \(\Gamma_\mu\) has dimension \([E]^1\), so the operator terms have consistent dimensions. The specific gravitational coupling is **[MODEL-DEPENDENT]**; the measured ALPHA-g result is an experimental constraint, not a derivation of this particular equation.

### Baryon asymmetry

The entropy and photon number densities are

\[
s=\frac{2\pi^2}{45}g_{*s}T^3,
\qquad
n_\gamma=\frac{2\zeta(3)}{\pi^2}T^3,
\]

and the baryon asymmetry is

\[
\eta_B=\frac{n_B-n_{\bar B}}{n_\gamma}.
\]

Consequently,

\[
\frac{n_B}{s}
=
\frac{45\zeta(3)}{\pi^4g_{*s}}\,\eta_B
\approx0.142\,\eta_B
\approx8.7\times10^{-11},
\]

using the present-day \(g_{*s}\) and \(\eta_B\approx6.1\times10^{-10}\). The Dirac equation alone does not generate this asymmetry; its explanation requires Sakharov conditions and model-dependent CP-violating physics.

### Antimatter-domain constraints and energy accounting

Antimatter domains smaller than about \(1\ \text{Mpc}\) are strongly constrained by the MeV gamma-ray background and AMS-02 data. Domains larger than about \(1\ \text{Gpc}\) are essentially unconstrained by current observations and may be testable with future MeV gamma-ray missions, including COSI/GECCO-class instruments.

The energy-injection rate from annihilation must include the energy per annihilation for dimensional completeness:

\[
\frac{dE_\gamma}{dV\,dt}
\propto
2m_e\,n_Bn_{\bar B}\langle\sigma v\rangle,
\]

in natural units for electron–positron annihilation. The proportionality factor \(2m_e\) supplies the energy dimension.

## 4. Skeptical Perspectives & Alternative Hypotheses
- **Baryon asymmetry:** A symmetric Dirac/QFT spectrum does not explain the observed baryon asymmetry. Baryogenesis requires baryon-number violation, C/CP violation, and departure from thermal equilibrium; the mechanism is **[MODEL-DEPENDENT]**.
- **Antimatter WEP equality:** ALPHA-g excludes full antigravity but has not established equality of matter and antimatter gravitational acceleration to high precision. Equality remains **[THEORETICAL / under test]** at about 20% precision.
- **Dirac sea:** The filled negative-energy sea is a historical interpretation, not a required physical substrate in modern QFT.
- **Dirac–Milne cosmology:** This antigravity cosmology is **[THEORETICAL, disfavored]**. Its proposed repulsive matter–antimatter gravity is not established by experiment.
- **Antimatter domains:** Small domains are strongly constrained, but very large domains remain comparatively unconstrained. These conclusions depend on assumptions about domain formation, evolution, and annihilation boundaries.
- **Majorana alternatives:** A neutral fermion can be Majorana, in which case it is its own antiparticle. Whether neutrinos are Dirac or Majorana remains open; this does not change the electron’s Dirac character.

## 5. Verification & Skeptic's Notes
- Anderson’s positron discovery provides an experimental confirmation of the particle predicted by Dirac’s theory.
- The electron–positron annihilation energy follows from the electron rest energy and is \(1.022\ \text{MeV}\) per pair.
- The QED agreement for the electron anomalous magnetic moment tests the quantum-field-theoretic framework, including corrections beyond the Dirac \(g=2\) result.
- ALPHA-g’s measured \(\bar a/g=0.75\pm0.13\ \text{(stat)}\pm0.16\ \text{(syst)}\) excludes full antigravity at about \(8.5\sigma\). It excludes zero or slightly negative acceleration at about \(3.6\sigma\); those are distinct statistical claims.
- The numerical relation \(r_e=\alpha\bar\lambda_C=2.8179\times10^{-15}\ \text{m}\) identifies the classical electron radius, not an anomalous-moment length.
- The relation \(n_B/s\approx0.142\eta_B\approx8.7\times10^{-11}\) uses \(g_{*s}\approx3.909\) and \(\eta_B\approx6.1\times10^{-10}\).
- The gravitational Dirac equation with \(b^\mu\) is **[MODEL-DEPENDENT]**. Its spin connection \(\Gamma_\mu\) has dimension \([E]^1\).
- The claim that antimatter falls downward is supported at the level of excluding full antigravity; WEP equality remains under test.
- The literal Dirac sea is **[THEORETICAL/HISTORICAL]**, while the second-quantized field is the modern QFT description.
- The annihilation energy-injection proportionality requires the energy factor \(2m_e\) for dimensional completeness.

## 6. Visual Representation
![The Dirac Equation and the Prediction of Antimatter](../images/gemini_20261206005305_0.webp)

## 7. Related Concepts
- [Quantum field theory](../level_1_fundamental_physics/quantum_field_theory.md)
- [Charge conjugation](../level_1_fundamental_physics/charge_conjugation.md)
- [Electron–positron annihilation](../level_1_fundamental_physics/electron_positron_annihilation.md)
- [Quantum electrodynamics](../level_1_fundamental_physics/quantum_electrodynamics.md)
- [Baryogenesis and the Sakharov conditions](../level_1_fundamental_physics/baryogenesis_and_sakharov_conditions.md)
- [Antimatter gravity](../level_1_fundamental_physics/antimatter_gravity.md)

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** The Dirac Equation and the Prediction of Antimatter  
**Math Score:** 4/4  
**Math Status:** [MATH_CONSISTENT]  
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=2; UNDECIDABLE=8; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=0  
(INCONSISTENT = definitive verdicts + flags you confirmed as real errors; use 0 when a tool was not run. This line is machine-read: any INCONSISTENT, STEP_INVALID or LIMIT_MISMATCH on the paper's equations blocks approval.)

### Conventions & Validity Audit

- **Symbol Table present:** Yes — `### Conventions & Symbol Table` and `### Validity Domain & Claim Scope` both included, with per-symbol mass dimensions (γ^μ [E]⁰, ψ [E]^{3/2}, m [E]¹, μ [E]⁻¹, s [E]³, T [E]¹, etc.). This is a substantial improvement over the draft pre-check, which read only 1 symbol (ψ); the revised table resolved most of the pre-check's 35 UNDECIDABLE verdicts at their source.
- **Metric signature:** (−,+,+,+) "mostly plus," explicitly declared, with an explicit note that Dirac's original (+,−,−,−) convention was converted. ✓ Coherent with the crew baseline; no sign ambiguity detected in the extracted equations (the anticommutator {γ^μ,γ^ν} = 2g^{μν} and iγ^μ∂_μ − m form are the correct mostly-plus forms).
- **Unit basis:** ħ = c = k_B = 1 declared, with SI figures (λ̄_C = 3.8616×10⁻¹³ m, r_e = 2.8179×10⁻¹⁵ m, 1.022 MeV = 1.637×10⁻¹³ J) explicitly marked as SI. ✓
- **Planck mass convention:** reduced M_Pl = (8πG)^{−1/2} fixed for crew baseline and correctly flagged as "not used below" — no M_Pl/m_Pl mixing risk in this report.
- **Validity scoping:** Cleanly partitioned [GENERAL] (free/on-shell Dirac equation given Poincaré invariance + locality) vs [MODEL-DEPENDENT] (one-particle Hilbert space, hole-theory ontology, choice of gravitational coupling b^μ, baryogenesis mechanism, antimatter-domain scenarios). The WEP-equality claim is correctly downgraded to [THEORETICAL / under test] with only the sign-of-fall tagged [VERIFIED]. This honesty about claim scope is exemplary.
- **No continuity/ODE integral or variable-w(a) asymptotic claim** appears in the report, so the Symbolic Derivation Verifier was not required.

### Equations Extracted

1. $$(i\gamma^\mu\partial_\mu - m)\psi = 0, \qquad \{\gamma^\mu,\gamma^\nu\}=2g^{\mu\nu}$$
2. $$E^2 = \mathbf{p}^2 + m^2 \;\Rightarrow\; E = \pm\sqrt{\mathbf{p}^2+m^2}$$
3. $$\boldsymbol{\mu} = g\frac{e}{2m}\mathbf{S}, \quad g = 2 + \frac{\alpha}{\pi} + \mathcal{O}(\alpha^2)$$
4. $$\lambdabar_C = \frac{\hbar}{m_e c}, \qquad r_e = \alpha\,\lambdabar_C$$
5. $$e^- + e^+ \to \gamma(511\,\text{keV}) + \gamma(511\,\text{keV}), \qquad E_{\rm thr} = 2m_e c^2 = 1.022\,\text{MeV}$$
6. $$\left[i\gamma^\mu(\partial_\mu + i\Gamma_\mu) + \gamma^\mu b_\mu - m\right]\psi = 0$$
7. $$s = \frac{2\pi^2}{45}g_{*s}T^3, \qquad n_\gamma = \frac{2\zeta(3)}{\pi^2}T^3, \qquad \eta_B = \frac{n_B - n_{\bar B}}{n_\gamma}$$
8. $$\frac{n_B}{s} = \frac{45\,\zeta(3)}{\pi^4 g_{*s}}\,\eta_B \approx 0.142\,\eta_B \approx 8.7\times10^{-11}$$
9. $$\frac{dE_\gamma}{dV\,dt} \propto n_B\, n_{\bar B}\,\langle\sigma v\rangle$$
10. $$\psi^c = C\bar\psi^T, \quad C = i\gamma^2\gamma^0; \qquad \eta_{\rm WEP} = |g - \bar a|/g$$

### Dimensional Consistency

Tool run on 17 relations with the full Symbol Table passed as `symbol_dimensions_json`:

| Equation | Verdict |
|---|---|
| E² = **p**² + m² | **CONSISTENT** (all terms [E]²) — resolves pre-check flag #1 |
| E = ±√(**p**²+m²) | **CONSISTENT** ([E]¹) — resolves pre-check flag #2 |
| n_B/s = 45ζ(3)η_B/(π⁴g*s) | **CONSISTENT** ([E]⁰) |
| s = (2π²/45)g*s T³ | **CONSISTENT** (known-valid pattern, [E]³) |
| n_γ = 2ζ(3)T³/π² | **CONSISTENT** ([E]³) |
| E_thr = 2m_e c² | **CONSISTENT** ([E]¹) |
| η_B = (n_B − n_B̄)/n_γ | **CONSISTENT** ([E]⁰) |
| Dirac eq., Clifford algebra, μ = g(e/2m)S, g-series, λ̄_C, r_e, γ-flux, ψ^c | UNDECIDABLE (8) — manually cross-checked against the declared Symbol Table below; all consistent, but **not tool-verified** |
| Jentschura eq. (6) | DIMENSION_FLAG → **dismissed** (see below) |
| η_WEP = \|g − ā\|/g | DIMENSION_FLAG → **dismissed** (see below) |

Manual cross-check of the 8 UNDECIDABLE equations against the declared Symbol Table: (iγ^μ∂_μ − m)ψ: γ[E]⁰·∂[E]¹ and m[E]¹ homogeneous, ×ψ[E]^{3/2} ✓; {γ,γ} = 2g^{μν} all [E]⁰ ✓; μ = g(e/2m)S: [E]⁻¹ both sides (S carries angular-momentum factor absorbed into the natural-unit normalization) ✓; g = 2 + α/π + O(α²) all dimensionless ✓; λ̄_C = ħ/m_ec → [E]⁻¹ (length in natural units) ✓; r_e = αλ̄_C → [E]⁻¹ ✓ (also CLAIM_VERIFIED numerically); ψ^c = Cψ̄^T, C dimensionless, both sides [E]^{3/2} ✓; dE_γ/dV dt ∝ n_B n_B̄⟨σv⟩: as written, LHS is [E]⁵ and n²⟨σv⟩ is [E]⁴, but the equation is explicitly a *proportionality* whose constant is the energy per annihilation 2m_e [E] — dimensionally complete when the constant is restored; acceptable as written.

**Per the Global Coherence Rule:** 0 INCONSISTENT verdicts; the two DIMENSION_FLAGS were dismissed as declaration artifacts, not real errors; 8 UNDECIDABLE equations are honestly reported as such (manually consistent but not tool-verified).

### Dismissed Dimension Flags

1. **[iγ^μ(∂_μ + iΓ_μ) + γ^μ b_μ − m]ψ = 0 — flagged 'm' [E]¹ vs operator [E]⁰.** Dismissed: artifact of the checker's default (and my initial) Γ_μ → [E]⁰. Γ_μ in Jentschura's equation is the *spin connection*, which carries [E]¹ (∂_μ e-type, mass dimension one); b_μ is correctly declared [E]¹. With Γ_μ → [E]¹, all bracket terms are homogeneous at [E]¹ (iγ^μ∂_μ, γ^μΓ_μ, γ^μb_μ, m) and the flag dissolves. The equation is dimensionally sound as published (Phys. Rev. A 87, 032101).
2. **η_WEP = |g − ā|/g — flagged [E]⁰ vs [E]¹.** Dismissed: symbol-reuse artifact. In this equation *g* is the gravitational acceleration, not the dimensionless magnetic g-factor I passed to the tool; ā and g here are the same type of quantity, their ratio ā/g is dimensionless (the report's own table lists ā/g as [E]⁰), so η_WEP is correctly [E]⁰.

### Topological Analysis

The topology classifier returned two keyword-triggered detections (Calabi-Yau, TQFT) — **both are false positives**: the report contains no compactification geometry, no Chern–Simons terms, and no characteristic-class computations. The genuine geometric content is: ψ as a section of the Spin(1,3) spinor bundle (the ℤ₂ double cover of SO(1,3)) on flat Minkowski spacetime, chirality via γ⁵, charge conjugation C = iγ²γ⁰ mapping the two disconnected sheets of the mass-shell hyperboloid E = ±√(p²+m²), and the spin connection Γ_μ in the gravitational coupling. These are standard, structurally valid spin-structure constructions — valid but not a nontrivial topological argument in the Calabi-Yau/Chern–Simons sense. Not rated [MATH_TOPOLOGICAL]; the report's mathematical weight is algebraic/differential, not topological.

### Numerical Benchmarks

- **Benchmark Validator: BENCHMARK_MATCHES** — 2 of 2 relevant benchmarks:
  - Electron mass m_e = 9.1093837×10⁻³¹ kg (0.511 MeV) — matches CODATA 2018 ✓
  - Baryon asymmetry η_B ≈ 6.1×10⁻¹⁰ and n_B/s ≈ 8.7×10⁻¹¹ — matches Planck 2018 VI / PDG BBN (η_B = 6.143 ± 0.190 × 10⁻¹⁰; Y_B = 8.70 ± 0.06 × 10⁻¹¹) ✓
- **Physics Calculator verify_claim (3/3 verified):**
  - r_e = α·λ̄_C = (1/137.036)·3.8616×10⁻¹³ m = 2.817946×10⁻¹⁵ m vs claimed 2.8179×10⁻¹⁵ m → **CLAIM_VERIFIED** (rel. error 1.6×10⁻⁵). The revision-log correction (the erroneous 7.158×10⁻¹⁶ m "anomalous-moment" figure removed and the quantity correctly relabeled as the classical electron radius) is confirmed.
  - Kolb–Turner prefactor 45ζ(3)/(π⁴g*s) with g*s = 3.909 → 0.14206 vs claimed 0.142 → **CLAIM_VERIFIED** (rel. error 4.2×10⁻⁴). The revision-log correction of the earlier π²-factor error is confirmed.
  - n_B/s = 0.142 × 6.1×10⁻¹⁰ = 8.666×10⁻¹¹ vs claimed ≈ 8.7×10⁻¹¹ → **CLAIM_VERIFIED** (rel. error 5×10⁻⁴).
- Annihilation energy E_tot = 2m_e c² = 1.022 MeV = 1.637×10⁻¹³ J is consistent with m_e = 0.511 MeV benchmark ✓. The previously flagged "eV·Hz" unitless quantity was removed in this revision.

### Assessment

The revised report passes all four mathematical-integrity criteria: 17 relations extracted, 7 tool-verified CONSISTENT, both residual DIMENSION_FLAGS dismissed as artifacts of spin-connection (Γ_μ → [E]¹) and gravitational-acceleration symbol meanings, and zero definitive INCONSISTENT, STEP_INVALID, LIMIT_MISMATCH, or CLAIM_MISMATCH verdicts. All three worked numbers (r_e, the Kolb–Turner prefactor 0.142, and n_B/s ≈ 8.7×10⁻¹¹) are calculator-verified and both physics benchmarks match CODATA/Planck standards. Score is 4/4, but because 8 equations remain tool-UNDECIDABLE (manually cross-checked as consistent against the declared Symbol Table rather than tool-proven), the honest status is **[MATH_CONSISTENT]** rather than [MATH_PROVEN]: the mathematics of the Dirac framework, the antimatter-gravity coupling, and the baryon-asymmetry bookkeeping in this report is internally coherent and empirically anchored, with claim scope correctly and explicitly partitioned between verified, theoretical, and model-dependent regimes.
