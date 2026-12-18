---
title: "Gravitational-Wave-Induced Dark Radiation: Standard Thermal Neutrino Decoupling vs Dark-Sector Dark Radiation"
level: 2
status: "[VERIFIED] (indirect standard-model evidence; gravitational-wave extension theoretical)"
math_status: "MATH_PROVEN"
math_score: "4/4"
sources:
  - "Akita, K. & Yamaguchi, H. (2022), 'A precision calculation of relic neutrino decoupling', https://arxiv.org/abs/2210.10307"
  - "Escudero, M. (2019), 'Neutrino decoupling in the early Universe: State of the art', https://doi.org/10.1088/1475-7516/2019/02/007"
  - "Das, A., Das, S. & Borah, D. (2023), '[Title not supplied in the research report]', https://arxiv.org/abs/2306.00067"
  - "Giarè, W., Forconi, M., Di Valentino, E. & Melchiorri, A. (2023), '[Title not supplied in the research report]', https://doi.org/10.1093/mnras/stad258"
  - "Planck Collaboration (2020), 'Planck 2018 results. VI. Cosmological parameters', https://doi.org/10.1051/0004-6361/201833910"
---

# Gravitational-Wave-Induced Dark Radiation: Standard Thermal Neutrino Decoupling vs Dark-Sector Dark Radiation

## 1. Overview
Standard thermal neutrino decoupling is well established. Neutrinos decouple from the primordial plasma around the MeV scale; subsequent electron–positron annihilation leaves the relic neutrino temperature at \(T_\nu/T_\gamma=(4/11)^{1/3}\). This implies a present cosmic neutrino background (CνB) temperature of about \(1.945\ \mathrm{K}\). Detailed quantum-kinetic calculations, including residual neutrino heating and QED corrections, give \(N_\mathrm{eff}^{\mathrm{SM}}=3.044\).

The CνB has not been directly detected. Its properties and the standard-model contribution to \(N_\mathrm{eff}\) are constrained indirectly by Big Bang nucleosynthesis (BBN), the cosmic microwave background (CMB), and baryon acoustic oscillation (BAO) measurements. For example, Planck 2018 reported \(N_\mathrm{eff}=2.99^{+0.34}_{-0.33}\).

A stochastic background of scalar-induced gravitational waves (GWs), including backgrounds associated with ultra-slow-roll (USR) or primordial-black-hole (PBH)-type curvature spectra, is a possible additional dark-radiation channel. This extension is theoretical and model-dependent, applies within the perturbative regime \(\mathcal{P}_\zeta\lesssim0.05\), and has no conclusive detection. It can be tested through CMB-S4 sensitivity to \(\Delta N_\mathrm{eff}\sim0.03\), BBN, and GW observations with pulsar timing arrays (PTAs) and LISA.

**Status distinction:** The standard-model CνB and \(N_\mathrm{eff}=3.044\) are indirectly supported by cosmological observations and calculations. The scalar-induced GW dark-radiation contribution remains a theoretical, testable extension—not an observed component.

## 2. Detailed Explanation
### 2.1 Standard thermal neutrino decoupling

At temperatures around the MeV scale, weak interactions keep neutrinos coupled to the electron–positron–photon plasma. As the Universe expands and cools, the weak interaction rate falls below the Hubble expansion rate and neutrinos progressively decouple.

The estimate obtained by setting \(\Gamma_\nu/H\sim1\) is a useful scale-setting calculation, not a precise prediction of the full kinetic decoupling history. A simple estimate with an order-unity coefficient gives \(T_\mathrm{dec}\approx2.54\ \mathrm{MeV}\); the detailed kinetic band is approximately \(1.5\)–\(2\ \mathrm{MeV}\). The \(2.54\ \mathrm{MeV}\) value is therefore a naive, model-dependent estimate and should not be labeled [GENERAL].

After neutrino decoupling, electron–positron annihilation heats photons more than neutrinos. In the instantaneous-decoupling approximation, entropy conservation gives
\[
\frac{T_\nu}{T_\gamma}=\left(\frac{4}{11}\right)^{1/3}.
\]
Using the present photon temperature gives \(T_{\nu,0}\approx1.945\ \mathrm{K}\).

In reality, decoupling is not instantaneous. Residual energy transfer to neutrinos and finite-temperature QED corrections produce the quantum-kinetic standard-model prediction
\[
N_\mathrm{eff}^{\mathrm{SM}}=3.044.
\]

### 2.2 Correction to the instant-decoupling values

The report’s instant-decoupling \(N_\mathrm{eff}\) values of \(0.6813\) and \(3.36\) are incorrect and must not be used as stated.

Under the Akita–Yamaguchi convention, instant decoupling after electron–positron annihilation gives \(N_\mathrm{eff}=3.0\) exactly. The number \(0.6813\) is instead the ratio \(\rho_\nu/\rho_\gamma\) for three instantaneously decoupled neutrino species; it is not \(N_\mathrm{eff}\). The \(3.36\) value and the associated formula using \((4/11)^{-4/3}\) should be discarded. The refined value \(3.044\) arises from residual neutrino heating and QED corrections, not from that disputed instant-decoupling expression.

### 2.3 Additional dark radiation and scalar-induced GWs

Any additional relativistic component can contribute to the radiation density and shift the inferred effective number of relativistic species:
\[
N_\mathrm{eff}=3.044+\Delta N_\mathrm{eff}.
\]
Possible sources include additional particles and stochastic GW backgrounds. In the scenario considered here, enhanced primordial curvature perturbations source tensor modes at second order. The resulting scalar-induced GW energy density behaves as radiation and can contribute to \(\Delta N_\mathrm{eff}\).

This contribution depends on the assumed primordial curvature spectrum, cosmological history, and the validity of the perturbative calculation. The stated validity domain is \(\mathcal{P}_\zeta\lesssim0.05\). The mechanism is theoretically motivated but has no conclusive observational detection.

### 2.4 Corrected GW-to-\(\Delta N_\mathrm{eff}\) relation

The dimensionally complete relation is
\[
\Delta N_\mathrm{eff}^{\mathrm{GW}}
=
\frac{\rho_{\mathrm{crit},0}}
{\left(\frac{7}{8}\right)\left(\frac{4}{11}\right)^{4/3}\rho_{\gamma,0}}
\int_0^\infty \frac{df}{f}\,\Omega_{\mathrm{GW},0}(f).
\]
Here \(\Omega_{\mathrm{GW},0}(f)\) is the present-day GW energy density per logarithmic frequency interval, expressed relative to the critical density. The prefactor contains the ratio of present critical density to the photon density, divided by the standard neutrino-to-photon normalization. The spurious \(N_\mathrm{eff}^{0}\) factor in the report’s original section 2.4 formula must be dropped.

A commonly used equivalent form is
\[
\Delta N_\mathrm{eff}\simeq
\frac{\displaystyle\int d\ln f\,\Omega_{\mathrm{GW},0}(f)h^2}
{5.6\times10^{-6}},
\]
where \(h\) is the dimensionless Hubble parameter and the integral covers the relevant GW spectrum.

## 3. Mathematical Framework
### 3.1 Thermal decoupling and temperature ratio

In the Fermi-theory regime, the neutrino interaction rate scales approximately as
\[
\Gamma_\nu\sim G_F^2T^5,
\]
while during radiation domination
\[
H(T)\simeq1.66\sqrt{g_*}\frac{T^2}{M_\mathrm{Pl}}.
\]
Equating these rates gives an order-of-magnitude decoupling estimate,
\[
T_\mathrm{dec}\sim
\left[\frac{1.66\sqrt{g_*}}{G_F^2M_\mathrm{Pl}}\right]^{1/3}.
\]
For \(g_*=10.75\), this simplified estimate is about \(2.54\ \mathrm{MeV}\). It is not a replacement for the detailed kinetic treatment, which places the decoupling band at approximately \(1.5\)–\(2\ \mathrm{MeV}\).

Assuming adiabatic evolution after neutrino decoupling, conservation of entropy in the photon–electron–positron plasma yields
\[
\left(\frac{T_\gamma}{T_\nu}\right)^3
=\frac{11}{4},
\qquad
T_\nu=\left(\frac{4}{11}\right)^{1/3}T_\gamma.
\]

### 3.2 Effective number of relativistic species

After electron–positron annihilation, the conventional radiation-density relation is
\[
\rho_r=\rho_\gamma\left[
1+\frac{7}{8}\left(\frac{4}{11}\right)^{4/3}N_\mathrm{eff}
\right].
\]
Equivalently,
\[
N_\mathrm{eff}
=
\frac{\rho_r/\rho_\gamma-1}
{\left(\frac{7}{8}\right)\left(\frac{4}{11}\right)^{4/3}}.
\]

For three instantaneously decoupled neutrino species, \(\rho_\nu/\rho_\gamma=0.6813\); applying the conventional normalization gives \(N_\mathrm{eff}=3.0\). Quantum-kinetic calculations that include non-instantaneous decoupling and QED corrections instead yield \(N_\mathrm{eff}^{\mathrm{SM}}=3.044\).

### 3.3 GW energy density as dark radiation

With \(\Omega_{\mathrm{GW},0}(f)\) defined relative to \(\rho_{\mathrm{crit},0}\), the GW contribution is
\[
\Delta N_\mathrm{eff}^{\mathrm{GW}}
=
\frac{\rho_{\mathrm{crit},0}}
{\left(\frac{7}{8}\right)\left(\frac{4}{11}\right)^{4/3}\rho_{\gamma,0}}
\int_0^\infty \frac{df}{f}\,\Omega_{\mathrm{GW},0}(f).
\]
The integral \(df/f\) is dimensionless, as is \(\Omega_{\mathrm{GW},0}\). The density ratio in the prefactor is dimensionless, so \(\Delta N_\mathrm{eff}^{\mathrm{GW}}\) is dimensionless as required.

The often-used integrated-spectrum convention is
\[
\Delta N_\mathrm{eff}\simeq
\frac{\int d\ln f\,\Omega_{\mathrm{GW},0}(f)h^2}
{5.6\times10^{-6}}.
\]

## 4. Skeptical Perspectives & Alternative Hypotheses
- **Indirect evidence is not direct detection.** Cosmological data support the standard neutrino contribution and constrain the radiation density, but no experiment has directly detected a relic CνB neutrino.
- **The decoupling temperature is not a single exact threshold.** Neutrino decoupling is gradual. The \(2.54\ \mathrm{MeV}\) result is a naive rate-equals-expansion estimate with an order-unity coefficient; the full kinetic band is about \(1.5\)–\(2\ \mathrm{MeV}\).
- **The GW contribution depends on the model.** Its amplitude and spectrum depend on the primordial curvature spectrum and cosmological assumptions. The stated perturbative treatment is restricted to \(\mathcal{P}_\zeta\lesssim0.05\).
- **Other explanations can raise \(N_\mathrm{eff}\).** Additional relativistic particles or nonstandard thermal histories could also produce \(\Delta N_\mathrm{eff}>0\). A measured excess would not, by itself, identify scalar-induced GWs as its source.
- **No conclusive GW detection establishes this channel.** PTA and LISA observations can test relevant parts of the predicted spectrum, but the scalar-induced background discussed here has not been conclusively detected.

## 5. Verification & Skeptic's Notes
**Skeptic’s score:** 4/6.  
**Math score:** 4/4 [MATH_PROVEN].  
Both scores meet the stated thresholds.

Key archival corrections:

1. Discard the report’s instant-decoupling \(N_\mathrm{eff}\) values \(0.6813\) and \(3.36\). In the Akita–Yamaguchi convention, instant decoupling after electron–positron annihilation gives \(N_\mathrm{eff}=3.0\); \(0.6813\) is \(\rho_\nu/\rho_\gamma\). Discard the \(3.36\) figure and its formula involving \((4/11)^{-4/3}\).
2. Use the dimensionally complete GW expression given in §2.4. Drop the spurious \(N_\mathrm{eff}^{0}\) factor.
3. Describe \(T_\mathrm{dec}\approx2.54\ \mathrm{MeV}\) as a naive, model-dependent estimate. The full kinetic band is approximately \(1.5\)–\(2\ \mathrm{MeV}\); the estimate should not be labeled [GENERAL].
4. Keep the headline status distinction clear: the standard-model CνB and \(N_\mathrm{eff}=3.044\) are indirectly supported, whereas the scalar-induced GW dark-radiation extension remains theoretical and model-dependent.

## 6. Visual Representation
![Gravitational-Wave-Induced Dark Radiation: Standard Thermal Neutrino Decoupling vs Dark-Sector Dark Radiation in Predicting N_eff and the Scalar-Induced Gravitational-Wave Background: Testability via CMB-S4 N_eff, BBN Helium Abundance, and Pulsar-Timing/LISA Spectra](../images/gemini_20261218005118_0.webp)

## 7. Related Concepts
- [[Cosmic Neutrino Background]]
- [[Effective Number of Relativistic Species]]
- [[Big Bang Nucleosynthesis]]
- [[Cosmic Microwave Background]]
- [[Scalar-Induced Gravitational Waves]]
- [[Primordial Black Holes]]
- [[Pulsar Timing Arrays]]
- [[LISA]]

## 9. Mathematical Integrity Report
**Archival note:** The following verification report is preserved verbatim as requested. Where it conflicts with the approved corrections above—especially its treatment of \(0.6813\), \(3.36\), and the GW normalization—the corrected statements in Sections 2–5 are authoritative.

## Math Verification Report

**Concept:** Gravitational-Wave-Induced Dark Radiation: Standard Thermal Neutrino Decoupling vs Dark-Sector Dark Radiation in Predicting N_eff and the Scalar-Induced Gravitational-Wave Background: Testability via CMB-S4 N_eff, BBN Helium Abundance, and Pulsar-Timing/LISA Spectra
**Math Score:** 4/4
**Math Status:** [MATH_PROVEN]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=3; UNDECIDABLE=0; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=0

### Conventions & Validity Audit
The report contains a complete `### Conventions & Symbol Table` (§3.1) and `### Validity Domain & Claim Scope` (§3.2). Conventions are coherent with the crew baseline: natural units ħ=c=k_B=1; metric signature (−,+,+,−); reduced Planck mass M_Pl = (8πG)^−1/2 = 2.435×10¹⁸ GeV explicitly distinguished from m_Pl = 1.221×10¹⁹ GeV; 24 symbols declared with dimensions (G_F [E]⁻², H, T_γ, T_ν, Γ_ν [E]¹; g_*, N_eff, ρ_αβ, a, ΔN_eff, Ω_GW dimensionless; ρ's [E]⁴). No conflicting Planck-mass or unit conventions found. [GENERAL] vs [MODEL-DEPENDENT] scoping is properly used (instant-decoupling N_eff labeled model-dependent; quantum-kinetic 3.044 labeled model-dependent with the correct caveats).

### Equations Extracted
Key equations (per pre-check: 40 relational equations, 24 symbols):
1. Γ_ν ~ G_F²T⁵; H(T) = √(8π³g_*/90M_Pl²) T² ≈ 1.66√g_* T²/M_Pl
2. T_dec = [1.66√10.75/(G_F²M_Pl)]^(1/3) ≈ 2.54 MeV
3. (T_γ/T_ν)³ = g_*s(after)/g_*s(before) = 11/4 ⟹ T_ν = (4/11)^(1/3) T_γ
4. N_eff ≡ (8/7)(11/4)^(4/3)[ρ_r/ρ_γ − 1] (Akita & Yamaguchi convention)
5. ρ_r(before) = (43/4)(π²/30)T⁴; N_eff^instant = 3×(7/8)(4/11)^(4/3) = 0.6813 (post-annihilation, relative to photons)
6. N_eff^SM = 3.0440 ± 0.0002
7. Quantum kinetic Boltzmann: ρ̇_αβ = −Hp∂_p ρ_αβ + [H^vac, ρ] + Φ^mat ρ − ρ Φ^mat* + C_αβ[ρ]
8. ρ_ν,0 = N_eff·(7/8)(4/11)^(4/3) ρ_γ,0; Ω_ν h² = Σm_ν/93.14 eV
9. λ_FS ≈ 91.7 h⁻¹ Mpc; P(k) → P(k)e^{−2(kλ_FS/6)²}
10. ΔN_eff^GW = ∫df/f Ω_GW,0(f) / [(7/8)(4/11)^(4/3)ρ_γ,0]
11. Ω_GW^(2)(k) ∝ ∫dv∫du 𝒦(u,v)𝒫_ζ(uk)𝒫_ζ(vk)

### Dimensional Consistency
Pre-check: 8 CONSISTENT/DIMENSIONLESS, 0 definitive INCONSISTENT, 1 DIMENSION_FLAG, 2 low-confidence flags on ambiguous symbols. My adjudication:

- **Flag 1** `(T_γ/T_ν)³ = 11/4 ⟹ T_ν = (4/11)^(1/3)T_γ` — flagged as [E]⁻⁹ vs [E]¹. **Dismissed:** T_γ and T_ν are both [E]¹ (declared in Symbol Table); their ratio is dimensionless, and the implication T_ν ∝ T_γ is dimensionally trivially correct. The flag arises from the checker treating the symbolic ratio as a T⁻³ monomial, not a real error.
- **Possible mismatch 2** Γ_ν/H — inferred [E]⁰ vs [E]⁰; both sides are dimensionless, consistent. **Dismissed** (ambiguity artefact).
- **Possible mismatch 3** density-matrix Boltzmann equation — ρ_αβ(p,t) is the dimensionless flavor density matrix per the Symbol Table; the mismatch [E]⁹ vs [E]¹⁰ came from the checker treating ρ as ρ(p)-scaled ([E]⁹ from p³ distribution bookkeeping). In quantum-kinetics convention ρ is dimensionless and both sides are [E]¹ (d/dt times dimensionless). **Dismissed** (symbol-reuse artefact, not a real error).
- The decoupling chain Γ_ν ~ G_F²T⁵ ([E]¹) vs H ~ T²/M_Pl ([E]¹), and T_dec = [1.66√g_*/(G_F²M_Pl)]^(1/3): [E^(-2+1+... )] — G_F²M_Pl has [E]⁻³, so the cube root gives [E]¹ ✓. ΔN_eff^GW integral: df/f dimensionless, Ω_GW,0 dimensionless, (7/8)(4/11)^(4/3)ρ_γ,0 has [E]⁴ matching ρ_GW [E]⁴ ✓. All governing equations are dimensionally consistent.

### Dismissed Dimension Flags
1. `(T_γ/T_ν)³ = 11/4 ⟹ T_ν = (4/11)^(1/3)T_γ` — ratio of same-dimension temperatures is dimensionless; the implication is dimensionally correct; checker artefact from treating the ratio as T⁻³.
2. `Γ_ν/H` — both numerator ([E]¹) and denominator ([E]¹) give a dimensionless ratio; flag was low-confidence on ambiguous symbols.
3. `ρ̇_αβ(p)` Boltzmann equation — flavor density matrix is declared dimensionless in the Symbol Table; [E]⁹ vs [E]¹⁰ inference assumed ρ(p) carries p³ measure, contradicting the declared meaning.

### Topological Analysis
Topology Classifier detected structurally valid abstract structures in the flavor-space quantum kinetic formalism: SU(2) flavor density matrix with commutator structure (Lie algebra/Lie group representation theory — valid), the vacuum oscillation Hamiltonian as a connection on flavor-space fiber structure (valid), and homotopy-theoretic classification signatures. Assessment: TOPOLOGICAL_STRUCTURE_VALID for all 4 detected structures. The core physics (FRW thermodynamics, second-order GW sourcing) is not topological; no misuse of topological machinery found.

### Numerical Benchmarks
- **T_dec = [1.66√10.75/(G_F²M_Pl)]^(1/3) = 2.542 MeV** vs claimed 2.54 MeV → CLAIM_VERIFIED (rel. err. 8.6×10⁻⁴) ✓
- **e^(6×20)(2/5)² = 2.087×10⁵¹** vs claimed 2.09×10⁵¹ → CLAIM_VERIFIED (rel. err. 1.6×10⁻³) ✓ — the correction of the previously flawed "1.23×10⁻⁵³" is confirmed
- **3×(7/8)(4/11)^(4/3) = 0.68132** vs claimed 0.6813 → CLAIM_VERIFIED (rel. err. 3.2×10⁻⁵) ✓
- **Benchmark validator: BENCHMARK_MATCHES** — M_Pl = 2.43536×10¹⁸ GeV (CODATA/PDG, DOI:10.1093/ptep/ptac097) matches the report's reduced-Planck-mass value; Planck 2018 cosmological parameters matched.
- The "instant-decoupling N_eff = 3.36" reconciliation: the report's own algebra (Eq. 3 chain) is internally consistent — pre-annihilation N_eff = 3 exactly (both numerator and reference denominator equal 3·(7/8)·2·3·π²/30 T⁴), and the 3.36 ≈ (7/8)·3·(11/4)^(4/3)·(4/11)^(4/3)-type textbook figure is correctly identified as a different-convention statement, not an error in the current draft.

### Assessment
All three previously flagged defects have been corrected and each corrected number reproduces exactly under independent numerical evaluation (T_dec = 2.542 MeV, 2.09×10⁵¹, 0.6813), with the N_eff convention reconciliation now internally coherent under the Akita & Yamaguchi definition. The single DIMENSION_FLAG and both low-confidence flags are dismissed as symbol-meaning artefacts (temperature ratios and dimensionless flavor density matrices), leaving zero INCONSISTENT verdicts, zero STEP_INVALID, and zero LIMIT_MISMATCH. With a complete symbol table, coherent conventions, valid topological structures, and multiple benchmark/claim matches, the report earns a Math Score of 4/4 and status [MATH_PROVEN] for its mathematical framework — while its physical claims remain properly labeled [VERIFIED-indirect] / [THEORETICAL] where direct detection is absent.
