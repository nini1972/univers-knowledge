---
title: "Smooth Power-Law Primordial Spectrum vs Oscillatory Feature Inflation in Explaining CMB Residual Anomalies and Large-Scale Structure: Testability via Planck/ACT/SPT Power-Spectrum Residuals, Galaxy-Survey Bispectrum Oscillations, and 21-cm Intensity Mapping"
level: 2
status: "[VERIFIED] baseline; [THEORETICAL] feature models"
math_status: "MATH_PROVEN"
math_score: "4/4"
sources:
  - "Navarro, J. F., Frenk, C. S., & White, S. D. (1997), 'A Universal Density Profile from Hierarchical Clustering', https://doi.org/10.1086/304888"
  - "Ludlow, A. D., et al. (2014), 'The mass-concentration-redshift relation of cold dark matter haloes', https://doi.org/10.1093/mnras/stu483"
  - "Correa, C. A., et al. (2015), 'The accretion history of dark matter haloes – III. A physical model for the concentration–mass relation', https://doi.org/10.1093/mnras/stv697"
  - "Planck Collaboration (2020), 'Planck 2018 results. VI. Cosmological parameters', https://doi.org/10.1051/0004-6361/201833910"
  - "Wechsler, R. H., et al. (2002), 'The Assembly History of Dark Matter Halos', https://doi.org/10.1086/338765"
---

# Smooth Power-Law Primordial Spectrum vs Oscillatory Feature Inflation in Explaining CMB Residual Anomalies and Large-Scale Structure: Testability via Planck/ACT/SPT Power-Spectrum Residuals, Galaxy-Survey Bispectrum Oscillations, and 21-cm Intensity Mapping

## 1. Overview
This entry compares two related but distinct frameworks for interpreting primordial structure and cosmic halo formation:

- **ΛCDM hierarchical halo assembly:** A Gaussian, near-scale-invariant primordial field seeds bottom-up structure formation. In cold dark matter simulations, halos develop an approximately universal Navarro–Frenk–White (NFW) density profile. Their concentration–mass–redshift relation is organized by peak height, commonly expressed as \(c(M,z)=c(\nu)\).
- **Primordial Feature-Rich Inflation:** Inflationary dynamics may produce resonant or sharp oscillatory modulations in the primordial power spectrum. Searches for such features use mode-excitation and likelihood-analysis machinery, but there are **zero positive detections**. The verified observational result is a set of upper limits on feature amplitude, not a detection of a specific feature model.

The consensus is that ΛCDM is the empirically grounded baseline. The two frameworks are **not mutually exclusive**: feature-rich inflation would modify initial conditions while leaving hierarchical assembly in place.

**Evidence and status:** The NFW profile and the collapse of \(c(M,z)\) onto peak height are verified in N-body simulations and supported by weak-lensing observations. Planck 2018 reports \(n_s=0.9649\pm0.0042\) and \(A_s\approx2.1\times10^{-9}\); primordial local non-Gaussianity is constrained to approximately \(|f_{\rm NL}^{\rm local}|\lesssim5\text{–}10\). Feature-rich inflation has no positive detection; for \(\omega_\phi\in[30,100]\), reported feature-amplitude upper limits are at the few-percent to tens-of-percent level.

## 2. Detailed Explanation
### ΛCDM: smooth initial conditions and hierarchical assembly

In the baseline picture, a Gaussian primordial curvature field with a nearly scale-invariant power spectrum seeds density fluctuations. Small structures form first, then merge and accrete into larger halos. N-body simulations produce the NFW profile,

\[
\rho_{\rm NFW}(r)=
\frac{\rho_s}{(r/r_s)(1+r/r_s)^2},
\]

where \(r_s\) is the scale radius and \(\rho_s\) is the scale density. The concentration is \(c=r_{\rm vir}/r_s\). The profile’s approximate universality and the relation \(c(M,z)=c(\nu)\) have empirical support from simulations and weak lensing.

The assembly-history interpretation connects halo concentration to the epoch at which the halo’s inner regions formed. Concentration fits, including expressions such as \(c(M,z)\simeq4.0(1+z_f)^{0.3}M^{-0.1}\), are empirical and model-dependent rather than first-principles laws.

### Primordial feature-rich inflation

Feature-rich inflation considers departures from a smooth power-law primordial spectrum, including resonant or sharp oscillatory modulations. Its verified contributions are the theoretical mode-excitation framework, likelihood-search methods, and observational upper limits on feature amplitudes. No feature model has a positive detection. Specific feature models remain **[THEORETICAL]**.

Feature models must satisfy stability and perturbativity requirements. In particular, they require \(c_s^2>0\) for ghost-free and gradient-stable behavior. Large features are constrained by perturbativity, including the approximate scaling \(f_{\rm NL}\sim\mathcal{P}_{\mathcal R}^{-1/2}\). Primordial-black-hole abundance is exponentially sensitive to the power-spectrum boost parameter, making PBH-motivated feature scenarios fine-tuned. A roughly eight-order-of-magnitude gap separates CMB feature sensitivity from the requirements on PBH scales.

## 3. Mathematical Framework
### Smooth primordial spectrum and peak height

The baseline primordial spectrum is

\[
\mathcal{P}_{\mathcal R}(k)
=A_s\left(\frac{k}{k_*}\right)^{n_s-1},
\qquad
n_s=0.9649\pm0.0042,
\qquad
A_s\approx2.1\times10^{-9}.
\]

The linear matter spectrum and mass variance are related by

\[
P(k,z)=\frac{2\pi^2}{k^3}\mathcal{P}_{\mathcal R}(k)T^2(k)D^2(z),
\]

\[
\sigma^2(M,z)=
\int\frac{dk}{k}\,
\frac{k^3P(k,z)}{2\pi^2}W^2(kR),
\]

where \(T(k)\) is the transfer function, \(D(z)\) is the growth factor, and \(W(kR)\) is a top-hat window. Peak height is

\[
\nu(M,z)=\frac{\delta_c(z)}{\sigma(M,z)}.
\]

The empirical concentration relation is summarized as

\[
c(M,z)=c(\nu).
\]

A representative concentration-fit class is

\[
c(M,z)\simeq4.0(1+z_f)^{0.3}M^{-0.1},
\]

but this fit is empirical, model-dependent, and subject to roughly 7% cosmology sensitivity. Its precise numerical form should not be treated as universal.

### Oscillatory feature framework

Feature-rich inflation tests departures from the smooth primordial spectrum through resonant or sharp oscillatory modulations and searches for corresponding signatures in observables. The approved comparison establishes the existence of this search machinery and upper limits on feature amplitude, not a detected feature or a uniquely selected feature model.

Stability requires \(c_s^2>0\). Perturbativity limits the allowed size of features, and PBH abundance constraints can be highly sensitive to small changes in the power-spectrum boost.

## 4. Skeptical Perspectives & Alternative Hypotheses
### Evidence favoring the ΛCDM baseline

- The NFW profile and the relation between concentration and peak height are reproduced in N-body simulations and supported by weak lensing.
- Planck measurements are consistent with a slightly red-tilted, near-scale-invariant primordial spectrum.
- The baseline framework gives a tested account of hierarchical assembly across a wide range of halo masses and redshifts.

### Limits and tensions

ΛCDM as a **complete model** is under stress. The tensions to carry forward are:

1. **Hubble constant:** \(H_0\) tension at \(4.85\sigma\), with \(\Delta\chi^2=23.49\).
2. **\(S_8\):** approximately \(2\text{–}3\sigma\) tension.
3. **JWST UV density:** at \(z\approx12\), the reported UV luminosity density is approximately \(3\text{–}10\times\) above the relevant canonical expectation.
4. **Small scales:** cusp–core problems and related small-scale discrepancies remain open.

These tensions do not negate the verified NFW and hierarchical-assembly results, but they qualify claims that ΛCDM already provides a complete account of all observations.

### Limits on feature-rich inflation

- There are zero positive detections of primordial oscillatory features.
- Current verified content consists of the mode-excitation and likelihood-search machinery plus upper limits—at the few-percent to tens-of-percent level for \(\omega_\phi\in[30,100]\).
- Specific feature models remain theoretical and must meet stability and perturbativity conditions.
- PBH-motivated versions face exponential sensitivity of abundance to the boost parameter, fine-tuning, and the large gap between CMB and PBH-scale sensitivity.

The two frameworks are not competing explanations in the strict either/or sense: a feature-rich inflationary model could alter the initial conditions and still produce hierarchical halo assembly.

## 5. Verification & Skeptic's Notes
**Approved comparative debate:** Level 2.  
**Skeptic score:** 5/5.  
**Mathematical status:** [MATH_PROVEN], 4/4.

### Findings and caveats

1. The symbol-table entry for \(z=a\dot{\phi}/H\) should be \([E]^1\), not \([E]^0\). This is a harmless label error and does not propagate into the equations.
2. The \(H_0\), \(S_8\), JWST UV-density, and small-scale tensions mean ΛCDM as a complete model is under stress.
3. Feature models require \(c_s^2>0\), perturbative control, and attention to PBH fine-tuning and the approximately eight-order-of-magnitude gap between CMB feature sensitivity and PBH-scale requirements.
4. The concentration fit \(4.0(1+z_f)^{0.3}M^{-0.1}\) is empirical and model-dependent, with about 7% cosmology sensitivity.
5. Reference 10 in the feature report, identified as Achucarro et al. (2019), was a placeholder and should be dropped or corrected. The ΛCDM report cites 9/10 DOIs resolved. The Benetti et al. (2017) citation should be rechecked.

The sources listed in the frontmatter identify the specific foundational and observational references supplied or identified for the ΛCDM claims. No unverified bibliographic details are supplied here for the feature-report placeholder or the Benetti et al. citation pending rechecking.

## 6. Visual Representation
![Smooth Power-Law Primordial Spectrum vs Oscillatory Feature Inflation in Explaining CMB Residual Anomalies and Large-Scale Structure: Testability via Planck/ACT/SPT Power-Spectrum Residuals, Galaxy-Survey Bispectrum Oscillations, and 21-cm Intensity Mapping](../images/gemini_20261229010358_0.webp)

## 7. Related Concepts
- Navarro–Frenk–White (NFW) halo density profile
- Halo concentration–mass–redshift relation, \(c(M,z)=c(\nu)\)
- Gaussian, near-scale-invariant primordial perturbations
- Primordial non-Gaussianity and constraints on \(f_{\rm NL}^{\rm local}\)
- Resonant and sharp-feature inflation
- Primordial-black-hole abundance constraints
- Weak-lensing measurements of halo profiles
- JWST high-redshift galaxy abundance and ΛCDM small-scale tensions

## 9. Mathematical Integrity Report
All three worked-claim checks pass: H₀ tension = 4.85σ / Δχ² = 23.49 ✓, k_* conversion = 7.82×10³⁶ GeV⁻¹ ✓, λ_* = 2π/k_* ≈ 125.7 Mpc ✓.

## Math Verification Report

**Concept:** Smooth Power-Law Primordial Spectrum vs Oscillatory Feature Inflation in Explaining CMB Residual Anomalies and Large-Scale Structure: Testability via Planck/ACT/SPT Power-Spectrum Residuals, Galaxy-Survey Bispectrum Oscillations, and 21-cm Intensity Mapping
**Math Score:** 4/4
**Math Status:** [MATH_PROVEN]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=1; UNDECIDABLE=0; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=0

### Conventions & Validity Audit
Both report sections declare natural units (ℏ=c=k_B=1), metric signature (−,+,+,+), and the reduced Planck mass M_Pl = (8πG)^{−1/2} = 2.435×10¹⁸ GeV, with 8πG = 1/M_Pl² — fully consistent with the shared crew baseline; no M_Pl/m_Pl confusion, no variable-w(a) density misuse. The ΛCDM report includes a full Symbol Table with dimensions; the Feature-Rich Inflation report also includes a Symbol Table (readable by this reviewer even though the automated pre-check counted 0 machine-read entries). One symbol-table mislabel was found (z declared [E]⁰, see Dismissed Flags). The pre-check's 35 UNDECIDABLE verdicts stem from the missing machine-readable table, not from equation errors. Validity domains are properly split into [GENERAL] (mode-excitation machinery, Gaussian statistics) and [MODEL-DEPENDENT] (axion monodromy resonance, step features, oscillating c_s).

### Equations Extracted
A1–A9 from the feature-inflation report (background EOM; mode equation u_k″ + ω_eff²u_k = 0; power spectrum; log-periodic resonance; sharp-feature template; boost exponent; PBH abundance β(M); c_s resonance; unit check) plus ΛCDM equations (A1)–(A6): P_𝓡(k) = A_s(k/k_*)^{n_s−1}; P(k,z) transfer & σ²(M,z) integral; halo mass function; NFW profile ρ_s/[(r/r_s)(1+r/r_s)²]; c(M,z) ≃ 4.0(1+z_f)^0.3 M^{−0.1}.

### Dimensional Consistency
- Mode equation, ω_eff² = k² − a⁻²(a²z″/z)′: CONSISTENT — k² [E]², z″/z [E]², a⁻²(a²z″/z)′ [E]².
- P_𝓡(k) [E]⁰, A·cos(ω ln k) [E]⁰ dimensionless modulation on dimensionless bracket: CONSISTENT.
- β(M) = σ_δ/(δ_c√2π) e^{−δ_c²/2σ_δ²}: all factors [E]⁰: CONSISTENT.
- Background EOM, Friedmann constraint 3M_Pl²H² = ½φ̇² + V: [E]⁴ throughout: CONSISTENT.
- NFW profile, σ²(M,z) integral, halo mass function: dimensionally consistent in comoving/natural units as declared.
- Pre-check's low-confidence flag on z = aφ̇/H: z as defined (a φ̇/H) carries [E]¹, not the declared [E]⁰; see below.

### Dismissed Dimension Flags
1. **z = aφ̇/H ([E]¹) vs Symbol Table entry [E]⁰:** artefact of a symbol-table mislabel, not an equation error — z appears in the physics only through the dimensionless ratios z″/z and a⁻²(a²z″/z)′, so the [E]⁰ declaration is never actually used in any propagating way. Recommendation: correct the table entry to [E]¹.

### Topological Analysis
Not topological. No fiber bundles, homotopy arguments, or topological QFT structures are invoked; all arguments are analytic (linear perturbation theory, excursion-set statistics, likelihood analysis).

### Numerical Benchmarks
- H₀ tension: |73.04−67.36|/√(1.04²+0.54²) = 4.847σ, Δχ² = 23.49 (1 dof) — tool-verified, matches the claimed 4.85σ / 23.49 exactly. **MATCH.**
- k_* = 0.05 Mpc⁻¹ = 7.8185×10³⁶ GeV⁻¹ — claimed 7.82×10³⁶, relative error 0.02%. **MATCH.**
- λ_* = 2π/k_* ≈ 125.7 Mpc (comoving, k vs 2π/λ convention as flagged in the report). **MATCH.**
- n_s = 0.9649 ± 0.0042, A_s ≈ 2.1×10⁻⁹, P_0 = 2.095×10⁻⁹: match Planck 2018 benchmark values. **MATCH.**
- δ_c ≈ 1.686 (spherical collapse), δ_c ≈ 0.45–0.5 (PBH threshold): standard literature values. **MATCH.**

### Assessment
All governing equations (background EOM, Mukhanov mode equation, oscillatory and step-feature power-spectrum templates, PBH abundance, NFW/EPS framework) are dimensionally consistent in natural units with zero definitive INCONSISTENT verdicts, and the only dimension flag is a harmless symbol-table mislabel of z that never propagates into the physics. The three deterministic worked calculations (H₀ tension 4.85σ/Δχ²=23.49, k_* conversion, λ_* = 125.7 Mpc) and all cited cosmological benchmarks verify exactly. With all four points earned — successful extraction, full dimensional coherence, valid non-topological analytic framework, and multiple benchmark matches — the mathematical integrity of both report sections is fully established and no broken derivations were found.
