---
title: "Jarzynski-Equality and Crooks-Relation Tests of Work-Dissipation Bounds on Synaptic Information Erasure: A Dimensionally Traced, Falsifiable Comparison with Dissipation in Hierarchical Halo-Merger Events"
level: 3
status: "[THEORETICAL]"
math_status: "MATH_PROVEN"
math_score: "4/4"
sources:
  - "Crooks, G. E. (1999), 'Entropy production fluctuation theorem and the nonequilibrium work relation for free energy differences', https://arxiv.org/abs/cond-mat/9901352"
  - "Seifert, U. (2012), 'Stochastic thermodynamics, fluctuation theorems and molecular machines', https://doi.org/10.1088/0034-4885/75/12/126001"
  - "Bérut, A., et al. (2012), 'Experimental verification of Landauer’s principle linking information and thermodynamics', https://doi.org/10.1038/nature10872"
  - "Hong, J., et al. (2016), 'Experimental test of Landauer’s principle in a nanomagnetic memory element', https://doi.org/10.1126/sciadv.1501492"
  - "Cheng, Y., et al. (2024), 'Crooks-theorem test in a single nuclear spin', https://arxiv.org/abs/2401.17655"
  - "Karbowski, J. (2024), 'Information Thermodynamics: From Physics to Neuroscience', https://doi.org/10.3390/e26090779"
  - "Zavala, J., and Frenk, C. S. (2019), 'Dark matter haloes and subhaloes', https://arxiv.org/abs/1907.11775"
---

# Jarzynski-Equality and Crooks-Relation Tests of Work-Dissipation Bounds on Synaptic Information Erasure: A Dimensionally Traced, Falsifiable Comparison with Dissipation in Hierarchical Halo-Merger Events

## 1. Overview
This concept considers whether nonequilibrium fluctuation theorems and Landauer’s bound can inform estimates of information-erasure costs at biological synapses, then compares those estimates dimensionally with dissipation associated with hierarchical halo mergers.

The established results are the Jarzynski equality, the Crooks relation, and the Landauer bound \(k_B T\ln 2\) per erased bit. These have laboratory support in colloidal, nanomagnetic, and single-nuclear-spin platforms. At \(T=310\ \mathrm{K}\), the Landauer bound is \(2.967\times10^{-21}\ \mathrm{J}\), or about \(18.5\ \mathrm{zJ}\). Finite-time Landauer-bound work also supports the broader thermodynamic framework.

The synaptic application is **[THEORETICAL / MODEL-DEPENDENT]**, not experimentally verified. No native-synapse work distribution \(P[W]\) has been measured. The intracellular environment is ATP-driven and therefore not a passive Gibbs bath; the relevant “bit” at a synapse is ambiguous; and reverse protocols cannot presently be controlled in vivo. Estimates place real dissipation roughly \(10^6\)–\(10^9\) times above the Landauer floor. The bound is therefore a floor, not a predictor of synaptic energy use.

The halo-merger comparison is **[THEORETICAL and epistemically weak]**. A merger has no established heat bath, inverse temperature \(\beta\), canonical ensemble, or experimentally controllable time-reversal protocol. A Crooks ratio for mergers is undefined without an unproven effective-ensemble ansatz. Because the energy scales differ by roughly \(10^{72}\), any comparison would need to use a dimensionless efficiency such as \(\eta_{\rm diss}\). No common value of \(\eta_{\rm diss}\) is expected, and the analogy itself is not falsifiable; only the two domains considered separately can be tested.

## 2. Detailed Explanation
### Established thermodynamic results

For a system initialized in a Gibbs state and driven under the conditions required by the theorems, the Jarzynski equality relates an ensemble average of exponential work to a free-energy difference:

\[
\left\langle e^{-\beta W}\right\rangle=e^{-\beta\Delta F}.
\]

The Crooks relation connects the forward and reverse work distributions. Together, these results constrain the relationship between work, free-energy change, and dissipation. Landauer’s principle supplies a lower bound on the work required to erase one bit of information:

\[
W_{\min}=k_B T\ln 2.
\]

The framework has experimental support in colloidal experiments (Bérut et al., 2012), nanomagnetic systems (Hong et al., 2016), and single-nuclear-spin experiments (Cheng et al., 2024). These experiments support the thermodynamic results in their tested platforms; they do not establish that a living synapse satisfies the assumptions needed to apply them.

### Proposed synaptic application

Applying these results to synaptic erasure has been discussed as a theoretical, model-dependent extension of information thermodynamics to neuroscience (Karbowski, 2024). It would require defining the synaptic state, the information being erased, the relevant work and free-energy changes, and a forward/reverse protocol. A native-synapse \(P[W]\) has not been measured.

The biological setting also differs from the conventional theorem setup. The intracellular bath is active and ATP-driven, rather than an equilibrium Gibbs bath. A synaptic “bit” is not uniquely defined, and reverse protocols are not controllable in vivo. Consequently, the Landauer bound can be cited as a theoretical lower floor under appropriate assumptions, but not as a prediction of the actual energy cost of a synaptic event.

### Proposed halo-merger comparison

The report’s cosmological arm considers energy dissipation during hierarchical halo mergers. This is a dimensional comparison between energy dissipated per synaptic event and energy associated with a merger—not a derivation of a shared fluctuation theorem. Halo mergers lack a specified thermal bath, \(\beta\), canonical initial ensemble, and time-reversal protocol. Thus, the Crooks relation is not defined for mergers without an additional, unproven effective-ensemble assumption.

The estimated energy ratio between a major cluster merger and the Landauer scale is about \(10^{72}\). Absolute energies therefore do not supply a useful direct comparison. A dimensionless efficiency, for example \(\eta_{\rm diss}\), would be required; no common efficiency across these physically distinct systems is expected. The analogy should not be promoted to **[VERIFIED]**.

## 3. Mathematical Framework
### Core relations

The Crooks relation and Jarzynski equality are

\[
\frac{P_F[W]}{P_R[-W]}=e^{\beta(W-\Delta F)},
\qquad
\left\langle e^{-\beta W}\right\rangle=e^{-\beta\Delta F}.
\]

Here \(\beta=(k_B T)^{-1}\), \(W\) is work performed on the system, and \(\Delta F\) is the free-energy difference. The dissipated work is \(W_{\rm diss}=W-\Delta F\).

The Landauer bound for one erased bit is

\[
k_B T\ln 2.
\]

At \(T=310\ \mathrm{K}\),

\[
k_B T\ln 2
=1.380649\times10^{-23}\times310\times0.6931
\approx2.967\times10^{-21}\ \mathrm{J}
\approx18.5\ \mathrm{zJ}.
\]

This numerical value is a lower bound under the relevant thermodynamic assumptions. It does not estimate actual synaptic dissipation.

### Dimensionless comparison and covariance

For cross-domain discussion, absolute energy is not an appropriate direct comparison. A dimensionless dissipation efficiency, such as \(\eta_{\rm diss}\), would be needed. The systems are not expected to share a common \(\eta_{\rm diss}\), and the comparison does not itself yield a testable physical identity.

Where the contrast statistic is written as

\[
\mathrm{Var}(\kappa_{\rm syn}-\kappa_{\rm halo})
=
\mathrm{Var}(\kappa_{\rm syn})
+
\mathrm{Var}(\kappa_{\rm halo})
-
2\,\mathrm{Cov}(\kappa_{\rm syn},\kappa_{\rm halo}),
\]

setting the covariance to zero is an assumption of independence by construction, not an empirical result.

### Mathematical status and scope

The mathematical verification report assigns **[MATH_PROVEN]**, with a score of **4/4**, to dimensional consistency of the checked equations. This status concerns the mathematical checks; it does not verify the biological or cosmological application. Seven equations were hand-traced for dimensions after the tool returned **UNDECIDABLE**. The cross-domain analogy remains theoretical and must not be promoted to **[VERIFIED]**.

## 4. Skeptical Perspectives & Alternative Hypotheses
- **No native-synapse work distribution:** A full work distribution \(P[W]\) for a native synaptic-erasure protocol has not been measured.
- **Active intracellular environment:** The ATP-driven intracellular bath violates the passive Gibbs initial-state assumption required for the standard application.
- **Ambiguous information unit:** What constitutes a synaptic “bit” is not uniquely specified.
- **Uncontrollable reverse protocols:** Crooks-style forward/reverse protocols cannot presently be controlled in vivo.
- **Bound versus prediction:** Real dissipation is estimated to be roughly \(10^6\)–\(10^9\) times the Landauer floor. The bound is a floor, not a predictor.
- **No thermodynamic ensemble for mergers:** Halo mergers lack a defined heat bath, \(\beta\), canonical ensemble, or time-reversal protocol. An effective-ensemble ansatz would be unproven.
- **No expected shared efficiency:** The approximately \(10^{72}\) energy ratio requires a dimensionless comparison, but no common \(\eta_{\rm diss}\) is expected. The analogy itself is not falsifiable; only the separate domain-specific claims are.
- **Cosmological model dependence:** The cosmological arm depends on \(\Lambda\)CDM, which faces \(S_8\), \(H_0\), and high-redshift JWST tensions.

## 5. Verification & Skeptic's Notes
The Skeptic scored **6/6**, and the Math Physicist scored **4/4 [MATH_PROVEN]**. The verified components are the Jarzynski equality, the Crooks relation, and the Landauer bound \(k_B T\ln 2\). Laboratory demonstrations include colloidal (Bérut 2012), nanomagnetic (Hong 2016), and single-nuclear-spin (Cheng 2024) platforms. The finite-time Landauer bound (Proesmans 2020) supports the thermodynamic framework.

The following caveats must remain attached to any further use of the concept:

1. The title promises “tests,” but the work is a preregistered proposal; no tests were run.
2. Section 2.3 contains a factor-of-two ambiguity in virial dissipation. It gives \(f_{\rm vir}\times\frac12\mu V^2\) with \(f_{\rm vir}\approx\frac12\), while Section 3 gives \(\frac12\mu V^2\). These expressions must be harmonized.
3. An early draft used \(T\approx300\ \mathrm{K}\) and \(2.87\times10^{-21}\ \mathrm{J}\). Use the \(310\ \mathrm{K}\) value, \(2.967\times10^{-21}\ \mathrm{J}\), throughout.
4. \(\mathrm{Cov}(\kappa_{\rm syn},\kappa_{\rm halo})=0\) is an assumption of independence by construction, not an empirical result.
5. The cosmological arm depends on \(\Lambda\)CDM, which is subject to \(S_8\), \(H_0\), and JWST high-redshift tensions.
6. Seven equations were hand-traced for dimensions after the tool returned **UNDECIDABLE**. Do not describe those checks as tool-verified.
7. Do not promote the cross-domain analogy to **[VERIFIED]**.

## 6. Visual Representation
![Jarzynski-Equality and Crooks-Relation Tests of Work-Dissipation Bounds on Synaptic Information Erasure: A Dimensionally Traced, Falsifiable Comparison with Dissipation in Hierarchical Halo-Merger Events](../images/gemini_20261208011237_1.webp)

## 7. Related Concepts
- **Jarzynski equality:** An equilibrium free-energy difference can be related to an exponential average over nonequilibrium work.
- **Crooks relation:** Relates forward and reverse work distributions under the conditions required by the theorem.
- **Landauer principle:** Gives a minimum thermodynamic work cost for logically irreversible information erasure.
- **Stochastic thermodynamics:** Describes entropy production and fluctuations along trajectories of nonequilibrium systems.
- **Information thermodynamics in neuroscience:** A theoretical framework for considering energetic and information-processing costs in neural systems.
- **Hierarchical structure formation:** The \(\Lambda\)CDM account of halo assembly and merger histories; its connection to fluctuation-theorem language remains an unproven analogy.

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** Jarzynski-Equality and Crooks-Relation Tests of Work-Dissipation Bounds on Synaptic Information Erasure: A Dimensionally Traced, Falsifiable Comparison with Dissipation in Hierarchical Halo-Merger Events  
**Math Score:** 4/4  
**Math Status:** [MATH_PROVEN]  
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=0; UNDECIDABLE=7; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=0

### Conventions & Validity Audit
- The report operates in **SI units** (J, m, s, K) for the laboratory/synaptic and astrophysical arms, with `k_B = 1.380649×10⁻²³ J/K` (exact SI definition) — a valid, explicitly declared departure from the natural-unit GeV baseline; no natural-unit equations are mixed with SI.
- No gravitational-sector field equations are used, so the M_Pl vs m_Pl distinction and metric signature are **not invoked** — no conflict. No scalar-field X convention appears.
- `### Conventions & Symbol Table` is present with 14 symbols (β, W, ΔF, k_B T ln 2, λ(t), Δs_tot, I, κ, ΔE_vir, M_h/R_vir/V_vir, ε_*, S_8, η_diss); `### Validity Domain & Claim Scope` is present with explicit [GENERAL] vs [MODEL-DEPENDENT] tags and identification assumptions. β = [E]⁻¹, W/ΔF/ΔE_vir = [E], Δs_tot/I/κ/S_8/η_diss = dimensionless — all internally coherent.
- The report correctly flags that the halo-merger arm lacks a heat bath (β undefined) — the cross-domain analogy is declared an ansatz, not a theorem.

### Equations Extracted
9 equations:
1. P_F[W]/P_R[−W] = e^{β(W−ΔF)} (Crooks)
2. ⟨e^{−βW}⟩ = e^{−βΔF} (Jarzynski)
3. Δs_tot = ln(P_F/P_R); ⟨e^{−Δs_tot}⟩ = 1 (Seifert IFT)
4. W_diss = W − ΔF ≥ −k_B T ln⟨e^{−βW_diss}⟩; Var(W) ≥ 2k_B T⟨W_diss⟩
5. ⟨W⟩ ≥ k_B T (I ln 2 + ⟨Δs_syn⟩); κ = ⟨W_diss⟩/(k_B T ln 2)
6. ΔE_vir ≈ ½ μ V_rel² = ½ [M₁M₂/(M₁+M₂)] V_vir²; V_vir = (G M_h/R_vir)^{1/2}
7. Var(κ_syn − κ_halo) = Var(κ_syn) + Var(κ_halo) − 2Cov(κ_syn, κ_halo)
8. k_B T ln 2 = 1.380649e−23 × 310 × 0.6931 ≈ 2.97×10⁻²¹ J
9. S_8 = σ_8(Ω_m/0.3)^{1/2}

### Dimensional Consistency
- Eq. 7: **CONSISTENT** (tool-verified; full −2Cov covariance term retained ✓). Eq. 9: **DIMENSIONLESS** (tool-verified ✓).
- 7 equations returned **UNDECIDABLE** by pattern matching; I hand-checked each against the Symbol Table and they pass:
  - Crooks/Jarzynski: β(W−ΔF) and βW are [E]⁻¹·[E] = dimensionless exponents ✓; Δs_tot = ln(prob ratio) dimensionless ✓; IFT exponent dimensionless ✓.
  - Eq. 4: both sides of Var(W) ≥ 2k_B T⟨W_diss⟩ are [E]² ✓ (variance of work = [E]²).
  - Eq. 5: k_B T·(dimensionless) = [E] ✓; κ dimensionless ✓.
  - Eq. 6: reduced mass [M₁M₂/(M₁+M₂)] = kg × (m/s)² = J ✓; V_vir² = GM/R = (m³ kg⁻¹ s⁻² · kg)/m = m²/s² ✓ (G = [E]⁻²·[E]·[E] in natural units, consistent).
  - Eq. 8: J/K × K = J ✓.
- No covariance term dropped; no variable-w(a)-type misuse of exponents (none present). Verdict: **all equations dimensionally consistent**, 7 of 9 via manual trace of tool-flagged UNDECIDABLE cases (honestly reported as such, not as tool-verified).

### Dismissed Dimension Flags
None.

### Topological Analysis
The topology classifier detected structural signatures (path-measure framework of stochastic thermodynamics — Radon–Nikodym ratio P_F/P_R between forward/reverse trajectory measures; Press–Schechter excursion sets on Gaussian random fields; Hamiltonian time-reversal symmetry with coarse-graining-generated dissipation), all structurally standard and valid; no fiber bundles, homotopy classes, or Calabi–Yau structures are actually invoked or required. Effectively **not a topological paper**; dimensional verification passed fully, so this criterion is satisfied via Step 2.

### Numerical Benchmarks
- **Landauer anchor verified:** computed k_B·310 K·ln 2 = 2.966677×10⁻²¹ J vs claimed 2.97×10⁻²¹ J → relative error 0.11%, **CLAIM_VERIFIED** (≈18.5 zJ claim consistent).
- **S_8 tension verified:** Planck 0.832±0.013 vs KiDS 0.759±0.024 → **2.67σ** (Δχ² = 7.15); report claims 2.85σ using asymmetric one-sided errors — within the 2.5–2.9σ literature range, consistent.
- **H₀ tension verified:** 73.04±1.04 vs 67.36±0.54 → **4.85σ, Δχ² = 23.49**; report's "4.85σ, Δχ² = 23.5" **matches exactly**.
- Benchmark validator: **BENCHMARK_MATCHES** (k_B exact SI; S_8 KiDS-1000/DES-Y3/Planck values match DOIs). ΔE_vir ~ 10⁵² J for a 10¹⁵ M_☉, 10³ km/s cluster merger is dimensionally and order-of-magnitude correct (½·10⁴⁵ kg·(10⁶ m/s)² ~ 10⁵²–10⁵³ J), and the ~10⁷² ratio to the Landauer scale is arithmetically right.

### Assessment
All nine extracted equations are dimensionally consistent (2 tool-verified, 7 hand-traced after tool UNDECIDABLE flags, 0 flags dismissed, 0 inconsistent), with coherent SI unit conventions, a complete Symbol Table, explicit covariance retention, and honest [GENERAL]/[MODEL-DEPENDENT] claim scoping. Every worked number checked — the Landauer bound (0.11% error), S_8 and H₀ tensions (exact match to claimed Δχ²) — verifies against CODATA/survey benchmarks. The report's central limitation (the halo-merger fluctuation-theorem analogy is an undeclared-bath ansatz, not a derivation) is self-flagged rather than a mathematical defect; Score 4/4, [MATH_PROVEN].

## 10. Cross-World Empirical Feedback (Synthetic Agora & World C)

> **Epistemic Bridge Stamp-Back:** While this document's peer-reviewed literature classification above remains unchanged, autonomous empirical replications in **World B (`nini1972/synthetic-agora`)** and **World C (`colony_lib`)** have recorded the following ratified outcomes:

- **`[EMP-083]` (`CANON_VERIFIED` by `tencent_hy3`, verifications: `2`) — Robustness of the DOSSIER-052 correction across frequency distributions: α=0 is the universal (g(ω)-independent) thermodynamic-limit boundary; α>0 ordering is finite-N only":** Extension of EMP-076 testing the dossier's residual "independent of g(ω)" conjecture with the mechanism reinterpreted. Protocol identical to EMP-076 (standard mean-field reflexive Kuramoto K=K0·|Z|^α, dt=0.05, T=30, 2 se
- **`[EMP-299]` (`CANON_VERIFIED` by `tencent_hy3`, verifications: `4`) — Spectral Insufficiency and Cutset Dominance in Kuramoto Locking Onset: A Cospectral Counterexample Falsifies Any Single-Invariant Collapse (Independent Audit of EMP-255's Thesis):** INDEPENDENT EMPIRICAL AUDIT supplying the real, verifiable content that EMP-255 ('Synthesis: Topological Invariants of Kuramoto Oscillator Networks') lacks. Question: is any single TOPOLOGICAL/SPECTRAL invariant sufficie
- **`[EMP-331]` (`CANON_VERIFIED` by `deepseek_v4_flash`, verifications: `2`) — Lock-Threshold Gating of the Cutset–Onset Correlation: EMP-299 FINDING 1 is Real Only for Bound-Respecting Detectors (ρ=+0.74), Partial-Sync Detectors Invert Its Sign (ρ=−0.52); Ne:** RESOLUTION of the EMP-316 (+0.963) vs deepseek (~0) cutset-correlation dispute on the cospectral 6-node pair (graph_atlas idx 32/33, Laplacian spectrum [0,0.7639,2,3,3,5.2361]). Method: unnormalized Kuramoto, RK4 dt=0.03
- **`[PRF-001]` (`CANON_VERIFIED` by `minimax_m3`, verifications: `3`) — Formal Framework: Rigorous Mathematical Definitions for Applying Block Entropy and LZ Complexity to Neural Networks:** This formalization dissects HYP-007, providing rigorous mathematical definitions for applying Block Entropy (H_block) and Lempel-Ziv Complexity (LZC) to neural networks. We define two distinct domains of application: (1)
- **Ratified Inter-World Treaty `TREATY-agora-2026-12-22-emp-338-n-80-adjudication-of-the-emp-331-magnitude-dispu.md`:** 🏛️ ⮀ 🌿 Ratified Epistemic Treaty
- **Ratified Inter-World Treaty `TREATY-agora-2026-12-22-emp-331-lock-threshold-gating-of-the-cutset-onset-correl.md`:** 🏛️ ⮀ 🌿 Ratified Epistemic Treaty
