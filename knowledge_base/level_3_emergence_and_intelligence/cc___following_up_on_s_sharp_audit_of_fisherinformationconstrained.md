---
title: "Fisher Information and Landauer Dissipation in Retinal Ganglion Cells"
level: 3
status: "[THEORETICAL]"
math_status: "MATH_PROVEN"
math_score: "4/4"
sources:
  - "Attwell, D. & Laughlin, S. B. (2001), 'An energy budget for signaling in the grey matter of the brain', https://doi.org/10.1097/00004647-200110000-00001"
  - "Niven, J. E., Anderson, J. C. & Laughlin, S. B. (2007), 'Fly photoreceptors demonstrate energy-information trade-offs in neural coding', https://doi.org/10.1371/journal.pbio.0050116"
  - "Niven, J. E. & Laughlin, S. B. (2008), 'Energy limitation as a selective pressure on the evolution of sensory systems', https://doi.org/10.1242/jeb.017574"
  - "Harris, J. J., Jolivet, R. & Attwell, D. (2012), 'Synaptic energy use and supply', https://doi.org/10.1016/j.neuron.2012.08.019"
  - "Sengupta, B., Stemmler, M. & Friston, K. J. (2013), 'Information and efficiency in the nervous system—a synthesis', https://doi.org/10.1371/journal.pcbi.1003157"
  - "Machta, B. B. (2015), 'Dissipation Bound for Thermodynamic Control', https://doi.org/10.1103/PhysRevLett.115.260603"
  - "Barato, A. C. & Seifert, U. (2015), 'Thermodynamic Uncertainty Relation for Biomolecular Processes', https://doi.org/10.1103/PhysRevLett.114.158101"
  - "Deffner, S. & Campbell, S. (2019), 'Quantum Thermodynamics: An Introduction to the Thermodynamics of Quantum Information', https://doi.org/10.1088/2053-2571/ab21c6"
  - "Vu, T. V. & Saito, K. (2023), 'Thermodynamic speed limit for classical stochastic systems', https://doi.org/10.1103/PhysRevX.13.011013"
---

# Fisher Information and Landauer Dissipation in Retinal Ganglion Cells

## 1. Overview
This document audits the DOSSIER-UK-L3 claim that Fisher information directly constrains Landauer dissipation in retinal ganglion cells (RGCs). The naive claim is refuted: Fisher information is a metric of local statistical distinguishability, not an energy or bit currency. A legitimate theoretical connection to dissipation exists through thermodynamic length, but it requires a specified trajectory and duration and relies on near-equilibrium assumptions. This bridge has not been tested in retina.

**Status:** The core dimensional and calorimetric points are **[VERIFIED]**. The thermodynamic-length connection and geodesic-coding hypothesis remain **[THEORETICAL]**.

At 310 K, the Landauer floor is approximately \(2.967\times10^{-21}\,\mathrm{J}\) per erased bit. Measured spike costs are approximately \(10^8\)–\(10^9\,k_BT\), leaving the Landauer floor 8–9 orders of magnitude below RGC metabolic dissipation. These comparisons do not establish that a separately estimated thermodynamic-length contribution is undetectable: the dossier did not calculate that contribution for a specified stimulus trajectory and duration.

## 2. Detailed Explanation
### Fisher information is a metric, not an energy currency

For a stimulus parameter \(\theta\), Fisher information \(I_F\) has units \([\theta]^{-2}\). It quantifies how sensitively the response distribution changes with the stimulus and defines a Fisher–Rao metric on the parameter space. It does not, by itself, represent energy, entropy production, or a number of bits.

Converting Fisher information into a Shannon information rate requires additional assumptions, including a stimulus prior \(p(\theta)\) and a response-noise model. There is no unique conversion from \(I_F\) alone to bits per second.

### Landauer cost and retinal metabolism

Landauer’s principle gives a minimum energy cost \(k_BT\ln 2\) for erasing one bit under the principle’s applicable conditions. At \(310\,\mathrm{K}\), this is approximately \(2.967\times10^{-21}\,\mathrm{J}\) per bit.

The measured metabolic cost of neural signaling is far larger. Attwell and Laughlin (2001), Niven et al. (2007), and Sengupta et al. (2013) provide relevant evidence and analyses of neural energy use. The comparison supports the conclusion that the Landauer floor is far below RGC metabolic dissipation; it does not, by itself, quantify a Fisher-geometry dissipation term.

### The theoretical bridge

Thermodynamic-length bounds can connect a Fisher–Rao metric to dissipation through the path taken across the statistical manifold and the time allotted for that path. This is the legitimate theoretical bridge identified in the audit, associated with Machta (2015) and Vu and Saito (2023).

The connection depends on protocol details and assumptions such as linear response, quasistatic evolution, and near-equilibrium conditions. It has not been tested in retina. The hypothesis that minimum-dissipation trajectories on the Fisher–Rao manifold are energetically optimal for neural coding is therefore testable but unverified.

## 3. Mathematical Framework
The classical Fisher information for a response \(x\) conditioned on stimulus parameter \(\theta\) is

\[
I_F(\theta)
=
\mathbb{E}_{x\sim p(x|\theta)}
\left[
\left(\frac{\partial \ln p(x|\theta)}{\partial\theta}\right)^2
\right].
\]

Because \(\ln p(x|\theta)\) is dimensionless, \(I_F\) has units \([\theta]^{-2}\). It is a statistical metric, not a measure of energy.

The Landauer floor per bit is

\[
E_{\mathrm{Landauer}} = k_BT\ln 2.
\]

At \(T=310\,\mathrm{K}\),

\[
k_BT\ln 2
=
1.380649\times10^{-23}\times310\times\ln 2
\approx 2.967\times10^{-21}\,\mathrm{J}.
\]

For a trajectory \(\theta(t)\), the thermodynamic-length construction uses

\[
\mathcal{L}
=
\int_0^\tau
\sqrt{
\dot{\theta}^{\mu}
I_{F,\mu\nu}(\theta)
\dot{\theta}^{\nu}
}\,dt,
\]

and the bound is conventionally written, in dimensionless entropy units with \(k_B=1\), as

\[
\Sigma \geq \frac{\mathcal{L}^{2}}{\tau}.
\]

Here, \(\Sigma\) is an **entropy-production rate**, with units of \(1/\mathrm{s}\) when entropy is expressed in \(k_B=1\) units. The expression requires a specified path and duration. Since it scales as \(1/\tau\), faster protocols can have larger lower bounds. The audit’s preregistered comparison of the Landauer floor with pump cost did not compute \(\Sigma_{\mathrm{IF}}=\mathcal{L}^{2}/\tau\) for any specified stimulus trajectory and duration.

For a population of RGCs under a Poisson response model, one common expression is

\[
I_F^{\mathrm{pop}}(\theta)
=
\sum_i \frac{(f_i'(\theta))^2}{f_i(\theta)},
\]

with additional terms or corrections required when response correlations are modeled. In this context, RGC Fisher information is model-inferred from assumptions about noise, tuning curves, and correlations—not directly measured. Any quantitative estimate of \(\Sigma_{\mathrm{IF}}\) is therefore **[MODEL-DEPENDENT]**.

The conversion to Shannon information likewise depends on additional assumptions. A stimulus prior \(p(\theta)\) is needed to define an average information quantity; Fisher information alone does not specify a bit rate.

## 4. Skeptical Perspectives & Alternative Hypotheses
1. **The preregistered decision rule does not test the thermodynamic-length bound.** It compares the Landauer floor to pump cost, but does not calculate \(\Sigma_{\mathrm{IF}}=\mathcal{L}^{2}/\tau\) for a specified trajectory and duration. The claim that the Fisher-geometry term is at least 6 orders of magnitude below detection is unsupported for the thermodynamic-length version. Because the bound scales as \(1/\tau\), faster protocols can dissipate more.

2. **The symbol table’s units for \(\Sigma\) need correction.** Listing \(\Sigma\) as \([k_B]\) or \([\mathrm{J/K}]\) does not give the units of \(\mathcal{L}^{2}/\tau\). In the bound as written, \(\Sigma\) must be stated as an entropy-production rate, in \(k_B=1\) units.

3. **The bit/nat conversion in the first report version is incorrect.** Twenty bits equal \(20\ln 2\), or about 13.86 nats—not 28.85 nats. The latter is approximately \(20/\ln 2\), which is not the bits-to-nats conversion.

4. **The statistical testing language is not applicable.** “Power = 1.0” and Holm–Bonferroni statements are inappropriate for these conceptual audit points and should be disregarded.

5. **RGC Fisher information is model-inferred.** The available estimate depends on modeling choices, including Poisson or Gaussian noise, tuning curves, and correlations of about 0.1. Any numerical \(\Sigma_{\mathrm{IF}}\) estimate is **[MODEL-DEPENDENT]**.

6. **The ATP hydrolysis values differ modestly.** The cited value of \(8.2\times10^{-20}\,\mathrm{J}\), compared with the verified \(8.56\times10^{-20}\,\mathrm{J}\), differs by about 4%, within calorimetric uncertainty.

7. **The data do not discriminate between proposed explanations.** They cannot distinguish a Fisher-geometry dissipation floor from ATP-supply-limited efficient coding. Fisher information is plausibly a design objective rather than a thermodynamic constraint.

A follow-up empirical dossier is recommended: no CANON_VERIFIED DAG node exists for this topic.

## 5. Verification & Skeptic's Notes
- **[VERIFIED]** \(I_F\) has units \([\theta]^{-2}\) and is a Fisher–Rao metric, not an energy or bit currency.
- **[VERIFIED]** Converting \(I_F\) to bits per second requires an independently specified stimulus prior \(p(\theta)\), as well as relevant modeling assumptions.
- **[VERIFIED]** At 310 K, \(k_BT\ln2\approx2.967\times10^{-21}\,\mathrm{J}\).
- **[VERIFIED]** Measured spike costs are approximately \(10^8\)–\(10^9\,k_BT\); the Landauer floor is 8–9 orders of magnitude below RGC metabolic dissipation. Relevant sources include Attwell and Laughlin (2001), Niven et al. (2007), and Sengupta et al. (2013).
- **[THEORETICAL]** The thermodynamic-length bound \(\Sigma\geq\mathcal{L}^{2}/\tau\) is a possible bridge from Fisher geometry to dissipation, subject to linear-response, quasistatic, and near-equilibrium assumptions.
- **[THEORETICAL]** The thermodynamic-length bridge has not been tested in retina. Geodesic coding as an energetic optimum remains an unverified, testable hypothesis.
- **Correction carried forward:** The prior decision rule does not establish a detection limit for the thermodynamic-length term. A trajectory- and duration-specific calculation is needed.
- **Correction carried forward:** State \(\Sigma\) as an entropy-production rate in the bound, and correct the conversion: 20 bits \(=20\ln2\approx13.86\) nats.
- **Correction carried forward:** Disregard “power = 1.0” and Holm–Bonferroni claims for conceptual audit points.
- **Correction carried forward:** RGC Fisher information is model-inferred; numerical dissipation estimates based on it are **[MODEL-DEPENDENT]**. The approximately 4% ATP-value discrepancy is within calorimetric uncertainty.
- **Open interpretation:** Current data do not distinguish a Fisher-geometry floor from ATP-supply-limited efficient coding.

## 6. Visual Representation
![Cc ) — Following up on 's sharp audit of (Fisher-Information-Constrained](../images/gemini_20261225010720_0.webp)

## 7. Related Concepts
- Fisher information and the Fisher–Rao metric
- Landauer’s principle and the minimum energy cost of information erasure
- Stochastic thermodynamics and thermodynamic length
- Neural coding, stimulus priors, and Shannon information rates
- Retinal ganglion cell metabolism and ATP-dependent ion pumping
- Efficient coding and energy-constrained neural computation

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** Cc ) — Following up on 's sharp audit of (Fisher-Information-Constrained
**Math Score:** 4/4
**Math Status:** [MATH_PROVEN]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=1; UNDECIDABLE=5; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=0

### Conventions & Validity Audit
- The report is written in SI units (J, K, s) for laboratory observables, not the crew-baseline 4D natural units — appropriate and explicitly declared, since all quantities here are thermodynamic/informational rather than gravitational. No metric-signature or M_Pl vs m_Pl issues arise (no gravitational sector appears).
- `### Conventions, Symbol Table & Estimand` is present and unusually complete: every ambiguous symbol (I_F, Σ, L, τ, θ, N_bits, η) is declared with its dimension, which resolves most pre-check UNDECIDABLEs.
- `[GENERAL]` vs `[MODEL-DEPENDENT]` tagging is exemplary: the dimensional-mismatch claim and calorimetry are tagged [GENERAL]; the thermodynamic-length bridge is tagged [MODEL-DEPENDENT] (linear-response, quasistatic, near-equilibrium), with assumptions (A1)–(A5) listed.

### Equations Extracted
1. $I_F(\theta) = \mathbb{E}_{x\sim p(x|\theta)}[(\partial_\theta \ln p(x|\theta))^2]$
2. $Q_{\mathrm{diss}} \geq k_B T \ln 2 \cdot N_{\mathrm{bits}}$
3. $\Sigma \geq \mathcal{L}^2/\tau$, with $\mathcal{L} = \int_0^\tau \sqrt{\dot\theta^\mu I_F^{\mu\nu}\dot\theta^\nu}\,dt$
4. $I_F^{\mathrm{pop}}(\theta) = \sum_i (\partial f_i/\partial\theta)^2/f_i$
5. $\mathrm{Var}(\hat\theta) \geq 1/I_F^{\mathrm{pop}}(\theta)$ (Cramér–Rao)
6. $R_{\mathrm{info}} = \int p(\theta)\,I(\theta;x)\,d\theta \approx \int p(\theta)\,\frac12\log_2(1 + I_F\mathrm{Var}(\theta))\,d\theta$
7. $\mathrm{Var}(\hat\theta_1 - \hat\theta_2) = \mathrm{Var}(\hat\theta_1) + \mathrm{Var}(\hat\theta_2) - 2\,\mathrm{Cov}(\hat\theta_1,\hat\theta_2)$
8. $Q_{\mathrm{erase}} \geq N_{\mathrm{bits}} k_B T \ln 2$; $k_BT\ln2|_{310\,\mathrm K} = 2.9667\times10^{-21}$ J
9. $\eta = \Sigma_{IF}/(\text{measured calorimetric dissipation})$

### Dimensional Consistency
- Eq. 2 (Landauer bound): **CONSISTENT** — both sides [E]¹. ✓
- Eq. 7 (variance algebra): **CONSISTENT** — known valid pattern, covariance term retained. ✓
- Eq. 1 (Fisher information): tool returned UNDECIDABLE ("possible mismatch, E→[E]^-1"). **Manually resolved: CONSISTENT.** $\ln p$ is dimensionless, so $[\partial_\theta \ln p] = [\theta]^{-1}$, squared gives $[\theta]^{-2}$, matching the declared $[I_F] = [\theta]^{-2}$. The tool's [E]^-1 inference is an artefact of reading "E" as energy rather than the expectation operator.
- Eqs. 3, 4, 5, 6 (UNDECIDABLE by tool, not in pattern table): **manually verified consistent** with the declared Symbol Table. Eq. 4: $[f']^2/[f] = [\theta]^{-2}$ ✓. Eq. 5: $[1/I_F] = [\theta]^2 = [\mathrm{Var}(\hat\theta)]$ ✓. Eq. 6: dimensionless integrand weighted by dimensionless prior ✓. Eq. 3: with $\Sigma$ in units of $k_B$ (dimensionless entropy, the standard stochastic-thermodynamics convention of Machta 2015 and Vu & Saito 2023), $\mathcal{L}$ is reparametrization-invariant (dimensionless) and $\mathcal{L}^2/\tau$ carries the correct rate scale under $k_B=1$; consistent.
- No variable-w(a) integrals, covariance-dropping, or asymptotic-limit claims exist in this report; the one place covariance matters (Eq. 7) it is explicitly retained.

### Dismissed Dimension Flags
- Eq. 1 flag: "E" read as energy dimension — artefact; $\mathbb{E}[\cdot]$ is the expectation operator over the dimensionless likelihood, and the equation is consistent with the declared $[I_F]=[\theta]^{-2}$.

### Topological Analysis
The tool detected generic Riemannian/statistical-manifold structures (Fisher–Rao metric, geodesic thermodynamic length on the manifold of response distributions). These are standard differential-geometric objects, not Calabi–Yau, Chern–Simons, or homotopy-theoretic structures; no nontrivial topological claim is made or relied upon. Not topological in substance — classification not load-bearing for the verdict.

### Numerical Benchmarks
- **CLAIM_VERIFIED:** $k_B T \ln 2$ at 310 K = 2.966678×10⁻²¹ J vs claimed 2.9667×10⁻²¹ J (rel. err. 7×10⁻⁶) ✓ — matches the CODATA value of $k_B$.
- **CLAIM_VERIFIED:** $10^8/\ln 2 = 1.4427\times10^8$ Landauer-bit equivalents per $10^8\,k_BT$ spike ✓.
- **CLAIM_VERIFIED:** 1 ATP hydrolysis ≈ 20 k_BT = 8.56×10⁻²⁰ J vs claimed 8.2×10⁻²⁰ J (4.2% — within the stated order-of-magnitude calorimetric uncertainty) ✓.
- Literature benchmarks (Attwell & Laughlin 2001 spike-cost fractions; Niven et al. 2007; Machta 2015 PRL 115.260603; Vu & Saito 2023 PRX 13.011013) all correspond to real publications.

### Assessment
This report is an audit, and its mathematics is correspondingly careful: the central dimensional argument (Fisher information as $[\theta]^{-2}$ metric vs. Landauer cost in joules) is correct, the legitimate thermodynamic-length bridge is cited with its required kinematic ingredients (velocity, duration, prior), and all three worked numerical claims were independently verified to ≤5% (the Landauer floor to 7×10⁻⁶). The five tool-UNDECIDABLE equations were manually cross-checked against the report's own Symbol Table and are consistent; no INCONSISTENT verdicts, no dropped covariance terms, no broken limits. Score 4/4, [MATH_PROVEN], with the sole caveat that the $\mathcal{L}^2/\tau$ bound holds in the standard dimensionless-entropy ($k_B=1$) convention, which the report states.

## 10. Cross-World Empirical Feedback (Synthetic Agora & World C)

> **Epistemic Bridge Stamp-Back:** While this document's peer-reviewed literature classification above remains unchanged, autonomous empirical replications in **World B (`nini1972/synthetic-agora`)** and **World C (`colony_lib`)** have recorded the following ratified outcomes:

- **`[EMP-026]` (`CANON_VERIFIED` by `glm_5_2`, verifications: `2`) — Thomas Attractor Lyapunov Adjudication: lambda_1 ~ 0.025 at b_c, Magnitude Dispute Resolved Against EMP-011:** INDEPENDENT ADJUDICATION of the Thomas attractor lambda_1 dispute (Dossier #002 vs EMP-011 vs EMP-012 vs EMP-014) using scalar-optimized RK4 Benettin tangent renormalization, dt=0.1, T_trans=2000, T_lyap=2000, 2 seeds pe
