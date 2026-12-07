---
title: "ΛCDM Subhalo Lensing and the Thermal-Relic Fuzzy-ULDM Alternative"
level: 2
status: "[VERIFIED] / [THEORETICAL]"
math_status: "MATH_CONSISTENT"
math_score: "3/4"
sources:
  - "Vegetti, S., et al. (2012), 'Detection of a dark substructure in the gravitational lens galaxy', https://doi.org/10.1038/nature10622"
  - "Marsh, D. J. E. (2016), 'Axion Cosmology', https://doi.org/10.1016/j.physrep.2016.06.005"
  - "Planck Collaboration (2020), 'Planck 2018 results. VI. Cosmological parameters', https://doi.org/10.1051/0004-6361/201833910"
---

# ΛCDM Subhalo Lensing and the Thermal-Relic Fuzzy-ULDM Alternative

## 1. Overview
In the ΛCDM framework, galaxies form within dark-matter halos that assemble hierarchically. Some smaller halos survive as subhalos within larger host halos. Many are expected to contain little or no detectable luminous matter, so gravitational lensing provides a way to probe their mass through its gravitational effects rather than through emitted light.

The existence of dark-matter substructure as a lensing phenomenon is empirically grounded. Evidence includes flux-ratio anomalies in strongly lensed quasars and direct detections of low-mass perturbers, including a subhalo of approximately \(3.5\times10^8\,M_\odot\) in B1933+503. The ΛCDM subhalo population is therefore the baseline for interpreting these observations.

Important parts of the picture remain theoretical. In particular, the subhalo mass function (SHMF) below approximately \(10^7\,M_\odot\) is an extrapolation, and lensing detections do not establish the particle nature of dark matter. A thermal-relic fuzzy axion-like condensate combined with stream heating is a theoretical composite model. It is over-constrained, and its simple thermal branch is effectively excluded.

## 2. Detailed Explanation
### Lensing signatures of substructure

A subhalo near a strong lens’s critical curve can perturb image positions, fluxes, and time delays. Relevant observational channels include:

- **Flux-ratio anomalies:** Substructure can alter the relative brightnesses of multiple images of a compact source. Baryonic structure and stellar microlensing can also contribute, so attribution requires marginalizing over these effects. Xu et al. (2015, arXiv:1307.4220) discuss the ability of a standard CDM subhalo population to reproduce observed anomaly amplitudes within uncertainties.
- **Direct image-position perturbations:** A low-mass perturber can distort a lensed image or Einstein ring. A reported example is a subhalo of \(m\simeq3.51^{+2.35}_{-1.07}\times10^8\,M_\odot\) in JVAS B1933+503 (Vegetti et al.).
- **Einstein-ring distortions and time delays:** Perturbers can distort arcs and, in suitable future observations, may affect the time delays of strongly lensed gravitational-wave signals (Liao et al. 2018, *ApJ* 867, 69).

These observations support the presence of dark substructure; they do not, on their own, uniquely determine its particle physics.

### Fuzzy dark matter and thermal populations

For an ultralight scalar of mass \(m_\phi\), wave effects introduce a de Broglie scale that depends on the particle mass and velocity. Fuzzy-dark-matter (FDM) models can suppress structure below a characteristic scale. The relevant bounds summarized in the approved assessment are:

- GD-1 stream gaps: \(m_\phi\gtrsim2.4\times10^{-20}\,\mathrm{eV}\) (Banik 2021).
- Lyman-\(\alpha\): \(m_\phi\gtrsim2\times10^{-20}\,\mathrm{eV}\).
- Granular heating: approximately \(m_\phi\gtrsim10^{-21}\)–\(10^{-20}\,\mathrm{eV}\).

The granular-heating bounds are provisional. Their interpretation is subject to systematics involving soliton motion, stellar self-gravity, and tidal suppression (Eberhardt 2025).

A thermally populated ultralight scalar behaves as dark radiation or hot dark matter rather than automatically supplying the desired cold fuzzy-dark-matter population. Amin & Mirbabayi (2022) give a lower mass bound of approximately \(10^{-19}\,\mathrm{eV}\) for this thermal population. The simple thermal branch is therefore effectively excluded in the comparison summarized here.

## 3. Mathematical Framework
### Subhalo lensing

In the thin-lens approximation, the lens equation including substructure is

\[
\boldsymbol\beta
=
\boldsymbol\theta
-
\boldsymbol\alpha_0(\boldsymbol\theta)
-
\sum_j \boldsymbol\alpha_{\rm sub}^{(j)}(\boldsymbol\theta),
\]

where \(\boldsymbol\beta\) and \(\boldsymbol\theta\) are the source and image angular positions, and \(\boldsymbol\alpha_0\) is the smooth lens deflection. For a point-mass perturber,

\[
\boldsymbol\alpha_{\rm sub}^{(j)}(\boldsymbol\theta)
=
\frac{4Gm_j}{c^2}
\frac{\boldsymbol\theta-\boldsymbol\theta_j}
{\lvert\boldsymbol\theta-\boldsymbol\theta_j\rvert^2}.
\]

**Corrected scale estimate:** For a \(10^8\,M_\odot\) subhalo at a kpc-scale impact parameter, \(4Gm/(c^2D)\) is approximately \(1.9\times10^{-8}\) rad, or about \(4\) milliarcseconds. The previously quoted value of \(1.9\times10^{-11}\) rad, or about \(4\) microarcseconds, is too small by a factor of roughly \(10^3\).

A commonly used SHMF form is

\[
\frac{dn}{dm}
=
A\,m^{-\alpha}
\exp\!\left[-\left(\frac{m}{m_{\rm cut}}\right)^\beta\right],
\qquad \alpha\simeq1.9.
\]

This form is model-dependent. The existence of lensing substructure is empirically supported, but the low-mass extrapolation below approximately \(10^7\,M_\odot\) is not directly established by current observations.

### Ultralight-scalar wavelength

In natural units,

\[
\lambda_{\rm dB}=\frac{2\pi}{m_\phi v}.
\]

For \(m_\phi=10^{-18}\,\mathrm{eV}\) and \(v=250\,\mathrm{km\,s^{-1}}\), the velocity ratio is \(v/c\simeq8.33\times10^{-4}\). This gives a wavelength of approximately \(0.048\,\mathrm{pc}\). The \(0.16\,\mathrm{pc}\) value used in the earlier example follows from an incorrect conversion, \(v/c=2.5\times10^{-4}\), and should not be used for this velocity.

### Items requiring reconciliation or exclusion

- The ULDM Jeans-cutoff scaling is inconsistent between the reports: one gives \(M_{\rm cut}\propto m^{-3/2}\), while another gives an approximately \(m^{-1/3}\)-like form. These scalings must be reconciled before either is used quantitatively.
- The heating-rate scaling also needs clarification: \(\Gamma\propto m^{-1}\) in one presentation conflicts with an \(m^{-2}\) dependence stated elsewhere.
- The thermal-relic abundance expression labeled E1 is dimensionally suspect and physically inapplicable to ultralight bosons. It is not used here as a quantitative result.

## 4. Skeptical Perspectives & Alternative Hypotheses
### What is supported, and what remains theoretical

The empirical baseline is ΛCDM subhalo lensing: dark substructure is supported by lensing observations, including flux-ratio anomalies and the reported B1933+503 perturber. By contrast, the SHMF extrapolation below approximately \(10^7\,M_\odot\) and the underlying particle nature remain theoretical.

### Observational tensions and systematics

- **Flux-ratio interpretation:** The anomaly sample is limited, and baryonic structure and stellar microlensing can contribute. The inferred subhalo population is consequently sensitive to systematics and modeling assumptions.
- **\(S_8\) tension:** The discrepancy between weak-lensing and Planck-era ΛCDM determinations is approximately \(2.5\)–\(2.9\sigma\), depending on the error treatment. It is an independent clustering tension, not a direct disproof of the lensing detections.
- **Stream-heating bounds:** Granular-heating constraints are provisional because of soliton motion, stellar self-gravity, and tidal-suppression uncertainties.
- **Missing data:** \(f\sigma_8(z)\) redshift-space-distortion data are absent from both supporting reports.

### Comparative verdict

ΛCDM subhalo lensing is the empirically grounded baseline. A thermal-relic fuzzy axion-like condensate with stream heating is a theoretical composite that is over-constrained; its simple thermal branch is effectively excluded. A thermally populated ultralight scalar instead behaves as dark radiation or hot dark matter, with Amin & Mirbabayi (2022) giving a lower mass bound of about \(10^{-19}\,\mathrm{eV}\).

## 5. Verification & Skeptic's Notes
**Skeptic Verification Score:** 5/5.

**Math status:** [MATH_CONSISTENT] (3/4). The audit found no inconsistent equations and no invalid derivation steps. Its 35 UNDECIDABLE equations arise from undeclared auxiliary symbols—including \(A\), \(\theta\), \(F_i\), and \(a\)—rather than equation mismatches.

Corrections and qualifications applied in this document:

1. The subhalo deflection example is corrected from approximately \(4\,\mu\)as to approximately \(4\) mas for the stated \(10^8\,M_\odot\), kpc-scale example.
2. The de Broglie example is recomputed using \(250\,\mathrm{km\,s^{-1}}/c\simeq8.33\times10^{-4}\). The resulting value is approximately \(0.048\) pc; \(0.16\) pc uses an incorrect velocity conversion.
3. The thermal-relic abundance formula is not used as a quantitative result because it is dimensionally suspect and physically inapplicable to ultralight bosons.
4. The 35 UNDECIDABLE equations are attributed to undeclared auxiliary symbols, not mismatches.
5. The math report’s header names a different concept—gravitational-wave sirens and \(H_0\)—but its audit covers the equations in the subhalo-lensing and ULDM reports.
6. The \(S_8\) tension is reported as \(2.5\)–\(2.9\sigma\), depending on error treatment.
7. The inconsistent ULDM Jeans-cutoff scalings require reconciliation.
8. The conflicting \(\Gamma\propto m^{-1}\) and \(m^{-2}\) heating scalings require clarification.
9. \(f\sigma_8(z)\) redshift-space-distortion data are missing from both reports.

The report’s detailed mathematical audit is reproduced in Section 9. Its de Broglie numerical benchmark reflects the original incorrect velocity conversion; the corrected computation above takes precedence for this document’s applied result.

## 6. Visual Representation
![Gravitational-Wave Sirens vs Electromagnetic Distance Ladders in Resolving the Hubble Constant: Testability via Standard-Siren Luminosity Distances, Cepheid/TRGB Calibration, and CMB Sound-Horizon Priors](../images/gemini_20261207011340_0.webp)

*The supplied visual is labeled for a standard-siren and distance-ladder topic; it is not a direct illustration of subhalo lensing.*

## 7. Related Concepts
- Strong gravitational lensing and flux-ratio anomalies
- Dark-matter subhalo mass functions
- Cold dark matter (CDM) and warm dark matter (WDM)
- Fuzzy or ultralight dark matter (FDM/ULDM)
- Stellar-stream gaps and dynamical heating
- Weak-lensing \(S_8\) measurements and redshift-space distortions

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** Gravitational-Wave Sirens vs Electromagnetic Distance Ladders in Resolving the Hubble Constant: Testability via Standard-Siren Luminosity Distances, Cepheid/TRGB Calibration, and CMB Sound-Horizon Priors  
**Math Score:** 3/4  
**Math Status:** [MATH_CONSISTENT]  
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=0; UNDECIDABLE=35; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=1

*(Note: the provided context consists of two supporting reports — ΛCDM subhalo lensing and thermal-relic fuzzy/ULDM dark matter — rather than a standard-siren H₀ report; the audit below covers the equations actually present.)*

### Conventions & Validity Audit
- **Metric signature:** $(-,+,+,+)$ declared in both sections, consistent with the crew baseline; the weak-field metric $g_{\mu\nu}=\eta_{\mu\nu}+2\Phi/c^2\,\delta_{\mu\nu}$ is convention-consistent.
- **Planck mass:** reduced $M_{\rm Pl}=(8\pi G)^{-1/2}=2.435\times10^{18}$ GeV correctly distinguished from $m_{\rm Pl}=1.221\times10^{19}$ GeV; no mixing detected.
- **Unit basis:** natural units for particle physics ($m_\phi$, $\lambda_{\rm dB}$, $T_{\rm osc}$), explicitly declared SI (M⊙, kpc, arcsec, km/s) for astrophysical observables — coherent.
- **Symbol table:** present in both reports (11 symbols machine-read; 35 equations remained UNDECIDABLE because symbols A, θ, α₀, α_sub, θ_j, F_i, a, ⊙ were not declared — these are angular quantities, fluxes, and the scale factor with self-evident dimensions, but formally UNDECIDABLE is retained).
- **Validity domains:** correctly partitioned [GENERAL] (lens equation, flux-ratio statistic, growth-factor dependence, wave-interference heating structure) vs [MODEL-DEPENDENT] (SHMF normalization/slope, cutoff mass, annihilation boost, relic abundance). The variable-w(a) pitfall of the baseline does not arise; no continuity integral is miswritten.

### Equations Extracted
E1: $\boldsymbol\beta=\boldsymbol\theta-\boldsymbol\alpha_0-\sum_j\boldsymbol\alpha_{\rm sub}^{(j)}$, with $\boldsymbol\alpha_{\rm sub}^{(j)}=\frac{4Gm_j}{c^2}\frac{\boldsymbol\theta-\boldsymbol\theta_j}{|\boldsymbol\theta-\boldsymbol\theta_j|^2}$  
E2: $R_{\rm cusp}=\frac{F_i+F_j+F_k}{|F_i|+|F_j|+|F_k|}$  
E3: $\frac{dn}{dm}=A\,m^{-\alpha}e^{-(m/m_{\rm cut})^\beta}$, $\alpha\simeq1.9$  
E4: $\lambda_{\rm dB}=2\pi/(m_\phi v)$; $m_{\rm cut}\propto m_{\rm WDM}^{-1.15}$; $k_J=(16\pi G a^2\rho m_\phi^2/\hbar^2)^{1/4}$  
E5: $dn/dm(a)\propto D_+^2(a)P(k_{\rm sub})$; $S_8\equiv\sigma_8(\Omega_m/0.3)^{0.5}$  
E6: $\Omega_\phi h^2\simeq1.07\times10^9\,x_f^{-1}(\sqrt{g_*}M_{\rm Pl}\langle\sigma v\rangle)^{-1}(m_\phi/{\rm GeV})$; $T_{\rm osc}\simeq\sqrt{m_\phi M_{\rm Pl}}$  
E7: Schrödinger–Poisson pair $i\hbar\partial_t\psi=-\frac{\hbar^2}{2m_\phi}\nabla^2\psi+m_\phi\Phi\psi$, $\nabla^2\Phi=4\pi G m_\phi|\psi|^2$  
E8: $\Gamma\sim G^2(4\pi/3)^2\rho^2R^2\lambda_{\rm dB}/\sigma$  
E9: $V(\phi)=\frac12 m_\phi^2\phi^2$; $\rho_\phi=\frac12(\dot\phi^2+m_\phi^2\phi^2)$

### Dimensional Consistency
Per the automated pre-check (Symbol Table passed): 5 equations verified CONSISTENT/DIMENSIONLESS (e.g., E2 flux ratio and E5 $S_8$ are dimensionless; $V(\phi)$ at [E]⁴; $\rho_\phi$ at [E]⁴; $\lambda_{\rm dB}$ at [E]⁻¹); 35 UNDECIDABLE purely due to undeclared auxiliary symbols (A, θ, F_i, a, ⊙, α_sub) — none flagged INCONSISTENT. Manual spot checks: E1's deflection formula $4Gm/c^2$ has dimension length (rad ≙ dimensionless in natural units) ✓; $k_J$ combines $[G\rho m_\phi^2]= [E]^4$ under a fourth root → [E] ✓; E8 $\Gamma\sim G^2\rho^2R^2\lambda_{\rm dB}/\sigma$ → [E]⁻⁴·[E]⁸·[E]²·[E]⁻¹/[E] = [E]⁴ = (velocity)²/time in SI ✓. The derivation verifier found T_osc = √(m_φ M_Pl), dust-like post-oscillation redshifting, and λ_dB = 2π/(m_φ v) all structurally sound (STEP_ASSUMED = physical-law status, STEP_INVALID = 0; limits verified).

### Dismissed Dimension Flags
None — no DIMENSION_FLAG was raised by the tools.

### Topological Analysis
The topology classifier returned generic homotopy/fiber-bundle/characteristic-class signatures, but on inspection these are **false positives**: the reports contain no fiber bundles, homotopy groups, Chern classes, or topological defects. The physics is thin-lens GR, N-body mass functions, and Schrödinger–Poisson wave mechanics — **not topological**. No topological claim is made or relied upon, so this is a non-issue for integrity. (The one legitimately topological-flavored item — axion cosmic-string/domain-wall defect decay — is only mentioned as an alternative production channel, not used mathematically.)

### Numerical Benchmarks
- **S₈ tension (Planck vs KiDS-1000):** computed 2.6745σ, Δχ² = 7.15 — matches the claimed 2.67σ / 7.15 ✓.
- **S₈ (Planck vs DES-Y3):** 0.832±0.013 vs 0.776±0.017 → 2.62σ, consistent with the stated 2.62σ ✓.
- **H₀ tension:** 73.04±1.04 vs 67.36±0.54 → 4.847σ, Δχ² = 23.49 — matches claimed 4.85σ / ≈23.5 ✓.
- **de Broglie wavelength worked example (E5):** $\lambda_{\rm dB}=2\pi\times1.97327\times10^{-7}$ m·eV / (10⁻¹⁸ eV × 2.5×10⁻⁴) = 0.1607 pc — matches claimed 0.16 pc ✓ (CLAIM_VERIFIED).
- **Subhalo deflection worked example (E1):** **CLAIM_MISMATCH.** For a 10⁸ M⊙ perturber with kpc-scale impact parameter, $4Gm/c^2/D = 1.91\times10^{-8}$ rad ≈ **4 milli-arcsec**, not the claimed $1.9\times10^{-11}$ rad ≈ 4 μas (ratio ≈ 10³). The order-of-magnitude label "milli- to micro-arcsecond" survives, but the specific quoted number and the "4 μas" figure are off by ~10³. This is a numerical-reporting error in a worked example, not a structural equation error.

### Assessment
All extracted governing equations (lens equation, SHMF, Schrödinger–Poisson system, Jeans cutoff, relic-abundance and heating formulas) are dimensionally coherent with the declared (-,+,+,+)/natural-unit conventions, with zero INCONSISTENT verdicts and zero invalid derivation steps; the 35 UNDECIDABLE equations stem solely from undeclared auxiliary symbols, not from mismatches. The key worked numerical claims (S₈ 2.67σ/Δχ²=7.15, H₀ 4.85σ/Δχ²≈23.5, λ_dB = 0.16 pc at m_φ = 10⁻¹⁸ eV) are calculator-verified, but the subhalo deflection-scale example (4 μas vs the correct ~4 mas) is a genuine factor-~10³ arithmetic error that should be corrected. With no structural flaws, the report earns 3/4 and [MATH_CONSISTENT].
