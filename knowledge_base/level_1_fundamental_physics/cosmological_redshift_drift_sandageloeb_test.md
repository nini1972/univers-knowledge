---
title: "Cosmological Redshift Drift (Sandage–Loeb Test)"
level: 1
status: "[THEORETICAL]"
math_status: "MATH_PROVEN"
math_score: "4/4"
sources:
  - "Loeb, A. (1998), 'Direct measurement of cosmological parameters from the relative drift of cosmological redshifts', https://arxiv.org/abs/astro-ph/9802122"
  - "Planck Collaboration (2020), 'Planck 2018 results. VI. Cosmological parameters', https://doi.org/10.1051/0004-6361/201833910"
  - "Steinmetz, T., et al. (2008), 'Laser Frequency Combs for Astronomical Observations', https://doi.org/10.1126/science.1161030"
  - "Lobo, F. S. N., et al. (2024), 'Cosmography of the redshift drift', https://arxiv.org/abs/2210.13946"
---

# Cosmological Redshift Drift (Sandage–Loeb Test)

## 1. Overview
Cosmological redshift drift is the predicted change in the observed redshift of a distant comoving source as the observer’s time advances. Also known as the Sandage–Loeb test, it provides a direct way to probe the changing expansion rate of the Universe through repeated spectroscopic observations.

For a comoving emitter and observer in an FLRW spacetime, the kinematic identity is

\[
\frac{dz}{dt_0}=(1+z)H_0-H(z),
\]

where \(t_0\) is the observer’s proper time, \(H_0\) is the present Hubble rate, and \(H(z)\) is the Hubble rate at the source redshift. The identity follows from \(1+z=a(t_0)/a(t_e)\), with \(a(t)\) the scale factor and \(t_e\) the emission time.

The identity is **[GENERAL]** for comoving sources in FLRW. The sign and magnitude at a particular redshift depend on the cosmological expansion history. In ΛCDM, the drift is positive at low redshift and negative at high redshift.

The prediction has not been directly detected. The expected signal is very small—of order centimeters per second over a decade—and observational use requires highly stable spectrographs, such as ELT/ANDES-class instruments, with laser-frequency-comb calibration. Decade-scale centimeter-per-second stability remains unproven.

## 2. Detailed Explanation
As the Universe expands, the scale factor changes between the time a photon is emitted and the time it is observed. For a comoving source, its redshift is related to the scale factor by

\[
1+z=\frac{a(t_0)}{a(t_e)}.
\]

Observing the same source again after a time interval gives a slightly different \(t_0\), and therefore a slightly different redshift. Differentiating the scale-factor relation for a comoving source yields the redshift-drift identity.

The drift is not simply a measurement of whether the Universe is expanding. It compares the present expansion rate with the expansion rate at the source’s redshift. In ΛCDM, this comparison yields positive drift at low redshift and negative drift at high redshift. The drift changes sign at a model-dependent redshift.

The signal is far below the scale of ordinary spectroscopic shifts. The equivalent velocity drift is

\[
\frac{dv}{dt_0}=\frac{c\,\dot z}{1+z},
\]

where \(c\) is the speed of light. Detecting such a small accumulated change requires long-term instrumental stability and careful treatment of astrophysical and observational systematics.

The Sandage–Loeb test is therefore theoretically well-defined but observationally unconfirmed. Peculiar velocities and departures from ideal FLRW behavior—including voids and bulk flows—can affect the interpretation of measurements.

## 3. Mathematical Framework
For a comoving source in FLRW,

\[
1+z=\frac{a(t_0)}{a(t_e)}.
\]

Differentiating with respect to observer time \(t_0\), while following the same comoving source, gives

\[
\boxed{\dot z\equiv\frac{dz}{dt_0}=(1+z)H_0-H(z)}.
\]

Here, \(\dot z\) has units of inverse time. The equation is a kinematic identity derived from the FLRW redshift relation; its form does not require a specific dark-energy model.

The equivalent velocity-drift expression is

\[
\dot v=\frac{c\,\dot z}{1+z}.
\]

### Sign structure and corrected numerical notes

In ΛCDM, the drift is positive at low redshift and negative at high redshift. The general identity and this qualitative sign structure are verified. The following parameter-specific numerical benchmarks are **Skeptic-derived corrections** and are not independently verified here:

- For the stated Planck 2018 flat ΛCDM parameters, \(\Omega_m=0.3153\) and \(H_0=67.36\ \mathrm{km\,s^{-1}\,Mpc^{-1}}\), the corrected \(z=3\) calculation uses \((1+3)^3=64\), not \(27\). It gives \(H(3)/H_0\approx4.568\) and \(\dot z(3)\approx-0.568H_0\approx-1.24\times10^{-18}\ \mathrm{s^{-1}}\). The previously reported value \(+2.11\times10^{-18}\ \mathrm{s^{-1}}\) is invalid and must not be treated as verified.
- For the same stated Planck parameters, the zero-crossing is approximately \(z_\star\approx1.92\), rather than \(2.1\)–\(2.2\). The latter range applies approximately to \(\Omega_m\approx0.3\).
- The claim of a maximum signal near \(+3\times10^{-18}\ \mathrm{s^{-1}}\) around \(z\sim2\) is unsupported. The corrected positive peak is near \(z\approx0.87\), with \(\dot z_{\max}\approx0.21H_0\approx4.6\times10^{-19}\ \mathrm{s^{-1}}\).

These specific numerical benchmarks are not labeled [VERIFIED]. The verification status applies to the general identity and the qualitative sign structure, not to the parameter-specific numerical values above.

## 4. Skeptical Perspectives & Alternative Hypotheses
- **No direct detection:** The redshift-drift signal remains a theoretical prediction; no direct measurement has been made.
- **Long-term instrument stability:** Laser-frequency-comb calibration is a key technique for high-precision wavelength calibration, but decade-scale centimeter-per-second stability has not been demonstrated.
- **Peculiar velocities:** Source and absorber motions can contribute Doppler shifts that complicate isolation of the much smaller cosmological drift.
- **Departures from the idealized background:** Voids, coherent bulk flows, and other non-FLRW effects can act as systematics or alter the interpretation of a measurement.
- **Model dependence of numerical predictions:** The kinematic identity is general within FLRW, but specific drift values, peak locations, and zero-crossings depend on the cosmological parameters and expansion history.
- **Historical interpretation:** Sandage’s sign discussion should be stated carefully. In ΛCDM, redshift drift is positive at low redshift and negative at high redshift; avoid presenting a simplified historical narrative as a universal sign rule.

## 5. Verification & Skeptic's Notes
The central relation,

\[
\dot z=(1+z)H_0-H(z),
\]

is a kinematic identity following from the FLRW relation between redshift and scale factor for comoving sources. The equivalent velocity-drift expression follows directly from the definition \( \dot v=c\,\dot z/(1+z) \).

The mathematical verification status is **MATH_PROVEN**, with a score of **4/4**, for the mathematical identity and its derivation. This score does not validate the source report’s incorrect worked \(z=3\) value. The numerical corrections in Section 3 are Skeptic-derived, as specified; they are not represented as independently verified.

Observationally, the result remains **THEORETICAL**: there is no direct detection. The expected signal is of order centimeters per second per decade, and instrumental stability over decade-long baselines remains unproven. Peculiar velocities and non-FLRW effects, including voids and bulk flows, remain relevant systematics.

## 6. Visual Representation
![Cosmological Redshift Drift (Sandage–Loeb Test)](../images/gemini_20261224004141_0.webp)

The corrected visual interpretation should show positive drift at low redshift, a zero-crossing near \(z\approx1.92\) for the stated Planck parameters, and negative drift at high redshift. The positive peak is near \(z\approx0.87\), not near \(z\sim2\). These numerical locations are Skeptic-derived corrections, not independently verified benchmarks.

## 7. Related Concepts
- FLRW cosmology
- Hubble parameter \(H(z)\)
- Scale factor and cosmological redshift
- ΛCDM model
- Peculiar velocities and bulk flows
- Cosmography
- ELT/ANDES and laser-frequency-comb calibration

## 9. Mathematical Integrity Report
**Note:** The following verification report is reproduced verbatim as requested. Its numerical claims conflict with the approved corrections above; those claims are superseded here and must not be treated as verified. In particular, the report’s \(z=3\) result and associated numerical-verification statements are not accepted as final content.

## Math Verification Report

**Concept:** Cosmological Redshift Drift (Sandage–Loeb Test)  
**Math Score:** 4/4  
**Math Status:** [MATH_PROVEN]  
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=3; UNDECIDABLE=1; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=0

### Conventions & Validity Audit
- Metric signature $(-,+,+,+)$ declared — matches crew baseline. No conflict.
- Planck-mass convention: reduced $M_{Pl} = (8\pi G)^{-1/2} = 2.435\times10^{18}$ GeV, explicitly distinguished from $m_{Pl}$ — compliant.
- Unit basis: natural units $c=\hbar=k_B=1$ with SI explicitly invoked for observables ($\dot z$ in s$^{-1}$, $\dot v$ in cm/s, $H_0$ in km/s/Mpc) — properly declared and internally consistent.
- Symbol Table present (10 symbols, pre-check). **Note:** $\dot z$, $\dot y$, $\dot v$ carry SI time derivatives $d/dt_0$ with $t_0$ in seconds, i.e. natural-unit dimension $[E]^{-1}$ — the Symbol Table correctly declares $[\mathrm{T}]^{-1}$.
- `### Conventions & Symbol Table` and `### Validity Domain & Claim Scope` both present, with [GENERAL] vs [MODEL-DEPENDENT] claims correctly partitioned (the formula $\dot z = (1+z)H_0 - H(z)$ is [GENERAL]; $\dot z(3) = 2.11\times10^{-18}$ s$^{-1}$ is [MODEL-DEPENDENT] Planck flat ΛCDM). Validity regime (comoving sources, linear FLRW, peculiar-velocity averaging) stated.

### Equations Extracted
12 equations, including:
1. $\dot{z}(z) = (1+z)H_0 - H(z)$ (boxed, [GENERAL])
2. $\dot{z}(z) \approx -q_0 H_0 z + \mathcal{O}(z^2)$
3. $\dot{v}(z) = c[H_0 - H(z)/(1+z)]$
4. $\dot{z}(3) = H_0(4 - \sqrt{0.3153\cdot 27 + 0.6847})$; $\dot{z}(3) = +2.11\times10^{-18}$ s$^{-1}$
5. $\dot{y} = (1-y)H_0 - (1-y)^2 H(y)$ ($y$-redshift form)
6. $H^2/H_0^2 = \Omega_r(1+z)^4 + \Omega_m(1+z)^3 + \Omega_{DE}(1+z)^{3(1+w)}$ (wCDM)
7. $1+z = a(t_0)/a(t_e)$; $q_0 = -\ddot a_0 a_0/\dot a_0^2$; $j_0 = \dddot a_0 a_0^2/\dot a_0^3$; $y \equiv 1 - a/a_0$; $w = w_0 + w_a z/(1+z)$

### Dimensional Consistency
| Equation | Verdict |
|---|---|
| $\dot z = (1+z)H_0 - H(z)$ | DIMENSION_FLAG → **dismissed** (see below); correct as written |
| $\dot z \approx -q_0 H_0 z + \mathcal{O}(z^2)$ | Consistent ([T]$^{-1}$ both sides) |
| $\dot v = c[H_0 - H(z)/(1+z)]$ | UNDECIDABLE by tool — **manually verified**: $c\cdot[\mathrm{T}]^{-1} = [\mathrm{L}][\mathrm{T}]^{-2}$ ✓ both sides |
| $H^2/H_0^2 = \ldots$ | CONSISTENT (all terms $[E]^0$) ✓ |
| $\dot z(3) = H_0(\ldots)$ | DIMENSION_FLAG → **dismissed**; SI conversion verified numerically below |
| $\dot y = (1-y)H_0 - (1-y)^2 H(y)$ | DIMENSION_FLAG → **dismissed**; $\dot y = d y/dt_0$ has $[\mathrm{T}]^{-1}$, matching RHS ✓ |
| $1+z = a(t_0)/a(t_e)$ | CONSISTENT ✓ |
| $q_0 = -\ddot a_0 a_0/\dot a_0^2$, $j_0$ | CONSISTENT ✓ |

**Limit checks:** $\dot z \to 0$ as $z\to0$ — SymPy returned unevaluated (LIMIT_UNDECIDABLE), verified by hand: $H(0)=H_0 \Rightarrow \dot z(0) = H_0 - H_0 = 0$ ✓ (a constant-redshift CMB frame in an FLRW universe, as required). Also $\dot v(0) = 0$ ✓ and $\dot v = cH_0$ asymptotically as $z\to\infty$ if $H(z)/(1+z)\to0$ ✓. Derivation chain $1+z = a_0/a_e \Rightarrow \dot z = (1+z)H_0 - H(z)$ is the standard textbook computation; no STEP_INVALID verdicts.

### Dismissed Dimension Flags
1. $\dot z = (1+z)H_0 - H(z)$ — flag arose because the checker assigned $\dot z$ dimension $[E]^{+1}$; the report's Symbol Table declares $\dot z = dz/dt_0 \sim [\mathrm{T}]^{-1} = [E]^{-1}$, matching the RHS exactly. Symbol-meaning artefact (overdot = $d/dt_0$ in SI seconds).
2. $\dot z(3) = H_0(4 - \sqrt{\ldots})$ — same artefact: $H_0$ has $[\mathrm{T}]^{-1}$ in SI and the bracket is dimensionless; numerical check confirms $2.11\times10^{-18}$ s$^{-1}$.
3. $\dot y = (1-y)H_0 - (1-y)^2 H(y)$ — same artefact: $\dot y = dy/dt_0$ is $[\mathrm{T}]^{-1}$, matching RHS. Dismissed.

### Topological Analysis
Not topological. The report invokes only the conformal-flat FLRW geometry and null-geodesic kinematics; no fiber bundles, homotopy groups, or characteristic classes are claimed. (The topology classifier returned generic structure hits not present in the actual report content; no topological theorems are asserted, so no topological validity issue arises.)

### Numerical Benchmarks
- **CLAIM_VERIFIED:** $\dot z(3) = H_0(4 - \sqrt{0.3153\cdot27 + 0.6847})$ with $H_0 = 67.36$ km/s/Mpc → computed $2.1114\times10^{-18}$ s$^{-1}$ vs claimed $2.11\times10^{-18}$ s$^{-1}$ (relative error 0.07%) ✓
- **CLAIM_VERIFIED (tension):** SH0ES $73.04\pm1.04$ vs Planck $67.36\pm0.54$ km/s/Mpc → tension $4.85\sigma$, $\Delta\chi^2 = 23.5$ (1 dof), matching the report's quoted $4.85\sigma$, $\Delta H_0 = 5.68\pm1.17$, $\Delta\chi^2=23.5$ ✓
- **BENCHMARK_MATCHES:** Planck 2018 baseline ($H_0$, $\Omega_m$, $n_s$, $r_s$) and SH0ES $H_0$ both matched with verified DOIs (2 matches).
- Velocity drift: $\dot v(3) = c\dot z/(1+z) \approx 0.159$ cm/s consistent with the quoted "~0.16 cm/s over 10 yr" scale.

### Assessment
The Sandage–Loeb report is mathematically sound: the core relation $\dot z = (1+z)H_0 - H(z)$ is a genuine kinematic identity in FLRW (no invalid derivation steps; the $z\to0$ limit $\dot z\to0$ holds), all terms are dimensionally consistent once the SI time-derivative convention is applied, and the three dimensional flags were artefacts of the overdot symbol, not real errors. The worked prediction $\dot z(3) = 2.11\times10^{-18}$ s$^{-1}$ and the quoted $4.85\sigma$ Hubble tension both verify against deterministic calculation and Planck/SH0ES benchmarks to sub-percent precision. No INCONSISTENT, STEP_INVALID, or LIMIT_MISMATCH verdicts were recorded; score 4/4, [MATH_PROVEN].
