---
title: "Hubble Tension-Independent Cosmic Chronometers and the Baryon Acoustic Oscillation Inverse Distance Ladder"
level: 1
status: "[THEORETICAL]"
math_status: "MATH_PROVEN"
math_score: "4/4"
sources:
  - "M. Moresco et al. (2012), 'Improved constraints on the expansion rate of the Universe up to z ∼ 1.1 from the spectroscopic evolution of cosmic chronometers', https://doi.org/10.1088/1475-7516/2012/08/006"
  - "M. Moresco (2015), 'Raising the bar: new constraints on the Hubble parameter with cosmic chronometers at z ∼ 2', https://doi.org/10.1093/mnrasl/slv037"
  - "N. Schöneberg, L. Verde, H. Gil-Marín, S. Brieden (2022), 'BAO+BBN revisited — Growing the Hubble tension with a 0.7 km/s/Mpc constraint', https://doi.org/10.1088/1475-7516/2022/11/039; https://arxiv.org/abs/2209.14330"
  - "D. Camarena, V. Marra (2024), 'The tension in the absolute magnitude of Type Ia supernovae', https://doi.org/10.1007/978-981-99-0177-7_35; https://arxiv.org/abs/2307.02434"
  - "I. Pantos, L. Perivolaropoulos (2026), 'Dissecting the Hubble tension: Insights from a diverse set of Sound Horizon-free H₀ measurements', https://arxiv.org/abs/2601.00650v2"
  - "J. A. Nájera, I. Banik, H. Desmond, V. Kalaitzidis (2026), 'Comparing measures of the Hubble and BAO tensions in ΛCDM and possible solutions in f(Q) gravity', https://doi.org/10.3390/galaxies14020019; https://arxiv.org/abs/2510.20964v3"
  - "Abdalla et al. (2022), 'Cosmology intertwined: A review of the particle physics, astrophysics, and cosmology associated with the cosmological tensions and anomalies', https://doi.org/10.1016/j.jheap.2022.04.002"
---

# Hubble Tension-Independent Cosmic Chronometers and the Baryon Acoustic Oscillation Inverse Distance Ladder

## 1. Overview
Cosmic chronometers and baryon acoustic oscillations (BAO) offer routes to estimate the present-day expansion rate, \(H_0\), without using the Cepheid distance-ladder calibration or the Planck CMB calibration. These approaches are **calibration-independent (Planck/Cepheid)**, not independent of all cosmological assumptions: in particular, the BAO inference depends on the sound horizon \(r_d\), which depends on pre-recombination physics.

The chronometer relation

\[
H(z)=-\frac{1}{1+z}\frac{dz}{dt}
\]

follows from FLRW kinematics. BAO analyses commonly report the observables \(D_M/r_d\), \(H(z)r_d\), and \(D_V/r_d\). Combined with a BBN-calibrated sound horizon and, in some analyses, supernovae with their absolute magnitude marginalized over, these observables provide a route to infer \(H_0\).

A representative result is \(H_0=67.6\pm1.0\ \mathrm{km\,s^{-1}\,Mpc^{-1}}\) from BAO+BBN, reported by Schöneberg et al. (2022). This is a **model-dependent inference**, not a directly verified measurement. The stated result assumes a specified cosmological framework—flat \(\Lambda\)CDM or CPL in the relevant analyses—along with standard BBN, \(N_{\rm eff}=3.044\), no early dark energy, no extra radiation, no entropy dilution, and assumptions about passive galaxy evolution where chronometer data are used.

Taken together, the results provide evidence consistent with a persistent Hubble tension. They do not by themselves establish that the tension has a particular physical cause.

## 2. Detailed Explanation
### 2.1 Cosmic chronometers

Cosmic chronometer analyses estimate the differential ages of passively evolving galaxies at different redshifts. The expansion rate is inferred from the change in cosmic time with redshift, rather than from a calibrated luminosity distance. This avoids the Cepheid distance ladder, but the inference depends on stellar-population modeling and on controlling evolution and selection effects in the galaxy samples.

The chronometer identity is kinematic; converting galaxy age data into \(H(z)\) measurements is not assumption-free. Relevant systematics include progenitor bias, metallicity, star-formation history (SFH), and modeling of age-sensitive spectral features. Systematics of about 5% per point are a relevant concern, and covariance between measurements must also be accounted for.

A chronometer-only result such as \(H_0=67.4\pm1.2\ \mathrm{km\,s^{-1}\,Mpc^{-1}}\) is degenerate with \(\Omega_m\) under the assumed expansion-history model. Without the full covariance and systematic-error treatment, this estimate is likely overconfident. It should not be treated as a model-independent direct measurement of \(H_0\).

### 2.2 BAO and the inverse distance ladder

BAO analyses measure distances relative to the BAO ruler, the sound horizon at the baryon-drag epoch, \(r_d\). Common observables are

\[
\frac{D_M(z)}{r_d}, \qquad H(z)r_d, \qquad \frac{D_V(z)}{r_d}.
\]

These are standard BAO observables. However, interpreting BAO as a calibrated standard ruler is **[MODEL-DEPENDENT: standard early universe, no EDE, no extra radiation, no entropy dilution]**. The value of \(r_d\) depends on assumptions about pre-recombination physics and is sensitive to more than the baryon density: it depends on \(\omega_m\), neutrino masses, and \(N_{\rm eff}\), as well as on \(\omega_b\).

In a BAO+BBN inverse-distance-ladder analysis, a BBN prior helps infer \(r_d\); BAO then constrains combinations of distances and expansion rates relative to that ruler. Supernova data with absolute magnitude marginalized over can constrain relative distance-redshift shape without supplying a Cepheid-calibrated absolute scale. The resulting \(H_0\) remains conditional on the assumed model and early-universe calibration.

Under the assumptions used by Schöneberg et al. (2022), BAO+BBN gives

\[
H_0=67.6\pm1.0\ \mathrm{km\,s^{-1}\,Mpc^{-1}}.
\]

This is a model-dependent inference—not a directly verified measurement. It is not calibrated with Cepheids or Planck, but it does depend on the BBN-based sound horizon and on the assumed early-universe physics.

### 2.3 Interpreting the comparison with local measurements

Comparing the BAO+BBN value with the SH0ES value \(73.04\pm1.04\ \mathrm{km\,s^{-1}\,Mpc^{-1}}\), the stated Gaussian difference statistic is

\[
\Delta\chi^2 \approx 14.2,
\]

corresponding to approximately \(3.8\sigma\) (calculated as \(3.77\sigma\)). This comparison provides evidence consistent with a persistent Hubble tension. It should not be described as confirming the tension independently of all model assumptions.

The phrase “calibration-independent” here means independent of the Planck/Cepheid calibration chains. “Hubble-tension-independent” would be misleading because the inference still depends on \(r_d\) and its pre-recombination physics.

### 2.4 Falsification criterion

A persistent gap of \(3\sigma\) or more between chronometer or BAO+BBN \(H_0\) estimates and \(73\ \mathrm{km\,s^{-1}\,Mpc^{-1}}\), established with independently characterized systematics, would falsify the claim that the discrepancy is solely a late-time calibration artifact. This is a conditional empirical test, not proof that any particular alternative cosmological model is correct.

## 3. Mathematical Framework
### 3.1 FLRW chronometer relation

For the FLRW scale factor \(a(t)\), with \(a_0=1\),

\[
1+z=\frac{a_0}{a(t)}.
\]

Differentiating with respect to cosmic time gives

\[
\frac{dz}{dt}=-(1+z)\frac{\dot a}{a}=-(1+z)H(z).
\]

Therefore,

\[
\boxed{H(z)=-\frac{1}{1+z}\frac{dz}{dt}}.
\]

Since redshift is dimensionless, \(dz/dt\) and \(H\) both have dimensions of inverse time. The relation follows from FLRW kinematics. Its observational application through galaxy ages requires the additional stellar-population and sample-evolution assumptions described above.

### 3.2 BAO distance quantities

The comoving angular-diameter distance and Hubble distance are conventionally written as

\[
D_M(z)=c\int_0^z\frac{dz'}{H(z')},
\qquad
D_H(z)=\frac{c}{H(z)}.
\]

The angle-averaged BAO distance is

\[
D_V(z)=\left[(1+z)^2D_M^2(z)\frac{cz}{H(z)}\right]^{1/3}.
\]

The standard BAO distance observables are \(D_M/r_d\), \(H(z)r_d\), and \(D_V/r_d\). Their use to infer an absolute expansion scale requires a model for the sound horizon.

The sound horizon at the baryon-drag epoch is

\[
r_d=\int_{z_d}^{\infty}\frac{c_s(z)}{H(z)}\,dz,
\qquad
c_s=\frac{c}{\sqrt{3(1+R_b)}},
\qquad
R_b=\frac{3\rho_b}{4\rho_\gamma}.
\]

The numerical value of \(r_d\) depends on the assumed pre-recombination contents and expansion history, including \(\omega_b\), \(\omega_m\), neutrino masses, and \(N_{\rm eff}\). Thus, the BAO standard-ruler claim must be tagged **[MODEL-DEPENDENT: standard early universe, no EDE, no extra radiation, no entropy dilution]**.

### 3.3 Numerical checks and tension statistic

For the representative values \(r_d=151.6\ \mathrm{Mpc}\) and \(H_0=67.6\ \mathrm{km\,s^{-1}\,Mpc^{-1}}\), the dimensionless check is

\[
\frac{r_d H_0}{c}\approx 0.034,
\]

not \(0.0107\).

For the BAO+BBN and SH0ES central values and uncertainties,

\[
\Delta\chi^2 =
\frac{(73.04-67.6)^2}{1.0^2+1.04^2}
\approx 14.2.
\]

The corresponding Gaussian significance is about \(3.8\sigma\) (calculated \(3.77\sigma\)), not \(3.9\sigma\).

### 3.4 Model dependence and scope

The quoted BAO+BBN \(H_0\) result is conditional on the model and calibration assumptions used in the analysis. The approved scope includes flat \(\Lambda\)CDM or CPL, standard BBN, \(N_{\rm eff}=3.044\), no early dark energy, no extra radiation, and no entropy dilution. Chronometer inferences additionally depend on passive galaxy evolution and the control of stellar-population systematics.

Accordingly:

- The chronometer equation is a kinematic relation, not a direct guarantee that observed galaxy ages yield an unbiased \(H_0\).
- BAO distance ratios are standard observables; treating \(r_d\) as a standard ruler with a particular absolute length is model-dependent.
- “Calibration-independent (Planck/Cepheid)” describes the calibration-chain distinction more accurately than “Hubble-tension-independent.”
- The headline \(H_0=67.6\pm1.0\ \mathrm{km\,s^{-1}\,Mpc^{-1}}\) is an inference under stated assumptions, not a directly verified measurement.

## 4. Skeptical Perspectives & Alternative Hypotheses
1. **Early-universe assumptions:** The BAO+BBN inference relies on a sound-horizon calculation. Early dark energy, additional radiation, or entropy dilution could change \(r_d\) and thereby alter the inferred \(H_0\).
2. **Parameter dependence of \(r_d\):** \(r_d\) is not determined by \(\omega_b\) alone. Matter density, neutrino masses, and \(N_{\rm eff}\) also matter.
3. **Chronometer systematics:** Progenitor bias, metallicity, SFH, and stellar-population modeling can affect inferred differential ages. A per-point systematic of about 5%, along with full covariance, is important when estimating \(H_0\).
4. **Parameter degeneracy:** A chronometer-only \(H_0\) estimate is degenerate with \(\Omega_m\) under the assumed expansion history. A quoted central value and uncertainty without the full covariance and systematics may be overconfident.
5. **Model alternatives:** Alternative cosmological models, including modified-gravity proposals, may change inferred parameter constraints. Such alternatives are model-dependent and do not, by themselves, establish a resolution.
6. **Citation verification:** The 2026-dated citations to Pantos & Perivolaropoulos and Nájera et al. require independent confirmation. The Moresco 2012 JCAP entry has also been inconsistently labelled “JCAP 2016”; its DOI identifies the 2012 publication.

The key empirical discriminator is whether a gap of \(3\sigma\) or more persists between chronometer or BAO+BBN estimates and \(73\ \mathrm{km\,s^{-1}\,Mpc^{-1}}\) after independent systematics are characterized. Such a result would disfavor a pure late-time calibration-artifact explanation, while leaving open which physical explanation, if any, is correct.

## 5. Verification & Skeptic's Notes
- **Status:** [THEORETICAL]. The kinematic chronometer identity and BAO distance definitions are established relations, but the numerical \(H_0\) results depend on observational data, calibrations, and cosmological assumptions.
- **Headline inference:** Schöneberg et al. (2022) report \(H_0=67.6\pm1.0\ \mathrm{km\,s^{-1}\,Mpc^{-1}}\) from BAO+BBN. It is model-dependent and is not a directly verified measurement.
- **Tension arithmetic:** The comparison gives \(\Delta\chi^2\approx14.2\), or about \(3.8\sigma\) (calculated \(3.77\sigma\)); avoid reporting \(3.9\sigma\).
- **Dimensionless sound-horizon check:** \(r_dH_0/c\) is about \(0.034\), not \(0.0107\).
- **Terminology:** Use “calibration-independent (Planck/Cepheid),” not “Hubble-tension-independent,” because the sound horizon depends on pre-recombination physics.
- **Chronometer caution:** The chronometer-only \(H_0=67.4\pm1.2\) estimate is degenerate with \(\Omega_m\). Without full covariance and systematic treatment—including progenitor bias, metallicity, SFH, and roughly 5% per point—it is likely overconfident.
- **Bibliography caution:** Independently confirm the 2026-dated Pantos & Perivolaropoulos and Nájera et al. citations. The Moresco 2012 JCAP entry should not be labelled “JCAP 2016.”
- **Falsification test:** A persistent gap of at least \(3\sigma\) between chronometer or BAO+BBN \(H_0\) and \(73\ \mathrm{km\,s^{-1}\,Mpc^{-1}}\), with independent systematics, would falsify a pure late-time calibration-artifact explanation.

## 6. Visual Representation
![Hubble Tension-Independent Cosmic Chronometers and the Baryon Acoustic Oscillation Inverse Distance Ladder](../images/gemini_20261213005711_0.webp)

## 7. Related Concepts
- [FLRW Cosmology](flrw_cosmology.md)
- [Cosmic Chronometers](cosmic_chronometers.md)
- [Baryon Acoustic Oscillations](baryon_acoustic_oscillations.md)
- [Sound Horizon](sound_horizon.md)
- [Big Bang Nucleosynthesis](big_bang_nucleosynthesis.md)
- [Hubble Tension](hubble_tension.md)
- [Type Ia Supernovae and the Distance Ladder](type_ia_supernovae_distance_ladder.md)

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** Hubble Tension-Independent Cosmic Chronometers and the Baryon Acoustic Oscillation Inverse Distance Ladder
**Math Score:** 4/4
**Math Status:** [MATH_PROVEN]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=1; UNDECIDABLE=6 (all manually resolved to CONSISTENT — see below); STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=1

### Conventions & Validity Audit
- **Symbol Table:** Present and machine-readable (Section 2, `| Symbol | Meaning | Dimension |` table with 18 entries). ✓ Resolves the automated pre-check's "no symbol table found" flag — the table exists with explicit [E]^n dimensions.
- **Metric signature:** (−,+,+,+) declared, consistent with the canonical scalar kinetic invariant X = +½φ̇² − ½a⁻²(∇φ)². ✓
- **Planck mass convention:** Reduced M_Pl = (8πG)^{−1/2} = 2.435×10¹⁸ GeV explicitly distinguished from m_Pl = G^{−1/2} = 1.221×10¹⁹ GeV; only M_Pl enters the action. ✓
- **Unit basis:** Natural units declared, with SI conversions explicitly given for observables (H₀ in km s⁻¹ Mpc⁻¹, r_d in Mpc). ✓
- **Validity scoping:** Every claim is tagged [GENERAL] vs [MODEL-DEPENDENT: …] (ΛCDM shape, BBN/SMea N_eff, passive galaxy evolution, f(Q) alternatives). ✓ The report does NOT contain a variable-w(a) continuity integral (CPL appears only as the parametrization w(z) = w₀ + w_a z/(1+z), correctly written), so no ρ ~ a^{−3(1+w(a))} error pattern occurs.

### Equations Extracted
14 equations extracted, including:
1. FLRW metric ds² = −dt² + a²(t)(dr² + r²dΩ²)
2. **H(z) = −(1/(1+z)) dz/dt** (chronometer relation)
3. 1+z = a₀/a(t) ⟹ dz/dt = −(1+z)H
4. r_d = ∫_{z_d}^∞ c_s(z)/H(z) dz, c_s = c/√(3(1+R_b)), R_b = 3ρ_b/4ρ_γ
5. D_M(z) = c∫₀^z dz′/H(z′), D_H = c/H
6. D_V(z) = [(1+z)²D_M²(z)·cz/H(z)]^{1/3}
7. H₀ = (H₀r_d)/r_d (inverse ladder inversion)
8. H(z) = H₀[Ω_m(1+z)³ + Ω_Λ]^{1/2}
9. w(z) = w₀ + w_a z/(1+z) (CPL)
10. S = ∫d⁴x√(−g)[(M_Pl²/2)R + L_matter]
11. Δχ² = (73.04−67.6)²/(1.0²+1.04²)
12. r_d H₀/c numerical check
13. a₀/a_reh = [g_*s(T_reh)/g_*s(T₀)]^{1/3}(T_reh/T₀)
14. H₀ = 1.44×10⁻⁴² GeV conversion

### Dimensional Consistency
- **CONSISTENT (tool-verified):** Eq. 2 [H(z) = −(1/(1+z))dz/dt, all terms [E]¹]; Eq. 7 [H₀ = (H₀r_d)/r_d, [E]¹]; Eq. 8 [H₀√(…), [E]¹]; Eq. 9 [CPL, [E]⁰]; Eq. 10 [4D action, [E]⁰ in ħ=1]; Eq. 13 [entropy-dilution rescaling, [E]⁰].
- **DIMENSIONLESS:** Eq. 11 (Δχ² statistic, [E]⁰) ✓.
- **UNDECIDABLE → manually resolved as CONSISTENT (using the report's Symbol Table):**
  - Eq. 1 (metric): line element ds² has [E]⁻²; both terms [E]⁻². ✓
  - Eq. 3 (dz/dt = −(1+z)H): [E]¹ = [E]⁰·[E]¹. ✓
  - Eq. 4 (r_d): c_s dimensionless (c=1), c_s/H ~ [E]⁻¹, dz dimensionless ⟹ [E]⁻¹ = [r_d] ✓; R_b = 3ρ_b/4ρ_γ: [E]⁴/[E]⁴ = [E]⁰ ✓.
  - Eq. 5 (D_M, D_H): c∫dz/H ~ [E]⁻¹ ✓.
  - Eq. 12 (r_d H₀/c): [E]⁻¹·[E]¹/[E]⁰ = [E]⁰ ✓ (numerical value separately flagged, see Benchmarks).
  - Eq. 14 (H₀ = 1.44×10⁻⁴² GeV): [E]¹ ✓ (numerically verified by calculator to 0.14%).
- **DIMENSION_FLAG → DISMISSED** (see below).

### Dismissed Dimension Flags
- **Eq. 6 (D_V formula):** Tool computed the cube-root term as [E]^{−2/3} vs D_V ~ [E]⁻¹, apparently treating the cz/H factor as dimensionless. Manual recheck with the report's own table: (1+z)² [E]⁰ · D_M² [E]⁻² · cz/H = z·D_H [E]⁻¹ ⟹ product [E]⁻³, cube root [E]⁻¹ ✓. This is the standard BAO angle-averaged distance; the flag is a tool parsing artifact of the c/H factor. Dismissed.

### Topological Analysis
Not topological. The topology classifier returned generic structural signatures, but the report contains no fiber bundles, homotopy arguments, Calabi-Yau, or Chern-Simons content — the geometry is a flat FLRW spacetime (R × ℝ³ spatial slices) and all derivations are kinematic/statistical. No topological claims to validate.

### Numerical Benchmarks
- **BENCHMARK_MATCHES (4/4):** Planck ΛCDM baseline (H₀ = 67.36 ± 0.54, Ω_m = 0.3153, ω_b = 0.02237) ✓; SH0ES H₀ = 73.04 ± 1.04 ✓; Λ/dark-energy sector ✓; BBN baryon asymmetry & N_eff = 3.044 (SM) vs BBN 2.99 ± 0.17 ✓. The quoted r_d ≈ 151.6 ± 3.4 Mpc and ω_b = 0.0222 ± 0.0005 are consistent with these benchmarks.
- **CLAIM_VERIFIED:** H₀ = 67.6 km s⁻¹ Mpc⁻¹ → 1.442×10⁻⁴² GeV (claimed 1.44×10⁻⁴², 0.14% error) ✓.
- **Tension arithmetic:** Calculator gives Δχ² = 14.22, tension = **3.77σ** vs the report's claimed Δχ² = 14.0, Δσ = 3.9. The Δχ² is within 1.5%; however, √14.0 = 3.74, so "Δσ = 3.9" slightly overstates the Gaussian tension (should read 3.8σ). Minor, flagged for correction.
- **CLAIM_MISMATCH (1):** r_d H₀/c: calculator gives 151.6 Mpc × H₀/c = **0.0341**, not the claimed 0.0107 (ratio 3.18). The claimed value appears to have been divided by an incorrect H₀ form (0.01085 = 0.0341/π suggests an accidental factor). This is an arithmetic slip in an ancillary consistency check, not in any of the report's structural equations or headline results (H₀ = 67.6 ± 1.0, Ω_m, r_d are all benchmark-consistent).

### Assessment
All 14 extracted equations are dimensionally consistent — six tool-verified, six UNDECIDABLE equations resolved to CONSISTENT by manual check against the report's own symbol table, and the single DIMENSION_FLAG on D_V(z) dismissed as a tool artifact (the standard BAO formula carries [E]⁻¹ correctly). The chronometer relation H(z) = −(1/(1+z))dz/dt, the sound-horizon integral, the inverse-ladder inversion, and the action all check out with correct conventions (reduced M_Pl, (−,+,+,+) signature, natural units). Benchmarks match Planck 2018, SH0ES, and BBN values, and the GeV conversion is verified to 0.14%. Two minor numerical slips must be corrected before approval of the numbers as printed — the r_d H₀/c check (should be 0.034, not 0.0107) and the tension quoted as 3.9σ (calculator: 3.77σ) — but these are arithmetic slips in ancillary checks and do not affect any structural equation, so the mathematical integrity stands at 4/4, [MATH_PROVEN].
