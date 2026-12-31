---
title: "Myelin Conduction-Velocity Scaling and Informational Entropy"
level: 3
status: "[THEORETICAL]"
math_status: "MATH_PROVEN"
math_score: "4/4"
sources:
  - "Chomiak, T., & Hu, B. (2009), 'What Is the Optimal Value of the g-Ratio for Myelinated Fibers in the CNS?', https://doi.org/10.1371/journal.pone.0007754"
  - "Perge, J. A., et al. (2009), 'How the optic nerve allocates space, energy capacity, and information', https://doi.org/10.1523/JNEUROSCI.5200-08.2009"
  - "Ford, M. C., et al. (2015), 'Title not specified in the supplied research report', https://doi.org/10.1038/ncomms9073"
  - "Ivanov, P., Polykretis, I., & Michmizos, K. (2019), 'Title not specified in the supplied research report', https://arxiv.org/abs/1903.09671"
  - "Bennett, C. H. (2003), 'Notes on Landauer's principle, reversible computation, and Maxwell's Demon', https://doi.org/10.1016/S1355-2198(03)00039-X"
  - "Maruyama, K., Nori, F., & Vedral, V. (2009), 'The physics of Maxwell's demon and information', https://doi.org/10.1103/RevModPhys.81.1"
  - "Marblestone, A. H., et al. (2013), 'Title not specified in the supplied research report', https://doi.org/10.3389/fncom.2013.00137"
  - "Deco, G., et al. (2008), 'The dynamics of resting fluctuations in the brain: metastability and its dynamical cortical core', https://doi.org/10.1371/journal.pcbi.1000092"
  - "Gong, [authors not specified in the supplied research report] (2024), 'Title not specified in the supplied research report', https://arxiv.org/abs/2407.02227"
---

# Myelin Conduction-Velocity Scaling and Informational Entropy

## 1. Overview
Myelination affects neural signaling by changing conduction velocity and transmission delays. The established scaling is approximately \(v \propto \sqrt{d}\) for myelinated fibers and \(v \propto d\) for unmyelinated fibers, with an optimal g-ratio near \(0.6\) in the relevant idealized context. Conduction delays can, in turn, shape network timing and oscillatory dynamics.

The proposed direct coupling between a myelin velocity factor and an “informational entropy density” is **[THEORETICAL]**: no validated constitutive law \(f(v,s_{\text{info}})\) is established in the literature. The defensible connection is mediated through network delays, information-rate estimates, and metabolic expenditure.

At \(310\ \mathrm{K}\), the Landauer minimum is approximately \(2.967\times10^{-21}\ \mathrm{J/bit}\). Estimates in the supplied research report put brain dissipation roughly \(10^6\)–\(10^8\) times above this floor per effective bit. This large slack makes a myelin-mediated change in the Landauer-normalized bound currently unmeasurable at whole-brain scale; the normalization may be decorative rather than binding.

## 2. Detailed Explanation
### Established biophysical and thermodynamic components

The Rushton/Hursh scaling distinguishes the approximate diameter dependence of conduction velocity in myelinated and unmyelinated fibers:

- Myelinated fibers: \(v \propto \sqrt{d}\).
- Unmyelinated fibers: \(v \propto d\).
- An optimal g-ratio is approximately \(0.6\) in the cited scaling framework.

Myelin-related conduction delays influence the timing of signals across neural networks and can shape network oscillations. However, velocity is not determined by g-ratio alone: node and internode geometry and their heterogeneity also matter (Ford et al., 2015; Ruthig, 2025).

Landauer’s bound gives the minimum heat associated with erasing one bit at temperature \(T\):

\[
Q_{\min}=k_B T\ln 2.
\]

At \(310\ \mathrm{K}\), this is approximately \(2.967\times10^{-21}\ \mathrm{J/bit}\). The reported brain-throughput range, \(10^{13}\)–\(10^{15}\ \mathrm{bits/s}\), is a proxy-measurement range, not a settled measure of neural information processing. Estimates rely on spike-train entropy or PCI-like proxies whose operational and construct validity remain contested.

### Mediated connection, not a direct law

The proposed causal chain is:

\[
v \longrightarrow \tau_{ij}=\frac{L_{ij}}{v_{ij}}
\longrightarrow \dot I
\longrightarrow \dot E_{\text{ATP}}
\longrightarrow \dot S.
\]

Thus conduction velocity can affect transmission delays; delays may affect network information-rate estimates; and information processing is related to ATP use and entropy production through metabolic activity. This does not establish a direct velocity–entropy-density coupling.

Two important qualifications are:

1. \(s_{\text{info}}\) has no agreed operational definition in neural tissue.
2. The assumption of a linear relationship, \(\dot I\propto v\), with sensitivity \(\alpha\in[0,1]\), is model-dependent rather than an established biological law.

An efficiency-reallocation hypothesis is a viable alternative: myelination may optimize bits per ATP or bits per unit tract volume, with conduction velocity acting as a constraint rather than as the primary objective. Under this view, the relationship is a trade-off, not a direct entropy-density coupling.

## 3. Mathematical Framework
### Scaling and network delays

The approximate diameter scaling is:

\[
v\propto\sqrt{d}\quad\text{(myelinated fibers)},\qquad
v\propto d\quad\text{(unmyelinated fibers)}.
\]

A representative myelinated-fiber expression is:

\[
v(g,d)=K_1\sqrt{d}\,F(g),\qquad g_{\text{opt}}\approx 0.6,
\]

where \(F(g)\) represents the g-ratio dependence in the model. The g-ratio alone does not capture node/internode heterogeneity.

For a pathway of length \(L_{ij}\), the delay is:

\[
\tau_{ij}=\frac{L_{ij}}{v_{ij}}.
\]

A model-dependent information-rate description may be written as:

\[
\dot I\approx H_{\text{spike}} f_{\text{eff}}(v),
\qquad
f_{\text{eff}}(v)=\int_0^\infty C(\tau;v)\,d\tau.
\]

A possible local linearization is:

\[
\frac{\delta\dot I}{\dot I}\approx \alpha\frac{\delta v}{v},
\qquad \alpha\in[0,1].
\]

This linear coupling is an assumption of the model, not a verified constitutive relationship.

### Landauer normalization

The minimum heat per erased bit and the associated entropy-rate bound are:

\[
Q_{\min}=k_B T\ln 2,
\qquad
\dot S\geq k_B\ln 2\cdot\dot I_{\text{erased}},
\qquad
\dot Q=T\dot S.
\]

A Landauer-normalization ratio can be defined as:

\[
\mathcal R
=
\frac{\dot E_{\text{brain}}}{\dot I\,k_B T\ln 2}
=
\frac{\eta_{\text{bit}}}{k_B T\ln 2}.
\]

At \(T=310\ \mathrm{K}\):

\[
Q_{\min}=k_B(310)\ln 2\approx 2.967\times10^{-21}\ \mathrm{J/bit}.
\]

Using the supplied report’s approximate \(20\ \mathrm{W}\) brain power, the rate corresponding to that power at the Landauer floor is:

\[
\frac{20\ \mathrm{J/s}}{2.967\times10^{-21}\ \mathrm{J/bit}}
\approx 6.74\times10^{21}\ \mathrm{bits/s}.
\]

Compared with the proxy throughput estimate of \(10^{13}\)–\(10^{15}\ \mathrm{bits/s}\), this gives an approximate \(10^6\)–\(10^8\) Landauer slack per effective bit. These figures depend on the interpretation and validity of the throughput proxy; they do not show that the brain operates near the bound.

When comparing two estimates, retain their covariance:

\[
\mathrm{Var}(\hat{\mathcal R}_A-\hat{\mathcal R}_B)
=
\mathrm{Var}(\hat{\mathcal R}_A)
+
\mathrm{Var}(\hat{\mathcal R}_B)
-
2\,\mathrm{Cov}(\hat{\mathcal R}_A,\hat{\mathcal R}_B).
\]

## 4. Skeptical Perspectives & Alternative Hypotheses
- **No operational definition:** \(s_{\text{info}}\) has no agreed operational definition in neural tissue. The relevant state space and the meaning of a density in bits per volume are unspecified.
- **No direct constitutive law:** There is no established \(f(v,s_{\text{info}})\) coupling. A direct relationship should be treated as theoretical.
- **Throughput uncertainty:** The \(10^{13}\)–\(10^{15}\ \mathrm{bits/s}\) range is a proxy-measurement range. Spike-train entropy and PCI-like measures are not interchangeable, and their validity as effective information throughput remains contested.
- **Landauer slack:** The estimated \(10^6\)–\(10^8\) gap from the Landauer floor masks any plausible myelin-mediated effect on the bound at whole-brain scale with current measurement approaches.
- **Velocity is not set by g-ratio alone:** Node and internode heterogeneity complicate the single-parameter picture (Ford et al., 2015; Ruthig, 2025).
- **IIT connection remains theoretical:** No established measurement shows that IIT-Φ is bounded by Landauer-normalized dissipation. A Φ–Landauer mapping is theoretical and contested.
- **Alternative optimization target:** Myelination may reallocate efficiency toward bits per ATP and bits per tract volume, making velocity a constraint rather than an objective. In that case, the Landauer normalization is not binding.

The causal-DAG interpretation also assumes stationary metabolism and a quasi-adiabatic approximation, \(\dot S\approx\dot E/T\). Results depending on these assumptions should be identified as model-dependent.

## 5. Verification & Skeptic's Notes
**Status:** The conduction-velocity scaling, \(g_{\text{opt}}\approx0.6\), the role of conduction delays in network oscillations, and the Landauer expression are treated as verified components in the approved summary. The proposed direct velocity–informational-entropy-density coupling and any IIT-Φ–Landauer bound are theoretical.

**Math status:** `MATH_PROVEN` means internal mathematical consistency only; score **4/4**. The one dimension flag on \(Q_{\min}\) was a natural-units tool artifact and was dismissed. The Skeptic score is **6/6**.

**Caveats to carry forward:**

1. \(s_{\text{info}}\) lacks an operational definition in neural tissue.
2. The linear coupling \(\dot I\propto v\), parameterized by \(\alpha\in[0,1]\), is model-dependent.
3. The throughput estimate \(10^{13}\)–\(10^{15}\ \mathrm{bits/s}\) is a proxy range; \(\dot I\) relies on contested spike-train entropy or PCI proxies.
4. The \(10^6\)–\(10^8\) Landauer slack masks any myelin-mediated effect on the bound at whole-brain scale. The Landauer normalization may be decorative rather than binding.
5. The g-ratio alone underdetermines velocity because of node/internode heterogeneity (Ford, 2015; Ruthig, 2025).
6. Efficiency reallocation in bits per ATP and per volume is a viable alternative hypothesis.
7. Causal-DAG assumptions include stationary metabolism and quasi-adiabatic \(\dot S\approx\dot E/T\).
8. `MATH_PROVEN` denotes internal consistency only (4/4); the dismissed dimension flag was a tool artifact.

**Proposed test:** Paired demyelination with spike-entropy estimation, testing \(H_0:\alpha=0\). A positive effect would be evidence relevant to the model-dependent velocity–throughput link; it would not by itself establish a direct \(f(v,s_{\text{info}})\) law or an IIT-Φ–Landauer bound.

## 6. Visual Representation
![Myelin conduction velocity scaling factor interact with the informational](../images/gemini_20261231012837_0.webp)

## 7. Related Concepts
- Rushton/Hursh conduction-velocity scaling
- Myelin g-ratio and node/internode geometry
- Neural transmission delays and network oscillations
- Spike-train entropy and information-throughput proxies
- Landauer’s principle and thermodynamic bounds on information erasure
- ATP expenditure, metabolic efficiency, and entropy production
- Integrated Information Theory (IIT-Φ) and PCI
- Efficiency-reallocation hypotheses for myelinated axons

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** Myelin conduction-velocity scaling factor interact with the informational
**Math Score:** 4/4
**Math Status:** [MATH_PROVEN]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=1; UNDECIDABLE=7; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=0

### Conventions & Validity Audit
The report is an SI-unit biophysics report, not a natural-units cosmology report — appropriately declared (dimensions given in m, s, J, K, bits). No metric signature, M_Pl/m_Pl, or [E]^n convention is needed or claimed. It includes a full `Conventions & Symbol Table` (12 symbols with explicit SI dimensions) and an explicit `Validity Domain & Claim Scope` section with correct `[GENERAL]` vs `[MODEL-DEPENDENT]` tagging. The report is also commendably honest: it explicitly classifies the headline "interaction" claim as [THEORETICAL] with no validated coupling term. No convention conflicts found.

### Equations Extracted
12 equations: (1) $v \approx K_1\sqrt{d}$; (2) $v \approx K_2 d$; (3) $Q_{\min}=k_B T\ln 2$; (4) $v(g,d)=K_1\sqrt{d}\,F(g)$; (5) $\dot I \approx H_{\text{spike}} f_{\text{eff}}(v)$; (6) $f_{\text{eff}}(v)=\int_0^\infty C(\tau;v)\,d\tau$; (7) $\delta\dot I/\dot I \approx \alpha\,\delta v/v$; (8) $\dot S \ge k_B\ln 2 \cdot \dot I_{\text{erased}}$; (9) $\dot Q = T\dot S$; (10) $\mathcal R = \dot E_{\text{brain}}/(\dot I k_B T\ln 2)=\eta_{\text{bit}}/(k_B T\ln 2)$; (11) $\tau_{ij}=L_{ij}/v_{ij}$; (12) $\mathrm{Var}(\hat{\mathcal R}_A-\hat{\mathcal R}_B)$ with full covariance term.

### Dimensional Consistency
- **CONSISTENT (4):** Eq. 1, 2, 4 (velocity scaling: all terms [E]⁻¹ with declared $K_1$ in m^{1/2}·s⁻¹); Eq. 12 (variance contrast with $-2\,\mathrm{Cov}$ retained — verified valid pattern).
- **DIMENSION_FLAG (1):** Eq. 3, $Q_{\min}=k_B T\ln 2$ — flagged only because the tool used natural units where $[k_B]=[T]=[E]^1$, giving [E]². **Dismissed** (see below); in the report's declared SI basis, $k_B$ carries units J·K⁻¹ so $k_B T$ is energy. Manual re-check confirms correctness.
- **UNDECIDABLE (7), manually checked in SI:** Eq. 5 (bits·s⁻¹ × dimensionless ✓); Eq. 6 (Hz·s = dimensionless rate factor ✓); Eq. 7 (both sides dimensionless fractional changes ✓); Eq. 8 (J·K⁻¹·bit⁻¹ × bit·s⁻¹ = J·K⁻¹·s⁻¹ ✓); Eq. 9 (K × J·K⁻¹·s⁻¹ = J·s⁻¹ = W ✓); Eq. 10 (W/(bit·s⁻¹ × J/bit) = dimensionless ✓); Eq. 11 (m / (m·s⁻¹) = s ✓). All seven are dimensionally sound; no inconsistencies.

### Dismissed Dimension Flags
- $Q_{\min}=k_B T\ln 2$: flag is an artefact of the tool's natural-unit default ($k_B$ treated as dimensionless); in the report's explicitly declared SI basis $k_B$ = 1.380649×10⁻²³ J·K⁻¹, so both sides are energy. Dismissed.

### Topological Analysis
The topology classifier produced false-positive detections (generic homotopy/fiber-bundle signatures); the report contains **no actual topological structures** — the only geometric object is a cortical graph with delay edges $\tau_{ij}$, used statistically, not topologically. Verdict: **Not topological**. Point 3 is instead earned via the fully passing dimensional verification (no inconsistent verdicts, all UNDECIDABLEs manually confirmed).

### Numerical Benchmarks
- $Q_{\min}$ at T = 310 K: computed 2.966678×10⁻²¹ J vs claimed 2.967×10⁻²¹ J → **CLAIM_VERIFIED** (relative error 0.011%). In eV: 0.01850 eV/bit ✓.
- Landauer-floor bit rate: 20 W / 2.967×10⁻²¹ J = 6.7415×10²¹ bits/s vs claimed 6.74×10²¹ → **CLAIM_VERIFIED** (rel. error 0.023%).
- Derived $\mathcal R = 6.74\times10^{21}/(10^{13}\text{–}10^{15}) = 6.7\times10^{6}\text{–}6.7\times10^{8}$, consistent with the claimed $10^6$–$10^8$ Landauer slack; and $\eta_{\text{bit}}\sim10^7\text{–}10^8\,k_BT$ per bit is arithmetically consistent with ~10⁴–10⁵ ATP/spike × ~26 $k_BT$/ATP. No benchmark mismatches.

### Assessment
All 12 extracted equations are dimensionally consistent in the report's declared SI basis; the single DIMENSION_FLAG is a dismissed natural-units artefact, and all 7 UNDECIDABLE equations were manually confirmed sound. Both worked numerical claims (Landauer heat and bit rate) verify to <0.03% error, and the report correctly restricts its verified claims to the empirical scaling laws while flagging the entropy-density coupling as theoretical. Mathematical integrity is fully intact under the Global Coherence Rule.
