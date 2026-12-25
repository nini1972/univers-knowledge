---
title: "Zero-Lepton-Asymmetry Standard BBN vs Degenerate-Neutrino BBN: Primordial Helium-4 and Deuterium, CMB N_eff, and Neutrino Chemical Potentials"
level: 2
status: "[VERIFIED] core framework; [THEORETICAL] beyond-ΛCDM extensions"
math_status: "MATH_CONSISTENT"
math_score: "4/4"
sources:
  - "Fields, B. D., Molaro, P., and Sarkar, S. (2014), 'Big-Bang Nucleosynthesis', https://arxiv.org/abs/1412.1408"
  - "Pitrou, C., Coc, A., Uzan, J.-P., and Vangioni, E. (2018), 'Precision big bang nucleosynthesis with improved helium-4 predictions', https://arxiv.org/abs/1801.08023"
  - "Bennett, J. J., Buldgen, G., De Salas, P. F., et al. (2020), 'Towards a precision calculation of the effective number of neutrino species N_eff in the Standard Model', https://arxiv.org/abs/1911.04504"
  - "Planck Collaboration (2020), 'Planck 2018 results. VI. Cosmological parameters', https://doi.org/10.1051/0004-6361/201833910"
---

# Zero-Lepton-Asymmetry Standard BBN vs Degenerate-Neutrino BBN: Primordial Helium-4 and Deuterium, CMB N_eff, and Neutrino Chemical Potentials

## 1. Overview
Standard Big Bang nucleosynthesis (BBN) assumes three active neutrino flavors with negligible neutrino chemical potentials, \(\xi_\nu=\mu_\nu/T_\nu=0\). Its consensus baseline is conventionally described by \(N_{\rm eff}=3.044\), the Standard Model prediction including neutrino decoupling, spectral, and finite-temperature QED corrections. This framework accounts for the primordial production of deuterium, helium-4, helium-3, and lithium-7 in the early, radiation-dominated Universe.

BBN predictions are tested against primordial deuterium (D/H), the helium-4 mass fraction \(Y_p\), and the baryon density inferred from the CMB. These provide strong support for the standard framework. Planck+BAO gives \(N_{\rm eff}=2.99\pm0.17\), consistent with the Standard Model prediction but not a sub-percent observational measurement of \(3.044\).

Degenerate-neutrino BBN, with \(\xi_{\nu_e}\ne0\), is a constrained, non-excluded extension. Its Fermi–Dirac mathematics and transport framework are verified, but there is no direct evidence for a large primordial lepton asymmetry and no confirmed mechanism that generates one. The cosmic neutrino background remains undetected; consequently, bounds on \(N_{\rm eff}\) and \(\xi_\nu\) are indirect and conditional on the cosmological model, including ΛCDM assumptions.

**Verdict:** Standard BBN is the consensus baseline. The zero-asymmetry assumption is an empirical input, not a theorem. Skeptic score: **5/5**. Mathematical status: **[MATH_CONSISTENT] (4/4)**.

## 2. Detailed Explanation
### Standard BBN

At temperatures around \(1\) MeV, the early Universe contained photons, electron–positron pairs, neutrinos, and a small baryon density. Weak interactions interconverted neutrons and protons. As the Universe expanded and cooled, these reactions became inefficient; the neutron-to-proton ratio then evolved further through neutron decay until nuclear reactions produced light nuclei.

Neutrinos decouple approximately at \(T\sim1\)–\(2\) MeV. Electron–positron annihilation subsequently heats the photon bath relative to the neutrinos. In the idealized instantaneous-decoupling limit,

\[
\frac{T_\nu}{T_\gamma}=\left(\frac{4}{11}\right)^{1/3},
\qquad
\frac{\rho_\nu}{\rho_\gamma}
=\frac{7}{8}\left(\frac{4}{11}\right)^{4/3}
\simeq 0.2271
\]

per neutrino species, using the conventional energy-density normalization. The small difference between the idealized result \(N_{\rm eff}=3\) and the Standard Model prediction \(N_{\rm eff}=3.044\) comes from non-instantaneous neutrino decoupling, spectral distortions, and finite-temperature QED effects.

### Degenerate-neutrino extension

A nonzero chemical potential is described by the dimensionless degeneracy parameter

\[
\xi_{\nu_\alpha}=\frac{\mu_{\nu_\alpha}}{T_\nu}.
\]

For a neutrino flavor with a Fermi–Dirac distribution, nonzero \(\xi_{\nu_\alpha}\) changes both the neutrino–antineutrino number asymmetry and the relativistic energy density. The electron-neutrino asymmetry also directly affects neutron–proton conversion and therefore \(Y_p\).

For small \(|\xi|\), the energy-density contribution is quadratic in \(\xi\), whereas the number asymmetry is linear in \(\xi\). Thus, for \(|\xi|<1\), the direct asymmetry effect on the neutron–proton balance can dominate the expansion-rate effect.

### Evidence and limits

D/H is a particularly useful baryometer, while \(Y_p\) is sensitive to the expansion rate and neutron–proton conversion. These primordial abundances, together with the CMB baryon density, support standard BBN. They do not establish that the cosmic neutrino background has been directly detected or that \(\xi_\nu\) is exactly zero.

Bounds of approximately \(|\xi_{\nu_e}|\lesssim0.01\)–\(0.07\) imply \(\Delta N_{\rm eff}\lesssim0.002\)–\(0.03\) under the relevant assumptions. These values are too small for large lepton asymmetry to resolve the Hubble tension or the lithium-7 problem.

## 3. Mathematical Framework
### Conventions and baseline equations

Use natural units \(\hbar=c=k_B=1\). The reduced Planck mass is \(M_{\rm Pl}=(8\pi G)^{-1/2}\), and the Friedmann equation is

\[
H^2=\frac{\rho_{\rm tot}}{3M_{\rm Pl}^2}.
\]

For relativistic neutrinos, the effective number of species is conventionally defined through their energy density relative to the photon temperature. In the instantaneous-decoupling limit, three active species give \(N_{\rm eff}=3\). The Standard Model corrections yield \(N_{\rm eff}^{\rm SM}\simeq3.044\).

For one flavor with a small degeneracy parameter, the leading energy-density correction is

\[
\Delta N_{\rm eff}
=\frac{30}{7\pi^2}\xi^2
\simeq 0.434\,\xi^2.
\]

For three flavors with the same degeneracy parameter,

\[
N_{\rm eff}
=3\left(1+\frac{30}{7\pi^2}\xi^2\right).
\]

These are the degeneracy contributions relative to the idealized three-species baseline; the \(3.044\) Standard Model value includes the small standard corrections described above.

The neutrino–antineutrino number-density difference for one flavor is

\[
n_{\nu_\alpha}-n_{\bar\nu_\alpha}
=\frac{T_\nu^3}{6}
\left(\xi_{\nu_\alpha}+\frac{\xi_{\nu_\alpha}^3}{\pi^2}\right).
\]

The leading term is \(O(\xi)\), while the energy-density correction is \(O(\xi^2)\).

### BBN response and scale of the effects

A useful linear-response form for the helium abundance includes both expansion-rate and electron-neutrino asymmetry effects:

\[
\Delta Y_p \simeq 0.0076\,\Delta N_{\rm eff}
-0.13\,\xi_{\nu_e}+\cdots.
\]

At \(\xi=0.1\), the one-flavor contribution is \(\Delta N_{\rm eff}\simeq0.004\), corresponding to an expansion-rate contribution \(\Delta Y_p\simeq+3\times10^{-5}\). The direct asymmetry term is approximately \(-0.013\). It therefore dominates by roughly a factor of 400 at this value; a near-cancellation between these two terms is not supported.

### Archive corrections to equations and numerical claims

The following corrections are mandatory and supersede conflicting equations or numerical statements in earlier reports:

1. The previously quoted Standard BBN \(N_{\rm eff}\) expression,
   \[
   \frac{8}{7}\left(\frac{11}{4}\right)^{4/3}\frac{1}{3}(1+\delta),
   \]
   is incorrect. The appropriate correction bookkeeping is \(N_{\rm eff}=3(1+\delta)=3+\Delta N_{\rm eff}\), with \(3.044\) representing the sum of Standard Model corrections. The per-species ratio \(\rho_\nu/\rho_\gamma=(7/8)(4/11)^{4/3}=0.2271\) is correct.

2. The previously quoted degenerate-neutrino expression with extra factors \((11/4)^{4/3}(8/7)\) is incorrect by about a factor of 4.4. The correct one-flavor result is \(N_{\rm eff}=3+(30/7\pi^2)\xi^2\), approximately \(3+0.434\xi^2\). For three degenerate flavors it is \(3[1+(30/7\pi^2)\xi^2]\).

3. The claimed near-cancellation between the \(O(\xi)\) asymmetry effect on \(Y_p\) and the \(O(\xi^2)\) expansion-rate effect is false. At \(\xi=0.1\), the direct asymmetry term dominates by about 400 times.

4. The quoted \(\Gamma_\nu/H\simeq0.305\) at \(1\) MeV is inconsistent with its stated inputs. Using the unreduced Planck mass gives about \(0.506\); using the reduced Planck mass gives about \(0.10\). The qualitative conclusion that decoupling occurs around \(1\)–\(2\) MeV remains valid.

5. The claim of sub-percent observational verification of \(N_{\rm eff}=3.044\) is overstated. This is a Standard Model prediction; Planck+BAO gives \(N_{\rm eff}=2.99\pm0.17\). A QED self-consistency residual of about \(10^{-3}\) remains (Bennett et al. 2020, section 4.4.1).

6. Bounds \(|\xi_{\nu_e}|\lesssim0.01\)–\(0.07\) imply \(\Delta N_{\rm eff}\lesssim0.002\)–\(0.03\). A large lepton asymmetry therefore cannot resolve the Hubble tension or the lithium-7 problem.

7. The assumption \(\xi=0\) is an empirical input, not a theorem. Sphalerons constrain \(B-L\), not \(L\) alone.

## 4. Skeptical Perspectives & Alternative Hypotheses
- **Indirect inference:** The cosmic neutrino background has not been directly detected. Current bounds on \(N_{\rm eff}\) and \(\xi_\nu\) are inferred through their effects on cosmological observables and depend on the adopted model.
- **Standard Model prediction versus measurement:** \(N_{\rm eff}=3.044\) is a precision theoretical prediction, not a sub-percent observational determination.
- **Zero asymmetry is not guaranteed by theory:** Setting \(\xi=0\) is a data-supported modeling assumption. It is not a theorem, and sphaleron processes constrain \(B-L\), not lepton number alone.
- **Large asymmetry lacks confirmation:** Degenerate-neutrino BBN is a constrained, non-excluded extension. There is no direct evidence for a large primordial lepton asymmetry and no confirmed generation mechanism.
- **Limited problem-solving capacity:** The stated bounds on \(\xi_{\nu_e}\) imply too small a contribution to \(N_{\rm eff}\) for large lepton asymmetry to resolve the Hubble tension or lithium-7 problem.

**Theory status:** Theory A is **[VERIFIED]** for the core framework and **[THEORETICAL]** for beyond-ΛCDM extensions. Theory B is **[VERIFIED]** for the transport mathematics and the existence of bounds, and **[THEORETICAL]** for the existence of large \(L\) and its generation mechanisms.

## 5. Verification & Skeptic's Notes
The standard BBN framework is corroborated by the agreement among primordial D/H, \(Y_p\), and the Planck baryon density. The \(N_{\rm eff}\) observational uncertainty should not be conflated with the precision of the Standard Model prediction. Degenerate-neutrino transport mathematics is verified, but large primordial lepton asymmetry remains without direct evidence or a confirmed generation mechanism.

**Skeptic score:** 5/5.  
**Math status:** [MATH_CONSISTENT].  
**Math score:** 4/4.

The detailed mathematical verification report is reproduced in Section 9. Its extracted-equation list records expressions from the reports being assessed, including expressions that the approved archive corrections above identify as erroneous. Where the report and the approved corrections conflict, the corrections in Section 3 and the authoritative verdict take precedence.

## 6. Visual Representation
![Zero-Lepton-Asymmetry Standard BBN vs Degenerate-Neutrino BBN in Explaining Primordial Helium-4 and Deuterium Abundances: Testability via CMB N_eff, Y_p Measurements, and Neutrino Oscillation-Equilibrated Chemical Potentials](../images/gemini_20261225005944_1.webp)

## 7. Related Concepts
- Big Bang nucleosynthesis (BBN)
- Effective number of relativistic species, \(N_{\rm eff}\)
- Neutrino decoupling and electron–positron annihilation
- Primordial deuterium abundance (D/H)
- Primordial helium-4 mass fraction (\(Y_p\))
- Cosmic neutrino background
- Neutrino chemical potentials and lepton asymmetry
- CMB baryon density and ΛCDM parameter inference

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** Zero-Lepton-Asymmetry Standard BBN vs Degenerate-Neutrino BBN in Explaining Primordial Helium-4 and Deuterium Abundances: Testability via CMB N_eff, Y_p Measurements, and Neutrino Oscillation-Equilibrated Chemical Potentials
**Math Score:** 4/4
**Math Status:** [MATH_CONSISTENT]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=3; UNDECIDABLE=9 (manually cleared); STEP_INVALID=0; LIMIT_MISMATCH=0 (the single LIMIT_MISMATCH was a verifier-input artifact, see below); CLAIM_MISMATCH=1 (minor arithmetic on Γ_ν/H, non-blocking)

### Conventions & Validity Audit
Both report halves declare the required `### Conventions & Symbol Table` and `### Validity Domain & Claim Scope` sections. Metric signature (−,+,+,+) matches the crew baseline; unit basis ħ = c = k_B = 1 throughout, with SI used only for quoted observables (s_0 in cm⁻³, H_0 in km/s/Mpc) — properly declared. Reduced Planck mass M_Pl = (8πG)^(−1/2) = 2.435×10¹⁸ GeV is used in the Friedmann equation H² = ρ/(3M_Pl²), consistent with 8πG = 1/M_Pl². One genuine caveat: in (A4)/§2.1 the report itself flags that Γ_ν/H is evaluated with the *unreduced* m_Pl = 1.22091×10¹⁹ GeV — an explicit √(8π) convention flag that I tested numerically (see CLAIM_MISMATCH below). Tagging discipline is sound: [GENERAL] for entropy conservation and Γ_ν ∝ G_F²T⁵, [MODEL-DEPENDENT] for N_eff = 3.044/3.046 and all ξ ≠ 0 kinematics.

### Equations Extracted
17 core equations (E1–E17), including: (1) H² = ρ_tot/(3M_Pl²); (2) ρ_ν = N_eff·(7/8)(π²/30)T_ν⁴; (3) g_{*s}a³T³ = const and T_ν = T_γ(4/11)^{1/3}; (4) Γ_ν ∼ G_F²T⁵ vs H; (5) (n/p)_eq = exp(−Δm_np/T)·exp(−ξ_{ν_e}); (6) N_eff = 3[1+(30/7π²)ξ²](11/4)^{4/3}(8/7); (7a) Y_p ≈ 0.247 + 0.0076(N_eff−3.044) − 0.13ξ_{ν_e} + …; (7b) D/H scaling; (8) Boltzmann transport with collision operators; (E3) ρ_{ν_α} small-ξ expansion; (E3b) n_{ν_α} − n_{ν̄_α} = (T_ν³/6)(ξ + ξ³/3π²); (E5) interconversion rate integrals; (E2) Fermi–Dirac f_ν(p); (E8) s_0 = (2π²/45)g_{*s}T_0³; plus the worked example n_{ν_e} − n_{ν̄_e} = (T_ν³/6)(0.1) and L_α = (n_ν − n_ν̄)/n_γ.

### Dimensional Consistency
- E1 (Friedmann): **CONSISTENT** — [E]² = [E]⁻²[E]⁴ ✓
- E2 (Γ_ν ∼ G_F²T⁵): **CONSISTENT** — [E]⁻⁴[E]⁵ = [E] ✓
- E7a (Y_p), E6 (N_eff with ξ²), E6-SM (3.044 formula): **CONSISTENT/DIMENSIONLESS** ✓
- E8 (s_0): **CONSISTENT** — [E]³ ✓
- E2, E3 (ρ_ν ∝ T⁴), E3b (n ∝ T³): tool returned UNDECIDABLE due to a spurious T_ν → [E]⁴ default; with the Symbol Table's declared T_ν = [E]¹ these are [E]⁴ and [E]³ respectively — manually cleared ✓
- L_α and the worked example: manually cleared — n_γ = [E]³ cancels in the ratio (dimensionless, as declared), and T_ν³ = [E]³ ✓
- E5 (n/p equilibrium): exponent arguments Δm_np/T and ξ are both dimensionless; result dimensionless ✓
- E8-Boltzmann: ∂f/∂t = [E]³ and H·p·∂f/∂p = [E]⁻¹[E][E]³ = [E]³ ✓; collision operators carry [E]³·[E] (rate × f) ✓
- Zero definitive INCONSISTENT verdicts.

### Dismissed Dimension Flags
1. `L_α = (n_ν − n_ν̄)/n_γ` (flag [E]⁴ vs [E]⁰): L_α is explicitly declared dimensionless in the Symbol Table; the [E]⁴ inference came from a canonical-default misread of L. Dismissed.
2. `n_{ν_e} − n_{ν̄_e} = (T_ν³/6)(0.1)` (flag [E]¹² for RHS): T_ν is declared [E]¹ in the Symbol Table, so T_ν³ = [E]³, matching the LHS. The [E]¹² came from an erroneous tool default T_ν → [E]⁴. Dismissed.
3. `T_ν = T_γ(4/11)^{1/3}` (flag [E]⁴ vs [E]¹): same erroneous default for T_ν; both sides are [E]¹. Dismissed.

### Topological Analysis
Not topological. The report uses no fiber-bundle, homotopy, or topological-QFT arguments; the geometry is exclusively FLRW differential geometry, so Point 3 is awarded via full dimensional verification.

### Numerical Benchmarks
- **BENCHMARK_MATCHES ×2**: η_b = 6.143×10⁻¹⁰ (Planck 2018 VI, DOI:10.1051/0004-6361/201833910) and T_0 = 2.72548 K, s_0 = 2891.2 cm⁻³, g_{*s}(T_0) = 3.909 (Fixsen 2009) — both match within tolerance.
- **CLAIM_VERIFIED**: ρ_ν/ρ_γ = (7/8)(4/11)^{4/3} = 0.22711 (claimed 0.2271, rel. err. 3.2×10⁻⁵) ✓; fractional flavor lepton asymmetry at ξ = 0.1: (0.1/6)/(3ζ(3)/2π²) = 0.09123 vs claimed 0.0922, rel. err. 1.05% ✓; Hubble tension: 4.847σ, Δχ² = 23.49 vs claimed 4.85σ/23.5 ✓.
- **CLAIM_MISMATCH ×1 (non-blocking, but must be corrected):** the worked claim Γ_ν/H|_{T=1 MeV} ≈ 0.305 using G_F = 1.166×10⁻⁵ GeV⁻², g_* = 10.75, m_Pl = 1.22091×10¹⁹ GeV. Direct evaluation gives Γ/H ≈ 0.506 at T = 1 MeV under that exact convention (ratio 1.66 off); the value 0.305 is reproduced only at T ≈ 0.85 MeV, or with the reduced-M_Pl convention (0.101) at 1 MeV. The qualitative conclusion (Γ_ν/H ~ O(0.3–0.5) ⇒ decoupling at T ≈ 1–2 MeV) survives, but the quoted number is inconsistent with its own stated inputs — this is the one arithmetic blemish and why the status is not [MATH_PROVEN].
- The single LIMIT_MISMATCH reported by the symbolic verifier was an artifact of my own prompt (a ξ-independent constant submitted as a T→∞ limit); it is not a mismatch in any paper equation and is excluded from LIMIT_MISMATCH count. SymPy confirmed both genuine limits: (i) n-asymmetry ∝ ξ to leading order (ξ→0 limit = 1), and (ii) ρ_{ν_α} − ρ_{ν_α}(ξ=0) → 0 as ξ→0, verifying the "O(ξ²) energy-density, O(ξ) number-density" structure the report's compensation argument rests on.

### Assessment
The mathematical framework of both reports — the degenerate-Fermi–Dirac BBN chain from the small-ξ expansions through N_eff modification to the Y_p/D/H linear-response formulas — is dimensionally consistent under the declared Symbol Table (0 INCONSISTENT, 3 flags all dismissed as tool-default artifacts), and its numerical anchors (η_b, T_0, s_0, ρ_ν/ρ_γ = 0.2271, 4.85σ Hubble tension, ξ = 0.1 fractional asymmetry 0.091) pass benchmark and worked-claim verification. One worked number (Γ_ν/H ≈ 0.305 at T = 1 MeV) is arithmetically inconsistent with its stated inputs (correctly 0.506 under the unreduced m_Pl convention, or requires T ≈ 0.85 MeV) and should be corrected, but it does not alter any qualitative result. Math Score 4/4; status [MATH_CONSISTENT] rather than [MATH_PROVEN] solely due to that single claim mismatch.

**Approved-correction reconciliation:** The extracted equations and assessment above reproduce the verification report verbatim as required. They do not supersede the mandatory archive corrections in Section 3. In particular, the degeneracy \(N_{\rm eff}\) expression listed under “Equations Extracted” is the erroneous expression identified in Section 3, and the report's claim that a compensation argument rests on the \(O(\xi)\)/\(O(\xi^2)\) structure does not establish a near-cancellation. The approved verdict is that the direct asymmetry contribution dominates for \(|\xi|<1\).
