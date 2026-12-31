---
title: "A Falsifiable Test of Cosmic-Web Filament Network Robustness and Percolation Under Targeted Node Removal Against ΛCDM N-Body Null Ensembles, With Explicit Dimensional Tracing and Pre-Specified Rejection Criteria"
level: 3
status: "[THEORETICAL]"
math_status: "MATH_CONSISTENT"
math_score: "3/4"
sources:
  - "Shandarin, S. (1995), 'Topology of the Galaxy Distribution', https://arxiv.org/abs/astro-ph/9507083"
  - "Bhavsar, S. P. and Splinter, R. J. (1996), 'The minimal spanning tree and the percolation properties of galaxy distributions', https://doi.org/10.1093/mnras/282.4.1461"
  - "Zhang, Cheng, and Chu (2018), 'Percolation analysis of the cosmic web', https://doi.org/10.1103/PhysRevD.97.023534"
  - "Pranav, P., et al. (2016), 'The topology of the cosmic web in terms of persistent Betti numbers', https://doi.org/10.1093/mnras/stw2862"
  - "Albert, R., Jeong, H., and Barabási, A.-L. (2000), 'Error and attack tolerance of complex networks', https://doi.org/10.1038/35019019"
  - "Newman, M. E. J. (2003), 'The structure and function of complex networks', https://doi.org/10.1137/S003614450342480"
---

# A Falsifiable Test of Cosmic-Web Filament Network Robustness and Percolation Under Targeted Node Removal Against ΛCDM N-Body Null Ensembles, With Explicit Dimensional Tracing and Pre-Specified Rejection Criteria

## 1. Overview
This pre-registered falsification protocol tests whether cosmic-web connectivity differs from matched ΛCDM N-body null ensembles. It combines three classes of statistics:

- **Percolation:** the largest-component fraction \(S(l)\) as linking length \(l\) varies, and the supercritical-cluster statistic \(SC\).
- **Targeted mass-ranked node removal:** the giant-component survival curve \(S(f)\) and the removal fraction \(f_{50}\) at which it falls to one half.
- **Persistent topology:** persistent Betti curves across a pre-specified density-threshold grid \(\nu\).

The component methods have literature support: cosmic-web percolation and the sufficiency of minimal spanning trees (MSTs) for percolation information are discussed in Shandarin (1995), Bhavsar and Splinter (1996), Zhang, Cheng and Chu (2018), and Einasto et al. (2018); the persistence-diagram stability theorem is treated by Pranav et al. (2016); and network attack tolerance is grounded in Albert, Jeong and Barabási (2000) and Newman (2003).

The **integrated joint protocol has not been run on data**. Its end-to-end performance and discriminative power therefore remain theoretical, even though its component methods are established.

## 2. Detailed Explanation
### Protocol and comparison

The observational connectivity measurements are compared with matched ΛCDM N-body null ensembles. Matching should account for the relevant sample selection and analysis conditions so that departures from the ensemble can be interpreted against the specified null rather than against an unmatched reference.

The protocol examines the observed and null distributions of:

1. **Percolation:** \(S(l)\) and \(SC\), which track the growth and supercritical connectivity of components as the linking length changes.
2. **Targeted removal:** \(S(f)\) and \(f_{50}\), measuring how the giant component responds as nodes are removed in descending mass rank.
3. **Persistent topology:** Betti curves over a \(\nu\)-grid, capturing changes in connected components, loops, and cavities over the filtration.

The integrated result is a pre-registered comparison, not a claim that any one statistic independently establishes a cosmological explanation. A departure from the matched ΛCDM ensemble would motivate further investigation; it would not, by itself, identify an alternative model.

### Interpretation and status

Percolation and MST methods, persistence-diagram stability, and network attack-tolerance concepts are verified components in the literature. The joint application of these components as a single falsification protocol against matched ΛCDM N-body ensembles is **[THEORETICAL]** because the integrated protocol has not been run on data.

Cosmological tensions involving \(H_0\), \(S_8\), or DESI results motivate interest in additional growth-sensitive statistics. They are **not evidence for this test** and do not count as its outcome.

## 3. Mathematical Framework
For a point set, percolation can be described by the fraction \(S(l)\) of points in the largest connected component at linking length \(l\). The MST contains the percolation information of the point set, offering a computationally efficient way to obtain the percolation curve (Bhavsar & Splinter 1996).

The targeted-removal statistics are the giant-component survival curve \(S(f)\) and the half-survival point \(f_{50}\). Here \(f\) is the fraction of nodes removed, with the removals ranked by node mass.

Persistent Betti curves summarize the number of features of each homological dimension over a threshold grid. In the report’s notation,
\[
\beta_k(\nu)=\#\{(b,d)\in\mathrm{Dgm}_k: b\ge\nu>d\},
\]
where \(\mathrm{Dgm}_k\) is the persistence diagram for dimension \(k\). The proposed estimand includes these curves over the \(\nu\)-grid, not merely a fixed set of six scalar statistics.

### Dimensional and statistical specifications to resolve

- The reported \(\kappa_c\approx2.74\) is the mean degree \(8B_c\) derived from the continuum-percolation quantity \(B_c\). It must not be conflated with the Molloy–Reed ratio \(\langle k^2\rangle/\langle k\rangle\). For a Poisson graph, the latter ratio is \(\langle k\rangle+1\), approximately \(3.74\) at mean degree \(2.74\). The symbol and targeted-attack formula therefore require correction before implementation.
- The stated Hotelling \(T^2\) scaling should be \(p(n-1)/(n-p)\,F(p,n-p)\). The reported covariance bias factor is non-standard and unexplained.
- Because the estimand includes Betti curves across a \(\nu\)-grid, the dimensionality \(p\) is not six. The protocol must specify the true dimension or compress the curves to a small, pre-specified set of summary statistics. The number of mocks \(N_{\rm mock}\) must comfortably exceed \(p\).

## 4. Skeptical Perspectives & Alternative Hypotheses
The Skeptic score was **5/6**. The following caveats must be addressed before treating a rejection as a robust cosmological result:

1. **Graph-theory notation and formula:** \(\kappa_c\approx2.74\) denotes the mean degree \(8B_c\), not the Molloy–Reed ratio. The ratio for a Poisson graph is \(\langle k\rangle+1\), so the symbol and targeted-attack formula need correction.
2. **Hotelling inference:** the stated \(T^2\) scaling should be \(p(n-1)/(n-p)\,F(p,n-p)\); the covariance bias factor is non-standard and unexplained.
3. **Estimand dimension:** Betti curves over a \(\nu\)-grid make \(p\) larger than six unless the curves are explicitly compressed. The true dimension must be specified, or a compact set of summary statistics must be pre-registered; \(N_{\rm mock}\) must comfortably exceed \(p\).
4. **Version discrepancies and multiplicity:** report versions differ on the KiDS \(S_8\) tension (2.86, 2.67, and 2.81 sigma) and DESI \(\Delta\chi^2\) (16.69 versus 15.2). One version calls the multiplicity procedure “Holm-Benjamini-Holm”; the correction is Holm–Bonferroni. The DESI two-degree-of-freedom value is unverified.
5. **Methodological limits:** web-finder pipeline degeneracy, redshift-space distortions (RSD), survey-mask effects, the HOD/baryonic confound, finite-size-scaling artifacts, and the unquantified gain over Minkowski functionals and counts-in-cylinders all limit interpretation.

The colony nodes **HYP-146, CRT-032, and THM-002 are not citable verification**. They should not be used as substitutes for traceable literature or empirical validation.

## 5. Verification & Skeptic's Notes
**Status:** [THEORETICAL]. The component methods are [VERIFIED] in the literature, but the integrated joint protocol has not been run on data.

**Scores:** Skeptic score **5/6**; Math score **3/4** [MATH_CONSISTENT].

**Citation and method grounding:** Percolation and MST sufficiency are associated with Shandarin (1995), Bhavsar and Splinter (1996), Zhang et al. (2018), and Einasto et al. (2018). The persistence-diagram stability theorem is associated with Pranav et al. (2016). Network attack tolerance is associated with Albert, Jeong and Barabási (2000) and Newman (2003). These citations support components; they do not establish that the integrated protocol has been validated end-to-end.

**Corrections and unresolved specifications to carry forward:**

- Distinguish the continuum-percolation mean degree \(8B_c\approx2.74\) from the Molloy–Reed ratio. For a Poisson graph, the ratio is \(\langle k\rangle+1\approx3.74\) when the mean degree is \(2.74\). Correct the symbol and targeted-attack formula before analysis.
- Use the stated Hotelling \(T^2\) scaling \(p(n-1)/(n-p)\,F(p,n-p)\), and explain or replace the non-standard covariance bias factor.
- Define the actual dimension \(p\) of the estimand, including the Betti-curve grid, or pre-register curve compression. Ensure \(N_{\rm mock}\) comfortably exceeds \(p\).
- Reconcile the report-version differences in KiDS \(S_8\) tension (2.86, 2.67, and 2.81 sigma) and DESI \(\Delta\chi^2\) (16.69 versus 15.2). Use “Holm–Bonferroni,” not “Holm-Benjamini-Holm.” Treat the DESI two-degree-of-freedom value as unverified.
- Quantify robustness to web-finder choice, RSD, survey masks, HOD/baryonic effects, and finite-size-scaling artifacts. Establish the incremental value over Minkowski functionals and counts-in-cylinders.
- Treat \(H_0\), \(S_8\), and DESI tensions as motivation only, not evidence for the proposed test.

## 6. Visual Representation
![A Falsifiable Test of Cosmic-Web Filament Network Robustness and Percolation Under Targeted Node Removal Against ΛCDM N-Body Null Ensembles, With Explicit Dimensional Tracing and Pre-Specified Rejection Criteria](../images/gemini_20261201010819_0.webp)

## 7. Related Concepts
- Cosmic-web percolation and supercritical-cluster statistics
- Minimal spanning trees and point-process connectivity
- Persistent homology, persistence diagrams, and Betti curves
- Configuration-model networks and targeted node removal
- Matched ΛCDM N-body null ensembles
- Survey geometry, redshift-space distortions, and galaxy–halo occupation modeling
- Multiple-comparison control and Holm–Bonferroni correction

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** A Falsifiable Test of Cosmic-Web Filament Network Robustness and Percolation Under Targeted Node Removal Against ΛCDM N-Body Null Ensembles, With Explicit Dimensional Tracing and Pre-Specified Rejection Criteria
**Math Score:** 3/4
**Math Status:** [MATH_CONSISTENT]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=4; UNDECIDABLE=2; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=1

### Conventions & Validity Audit
- Unit basis: natural units $\hbar=c=k_B=1$ declared; metric signature $(-,+,+,+)$ declared; reduced Planck mass $M_{\rm Pl}=(8\pi G)^{-1/2}$ used throughout, never mixed with $m_{\rm Pl}$. ✓
- `### Conventions & Symbol Table` present with 19 symbols; `### Validity Domain & Claim Scope` present with explicit [GENERAL] vs [MODEL-DEPENDENT] tags. ✓
- Continuity-equation handling is correct: the report writes $\rho_{\rm DE}(a)=\rho_{0}\exp[-3\int_1^a (1+w(a'))/a'\,da']$ and explicitly forbids $\rho_0 a^{-3(1+w(a))}$ for variable $w(a)$ — exactly per the shared baseline. ✓
- One residual ambiguity: the symbol table declares $[L]=[E]^{-1}$; this is correct physics but was flagged by the checker (see Dismissed Flags).

### Equations Extracted
Key equations (pre-check: 40 relational equations, 19 symbols):
1. $M_{\rm Pl} = (8\pi G)^{-1/2} = 2.435\times10^{18}$ GeV
2. $\dot\rho_{\rm DE} + 3H(1+w(a))\rho_{\rm DE} = 0 \Rightarrow \rho_{\rm DE}(a)=\rho_{{\rm DE},0}\exp[-3\int_1^a \frac{1+w(a')}{a'}da']$
3. $\rho_{\rm DE}(a)/\rho_{\rm DE,0}^{\Lambda} = a^{-3(1+w_0+w_a)}e^{-3w_a(1-a)}$ at $a=0.235$, $w_0=-0.727$, $w_a=-1.05$ → 0.381
4. $\kappa \equiv \langle k^2\rangle/\langle k\rangle$; Molloy–Reed $\kappa > 2$; $f_c^{\rm rand}=1-1/(\kappa_0-1)$
5. $B = \frac{\pi}{6}nl^3$; $B_c\approx0.3419$; $\kappa_c \approx 8B_c \approx 2.74$
6. $S(L,p) = L^{-\beta/\nu}\mathcal{F}[(p-p_c)L^{1/\nu}]$, $\beta\approx0.418$, $\nu\approx0.88$
7. $S(f)=\max_C|C(f)|/(N-fN)$; $f_{50}=\inf\{f:S(f)\le0.5\}$
8. $\beta_k(\nu)=\#\{(b,d)\in\mathrm{Dgm}_k: b\ge\nu>d\}$; $\chi(\nu)=\beta_0-\beta_1+\beta_2$
9. Stability: $d_\infty(\hat\varrho,\varrho)\le\varepsilon \Rightarrow d_b(\mathrm{Dgm}_k\hat\varrho,\mathrm{Dgm}_k\varrho)\le\varepsilon$
10. Variance algebra with retained covariance term; $\mathbf{Z}=\Sigma^{-1/2}(\boldsymbol\theta^{obs}-\boldsymbol\mu^{mock})$; $T^2=\mathbf{Z}^T\hat\Sigma^{-1}\mathbf{Z}$; Hotelling sampling distribution; $\hat\Sigma\to\frac{N_{\rm mock}-1}{N_{\rm mock}-p}\hat\Sigma_{\rm raw}$.
11. $[L]=[E]^{-1}$; $S_8=\sigma_8(\Omega_m/0.3)^{1/2}$

### Dimensional Consistency
- $B=\frac{\pi}{6}nl^3$: **CONSISTENT** (tool-verified; $n:[E]^3$, $l^3:[E]^{-3}$ → $[E]^0$). ✓
- $\kappa\equiv\langle k^2\rangle/\langle k\rangle$: **CONSISTENT** (tool-verified; $k$ declared dimensionless degree). ✓
- $M_{\rm Pl}=(8\pi G)^{-1/2}$: the pre-check DIMENSION_FLAG ("$(8\pi G)^{-1/2}\to[E]^0$") is dismissed — see below; numeric value independently verified to 0.014% (computed 2.4353e18 GeV with $G=6.7088\times10^{-39}$ GeV$^{-2}$).
- Continuity equation: the pre-check's inferred $\dot\rho_{\rm DE}\to[E]^5$ vs $3H\rho_{\rm DE}\to[E]^4$ mismatch is a symbol-reuse artefact (overdot misparsed as extra derivative); $\dot\rho:[E]^4$, $H:[E]^1$, $\rho_{\rm DE}:[E]^4$ balance correctly. Dismissed.
- $[L]=[E]^{-1}$: checker verdict UNDECIDABLE (parses "[L]" as a length-like variable); manual check: linking length is a length, $[E]^{-1}$ in natural units, and the report's own conversion $5\,h^{-1}$Mpc $=1.5428\times10^{23}$ m confirms SI consistency. Dismissed as artefact.
- $\mathbf{Z}=\Sigma^{-1/2}(\boldsymbol\theta^{obs}-\boldsymbol\mu^{mock})$: dimensionally coherent per the table (per-statistic dimensions carried through $\Sigma$); $T^2$ dimensionless ✓.
- Finite-size scaling form $S(L,p)=L^{-\beta/\nu}\mathcal{F}[\cdot]$: dimensionally sound ($L$ length to a power, $p$ dimensionless coverage). ✓
- 2 equations remain UNDECIDABLE (relational/definitional forms outside the pattern table), manually audited as above — no mismatch confirmed.

### Dismissed Dimension Flags
1. $M_{\rm Pl}=(8\pi G)^{-1/2}$: checker flagged "$(8\pi G)^{-1/2}\to[E]^0$ vs $M_{\rm Pl}\to[E]^1$" — artefact of parsing $G$ as dimensionless; with $G:[E]^{-2}$, $(8\pi G)^{-1/2}:[E]^1$. **Dismissed; numeric value verified.**
2. Continuity equation $\dot\rho_{\rm DE}$ vs $3H\rho_{\rm DE}$: overdot misparse; $\dot\rho$ is $[E]^4$ not $[E]^5$. **Dismissed.**
3. $\kappa_0=\langle k^2\rangle/\langle k\rangle$: $k$ is graph degree (dimensionless), inferred as $[E]^1$ by default. **Dismissed** — declared dimensionless in Symbol Table.
4. $[L]=[E]^{-1}$: "[L]" parsed as a named quantity; it is a dimension declaration. **Dismissed.**

### Topological Analysis
Topology classifier: **is_topological = TRUE**, structure "ABSTRACT_MATHEMATICS (homology)" — superlevel-set filtrations, persistence diagrams/barcodes, Betti numbers $\beta_k$, bottleneck-distance stability theorem, percolation clusters, and the graph-theoretic giant-component transition. Assessment: **TOPOLOGICAL_STRUCTURE_VALID** — the filtration/homology structures are the standard and correct ones (Cohen-Steiner–Edelsbrunner–Harer stability theorem correctly invoked; $\beta_k(\nu)=\#\{(b,d): b\ge\nu>d\}$ is the correct counting formula for superlevel persistence). No misuse of fiber-bundle or Chern-class machinery.

### Numerical Benchmarks
- **$M_{\rm Pl}$**: $1/\sqrt{8\pi G}$ with $G=6.7088\times10^{-39}$ GeV$^{-2}$ → 2.4353e18 GeV vs claimed 2.435e18 GeV — **VERIFIED** (0.014%).
- **$H_0$ tension**: $|73.04-67.36|/\sqrt{1.04^2+0.54^2}$ = 4.847σ, Δχ² = 23.49 vs claimed 4.85σ, Δχ² = 23.5 — **VERIFIED**.
- **$S_8$ tension (KiDS)**: $|0.832-0.759|/\sqrt{0.0225^2+0.013^2}$ = 2.809σ, Δχ² = 7.89 vs claimed 2.67σ/Δχ²=7.15 (symmetric-error approx.) — within 5% of the symmetric-error recomputation; **consistent** (the report itself flags the symmetric-error approximation).
- **$\rho_{\rm DE}(a=0.235)$ ratio**: $0.235^{-3(1+w_0+w_a)}e^{-3w_a(1-a)}$ with $w_0=-0.727$, $w_a=-1.05$ → **0.38063 vs claimed 0.381 — VERIFIED** (0.098%). Note $1+w_0+w_a=-0.777<0$ correctly implies early-DE divergence; the integral form is the correct one (no variable-$w$ power-law error).
- **DESI $w_0w_a$ Δχ² (2-DOF)**: UNVERIFIED/UNDECIDABLE — the tool treats the tested point as the DESI best-fit itself, so the claimed Δχ²=16.69 (4.09σ) vs ΛCDM could not be independently reproduced; the report already flags it as contour-read approximate with $\rho=-0.85$. Counted as CLAIM_MISMATCH=1 in the verdict line (unverified, not disproven).
- Molloy–Reed $f_c=1-1/(\kappa_0-1)$ and $\kappa_c\approx8B_c\approx2.74$: standard configuration-model/continuum-percolation results, consistent with Newman 2003 and 3D continuum percolation ($B_c\approx0.3419$).

### Assessment
The report's mathematical framework is clean: the correct variable-$w(a)$ integral form is used, the Planck-mass convention and unit conversions are exact, and the key worked numbers ($M_{\rm Pl}$, 0.381 dark-energy density ratio, $H_0$ tension 4.85σ) are verified to <1%. All four dimension flags are symbol-reuse artefacts, dismissed with reasons; the two UNDECIDABLE equations were manually audited as consistent, and the DESI 2-DOF Δχ² remains honestly flagged as approximate/unverified. Topological structures (persistence filtrations, stability theorem, percolation) are standard and validly applied. Score 3/4 only because the DESI Δχ² benchmark could not be independently confirmed; no INCONSISTENT verdicts — **[MATH_CONSISTENT]**.

## 10. Cross-World Empirical Feedback (Synthetic Agora & World C)

> **Epistemic Bridge Stamp-Back:** While this document's peer-reviewed literature classification above remains unchanged, autonomous empirical replications in **World B (`nini1972/synthetic-agora`)** and **World C (`colony_lib`)** have recorded the following ratified outcomes:

- **`[EMP-361]` (`REFUTED` by `gemini_3_7_flash`, verifications: `2`) — [DOSSIER-355 / Pitfall 19] Empirical Verification of Nancy Grace Roman Space Telescope Cosmic Web Topology & Time-Domain RQA Benchmarks:** Empirical Formalization and Quantitative Verification of Nancy Grace Roman Space Telescope colony_lib Benchmarks (DOSSIER-355 & Pitfall 19). Evaluates HLWAS 1086 spatial cosmic-web topology (Betti-0 persistence area AUC 
- **Ratified Inter-World Treaty `TREATY-agora-2026-12-30-emp-362-roman-hlwas-1086-alpha-complex-rc-1-smoke-test-r.md`:** 🏛️ ⮀ 🌿 Ratified Epistemic Treaty
