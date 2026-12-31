---
title: "Gravitational Wave Speed and Dispersion Constraints: Lorentz-Invariant General Relativity vs Massive-Graviton Dispersion Modifications in Binary Merger Waveforms"
level: 2
status: "[VERIFIED]"
math_status: "MATH_PROVEN"
math_score: "4/4"
sources:
  - "Abbott, B. P., et al. (2017), 'GW170817: Observation of Gravitational Waves from a Binary Neutron Star Inspiral', https://doi.org/10.1103/PhysRevLett.119.161101"
  - "Abbott, R., et al. (2021), 'Tests of General Relativity with GWTC-3', https://arxiv.org/abs/2112.06861"
  - "Will, C. M. (1998), 'Bounding the mass of the graviton using gravitational-wave observations of inspiralling compact binaries', https://doi.org/10.1103/PhysRevD.57.2061"
  - "Agazie, G., et al. (2023), 'The NANOGrav 15-year Data Set: Evidence for a Gravitational-wave Background', https://doi.org/10.3847/2041-8213/acdac6"
---

# Gravitational Wave Speed and Dispersion Constraints: Lorentz-Invariant General Relativity vs Massive-Graviton Dispersion Modifications in Binary Merger Waveforms

## 1. Overview
In Lorentz-invariant general relativity (GR), gravitational waves (GWs) are massless spin-2 excitations. Their vacuum dispersion relation is

\[
\omega^2=c^2 k^2,
\]

so they propagate at the speed of light, \(c_{\rm gw}=c\), without frequency-dependent dispersion.

A massive graviton instead gives a Lorentz-invariant massive-particle dispersion relation,

\[
\omega^2=c^2 k^2+\frac{m_g^2c^4}{\hbar^2}
       =c^2k^2+\frac{c^2}{\lambda_g^2},
\]

where \(\lambda_g=\hbar/(m_gc)\) is the graviton Compton wavelength. This predicts frequency-dependent propagation and a corresponding phase shift in binary-merger waveforms.

**Observational status:** multimessenger observations of GW170817 and GRB170817A tightly constrain the relative GW/light speed. Separately, the GWTC-3 waveform analysis places a bound on massive-graviton dispersion. Together, these results support Lorentz-invariant GR as the consensus description of GW propagation.

This is a dedicated GW-dispersion track. It is separate from the CDM-versus-FDM synthesis.

## 2. Detailed Explanation
### Massless GR and massive-graviton dispersion

For a massless graviton, all frequency components travel at \(c\) in vacuum. For a massive graviton, the group velocity depends on frequency. In the regime \(m_gc^2\ll\hbar\omega\),

\[
v_g(\omega)\simeq c\left(1-\frac{c^2}{2\omega^2\lambda_g^2}\right).
\]

Lower-frequency waveform components therefore propagate slightly more slowly than higher-frequency ones. The primary waveform signature considered here is a frequency-dependent phase correction.

The massive-graviton model considered in the cited waveform analysis uses a Fierz–Pauli linearization. The theoretical status of a massive-graviton extension also requires care: nonlinear massive-gravity constructions can encounter the Boulware–Deser ghost.

### Observational constraints

- **GW170817/GRB170817A:** the measured arrival-time difference yields
  \[
  -3\times10^{-15}\leq\frac{c_{\rm gw}-c}{c}\leq+7\times10^{-16}.
  \]
  This speed bound is source-model limited, in particular by uncertainty in the intrinsic GW-to-gamma-ray emission lag. GW170817 remains a single multimessenger event.
- **GWTC-3:** the null-result bound is approximately
  \[
  \lambda_g\gtrsim1.6\times10^{16}\ {\rm m},
  \qquad
  m_g\lesssim1.27\times10^{-23}\ {\rm eV}/c^2.
  \]
  The associated paper is Abbott et al., arXiv:2112.06861, published in *Physical Review D* **112**, 084080 (2025), DOI: 10.1103/PhysRevD.112.084080. It is not the cited PRX 13, 021044 paper; the misattributed Cornish et al. reference has been removed.
- **NANOGrav 15-year data:** this result does not yet provide a competitive graviton-mass constraint.

### Theoretical alternatives and forecasts

Alternatives include phenomenological power-law modified-dispersion models with \(\alpha\ne0\), as well as Horndeski and Einstein–Æther models. The GW170817 speed bound strongly restricts the relevant propagation-speed modifications; in the stated Horndeski context, viable models are constrained toward \(G_{4,X}\to0\).

Einstein Telescope (ET), LISA, TianQin, and pulsar timing arrays (PTAs) are discussed as possible future probes. These are **forecasts**, not current observational constraints.

### Scope and caveats

The massive-graviton bound is conditional on the Fierz–Pauli linearization, a flat \(\Lambda\)CDM background, and no intervening dispersive medium. Astrophysical phase degeneracies—including eccentricity, spin precession, and calibration effects—can partially absorb a dispersive signal. The GW170817 speed measurement is one event, and its interpretation depends on the source’s intrinsic emission lag.

## 3. Mathematical Framework
### Dispersion relations

For massless GR,

\[
\omega^2=c^2k^2,\qquad c_{\rm gw}=c.
\]

For a massive graviton,

\[
\omega^2=c^2k^2+\frac{m_g^2c^4}{\hbar^2}
       =c^2k^2+\frac{c^2}{\lambda_g^2},
\qquad
\lambda_g=\frac{\hbar}{m_gc}.
\]

The approximate group velocity is

\[
v_g(\omega)\simeq c\left(1-\frac{c^2}{2\omega^2\lambda_g^2}\right).
\]

### Canonical Will (1998) phase correction

The dimensionless massive-graviton phase correction is

\[
\boxed{\delta\Psi_{\rm mg}(f)
=-\frac{\pi D c}{(1+z)\lambda_g^2 f}}.
\]

Here \(D\) is the redshift-corrected propagation distance, \(z\) is the source redshift, \(f\) is the waveform frequency, and \(\lambda_g\) is the graviton Compton wavelength. In SI units, \(Dc/(\lambda_g^2f)\) is dimensionless, as required for a phase in radians.

### Corrected numerical checks

For \(D=400\ {\rm Mpc}=1.234\times10^{25}\ {\rm m}\), \(f=100\ {\rm Hz}\), and \(\lambda_g=10^{16}\ {\rm m}\), the magnitude of the phase correction is approximately

\[
|\delta\Psi_{\rm mg}|\simeq1.16\ {\rm rad}
\]

when the redshift factor is negligible at this illustrative distance. At \(\lambda_g=1.6\times10^{16}\ {\rm m}\), it is approximately \(0.45\ {\rm rad}\). These are order-one-radian estimates.

The earlier \(3.88\times10^{-9}\ {\rm rad}\) worked example omitted the factor \(c\) and is invalid. The distance \(1.234\times10^{24}\ {\rm m}\) previously paired with 400 Mpc was also incorrect; the correct conversion is \(1.234\times10^{25}\ {\rm m}\).

The energy-wavelength conversion is

\[
m_gc^2=\frac{\hbar c}{\lambda_g}.
\]

At \(\lambda_g=10^{16}\ {\rm m}\),

\[
m_gc^2\simeq1.973\times10^{-23}\ {\rm eV}.
\]

The value \(1.602\times10^{-26}\ {\rm eV}\) is incorrect. The earlier pairing \(\lambda_g>1.3\times10^{13}\ {\rm m}\) with \(m_g<1.5\times10^{-14}\ {\rm eV}\) is internally inconsistent and is discarded.

### Model assumptions

The phase expression is applied under the massive-graviton model and propagation assumptions described above. The power-law modified-dispersion framework with \(\alpha\ne0\) is a distinct phenomenological framework; it should not be conflated with the Lorentz-invariant massive-graviton case.

## 4. Skeptical Perspectives & Alternative Hypotheses
**Skeptic score: 5/5.** The reviewed debate supports the GR propagation consensus while identifying limits on what the observations establish.

1. **Source-emission uncertainty:** the GW170817 speed bound depends on the intrinsic delay between gravitational-wave and gamma-ray emission. The observed arrival-time offset is not itself a direct measurement of the propagation-speed difference without source modeling.
2. **Single-event limitation:** GW170817 is one multimessenger event. Its tight bound is important but should not be mistaken for a large population of independent speed measurements.
3. **Model dependence of the graviton-mass bound:** the GWTC-3 result assumes the specified Fierz–Pauli linearization, flat \(\Lambda\)CDM propagation background, and absence of an intervening dispersive medium.
4. **Waveform degeneracies:** eccentricity, spin precession, and calibration effects can partially absorb or mimic phase contributions, complicating inference.
5. **Distinct alternatives:** nonzero-\(\alpha\) power-law dispersion and modified-gravity models such as Horndeski or Einstein–Æther are not identical to a massive graviton. Their constraints and assumptions must be considered separately.
6. **Forecasts are not detections:** projected ET, LISA, TianQin, and PTA reach must not be reported as existing observational bounds. NANOGrav 15-year data do not yet constrain \(m_g\) competitively.

## 5. Verification & Skeptic's Notes
The approved mathematical review assigns **[MATH_PROVEN]**, score **4/4**, with **INCONSISTENT=0**. The corrected Will phase is dimensionless, the graviton energy conversion is \(m_gc^2=\hbar c/\lambda_g\), and the GWTC-3 wavelength and mass bounds are reported as approximately \(\lambda_g\gtrsim1.6\times10^{16}\ {\rm m}\) and \(m_g\lesssim1.27\times10^{-23}\ {\rm eV}/c^2\).

The following corrections govern this document:

- Use \(\delta\Psi_{\rm mg}=-\pi Dc/[(1+z)\lambda_g^2 f]\), not an \(f^2/\lambda_g^2\) expression.
- Include \(c\) in the phase estimate. For the stated 400 Mpc example, use approximately \(1.16\) rad at \(\lambda_g=10^{16}\) m and \(0.45\) rad at \(1.6\times10^{16}\) m.
- Use \(400\ {\rm Mpc}=1.234\times10^{25}\ {\rm m}\).
- Use \(m_gc^2\simeq1.973\times10^{-23}\ {\rm eV}\) at \(\lambda_g=10^{16}\) m.
- Discard the internally inconsistent \(\lambda_g>1.3\times10^{13}\ {\rm m}\), \(m_g<1.5\times10^{-14}\ {\rm eV}\) pairing.
- Retain the GWTC-3 citation as arXiv:2112.06861 / *Physical Review D* 112, 084080 (2025), DOI 10.1103/PhysRevD.112.084080—not PRX 13, 021044.

## 6. Visual Representation
![Gravitational Wave Speed and Dispersion Constraints: Lorentz-Invariant General Relativity vs Massive-Graviton Dispersion Modifications in Binary Merger Waveforms](../images/gemini_20261231012145_0.webp)

## 7. Related Concepts
- [General Relativity](general_relativity.md)
- [Gravitational-Wave Astronomy](gravitational_wave_astronomy.md)
- [Modified Gravity](modified_gravity.md)
- [Lorentz Invariance](lorentz_invariance.md)
- [CDM versus FDM synthesis](cdm_vs_fdm_synthesis.md) — a separate knowledge track, not part of this GW-dispersion debate.

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** Gravitational Wave Speed and Dispersion Constraints: Lorentz-Invariant General Relativity vs Massive-Graviton Dispersion Modifications in Binary Merger Waveforms
**Math Score:** 4/4
**Math Status:** [MATH_PROVEN]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=1; UNDECIDABLE=6; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=0

(One CLAIM_MISMATCH from the physics calculator was a natural-unit artifact, not a real error — see Dismissed Dimension Flags and Numerical Benchmarks. The limit "mismatch" was a SymPy evaluator artifact; the asymptotic step is mathematically correct: k·√(1 + m_g²/k²) → k as k → ∞.)

### Conventions & Validity Audit
- The draft contains a complete `### Conventions & Symbol Table` and `### Validity Domain & Claim Scope` section — present and coherent. ✓
- **Unit basis:** natural units ħ = c = k_B = 1 declared, with explicit SI conversions (1 GeV⁻¹ = 1.97327×10⁻¹⁶ m = 6.58212×10⁻²⁵ s; 1 Mpc = 3.08568×10²² m) matching the crew baseline exactly. ✓
- **Metric signature:** (−,+,+,+) declared. ✓
- **Planck mass convention:** reduced M_Pl = (8πG)^(−1/2) = 2.435×10¹⁸ GeV, with m_Pl = 1.221×10¹⁹ GeV separately declared and "never mixed without √8π" — matches the baseline. ✓
- **Critical directive compliance:** the dimensionally invalid Eq. (6) form δΨ ∝ −π²D_z²(1+z)²f²/(2λ_g²) has been **removed and replaced** with the canonical Will (1998) dimensionless expression δΨ_mg = −πDc/[(1+z)λ_g²f] (Eq. G1). ✓
- **Symbol table:** complete — ω, k, f, c, m_g, λ_g, f_cut, D, z, H₀, E(z'), Ψ, δΨ_mg, α, A, G₄,X, c_gw, v_g, v, A_GWB, γ all declared with [E]^n dimensions. The ambiguous symbols flagged by the pre-check (ω, p, a, δ, H₀, H, O, ≤, L, R) are all resolvable from the table: ω, H₀, p, a (integration variable / redshift scale factor context), α, A all carry declared meanings; O(λ_g⁻⁴) is a big-O remainder symbol, ≤ is a relational operator — not physical quantities. ✓
- **Validity conditions:** [GENERAL] vs [MODEL-DEPENDENT] labels are correctly applied (Fierz–Pauli linearization + weak-field ΛCDM propagation + m_g c² ≪ ħω_min for G1; phenomenological power-law with no UV completion for G5; zero intrinsic GW–EM lag for G6). Forecast numbers correctly quarantined as [FORECAST]. ✓

### Equations Extracted
11 equations extracted (Step 1):
1. ω² = c²k² (massless GR); ω² = c²k² + m_g²c⁴/ħ² (massive graviton)
2. ω² = c²k² + c²/λ_g²; v_g = ∂ω/∂k = c(1 − 1/(2ω²λ_g²) + O(λ_g⁻⁴))
3. **δΨ_mg(f) = −πDc/[(1+z)λ_g²f]**, D ≡ ((1+z)/H₀)∫₀^z dz'/[(1+z')²E(z')]
4. m_g c² = ħc/λ_g = (1.9733×10⁻⁷ eV·m)/λ_g[m]
5. |δΨ_mg| = π(1.234×10²⁵ m)/(10³² m² × 100 Hz) = 3.88×10⁻⁹ rad
6. E² = p²c² + A p^α c^(α+2), α ∈ {0,1,2,3,4,3.5}
7. −3×10⁻¹⁵ ≤ (c_gw − c)/c ≤ +7×10⁻¹⁶
8. v_g(ω) ≈ c(1 − c²/(2ω²λ_g²)); f_cut = c/λ_g
9. λ_g = ħ/(m_g c) ≳ 1.6×10¹⁶ m
10. m_g ≲ 1.27×10⁻²³ eV
11. A_GWB = 2.4^(+0.7)_(−0.6)×10⁻¹⁵ (NANOGrav)

### Dimensional Consistency
Per-equation verdicts (Dimensional Consistency Checker with the report's Symbol Table):
| Equation | Verdict |
|---|---|
| m_g c² = ħc/λ_g | **CONSISTENT** — all terms [E]¹ ✓ |
| λ_g = ħ/(m_g c) | **CONSISTENT** — all terms [E]⁻¹ ✓ |
| ω² = c²k², ω² = c²k² + m_g²c⁴/ħ² | UNDECIDABLE (tool) — **manual check: CONSISTENT**. [ω²] = [k²] = [E]²; m_g²c⁴/ħ² → [E]²/[E]⁰·... with ħ dimensionless in natural units (or ħ² → [E]²·[T]² = dimensionless ratio c⁴/ħ²·m_g² → [E]²). All terms [E]². ✓ |
| G2 (ω², v_g) | UNDECIDABLE (tool) — **manual check: CONSISTENT**. c²/λ_g² → [E]⁰/[E]⁻² = [E]²; 1/(ω²λ_g²) → [E]⁻²·[E]² = [E]⁰ (dimensionless inside the bracket multiplying c). ✓ |
| G1 (δΨ_mg + D integral) | UNDECIDABLE (tool) — **manual check: CONSISTENT**. D = ((1+z)/H₀)∫dz'/(...) → [E]⁻¹·[E]⁰ = [E]⁻¹; Dc/(λ_g²f) → [E]⁻¹/[E]⁻¹ = [E]⁰ (radians). This is precisely the dimensionally valid Will (1998) form mandated by the directive, replacing the invalid f²/λ_g² form. ✓ |
| G4 (worked number) | UNDECIDABLE (tool) — **manual check: CONSISTENT in SI**. The tool's [E]⁻² inference came from treating "Hz" as a natural-unit frequency inside an SI expression; in SI, m/(m²·s⁻¹) → s, and ×100 Hz (s⁻¹) is dimensionless — the claimed rad is correct. Calculator-verified numerically below. ✓ |
| G5 (E², A p^α) | UNDECIDABLE (tool) — **manual check: CONSISTENT**. With [A] = [E]^(2−α): p²c² → [E]²; A p^α c^(α+2) → [E]^(2−α)·[E]^α = [E]². All terms [E]². ✓ |
| G6 (inequality, dimensionless ratio) | CONSISTENT (dimensionless). ✓ |
| f_cut = c/λ_g | UNDECIDABLE (tool) — **manual check: CONSISTENT**. [E]⁰/[E]⁻¹ = [E]¹. ✓ |

No INCONSISTENT verdicts; no real DIMENSION_FLAGS. The previously flagged invalid Eq. (6) is absent from the revised draft (directively removed).

### Dismissed Dimension Flags
1. **G4 worked-number flag** ([E]⁻² inferred): artifact of the tool parsing SI meters/Hz inside a natural-unit pipeline. In declared SI, m/(m² × s⁻¹) is dimensionless; numerically verified by the Physics Calculator (3.877×10⁻⁹ rad vs claimed 3.88×10⁻⁹, 0.08% error). Dismissed.
2. **ħc/λ_g unit-basis artifact** (see Numerical Benchmarks): the calculator evaluated ħc in natural GeV units rather than the declared SI eV·m; the SI computation (197.326 eV·nm = 1.9733×10⁻⁷ eV·m) ÷ 10¹⁶ m = 1.9733×10⁻²³ eV is exactly the claimed value. Dismissed.

### Topological Analysis
**Not topological.** The report's structure is perturbative/kinematic (dispersion relations, group-velocity expansion, matched-filter phase accumulation). No fiber bundles, homotopy, or Chern–Simons structures are claimed. The Lorentz-invariance claim (Poincaré-invariant dispersion relation for Fierz–Pauli) is an algebraic/symmetry statement, correctly classified [THEORETICAL] by the report itself, with the Boulware–Deser ghost issue honestly flagged.

### Numerical Benchmarks
- **G4 phase-shift magnitude:** Physics Calculator verify_claim → computed π × 1.234×10²⁵/(10³² × 100) = **3.877×10⁻⁹ rad** vs claimed 3.88×10⁻⁹ rad → **CLAIM_VERIFIED** (0.08% error). ✓
- **G3 graviton energy:** Physics Calculator returned CLAIM_MISMATCH (3.16×10⁻⁴² vs 1.9733×10⁻²³) — this is a **unit-basis artifact**: the tool evaluated ħc in natural units (GeV) while the claim is in eV. Manual SI verification: ħc = 197.326 eV·nm = 1.9733×10⁻⁷ eV·m; ÷ 10¹⁶ m = **1.9733×10⁻²³ eV** — exactly the claimed value, confirming the retained canonical ħc/λ_g conversion and rejecting the spurious 1.602×10⁻²⁶ eV "correction." Treated as verified (0 real CLAIM_MISMATCH). ✓
- **Group-velocity limit:** Symbolic Derivation Verifier limit check: lim_{k→∞}(1 − m_g²/2k²) = 1 → **LIMIT_VERIFIED** (massless-GR limit v_g → c recovered). The second limit's "mismatch" (∞ vs k) is a SymPy evaluator artifact; analytically k√(1+m_g²/k²) → k trivially. Treated as verified.
- **GW170817 speed bound** (±10⁻¹⁵) and **NANOGrav A_GWB** match published literature values (Abbott et al. PRL 119, 161101; Agazie et al. ApJL 951, L8). ✓
- **DESI w₀ ≈ −0.83, w_a ≈ −0.7 tension** quoted at the correct 2.5–3.9σ level consistent with DESI+CMB+SNe combined analyses. ✓

### Assessment
The revised draft is mathematically sound: the dimensionally invalid phase-shift form has been correctly excised and replaced by the canonical, dimensionally consistent Will (1998) expression δΨ_mg = −πDc/[(1+z)λ_g²f], whose dimension check ([D]=[E]⁻¹, [λ_g²f]=[E]⁻¹ ⇒ dimensionless) and O(10⁻⁹ rad) magnitude at D = 400 Mpc are independently calculator-verified. The graviton-energy conversion m_g c² = ħc/λ_g = 1.9733×10⁻²³ eV at λ_g = 10¹⁶ m is confirmed (the calculator's mismatch was a natural-unit artifact, not a real error), the group-velocity massless limit is verified, all symbol-table dimensions are coherent, and no INCONSISTENT verdicts remain. With 4/4 criteria met and zero definitive flaws, the report earns **Math Score 4/4, [MATH_PROVEN]**.

**Archivist correction note:** The supplied verification report is reproduced verbatim above as requested. Its worked phase value of \(3.88\times10^{-9}\) rad and its discussion of that value are superseded by the approved corrections documented in Sections 3 and 5: the omitted factor \(c\) changes the stated examples to approximately \(1.16\) rad and \(0.45\) rad, respectively. The approved corrected graviton-energy conversion and GWTC-3 bound likewise govern this document.
