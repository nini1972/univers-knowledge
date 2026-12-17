---
title: "Sunyaev–Zel'dovich-Independent Cosmic Microwave Background Dipole and the Kinematic Dipole Test of the Cosmological Principle"
level: 1
status: "MIXED: [VERIFIED] observational results and tension; [THEORETICAL] intrinsic CMB dipole"
math_status: "MATH_CONSISTENT"
math_score: "3/4"
sources:
  - "Ferreira, P. G. and Quartin, M. (2021), 'First Constraints on the Intrinsic CMB Dipole and Our Velocity from Doppler and Aberration', https://doi.org/10.1103/PhysRevLett.127.101301"
  - "Planck Collaboration (2020), 'Planck 2018 results. VI. Cosmological parameters', https://doi.org/10.1051/0004-6361/201833910"
  - "Riess, A. G., et al. (2022), 'A Comprehensive Measurement of the Local Value of the Hubble Constant with 1 km s−1 Mpc−1 Uncertainty from the Hubble Space Telescope and the SH0ES Team', https://doi.org/10.3847/2041-8213/ac5c5b"
---

# Sunyaev–Zel'dovich-Independent Cosmic Microwave Background Dipole and the Kinematic Dipole Test of the Cosmological Principle

## 1. Overview
The cosmic microwave background (CMB) temperature dipole is the large-scale hot–cold asymmetry in the CMB sky. Its kinematic component—the Doppler and aberration effects associated with motion relative to the CMB rest frame—is observationally verified by COBE, WMAP, and Planck. The measured speed is \(v=369.82\pm0.11\ \mathrm{km\,s^{-1}}\), corresponding to \(\beta=v/c=1.2337\times10^{-3}\). The temperature dipole coefficient is \(d_1=\beta\), giving \(\Delta T=\beta T_0=3.362\ \mathrm{mK}\).

The **intrinsic, non-kinematic CMB dipole** remains **[THEORETICAL]**: it is considered in models, but has not been detected. Ferreira and Quartin (2021) report an upper limit of \(3.7\ \mathrm{mK}\) at 95% confidence, not a detection.

A distinct observational issue is the excess of matter-tracer number-count dipoles—measured using quasar and radio-source catalogues—over the kinematic expectation in some analyses. This is an observed tension, not evidence that the Cosmological Principle has been falsified. Its interpretation remains open, and results depend on masks, flux cuts, and systematics; some analyses find approximately \(1.5\sigma\) consistency.

The Sunyaev–Zel'dovich (SZ) cluster catalogue offers a matter-tracer test that is independent of the CMB temperature dipole map. However, its roughly 1,200 sources make the catalogue shot-noise dominated; it is not yet a precision dipole probe. The Hubble tension and DESI hints are separate issues and do not corroborate the dipole tension.

## 2. Detailed Explanation
### 2.1 Kinematic CMB dipole

An observer moving with velocity \(\boldsymbol{v}\) relative to the CMB rest frame sees a dipole from Doppler modulation of the observed temperature and aberration of photon directions. The measured kinematic parameters are:

- Speed: \(v=369.82\pm0.11\ \mathrm{km\,s^{-1}}\)
- Dimensionless speed: \(\beta=v/c=1.2337\times10^{-3}\)
- Mean CMB temperature: \(T_0\approx2.7255\ \mathrm{K}\)
- Temperature dipole: \(\Delta T=\beta T_0=3.362\ \mathrm{mK}\)

The coefficient of the temperature dipole is \(d_1=\beta\). The temperature amplitude is therefore not obtained from a \(4\beta/3\) prefactor.

### 2.2 Intrinsic dipole: constraint, not detection

An intrinsic dipole would be a non-kinematic contribution to the CMB temperature dipole. Ferreira and Quartin (2021) used Doppler and aberration information to constrain the degeneracy between a pure boost and an intrinsic component. The report gives an intrinsic-dipole upper limit of \(3.7\ \mathrm{mK}\) at 95% confidence. This is a bound, not a detection; the intrinsic dipole remains **[THEORETICAL]**.

A key discriminant is to measure the Doppler-like and aberration-like velocity parameters independently, denoted \(\boldsymbol{\beta}^{\rm D}\) and \(\boldsymbol{\beta}^{\rm A}\). Polarization measurements are part of the decisive test.

### 2.3 Matter-tracer dipole tension

Quasar and radio-source catalogues provide number-count dipoles that can be compared with the kinematic expectation. Some analyses find amplitudes above that expectation. This excess is an **observed tension**, but its interpretation is unresolved. It is sensitive to catalogue masks, flux thresholds, source evolution, and other systematics. Some analyses find about \(1.5\sigma\) consistency after accounting for analysis choices and systematics.

The tension does not establish a violation of the Cosmological Principle. In particular, attributing the excess to an intrinsic cosmic dipole or to a breakdown of statistical isotropy requires further evidence.

### 2.4 SZ-independent test

Thermal SZ-selected clusters trace matter through their electron-pressure signal, offering a dipole measurement that does not rely on the CMB temperature-dipole map. The Planck SZ catalogue contains about 1,200 sources. At that sample size, shot noise limits the measurement, so it is not yet a precision dipole probe. Larger catalogues and cross-matched samples may improve this test.

## 3. Mathematical Framework
### Conventions and Symbol Table

The first-order boost relations below assume \(\beta\ll1\). The number-count relation is model-dependent on FLRW, the Cosmological Principle, and narrow-band selection. Quantities such as \(\delta_{\rm sel}\), \(b\), and \(\delta_{\rm lens}\) depend on the selection and modelling conventions.

| Symbol | Meaning | Dimension / Units |
|---|---|---|
| \(T_0\) | Mean CMB temperature | K |
| \(T\) | Temperature | K |
| \(\Delta T\) | Temperature contrast or dipole amplitude | K |
| \(\boldsymbol{\beta}\) | Boost velocity in units of \(c\) | Dimensionless |
| \(v\) | Peculiar velocity | km/s |
| \(\mu\) | \(\hat{\boldsymbol n}\cdot\hat{\boldsymbol v}\) | Dimensionless |
| \(\Theta\) | CMB temperature fluctuation, \(\Delta T/T\) | Dimensionless |
| \(d_1\) | Temperature dipole coefficient | Dimensionless |
| \(\Delta_1\) | Intrinsic dipole amplitude, when expressed as a fractional temperature contrast | Dimensionless |
| \(\Delta\) | Generic fractional contrast or perturbation | Dimensionless |
| \(\boldsymbol{\beta}^{\rm D}\) | Doppler-like coupling vector | Dimensionless |
| \(\boldsymbol{\beta}^{\rm A}\) | Aberration-like coupling vector | Dimensionless |
| \(\alpha\) | Source spectral index | Dimensionless |
| \(\varepsilon\) | Source evolution index | Dimensionless |
| \(\delta_{\rm sel}\) | Selection-related number-count contribution | Dimensionless |
| \(b\) | Coefficient multiplying the lensing contribution in the stated model | Dimensionless |
| \(\delta_{\rm lens}\) | Lensing-related contribution | Dimensionless |
| \(d\) | Fractional number-count contrast, \(\delta N/\bar N\) | Dimensionless |
| \(y\) | Compton \(y\)-parameter | Dimensionless |

### Governing Relations

For a small boost, the leading temperature dipole is

\[
\frac{\Delta T(\hat{\boldsymbol n})}{T_0}
\simeq \beta\mu,
\qquad
d_1=\beta.
\]

Thus,

\[
\beta=\frac{369.82\ \mathrm{km\,s^{-1}}}{299792.458\ \mathrm{km\,s^{-1}}}
\simeq1.2337\times10^{-3},
\qquad
\Delta T=\beta T_0\simeq3.362\ \mathrm{mK}.
\]

The first-order aberration relation is

\[
\hat{\boldsymbol n}'=
\hat{\boldsymbol n}
+\boldsymbol{\beta}
-(\boldsymbol{\beta}\cdot\hat{\boldsymbol n})\hat{\boldsymbol n}.
\]

A number-count dipole can be written in a model-dependent form as

\[
d \supset
\boldsymbol{\beta}\cdot\hat{\boldsymbol n}
\left[
2(1+\alpha+\varepsilon)-1
+\delta_{\rm sel}
+b\,\delta_{\rm lens}
\right].
\]

This number-count expression is **[MODEL-DEPENDENT]** on FLRW, the Cosmological Principle, and narrow-band selection. The number-count convention and its selection-dependent factors must not be conflated with the CMB temperature-dipole coefficient: \(d_1=\beta\), not \(4\beta/3\).

## 4. Skeptical Perspectives & Alternative Hypotheses
- **Catalogue and estimator systematics:** Number-count dipoles depend on sky masks, flux cuts, source selection, and modelling choices. These can alter the estimated amplitude and significance.
- **Intrinsic source anisotropy:** The observed source distribution may have contributions not captured by a purely kinematic model. Establishing such a component requires separating it from selection effects and other systematics.
- **Intrinsic CMB dipole:** A non-kinematic CMB dipole is a theoretical possibility under some models, but no detection exists. The quoted \(3.7\ \mathrm{mK}\) at 95% confidence is an upper limit.
- **SZ catalogue limitations:** The roughly 1,200-source SZ cluster catalogue is shot-noise dominated and is not yet a precision dipole probe.
- **Separate cosmological tensions:** The Hubble tension and DESI hints are separate tensions. They do not corroborate the matter-tracer dipole tension.
- **Cosmological Principle:** The matter-tracer excess is an observational tension whose interpretation remains open. The Cosmological Principle has **not** been falsified.

## 5. Verification & Skeptic's Notes
### Verified findings

- COBE, WMAP, and Planck observations verify the kinematic CMB dipole.
- The adopted velocity, \(369.82\pm0.11\ \mathrm{km\,s^{-1}}\), gives \(\beta=1.2337\times10^{-3}\).
- The temperature dipole coefficient is \(d_1=\beta\), and \(\Delta T=\beta T_0=3.362\ \mathrm{mK}\).
- The matter-tracer number-count excess is an observed tension, not a falsification of the Cosmological Principle.
- Ferreira and Quartin (2021) provide a constraint on the intrinsic dipole; no intrinsic-dipole detection is established.

### Mandatory correction to the temperature-dipole calculation

The chain \(D=4\beta/3\Rightarrow8.41\times10^{-4}\Rightarrow\mathrm{amp}/4\) is incorrect for the temperature dipole and is removed. The correct relation is

\[
d_1=\beta=1.2337\times10^{-3},
\qquad
\Delta T=\beta T_0=3.362\ \mathrm{mK}.
\]

The \(4/3\) factor belongs only to a number-count dipole convention in E3 with its specified \(\alpha\) and \(\varepsilon\); it is not the temperature-dipole coefficient.

### Decisive test

Measure \(\boldsymbol{\beta}^{\rm A}\) and \(\boldsymbol{\beta}^{\rm D}\) independently, including polarization. Comparing these with the dipole direction and amplitude can test the pure-boost interpretation.

## 6. Visual Representation
![Sunyaev–Zel'dovich-independent Cosmic Microwave Background Dipole and the Kinematic Dipole Test of the Cosmological Principle](../images/gemini_20261217004215_0.webp)

## 7. Related Concepts
- Cosmic microwave background temperature anisotropies
- Doppler modulation and aberration
- Intrinsic CMB dipole constraints
- Quasar and radio-source number-count dipoles
- Sunyaev–Zel'dovich cluster catalogues
- Cosmological Principle and statistical isotropy
- Hubble tension and DESI hints (separate tensions, not corroborating evidence for the dipole tension)

## 8. Citation Notes
The source list preserves the specific cited works with available bibliographic identifiers. The Planck and Riess references provide context for the reported kinematic measurement and the separate Hubble tension; they do not establish the interpretation of the matter-tracer dipole excess. The intrinsic-dipole constraint is attributed to Ferreira and Quartin (2021).

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** Sunyaev–Zel'dovich-independent Cosmic Microwave Background Dipole and the Kinematic Dipole Test of the Cosmological Principle
**Math Score:** 3/4
**Math Status:** [MATH_CONSISTENT]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=1; UNDECIDABLE=38; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=1

### Conventions & Validity Audit
The report includes both a `### Conventions & Symbol Table` and a `### Validity Domain & Claim Scope` section. Units are correctly split: SI (km/s, K) for observables, natural units for dimensional bookkeeping. Metric signature $(-,+,+,+)$ is declared; reduced Planck mass $M_{\rm Pl}=2.435\times10^{18}$ GeV is stated (declared unused — consistent with the purely kinematic/observational content). The Symbol Table (11 symbols) is adequate for the core variables, but the pre-check flagged 38 UNDECIDABLE equations because $\Delta$, $T$, $T_0$, $O$, $\delta$, $\delta_{\rm sel}$, $b$, $\delta_{\rm lens}$, $v$ are used without declared dimensions. Validity domains are honestly split into [GENERAL] (boost transformation properties, Doppler/aberration degeneracy-breaking) and [MODEL-DEPENDENT] (number-count dipole interpretation, intrinsic-dipole attribution). The $\beta\ll1$ expansion regime is explicitly stated ($\beta=1.23\times10^{-3}$, $\beta^2\sim1.5\times10^{-6}$).

### Equations Extracted
Key equations (of 40 extracted):
- **E1 (Doppler dipole):** $\Delta T(\hat n)/T_0 = \beta\mu + \frac{\beta^2}{2}(\mu^2-\frac13) + \mathcal{O}(\beta^3) + \Delta_1\mu$
- **E2 (Aberration):** $\hat n' = \hat n + \boldsymbol\beta - (\boldsymbol\beta\cdot\hat n)\hat n$; $C_\ell \to C_{\ell(1+\beta)}$
- **E3 (Dalang–Bonvin number-count dipole):** $d \supset \boldsymbol\beta\cdot\hat n\,[\,2(1+\alpha+\varepsilon)-1+\delta_{\rm sel}+b\,\delta_{\rm lens}\,]$
- **P1:** $\beta = 369.82/299792.458 = 1.2337\times10^{-3}$; $D_{\rm kin}=\frac43\beta \Rightarrow 3.362$ mK
- **T'-transformation:** $T'(\hat n) = T_0/(1+\beta\mu)$

### Dimensional Consistency
Per the pre-check (not re-run): E1, E2 and the boost transformation are dimensionally CONSISTENT ($\boldsymbol\beta$, $\mu$, $\Theta$, $\Delta_1$ all dimensionless in the Symbol Table — angles and velocities in units of $c$). 38 equations remain UNDECIDABLE, almost entirely because E3's selection/lensing terms ($\delta_{\rm sel}$, $b$, $\delta_{\rm lens}$) and $v$ were not declared in the Symbol Table. Physically all of these are dimensionless or divide out into the fractional contrast $d=\delta N/\bar N$, so there is no evidence of a genuine dimensional error — but the report cannot claim full itemized dimensional closure. All terms in E1 and E3 are $\mathcal{O}(\beta)$ scalars multiplying dimensionless angular structures; no unit mismatch is plausible.

**No definitive INCONSISTENT verdicts.** One numerical/identificational error was found by the calculator, however (see below).

### Dismissed Dimension Flags
- $\hat n' = \hat n + \boldsymbol\beta - (\boldsymbol\beta\cdot\hat n)\hat n$: the checker inferred $\hat n \to [E]^3$ (a unit vector mistaken for a number-density field). **Dismissed:** $\hat n$ is a direction unit vector (dimensionless); the equation is the standard first-order aberration relation, correct as written.

### Topological Analysis
Not topological. The report's structure is purely kinematic (Lorentz boost of $I_\nu$ and $T(\hat n)$), statistical (dipole estimators, Bayes factors $\mathcal{B}$), and observational; no fiber bundles, homotopy, or global-geometry arguments are invoked. The "cosmological principle" content is statistical isotropy, not a topological claim about spatial sections.

### Numerical Benchmarks
- **β = 369.82/299792.458:** computed $1.233587\times10^{-3}$ vs claimed $1.2337\times10^{-3}$ → **CLAIM_VERIFIED** (rel. error $9\times10^{-5}$), consistent with Planck 2018 (10.1051/0004-6361/201833910).
- **❌ CLAIM_MISMATCH on P1:** $D_{\rm kin}=\frac43\beta$ computes to $1.6448\times10^{-3}$, NOT $8.41\times10^{-4}$, and $\frac43\beta \cdot T_0 = 4.48$ mK, NOT $3.362$ mK. The well-known $3.362$ mK amplitude corresponds to the dipole coefficient $d_1 = \beta = 1.2337\times10^{-3}$ (i.e. $\Delta T = \beta T_0$), not to $\frac43\beta$. The factor $4/3$ belongs to the **number-count** dipole convention (E3 with specific $\alpha,\varepsilon$), not the temperature dipole. P1 as written conflates the two; the final number 3.362 mK is correct but the intermediate chain "D = 4β/3 ⇒ 3.362 mK ⇒ amp/4 = 8.405×10⁻⁴" is internally inconsistent and must be corrected to "$d_1=\beta$ ⇒ 3.362 mK."
- Intrinsic-dipole bound $\Delta_1 < 3.7$ mK (95% CI), $v=(300^{+111}_{-93})$ km/s: consistent with Ferreira & Quartin (PRL 127, 101301); not independently recomputed (benchmark tool unavailable for these derived constraints).

### Assessment
The report's kinematic framework (E1–E3, boost transformation, aberration) is dimensionally sound with coherent conventions, and the headline value $\beta = 1.2337\times10^{-3}$ is verified to $10^{-4}$ relative precision. However, the worked calculation in P1 contains one genuine identificational/arithmetic error: the number-count dipole prefactor $4/3$ is incorrectly attached to the temperature dipole, whose correct relation is $d_1=\beta$ (the 3.362 mK endpoint itself is right). With 38 UNDECIDABLE equations due to undeclared symbol dimensions and one confirmed claim mismatch, the report earns **3/4** and is rated **[MATH_CONSISTENT]** conditional on correcting the P1 chain; no structural or dimensional inconsistency blocks approval.
