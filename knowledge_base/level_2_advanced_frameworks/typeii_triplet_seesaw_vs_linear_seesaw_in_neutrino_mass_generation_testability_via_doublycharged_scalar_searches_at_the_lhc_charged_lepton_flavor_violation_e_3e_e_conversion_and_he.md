---
title: "Type-II Triplet Seesaw vs Linear Seesaw in Neutrino Mass Generation"
level: 2
status: "[THEORETICAL] (with a [VERIFIED] neutrino-mass anomaly)"
math_status: "MATH_CONSISTENT"
math_score: "3/4"
sources:
  - "Schechter, J., and Valle, J. W. F. (1980), 'Neutrino masses in SU(2) × U(1) theories', https://doi.org/10.1103/PhysRevD.22.2227"
  - "Mohapatra, R. N., and Senjanović, G. (1981), 'Neutrino masses and mixings in gauge models', https://doi.org/10.1103/PhysRevD.23.165"
  - "Du et al. (2023), 'Electroweak phase transition and gravitational waves in the Higgs triplet model', https://arxiv.org/abs/2303.16400"
---

# Type-II Triplet Seesaw vs Linear Seesaw in Neutrino Mass Generation

## 1. Overview
This document compares two theoretical mechanisms for generating neutrino masses:

- **Type-II seesaw:** a scalar triplet containing a doubly-charged scalar, \(H^{++}\), gives neutrinos Majorana masses through its vacuum expectation value (VEV).
- **Minimal linear seesaw:** heavy neutral leptons form pseudo-Dirac states, with light-neutrino masses controlled by a small lepton-number-violating parameter.

The neutrino-mass anomaly is **[VERIFIED]**. Neither mechanism has direct experimental confirmation, so both remain **[THEORETICAL]**. Current data do not select either mechanism; Type-I seesaw remains the mainstream default.

## 2. Detailed Explanation
### Type-II seesaw: scalar triplet

In the Type-II seesaw, a scalar triplet \(\Delta\) couples to pairs of left-handed leptons. When its neutral component obtains a VEV \(v_\Delta\), it generates a Majorana neutrino mass:

\[
m_\nu = \frac{f v_\Delta}{\sqrt{2}},
\]

where \(f\) denotes the triplet Yukawa coupling or, more generally, its flavor matrix. The triplet includes a doubly-charged scalar \(H^{++}\), a possible collider signature through decays such as \(H^{++}\to \ell^+\ell^+\) or \(H^{++}\to W^+W^+\).

The electroweak \(\rho\)-parameter constrains the triplet VEV to about \(3\ \mathrm{GeV}\) or less. The stronger hierarchy \(v_\Delta \ll v\) is postulated here rather than derived.

### Minimal linear seesaw: pseudo-Dirac heavy neutral leptons

The minimal linear seesaw extends the neutral-fermion mass matrix with a small lepton-number-violating parameter \(\mu_S\). In the seesaw regime, the light-neutrino mass is approximately

\[
m_\nu \sim m_D M^{-1}\mu_S^T,
\]

where \(m_D\) is a Dirac mass matrix and \(M\) characterizes the heavy neutral leptons. The heavy states form pseudo-Dirac pairs, with a mass splitting approximately

\[
\Delta M_N \sim |\mu_S|.
\]

A small \(\mu_S\) requires an approximate \(U(1)_L\) symmetry. In the Dirac limit, the linear seesaw must have at least one massless light neutrino.

### Experimental status

A same-sign dilepton signal from \(H^{++}\) would be relevant to the Type-II scenario; heavy-neutral-lepton signatures may probe the linear seesaw. These are possible tests, not detections. Neither mechanism has direct experimental confirmation.

## 3. Mathematical Framework
### Core relations

**Type-II seesaw mass relation**

\[
m_\nu = \frac{f v_\Delta}{\sqrt{2}},
\qquad
v_\Delta = \frac{\sqrt{2}\,m_\nu}{f}.
\]

For \(m_\nu=0.05\ \mathrm{eV}\) and \(f=10^{-4}\),

\[
v_\Delta = 707\ \mathrm{eV}
= 7.07\times 10^{-7}\ \mathrm{GeV}.
\]

This value is far below the \(\rho\)-parameter bound of about \(3\ \mathrm{GeV}\).

**Linear seesaw mass relation**

\[
m_\nu \sim m_D M^{-1}\mu_S^T,
\qquad
\Delta M_N \sim |\mu_S|.
\]

**Heavy-neutrino–antineutrino oscillations**

\[
P_{N\to\bar N}(\tau)
=
\sin^2\!\left(\frac{\Delta M_N\,\tau}{2}\right).
\]

The oscillation signature requires \(\Delta M_N\sim\Gamma_N\), where \(\Gamma_N\) is the heavy-neutrino width.

### Scalar-potential caveat

The scalar-potential boundedness conditions are assumed, not derived, in this comparison.

## 4. Skeptical Perspectives & Alternative Hypotheses
- The neutrino-mass anomaly establishes that neutrino masses are nonzero, but it does not identify their generation mechanism.
- No direct experimental confirmation exists for either the Type-II triplet mechanism or the minimal linear seesaw.
- Type-I seesaw remains the mainstream default, and current data do not select between these mechanisms.
- The Type-II hierarchy \(v_\Delta\ll v\) is postulated here rather than derived.
- The linear seesaw’s small \(\mu_S\) requires an approximate \(U(1)_L\) symmetry.
- Claims based on the preprints **arXiv:2606.28272** and **arXiv:2604.11002** are unverified and should be treated cautiously.

## 5. Verification & Skeptic's Notes
**Approved status:** Skeptic 5/5; Math 3/4.

The neutrino-mass anomaly is **[VERIFIED]**. The specific mechanisms discussed here remain **[THEORETICAL]** because neither has direct experimental confirmation.

Required corrections and qualifications:

1. The Type-II mass formula is \(m_\nu=fv_\Delta/\sqrt{2}\), not \(m_\nu=\sqrt{2}fv_\Delta\).
2. The corrected worked example is \(v_\Delta=\sqrt{2}m_\nu/f=707\ \mathrm{eV}=7.07\times10^{-7}\ \mathrm{GeV}\) for \(m_\nu=0.05\ \mathrm{eV}\) and \(f=10^{-4}\). The earlier values, \(353.55\ \mathrm{eV}\) and \(3.5\times10^{-4}\ \mathrm{GeV}\), contained a factor-of-two error and an eV-to-GeV conversion error of \(10^3\). The qualitative conclusion \(v_\Delta\ll3\ \mathrm{GeV}\) remains valid.
3. In Eq. (5), the branching-ratio denominator’s \(g^4\) should be \(g^2\), consistent with Section 2.2.
4. The Hajer preprints **arXiv:2606.28272** and **arXiv:2604.11002** are unverified and must be flagged.
5. The scalar-potential boundedness conditions are assumed, not derived.

Additional caveats: \(v_\Delta\ll v\) is postulated; the smallness of \(\mu_S\) requires an approximate \(U(1)_L\) symmetry; the \(N\)-\(\bar N\) oscillation signature requires \(\Delta M_N\sim\Gamma_N\); and the linear seesaw must have at least one massless light neutrino in the Dirac limit.

## 6. Visual Representation
![Type-II Triplet Seesaw vs Linear Seesaw in Neutrino Mass Generation: Testability via Doubly-Charged Scalar Searches at the LHC, Charged Lepton Flavor Violation (μ→eγ, μ→3e, μ–e Conversion), and Heavy-Neutrino Collider Signatures](../images/gemini_20261227010307_0.webp)

## 7. Related Concepts
- [Type-I seesaw](type_i_seesaw.md)
- [Neutrino oscillations](neutrino_oscillations.md)
- [Majorana neutrinos](majorana_neutrinos.md)
- [Pseudo-Dirac neutrinos](pseudo_dirac_neutrinos.md)
- [Doubly-charged scalar searches](doubly_charged_scalar_searches.md)

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** Type-II Triplet Seesaw vs Linear Seesaw in Neutrino Mass Generation: Testability via Doubly-Charged Scalar Searches at the LHC, Charged Lepton Flavor Violation (μ→eγ, μ→3e, μ–e Conversion), and Heavy-Neutrino Collider Signatures
**Math Score:** 3/4
**Math Status:** [MATH_CONSISTENT]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=1; UNDECIDABLE=9; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=1

### Conventions & Validity Audit
- **Unit basis:** Natural units ħ = c = k_B = 1 declared in both reports; GeV^n dimensions throughout. ✓
- **Metric signature:** (−,+,+,+) mostly-plus, explicitly declared, with a stated caveat for (+,−,−,−) sources. ✓
- **Planck mass:** M_Pl = (8πG)^(−1/2) = 2.435×10^18 GeV correctly distinguished from m_Pl = 1.221×10^19 GeV (correctly declared as "not directly relevant" here). ✓
- **Symbol Table:** Present and largely complete (Φ, Δ, f_ab, m_ν, μ_S, M, Θ, m_D, ΔM_N, [C_ℓℓ], ρ, BR, T_1/2...). `### Validity Domain & Claim Scope` present in both reports, with [GENERAL] vs [MODEL-DEPENDENT] scopes properly separated — good practice. Minor gaps: τ (proper time) and the PMNS matrix U are used but not declared, which is the root cause of residual UNDECIDABLE verdicts on relational (matrix/BR) equations.
- **Validity conditions:** Perturbative unitarity (λ_i, |f| ≲ 4π), seesaw expansion m_D/μ_S ≪ M, SMEFT validity M_Δ ≫ v, and NNO coherence conditions (ΔM_N vs Γ_N) are all explicitly stated. ✓

### Equations Extracted
19 unique equations across both reports, including: (1) m_ν = (1/√2) f_ab v_Δ; (2) full triplet potential V(Φ,Δ) with λ_1–λ_5; (3) M²_H±± = M²_Δ − v²_Δ λ₃ − ½λ₅ v²_Φ; (4) BR(H±±→ℓℓ) discriminator; (5) SMEFT matching [C_ℓℓ] = (Y_ν)*/4M²; (6) linear-seesaw 3×3-block mass matrix → m_ν ≃ m_D M⁻¹ μ_S^T; (7) mixing hierarchy θ_lin ≃ m_ν/μ_S ≫ θ_canon ≃ √(m_ν/M) iff μ_S ≪ √(m_ν M); (8) P_{N→N̄} = sin²(ΔM_N τ/2), τ_osc = ħ/ΔM_N; (9) Hajer parameterization ⟨m_lh⟩ = |θ⃗||μ⃗_ν|; (10) m_ββ with heavy exchange; (11) cτ_N = ħc/(θ² G_F² M_N⁵/96π³); (12) Planck Σm_ν < 0.12 eV, ΔN_eff < 0.3.

### Dimensional Consistency
- **CONSISTENT (5):** m_ν = f v_Δ/√2 [E]¹ ✓; M²_H±± mass formula all terms [E]² ✓; μ_S ≪ √(m_ν M) [E]¹ ✓; Θ = m_D M⁻¹ [E]⁰ ✓; cτ_N formula [E]⁻¹ ✓.
- **UNDECIDABLE (9):** relational/BR/matrix equations (BR ratio, [C_ℓℓ], Y_ν, θ hierarchy, P_{N→N̄}, m_ν ≃ m_D M⁻¹ μ_S^T, m^I_ββ, and the two worked numerical claims). **Manual check:** all are dimensionally sound — BR and θ are ratios of dimension-0 quantities; m_ββ heavy term ~ Θ²(μ_S/M)m_p = [E]⁰·[E]⁰·[E]¹ ✓; τ_osc = ħ/ΔM_N ✓ (confirmed numerically). No real dimensional error found.
- **No INCONSISTENT verdicts.**

### Dismissed Dimension Flags
- Pre-check flag on θ_lin = m_ν/μ_S vs √(m_ν M): **dismissed** — θ_lin is dimensionless ([E]¹/[E]¹ ✓); √(m_ν M) is [E]¹ and appears only inside the *inequality condition* μ_S ≪ √(m_ν M), where it correctly compares to μ_S [E]¹ (tool-verified CONSISTENT). Symbol-reuse artefact, not an error.

### Topological Analysis
Detector flagged Lie-group/fiber-bundle-type structures: the substantive content is **representation theory of SU(2)_L** — the Yukawa coupling L̄^c iτ₂ Δ L uses the SU(2) antisymmetric invariant tensor ε (τ₂), a standard group-theoretic fact, and lepton number U(1)_L is an approximate *global* symmetry ('t Hooft naturalness), not a topological winding/charge. No homotopy groups, characteristic classes, or nontrivial bundles are actually invoked. Assessment: **not genuinely topological**; the group-theoretic structures present are valid and standard. Point 3 awarded via the fallback (dimensional verification passed fully).

### Numerical Benchmarks
- **CLAIM_VERIFIED:** τ_osc = ħ/ΔM_N = 6.58212×10⁻²⁵ GeV·s / 10⁻²² GeV = 6.58×10⁻³ s — exact match (rel. error 0). ✓
- **CLAIM_VERIFIED:** H₀ tension 73.04 ± 1.04 vs 67.36 ± 0.54 → 4.85σ, Δχ² = 23.49 (1 dof) — matches the report's quoted 4.85σ / 23.5 exactly. ✓
- **CLAIM_MISMATCH (1):** the Type-II worked example. From Eq.(1), m_ν = f v_Δ/√2 ⇒ v_Δ = √2 m_ν/f = 707 eV; the report instead computes m_ν/(√2 f) = 353.55 eV (factor-2 inconsistency with its own Eq.(1)) and then converts "353.55 eV = 3.5×10⁻⁴ GeV" — **the eV→GeV conversion is wrong by 10³**: 353.55 eV = 3.5355×10⁻⁷ GeV (tool-verified mismatch, ratio 10³). The qualitative conclusion (v_Δ ≪ ρ-parameter bound ~3 GeV) survives, but the quoted number must be corrected to ~3.5×10⁻⁷–7×10⁻⁷ GeV.

### Assessment
The structural mathematics of both reports is sound: all dimensional checks pass (0 INCONSISTENT, 0 confirmed flags), the linear-seesaw mass relation and its limits μ_S→0 and M→∞ are symbolically verified, and the H₀-tension and NNO-timescale numbers match deterministic evaluation. However, the Type-II worked example contains a real arithmetic defect — a factor-2 inconsistency with its own Eq.(1) and a 10³ eV→GeV conversion error (353.55 eV ≠ 3.5×10⁻⁴ GeV) — which precludes awarding a perfect score and must be corrected before the report can be treated as fully verified. Status: [MATH_CONSISTENT] at 3/4, with one CLAIM_MISMATCH requiring manuscript revision.
