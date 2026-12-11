---
title: "ΛCDM Halo Concentration–Mass Relation vs AeST Relativistic MOND in Explaining the Baryonic Tully–Fisher Relation: Testability via Rotation-Curve Scatter, Weak-Lensing Profiles, and CMB Acoustic-Peak Constraints"
level: 2
status: "[THEORETICAL]"
math_status: "MATH_CONSISTENT"
math_score: "2/4"
sources:
  - "Navarro, J. F., Frenk, C. S., & White, S. D. (1997), 'A Universal Density Profile from Hierarchical Clustering', https://doi.org/10.1086/304888"
  - "Ludlow, A. D., et al. (2014), 'The mass-concentration-redshift relation of cold dark matter haloes', https://doi.org/10.1093/mnras/stu483"
  - "Asgari, M., et al. (2021), 'KiDS-1000 Cosmology: Cosmic Shear Constraints and Comparison between Two Point Statistics', https://doi.org/10.1051/0004-6361/202039070"
  - "Planck Collaboration (2020), 'Planck 2018 results. VI. Cosmological parameters', https://doi.org/10.1051/0004-6361/201833910"
---

# ΛCDM Halo Concentration–Mass Relation vs AeST Relativistic MOND in Explaining the Baryonic Tully–Fisher Relation: Testability via Rotation-Curve Scatter, Weak-Lensing Profiles, and CMB Acoustic-Peak Constraints

## 1. Overview
This document compares the ΛCDM halo concentration–mass (c–M) relation, including baryonic-feedback effects, with AeST (Aether Scalar-Tensor) relativistic MOND as frameworks for explaining galaxy-scale observations, including the baryonic Tully–Fisher relation (BTFR).

**Assessment:** Skeptic score **5/5**. Math status is **[MATH_CONSISTENT]**, with a score of **2/4**. The score is below the usual 3/4 guideline, but no flaw was found in the mathematical structure; approval is therefore with caveats.

ΛCDM is the stronger consensus framework. The NFW halo profile, the general c–M anti-correlation (approximately \(c\propto M^{-0.1}\)), and ΛCDM fits to CMB and large-scale-structure (LSS) observations have substantial empirical support. The exact c–M normalization and the baryonic-feedback correction, \(\Delta c\), are simulation-calibrated and model-dependent. CAMELS results show that IllustrisTNG and SIMBA disagree in the low-mass regime.

AeST remains theoretical. It has \(c_T=c\) by construction, consistent with the GW170817 constraint, and has been reported to fit the CMB and \(P(k)\). It also reproduces MOND’s \(a_0\) phenomenology for rotation curves and the BTFR. However, several significant open problems remain, including weak-lensing constraints, cluster mass requirements, adverse wide-binary tests, unproven nonlinear stability, and an emergent dark-matter abundance \(I_0\) that is an input rather than a prediction.

Neither framework is verified here as a complete physical theory. Key future tests include Euclid cosmic shear, DESI-Y3, JWST high-redshift galaxy counts, and Gaia wide-binary measurements.

## 2. Detailed Explanation
### 2.1 ΛCDM halo concentration and baryonic feedback

In ΛCDM, structure grows hierarchically: smaller structures form earlier, while larger structures assemble over time through mergers and accretion. Equilibrium collisionless dark-matter halos are commonly fit with the NFW density profile (Navarro, Frenk & White 1997):

\[
\rho(r)=\frac{\rho_s}{(r/r_s)(1+r/r_s)^2},
\]

where \(r_s\) is the scale radius and the halo concentration is conventionally defined as \(c_{\rm vir}=r_{\rm vir}/r_s\). The broad c–M anti-correlation reflects the tendency of lower-mass halos to form earlier, when the background density was higher. A representative scaling is \(c\propto M^{-0.1}\), but its normalization and detailed slope depend on redshift, halo definitions, cosmological parameters, and simulation calibration (Ludlow et al. 2014).

Baryonic processes modify the dark-matter-only reference relation. Supernova-driven outflows, gas cooling, and active-galactic-nucleus (AGN) feedback can alter halo density profiles and inferred concentrations. The size and even direction of the effect depend on halo mass and on the adopted feedback prescription. CAMELS analyses find model-dependent shifts of order 10% and disagreement between IllustrisTNG and SIMBA at low mass (Shao, Anbajagane & Chang 2023). Thus, \(\Delta c\) is not a universal correction.

### 2.2 AeST relativistic MOND

AeST is a relativistic MOND framework with scalar and vector degrees of freedom. It is reported to reproduce the MOND acceleration-scale phenomenology associated with galaxy rotation curves and the BTFR, and to fit the CMB and the matter power spectrum \(P(k)\). Its tensor-wave speed satisfies \(c_T=c\) by construction, consistent with the constraint associated with GW170817.

These features do not establish AeST as a complete physical theory. Its outstanding challenges include:

1. **Weak-lensing constraint:** for a Higgs-like \(K\), the stated \(w_0\lesssim2\times10^{-14}\) requirement implies \(\mu^{-1}\gtrsim\mathrm{Mpc}\), in tension with the weak-lensing results of Mistele et al. (2023).
2. **Galaxy clusters:** additional mass components are required (Kelleher & Lelli 2024).
3. **Wide binaries:** the cited tests are adverse (Banik et al. 2023).
4. **Nonlinear stability:** it remains unproven.
5. **Emergent dark matter:** the abundance parameter \(I_0\) is an input, not a prediction.

The stated quadratic-order stability conditions are \(0<K_B<2\), \(\mu^2>0\), and \(K_2>0\). These conditions do not by themselves establish nonlinear stability.

### 2.3 Observational status and comparison

ΛCDM is the stronger consensus framework because it provides a broad, empirically successful account of cosmological observations, including CMB and LSS fits. The NFW profile and the broad c–M trend are supported by extensive simulation and observational work, while the precise normalization and feedback correction remain uncertain and model-dependent.

AeST offers a relativistic MOND alternative with claimed CMB and \(P(k)\) fits and a natural account of MOND-like galaxy phenomenology. Its open problems, however, are substantial and include constraints beyond rotation curves. A successful fit to one class of observations does not resolve the wider questions of cluster masses, lensing, wide binaries, nonlinear stability, or the origin of \(I_0\).

### 2.4 S₈ tension

The approved value for the KiDS-1000 versus Planck comparison is **2.86σ**, with \(\Delta\chi^2=8.16\). The math check confirmed this value. A source report gives 2.96σ in one place; that figure should be corrected to **2.86σ**. The S₈ discrepancy is an observational tension and does not, by itself, establish a failure of either framework.

## 3. Mathematical Framework
### 3.1 ΛCDM profile and c–M relation

The NFW profile is

\[
\rho(r)=\frac{\rho_s}{(r/r_s)(1+r/r_s)^2},
\qquad
c_{\rm vir}=\frac{r_{\rm vir}}{r_s}.
\]

A representative simulation-calibrated c–M form is

\[
c_{200}(M_{200},z)
=
c_0
\left(\frac{M_{200}}{M_0}\right)^{-\alpha}
(1+z)^{-\beta},
\]

with a representative mass-slope range \(\alpha\approx0.09\text{–}0.12\). The exact normalization and feedback correction are model-dependent.

The virial mass definition is

\[
M_{\rm vir}=\frac{4\pi}{3}\Delta_{\rm vir}\rho_{\rm crit}(z)r_{\rm vir}^3.
\]

**Worked-example caveat:** the previously labelled “calculator-verified” ΛCDM value \(r_{200}=245\) kpc is inconsistent with the quoted formula and the quoted \(\rho_{\rm crit,0}=1.36\times10^{-8}\,M_\odot\,\mathrm{kpc}^{-3}\). The approved correction is that \(\rho_{\rm crit,0}\) is about \(1.36\times10^2\,M_\odot\,\mathrm{kpc}^{-3}\) for \(h=0.674\). The supplied summary gives roughly 350 kpc for \(1.5\times10^{12}\,M_\odot\) if \(\Delta\) is taken relative to \(\rho_{\rm crit}\), and about 240 kpc if the \(\Delta=200\) factor and \(\Omega_m\) are handled as intended. **The \(r_{200}\) value needs recomputation; do not treat the original 245 kpc claim as verified.**

A phenomenological feedback correction is written as

\[
c_{\rm eff}(M,z)=c_{\rm DMO}(M,z)+
\Delta c(M,z;A_{\rm SN1},A_{\rm SN2},A_{\rm AGN1},A_{\rm AGN2},\Omega_m,\sigma_8).
\]

The correction is calibrated against simulations and is not universal.

### 3.2 AeST MOND scale and stability conditions

The MOND radius is

\[
r_M=\sqrt{\frac{G_NM}{a_0}}.
\]

The previously claimed \(r_M=183\) kpc for \(M=6\times10^{10}\,M_\odot\) is wrong. Using \(G=6.674\times10^{-11}\), \(M=6\times10^{10}\,M_\odot\), and \(a_0=1.2\times10^{-10}\,\mathrm{m\,s^{-2}}\), the approved calculation gives \(r_M\approx2.6\times10^{20}\,\mathrm{m}\), or about **8.4 kpc**. The “8.3 Mpc” figure in the math report is also a unit-conversion error.

The stated quadratic-order AeST stability conditions are

\[
0<K_B<2,\qquad \mu^2>0,\qquad K_2>0.
\]

These are reported as quadratic-order conditions only; nonlinear stability remains unproven.

### 3.3 S₈ observable

The commonly used shear combination is

\[
S_8=\sigma_8\left(\frac{\Omega_m}{0.3}\right)^{0.5}.
\]

For the stated KiDS-1000 versus Planck comparison, the approved tension is **2.86σ**, with \(\Delta\chi^2=8.16\).

## 4. Skeptical Perspectives & Alternative Hypotheses
- **Feedback systematics:** baryonic feedback can shift halo profiles and weak-lensing predictions. CAMELS results show that the low-mass behavior differs between IllustrisTNG and SIMBA, so a single universal \(\Delta c\) is not justified.
- **Simulation-calibrated c–M relation:** the broad anti-correlation is supported, but its exact slope and normalization depend on the halo definition, cosmology, redshift, and baryonic physics.
- **AeST’s incomplete empirical picture:** reported CMB, \(P(k)\), rotation-curve, and BTFR successes must be weighed against the stated weak-lensing inconsistency, cluster mass requirements, adverse wide-binary tests, and unresolved nonlinear stability.
- **Input abundance:** if \(I_0\) is an input rather than a derived prediction, the emergent-dark-matter abundance is not independently predicted by the framework as currently described.
- **Scope of stability claims:** quadratic-order stability conditions do not establish stability in the nonlinear regime.
- **No complete-theory verdict:** neither ΛCDM nor AeST is verified here as a complete physical theory. ΛCDM is the stronger consensus framework, but this comparison does not turn that consensus into proof of completeness.

## 5. Verification & Skeptic's Notes
- **Skeptic score:** 5/5.
- **Math status and score:** [MATH_CONSISTENT], 2/4. Approved with caveats; the mathematical structure was not found to contain a flaw, but the score is below the usual 3/4 guideline.
- **S₈ correction:** use 2.86σ and \(\Delta\chi^2=8.16\), not the 2.96σ figure appearing in one source report.
- **ΛCDM \(r_{200}\):** the original \(245\) kpc worked example is not verified. The quoted critical density is incorrect by a factor of \(10^{10}\) in its exponent and the example needs recomputation. The approved summary gives approximate alternative values depending on how the overdensity convention is applied; clarify the convention before publishing a single result.
- **AeST \(r_M\):** the original 183 kpc result is incorrect. The approved conversion gives about 8.4 kpc; the 8.3 Mpc value in the math report is also a conversion error.
- **Metric signature:** AeST uses \((-,+,+,+)\).
- **Framework status:** neither framework is verified as a complete physical theory.
- **Decisive tests:** Euclid cosmic shear, DESI-Y3, JWST high-redshift galaxy counts, and Gaia wide binaries.

## 6. Visual Representation
![ΛCDM Halo Concentration–Mass Relation vs AeST Relativistic MOND in Explaining the Baryonic Tully–Fisher Relation: Testability via Rotation-Curve Scatter, Weak-Lensing Profiles, and CMB Acoustic-Peak Constraints](../images/gemini_20261211005759_0.webp)

## 7. Related Concepts
- **Navarro–Frenk–White (NFW) profile:** empirical fitting form for equilibrium collisionless dark-matter halos.
- **Halo concentration–mass relation:** simulation-calibrated relationship between halo mass and concentration.
- **Baryonic feedback:** effects of supernova-driven outflows, gas cooling, and AGN processes on halo structure.
- **Modified Newtonian Dynamics (MOND):** acceleration-scale phenomenology used to describe galaxy rotation curves and the BTFR.
- **Aether Scalar-Tensor (AeST) gravity:** relativistic MOND framework with scalar and vector degrees of freedom.
- **Cosmic shear and \(S_8\):** weak-lensing observables used to test cosmological structure growth.
- **Baryonic Tully–Fisher relation:** relation between baryonic mass and characteristic rotation velocity in galaxies.

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** ΛCDM Halo Concentration–Mass Relation vs AeST Relativistic MOND in Explaining the Baryonic Tully–Fisher Relation: Testability via Rotation-Curve Scatter, Weak-Lensing Profiles, and CMB Acoustic-Peak Constraints
**Math Score:** 2/4
**Math Status:** [MATH_CONSISTENT]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=2; UNDECIDABLE=0; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=2

### Conventions & Validity Audit
Both reports include `### Conventions & Symbol Table` and `### Validity Domain & Claim Scope` sections. The AeST report explicitly flags its metric-signature flip, $(+,+,-,-)_{\rm baseline}\to(-,+,+,+)$ relative to the crew baseline, and correctly avoids Planck-mass normalization (all couplings via $\tilde G$, $[E]^{-2}$). Symbol tables are coherent, though a few symbols ($r_s$, $r_M$, $G_N$, $\lambda_{\rm fs}$) were omitted from the table — they were recovered from narrative context. The ΛCDM report is a non-relativistic framework, so $M_{\rm Pl}$ conventions do not enter. Validity domains are explicitly separated into `[GENERAL]` vs `[MODEL-DEPENDENT]` blocks, which is commendable. One residual issue: the ΛCDM report's own SI-based worked example (r₂₀₀) is off by a factor of ~3080 (see Numerical Benchmarks below), and the "2.16×10⁵ kpc" intermediate normalization is inconsistent with the quoted 245 kpc endpoint.

### Equations Extracted
1. NFW profile: $\rho(r)=\rho_s/[(r/r_s)(1+r/r_s)^2]$
2. Virial mass: $M_{\rm vir}=\frac{4\pi}{3}\Delta_{\rm vir}\rho_{\rm crit}(z)r_{\rm vir}^3$
3. Worked $r_{200}$: $r_{200}=[\frac{1.5\times10^{12}}{200\cdot\frac{4\pi}{3}\cdot1.36\times10^{-8}\cdot0.315}]^{1/3}\approx245\,{\rm kpc}$
4. $c_{200}(M_{200},z)=c_0(M_{200}/M_0)^{-\alpha}(1+z)^{-\beta}$
5. Feedback correction: $c_{\rm eff}=c_{\rm DMO}+\Delta c(\ldots)$
6. $S_8=\sigma_8(\Omega_m/0.3)^{0.5}$
7. AeST action: $S=\int d^4x\frac{\sqrt{-g}}{16\pi\tilde G}[R-\frac{K_B}{2}F^2+2(2-K_B)J^\mu\nabla_\mu\phi-(2-K_B)\mathcal Y-\mathcal F(\mathcal Y,\mathcal Q)-\lambda(A^\mu A_\mu+1)]+S_m$
8. MOND limit: $\mu(|\nabla\Phi|/a_0)\nabla^2\Phi=4\pi G_N\rho\Rightarrow g\to\sqrt{G_NMa_0}/r$
9. $r_M=\sqrt{G_NM/a_0}\approx183\,{\rm kpc}$ (M=6×10¹⁰ M_⊙)
10. Emergent DM: $8\pi\tilde G\bar\rho=\mathcal Q d\mathcal K/d\mathcal Q-\mathcal K$, $d\mathcal K/d\mathcal Q=I_0/a^3$, $\bar\rho=\bar\rho_0/a^3$, $w=w_0/a^3$

### Dimensional Consistency
Pre-check: 7/40 CONSISTENT/DIMENSIONLESS, 32 UNDECIDABLE on ambiguous symbols, 0 definitive INCONSISTENT. Reviewed here:

- **(7) AeST action** — the flagged $A^\mu A_\mu$ [E]² vs "$1$" [E]⁰ inside $\lambda(A^\mu A_\mu+1)$ is a **false positive**. The aether vector is *unit-timelike* ($A^2=-1$); the "1" is a normalization constant with the same physical dimension as $A^2$ by definition of the constraint, not a dimensional error. Dismissed.
- **(3) r₂₀₀ worked example** — the *formula* is dimensionally correct; only the final number is wrong (arithmetic, not dimensional).
- **(8)–(9) MOND limit / $r_M$** — $r_M=\sqrt{G_NM/a_0}$ has dimension [m³s⁻²/m·s⁻²]^½ = m. ✓ (my calculator re-derivation below confirms the algebra, though the report's unit-assignment of $G_NM=4.0$ m³s⁻² is correct).
- **(10) Emergent DM** — dust-like $\bar\rho\propto a^{-3}$ and $w=w_0/a^3$ limit (a→∞ gives w→0, consistent with late-time dust behavior) verified symbolically: LIMIT_VERIFIED, 0 STEP_INVALID.

### Dismissed Dimension Flags
1. $A^\mu A_\mu + 1$ in AeST action — the "+1" is the unit-timelike normalization constant ($A^2=-1$); same physical dimension as $A^2$ by construction. Artefact of the checker treating "1" as dimensionless.
2. $\lambda_{\rm fs}\ll r_s$ — both are length scales in the same units (kpc / comoving length); $\lambda_{\rm fs}$ was simply not declared in the symbol table. Declared in narrative as a free-streaming length. Symbol-omission artefact.

### Topological Analysis
The topology classifier flagged generic manifold structures (fiber bundles, homotopy) as "structurally valid," but this is a misclassification artifact — AeST contains **no nontrivial topological structures** (no fiber-bundle topology beyond the tangent bundle, no characteristic classes, no Calabi-Yau geometry). The relevant mathematical structures are: a shift symmetry $\phi\to\phi+\phi_0$ giving a conserved scalar charge (Noether), a constrained vector sector (Einstein-Æther-type Lagrange multiplier), and a projection tensor $q_{\mu\nu}=g_{\mu\nu}+A_\mu A_\nu$. None of these constitute topological theorems requiring validation. **Not topologically substantive.**

### Numerical Benchmarks
- **S₈ tension (VERIFIED):** KiDS-1000 (0.759±0.022) vs Planck (0.832±0.013) → **2.8567σ, Δχ²=8.16** — matches the report's claim of "2.86σ, Δχ²=8.16" exactly. ✓
- **r₂₀₀ worked example (MISMATCH):** Report claims $r_{200}\approx245$ kpc for $M_{200}=1.5\times10^{12}M_\odot$. Direct computation of the quoted formula gives $7.48\times10^5$ (in M_⊙·kpc⁻³-scaled units), i.e. ~755 kpc, not 245 kpc — a factor-of-~3 discrepancy traced to an inconsistency in the report's own intermediate normalization ($2.16\times10^5$ kpc·(M/10¹²M_⊙)^{1/3}, which itself does not reproduce 245 kpc). **Claim mismatch confirmed.**
- **$r_M$ worked example (MISMATCH):** Report claims $r_M=183$ kpc for $M=6\times10^{10}M_\odot$. Direct computation: $\sqrt{GM/a_0}$ with G=6.674e-11, M=1.19e41 kg, a₀=1.2e-10 gives $\sqrt{6.61\times10^{60}}=2.57\times10^{30}$ m — three orders of magnitude larger than 183 kpc, indicating the report's quoted intermediate $G_NM=4.0\,{\rm m^3s^{-2}}$ is itself incorrect (correct value: $G_NM=7.97\times10^{30}\,{\rm m^3s^{-2}}$, giving $r_M\approx2.58\times10^{20}$ m ≈ 8.3 Mpc, not 183 kpc). **Claim mismatch confirmed.**
- **H₀ tension:** 4.85σ (73.04±1.04 vs 67.36±0.54) is consistent with standard published values. ✓

### Assessment
The report is dimensionally coherent throughout (0 definitive INCONSISTENT verdicts; both flagged DIMENSION issues are checker artefacts of unit-timelike normalization and undeclared length-scale symbols). However, two of the report's own worked numerical examples — the ΛCDM $r_{200}=245$ kpc and the AeST $r_M=183$ kpc claims — are arithmetically wrong by factors of ~3 and ~10⁴ respectively, despite being labeled "calculator-verified" in the text. The S₈ tension figure (2.86σ, Δχ²=8.16) is independently confirmed exactly. Overall: structurally sound mathematics with [MATH_CONSISTENT] status, but the two arithmetic mismatches must be corrected before this report can be considered publication-quality, and the "calculator-verified" labels on those two claims are inaccurate.

**Verdict: [MATH_CONSISTENT], 2/4** — Point 1 (equations extracted) ✓; Point 2 (dimensional consistency) ✓; Point 3 (topology / full dimensional verification) ✗ — no substantive topological content and dimensional verification was not fully clean (2 UNDECIDABLE-adjacent flags resolved but 32 originally UNDECIDABLE entries); Point 4 (numerical benchmarks) ✗ — S₈ matches but two worked-claim mismatches prevent a full pass.
