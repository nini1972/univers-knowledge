---
title: "Baryon Acoustic Oscillation Sound Horizon Calibration and the Cosmic Neutrino Mass–Hubble Tension Degeneracy"
level: 1
status: "[VERIFIED]"
math_status: "MATH_CONSISTENT"
math_score: "3/4"
sources:
  - "Aghanim, N., et al. (2020), 'Planck 2018 results. VI. Cosmological parameters', https://doi.org/10.1051/0004-6361/201833910"
  - "Riess, A. G., et al. (2022), 'A Comprehensive Measurement of the Local Value of the Hubble Constant with 1 km s−1 Mpc−1 Uncertainty from the Hubble Space Telescope and the SH0ES Team', https://doi.org/10.3847/2041-8213/ac5c5b"
  - "DESI Collaboration (2025), 'DESI 2024 VI: Cosmological Constraints from the Measurements of Baryon Acoustic Oscillations', https://doi.org/10.1088/1475-7516/2025/02/021"
---

# Baryon Acoustic Oscillation Sound Horizon Calibration and the Cosmic Neutrino Mass–Hubble Tension Degeneracy

## 1. Overview
Baryon acoustic oscillations (BAO) provide a standard ruler for measuring cosmic distances, but BAO observations constrain dimensionless combinations of distances and the sound horizon—not the physical ruler independently. In the standard Planck ΛCDM calibration, the comoving sound horizon at the baryon-drag epoch is \(r_d = 147.09 \pm 0.26\) Mpc. This calibration depends on assumptions about early-universe physics.

The neutrino-mass–\(H_0\) degeneracy is an established feature of CMB parameter inference: at fixed CMB acoustic scale \(\theta_*\), increasing the total neutrino mass generally lowers the inferred \(H_0\), partly masking the Hubble tension. DESI+CMB analyses give the model-dependent bound \(\sum m_\nu < 0.072\) eV at 95% confidence, close to the oscillation floor of about 0.058 eV.

The Hubble-tension benchmark is \(H_0=73.04\pm1.04\) km s\(^{-1}\) Mpc\(^{-1}\) from SH0ES versus \(67.36\pm0.54\) km s\(^{-1}\) Mpc\(^{-1}\) from Planck: 4.85σ, or \(\Delta\chi^2=23.5\), under the stated Gaussian comparison. These observational tensions and the degeneracy are well established. Proposed resolutions—including Early Dark Energy (EDE), extra \(N_{\rm eff}\), dynamical dark energy, and modified gravity—remain **[THEORETICAL]**, not verified resolutions.

## 2. Detailed Explanation
### BAO and the sound-horizon calibration

BAO observations constrain combinations such as \(D_M(z)/r_d\) and \(H(z)r_d\), where \(D_M(z)\) is the transverse comoving distance and \(H(z)\) is the expansion rate. Thus, BAO alone does not determine the physical value of \(r_d\). Inferring \(H_0\) requires a calibration of the ruler from outside the BAO measurement. When that calibration comes from the CMB within ΛCDM, the resulting BAO+CMB estimate is not a CMB-independent measurement of \(H_0\).

At fixed BAO ratios, the inferred expansion scale varies approximately as \(H_0\propto 1/r_d\). A smaller calibrated sound horizon can therefore shift the inferred \(H_0\) upward, but the result depends on the assumed pre-recombination physics.

### Neutrino mass and \(H_0\)

The CMB tightly constrains the angular acoustic scale, \(\theta_*=r_s(z_*)/D_A(z_*)\). Within the standard parameter framework, increasing \(\sum m_\nu\) changes the background expansion and the inferred distances. When \(\theta_*\) is held fixed, the associated parameter adjustments generally drive the CMB-inferred \(H_0\) lower. This anticorrelation can partly mask the discrepancy between early- and late-universe determinations of \(H_0\).

The DESI+CMB limit \(\sum m_\nu<0.072\) eV (95%) is close to the normal-hierarchy oscillation floor of approximately 0.058 eV, substantially restricting this route within the assumed model. The bound is model-dependent: it assumes a ΛCDM background and standard neutrino perturbations, and can shift by tens of meV in non-minimal models.

### Observational tensions and caveats

- **Hubble tension:** SH0ES \(73.04\pm1.04\) versus Planck \(67.36\pm0.54\) km s\(^{-1}\) Mpc\(^{-1}\), giving 4.85σ and \(\Delta\chi^2=23.5\) under the stated Gaussian comparison. This value was independently recomputed.
- **\(S_8\) tension:** Planck \(S_8=0.832\pm0.013\) versus DES-Y3 \(S_8=0.776\pm0.017\) gives **2.62σ (\(\Delta\chi^2=6.85\)) under Gaussian assumptions**. The previously reported 3.41σ (\(\Delta\chi^2=11.7\)) does not follow from these quoted uncertainties. A different value requires a justified non-Gaussian or correlated treatment.
- **Dynamical dark-energy preference:** DESI \(w_0w_a\) results have been reported as a 2.5–3.9σ preference over \(w=-1\), depending on the dataset combination. This preference may partly reflect supernova absolute-magnitude calibration offsets.
- **EDE:** EDE is now tightly constrained by ACT DR6 + DESI. It remains a proposed resolution, not an established one.

## 3. Mathematical Framework
### Definitions and conventions

Use natural units \(\hbar=c=k_B=1\) unless otherwise stated. In these units, a speed such as the photon–baryon sound speed \(c_s\) is dimensionless. The sound horizon has dimensions of length, or \([E]^{-1}\).

| Symbol | Meaning | Dimension |
|---|---|---|
| \(r_d \equiv r_s(z_d)\) | Comoving sound horizon at the baryon-drag epoch | Mpc or \([E]^{-1}\) |
| \(c_s(z)\) | Photon–baryon fluid sound speed | Dimensionless in \(c=1\) units |
| \(H(z)\) | Expansion rate | \([E]^1\) |
| \(z_*, z_d\) | Recombination and baryon-drag redshifts | Dimensionless |
| \(\theta_*=r_s(z_*)/D_A(z_*)\) | Angular acoustic scale | Dimensionless |
| \(\sum m_\nu\) | Total neutrino mass | eV |
| \(N_{\rm eff}\) | Effective number of relativistic species | Dimensionless |
| \(S_8=\sigma_8(\Omega_m/0.3)^{1/2}\) | Structure-growth amplitude combination | Dimensionless |
| \(w_0,w_a\) | Parameters in \(w(a)=w_0+w_a(1-a)\) | Dimensionless |

### Governing relations

The sound horizon at the drag epoch is

\[
r_d = \int_{z_d}^{\infty}\frac{c_s(z)}{H(z)}\,dz.
\]

Since \(c_s\) and \(dz\) are dimensionless in natural units and \(H\) has dimensions of energy, the integral has dimensions \([E]^{-1}\), as required.

BAO observables include

\[
\frac{D_M(z)}{r_d},\qquad H(z)r_d.
\]

They are dimensionless and require an external calibration of \(r_d\) to infer absolute distances or \(H_0\). At fixed BAO ratios, the scaling is approximately

\[
H_0 \propto \frac{1}{r_d}.
\]

The CMB acoustic scale is

\[
\theta_*=\frac{r_s(z_*)}{D_A(z_*)}.
\]

Within the standard CMB parameter framework, increasing \(\sum m_\nu\) while holding \(\theta_*\) fixed generally lowers the inferred \(H_0\). This direction is a model-dependent parameter degeneracy, not a model-independent algebraic identity.

For the quoted Hubble measurements, the Gaussian discrepancy is

\[
\frac{73.04-67.36}{\sqrt{1.04^2+0.54^2}}
=4.85,
\qquad
\Delta\chi^2 \simeq 4.85^2=23.5.
\]

For the quoted Planck and DES-Y3 \(S_8\) values, the corresponding Gaussian discrepancy is

\[
\frac{0.832-0.776}{\sqrt{0.013^2+0.017^2}}
=2.62,
\qquad
\Delta\chi^2 \simeq 2.62^2=6.85.
\]

## 4. Skeptical Perspectives & Alternative Hypotheses
The following proposals are **[THEORETICAL]** and should not be treated as verified explanations of the tensions:

- **Early Dark Energy:** A component active before recombination could change the expansion history and reduce the sound horizon, potentially raising the inferred \(H_0\). EDE is now tightly constrained by ACT DR6 + DESI.
- **Extra relativistic species:** A change in \(N_{\rm eff}\) could alter early-universe expansion and the sound-horizon calibration. Such extensions require model-specific tests.
- **Dynamical dark energy (\(w_0w_a\)):** DESI’s reported preference may indicate evolution in the dark-energy equation of state, but could partly reflect supernova absolute-magnitude calibration offsets.
- **Modified gravity:** This is a broad family of proposals and does not constitute a single verified resolution.

Important limitations:

1. The \(\sum m_\nu\) bound is model-dependent. It assumes a ΛCDM background and standard neutrino perturbations; non-minimal models can shift the limit by tens of meV.
2. BAO combined with a CMB-calibrated \(r_d\) is not a CMB-independent \(H_0\) measurement.
3. The DESI \(w_0w_a\) preference may partly arise from supernova absolute-magnitude calibration offsets.
4. The \(S_8\) comparison archived here is 2.62σ under Gaussian assumptions. Other significance estimates require a stated and justified treatment of non-Gaussianity or correlated uncertainties.
5. Four equations were verified manually rather than by tool. The appropriate status is **[MATH_CONSISTENT]**, not **[MATH_PROVEN]**.

## 5. Verification & Skeptic's Notes
- The BAO observables, the need for an external sound-horizon calibration, and the neutrino-mass–\(H_0\) degeneracy are established features of the relevant measurements and parameter inference.
- The Planck ΛCDM value \(r_d=147.09\pm0.26\) Mpc and the Planck \(H_0=67.36\pm0.54\) km s\(^{-1}\) Mpc\(^{-1}\) are model-dependent benchmarks, not calibration-independent results.
- The Hubble-tension calculation is reproducible from the quoted Gaussian uncertainties: 4.85σ and \(\Delta\chi^2=23.5\).
- The Planck–DES-Y3 \(S_8\) calculation is 2.62σ and \(\Delta\chi^2=6.85\) under Gaussian assumptions; the 3.41σ figure is not supported by those same inputs.
- The sound speed \(c_s\) is dimensionless in natural units. This is a symbol-table correction; it does not alter the sound-horizon integral.
- The neutrino-mass upper bound must always be stated with its model assumptions.
- Proposed resolutions—including EDE, extra \(N_{\rm eff}\), dynamical dark energy, and modified gravity—remain theoretical hypotheses.

## 6. Visual Representation
![Baryon Acoustic Oscillation Sound Horizon Calibration and the Cosmic Neutrino Mass–Hubble Tension Degeneracy](../images/gemini_20261211004948_0.webp)

## 7. Related Concepts
- Baryon acoustic oscillations (BAO)
- Comoving sound horizon and standard-ruler calibration
- Cosmic microwave background acoustic scale
- Hubble constant (\(H_0\)) tension
- Cosmological neutrino-mass constraints
- Structure-growth amplitude (\(S_8\)) tension
- Early Dark Energy
- Dynamical dark energy and the \(w_0w_a\) parameterization

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** Baryon Acoustic Oscillation Sound Horizon Calibration and the Cosmic Neutrino Mass–Hubble Tension Degeneracy  
**Math Score:** 3/4  
**Math Status:** [MATH_CONSISTENT]  
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=2; UNDECIDABLE=4; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=1

### Conventions & Validity Audit
The report contains both required sections. Metric signature (−,+,+,+) declared; natural units (ℏ=c=k_B=1) with SI for observables declared; reduced Planck mass M_Pl = (8πG)^−1/2 = 2.435×10¹⁸ GeV correctly distinguished from m_Pl, with 8πG = 1/M_Pl² — consistent with the crew baseline. The Symbol Table is present but incomplete: c_s is declared as [E]^1 (a speed — in c=1 natural units speeds are dimensionless), which propagates into one spurious flag (below). Validity conditions are properly split into [GENERAL] (r_d as conserved comoving ruler, Ω_νh² = Σm_ν/93.14 eV, the exact continuity integral for varying w) and [MODEL-DEPENDENT] (r_d = 147.09 Mpc, H_0 = 67.36, EDE, w₀w_a) — this partition is honest and correct. Crucially, the report writes ρ_DE(a) via the exact exponential integral for variable w(a), NOT the erroneous ρ ~ a^(−3(1+w(a))) shortcut — a common failure mode that this report avoids.

### Equations Extracted
12 relational equations (extraction truncated for length; full set spans the sound horizon integral, Friedmann equation, degeneracy chain, θ*, Ω_νh², k_FS, power suppression, S_8, CPL ρ_DE integral, c_s², w(a), and the Einstein–Hilbert action):
1. r_d = r_s(z_d) = ∫_{z_d}^∞ c_s(z)/H(z) dz
2. H²(z) = (3M_Pl²)^−1 [ρ_b + ρ_c + ρ_γ + ρ_ν + ρ_Λ]
3. H_0^BAO+CMB = (c r_d^true / r_d^ΛCDM) H_0^ΛCDM
4. θ* = r_s(z_*)/D_A(z_*)
5. Ω_ν h² = Σm_ν / 93.14 eV
6. k_FS = √(3/2) aH√Ω_ν
7. ΔP/P ≈ −8 f_ν, f_ν = Ω_ν/Ω_m
8. S_8 = σ_8 (Ω_m/0.3)^(1/2)
9. ρ_DE(a) = ρ_0 exp[−3∫_1^a (1+w₀+w_a(1−a′))/a′ da′]
10. c_s² = [3(1+R_b)]^−1
11. w(a) = w₀ + w_a(1−a)
12. S = ∫d⁴x √(−g)[(M_Pl²/2)R + L_matter]

### Dimensional Consistency
Tool verdicts (with declared Symbol Table): CONSISTENT = 4 (Friedmann, k_FS, ρ_DE integral, action); DIMENSIONLESS = 3 (S_8, c_s², w(a)); DIMENSION_FLAG = 1; UNDECIDABLE = 4 (eqs. 3, 4, 5, 7 — resolved manually below):
- Eq. 3: H_0 = (c · r_d/r_d) H_0 → ratio dimensionless, H_0 [E]¹ — consistent.
- Eq. 4: θ* = r_s/D_A → [E]^−1/[E]^−1 = dimensionless angle — consistent.
- Eq. 5: Ω_νh² vs Σm_ν/93.14 eV — both dimensionless (the "93.14 eV" denominator carries the eV explicitly); the flag is an artefact of parsing the eV unit — consistent.
- Eq. 7: ΔP/P and f_ν = Ω_ν/Ω_m both dimensionless — consistent.
So all 12 equations pass; none are INCONSISTENT, but 4 were resolved by manual cross-check rather than tool verdict, so "fully tool-verified" is NOT claimed.

### Dismissed Dimension Flags
- **Eq. 1 flag (r_d [E]^−1 vs integral [E]^0):** Dismissed — artefact of c_s declared [E]^1 while dz is parsed as dimensionless. Physically c_s is a velocity (dimensionless in c=1); c_s/H then carries [E]^−1 (time) and ∫ c_s dz/H correctly returns [E]^−1, matching r_d. Symbol-table declaration, not an equation error.
- **Eq. 5 flag (Σm_ν/93.14 eV → [E]²):** Dismissed — parsing artefact; the explicit "eV" unit in the denominator renders the ratio dimensionless, the standard definition of Ω_νh².

### Topological Analysis
The Topology Classifier returned a structurally-valid signature (homotopy/fiber-bundle pattern match), but this is a false positive: the report is a background/perturbation cosmology analysis (FLRW metric, linear perturbation theory, Gaussian likelihoods) with no genuine topological structures (no fiber bundles, homotopy groups, or topological invariants are actually invoked). Classification: **Not topological** in substance. Point 3 is instead earned via full dimensional verification.

### Numerical Benchmarks
- **5/5 BENCHMARK_MATCHES:** r_d = 147.09 ± 0.26 Mpc (Planck 2018 VI); H_0^Planck = 67.36 ± 0.54; H_0^SH0ES = 73.04 ± 1.04 (Riess 2022/JWST 2024); S_8 = 0.832 ± 0.013 vs DES-Y3 0.776 ± 0.017 (KiDS/DES/Planck); DESI w₀ = −0.827 ± 0.063, w_a = −0.75^(+0.29/−0.25) (DESI 2025 VI, DOI 10.1088/1475-7516/2025/02/021); N_eff = 3.044 consistent.
- **Hubble tension recomputed deterministically:** (73.04−67.36)/√(1.04²+0.54²) = 4.847σ, Δχ² = 23.49 (1 dof) — the report's **4.85σ, Δχ² = 23.5 is CONFIRMED** exactly.
- **CLAIM_MISMATCH (1): S_8 tension.** The report claims **3.41σ (Δχ² = 11.7)** for Planck vs DES-Y3, but deterministic evaluation gives (0.832−0.776)/√(0.013²+0.017²) = **2.617σ, Δχ² = 6.85**. The report's own §4 hedges "~2–3.4σ depending on dataset," but the headline 3.41σ/11.7 figure is not reproducible from the quoted Gaussian values. **The manuscript must be corrected to 2.62σ (Δχ² = 6.85) for DES-Y3, or a justified non-Gaussian/correlated treatment must be cited.**
- A side unit-conversion test (comoving horizon in GeV^−1: 147.09 Mpc ≈ 2.3×10⁴⁰ GeV^−1) confirms r_d's [E]^−1 status, supporting the dismissal of the Eq. 1 flag.

### Assessment
The mathematical framework is dimensionally sound across all 12 equations, uses the correct variable-w(a) continuity integral, declares coherent conventions (reduced M_Pl, mostly-plus signature, natural units), and its headline Hubble-tension number (4.85σ, Δχ² = 23.5) is exactly reproducible. Five benchmark values match published sources, and the two flagged dimensional issues are symbol-table artefacts, not equation errors. However, the S₈ tension is overstated (3.41σ claimed vs 2.62σ reproducible) and four equations required manual rather than tool verification, so full [MATH_PROVEN] status is withheld: **Score 3/4, [MATH_CONSISTENT], with one numerical claim requiring correction before approval.**
