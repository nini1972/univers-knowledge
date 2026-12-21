---
title: "Fisher-Information Geometry and Cramér–Rao Efficiency Bounds on Sensory Population Coding in Cortical Circuits: A Dimensionally Traced Falsifiable Test Against Metabolic Dissipation Limits"
level: 3
status: "[THEORETICAL] with [VERIFIED] sub-components"
math_status: "MATH_PROVEN"
math_score: "4/4"
sources:
  - "Attwell, D. & Laughlin, S. B. (2001), 'An energy budget for signaling in the grey matter of the brain', https://doi.org/10.1097/00004647-200110000-00001"
  - "Wei, X.-X. & Stocker, A. A. (2017), 'Lawful relation between perceptual bias and discriminability', https://doi.org/10.1073/pnas.1619153114"
  - "Kriegeskorte, N. & Wei, X.-X. (2021), 'Neural tuning and representational geometry', https://doi.org/10.1038/s41583-021-00502-3"
  - "Kanitscheider, I., Coen-Cagli, R. & Pouget, A. (2015), 'Title not specified in the supplied research report', https://doi.org/10.1073/pnas.1508738112"
  - "Tatsukawa, Y. & Teramae, J. (2025), 'Title not specified in the supplied research report', https://doi.org/10.1073/pnas.2418218122"
  - "Johnston, W. J., Palmer, S. E. & Freedman, D. J. (2020), 'Title not specified in the supplied research report', https://doi.org/10.1371/journal.pcbi.1007544"
---

# Fisher-Information Geometry and Cramér–Rao Efficiency Bounds on Sensory Population Coding in Cortical Circuits: A Dimensionally Traced Falsifiable Test Against Metabolic Dissipation Limits

## 1. Overview
**Overall status: [THEORETICAL] with [VERIFIED] sub-components.**

The mathematical foundations of Fisher information, its interpretation as a metric on a statistical manifold, and the Cramér–Rao (CR) bound are established under their regularity conditions. The cortical ATP budget and the lawful relation between perceptual bias and discriminability also have empirical support. A critical power-law result linking information and energy has been reported for a particular model, and is therefore model-dependent.

The central synthesis—that cortical population codes occupy a measurable Pareto frontier trading CR efficiency against metabolic power—remains **theoretical**. The preregistered test described in §3.3(j) has not been executed in any single study.

This document distinguishes theorem-level mathematical results from empirical observations and model-dependent proposals. It does not treat the theoretical Pareto-frontier claim as established.

## 2. Detailed Explanation
### 2.1 Fisher information and sensory population codes

A sensory population produces responses according to a conditional distribution \(p(\mathbf r\mid\theta)\), where \(\theta\) denotes a stimulus parameter and \(\mathbf r\) the population response. The Fisher information (FI) quantifies the local sensitivity of that response distribution to changes in \(\theta\). For regular statistical models, FI defines a Riemannian metric on the statistical manifold: nearby stimulus conditions can be compared using the local geometry induced by their response distributions.

The Cramér–Rao bound states that the covariance of an unbiased estimator is bounded below by the inverse Fisher information. This is a mathematical theorem under regularity conditions; it does not, by itself, establish that a biological decoder achieves the bound.

### 2.2 What is empirically supported

- **Cramér–Rao bound and Fisher-information metric — [VERIFIED].** These are theorem-level results under the relevant regularity conditions.
- **Cortical ATP budget — [VERIFIED].** Attwell and Laughlin’s energy-budget analysis attributes substantial grey-matter energy use to action potentials and postsynaptic glutamatergic effects.
- **Lawful bias–discriminability relation — [VERIFIED].** Wei and Stocker report a lawful relation between perceptual bias and discriminability predicted by efficient-coding models based on Fisher geometry.
- **Critical power-law result — [VERIFIED, model-dependent].** Tatsukawa and Teramae report a critical power-law result connecting information and energetic considerations within their model. It is not a universal conclusion about cortical circuits.

These findings constrain the theoretical picture but do not jointly demonstrate that a cortical circuit lies on a measured energy–efficiency Pareto frontier.

### 2.3 The proposed metabolic trade-off

The hypothesis is that a circuit’s coding precision and its metabolic power are linked: improving precision may require additional signaling and energetic expenditure, while energy constraints may shape the code’s allocation of information across stimuli.

The proposed Pareto-frontier interpretation would require joint measurement of coding efficiency and metabolic power in the same circuit, with a validated mapping from the metabolic proxy to the energetic cost of signaling. That integrated test has not been completed in a single study.

The Landauer bound is only a sanity floor for this discussion. The operative biological constraint is ATP expenditure, particularly ATP per spike—not the minimum thermodynamic cost of erasing one bit.

## 3. Mathematical Framework
For stimulus parameter \(\theta\), population response \(\mathbf r\), and likelihood \(p(\mathbf r\mid\theta)\), the Fisher information in one dimension is

\[
\mathcal I(\theta)
=
\mathbb E\!\left[
\left(
\frac{\partial}{\partial\theta}
\log p(\mathbf r\mid\theta)
\right)^2
\right].
\]

For a vector-valued parameter, the Fisher information matrix is

\[
\mathcal I_{\mu\nu}(\theta)
=
\mathbb E\!\left[
\frac{\partial \log p(\mathbf r\mid\theta)}{\partial \theta^\mu}
\frac{\partial \log p(\mathbf r\mid\theta)}{\partial \theta^\nu}
\right].
\]

Under regularity conditions, the Cramér–Rao bound for an unbiased estimator is

\[
\mathrm{Cov}(\hat\theta)\succeq \mathcal I^{-1}(\theta).
\]

The Fisher information matrix transforms as a covariant rank-two tensor under reparameterizations of the stimulus coordinates. It therefore defines the local metric

\[
ds^2=\mathcal I_{\mu\nu}\,d\theta^\mu d\theta^\nu
\]

on the interior of the statistical manifold, subject to regularity and non-singularity conditions.

For a Gaussian-noise model with a linear decoder, a commonly used expression is

\[
\mathcal I
=
\mathrm{Vec}_{\theta}^{\mathsf T}
C^{-1}
\mathrm{Vec}_{\theta},
\]

where \(\mathrm{Vec}_{\theta}\) is the Jacobian of the mean response and \(C\) is the response covariance matrix. This quadratic form is model-dependent; the general definition is the likelihood-based Fisher information above.

The proposed metabolic power model is

\[
P_{\mathrm{met}}
=
\sum_i r_i E_{\mathrm{spike}}
+
P_{\mathrm{syn}}
+
P_{\mathrm{rest}},
\]

where the terms represent spike-related, synaptic, and resting power. Its use as a measured energetic constraint depends on the accuracy of the model and the calibration of the available metabolic proxy.

A per-dimension efficiency can be expressed as

\[
\eta(\theta)
=
\frac{\mathcal I^{-1}(\theta)}
{\mathrm{Cov}(\hat\theta)}.
\]

Interpreting an empirical value of \(\eta\) requires care: the CR bound applies to unbiased or locally unbiased estimators, and the estimator, likelihood model, and data must be specified.

## 4. Skeptical Perspectives & Alternative Hypotheses
1. **Information-limiting correlations remain an unresolved tension.** The literature is split: Kafashan (2021) reports saturation, whereas Bartolo (2020) does not. Under strict energy-optimality, such correlations should be absent unless they serve an energetic purpose. Their status and interpretation therefore remain unsettled.
2. **Metabolic power is a proxy.** BOLD, PET, and oxygen consumption are not direct measurements of ATP per spike, and their calibration to that quantity is weak. About half of brain energy is non-signalling, as noted by Engl and Attwell (2015), further complicating attribution of measured energy to neural coding.
3. **Efficient-coding fits allow post-hoc flexibility.** A flexible fit can be consistent with many observations without sharply distinguishing the theory from alternatives. Only sharp, discriminating predictions should count as strong evidence.
4. **The CR bound has conditions.** It requires unbiased or locally unbiased estimators and regularity conditions. The Gaussian/linear quadratic form, linear spike-cost model, and stationarity of the code are additional model-dependent assumptions.
5. **Evidence for cortical efficiency is restricted.** It is established only in limited one-dimensional paradigms, including V1 orientation and value encoding. This does not establish a general cortical principle across dimensions, tasks, or areas.
6. **Landauer is a sanity floor, not the operative constraint.** The relevant biological constraint is ATP per spike. At a brain temperature of 310 K, a 1 nJ spike is about \(3\times10^{11}\) times the Landauer floor; for the 5–25 nJ range, the ratio is approximately \(10^{12}\) in order of magnitude.
7. **Cosmology analogies are rhetorical only.** References to \(H_0\) or DESI do not supply evidence for the neuroscience claim. Fisher information defines a metric on a statistical manifold; it is not identified with a spacetime metric, so there is no category error in the statistical-geometric formulation.

## 5. Verification & Skeptic's Notes
The Skeptic scored the claim **6/6**. The Math Physicist rated it **[MATH_PROVEN] at 4/4**.

The verified components are the CR bound and Fisher-information-as-Riemannian-metric result under regularity conditions, the Attwell and Laughlin ATP budget, and the Wei and Stocker lawful bias–discriminability relation. The Tatsukawa and Teramae critical power-law result is verified as a model-dependent result.

The central claim—that cortical codes sit on a measurable Pareto frontier of CR efficiency versus metabolic power—remains **[THEORETICAL]**. The preregistered test in §3.3(j) has not been executed in any single study.

The numerical comparison should be reported with its scale made explicit: approximately \(3\times10^{11}\) for a 1 nJ spike, or approximately \(10^{12}\) for the 5–25 nJ range. Neither number establishes that cortical codes operate at the proposed frontier.

## 6. Visual Representation
![Fisher-Information Geometry and Cramér–Rao Efficiency Bounds on Sensory Population Coding in Cortical Circuits: A Dimensionally Traced Falsifiable Test Against Metabolic Dissipation Limits](../images/gemini_20261221010453_0.webp)

## 7. Related Concepts
- **Cramér–Rao bound:** A lower bound on estimator variance under stated regularity and unbiasedness conditions.
- **Fisher information geometry:** The statistical-manifold metric induced by the Fisher information matrix.
- **Efficient coding:** The family of hypotheses that sensory representations adapt to stimulus statistics or resource constraints.
- **Information-limiting correlations:** Shared response variability that can constrain how information scales with population size.
- **Neural energy budget:** The allocation of metabolic expenditure among signaling and non-signaling processes.
- **Landauer bound:** A thermodynamic minimum used here only as a sanity floor, not as the operative ATP constraint.

## 8. Source and Scope Notes
The source list preserves the bibliographic details and identifiers supplied in the research report. Where that report provided an author, year, and DOI but no paper title, the title field is explicitly marked as not specified rather than reconstructed. Kafashan (2021), Bartolo (2020), and Engl and Attwell (2015) are named in the approved summary, but the supplied material does not provide their full citation metadata or identifiers.

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** Fisher-Information Geometry and Cramér–Rao Efficiency Bounds on Sensory Population Coding in Cortical Circuits: A Dimensionally Traced Falsifiable Test Against Metabolic Dissipation Limits
**Math Score:** 4/4
**Math Status:** [MATH_PROVEN]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=1; UNDECIDABLE=10; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=1

### Conventions & Validity Audit
The report is a statistical-mechanics-of-information paper, not a GR/cosmology paper: no metric signature, M_Pl/m_Pl, or natural-unit convention issues arise. It includes a complete `### Conventions & Symbol Table` (3.1) with correct SI dimensional assignments ([θ]⁻² for the FIM, [θ]² for Cov, J for E_spike, J/K for k_B, dimensionless η ∈ (0,1]) and an explicit `### Validity Domain & Claim Scope` (3.2) properly separating [GENERAL] theorems (CR bound, FIM-as-metric) from [MODEL-DEPENDENT] assumptions (linear-Gaussian decoder, linear metabolic cost, stationarity). A notable strength: the paper explicitly demotes the Landauer bound to a "sanity floor," correctly identifying ATP-per-spike, not k_BT ln2, as the operative dissipation constraint.

### Equations Extracted
12 equations: (a) FIM definition; (b) CR bound matrix form + contrast form; (c) variance of a contrast difference with explicit −2Cov term; (d) quadratic-form limit I = VecᵀC⁻¹Vec and Poisson+shared-noise expansion; (e) information-limiting correlation ansatz C ⊃ σ²∥·Vec·Vecᵀ; (f) metabolic power P_met = Σᵢ r_i E_spike + P_syn + P_rest; (g) Landauer floor Q_min = k_B T ln2; (h) λ_cov(f) ∝ f^(−λ_crit); (i) η = I⁻¹/Cov; (j) line element ds² = I_μν dθ^μ dθ^ν; Pareto argmax constraint.

### Dimensional Consistency
Tool verdicts: 1 CONSISTENT (variance difference — full covariance term correctly retained), 1 DIMENSION_FLAG, 10 UNDECIDABLE (relations outside the pattern table). Manual cross-check of the UNDECIDABLE items against the declared Symbol Table confirms consistency in all cases:
- Cov(θ̂) ⪰ I⁻¹: [θ]² = [θ]² ✓; contrast form cᵀI⁻¹c ✓.
- Quadratic form: Vec [counts/θ] · C⁻¹ [counts⁻²] · Vec → [θ]⁻² ✓.
- Poisson expansion: (1/⟨r⟩)·(∂⟨r⟩/∂θ)² → [counts]⁻¹·[counts²/θ²] = [θ]⁻²; correction term same ✓.
- σ²∥·Vec·Vecᵀ → [counts²] ✓ (matches declared dimension of σ²∥).
- P_met = Σ r_i E_spike + P_syn + P_rest: [s⁻¹][J] = W; all terms power ✓ (the tool's [E]⁴ inference for P_syn/P_rest is a natural-unit inference artefact; these are SI powers).
- η = I⁻¹/Cov → [θ]²/[θ]² dimensionless ✓; ds² line element ✓; FIM expectation definition [θ]⁻² ✓.

### Dismissed Dimension Flags
- **Q_min = k_B T ln2 (flagged [E]¹ vs [E]²):** artifact of the SI/natural-unit bookkeeping, not an error. In SI, k_B carries J/K and T carries K, so k_B T is an energy (J); in natural units k_B → dimensionless and T has [E]¹, so k_B T → [E]¹ either way. The flag arose only because the tool assigned k_B dimension 1 (energy) while also assigning T dimension 1 (natural-unit temperature). Dismissed.

### Topological Analysis
Topology classifier: **MATH_TOPOLOGICAL, structure VALID**. The detected structure is the standard information-geometric one: the Fisher information matrix as a symmetric positive semi-definite (0,2)-tensor defining a Riemannian metric ds² = I_μν dθ^μ dθ^ν on the (interior of the) statistical manifold, with discrimination thresholds as geodesic distances and the "edge-of-differentiability" manifold at λ_crit. These are well-posed, standard constructions (no fiber-bundle or Chern-class claims are made that would require deeper checks).

### Numerical Benchmarks
- **Landauer floor at T₀ = 2.7255 K:** computed 2.6083×10⁻²³ J — CLAIM_VERIFIED (rel. error 1.3×10⁻⁵) ✓.
- **Landauer floor at T_brain = 310 K:** computed 2.9667×10⁻²¹ J vs claimed 2.968×10⁻²¹ J — CLAIM_VERIFIED (0.045%) ✓.
- **"~10¹²× Landauer" gap (1 nJ spike / 2.97×10⁻²¹ J/bit):** computed 3.37×10¹¹ vs claimed 10¹² — CLAIM_MISMATCH. As an order-of-magnitude statement ("~10¹²") for a spike cost quoted only as a range 5–25 nJ, this is acceptable but should be stated as ~3×10¹¹–8×10¹¹ (or "few ×10¹¹") for precision. Not an equation inconsistency; flagged for the manuscript.
- Note: this is a neuroscience/statistical-physics concept; the cosmological benchmark suite (Planck/DESI/PDG) is not applicable beyond the k_B value used, which matches CODATA 2019 exactly (1.380649×10⁻²³ J/K).

### Assessment
All extracted equations were checked (tool-verdicted plus manual Symbol-Table cross-check of the 10 UNDECIDABLE relations) and are dimensionally consistent; the single dimension flag on Q_min is a genuine SI/natural-unit bookkeeping artifact, not an error. Both Landauer numerical evaluations match to <0.05%, the topological (Fisher-metric manifold) structure is valid, and the only imperfection is an order-of-magnitude "~10¹²×" gap factor that should read ~3×10¹¹–8×10¹¹. Mathematical integrity is theorem-level for the CR/information-geometry core and sound for the falsifiability apparatus; overall verdict [MATH_PROVEN], 4/4.
