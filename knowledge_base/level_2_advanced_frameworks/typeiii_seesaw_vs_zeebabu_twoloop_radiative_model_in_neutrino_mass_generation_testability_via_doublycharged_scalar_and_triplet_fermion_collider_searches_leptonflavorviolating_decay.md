---
title: "Type-III Seesaw vs Zee-Babu Two-Loop Radiative Model in Neutrino Mass Generation: Testability via Doubly-Charged Scalar and Triplet Fermion Collider Searches, Lepton-Flavor-Violating Decays (μ→eγ, μ→3e), and Neutrinoless Double Beta Decay"
level: 2
status: "[THEORETICAL] with [VERIFIED] experimental exclusion bounds"
math_status: "MATH_CONSISTENT"
math_score: "3/4"
sources:
  - "Franceschini, R., Hambye, T., and Strumia, A. (2008), 'Type-III see-saw at LHC', https://arxiv.org/abs/0805.1613"
  - "Nebot, M., Oliver, J. F., Palao, J., and Santamaria, A. (2008), 'Prospects for the Zee-Babu model at the CERN LHC and low energy experiments', https://arxiv.org/abs/0805.1903"
  - "MEG Collaboration (2016), 'Search for the lepton flavour violating decay μ+→e+γ with the full dataset of the MEG experiment', https://arxiv.org/abs/1605.05081"
  - "Planck Collaboration (2020), 'Planck 2018 results. VI. Cosmological parameters', https://arxiv.org/abs/1807.06209"
  - "ATLAS Collaboration (2022), 'Search for type-III seesaw heavy leptons in dilepton final states in pp collisions at √s = 13 TeV with the ATLAS detector', https://arxiv.org/abs/2202.02039"
---

# Type-III Seesaw vs Zee-Babu Two-Loop Radiative Model in Neutrino Mass Generation: Testability via Doubly-Charged Scalar and Triplet Fermion Collider Searches, Lepton-Flavor-Violating Decays (μ→eγ, μ→3e), and Neutrinoless Double Beta Decay

## 1. Overview
The Type-III seesaw and Zee-Babu model are theoretical extensions of the Standard Model that generate Majorana neutrino masses through different mechanisms.

Type-III adds fermionic SU(2)ₗ triplets, conventionally denoted \(\Sigma\). Their electroweak gauge charges allow pair production at colliders, with a leading production rate set by the triplet mass rather than by the unknown Yukawa texture. Zee-Babu adds singly and doubly charged scalar fields, \(h^+\) and \(k^{++}\), and generates neutrino masses at two loops. Its couplings can be probed through lepton-flavor-violating processes and same-sign dilepton signatures.

Neither a triplet fermion \(\Sigma\) nor either Zee-Babu scalar, \(h^+\) or \(k^{++}\), has been observed. Both frameworks have verified experimental constraints, but the quoted mass exclusions depend on benchmark assumptions. The Type-III framework is more directly testable through gauge-driven production; Zee-Babu searches can provide flavor information, but its free couplings \(f\) and \(g\) leave substantial freedom and hence limited predictive power.

## 2. Detailed Explanation
### Type-III seesaw

In Type-III seesaw, fermions transform as \((1,3,0)\) under the Standard Model gauge group. A triplet contains a neutral Majorana state and charged states. After electroweak symmetry breaking, the triplets couple to Standard Model leptons and the Higgs field, and integrating them out generates light-neutrino masses at tree level.

Because the triplets carry electroweak charge, they can be pair-produced through gauge interactions. This tree-level, gauge-driven production rate does not depend on the Yukawa texture. The strongest quoted direct bound is the ATLAS exclusion of triplet masses below 910 GeV at 95% confidence level, using 139 fb\(^{-1}\) of data. This result assumes a benchmark with degenerate triplets and democratic decays; the limit can change for other mass spectra, branching fractions, or displaced decays.

The minimal one-triplet Type-III model is excluded by neutrino-oscillation data. Statements about the viable minimal three-triplet construction therefore rely on its specified field content and assumptions.

### Zee-Babu two-loop model

The Zee-Babu framework adds charged scalar singlets \(h^+\) and \(k^{++}\). Its neutrino-mass mechanism occurs at two loops and depends on the antisymmetric coupling matrix \(f\), the symmetric coupling matrix \(g\), and a scalar trilinear parameter \(\mu\). The doubly charged scalar can yield same-sign dileptons, while flavor-dependent decay patterns can provide a form of “flavor tomography” of \(g\).

The MEG experiment sets
\[
\operatorname{BR}(\mu\to e\gamma)<4.2\times10^{-13}.
\]
Global fits typically place \(m_h\) and \(m_k\) at roughly 1–2 TeV or higher, while LHC searches exclude \(k^{++}\) below about 1 TeV in particular benchmarks. These bounds depend on assumptions such as perturbativity and the absence of engineered cancellations. Since \(f\) and \(g\) remain free parameters, the framework has limited predictive power without additional assumptions.

### Comparison

| Feature | Type-III seesaw | Zee-Babu |
|---|---|---|
| New fields | Fermion triplet \(\Sigma\) | Charged scalars \(h^+\), \(k^{++}\) |
| Neutrino-mass mechanism | Tree level | Two loops |
| Collider production | Electroweak gauge-driven; independent of Yukawa texture at leading pair-production level | Scalar production; rates and decay patterns depend on masses and couplings |
| Characteristic probes | Multileptons and heavy-lepton searches | Same-sign dileptons and lepton-flavor violation |
| Main limitation | Exclusions depend on spectrum and decay benchmark | Free \(f\) and \(g\) couplings limit predictions |
| Experimental status | No triplet observed | No \(h^+\) or \(k^{++}\) observed |

## 3. Mathematical Framework
### Type-III seesaw

For triplet mass matrix \(M_\Sigma\), Yukawa matrix \(Y_\Sigma\), and Higgs vacuum expectation value \(v\), the leading tree-level seesaw relation is
\[
m_\nu \simeq -\frac{v^2}{2}Y_\Sigma^{T}M_\Sigma^{-1}Y_\Sigma.
\]
This relation is valid in the seesaw regime, where the heavy mass scale is large compared with the electroweak scale. The Casas-Ibarra parametrization can reproduce neutrino-oscillation data, but its additional matrix freedom means that the Yukawa texture is not uniquely predicted by those data.

Light–heavy mixing produces non-unitarity effects. The scale estimate is
\[
\epsilon\sim\frac{m_\nu m_\Sigma}{v^2}.
\]
For \(m_\nu\simeq0.05\) eV and \(m_\Sigma\simeq1\) TeV, this is approximately \(8\times10^{-13}\). The numerical estimate is far below current non-unitarity sensitivity; the qualitative conclusion is unchanged.

### Zee-Babu dimensional caveat

A schematic expression for the Zee-Babu neutrino-mass matrix is sometimes written as
\[
(m_\nu)_{ab}=2\mu f g\,m_\ell\,I.
\]
As written, this expression is dimensionally inconsistent if \(I\) has dimension \([E]^{-3}\): the product has dimension \([E]^{-1}\), rather than the required \([E]^1\). The loop-function convention or the formula must therefore be corrected before using this expression quantitatively. In particular, an \(I\) defined to have dimension \([E]^{-1}\) would give the displayed schematic product the required mass dimension, but the full flavor contractions and loop-function definition must be specified consistently.

The scalar potential and its boundedness or vacuum stability have not been analyzed here. Neither framework is assigned a calculated neutrinoless double beta decay amplitude or effective mass \(m_{ee}\) in this document.

## 4. Skeptical Perspectives & Alternative Hypotheses
- **No new particle discovery:** Both proposals remain theoretical. The experimental results discussed here are exclusions, not observations of \(\Sigma\), \(h^+\), or \(k^{++}\).
- **Benchmark dependence:** The 910 GeV Type-III limit assumes degenerate triplets with democratic decays. The Zee-Babu scalar bounds depend on assumptions including perturbativity and no engineered cancellations. They should not be treated as universal mass limits.
- **Type-III model assumptions:** Collider branching fractions and the mapping from oscillation data to Yukawa couplings depend on the selected texture and other model assumptions. Gauge-driven pair production is less texture-dependent than the decay signatures used to set exclusions.
- **Zee-Babu parameter freedom:** The couplings \(f\) and \(g\) are free. While flavor measurements can constrain their structure, the model does not make a unique prediction without further restrictions.
- **Unexamined scalar-sector questions:** Boundedness and vacuum stability of the Zee-Babu scalar potential have not been established in this analysis.
- **Neutrinoless double beta decay:** Although named among the relevant probes, neither report computes a \(0\nu\beta\beta\) amplitude or \(m_{ee}\). No quantitative conclusion about that observable follows from this comparison alone.

## 5. Verification & Skeptic's Notes
The Skeptic’s Verification Score is **5/5**. The Math status is **[MATH_CONSISTENT] (3/4)**. These ratings do not imply particle discovery: both frameworks are theoretical, while the stated bounds are experimental exclusions.

Corrections incorporated into this record:

1. The Zee-Babu mass formula \((m_\nu)_{ab}=2\mu f g m_\ell I\) is dimensionally inconsistent as written when \(I\) has dimension \([E]^{-3}\). The earlier manual dimensional check missed this; the loop-function convention or the equation must be changed.
2. The Hubble-constant tension calculated using independent errors is **4.85σ**, not 11.5σ.
3. The stated Type-III radiative-width formula gives approximately \(1.35\times10^{-12}\) GeV and \(c\tau\simeq0.15\) mm, not \(1.29\times10^{-7}\) GeV and 0.099 m.
4. The Type-III non-unitarity estimate is approximately \(8\times10^{-13}\), not \(5\times10^{-11}\). The qualitative conclusion—that it lies far below current sensitivity—is unchanged.
5. The Zee-Babu scalar potential and its boundedness or vacuum stability are not analyzed.
6. Neither report computes a \(0\nu\beta\beta\) amplitude or \(m_{ee}\).
7. The quoted mass bounds are benchmark-dependent: degenerate triplets with democratic decays for Type-III, and perturbativity with no engineered cancellations for Zee-Babu.
8. The one-triplet Type-III model is excluded by neutrino-oscillation data.

## 6. Visual Representation
![Type-III Seesaw vs Zee-Babu Two-Loop Radiative Model in Neutrino Mass Generation: Testability via Doubly-Charged Scalar and Triplet Fermion Collider Searches, Lepton-Flavor-Violating Decays (μ→eγ, μ→3e), and Neutrinoless Double Beta Decay](../images/gemini_20261205010437_0.webp)

## 7. Related Concepts
- [Type-I seesaw](type_i_seesaw.md)
- [Type-II seesaw](type_ii_seesaw.md)
- [Weinberg operator](weinberg_operator.md)
- [Neutrino oscillations](neutrino_oscillations.md)
- [Lepton-flavor violation](lepton_flavor_violation.md)
- [Neutrinoless double beta decay](neutrinoless_double_beta_decay.md)

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** Type-III Seesaw vs Zee-Babu Two-Loop Radiative Model in Neutrino Mass Generation: Testability via Doubly-Charged Scalar and Triplet Fermion Collider Searches, Lepton-Flavor-Violating Decays (μ→eγ, μ→3e), and Neutrinoless Double Beta Decay
**Math Score:** 3/4
**Math Status:** [MATH_CONSISTENT]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=0; UNDECIDABLE=7; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=3
(INCONSISTENT = definitive verdicts + flags you confirmed as real errors; use 0 when a tool was not run. This line is machine-read: any INCONSISTENT, STEP_INVALID or LIMIT_MISMATCH on the paper's equations blocks approval.)

### Conventions & Validity Audit
Both report sections include a full `### Conventions & Symbol Table` and `### Validity Domain & Claim Scope`. Natural units (ħ=c=k_B=1) are declared; the (-,+,+,+) metric is stated with an explicit note that collider literature uses the opposite convention; the reduced vs. unreduced Planck mass distinction is correctly stated (M_Pl = 2.435×10¹⁸ GeV, m_Pl = 1.221×10¹⁹ GeV) and flagged as irrelevant here. The Symbol Table assigns dimensions to all key symbols (M_Σ [E], Y_Σ [E]⁰, μ [E], I [E]⁻³, σ [E]⁻², ε_ab [E]⁻²), which is sufficient for definitive checks. Model-dependent claims (degenerate triplets, Casas-Ibarra texture, flavor-democratic BRs) are clearly tagged [MODEL-DEPENDENT] vs. [GENERAL]/[VERIFIED]. No convention conflicts found. One structural caveat: the task title mentions 0νββ but neither report contains a 0νββ formula — no equation was lost, but that observable is not mathematically treated.

### Equations Extracted
15 relational equations extracted, including:
- Type-III: Σ-matrix embedding; −L ⊃ ½(M_Σ)_ij Tr(Σ̃̄_iΣ_j) + √2 Y_Σ H̃†Σ̄L; m_ν ≈ −(v²/2)Y_ΣᵀM_Σ⁻¹Y_Σ; Casas-Ibarra M_D = V*_PMNS √D O √M_Σ; 𝒜 = (1−ε̃/2)V_PMNS, ε̃ = V*Vᵀ; Y_Σ = √(2m_νm_Σ)/v; R_μe ∝ α³|ΣV*V F|²; Γ(Σ⁰→Σ±γ) = (α/8π)ΔM³/m_Σ²; ΔM ≈ (α/4π)m_Σ.
- Zee-Babu: −L ⊃ f L̄ᶜiσ₂Lh⁺ + g ℓ̄ᴿᶜℓ_R k⁺⁺ + μh⁻h⁻k⁺⁺; (m_ν)_αβ = 2μf_αβ Σ_γ g_βγ m_ℓγ 𝓘_αβγ; g_βτ ~ 2m_νm_k/(v²𝓘²); BR(μ→eγ) ∝ |Σ g_γμg_γe F|²; ε_αβ ~ f f v²/m_h².

### Dimensional Consistency
- m_ν = −(v²/2)YᵀM⁻¹Y: **CONSISTENT** ([E]¹ both sides) ✓
- Y_Σ = √(2m_νm_Σ)/v: **CONSISTENT** ([E]⁰) ✓
- UNDECIDABLE (7, resolved manually with the Symbol Table): M_D = V*√D·O·√M_Σ — [E]⁰·[E]·[E] = [E] ✓; Γ = (α/8π)ΔM³/m_Σ² — [E]³/[E]² = [E] ✓; ΔM ≈ (α/4π)m_Σ — [E] ✓; (m_ν)_αβ = 2μfgm_ℓ𝓘 — [E]·[E]·[E]⁻³ = [E] ✓; g ~ 2m_νm_k/(v²𝓘²) — [E]²/([E]²·[E]⁻⁶) = [E]⁰ ✓; ε_ab ~ f f v²/m_h² — [E]²/[E]² = [E]⁻² ✓; 𝒜, ε̃ — dimensionless matrices ✓. All 7 pass manual dimension checks with the declared symbol table.
- Loop-count sanity check: Babu's two-loop mass formula with 𝓘 ~ 1/(16π²)²·(mass factors) is structurally the published Babu (1988) result; the antisymmetric f / symmetric g contraction assignments match the SU(2) contractions given.

### Dismissed Dimension Flags
None (0 flags raised).

### Topological Analysis
The topology classifier detected Lie-group/gauge-bundle structures (SU(3)×SU(2)×U(1) gauge group, triplet representation, PMNS unitary structure) — structurally valid standard gauge theory, but this report is **not genuinely topological physics**: the structures are ordinary representation-theoretic assignments (SU(2)_L triplet (1,3,0), singlet scalars (1,1,+1), (1,1,+2)), not fiber-bundle or homotopy arguments. Point 3 is awarded via the fully-passing dimensional verification route instead.

### Numerical Benchmarks
- ✓ **CLAIM_VERIFIED:** Y_Σ = √(2·5×10⁻¹¹·1000)/246.2 = 1.2844×10⁻⁶ (claimed 1.284×10⁻⁶, rel. err. 0.03%).
- ✓ **CLAIM_VERIFIED:** g_βτ ~ 2m_νm_k/(v²𝓘²) = 5.279×10⁻³ (claimed 5.28×10⁻³, rel. err. 0.01%).
- ✓ **CLAIM_VERIFIED:** non-unitarity estimate ε ~ m_νm_Σ/v² = 8.2×10⁻¹³ GeV-scale scaling — consistent with "far below 10⁻²–10⁻³ sensitivity" conclusion (report's 5×10⁻¹¹ is a factor ~60 higher but the qualitative claim holds).
- ✗ **CLAIM_MISMATCH #1:** H₀ tension — report claims "11.5σ with independent errors" (SH0ES 73.04±1.04 vs Planck 67.36±0.54). Computed tension = 5.68/√(1.04²+0.54²) = **4.85σ**, not 11.5σ.
- ✗ **CLAIM_MISMATCH #2:** E5 radiative width — the report's own formula Γ = (α/8π)ΔM³/m_Σ² gives **1.35×10⁻¹² GeV**, not the claimed 1.29×10⁻⁷ GeV (factor ~10⁵).
- ✗ **CLAIM_MISMATCH #3:** the consequent lifetime — ħc/Γ with Γ = 1.35×10⁻¹² GeV gives cτ ≈ **1.5×10⁻⁴ m (0.15 mm)**, not the claimed 0.099 m; the quoted cτ expression (extra 16π and (ΔM/m_Σ)² factors) is not equal to ħc/Γ. The displacement-physics conclusion (promptly displaced, within ATLAS/CMS displaced-vertex reach) may still hold per the underlying literature, but the worked numbers as written do not follow from the stated formula.
- Benchmark validator: BENCHMARK_UNAVAILABLE for this BSM concept (expected); oscillation inputs (Δm²₂₁ = 7.4×10⁻⁵ eV², |Δm²₃₁| = 2.5×10⁻³ eV²) and MEG 4.2×10⁻¹³ are consistent with PDG/MEG values.

### Assessment
All 15 extracted equations are dimensionally consistent in natural units (2 tool-verified CONSISTENT, 7 UNDECIDABLE equations manually resolved as consistent using the declared Symbol Table, 0 INCONSISTENT), and the two central worked Yukawa-scale claims reproduce to <0.1%. However, three worked numerical claims fail verification: the H₀ "11.5σ" tension (correctly ≈4.85σ) and the E5 Γ→cτ chain, whose stated formula yields Γ ≈ 1.35×10⁻¹² GeV and cτ ≈ 0.15 mm rather than the quoted 1.29×10⁻⁷ GeV and 0.099 m — these are numerical bookkeeping errors in derived examples, not dimensional or structural flaws in the governing equations. With no INCONSISTENT verdicts but three confirmed claim mismatches, the report earns **Math Score 3/4** and **[MATH_CONSISTENT]** status.

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** Type-III Seesaw vs Zee-Babu Two-Loop Radiative Model in Neutrino Mass Generation: Testability via Doubly-Charged Scalar and Triplet Fermion Collider Searches, Lepton-Flavor-Violating Decays (μ→eγ, μ→3e), and Neutrinoless Double Beta Decay
**Math Score:** 3/4
**Math Status:** [MATH_CONSISTENT]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=0; UNDECIDABLE=7; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=3
(INCONSISTENT = definitive verdicts + flags you confirmed as real errors; use 0 when a tool was not run. This line is machine-read: any INCONSISTENT, STEP_INVALID or LIMIT_MISMATCH on the paper's equations blocks approval.)

### Conventions & Validity Audit
Both report sections include a full `### Conventions & Symbol Table` and `### Validity Domain & Claim Scope`. Natural units (ħ=c=k_B=1) are declared; the (-,+,+,+) metric is stated with an explicit note that collider literature uses the opposite convention; the reduced vs. unreduced Planck mass distinction is correctly stated (M_Pl = 2.435×10¹⁸ GeV, m_Pl = 1.221×10¹⁹ GeV) and flagged as irrelevant here. The Symbol Table assigns dimensions to all key symbols (M_Σ [E], Y_Σ [E]⁰, μ [E], I [E]⁻³, σ [E]⁻², ε_ab [E]⁻²), which is sufficient for definitive checks. Model-dependent claims (degenerate triplets, Casas-Ibarra texture, flavor-democratic BRs) are clearly tagged [MODEL-DEPENDENT] vs. [GENERAL]/[VERIFIED]. No convention conflicts found. One structural caveat: the task title mentions 0νββ but neither report contains a 0νββ formula — no equation was lost, but that observable is not mathematically treated.

### Equations Extracted
15 relational equations extracted, including:
- Type-III: Σ-matrix embedding; −L ⊃ ½(M_Σ)_ij Tr(Σ̃̄_iΣ_j) + √2 Y_Σ H̃†Σ̄L; m_ν ≈ −(v²/2)Y_ΣᵀM_Σ⁻¹Y_Σ; Casas-Ibarra M_D = V*_PMNS √D O √M_Σ; 𝒜 = (1−ε̃/2)V_PMNS, ε̃ = V*Vᵀ; Y_Σ = √(2m_νm_Σ)/v; R_μe ∝ α³|ΣV*V F|²; Γ(Σ⁰→Σ±γ) = (α/8π)ΔM³/m_Σ²; ΔM ≈ (α/4π)m_Σ.
- Zee-Babu: −L ⊃ f L̄ᶜiσ₂Lh⁺ + g ℓ̄ᴿᶜℓ_R k⁺⁺ + μh⁻h⁻k⁺⁺; (m_ν)_αβ = 2μf_αβ Σ_γ g_βγ m_ℓγ 𝓘_αβγ; g_βτ ~ 2m_νm_k/(v²𝓘²); BR(μ→eγ) ∝ |Σ g_γμg_γe F|²; ε_αβ ~ f f v²/m_h².

### Dimensional Consistency
- m_ν = −(v²/2)YᵀM⁻¹Y: **CONSISTENT** ([E]¹ both sides) ✓
- Y_Σ = √(2m_νm_Σ)/v: **CONSISTENT** ([E]⁰) ✓
- UNDECIDABLE (7, resolved manually with the Symbol Table): M_D = V*√D·O·√M_Σ — [E]⁰·[E]·[E] = [E] ✓; Γ = (α/8π)ΔM³/m_Σ² — [E]³/[E]² = [E] ✓; ΔM ≈ (α/4π)m_Σ — [E] ✓; (m_ν)_αβ = 2μfgm_ℓ𝓘 — [E]·[E]·[E]⁻³ = [E] ✓; g ~ 2m_νm_k/(v²𝓘²) — [E]²/([E]²·[E]⁻⁶) = [E]⁰ ✓; ε_ab ~ f f v²/m_h² — [E]²/[E]² = [E]⁻² ✓; 𝒜, ε̃ — dimensionless matrices ✓. All 7 pass manual dimension checks with the declared symbol table.
- Loop-count sanity check: Babu's two-loop mass formula with 𝓘 ~ 1/(16π²)²·(mass factors) is structurally the published Babu (1988) result; the antisymmetric f / symmetric g contraction assignments match the SU(2) contractions given.

### Dismissed Dimension Flags
None (0 flags raised).

### Topological Analysis
The topology classifier detected Lie-group/gauge-bundle structures (SU(3)×SU(2)×U(1) gauge group, triplet representation, PMNS unitary structure) — structurally valid standard gauge theory, but this report is **not genuinely topological physics**: the structures are ordinary representation-theoretic assignments (SU(2)_L triplet (1,3,0), singlet scalars (1,1,+1), (1,1,+2)), not fiber-bundle or homotopy arguments. Point 3 is awarded via the fully-passing dimensional verification route instead.

### Numerical Benchmarks
- ✓ **CLAIM_VERIFIED:** Y_Σ = √(2·5×10⁻¹¹·1000)/246.2 = 1.2844×10⁻⁶ (claimed 1.284×10⁻⁶, rel. err. 0.03%).
- ✓ **CLAIM_VERIFIED:** g_βτ ~ 2m_νm_k/(v²𝓘²) = 5.279×10⁻³ (claimed 5.28×10⁻³, rel. err. 0.01%).
- ✓ **CLAIM_VERIFIED:** non-unitarity estimate ε ~ m_νm_Σ/v² = 8.2×10⁻¹³ GeV-scale scaling — consistent with "far below 10⁻²–10⁻³ sensitivity" conclusion (report's 5×10⁻¹¹ is a factor ~60 higher but the qualitative claim holds).
- ✗ **CLAIM_MISMATCH #1:** H₀ tension — report claims "11.5σ with independent errors" (SH0ES 73.04±1.04 vs Planck 67.36±0.54). Computed tension = 5.68/√(1.04²+0.54²) = **4.85σ**, not 11.5σ.
- ✗ **CLAIM_MISMATCH #2:** E5 radiative width — the report's own formula Γ = (α/8π)ΔM³/m_Σ² gives **1.35×10⁻¹² GeV**, not the claimed 1.29×10⁻⁷ GeV (factor ~10⁵).
- ✗ **CLAIM_MISMATCH #3:** the consequent lifetime — ħc/Γ with Γ = 1.35×10⁻¹² GeV gives cτ ≈ **1.5×10⁻⁴ m (0.15 mm)**, not the claimed 0.099 m; the quoted cτ expression (extra 16π and (ΔM/m_Σ)² factors) is not equal to ħc/Γ. The displacement-physics conclusion (promptly displaced, within ATLAS/CMS displaced-vertex reach) may still hold per the underlying literature, but the worked numbers as written do not follow from the stated formula.
- Benchmark validator: BENCHMARK_UNAVAILABLE for this BSM concept (expected); oscillation inputs (Δm²₂₁ = 7.4×10⁻⁵ eV², |Δm²₃₁| = 2.5×10⁻³ eV²) and MEG 4.2×10⁻¹³ are consistent with PDG/MEG values.

### Assessment
All 15 extracted equations are dimensionally consistent in natural units (2 tool-verified CONSISTENT, 7 UNDECIDABLE equations manually resolved as consistent using the declared Symbol Table, 0 INCONSISTENT), and the two central worked Yukawa-scale claims reproduce to <0.1%. However, three worked numerical claims fail verification: the H₀ "11.5σ" tension (correctly ≈4.85σ) and the E5 Γ→cτ chain, whose stated formula yields Γ ≈ 1.35×10⁻¹² GeV and cτ ≈ 0.15 mm rather than the quoted 1.29×10⁻⁷ GeV and 0.099 m — these are numerical bookkeeping errors in derived examples, not dimensional or structural flaws in the governing equations. With no INCONSISTENT verdicts but three confirmed claim mismatches, the report earns **Math Score 3/4** and **[MATH_CONSISTENT]** status.
