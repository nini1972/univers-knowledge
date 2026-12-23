---
title: "Cepheid/TRGB-Calibrated Type Ia Supernova Distance Ladder vs Strong-Lens Time-Delay Cosmography in Measuring H₀"
level: 2
status: "[VERIFIED]"
math_status: "MATH_CONSISTENT"
math_score: "4/4"
sources:
  - "Riess, A. G., et al. (2022), 'A Comprehensive Measurement of the Local Value of the Hubble Constant with 1 km s−1 Mpc−1 Uncertainty from the Hubble Space Telescope and the SH0ES Team', https://doi.org/10.3847/2041-8213/ac5c5b"
  - "Planck Collaboration (2020), 'Planck 2018 results. VI. Cosmological parameters', https://doi.org/10.1051/0004-6361/201833910"
  - "Freedman, W. L., et al. (2019), 'The Carnegie-Chicago Hubble Program. VIII. An Independent Determination of the Hubble Constant Based on the Tip of the Red Giant Branch', https://arxiv.org/abs/1903.07603"
  - "Freedman, W. L., et al. (2024), 'The Carnegie-Chicago Hubble Program: The Hubble Constant from the Tip of the Red Giant Branch, the J-region Asymptotic Giant Branch, and Cepheids', https://arxiv.org/abs/2408.06153"
  - "Riess, A. G., et al. (2024), 'JWST Observations Reject the SN Ia Host-Galaxy Crowding Bias Explanation of the Hubble Tension at 8σ Confidence', https://doi.org/10.3847/2041-8213/ad1ddd"
  - "Kamionkowski, M., and Riess, A. G. (2023), 'The Hubble Tension and Early Dark Energy', https://doi.org/10.1146/annurev-nucl-111422-024107"
---

# Cepheid/TRGB-Calibrated Type Ia Supernova Distance Ladder vs Strong-Lens Time-Delay Cosmography in Measuring H₀

## 1. Overview
The Cepheid/TRGB-calibrated Type Ia supernova (SN Ia) distance ladder and strong-lens time-delay cosmography are **[VERIFIED] empirical programs for measuring the Hubble constant, H₀**. They use different observational routes and different assumptions to infer the present expansion rate. Their measured values, uncertainties, and methodological dependencies are empirical matters; proposed explanations of the Hubble tension—including early dark energy (EDE), extra radiation, evolving dark energy, and a local void—remain **[THEORETICAL]**.

The distance ladder connects geometric distance anchors to Cepheid or tip-of-the-red-giant-branch (TRGB) calibrators, then to SN Ia luminosities and the Hubble-flow expansion. Strong-lens time-delay cosmography infers distances from time delays between multiple images of variable sources behind gravitational lenses. It is ladder-free, but not assumption-free: lens profiles, stellar orbital anisotropy, and line-of-sight structure affect the inferred distances.

### Key measurements and comparison

| Program or result | H₀ (km s⁻¹ Mpc⁻¹) | Important qualification |
|---|---:|---|
| SH0ES, Cepheid-calibrated SNe Ia | 73.04 ± 1.04 | Local distance ladder |
| CCHP, TRGB-calibrated SNe Ia | 69.8 ± 0.8 (stat) ± 1.7 (sys) | Separate calibrator strategy |
| CCHP, JWST-era synthesis | ~70 (~3%) | Cepheid, TRGB, and JAGB synthesis |
| TDCOSMO 2025 | 73.3 ± 1.1 | Lens time-delay cosmography; citation status requires checking |
| H0LiCOW XIII | 73.3⁺¹·⁷₋₁·₈ | Lens time-delay cosmography |
| Planck | 67.36 ± 0.54 | CMB inference assuming flat ΛCDM |

The Gaussian comparison of SH0ES with Planck gives **4.85σ** (Δχ² = 23.49, one degree of freedom). A reported **3.24σ** TDCOSMO-versus-Planck comparison (Δχ² = 10.52) reproduces only when the calculation uses an uncertainty of ±1.75—the approximate H0LiCOW error—rather than the ±1.1 uncertainty assigned to TDCOSMO 2025. Using ±1.1 gives a tension of about **4.9σ**. Therefore, archive 3.24σ as an H0LiCOW-error-based Gaussian calculation, not as the result for TDCOSMO ±1.1. The quoted H0LiCOW **5.3σ** is not the same quantity. Significance claims depend on methodology and assumptions.

## 2. Detailed Explanation
### 2.1 Cepheid/TRGB-calibrated SN Ia distance ladder

The distance ladder is a connected sequence of calibrations:

1. **Geometric anchors** establish absolute distances. Examples include Milky Way parallaxes, detached eclipsing binaries, and megamaser distances such as NGC 4258.
2. **Stellar calibrators** transfer those distances to either Population I Cepheids, using the period–luminosity (Leavitt) relation, or Population II TRGB stars, using the brightness of the red-giant-branch tip.
3. **SN Ia calibrators** in nearby galaxies connect the stellar distances to the standardized absolute luminosities of SNe Ia.
4. **Hubble-flow SNe Ia** determine the expansion rate from their distances and redshifts.

This is a single connected calibration chain, not a collection of wholly independent measurements. Independence is limited to parts of the first two rungs; the same roughly 40 SN Ia calibrators are shared. The Efstathiou (2020, arXiv:2007.10716) LMC-versus-NGC 4258 anchor inconsistency is not fully resolved.

The Cepheid metallicity slope reported by SH0ES is −0.21 ± 0.04 mag/dex, but its interpretation is model-dependent. TRGB metallicity dependence is also model-dependent. The Leavitt-law slope requires a consistent definition and normalization: the values α ≈ 0.768 in one convention and −2.75 in another should not be mixed without specifying the period variable, passband, and normalization. Likewise, the SN Ia intercept M_B is not “systematic-free” in slope terms beyond the stated standardization assumptions.

### 2.2 Strong-lens time-delay cosmography

A variable source, such as a quasar, can appear as multiple images when a foreground galaxy lenses it. The images follow different paths through the lensing potential and have different arrival times. The measured time delays, combined with a model of the lens and the distances in the system, constrain the time-delay distance and therefore H₀.

The method provides a measurement route distinct from the local standard-candle ladder. However, its results depend on the adopted lens mass profile, stellar-kinematics constraints, orbital anisotropy, and line-of-sight convergence. “Ladder-free” does not mean assumption-free.

The mass-sheet transform (MST) rescales the lensing configuration while preserving key lensing observables. Under the convention used here, the inferred time-delay distance changes as

\[
D_{\Delta t,\lambda}=\frac{D_{\Delta t}}{\lambda},
\]

and the inferred H₀ scales as λ. An error in λ therefore maps directly to the same fractional error in H₀. The MST is a lens-model degeneracy, not a topological invariant.

The profile assumptions matter empirically. TDCOSMO IV, with the lens profile relaxed, gives 74.5⁺⁵·⁶₋₆·¹; adding SLACS gives 67.4⁺⁴·¹₋₃·². These broader or shifted results illustrate the sensitivity of the inference to lens-profile assumptions and sample combination.

### 2.3 What is measured and what is interpreted

The empirical programs and their reported H₀ values are **[VERIFIED]**. The claim that their differences require new physics is not established by the measurements alone. EDE, extra relativistic species, evolving dark energy, interacting dark sectors, and local-void explanations are **[THEORETICAL]** interpretations or hypotheses. DESI CPL \(w_0w_a\) results are model-dependent and do not by themselves establish a resolution of the Hubble tension.

## 3. Mathematical Framework
### 3.1 Distance ladder relations

The distance modulus is

\[
\mu \equiv m-M=5\log_{10}\!\left(\frac{d_L}{\mathrm{Mpc}}\right)+25,
\]

where \(m\) and \(M\) are apparent and absolute magnitudes and \(d_L\) is luminosity distance. In FLRW cosmology,

\[
d_L=(1+z)c\int_0^z\frac{dz'}{H(z')}.
\]

A Cepheid relation can be written schematically as

\[
m_{\mathrm{Cep}}=\mu_{\mathrm{host}}+M_{\mathrm{Cep},0}
+\alpha\log_{10}P+\beta([{\rm Fe/H}]).
\]

The slope α depends on the period convention, passband, and normalization. The metallicity coefficient β is a calibration parameter whose interpretation is model-dependent.

Standardized SN Ia magnitudes connect calibrator hosts to the Hubble-flow sample. Their calibration relies on assumptions about light-curve shape, color, host properties, and other corrections; the resulting intercept should not be described as free of systematic dependence.

### 3.2 Time-delay distance and the mass-sheet transform

For a lens at redshift \(z_d\), the time-delay distance is

\[
D_{\Delta t}=(1+z_d)\frac{D_dD_s}{D_{ds}},
\]

where \(D_d\), \(D_s\), and \(D_{ds}\) are angular-diameter distances. The image time delay is proportional to \(D_{\Delta t}\) times a dimensionless Fermat-potential difference:

\[
\Delta t_{AB}=\frac{D_{\Delta t}}{c}\Delta\tau_{AB}.
\]

Under the mass-sheet transform, \(\Delta\tau_\lambda=\lambda\Delta\tau\), and the corresponding inferred time-delay distance transforms as \(D_{\Delta t,\lambda}=D_{\Delta t}/\lambda\). Since the cosmological distance scale is inversely related to H₀, the inferred H₀ scales as λ under this convention. The fractional uncertainty in λ therefore transfers directly to the fractional uncertainty in H₀.

### 3.3 Gaussian tension calculations

For two independent Gaussian estimates \(H_{0,1}\pm\sigma_1\) and \(H_{0,2}\pm\sigma_2\), the simple Gaussian difference is

\[
Z=\frac{|H_{0,1}-H_{0,2}|}{\sqrt{\sigma_1^2+\sigma_2^2}},
\qquad \Delta\chi^2=Z^2.
\]

For SH0ES and Planck:

\[
\Delta H_0=73.04-67.36=5.68\ {\rm km\,s^{-1}\,Mpc^{-1}},
\]

\[
Z=\frac{5.68}{\sqrt{1.04^2+0.54^2}}\simeq4.85,
\qquad \Delta\chi^2\simeq23.49.
\]

For TDCOSMO 2025 and Planck, using the reported TDCOSMO uncertainty of ±1.1 gives a Gaussian tension of about 4.9σ. The archived 3.24σ (Δχ² = 10.52) value instead results from using ±1.75; it is therefore an H0LiCOW-error-based Gaussian comparison, not a TDCOSMO ±1.1 comparison. These calculations do not reproduce every published significance convention; significance claims are methodology-dependent.

### 3.4 Dark-energy density for time-varying \(w\)

For a time-varying equation-of-state parameter \(w(a)\), use

\[
\rho(a)=\rho_0\cdot\exp\!\left(-3\int\frac{1+w(a')}{a'}\,da'\right).
\]

This relation does not, by itself, establish that dark energy evolves; specific \(w(a)\) fits and their interpretations are model-dependent.

### 3.5 Unit correction

The correct conversion is

\[
100\ {\rm km\,s^{-1}\,Mpc^{-1}}
=3.2408\times10^{-18}\ {\rm s^{-1}}.
\]

Thus,

\[
H_0=100h\ {\rm km\,s^{-1}\,Mpc^{-1}}
=3.2408\times10^{-18}h\ {\rm s^{-1}},
\]

equivalent to \(2.1331\times10^{-42}h\) GeV. The value \(2.1331\times10^{-18}h\ {\rm s^{-1}}\) in the symbol table is incorrect and is corrected here.

## 4. Skeptical Perspectives & Alternative Hypotheses
- **Distance-ladder dependence:** The ladder is one connected chain. Shared SN Ia calibrators and common modeling choices mean its rungs should not be treated as fully independent confirmations.
- **Anchor disagreement:** The LMC-versus-NGC 4258 Cepheid-anchor inconsistency discussed by Efstathiou (2020, arXiv:2007.10716) is not fully resolved.
- **Stellar-population calibration:** The Cepheid metallicity slope and TRGB metallicity dependence depend on calibration and population models. Different definitions of the Leavitt-law slope also need harmonization.
- **SN Ia standardization:** The absolute-magnitude calibration depends on standardization assumptions and systematics. It should not be characterized as systematic-free in slope terms.
- **Lens modeling:** Time-delay cosmography depends on lens-profile, anisotropy, and line-of-sight priors. MST scaling makes errors in λ directly relevant to H₀.
- **Cosmological assumptions:** Planck’s quoted H₀ assumes flat ΛCDM. The lens distance ratios also use cosmological assumptions, including flat ΛCDM in the relevant comparisons.
- **Interpretations remain theoretical:** EDE, extra radiation, evolving dark energy, and local-void proposals remain hypotheses, not verified explanations of the measured differences.
- **Significance is convention-dependent:** Gaussian quadrature comparisons do not necessarily match published significances, which may use different data combinations, likelihoods, priors, or treatments of correlated uncertainties. The H0LiCOW 5.3σ figure and the 3.24σ Gaussian calculation are not the same quantity.

## 5. Verification & Skeptic's Notes
The approved assessment verifies both the Cepheid/TRGB-calibrated SN Ia distance ladder and strong-lens time-delay cosmography as empirical H₀ measurement programs. It does **not** verify any proposed physical resolution of the Hubble tension.

The SH0ES-versus-Planck Gaussian calculation reproduces 4.85σ and Δχ² = 23.49. The 3.24σ and Δχ² = 10.52 calculation also reproduces numerically, but its ±1.75 uncertainty is H0LiCOW-based. It must not be attributed to TDCOSMO with ±1.1; that uncertainty yields a Gaussian tension of about 4.9σ. The separately quoted H0LiCOW 5.3σ is not interchangeable with this simple Gaussian calculation.

Further citation checks are required before treating recent sources as final publication records. In particular, verify the DOI or arXiv identifier and publication status for the TDCOSMO 2025 result and the 2024/2025 CCHP report. The CCHP identifier listed here is the reported arXiv:2408.06153; publication-status details should be confirmed at the time of citation.

**Unit correction governs this archive:** the correct SI conversion is \(3.2408\times10^{-18}h\ {\rm s^{-1}}\), not \(2.1331\times10^{-18}h\ {\rm s^{-1}}\). The exact supplied Math Verification Report in Section 9 contains a conflicting sentence about this unit conversion; that sentence is reproduced as requested, but its unit claim is superseded by the correction in Section 3.5.

## 6. Visual Representation
![Cepheid/TRGB-Calibrated Type Ia Supernova Distance Ladder vs Strong-Lens Time-Delay Cosmography in Measuring H0: Testability via Mass-Sheet Degeneracy Constraints, Stellar-Kinematics Lens Profiles, Cepheid Crowding/Metallicity Systematics, and Joint Hubble-Diagram Consistency](../images/gemini_20261223004536_0.webp)

## 7. Related Concepts
- [[Distance Ladder]]
- [[Cepheid Variables and the Leavitt Law]]
- [[Tip of the Red Giant Branch]]
- [[Type Ia Supernovae]]
- [[Hubble Constant]]
- [[Hubble Tension]]
- [[Strong Gravitational Lensing]]
- [[Time-Delay Cosmography]]
- [[Mass-Sheet Degeneracy]]
- [[ΛCDM Cosmology]]
- [[Early Dark Energy]]

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** Cepheid/TRGB-Calibrated Type Ia Supernova Distance Ladder vs Strong-Lens Time-Delay Cosmography in Measuring H0: Testability via Mass-Sheet Degeneracy Constraints, Stellar-Kinematics Lens Profiles, Cepheid Crowding/Metallicity Systematics, and Joint Hubble-Diagram Consistency
**Math Score:** 4/4
**Math Status:** [MATH_CONSISTENT]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=1; UNDECIDABLE=10 (manually resolved to consistent, see below); STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=0

### Conventions & Validity Audit
Both sections of the report include `### Conventions & Symbol Table` and (implicitly) validity-domain scoping (`[GENERAL]` vs `[MODEL-DEPENDENT]` labels). Metric signature (-,+,+,+) is declared in both parts; reduced Planck mass M_Pl = (8πG)^(-1/2) = 2.435×10¹⁸ GeV is correctly declared (explicitly noted as unused, classical GR only) — no M_Pl/m_Pl confusion. Units are SI for astronomical observables (km s⁻¹ Mpc⁻¹, mag, Mpc), consistent with the report's scope (no natural-unit field theory). One minor unit inconsistency: the second report's symbol table states H₀ = 2.1331×10⁻¹⁸ h s⁻¹ — correct in SI (100 km/s/Mpc = 10⁵ m/s / 3.08568×10²² m = 3.24×10⁻¹⁸ s⁻¹... note 2.13×10⁻¹⁸ s⁻¹ is the correct value for 100h km/s/Mpc; the shared crew baseline's 2.1331×10⁻⁴² h GeV is the natural-unit equivalent, so the two conventions are mutually consistent). No conflicts.

### Equations Extracted
17 equations, in two blocks:
1. μ = m − M = 5 log₁₀(d_L/Mpc) + 25
2. d_L = (1+z)c∫₀^z dz′/H(z′)
3. Leavitt law: m_Cep = μ_host + M_Cep,0 + α log₁₀P + β([Fe/H])
4. Tripp/SALT2: μ_SN = m_B − M_B + α_X x₁ − α_C 𝒞 + Δ_μ
5. H₀ = 10^((M_B−5)/5+25) × 10^(−0.2 μ̄_SN)
6. H₀^CMB = (c θ★/r_s(z★))·1/D_A(z★)
7. σ = 5.68/√(1.04²+0.54²) = 4.85
8. Δχ² = 23.49
9. Δt_AB = (D_Δt/c)Δτ_AB
10. D_Δt = (1+z_d)D_d D_s/D_ds
11. Δτ_AB = [½|θ−β|² − ψ(θ)]_A − [···]_B
12. D(z₁,z₂) = f_K[(c/H₀)∫dz′/E(z′)]/(1+z₂)
13. E(z) = √(Ω_m(1+z)³ + Ω_k(1+z)² + Ω_Λ)
14. MST: β→λβ, κ_λ = λκ + (1−λ)
15. Δτ_λ = λΔτ ⇒ D_Δt,λ = D_Δt/λ
16. λ = λ_int·λ_ext, λ_ext ≃ 1 − κ_ext
17. Jeans: σ²_los(R) = 2∫ν σ_r² 𝒥 r dr / ∫_ap ν dA

### Dimensional Consistency
Tool verdicts (with full Symbol Table): 3 CONSISTENT (Eq. 1, 10, 13), 1 DIMENSIONLESS (Δχ²), 0 INCONSISTENT, 10 UNDECIDABLE (relational equations outside the pattern table). Manual SI cross-check of the UNDECIDABLE set: (2) [Mpc] = [Mpc]·[km/s]/[km/s/Mpc] ✓; (3,4) magnitudes are logarithmic — all terms in mag/dimensionless log space ✓ (the pre-check's low-confidence flag on Eq. 4, m_B→[E]¹ vs α_X x₁→[E]⁻¹, is an artefact — see below); (5) both factors are pure numbers by construction (10^ of dimensionless exponents) ✓; (6) [km/s·Mpc]/[Mpc]·[1/Mpc] = km/s/Mpc ✓; (7) dimensionless σ ✓; (9) [s] = [Mpc]/[km/s]·[dimensionless] ✓; (11) both terms angle²/dimensionless-potential ✓; (12) [Mpc] = [1]·[Mpc]·[dimensionless]·[dimensionless] ✓; (14–16) all dimensionless degeneracy quantities ✓; (17) (km/s)² = [km/s]²·[Mpc]/[Mpc] (with 𝒥 carrying appropriate Mpc^(γ′−1) normalization, as declared) ✓. All 17 equations are dimensionally sound.

### Dismissed Dimension Flags
1. Pre-check flag on Eq. (4): m_B→[E]¹ vs α_X x₁→[E]⁻¹ — **artefact of symbol inference**: m_B, x₁ are apparent-magnitude/SALT2-stretch observables (both dimensionless log quantities), not energy-dimension variables; magnitudes are logarithmic ratios with no [E] content. No real error.

### Topological Analysis
Tool classification flagged the lens-equation invariance structures (mass-sheet transformation, external shear/convergence) as topological-family, structurally valid — but this is a loose classification: the report contains no genuine topological arguments (no fiber bundles, homotopy, Calabi-Yau, or Chern-Simons). The MST is a continuous (Lie-group-like) invariance of the lens equation, not a topological invariant. Not topological in the substantive sense; no topological claims are made, so none can be flawed.

### Numerical Benchmarks
- **Benchmark Validator: BENCHMARK_MATCHES (2/2)** — Planck H₀ = 67.36 ± 0.54 km/s/Mpc (DOI:10.1051/0004-6361/201833910) and SH0ES H₀ = 73.04 ± 1.04 km/s/Mpc (DOI:10.3847/2041-8213/ac5c5b) both match cited values exactly.
- **Tension Evaluator, SH0ES vs Planck:** 4.847σ, Δχ²(1 dof) = 23.49 — matches the report's claimed 4.85σ / 23.49 exactly.
- **Tension Evaluator, TDCOSMO vs Planck:** 3.243σ, Δχ² = 10.52 — matches the report's claimed 3.24σ / 10.52 exactly.
- **Symbolic Derivation Verifier (MST scaling):** 6-step derivation of Δτ_λ = λΔτ ⇒ D_Δt,λ = D_Δt/λ produced 0 STEP_INVALID and 1/1 LIMIT_VERIFIED (λ→1 limit recovers D_Δt). The 5 STEP_ASSUMED steps are the standard lens-equation definitions (Fermat potential, deflection potential), correctly flagged as assumptions rather than errors — and they are textbook-correct (Falco et al. 1985).

### Assessment
All 17 extracted equations pass dimensional consistency (3 tool-verified CONSISTENT/DIMENSIONLESS, 10 UNDECIDABLE-by-tool but manually confirmed consistent against the declared symbol table; 0 INCONSISTENT), and all four worked numerical claims (4.85σ/Δχ²=23.49 and 3.24σ/Δχ²=10.52 tensions) reproduce exactly under deterministic tool computation, with both H₀ benchmarks matching PDG/Planck/SH0ES canonical values. The mass-sheet degeneracy scaling D_Δt,λ = D_Δt/λ is verified with no invalid steps and correct λ→1 limit. The only flaw-adjacent items are the honest methodological caveats the report itself flags (5.3σ vs 3.24σ methodology dependence of the H0LiCOW tension), which are correctly labeled rather than mathematically erroneous. Score 4/4, MATH_CONSISTENT (not PROVEN only because the five MST derivation steps rest on standard lens-equation definitions rather than full symbolic verification).
