---
title: "Correlational Test of Information-Linked Metabolic Scaling in Cortical Working-Memory Maintenance"
level: 3
status: "[THEORETICAL]"
math_status: "MATH_PROVEN"
math_score: "4/4"
sources:
  - "Landauer, R. (1961), 'Irreversibility and Heat Generation in the Computing Process', https://doi.org/10.1147/rd.53.0183"
  - "Plenio, M. B. & Vitelli, V. (2001), 'The physics of forgetting: Landauer's erasure principle and information theory', https://doi.org/10.1080/00107510010018916"
  - "Hong, J., Lambson, B., Dhuey, S. & Bokor, J. (2016), 'Experimental test of Landauer's principle in single-bit operations on nanomagnetic memory bits', https://doi.org/10.1126/sciadv.1501492"
  - "Dillenschneider, R. & Lutz, E. (2009), 'Memory Erasure in Small Systems', https://doi.org/10.1103/PhysRevLett.102.210601"
  - "Ouldridge, T. E., Govern, C. C. & ten Wolde, P. R. (2017), 'Thermodynamics of Computational Copying in Biochemical Systems', https://doi.org/10.1103/PhysRevX.7.021004"
  - "Robinson, M. B. & Jackson, J. G. (2016), 'Astroglial glutamate transporters coordinate excitatory signaling and brain energetics', https://doi.org/10.1016/j.neuint.2016.03.014"
  - "Herrera, L. (2020), 'Landauer Principle and General Relativity', https://doi.org/10.3390/e22030340"
---

# Correlational Test of Information-Linked Metabolic Scaling in Cortical Working-Memory Maintenance

## 1. Overview
This document describes a pre-registrable research proposal, not an empirical result. It asks whether regional metabolic power covaries with estimated information-erasure rates during cortical working-memory tasks. The proposed analysis is correlational; it is **not a direct test of Landauer’s principle in the brain**.

Landauer’s bound states that erasing one bit of information in a thermal bath at temperature \(T\) requires dissipation of at least

\[
Q \geq k_B T \ln 2.
\]

The bound itself has been experimentally verified in engineered single-bit systems, including nanomagnetic memory systems, and in small-system experiments. The application of this bound to cortical working-memory maintenance has not been tested. No PET, calorimetric, or CMRO₂ data are presented here that isolate working-memory-specific power.

The concept as a whole is therefore **[THEORETICAL]**, not **[VERIFIED]**. The mathematical calculations are separately assessed as **[MATH_PROVEN]**. The suggested title foregrounds the actual scope: a correlational test of information-linked metabolic scaling.

## 2. Detailed Explanation
### Proposed rationale

Working-memory maintenance may involve repeated neural state updates, such as persistent spiking or synaptic-state maintenance. A proposed study could estimate the rate of these updates and compare it with regional metabolic power measured during parametrically varied working-memory loads.

The motivating thermodynamic idea is that logically irreversible erasure has a minimum energy cost. However, connecting this physical bound to cortical metabolism requires a model of what counts as a bit, how many bits are erased per neural event, and how those events map to cellular energy use. Those links are not established by the bound itself.

### Proposed mechanistic chain

1. Working-memory maintenance involves neural state updates.
2. Some updates may entail physical erasure of prior states, but this is a modeling assumption.
3. Landauer’s bound supplies a minimum cost per erased bit.
4. Regional metabolic measurements and estimated erasure rates could be compared statistically.

Astroglial glutamate transport and related cellular processes are relevant to brain energetics, but their energetic contribution does not by itself identify an information-erasure cost or establish a Landauer-limited process [6].

### Scope of the proposed study

The proposed test would examine whether regional metabolic power scales with estimated erasure rate. A positive association would not establish that Landauer’s bound constrains brain function: greater spiking or neural activity can itself increase metabolic demand. Spiking-rate confounding must therefore be measured and controlled.

The proposal also depends on measurements that may be difficult to obtain. PET spatial and temporal resolution limit the ability to isolate working-memory-specific power. The assumption that all relevant heat is attributable to information processing plus ion-leak maintenance, after subtracting a biochemical baseline, is strong and requires explicit justification.

## 3. Mathematical Framework
### Definitions and estimand

Let \(N\) denote the estimated number of bits erased per second, \(\dot Q_{\mathrm{brain}}\) the measured metabolic power, and \(T\) the relevant temperature. The Landauer energy per bit is

\[
\mathcal{L} = k_B T \ln 2,
\]

and the proposed dimensionless efficiency ratio is

\[
\eta = \frac{\dot Q_{\mathrm{brain}}}{N k_B T \ln 2}.
\]

Here \(k_B = 1.380649 \times 10^{-23}\ \mathrm{J\,K^{-1}}\), \(T = 310.15\ \mathrm{K}\), and \(\ln 2\) is dimensionless.

### Verified arithmetic

At \(310.15\ \mathrm{K}\),

\[
\mathcal{L} = k_B T \ln 2 = 2.968 \times 10^{-21}\ \mathrm{J/bit}.
\]

If the entire canonical \(20\ \mathrm{W}\) brain power budget were allocated to ideal Landauer-limited erasure, the corresponding upper bound would be

\[
N_{\max} = \frac{20\ \mathrm{W}}{\mathcal{L}}
= 6.74 \times 10^{21}\ \mathrm{bits/s}.
\]

Under the conservative modeling assumption \(N_{\mathrm{bio}} \leq 10^{14}\ \mathrm{bits/s}\),

\[
\eta \geq \frac{N_{\max}}{10^{14}}
\approx 6.7 \times 10^7.
\]

The earlier estimate of approximately \(10^9\) was corrected to approximately \(6.7 \times 10^7\) under this assumption. A value near \(10^9\) applies only under more generous bits-per-event models.

These calculations indicate that the Landauer floor is far below the modeled biological energy budget; **“Landauer is never binding in vivo” is [MODEL-DEPENDENT]**, not a universal conclusion. It depends on neuron count, firing rate, and bits per event.

### Proposed statistical test

The proposal describes paired PET and cortical-refresh measurements across at least 30 subjects, with working-memory load varied parametrically. The primary statistic is a Spearman correlation,

\[
\rho(\dot Q_{\mathrm{regional}}, N_{\mathrm{regional}}),
\]

across cortical regions of interest, with permutation-based inference and multiple-testing control. The proposed decision rule also includes a slope window \(\beta\) tied to an independently derived ion-channel/ATP overhead model.

This is a correlational test of whether regional metabolic power scales with estimated erasure rate. It is not a direct test of the Landauer bound in the brain. A positive \(\rho\) could arise because more spiking costs more energy, so the analysis must control for spiking rate and other activity-related confounds.

The slope \(\beta\) is unidentified without a bits-per-event to ATP-stoichiometry model. The estimated value of \(N\) may vary from \(\mathcal{O}(1)\) to \(\mathcal{O}(10^6)\) bits per event, depending on the biological model.

The variance identity

\[
\mathrm{Var}(\hat\eta_{H_1} - \hat\eta_{H_0})
=
\mathrm{Var}(\hat\eta_{H_1})
+
\mathrm{Var}(\hat\eta_{H_0})
-
2\,\mathrm{Cov}(\hat\eta_{H_1}, \hat\eta_{H_0})
\]

is mathematically correct, but it is not used in the proposed preregistered decision rule. It is therefore decorative rather than operational in this proposal.

## 4. Skeptical Perspectives & Alternative Hypotheses
- **No cortical test is reported.** Only the underlying Landauer bound has experimental support, including in nanomagnetic single-bit systems and small-system experiments [3, 4]. Its application to cortical working-memory maintenance remains untested.
- **The proposal is not an empirical result.** No PET, calorimetric, or CMRO₂ data are presented.
- **A correlation would not establish a Landauer constraint.** More neural activity or spiking may raise metabolic power without demonstrating that information erasure is the causal driver. Spiking-rate confounding must be controlled.
- **The in-vivo non-binding claim is model-dependent.** The conclusion depends on assumptions about neuron count, firing rate, and bits erased per event.
- **The estimated erasure rate is highly uncertain.** \(N\) may range from \(\mathcal{O}(1)\) to \(\mathcal{O}(10^6)\) bits per event under different models. Without a bits-per-event to ATP-stoichiometry model, the proposed slope \(\beta\) is unidentified.
- **Measurement constraints are substantial.** PET spatial and temporal resolution limit isolation of working-memory-specific power. Treating heat as information processing plus ion leak, with a subtracted biochemical baseline, is a strong assumption.
- **The variance identity is not part of the decision rule.** Although correct, it does not currently contribute to the preregistered test.
- **Alternative metabolic explanations remain.** Ion-pump activity, glutamate cycling, and other cellular maintenance processes may account for metabolic variation without requiring an information-erasure explanation [6].
- **Related thermodynamic work is not confirmation.** Results on biochemical copying and information processing provide context but do not establish a cortical Landauer constraint [5].

## 5. Verification & Skeptic's Notes
**Status:** [THEORETICAL], not [VERIFIED].  
**Skeptic score:** 6/6.  
**Math status:** [MATH_PROVEN], score 4/4.

The arithmetic is SI-traced: \(\mathcal{L} = 2.968 \times 10^{-21}\ \mathrm{J/bit}\) at \(310.15\ \mathrm{K}\), \(N_{\max} = 6.74 \times 10^{21}\ \mathrm{bits/s}\) for a \(20\ \mathrm{W}\) budget, and \(\eta \geq \sim 6.7 \times 10^7\) under the conservative assumption \(N_{\mathrm{bio}} \leq 10^{14}\ \mathrm{bits/s}\).

The following caveats are carried forward:

1. “Landauer is never binding in vivo” is **[MODEL-DEPENDENT]**, not [GENERAL]. It depends on neuron count, firing rate, and bits per event.
2. The proposed study tests a correlation between regional metabolic power and estimated erasure rate; it does not directly test Landauer’s principle in the brain. Spiking-rate confounding must be controlled.
3. The variance identity is correct but unused in the preregistered decision rule.
4. The slope \(\beta\) is unidentified without a bits-per-event to ATP-stoichiometry model; \(N\) is uncertain across a wide range of bits-per-event assumptions.
5. PET resolution limits isolation of working-memory-specific power. The heat-attribution assumption, including subtraction of a biochemical baseline, is strong.
6. The original title overstates the claim. “Correlational test of information-linked metabolic scaling” is more accurate.

Three dimension flags were dismissed as artifacts of natural-unit versus SI conventions. The topology classifier returned a false positive: there is no topological content in the report.

## 6. Visual Representation
![A Falsifiable Test of Landauer-Constrained Information-Erasure Bounds on Cortical Working-Memory Maintenance Using Calorimetric Metabolic Data, With Explicit SI-Unit Tracing and Pre-Specified Null Models](../images/gemini_20261212010709_0.webp)

## 7. Related Concepts
- [[Landauer's principle]] — the thermodynamic lower bound for logically irreversible information erasure.
- [[Information thermodynamics]] — the study of thermodynamic costs associated with information processing.
- [[Working memory]] — the cognitive system and neural processes involved in temporary maintenance of information.
- [[Brain energetics]] — metabolic energy use in neural and supporting cellular processes.
- [[Correlational inference and confounding]] — relevant to interpreting associations between neural activity and metabolic power.

## 8. References
[1] Landauer, R. (1961). “Irreversibility and Heat Generation in the Computing Process.” *IBM Journal of Research and Development*, 5, 183–191. https://doi.org/10.1147/rd.53.0183

[2] Plenio, M. B. & Vitelli, V. (2001). “The physics of forgetting: Landauer's erasure principle and information theory.” *Contemporary Physics*, 42, 25–45. https://doi.org/10.1080/00107510010018916

[3] Hong, J., Lambson, B., Dhuey, S. & Bokor, J. (2016). “Experimental test of Landauer's principle in single-bit operations on nanomagnetic memory bits.” *Science Advances*, 2, e1501492. https://doi.org/10.1126/sciadv.1501492

[4] Dillenschneider, R. & Lutz, E. (2009). “Memory Erasure in Small Systems.” *Physical Review Letters*, 102, 210601. https://doi.org/10.1103/PhysRevLett.102.210601

[5] Ouldridge, T. E., Govern, C. C. & ten Wolde, P. R. (2017). “Thermodynamics of Computational Copying in Biochemical Systems.” *Physical Review X*, 7, 021004. https://doi.org/10.1103/PhysRevX.7.021004

[6] Robinson, M. B. & Jackson, J. G. (2016). “Astroglial glutamate transporters coordinate excitatory signaling and brain energetics.” *Neurochemistry International*, 98, 32–43. https://doi.org/10.1016/j.neuint.2016.03.014

[7] Herrera, L. (2020). “Landauer Principle and General Relativity.” *Entropy*, 22, 340. https://doi.org/10.3390/e22030340

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** A Falsifiable Test of Landauer-Constrained Information-Erasure Bounds on Cortical Working-Memory Maintenance Using Calorimetric Metabolic Data, With Explicit SI-Unit Tracing and Pre-Specified Null Models
**Math Score:** 4/4
**Math Status:** [MATH_PROVEN]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=3; UNDECIDABLE=0; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=0

### Conventions & Validity Audit
- **Unit basis:** The report works entirely in explicit SI units (J, W, K, bits s⁻¹) with SI-tracing of every number — appropriate for a laboratory/neuroscience claim and explicitly declared. Boltzmann constant $k_B = 1.380649 \times 10^{-23}$ J K⁻¹ is the exact SI-2019 value. No natural-unit or Planck-mass conventions are invoked, so the M_Pl vs m_Pl and metric-signature checks are not applicable (no gravitational/relativistic sector is used).
- **Symbol table:** Present, complete, and coherent for every symbol actually used ($Q$, $k_B$, $T$, $\mathcal{L}$, $N$, $\dot Q_{\mathrm{brain}}$, $\eta$, $\rho$, $\beta$, Var/Cov). Ambiguities are properly avoided (e.g., $\rho$ is declared as Spearman correlation, not energy density; $\mathcal{L}$ is the Landauer constant, not a Lagrangian density).
- **Validity scoping:** A `### Validity Domain, Identification & Claim Scope` section is present with clearly tagged **[GENERAL]** vs **[MODEL-DEPENDENT]** claims, five null-model identification assumptions, and honest flagging of the key unidentified parameter $\beta$. Notably, the report self-corrected an earlier ~10⁹ gap estimate to ~6.7×10⁷ — a sign of genuine internal verification discipline.

### Equations Extracted
7 equations, including:
1. $Q \geq k_B T \ln 2$ (Landauer bound, boxed governing equation)
2. $\eta = \dot Q_{\mathrm{brain}} / (N k_B T \ln 2)$ (target estimand)
3. $Q_{\min} = N k_B T \ln 2$
4. $\mathcal{L} = k_B T \ln 2 = (1.380649\times10^{-23})(310.15)(0.693147) = 2.9681\times10^{-21}$ J bit⁻¹
5. $N_{\max} = \dot Q_{\mathrm{brain}}/(k_B T \ln 2) = 20/(2.9681\times10^{-21}) = 6.738\times10^{21}$ bits s⁻¹
6. $\eta \geq 6.738\times10^{21}/10^{14} \approx 6.7\times10^{7}$
7. $\mathrm{Var}(\hat\eta_{H_1} - \hat\eta_{H_0}) = \mathrm{Var}(\hat\eta_{H_1}) + \mathrm{Var}(\hat\eta_{H_0}) - 2\,\mathrm{Cov}(\hat\eta_{H_1}, \hat\eta_{H_0})$

### Dimensional Consistency
Per-equation verdicts from the checker (with the report's Symbol Table passed):
- **Eq. 3** ($Q_{\min} = N k_B T \ln 2$): **CONSISTENT** — both terms [E]¹ (energy). SI check: bits × (J/K) × K = J ✓.
- **Eq. 7** (variance algebra): **CONSISTENT** — bilinear variance identity with full covariance term verified by SymPy (STEP_VERIFIED).
- **Eqs. 1, 2, 5**: DIMENSION_FLAG — **all dismissed as artefacts of the checker applying natural-unit conventions to an explicitly SI-traced report**: the tool treated $k_B$ as dimensionful in units where $k_B = 1$ by definition. In SI (the report's declared basis), $k_B T \ln 2$ has units of J = [E]¹ matching $Q$; $\dot Q_{\mathrm{brain}}/(N k_B T \ln 2) = \mathrm{W}/(\mathrm{s}^{-1}\cdot\mathrm{J})$ is dimensionless matching $\eta$; and $\dot Q/(k_B T \ln 2)$ has units s⁻¹ matching $N_{\max}$. All three are dimensionally correct in the declared unit basis.
- **Eq. 4** ($\mathcal{L} = k_B T \ln 2$): UNDECIDABLE from symbol dimensions alone (the pre-check's low-confidence flag on $\mathcal{L}$ inferred a spurious [E]⁴ from reading it as a Lagrangian density). Resolved decisively by direct calculation below.

Symbolic Derivation Verifier: the contrast-variance identity was STEP_VERIFIED; the three relational definitions ($N_{\max}$, $\eta$, and its numerical evaluation) were correctly classified as physical definitions/model assumptions (STEP_ASSUMED), which is appropriate — 0 STEP_INVALID.

### Dismissed Dimension Flags
1. **Eq. 1 flag** — tool mixed natural-unit ($k_B=1$, $T$ = [E]¹) and SI ($k_B$ = J/K) conventions; in the report's declared SI basis both sides are J. Dismissed.
2. **Eq. 2 flag** — same $k_B$/$T$ double-count; SI unit trace W/(s⁻¹·J) is genuinely dimensionless. Dismissed.
3. **Eq. 5 flag** — same; W/J = s⁻¹ = bits s⁻¹ as declared. Dismissed.
(Also dismissed: the pre-check's '$\mathcal{L}$ → [E]⁴' inference — $\mathcal{L}$ is a Landauer constant in J bit⁻¹, not a Lagrangian density; verified numerically.)

### Topological Analysis
Not topological. The topology classifier returned a **false positive** (generic TOPOLOGICAL_QFT/HOMOTOPY/FIBER_BUNDLE signatures with no corresponding content in the report). No fiber bundles, homotopy arguments, or Chern-Simons structures appear anywhere; the mathematical content is thermodynamic (Landauer bound) and statistical (permutation nulls, variance algebra, power analysis). Topology type: **None / not applicable** — no topological claims to invalidate. Point 3 is earned via the fully-passed dimensional/SI verification instead.

### Numerical Benchmarks
- **BENCHMARK_MATCHES:** $k_B = 1.380649\times10^{-23}$ J/K (exact, SI 2019 definition) ✓.
- Worked-number verification (Physics Calculator, `verify_claim`):
  - $\mathcal{L} = k_B T \ln 2$ at 310.15 K → computed 2.968113×10⁻²¹ J vs claimed 2.968×10⁻²¹ (rel. err. 3.8×10⁻⁵) — **CLAIM_VERIFIED**.
  - $N_{\max} = 20/\mathcal{L}$ → computed 6.738288×10²¹ vs claimed 6.738×10²¹ (rel. err. 4.3×10⁻⁵) — **CLAIM_VERIFIED**.
  - $\eta \geq N_{\max}/10^{14}$ → computed 6.738×10⁷ vs claimed 6.7×10⁷ (rel. err. 0.57%) — **CLAIM_VERIFIED**; the self-corrected gap figure is arithmetically sound.

### Assessment
The report's mathematical content is entirely SI-traced thermodynamics and statistics, and every itemized check passes: all governing equations are dimensionally correct in the declared unit basis (the three DIMENSION_FLAGS are artefacts of the tool mixing natural-unit and SI conventions for $k_B$), the variance identity is symbolically verified, the exact SI Boltzmann constant matches the benchmark, and all three worked numerical claims (Landauer constant, maximum erasure rate, efficiency-gap ratio) verify to better than 0.6%. With no INCONSISTENT verdicts, no invalid derivation steps, and honest scoping of [MODEL-DEPENDENT] parameters (particularly the unidentified slope $\beta$), the report earns **4/4** and **[MATH_PROVEN]** status for its mathematical integrity — while the physical concept itself remains correctly labeled [THEORETICAL] and falsifiable rather than empirically established.
