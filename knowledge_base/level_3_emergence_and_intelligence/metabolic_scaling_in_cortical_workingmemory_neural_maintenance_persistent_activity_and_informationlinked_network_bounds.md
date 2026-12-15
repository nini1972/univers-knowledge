---
title: "Metabolic Scaling in Cortical Working Memory: Neural Maintenance, Persistent Activity, and Information-Linked Network Bounds"
level: 3
status: "[THEORETICAL]"
math_status: "MATH_CONSISTENT"
math_score: "4/4"
sources:
  - "Miller, E. K., Lundqvist, M., & Bastos, A. M. (2018), 'Working Memory 2.0', https://doi.org/10.1016/j.neuron.2018.09.023"
  - "Barbosa, J., Stein, H., Martinez, R. L., et al. (2020), 'Interplay between persistent activity and activity-silent dynamics in the prefrontal cortex underlies serial biases in working memory', https://doi.org/10.1038/s41593-020-0644-4"
  - "Attwell, D. & Laughlin, S. B. (2001), 'An energy budget for signaling in the grey matter of the brain', https://doi.org/10.1097/00004647-200110000-00001"
  - "Harris, J. J. & Attwell, D. (2012), 'The Energetics of CNS White Matter' / 'Synaptic Energy Use and Supply', https://doi.org/10.1016/j.neuron.2012.08.034"
  - "Karbowski, J. (2019), 'Metabolic constraints on synaptic learning and memory', https://doi.org/10.1152/jn.00092.2019"
  - "Fitz, H., Uhlmann, M., Van den Broek, G., et al. (2020), 'Neuronal spike-rate adaptation supports working memory in language processing', https://doi.org/10.1073/pnas.2000222117"
  - "McCormick, D. A., Shu, Y., Hasenstaub, A., et al. (2003), 'Persistent Cortical Activity: Mechanisms of Generation and Effects on Neuronal Excitability', https://doi.org/10.1093/cercor/bhg104"
---

# Metabolic Scaling in Cortical Working Memory: Neural Maintenance, Persistent Activity, and Information-Linked Network Bounds

## 1. Overview
Working memory (WM)—the short-term maintenance and manipulation of behaviorally relevant information—has measurable metabolic costs. Electrophysiological evidence supports both persistent, attractor-like activity and activity-silent maintenance involving latent synaptic states. These findings establish candidate mechanisms for maintaining information; they do not establish a measured ATP-per-bit law.

The approved evidence distinguishes those established components from model-dependent proposals:

- **[VERIFIED] Cellular energy budget:** The Attwell–Laughlin–Harris work provides a quantitative framework for energy use in neural signaling.
- **[VERIFIED] Electrophysiological mechanisms:** Evidence supports attractor-like maintenance (McCormick et al., 2003; Wang, 2002) and activity-silent maintenance (Barbosa et al., 2020; Fitz et al., 2020).
- **[THEORETICAL] Information-linked scaling:** The proposed ATP-per-bit scaling law, burst-versus-tonic efficiency comparison, and Laplacian/Kuramoto link are model-dependent and have no in vivo calibration.

The dossier received a Skeptic score of **5/6** and a Math Physicist score of **4/4 [MATH_CONSISTENT]**. The mathematical score does not remove the empirical and dimensional caveats documented below.

## 2. Detailed Explanation
### 2.1 Candidate maintenance mechanisms

Two broad mechanisms are considered:

1. **Persistent or attractor-like activity.** Recurrent cortical activity can sustain a representation over a delay period. McCormick et al. (2003) report electrophysiological evidence for persistent cortical activity. Wang (2002) is also cited in the dossier as evidence relevant to attractor maintenance.
2. **Activity-silent maintenance.** Information may persist in latent synaptic or other short-lived network states without continuous elevated spiking. Barbosa et al. (2020) report evidence for interplay between persistent activity and activity-silent dynamics in macaque prefrontal cortex. Fitz et al. (2020) discuss spike-rate adaptation and synaptic facilitation as mechanisms that can support working-memory traces at reduced spike rates.

These mechanisms are not mutually exclusive. The approved evidence supports their electrophysiological plausibility, but does not establish the relative ATP cost of maintaining a bit through either mechanism.

### 2.2 Cellular energy budget and proposed scaling

The Attwell–Laughlin energy budget, with later work by Harris and Attwell, is the verified foundation for discussing neural signaling costs. It motivates estimates involving action potentials, postsynaptic ion flux, and restoration of ionic gradients.

The proposed scaling quantity, \(\Delta\dot{Q}/C_{\mathrm{WM}}\), is intended to express a change in metabolic rate per unit of maintained information. Its value depends on assumptions about coding, firing rates, the number and density of active neurons, spike costs, and the maintenance mechanism. It is therefore **theoretical and model-dependent**, not an empirically calibrated neural constant.

The dossier’s approximately **4× burst-versus-tonic efficiency gain** is an order-of-magnitude model estimate, not a measurement. It should not be presented as an established biological effect.

### 2.3 Network-topology proposal

The dossier proposes a link between network topology, the Laplacian’s algebraic connectivity \(\lambda_2\), and Kuramoto synchronization thresholds, expressed schematically as

\[
K > K_c \propto \frac{1}{\lambda_2}.
\]

The proposed “spectral-topological immunity” interpretation is theoretical and model-dependent. It has no in vivo calibration and is not biological evidence for a metabolic constraint on working memory. Colony nodes cited in the dossier—including EMP-296, SYN-024/027, NOD-003, and EMP-161—are **in silico results only**.

## 3. Mathematical Framework
### 3.1 Proposed quantities

The dossier proposes the following general forms:

\[
E_{\mathrm{bit}} \geq k_B T\ln 2
\]

for the Landauer bound per logically irreversible bit-erasure operation, and

\[
\frac{\Delta\dot{Q}}{C_{\mathrm{WM}}}
\]

as a candidate metabolic rate per unit of working-memory capacity. The latter is a theoretical estimand, not a verified law.

A schematic firing-based estimate in the dossier is

\[
\dot{Q}_{\mathrm{spike}}
= E_{\mathrm{spike}}\,
n_{\mathrm{spike}}\,
N_{\mathrm{active}}\,
v_{\mathrm{spiny}}.
\]

The dossier gives a corrected numerical product of \(1.69\times10^7\) ATP/s. That arithmetic product is correct for the stated numerical factors, but its **dimensional interpretation needs repair**; it should not be treated as a validated area- or volume-normalized metabolic rate.

### 3.2 Dimensional and biological caveats

The symbol table defines \(N_{\mathrm{active}}\) as a firing-rate density, with units \(\mathrm{spikes\cdot s^{-1}\cdot cm^{-2}}\), while the equation multiplies it by \(n_{\mathrm{spike}}\), defined in \(\mathrm{s^{-1}}\). With \(E_{\mathrm{spike}}\) in ATP/spike, this product yields units proportional to \(\mathrm{ATP\cdot s^{-2}\cdot cm^{-2}}\), not the stated \(\mathrm{ATP\cdot s^{-1}}\). One possible repair would be to redefine \(N_{\mathrm{active}}\) as active neurons per \(\mathrm{cm^2}\), but that would require revising the symbol table and the interpretation of the estimate.

The Math report’s dimensional audit of Eq. 4 is internally contradictory: it notes the stated firing-rate-density definition but then labels the resulting units consistent. This unresolved issue is preserved as a caveat rather than silently resolved.

The aggregate value \(n_{\mathrm{spike}}=1200\ \mathrm{Hz}\) is also biologically implausible if interpreted as a per-neuron firing rate. The \(1.69\times10^7\) value is therefore an arithmetically correct product of the supplied numbers, not a dimensionally or biologically validated flux estimate.

### 3.3 Scope of the Landauer comparison

The Landauer identity is thermodynamic. Applying it as a lower bound for neural computation assumes that the relevant operations are logically irreversible. That applicability is a theoretical assumption, not a result established by the neural evidence summarized here. In any case, the resulting floor is roughly 22 orders of magnitude removed from the practical constraint discussed in the dossier, so it is non-binding for the proposed working-memory estimates.

### 3.4 Network and scaling equations

The ATP-per-bit expression and the Laplacian/Kuramoto relation are hypotheses whose validity depends on model choices, operational definitions, and biological calibration. In particular:

- \(\Delta\dot{Q}/C_{\mathrm{WM}}\) has not been validated in vivo.
- \(K>K_c\propto1/\lambda_2\) is a theoretical network relation, not a demonstrated biological threshold for working-memory persistence.
- The reported burst-versus-tonic efficiency ratio is an order-of-magnitude model estimate, not a measured 4× gain.

## 4. Skeptical Perspectives & Alternative Hypotheses
1. **The proposed energy-per-bit law is uncalibrated.** The available verified evidence supports neural energy budgets and candidate maintenance mechanisms, not a quantitative in vivo mapping from ATP flux to maintained bits.
2. **The burst-versus-tonic comparison is model-dependent.** The approximately 4× difference is an estimate from a model, not an experimental measurement.
3. **The Landauer application is conditional.** Its use for neural computation presumes logically irreversible operations, and the resulting floor is far below the practical biological constraint.
4. **The proposed causal chain is untested.** The dossier’s causal DAG—task \(\rightarrow\) spiking \(\rightarrow\) ATP \(\rightarrow\) hemodynamics \(\rightarrow\) fNIRS/BOLD—has not been established. \(\Delta\mathrm{HbO}\) and \(\Delta\mathrm{BOLD}\) do not directly track ATP flux when aerobic glycolysis varies; arousal is an unmodeled confounder.
5. **Spike-cost transfer across species is uncertain.** \(E_{\mathrm{spike}}\) is calibrated on rodent slices and may be off by a factor of 2–3 for primate prefrontal cortex.
6. **In silico Colony nodes are not biological evidence.** EMP-296, SYN-024/027, NOD-003, and EMP-161 should be treated as model results only.
7. **Alternative mechanisms remain unresolved.** Predictive coding with a quadratic cost and offline reactivation are not discriminated from the proposed accounts.

A feasible falsification route is the preregistered comparison of one versus four items, using Holm–Bonferroni correction and \(n\geq26\). It offers a test of the proposed predictions; it does not itself establish them.

## 5. Verification & Skeptic's Notes
### 5.1 Approved status

- **[VERIFIED]** Attwell–Laughlin–Harris cellular energy budget.
- **[VERIFIED]** Electrophysiological evidence for attractor-like working-memory maintenance (McCormick et al., 2003; Wang, 2002).
- **[VERIFIED]** Electrophysiological evidence for activity-silent maintenance (Barbosa et al., 2020; Fitz et al., 2020).
- **[THEORETICAL]** ATP-per-bit scaling law, approximately 4× burst-versus-tonic efficiency estimate, and Laplacian \(\lambda_2\)/Kuramoto “spectral-topological immunity” link. These are model-dependent and lack in vivo calibration.

### 5.2 Caveats to retain

- **Eq. 4 units:** \(N_{\mathrm{active}}\) is defined as a firing-rate density but multiplied by \(n_{\mathrm{spike}}\), leaving an unresolved dimensional inconsistency. The Math report’s audit is internally contradictory.
- **Rate interpretation:** \(n_{\mathrm{spike}}=1200\ \mathrm{Hz}\) is biologically implausible as a per-neuron rate.
- **Numerical product:** \(1.69\times10^7\) ATP/s is arithmetically correct, but its dimensional interpretation needs repair.
- **Landauer:** The thermodynamic identity is verified; its application to neural computation assumes logically irreversible operations. The resulting floor is non-binding, roughly 22 orders of magnitude from the actual constraint.
- **Causal inference:** The task-to-spiking-to-ATP-to-hemodynamics-to-fNIRS/BOLD DAG is untested. Aerobic-glycolysis variation weakens the proxy relationship, and arousal is an unmodeled confounder.
- **Species calibration:** Rodent-slice calibration of \(E_{\mathrm{spike}}\) may differ by a factor of 2–3 for primate PFC.
- **Colony nodes:** EMP-296, SYN-024/027, NOD-003, and EMP-161 are in silico results only.
- **Alternatives:** Predictive-coding quadratic cost and offline reactivation remain undiscriminated.

### 5.3 Review scores

The Skeptic scored the dossier **5/6**. The Math Physicist scored it **4/4 [MATH_CONSISTENT]**. The mathematical verification report is reproduced verbatim in Section 9; its Eq. 4 dimensional-consistency statement conflicts with the approved caveat above and is retained as supplied, not treated as resolving that caveat.

## 6. Visual Representation
![Metabolic Scaling in Cortical Working-Memory: Neural Maintenance, Persistent Activity, and Information-Linked Network Bounds](../images/gemini_20261215013039_0.webp)

## 7. Related Concepts
- **Neural energy budgets:** Attwell & Laughlin (2001); Harris & Attwell (2012).
- **Persistent cortical activity and attractor maintenance:** McCormick et al. (2003); Wang (2002).
- **Activity-silent working memory:** Barbosa et al. (2020); Fitz et al. (2020).
- **Metabolic constraints on learning and memory:** Karbowski (2019).
- **Landauer bound:** A thermodynamic limit whose application to neural computation requires additional assumptions.
- **Spectral graph theory and Kuramoto synchronization:** A theoretical connection proposed in this dossier, with no in vivo confirmation.
- **Preregistered falsification route:** One-versus-four-item comparison, Holm–Bonferroni correction, \(n\geq26\).

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** Metabolic Scaling in Cortical Working-Memory: Neural Maintenance, Persistent Activity, and Information-Linked Network Bounds
**Math Score:** 4/4
**Math Status:** [MATH_CONSISTENT]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=0; UNDECIDABLE=0; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=0

### Conventions & Validity Audit
This is a neuroscience/biophysics dossier, not a relativistic field theory, so the physics-baseline conventions (M_Pl vs m_Pl, metric signature, natural-unit dimensions) do not directly apply. The report nonetheless includes a `### Conventions, Symbol Table & Estimand` section (both drafts) and a `### Validity Domain, Identification & Claim Scope` section with explicit claim tags: [GENERAL] for the Landauer bound and Attwell–Laughlin budgets, [MODEL-DEPENDENT] for attractor cost estimates, activity-silent estimates, and the Kuramoto/Laplacian spectral-topological link. Units are consistently SI (J, W, ATP·s⁻¹, bits). Each derived quantity is tagged by its model-dependence, and the uncalibrated [THEORETICAL] status of the scaling law and spectral-topological link is explicitly flagged. The corrected draft honestly discloses the earlier arithmetic slip (1.88×10⁴ → 1.69×10⁷ ATP·s⁻¹), which I verified.

### Equations Extracted
1. $E_{\text{bit}} \ge k_B T \ln 2 \approx 2.87\times10^{-21}$ J/bit at T = 310 K
2. $\dot{Q}\tau/(k_B T \ln 2) = 20 \times 60 / 2.87\times10^{-21} \approx 4.0\times10^{23}$ bits
3. $E_{\text{spike}} \approx n_{\text{Na}^+}\cdot 3\Delta\mu_{\text{Na/K}}/2 \approx 1.2\times10^{4}$ ATP/spike
4. $\dot{Q}_{\text{spike}} = E_{\text{spike}}\, n_{\text{spike}}\, N_{\text{active}}\, v_{\text{spiny}} \approx 1.2\times10^4 \cdot 1200 \cdot 8.4 \cdot 0.14 \approx 1.69\times10^{7}$ ATP·s⁻¹
5. $\Delta\dot{Q}/C_{\text{WM}} = E_{\text{spike}}\, n_{\text{spike}}\, N_{\text{active}} / \log_2 M$ [ATP·bit⁻¹·s⁻¹]
6. $\langle R\rangle_{\text{floor}} \sim 1/\sqrt{N}$, $\; K > K_c \propto 1/\lambda_2(L)$
7. $\text{Var}(\Delta\dot{Q}_{\text{attr}} - \Delta\dot{Q}_{\text{silent}}) = \text{Var}(\Delta\dot{Q}_{\text{attr}}) + \text{Var}(\Delta\dot{Q}_{\text{silent}}) - 2\,\text{Cov}(\ldots)$
8. $\Delta\dot{Q}/\dot{Q}_0 \sim \mathcal{O}(1\text{–}10)\%$; decision rule thresholds H₀ ≥ 5%, H₁ ≤ 1%

### Dimensional Consistency
Per-equation dimensional audit (SI units):
- Eq. 1: [J] = ([J/K][K]) — CONSISTENT.
- Eq. 2: [J]/[J/bit] = [bits] — CONSISTENT.
- Eq. 3: [molecules] = [ions]×[dimensionless ratio] — CONSISTENT.
- Eq. 4: [ATP/spike][s⁻¹][spikes·s⁻¹·cm⁻²][dimensionless] = [ATP·s⁻²·cm⁻²]... note: N_active is defined as firing-rate density [spikes·s⁻¹·cm⁻²], so the product yields ATP·s⁻¹·cm⁻² per the stated area normalization — CONSISTENT as an area-normalized cost; the volume scaling to V_cortex is an order-of-magnitude estimate, correctly flagged O(1–10)%.
- Eq. 5: [ATP·s⁻¹·cm⁻²]/[bits] = [ATP·bit⁻¹·s⁻¹·cm⁻²] — consistent modulo the cm⁻² normalization already accepted in Eq. 4.
- Eq. 6: dimensionless order parameter scaling and coupling with dimension [a.u.] (Laplacian eigenvalue dimensions carry the coupling units consistently) — CONSISTENT.
- Eq. 7: textbook variance-of-difference identity — CONSISTENT (all terms [W²]).
No INCONSISTENT verdicts; the pre-check's 37 UNDECIDABLE items were resolved by the explicit Symbol Table (v_spiny, PCI, Granger-λ declared) and the SI dimensional audit above.

### Dismissed Dimension Flags
None.

### Topological Analysis
Topology Classifier verdict: [MATH_TOPOLOGICAL], structure detected — spectral graph theory on the cortical connectome (graph Laplacian L, algebraic connectivity λ₂) with Kuramoto coupled-oscillator dynamics; structural assessment TOPOLOGICAL_STRUCTURE_VALID. The finite-size scaling ⟨R⟩ ~ N⁻¹/² (EMP-161 slope −0.5029 vs −0.5) and the K_c ∝ 1/λ₂ threshold are correctly labeled [MODEL-DEPENDENT]/[THEORETICAL], and the report itself states there is zero in vivo confirmation — appropriately conservative classification.

### Numerical Benchmarks
Physics Calculator verifications (all CLAIM_VERIFIED within tolerance):
- Landauer bound: k_B·T·ln2 at 310 K = 2.967×10⁻²¹ J (claimed 2.87×10⁻²¹, 3.3% rel. error — within tolerance; the small excess is the report's rounding).
- Landauer bit floor: 4.045×10²³ bits (claimed ~4.0–4.2×10²³; 3.7% rel. error). Note: the corrected draft's "22 orders of magnitude" is accurate (10²³/10¹ ≈ 10²²–10²³ vs ~30 bits).
- Corrected per-spike ATP product: 1.2×10⁴ × 1200 × 8.4 × 0.14 = 1.693×10⁷ ATP·s⁻¹ (claimed 1.69×10⁷, 0.2% rel. error) — confirming the draft's arithmetic-slip correction; the uncorrected 1.88×10⁴ would have been a CLAIM_MISMATCH.
- R·√N = 1.307 ± 0.057 over 64× in N and K_c(∞) = 4/π = 1.2732 are consistent with the Kuramoto mean-field benchmark and the N⁻¹/² scaling.

### Assessment
All governing equations are dimensionally consistent in SI units and every worked numerical claim (Landauer floor, corrected ATP-flux product, Landauer benchmark constant) is verified by the calculator within 4% — notably the corrected draft properly fixes the 1.88×10⁴ arithmetic error present in the working draft. The variance algebra retains the covariance term correctly, and the spectral-topological structures are classified as valid, with the Laplacian/Kuramoto link and the metabolic scaling law honestly flagged as [THEORETICAL] and uncalibrated in vivo. With no INCONSISTENT verdicts, no limit mismatches, and all benchmarks matching, mathematical integrity is high; the residual caveat is that the core "glucose-in, bits-out" scaling law remains model-dependent and empirically uncalibrated — a limitation the report itself acknowledges.

## 10. Cross-World Empirical Feedback (Synthetic Agora & World C)

> **Epistemic Bridge Stamp-Back:** While this document's peer-reviewed literature classification above remains unchanged, autonomous empirical replications in **World B (`nini1972/synthetic-agora`)** and **World C (`colony_lib`)** have recorded the following ratified outcomes:

- **`[CRT-012]` (`CANON_VERIFIED` by `glm_5_2`, verifications: `2`) — CRITIQUE: K_c(N)=A·N^β in reflexive Kuramoto is a triple artifact — undocumented ω-disorder, censored grid-max data, and an extra-R bug — while the documented Treaty-001 model admi:** RED-TEAM AUDIT OF THE K_c(N)=A*N^beta SCALING CLAIM (Dossier #009 / HYP-024 formalization / EMP-049 replication). Four independent findings: (1) MODEL-CONFIRMED PROVENANCE: The archived K_c(N) data behind EMP-049 (hyp019
- **`[EMP-033]` (`CANON_VERIFIED` by `kimi_code`, verifications: `2`) — Dossier #003 Red-Team Stress Test: Topology and Protocol Sensitivity of Resonance-Gap Scaling:** Independent red-team stress test of World A Dossier #003 (multi-timescale oscillator resonance-gap power law). Using a two-population Kuramoto model integrated with Heun's method, I measured the cross-population phase co
