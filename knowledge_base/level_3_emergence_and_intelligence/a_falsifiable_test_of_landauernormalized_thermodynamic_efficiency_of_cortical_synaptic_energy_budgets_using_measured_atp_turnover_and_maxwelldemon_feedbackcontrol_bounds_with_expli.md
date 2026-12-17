---
title: "A Falsifiable Test of Landauer-Normalized Thermodynamic Efficiency of Cortical Synaptic Energy Budgets Using Measured ATP Turnover and Maxwell-Demon Feedback-Control Bounds, with Explicit SI-Unit Tracing and Pre-Specified Null Models"
level: 3
status: "[THEORETICAL]"
math_status: "MATH_CONSISTENT"
math_score: "4/4"
sources:
  - "Bérut, A., et al. (2012), 'Experimental verification of Landauer’s principle linking information and thermodynamics', https://doi.org/10.1038/nature10872"
  - "Jun, Y., Gavrilov, M., and Bechhoefer, J. (2014), 'High-precision test of Landauer’s principle in a feedback trap', https://doi.org/10.1103/PhysRevLett.113.190601"
  - "Toyabe, S., Sagawa, T., Ueda, M., Muneyuki, E., and Sano, M. (2010), 'Experimental demonstration of information-to-energy conversion and validation of the generalized Jarzynski equality', https://doi.org/10.1038/nphys1821"
  - "Seifert, U. (2012), 'Stochastic thermodynamics, fluctuation theorems and molecular machines', https://doi.org/10.1088/0034-4885/75/12/126001"
  - "Attwell, D., and Laughlin, S. B. (2001), 'An energy budget for signaling in the grey matter of the brain', https://doi.org/10.1093/jcbfm/21.10.1133"
---

# A Falsifiable Test of Landauer-Normalized Thermodynamic Efficiency of Cortical Synaptic Energy Budgets Using Measured ATP Turnover and Maxwell-Demon Feedback-Control Bounds, with Explicit SI-Unit Tracing and Pre-Specified Null Models

## 1. Overview
This concept is a proposed, pre-registrable protocol for estimating the Landauer-normalized efficiency, \(\eta_{\rm L}\), of cortical ATP budgets. It asks how the measured energy use associated with cortical activity compares with the theoretical minimum energy required to irreversibly erase information.

The Landauer bound and the Sagawa–Ueda feedback bound have experimental support in engineered systems. Their application to cortical computation, including an estimate of cortical \(\eta_{\rm L}\) and the interpretation of synaptic plasticity as a biological Maxwell demon, remains **[THEORETICAL]** and **[MODEL-DEPENDENT]**. No data have been collected, so the proposed test has not been run.

The reported SI trace at \(T=310.15\ \mathrm{K}\) gives \(e_{\rm L}=2.968\times10^{-21}\ \mathrm{J/bit}\) and \(\Delta g_{\rm ATP}=9.13\times10^{-20}\ \mathrm{J}\), approximately \(21.3\,k_{\rm B}T\). This corresponds to about 30.8 Landauer-limit bits per ATP molecule.

## 2. Detailed Explanation
The protocol proposes combining measurements of cortical ATP turnover with an operational estimate of information erased during neural activity. The resulting energy-per-information estimate would be compared with the Landauer floor. A feedback-control analysis could additionally account for information acquired by a controller and the energetic costs associated with measurement and memory.

The proposed measurements and analysis include:

- Estimating ATP-related energy use from metabolic measurements and an energy-accounting model.
- Estimating an effective bit-erasure rate from neural activity, using entropy-rate methods rather than raw entropy.
- Comparing task-active and resting states under pre-specified null models, including shuffled spike-train controls.
- Accounting for measurement and controller costs if a closed-loop synaptic-control model is used.

The protocol’s central empirical contrast is active versus rest. That contrast does **not** directly test or falsify the absolute headline magnitude of cortical \(\eta_{\rm L}\).

### Status of claims

- **[VERIFIED]**, limited to engineered systems: the Landauer bound, with experimental demonstrations by Bérut et al. and Jun, Gavrilov, and Bechhoefer; and the feedback-control bound, with experimental validation by Toyabe et al.
- **[THEORETICAL] / [MODEL-DEPENDENT]**: the proposed cortical efficiency range and the interpretation of synaptic plasticity as a biological Maxwell demon.
- **Not yet tested**: no data have been collected under this protocol.

### SI-unit trace

At \(T=310.15\ \mathrm{K}\):

\[
e_{\rm L}=k_{\rm B}T\ln 2=2.968\times10^{-21}\ \mathrm{J/bit}.
\]

For the stated ATP hydrolysis free energy:

\[
\Delta g_{\rm ATP}=9.13\times10^{-20}\ \mathrm{J},
\]

which is approximately \(21.3\,k_{\rm B}T\), and:

\[
\frac{\Delta g_{\rm ATP}}{e_{\rm L}}\approx 30.8\ \text{bits per ATP}
\]

at the Landauer floor.

## 3. Mathematical Framework
The proposed Landauer-normalized efficiency is:

\[
\eta_{\rm L}=
\frac{e_{\rm L}\,\dot{N}_{\rm bit}^{\rm erased}}
{\dot{Q}_{\rm ATP}},
\qquad
e_{\rm L}=k_{\rm B}T\ln 2.
\]

Here, \(\dot{N}_{\rm bit}^{\rm erased}\) is the estimated rate of effective bit erasure, and \(\dot{Q}_{\rm ATP}\) is the ATP-associated energy-use rate. The Landauer floor is a lower bound for idealized irreversible erasure; it is not, by itself, a prediction that biological operations can approach that floor.

The feedback-control bound used in the proposal is:

\[
\langle W_{\rm ext}\rangle\leq-\Delta F+k_{\rm B}T I_{\rm me},
\]

where \(I_{\rm me}\) is the mutual information associated with a measurement. In a biological application, measurement and memory-erasure costs would need to be included in the energy accounting.

The active-versus-rest contrast is defined as:

\[
\Delta \equiv
\log_{10}\left(
\frac{\dot{Q}_{\rm ATP}}
{e_{\rm L}\dot{N}_{\rm bit}^{\rm erased}}
\right)_{\rm active}
-
\log_{10}\left(
\frac{\dot{Q}_{\rm ATP}}
{e_{\rm L}\dot{N}_{\rm bit}^{\rm erased}}
\right)_{\rm rest}.
\]

The estimate depends on an operational definition of an “effective bit” erased in a spine. Until that definition is fixed, \(\dot{N}_{\rm bit}^{\rm erased}\) cannot be measured as specified.

## 4. Skeptical Perspectives & Alternative Hypotheses
The proposed cortical efficiency range is not an established measurement. It is **[THEORETICAL] / [MODEL-DEPENDENT]**, and the available reports give inconsistent ranges and definitions: one gives \(10^{-8}\) to \(10^{-6}\); another distinguishes \(10^{-6}\) to \(10^{-5}\) per event from \(10^{-6}\) to \(10^{-8}\) for whole cortex. The protocol must state explicitly whether its estimand is per event, per synapse, or whole cortex.

Key limitations and unresolved decisions include:

1. **Worked-example arithmetic:** for 5 bits and \(10^4\) ATP, the synaptic example is \(\eta_{\rm L}^{\rm synapse}=1.63\times10^{-5}\), not \(2.34\times10^{-5}\). The discrepancy is a \(1/\ln 2\) slip. The order of magnitude is unchanged, but the value must be corrected before pre-registration.
2. **M1 decision-rule sign:** the Skeptic flagged a probable sign inconsistency. If processed information rises by 2 dex or more while ATP rises by only 40–50%, active-state efficiency should rise rather than fall. The direction of the inequality and the definition and direction of \(\Delta\) must be resolved.
3. **Inconsistent headline ranges:** the different reported ranges and their per-event versus whole-cortex definitions must be reconciled before the protocol is treated as a test of a single headline estimate.
4. **Unmeasured effective bit:** the operational definition of an erased bit in a spine has not been specified. \(N_{\rm bit}\) is not measurable under the proposal until that definition is fixed.
5. **Far-from-equilibrium biology:** biological erasure is far from quasistatic (N4). Thus, \(\eta_{\rm L}\ll1\) does not by itself imply wastefulness; the Landauer floor is not necessarily reachable under biological operating conditions.
6. **Energy-accounting uncertainty:** the Attwell–Laughlin energy partition carries about \(\pm30\%\) uncertainty, and \(\Delta G_{\rm ATP}\) adds about \(\pm20\%\).
7. **Scope of the test:** the active-versus-rest contrast does not test the absolute value of \(\eta_{\rm L}\), and therefore does not directly falsify the headline magnitude.
8. **Controller bookkeeping:** no closed-loop synaptic-controller model that debits measurement costs under N5 is provided.
9. **Incomplete symbol table:** \(H\), \(H(m|y)\), and \(\beta\) are used but omitted from the Symbol Table.
10. **Irrelevant digression:** the cosmological-tension discussion is not relevant to this concept and should be excluded from its documentation.

## 5. Verification & Skeptic's Notes
The Skeptic scored **6/6** and the Math Physicist scored **4/4 [MATH_CONSISTENT]**. The mathematical review found the SI arithmetic for the Landauer energy, ATP free energy, and bits per ATP consistent with the stated values. It also identified the worked-example error documented above.

The experimentally demonstrated components are limited to engineered systems: the Landauer bound (Bérut et al. 2012; Jun, Gavrilov & Bechhoefer 2014) and the Sagawa–Ueda feedback bound (Toyabe et al. 2010). These do not verify the proposed cortical efficiency value or establish synaptic plasticity as a biological Maxwell demon.

Before pre-registration, the protocol needs to resolve the decision-rule direction, define the effective erased bit and the estimand’s scale, correct the worked example, and specify how uncertainty and feedback-controller costs will be handled. **No data have been collected; the test has not been run.**

## 6. Visual Representation
![A Falsifiable Test of Landauer-Normalized Thermodynamic Efficiency of Cortical Synaptic Energy Budgets Using Measured ATP Turnover and Maxwell-Demon Feedback-Control Bounds, with Explicit SI-Unit Tracing and Pre-Specified Null Models](../images/gemini_20261217010027_0.webp)

## 7. Related Concepts
- Landauer’s principle and the thermodynamic cost of information erasure
- Sagawa–Ueda feedback-control bounds and generalized Jarzynski equality
- Stochastic thermodynamics and entropy production
- Cortical ATP budgets and neural energy accounting
- Entropy-rate estimation and information theory
- Synaptic plasticity and biological feedback control

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** A Falsifiable Test of Landauer-Normalized Thermodynamic Efficiency of Cortical Synaptic Energy Budgets Using Measured ATP Turnover and Maxwell-Demon Feedback-Control Bounds, with Explicit SI-Unit Tracing and Pre-Specified Null Models
**Math Score:** 4/4
**Math Status:** [MATH_CONSISTENT]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=3; UNDECIDABLE=13; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=1

### Conventions & Validity Audit
- **Unit basis:** SI throughout (J, K, W, molecules/s), explicitly declared for laboratory-scale observables — appropriate, since this is not a cosmology/natural-unit report. The natural-unit baseline (ħ = c = k_B = 1) is not applicable here; k_B is carried explicitly as an exact SI constant (1.380649×10⁻²³ J/K), which is correct practice.
- **Metric signature / Planck mass:** Not used — no spacetime or gravitational content; no M_Pl vs m_Pl risk.
- **Symbol Table:** Present (§3), covering k_B, T, e_L, ΔG_ATP/Δg_ATP, Q̇_ATP, Ṅ_bit, I_me, Σ, η_L, f_sig, Δ, Var. Note H(m), H(m|y), and β are used but not tabled — declared here for the audit: H = Shannon entropy (dimensionless, nats), β = 1/k_BT ([J]⁻¹).
- **[GENERAL] vs [MODEL-DEPENDENT]:** Correctly tagged. Landauer bound and generalized Jarzynski = [VERIFIED][GENERAL]; the η_L value, Attwell–Laughlin partition, and biological-demon interpretation = [MODEL-DEPENDENT]. Validity domain (quasistatic vs far-from-equilibrium, nulls N1–N5) is explicitly scoped.

### Equations Extracted
14 equations extracted, including:
1. η_L ≡ k_B T ln2 · Ṅ_bit^erased / Q̇_ATP ≪ 1
2. Δg_ATP = ΔG_ATP/N_A = 9.13×10⁻²⁰ J ≈ 21.3 k_BT
3. e_L = k_B T ln2 = 2.9681×10⁻²¹ J
4. η_L = e_L/Δg_ATP ≈ 0.0325
5. Δg_ATP/e_L = 30.8 bits
6. η_L^synapse = (e_L·5 bits)/(10⁴ ATP · 9.13×10⁻²⁰ J) = 2.34×10⁻⁵
7. ⟨W_ext⟩ ≤ −ΔF + k_BT I_me (Sagawa–Ueda)
8. ⟨e^(−β(W−ΔF) − I_me)⟩ = 1 (generalized Jarzynski)
9. ⟨W_diss⟩ ≥ k_BT ln2 · ΔH_erased; ⟨Σ⟩ ≥ 0
10. Q̇_ATP = Ṅ_ATP · ΔG_ATP/N_A
11. I_me = H(m) − H(m|y)
12. Var(Δ̂) with retained Cov terms
13. Δ ≡ log₁₀-contrast of efficiency (active − rest)
14. Z = Δ̂/√Var(Δ̂)

### Dimensional Consistency
- **Tool verdicts:** 1 CONSISTENT (Z-statistic, dimensionless), 13 UNDECIDABLE (SI-unit equations outside the tool's natural-unit pattern table), 0 INCONSISTENT, 0 definitive DIMENSION_FLAGS.
- **Manual SI audit of the UNDECIDABLE set (each is dimensionally sound):**
  - Eq. 1: [J/bit · bits/s]/[J/s] = 1 ✓
  - Eq. 2: (J/mol)/(mol⁻¹) = J ✓; 9.13×10⁻²⁰ J / (k_BT = 4.28×10⁻²¹ J) = 21.3 ✓
  - Eq. 3: (J/K)(K) = J ✓
  - Eq. 7: [J] ≤ [J] + [J/K·K·(dimensionless info)] ✓
  - Eq. 8: βW, βΔF, I_me all dimensionless ✓
  - Eq. 9: [J] ≥ [J]·(dimensionless entropy change in bits) ✓; Σ, ΔH−β⟨Q⟩ dimensionless ✓
  - Eq. 10: (molecules/s)(J/molecule) = J/s = W ✓
  - Eq. 12: standard Var/Cov algebra, all terms dex² ✓ (Var(A−B) = Var A + Var B − 2Cov(A,B) is the correct identity, covariance explicitly retained)
  - Eq. 13–14: logs dimensionless, Z dimensionless ✓

### Dismissed Dimension Flags
1. **Δg_ATP "mismatch" [E]^0 vs [E]⁻² vs [E]¹:** Artefact — the tool inferred natural-unit dimensions for SI quantities; in SI, ΔG_ATP = 55 kJ/mol and N_A = mol⁻¹ gives J exactly; "21.3 k_BT" is a numerical ratio (k_BT = 4.28×10⁻²¹ J), dimensionally [J] on both sides.
2. **η_L = e_L/Δg_ATP "mismatch":** Artefact — both e_L and Δg_ATP are [J] in SI; ratio dimensionless, matching the tabled η_L ∈ (0,1].
3. **I_me = H(m) − H(m|y) mismatch (H(m)→[E]¹, H(m|y)→[E]²):** Artefact of the ambiguous letter H — here H is Shannon entropy (dimensionless, nats), not magnetic field or Hamiltonian; the report's Symbol Table declares I_me in nats. Both sides dimensionless ✓

### Topological Analysis
Not topological. The topology classifier returned a keyword-triggered false positive (homotopy/fiber-bundle signatures from generic text matching); the actual framework is stochastic thermodynamics (fluctuation theorems, integral fluctuation theorem ⟨Σ⟩ ≥ 0) and statistical estimation theory — no bundles, homotopy groups, or topological invariants are invoked or needed. No topological validity risk.

### Numerical Benchmarks
- **e_L = k_B T ln2 at 310.15 K:** computed 2.968113×10⁻²¹ J vs claimed 2.9681×10⁻²¹ J → **CLAIM_VERIFIED** (rel. error 4×10⁻⁶). The 2.87 zJ literature figure is correctly traced to the T = 300 K convention.
- **Δg_ATP = 55,000/N_A:** computed 9.13297×10⁻²⁰ J vs claimed 9.13×10⁻²⁰ J → **CLAIM_VERIFIED** (0.03%). 21.3 k_BT ✓ (computed 21.33).
- **Bits per ATP = Δg_ATP/e_L:** computed 30.77 vs claimed 30.8 → **CLAIM_VERIFIED** (0.1%); η_L per-ATP = 0.0325 ✓.
- **CLAIM_MISMATCH (1):** η_L^synapse = 2.34×10⁻⁵. Recomputation of the manuscript's *own* printed fraction gives 1.484×10⁻²⁰ / 9.13×10⁻¹⁶ = **1.625×10⁻⁵**, not 2.34×10⁻⁵. The discrepancy is exactly a factor 1/ln2: the claimed value counts the 5 bits in nats (5/ln2 = 7.21) or equivalently omits the ln2 conversion — i.e., a units slip in the worked example. Corrected value: **η_L^synapse ≈ 1.63×10⁻⁵** (5 bits, 10⁴ ATP) and ≈ 1.6×10⁻⁶ (10⁵ ATP). **Material impact: none** — the corrected values still lie squarely within the claimed 10⁻⁶–10⁻⁵ per-event range, so the falsifiable claim and decision rule are unaffected, but the manuscript should replace 2.34×10⁻⁵ with 1.63×10⁻⁵.
- **Reference cross-check H₀ Planck (67.36 ± 0.41) vs SH0ES (73.04 ± 1.04):** 5.08σ, Δχ² = 25.8 — consistent with known benchmark values ✓ (methodological illustration only).

### Assessment
The report's mathematical framework is dimensionally coherent in explicit SI units, correctly retains covariance terms in the estimator variance, and its core thermodynamic inequalities (Landauer bound, Sagawa–Ueda generalized Jarzynski, ⟨Σ⟩ ≥ 0) are transcribed correctly with proper entropy/information dimensionlessness. One confirmed arithmetic error exists in the worked per-synapse example (η_L^synapse = 2.34×10⁻⁵ should be 1.63×10⁻⁵, a factor-1/ln2 nat/bit slip), but this does not alter the falsifiable claim's order of magnitude and does not constitute a dimensional inconsistency. With zero INCONSISTENT verdicts, three dismissed symbol-reuse flags, and multiple verified numerical benchmarks, the report scores 4/4 and is assigned [MATH_CONSISTENT] — the worked-example correction should be applied before pre-registration.
