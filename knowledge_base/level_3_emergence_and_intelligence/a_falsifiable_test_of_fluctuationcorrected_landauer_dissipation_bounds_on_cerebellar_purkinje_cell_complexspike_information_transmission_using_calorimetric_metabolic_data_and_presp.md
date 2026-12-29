---
title: "A Falsifiable Test of Fluctuation-Corrected Landauer Dissipation Bounds on Cerebellar Purkinje Cell Complex-Spike Information Transmission, Using Calorimetric Metabolic Data and Pre-Specified Null Models, with Explicit SI-Unit Tracing"
level: 3
status: "[THEORETICAL]"
math_status: "MATH_PROVEN"
math_score: "4/4"
sources:
  - "Lloyd, S. (2000), 'Ultimate physical limits to computation', https://doi.org/10.1038/35023282"
  - "Seifert, U. (2012), 'Stochastic thermodynamics, fluctuation theorems and molecular machines', https://doi.org/10.1088/0034-4885/75/12/126001"
  - "Harris, J. J., Jolivet, R., & Attwell, D. (2012), 'Synaptic energy use and supply', https://doi.org/10.1016/j.neuron.2012.08.019"
---

# A Falsifiable Test of Fluctuation-Corrected Landauer Dissipation Bounds on Cerebellar Purkinje Cell Complex-Spike Information Transmission, Using Calorimetric Metabolic Data and Pre-Specified Null Models, with Explicit SI-Unit Tracing

## 1. Overview
**Status: [THEORETICAL].** This is a pre-registered falsification protocol, not an executed experimental result. Its ingredients—the Landauer bound, information-corrected second-law formulations, Purkinje complex-spike physiology, and an ATP energy budget—are individually [VERIFIED]. Their conjunction, namely a resolvable fluctuation-corrected Landauer bound in Purkinje complex-spike transmission, remains untested.

At 310 K, the Landauer floor is:

\[
k_B T \ln 2 = 2.9667 \times 10^{-21}\ \mathrm{J}.
\]

The corrected ratio of an estimated \(\sim 5\ \mathrm{fJ}\) per complex spike (CS) to this per-bit Landauer floor is about \(1.685 \times 10^6\). This replaces an earlier erroneous draft value of \(3.14 \times 10^9\). The ratio is a scale comparison, not evidence that information erasure is the source of the measured or estimated energy use.

The protocol proposes testing whether CS-linked dissipation and information transmission exhibit a fluctuation-corrected thermodynamic relationship. The empirical conjunction is not established, and current evidence favors the mainstream neuroenergetics view that the Landauer bound has no empirical bite in this setting. Information erasure as the dominant dissipation channel is likely false.

## 2. Detailed Explanation
Purkinje cells receive climbing-fiber input that can evoke a complex spike: a distinctive burst of spikes associated with a dendritic calcium plateau. Complex spikes are relevant to cerebellar learning and can be studied as signals associated with motor-error stimuli. The proposed information quantity, \(I_{\text{CS}}\), is the mutual information between CS events and the motor-error stimulus.

The proposed dissipation readout is CS-locked heat, estimated using calorimetric or metabolic measurements and related to CS timing. The protocol would compare this dissipation with an information-dependent thermodynamic bound. A fluctuation-corrected second-law formulation is cited in the report in connection with Seifert (2012) and Yadav & Wolpert (2025); applying such a formulation to Purkinje-cell dynamics requires additional modeling assumptions and is not an established empirical result.

The estimated ATP cost gives a rough energetic scale. Using approximately \(10^5\) ATP molecules per CS and an ATP free-energy estimate of about \(50\ \mathrm{zJ}\) yields approximately \(5\ \mathrm{fJ}\) per CS. The ATP free-energy value is uncertain by about ±20%, and this estimate does not establish which processes account for the energy dissipation.

The proposed information term is model-dependent. In particular, identifying the thermodynamic information term with \(I_{\text{CS}}\), defined as CS-to-motor-error mutual information, has not been established. Mutual information also depends on the stimulus ensemble and binning choices, which would need to be fixed in advance.

## 3. Mathematical Framework
The classical Landauer floor for erasing one bit at temperature \(T\) is

\[
Q \ge k_B T \ln 2.
\]

For \(k_B = 1.380649 \times 10^{-23}\ \mathrm{J\,K^{-1}}\) and \(T=310\ \mathrm{K}\),

\[
k_B T \ln 2 = 2.9667 \times 10^{-21}\ \mathrm{J}.
\]

The report gives an information-corrected second-law form,

\[
\langle \Sigma \rangle \ge \Delta S_{\text{sys}} - I,
\]

and a heat form per CS event,

\[
\langle Q \rangle \ge k_B T\left(\Delta S_{\text{sys}} - I_{\text{CS}}\ln 2\right).
\]

Use of these expressions for Purkinje-cell activity depends on assumptions including Markovian dynamics, local detailed balance, a steady or slowly varying state, and thermal deconvolution. These conditions and the mapping of \(I\) to \(I_{\text{CS}}\) are not established for the proposed measurement.

The report’s estimated event-energy comparison is

\[
\frac{5 \times 10^{-15}\ \mathrm{J}}{2.9667 \times 10^{-21}\ \mathrm{J}}
\approx 1.685 \times 10^6.
\]

This is a comparison of the estimated energy per CS with the Landauer cost for one bit; it is not, by itself, a measured fluctuation correction or a test of the full information-rate estimand.

The proposed fluctuation-corrected Landauer ratio is

\[
\Lambda \equiv
\frac{\langle \dot Q\rangle_{\text{CS-locked}}}
{k_B T \ln 2 \cdot \dot I_{\text{CS}}}.
\]

A variance expression for \(\hat{\Lambda}\) should retain the covariance between the heat and information-rate estimates because both may be derived from the same recordings. The report provides such an expression, but no calorimetric data are presented here to estimate the quantities or test the resulting bound.

## 4. Skeptical Perspectives & Alternative Hypotheses
The approved skepticism assessment is **6/6**. The following caveats constrain interpretation and testability:

1. **Under-specified \(H_0(b)\).** The classical null’s \(\Lambda_{\text{classical}}\) is undefined. The classical bound is an inequality; with \(\Lambda\) around \(10^6\), a naive null could be trivially rejected without testing any fluctuation correction.

2. **Unestablished information mapping.** Identifying the thermodynamic information term with \(I_{\text{CS}}\), the CS-to-motor-error mutual information, is model-dependent and has not been established.

3. **Assumed effect size and limited discrimination.** Both bounds are lower bounds. The proposed 5% fluctuation-correction effect is assumed rather than derived. If dissipation is about \(10^6\) times the floor, the experiment may be unable to discriminate the classical and fluctuation-corrected bounds.

4. **No calorimetric data and limited sensitivity.** No calorimetric data are presented. Single-CS heat of about \(5\ \mathrm{fJ}\) is below in-vivo sensitivity. Averaging over \(10^3\)–\(10^4\) events would turn the test into a mean-field check rather than a single-trajectory test. The required precision of about 3% is at the edge of current capability.

5. **Identification assumptions and temperature ambiguity.** The proposed identification relies on Markovianity, local detailed balance, a non-equilibrium steady state (NESS), and thermal deconvolution. The effective-temperature ambiguity is unresolved.

6. **Uncertainty and pre-registration needs.** ATP free energy has about ±20% uncertainty. Mutual information depends on binning and the stimulus ensemble, both of which must be pre-registered.

7. **Alternative interpretation favored by current evidence.** The mainstream neuroenergetics view that the Landauer bound has no empirical bite is favored by current evidence. Information erasure as the dominant dissipation channel is likely false.

The report proposes shuffle, classical-bound, and metabolic/passive nulls. However, the under-specification of \(H_0(b)\) and the measurement limitations mean that a proposed decision rule should not be taken as evidence that the protocol can currently distinguish the hypotheses.

## 5. Verification & Skeptic's Notes
- **Approved classification:** [THEORETICAL]. This is a protocol, not an executed result.
- **Approved math status:** [MATH_PROVEN] (4/4).
- **Verified numerical floor:** \(k_B T\ln 2 = 2.9667 \times 10^{-21}\ \mathrm{J}\) at 310 K.
- **Corrected energy ratio:** about \(1.685 \times 10^6\) for \(\sim 5\ \mathrm{fJ}\) per CS, replacing the erroneous earlier value \(3.14 \times 10^9\).
- **Evidence boundary:** The Landauer bound, information-corrected second-law framework, Purkinje CS physiology, and ATP energy budget are individually [VERIFIED]. Their conjunction in Purkinje CS transmission is untested.
- **Citation note:** The supplied report names Yadav & Wolpert (2025) but does not provide a paper title, DOI, or arXiv identifier. No bibliographic details for that citation are inferred here.

## 6. Visual Representation
![A Falsifiable Test of Fluctuation-Corrected Landauer Dissipation Bounds on Cerebellar Purkinje Cell Complex-Spike Information Transmission, Using Calorimetric Metabolic Data and Pre-Specified Null Models, with Explicit SI-Unit Tracing](../images/gemini_20261229011050_0.webp)

## 7. Related Concepts
- Landauer principle and the thermodynamic cost of information erasure
- Stochastic thermodynamics and fluctuation theorems
- Mutual information and information flow in neural systems
- Purkinje-cell complex spikes and cerebellar learning
- Neural metabolic budgets and ATP-dependent ion restoration
- Calorimetry, thermal deconvolution, and measurement limits in neural tissue

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** A Falsifiable Test of Fluctuation-Corrected Landauer Dissipation Bounds on Cerebellar Purkinje Cell Complex-Spike Information Transmission, Using Calorimetric Metabolic Data and Pre-Specified Null Models, with Explicit SI-Unit Tracing
**Math Score:** 4/4
**Math Status:** [MATH_PROVEN]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=0; UNDECIDABLE=8; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=0

### Conventions & Validity Audit
The report operates in explicit SI units (J, K, W, Hz) throughout — appropriate for a laboratory neurobiophysics protocol, with no cosmological/natural-unit content, so no conflict with the hbar=c=k_B=1 baseline arises. A `### Conventions & Symbol Table` (§3.1) is present with 12 symbols; `### Validity Domain & Claim Scope` (§3.2) is present with explicit [GENERAL] vs [MODEL-DEPENDENT] tags and five identification assumptions (Markovianity, local detailed balance, NESS, thermal deconvolution, MI estimability). k_B is the SI-exact CODATA value 1.380649×10⁻²³ J K⁻¹; T = 310 K is the standard mammalian core temperature. No metric signature, M_Pl/m_Pl, or covariance convention is invoked — not applicable. The second-law inequality ⟨Σ⟩ ≥ ΔS_sys − I is correctly tagged [MODEL-DEPENDENT: Markovian NESS + local detailed balance] rather than claimed unconditionally — good claim hygiene.

### Equations Extracted
10 equations, including:
1. ⟨Σ⟩ ≥ ΔS_sys − I_trans (fluctuation-corrected second law)
2. Q_diss ≥ k_B T ln2 · N_bits (Landauer bound)
3. k_B T ln2 = (1.380649×10⁻²³)(310)(0.6931) = 2.967×10⁻²¹ J
4. Λ ≡ ⟨Q̇⟩_CS-locked / (k_B T ln2 · İ_CS) (estimand)
5. Σ ≡ −ln P[Γ̃]/P[Γ] (path-probability definition, Seifert)
6. ⟨Q⟩ ≥ k_B T(ΔS_sys − I_CS ln2) (heat form per CS event)
7. Var(Λ̂) three-term expansion with retained Cov(Q̇, İ)
8. Z = (Λ_obs − Λ_classical)/σ_Λ (decision statistic)
9. 5×10⁻¹⁵ / 2.9667×10⁻²¹ = 1.685×10⁶ (corrected efficiency ratio)

### Dimensional Consistency
- Tool verdict: CONSISTENT=1 (heat-form inequality ⟨Q⟩ ≥ k_B T(ΔS_sys − I ln2), all terms [energy]), INCONSISTENT=0, DIMENSION_FLAG=0, UNDECIDABLE=8.
- Manual SI cross-check of the 8 UNDECIDABLE equations (as instructed for undecided cases): Σ, ΔS_sys, I_CS, Λ are all dimensionless (entropy in units of k_B / information in bits); k_B T has units J; Q in J — so (1) and (4) balance as [energy] ≥ [energy] and Λ = (J s⁻¹)/(J · bits s⁻¹) = dimensionless ✓. The variance expansion: Var(Q̇) ~ J²s⁻²; (k_B T·İ)² ~ J²·bits²s⁻² → term 1 dimensionless; Q̇²·Var(İ)/((k_B T)²·İ⁴) ~ (J²s⁻²·bits²s⁻²)/(J²·bits⁴s⁻⁴) dimensionless; covariance term carries the same factor as term 2 with Cov ~ (J/s)(bits/s) → dimensionless ✓. Var(Λ̂) correctly has the dimensions of Λ² = dimensionless ✓. All UNDECIDABLE verdicts are resolved as CONSISTENT by manual check.

### Dismissed Dimension Flags
None — no DIMENSION_FLAGs were raised.

### Topological Analysis
The Topology Classifier formally returned "is_topological: true" with homotopy/fiber-bundle signatures, but this is a false positive: the trajectory-space path-probability construction Σ = −ln P[Γ̃]/P[Γ] is purely measure-theoretic on path space (time-reversal map Γ→Γ̃), with no fiber bundles, homotopy groups, or topological invariants actually invoked. Classification: **Not topological** in substance; the dimensional verification passed fully, so Point 3 is awarded via that route.

### Numerical Benchmarks
- **CLAIM_VERIFIED:** k_B T ln2 at 310 K = 2.966678×10⁻²¹ J vs claimed 2.9667×10⁻²¹ J (rel. error 7×10⁻⁶) ✓
- **CLAIM_VERIFIED:** corrected efficiency ratio 10⁵ × 50×10⁻²¹ J / (k_B T ln2) = 1.685×10⁶ vs claimed 1.685×10⁶ (rel. error 0.023%) ✓
- The draft's original 3.14×10⁹ claim was arithmetically wrong (it is inconsistent with its own inputs) and the corrected version transparently flags this as CLAIM_MISMATCH in §3.3; the final text carries the correct value. Holm–Bonferroni thresholds (0.0167/0.025/0.05, |Z|>2.39 for two-sided α=0.0167) are internally consistent. Power claim σ_Λ/Λ ≤ 0.032 for a 5% effect at α=0.0167, power 0.80 is order-of-magnitude plausible (Z_α/2+Z_β ≈ 2.40+0.84 ≈ 3.24; 3.24×0.05/0.80²·… ≈ 3–5% precision band).

### Assessment
All governing inequalities (Landauer bound, fluctuation-corrected generalized second law, Sagawa-Ueda form) are dimensionally coherent in SI units, with the variance algebra correctly retaining the covariance term — a common error the report explicitly avoids. Both worked numerical claims were independently calculator-verified, including the honest correction of a six-orders-of-magnitude arithmetic error in the efficiency ratio (3.14×10⁹ → 1.685×10⁶). With zero INCONSISTENT verdicts, no unresolved dimension flags, and fully verified benchmarks, the mathematical integrity is exemplary; the framework's remaining uncertainty is empirical (calorimetric SNR), not mathematical, and is transparently flagged as [MODEL-DEPENDENT]/[THEORETICAL].
