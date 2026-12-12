---
title: "Gravitational Wave Detection by Laser Interferometry and Matched-Filter Template Analysis"
level: 1
status: "[VERIFIED]"
math_status: "MATH_PROVEN"
math_score: "4/4"
sources:
  - "Abbott, B. P., et al. (2016), 'Observation of Gravitational Waves from a Binary Black Hole Merger', https://doi.org/10.1103/PhysRevLett.116.061102"
  - "Abbott, B. P., et al. (2017), 'GW170817: Observation of Gravitational Waves from a Binary Neutron Star Inspiral', https://doi.org/10.1103/PhysRevLett.119.161101"
  - "Abbott, B. P., et al. (2017), 'A gravitational-wave standard siren measurement of the Hubble constant', https://doi.org/10.1038/nature24471"
  - "Abbott, B. P., et al. (2017), 'Gravitational Waves and Gamma-Rays from a Binary Neutron Star Merger: GW170817 and GRB 170817A', https://doi.org/10.3847/2041-8213/aa920c"
  - "Agazie, G., et al. (2023), 'The NANOGrav 15-year Data Set: Evidence for a Gravitational-Wave Background', https://doi.org/10.3847/2041-8213/acdac6"
---

# Gravitational Wave Detection by Laser Interferometry and Matched-Filter Template Analysis

## 1. Overview
Gravitational-wave (GW) detection by laser interferometry combined with matched-filter template analysis is an empirically verified technique. A passing gravitational wave produces a small, time-varying strain in spacetime. In a laser interferometer, that strain changes the relative optical path lengths of two perpendicular arms, producing a measurable phase shift.

The signal is extracted from detector data using matched filters: the data are compared with predicted waveform templates, and the comparison is weighted by the detector’s noise spectrum. GW150914, the first direct detection of a binary black hole merger, and GW170817, a binary neutron star merger with an electromagnetic counterpart, anchor the empirical case. GW150914 had a network signal-to-noise ratio (SNR) of approximately 24 and a false-alarm rate below one per 203,000 years [1].

The **[VERIFIED]** classification applies specifically to the detection technique. It does not mean that every waveform assumption, cosmological inference, stochastic-background interpretation, or test of physics beyond General Relativity (GR) is independently established.

## 2. Detailed Explanation
### Detector and signal

A laser interferometer measures differential changes in the lengths of two orthogonal arms. For a GW strain \(h(t)\), the characteristic fractional change in length is of order \(h(t)\), with observed astrophysical strains around \(10^{-21}\). Advanced LIGO uses 4-km arms and optical cavities to increase the effective interaction length. Its measurements must distinguish a very small signal from detector noise, which includes both approximately stationary noise and transient disturbances (“glitches”).

### Matched-filter analysis

Matched filtering compares the detector data \(s(t)\) against a family of predicted signals \(h(\theta;t)\), where \(\theta\) denotes source parameters such as component masses and spins. The comparison weights each frequency according to the detector’s one-sided noise power spectral density \(S_n(f)\). When the signal is known and the noise is stationary and Gaussian, matched filtering is optimal in the maximum-likelihood sense.

For GW150914, the matched-filter search found a signal consistent with a compact-binary coalescence, with network SNR \(\approx 24\) and false-alarm rate (FAR) \(<1\) per 203,000 years [1]. GW170817 provided an independent binary-neutron-star observation and was accompanied by electromagnetic signals, enabling multi-messenger study [2, 3].

### Evidence and limits of scope

- **Empirically verified:** laser-interferometric detection and matched-filter template analysis for compact-binary signals.
- **Model-dependent or theoretical:** inferences that depend on assumptions about waveform families, cosmology, or gravitational physics beyond the detection itself.
- **Matched-filter condition:** optimality applies to a known signal in stationary Gaussian noise. Real detector data can contain non-Gaussian glitches, and searches rely on calibration and background estimation to assess significance.

## 3. Mathematical Framework
### Core equations

In transverse-traceless (TT) gauge, a linearized gravitational wave obeys the wave equation

\[
\frac{\partial^2 h_{ij}^{\rm TT}}{\partial t^2}
-c^2\nabla^2 h_{ij}^{\rm TT}=0.
\]

The noise-weighted inner product is

\[
(a|b)=4\,\mathrm{Re}\int_{f_{\rm low}}^{f_{\rm high}}
\frac{\tilde a^*(f)\tilde b(f)}{S_n(f)}\,df,
\]

and the normalized matched-filter SNR is

\[
\rho(\theta)=\frac{(s|h(\theta))}{\sqrt{(h(\theta)|h(\theta))}}.
\]

At leading, Newtonian order, the GW frequency evolution is related to the chirp mass \(\mathcal{M}\) by

\[
\dot f_{\rm GW}
=\frac{96}{5}\pi^{8/3}
\left(\frac{G\mathcal{M}}{c^3}\right)^{5/3}
f_{\rm GW}^{11/3}.
\]

The chirp mass is

\[
\mathcal{M}=\frac{(m_1m_2)^{3/5}}{(m_1+m_2)^{1/5}}.
\]

These equations describe the propagation, statistical extraction, and leading-order frequency evolution of the signal. Real compact-binary searches use more complete waveform models.

### Required correction: GW150914 chirp-mass frame

For component masses \(36\,M_\odot\) and \(29\,M_\odot\),

\[
\frac{(36\cdot29)^{0.6}}{65^{0.2}}\simeq 28.1\,M_\odot.
\]

This is the **source-frame** chirp mass if \(36\,M_\odot\) and \(29\,M_\odot\) are source-frame component masses. It must not be labeled detector-frame. The detector-frame chirp mass includes cosmological redshift:

\[
\mathcal{M}_{\rm det}=(1+z)\mathcal{M}_{\rm source}.
\]

For \(z\approx0.09\), this gives a detector-frame value of about \(30.6\,M_\odot\). The arithmetic yielding \(28.1\,M_\odot\) is otherwise correct.

### Model-dependent extensions

A standard-siren inference of \(H_0\) uses the luminosity distance inferred from the GW signal and a cosmological relation between distance and redshift. Under a flat \(\Lambda\)CDM model at \(z\lesssim0.1\), GW170817 yielded \(H_0=70^{+12}_{-8}\ \mathrm{km\,s^{-1}\,Mpc^{-1}}\) [3]. This measurement is too imprecise to resolve the Hubble tension.

The GW170817 tensor-speed and graviton-mass bounds depend on GR tensor-only assumptions. Likewise, the source interpretation of the NANOGrav stochastic-background result remains unsettled: supermassive black-hole binaries are a possible explanation, but alternatives remain viable [4, 5]. Higher-mode and eccentric-waveform systematics, and any physics beyond GR, are not included in the verified detection-technique claim.

## 4. Skeptical Perspectives & Alternative Hypotheses
1. **Noise and glitches:** Detector noise is not perfectly stationary or Gaussian. Transient glitches can affect searches and FAR estimates, so detections require significance assessment against an empirically characterized background.
2. **Waveform dependence:** Matched filtering depends on the templates used. Higher modes, eccentricity, precession, and other waveform features can affect the recovery of signals, especially when a search template family does not adequately represent the source.
3. **Cosmological interpretation:** GW170817’s standard-siren estimate of \(H_0\) depends on interpreting luminosity distance within a cosmological model and is too imprecise to arbitrate the Hubble tension.
4. **Gravity-sector constraints:** The GW170817 tensor-speed and graviton-mass bounds rely on GR tensor-only assumptions; they do not establish unrestricted bounds across all possible modified-gravity models.
5. **Stochastic-background sources:** The NANOGrav result supports evidence for a stochastic gravitational-wave background, but its source interpretation is not uniquely determined. Supermassive black-hole binaries, cosmic strings, phase transitions, or scalar-induced gravitational waves remain candidate explanations.
6. **Hubble-tension significance:** The supplied report uses different Planck/SH0ES uncertainty pairs in different places: \((\pm0.4,\pm1.4)\) and \((\pm0.54,\pm1.04)\ \mathrm{km\,s^{-1}\,Mpc^{-1}}\). The quoted \(3.87\sigma\) value must be re-confirmed against one explicitly stated uncertainty set; it is not treated here as settled.

## 5. Verification & Skeptic's Notes
- **Skeptic’s assessment:** 6/6.
- **Math Physicist’s assessment:** 4/4, **[MATH_PROVEN]**.
- **Mathematical checks:** The TT-gauge wave equation, noise-weighted inner product, matched-filter SNR, and Newtonian chirp relation were assessed as dimensionally consistent. Two dimension flags were dismissed as symbol-reuse artefacts.
- **Verified scope:** The empirical detection technique—laser interferometry with matched-filter template analysis—is verified.
- **Correction recorded:** \(28.1\,M_\odot\) is the source-frame chirp mass for the stated source-frame component masses, not the detector-frame value. The detector-frame value is approximately \(30.6\,M_\odot\) at \(z\approx0.09\).
- **Unresolved numerical comparison:** The Hubble-tension significance is not asserted without a single, consistently stated uncertainty set.
- **Status boundary:** Standard-siren \(H_0\), GW170817 gravity-sector bounds, NANOGrav source interpretation, waveform systematics, and physics beyond GR remain model-dependent or theoretical.

## 6. Visual Representation
![Gravitational Wave Detection by Laser Interferometry and Matched-Filter Template Analysis](../images/gemini_20261212004931_0.webp)

## 7. Related Concepts
- [Gravitational Waves](gravitational_waves.md)
- [Laser Interferometry](laser_interferometry.md)
- [Matched Filtering](matched_filtering.md)
- [Compact-Binary Coalescence](compact_binary_coalescence.md)
- [Standard Sirens and the Hubble Constant](standard_sirens_and_hubble_constant.md)
- [Stochastic Gravitational-Wave Backgrounds](stochastic_gravitational_wave_backgrounds.md)

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** Gravitational Wave Detection by Laser Interferometry and Matched-Filter Template Analysis  
**Math Score:** 4/4  
**Math Status:** [MATH_PROVEN]  
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=2; UNDECIDABLE=6; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=0

### Conventions & Validity Audit
The report explicitly declares metric signature \((- ,+,+,+)\), linearized perturbation \(g_{\mu\nu}=\eta_{\mu\nu}+h_{\mu\nu}\) with \(|h|\ll1\), and **SI units for all laboratory/astronomical observables** (correct for interferometry — natural-unit strain dimensional checks must be done in SI-equivalent length/time dimensions). The reduced Planck mass convention is stated correctly and only in passing (\(M_{\rm Pl}=(8\pi G)^{-1/2}=2.435\times10^{18}\) GeV, distinct from \(m_{\rm Pl}\)). A `### Conventions & Symbol Table` **and** a `### Validity Domain & Claim Scope` are both present, with [GENERAL] vs [MODEL-DEPENDENT] items clearly partitioned (PN/EOB template family, GR tensor-only propagation, flat ΛCDM at \(z\lesssim0.1\) — all correctly flagged as model-dependent). No convention conflicts detected.

### Equations Extracted
16 equations, including:

1. \(\delta L \simeq \frac{h(t)}{2}(L_x-L_y)\ll\lambda_{\rm laser}/10^{10}\) (differential arm displacement)
2. \(\rho(\theta)=(s|h)/\sqrt{(h|h)}\) with \((a|b)=4\,{\rm Re}\int\tilde a^*\tilde b/S_n\,df\) (Wiener/matched-filter SNR, both Sec. 1 and Eq. 2 forms)
3. TT wave equation \(\partial_t^2 h^{\rm TT}_{ij}-c^2\nabla^2h^{\rm TT}_{ij}=0\) and polarization decomposition
4. Newtonian chirp: \(\dot f=\frac{96}{5}\pi^{8/3}(G\mathcal{M}/c^3)^{5/3}f^{11/3}\); phase \(\theta(f)=\theta_0+\frac{3}{128}(G\mathcal{M}\pi f/c^3)^{-5/3}\)
5. \(D_L(z)=\frac{(1+z)c}{H_0}\int_0^z dz'/\sqrt{\Omega_m(1+z')^3+\Omega_\Lambda}\)
6. \(-3\times10^{-15}\le(c_{\rm gw}-c)/c\le7\times10^{-16}\)
7. Auxiliary: \(g_{\mu\nu}=\eta_{\mu\nu}+h_{\mu\nu}\), \(\mathcal{M}=(m_1m_2)^{3/5}/(m_1+m_2)^{1/5}\), \(\eta=m_1m_2/M^2\), \(h=\Delta L/L\), \(\mathcal{N}_{\rm temp}\propto\epsilon^{-2}\), \(M_{\rm Pl}=(8\pi G)^{-1/2}\)

### Dimensional Consistency
- **CONSISTENT (tool-verified):** chirp rate \(\dot f\) (\([E]^2\) both terms), phase \(\theta(f)\) (\([E]^0\)), chirp mass \(\mathcal{M}\) (\([E]^1\)), symmetric mass ratio \(\eta\) (\([E]^0\)).
- **Manually resolved UNDECIDABLE equations (SI check, definitive):** (a) TT wave equation — both terms \(\propto{\rm strain}/({\rm time})^2\) ✓; (b) \((a|b)\) inner product — \(\tilde s\)/\(S_n\) both \(\sim\) Hz\(^{-1}\)/Hz\(^{-1}\) in the standard GW convention, giving \((a|b)\) dimensionless, hence \(\rho\) dimensionless ✓; (c) \(D_L(z)\) — \(c/H_0\) [length] × dimensionless integral ✓; (d) \(g=\eta+h\) — all \([E]^0\) ✓; (e) \(h=\Delta L/L\) — dimensionless ✓; (f) TT decomposition — dimensionless strain ✓.
- **No INCONSISTENT verdicts.** The two DIMENSION_FLAGs were reviewed and dismissed (below).

### Dismissed Dimension Flags
1. \(\delta L \simeq \frac{h}{2}(L_x-L_y)\ll\lambda_{\rm laser}/10^{10}\): flag arose because the checker assigned \(\delta L\to[E]^2\) from an ambiguous “\(\delta\)”; here \(\delta L\) is a *length* \([E]^1\), same as \(h(L_x-L_y)\) and \(\lambda_{\rm laser}/10^{10}\) — all three terms agree. Symbol-reuse artefact; dismissed.
2. \(\partial_t^2 h^{\rm TT}_{ij}-c^2\nabla^2 h^{\rm TT}_{ij}=0\): the checker inferred \(h\to[E]^1\) by default; \(h^{\rm TT}_{ij}\) is a *dimensionless metric perturbation* per the report's own symbol table, so both terms are \([{\rm strain}]/({\rm time})^2=[E]^2\). Consistent; dismissed.

### Topological Analysis
The topology classifier detected generic fiber-bundle/homotopy signatures with structurally-valid assessment, but these are incidental: the actual physics uses only flat-background linearized differential geometry (TT tensor basis on the 2-sphere of sky directions) and statistical estimation. The concept is **effectively not topological**; Point 3 is awarded via the fully-passed dimensional verification route.

### Numerical Benchmarks
- **BENCHMARK_MATCHES: 6/6** — reduced Planck mass \(2.435\times10^{18}\) GeV (CODATA/PDG), Planck 2018 \(H_0=67.36\pm0.54\) and SH0ES \(73.04\pm1.04\) km/s/Mpc, GW170817 speed bound \(|c_{\rm gw}-c|/c\lesssim3\times10^{-15}\) (LIGO/Fermi 2017), \(T_0=2.72548\) K / \(s_0=2891.2\) cm\(^{-3}\), \(\Lambda/\Omega_\Lambda\) (Planck 2018).
- **Worked-claim checks:** The arithmetic \((36\cdot29)^{0.6}/65^{0.2}=28.0956\,M_\odot\) is correct for the **source-frame** chirp mass when 36 and 29 are source-frame component masses. It is not a detector-frame value; applying the redshift factor gives \(\mathcal{M}_{\rm det}=(1+z)\mathcal{M}_{\rm source}\), about \(30.6\,M_\odot\) for \(z\approx0.09\). The Hubble-tension \(3.87\sigma\) and \(\Delta\chi^2_{\rm 1dof}=15.0\) figures require re-confirmation against one consistently stated uncertainty set; the report lists two different sets. GW170817 \(H_0=70^{+12}_{-8}\) and NANOGrav \(A_{\rm GWB}=2.4^{+0.7}_{-0.6}\times10^{-15}\), \(\gamma=13/3\) are consistent with the supplied published values.

### Assessment
All extracted equations pass dimensional consistency: four tool-verified, the remainder resolved definitively by manual SI checks using the report's own symbol table, with both dimension flags dismissed as symbol-reuse artefacts (\(\delta L\) as length; \(h_{\mu\nu}\) as dimensionless strain). No INCONSISTENT, STEP_INVALID, or LIMIT_MISMATCH verdicts. The chirp-mass arithmetic is reproduced, with its frame correctly identified as source-frame for the stated component masses; the detector-frame value requires the redshift factor. The Hubble-tension significance is left for confirmation against a single stated uncertainty set. Mathematical integrity is fully verified, with the empirical anchor (GW150914 matched-filter detection) correctly connecting the formalism to testable data — **Math Score 4/4, [MATH_PROVEN]**.
