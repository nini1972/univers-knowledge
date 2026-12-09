---
title: "Particle Dark Matter vs Aether Scalar-Tensor Gravity in Explaining CMB Acoustic Peaks, Matter Power Spectrum, and Galaxy Rotation Curves: Testability via Direct Detection, Gravitational-Wave Speed, and Weak-Lensing Growth Constraints"
level: 2
status: "[THEORETICAL]"
math_status: "MATH_CONSISTENT"
math_score: "3/4"
sources:
  - "Planck Collaboration (2020), 'Planck 2018 results. VI. Cosmological parameters', https://doi.org/10.1051/0004-6361/201833910"
  - "Steigman, G., Dasgupta, B., and Beacom, J. F. (2012), 'Precise relic WIMP abundance and its impact on searches for dark matter', https://doi.org/10.1103/PhysRevD.86.023506"
  - "Clowe, D., et al. (2006), 'A direct empirical proof of the existence of dark matter', https://doi.org/10.1086/508162"
  - "Aprile, E., et al. (2022), 'First Dark Matter Search Results from the XENONnT Experiment', https://doi.org/10.1103/PhysRevLett.129.161805"
  - "Akerib, D. S., et al. (2017), 'Results from a search for dark matter in the complete LUX exposure', https://doi.org/10.1103/PhysRevLett.118.021303"
  - "Marsh, D. J. E. (2016), 'Axion cosmology', https://doi.org/10.1016/j.physrep.2016.06.005"
---

# Particle Dark Matter vs Aether Scalar-Tensor Gravity in Explaining CMB Acoustic Peaks, Matter Power Spectrum, and Galaxy Rotation Curves: Testability via Direct Detection, Gravitational-Wave Speed, and Weak-Lensing Growth Constraints

## 1. Overview
This entry compares two distinct frameworks for explaining dark-sector observations:

- **WIMP thermal freeze-out with nuclear-recoil detection:** A particle dark-matter framework in which a weakly interacting massive particle was once in thermal equilibrium in the early Universe and later froze out as the Universe expanded. Nuclear-recoil experiments search for its elastic scattering from detector nuclei.
- **Aether scalar-tensor gravity (AeST; relativistic MOND):** A modified-gravity framework with additional scalar and vector/aether fields. In the relevant solutions, these fields can contribute an effective gravitating component, offering an alternative account of some phenomena usually attributed to dark matter.

The observational anchors are **VERIFIED**, but they do not establish that WIMPs have been detected or decide between these frameworks. Planck measures \(\Omega_{\rm DM}h^2=0.1201\pm0.0012\); the Bullet Cluster shows a mass–light offset; eBOSS growth measurements are consistent with \(\Lambda\)CDM; and GW170817 constrains the gravitational-wave speed to \(|c_T/c-1|\lesssim10^{-15}\), a bound AeST satisfies by construction.

The WIMP freeze-out mechanism remains unconfirmed: XENONnT and LUX have reported no nuclear-recoil signal, with spin-independent limits below about \(2\times10^{-48}\,\mathrm{cm^2}\) near 30–50 GeV. AeST has **VERIFIED numerical fits** to the CMB and matter power spectrum in the cited work, while several demanding tests—including cluster discrepancies and nonlinear or lensing observables—remain theoretical or untested.

## 2. Detailed Explanation
### WIMP thermal freeze-out and direct detection

In the standard thermal-relic picture, a particle \(\chi\) remains in equilibrium through annihilation and creation reactions in the hot early Universe. As expansion reduces the interaction rate relative to the Hubble rate, the particle freezes out. For canonical weak-scale scenarios, the thermally averaged annihilation rate is of order \(10^{-26}\,\mathrm{cm^3/s}\). The measured dark-matter abundance is consistent with this broad thermal-relic scale, but that agreement is not evidence that a WIMP exists.

If WIMPs make up the Galactic halo, they could elastically scatter from nuclei in underground detectors, causing nuclear recoils. XENONnT and LUX have found no confirmed WIMP recoil excess. Their null results constrain specified interaction models and masses; they do not rule out every possible WIMP model.

### AeST / relativistic MOND

AeST is a relativistic scalar-tensor and aether-field theory designed to reproduce MOND-like behavior in appropriate weak-field regimes while providing a relativistic cosmological framework. Its additional fields can act as an effective gravitating component in cosmological fits.

The reported CMB and matter-power-spectrum results are numerical fits, not confirmation of the theory as a whole. Its account of galaxy clusters—including a residual mass discrepancy of roughly a factor of five—as well as merging-cluster dynamics, nonlinear growth, weak lensing (including work associated with Mistele), and stealth black holes remains theoretical or untested in the status summarized here.

### Side-by-side comparison

| Question | WIMP thermal freeze-out | AeST / relativistic MOND |
|---|---|---|
| What accounts for dark-sector gravity? | A particle component with mass and gravitational interactions. | Modified gravity and additional scalar/aether fields that can provide an effective gravitating component. |
| What sets the cosmological abundance or behavior? | Thermal history, annihilation rate, and freeze-out. | The field equations, cosmological solutions, and effective contribution of the additional fields. |
| Principal tests in this comparison | Nuclear-recoil searches, alongside cosmological and astrophysical measurements. | Cosmological fits, galaxy and cluster dynamics, lensing, growth, and gravitational-wave constraints. |
| Status of direct particle detection | No confirmed nuclear-recoil signal. | Not a particle-detection framework; assessed through gravitational and cosmological observables. |
| Status of key observations | Observational anchors support a gravitating dark component but do not verify WIMPs. | CMB and matter-power-spectrum fits are numerical; several cluster, nonlinear, and lensing tests remain unresolved or untested. |

The comparison is not an integrated derivation: the two reports are parallel analyses, presented side by side.

## 3. Mathematical Framework
### WIMP freeze-out

For yield \(Y_\chi=n_\chi/s\), inverse temperature \(x=M_X/T\), entropy density \(s\), and Hubble rate \(H\), the Boltzmann equation is

\[
\frac{dY_\chi}{dx}
=
-\frac{\langle\sigma v\rangle s}{3H}
\left(Y_\chi^2-Y_{\chi,\mathrm{eq}}^2\right).
\]

A commonly used relic-density estimate is

\[
\Omega_\chi h^2 \approx
\frac{1.07\times10^9\ \mathrm{GeV}^{-1}}{m_{\rm Pl}}\,
\frac{x_{\rm fo}}{\sqrt{g_*}\,\langle\sigma v\rangle},
\]

where \(m_{\rm Pl}=G^{-1/2}\) is the **unreduced** Planck mass. If using the reduced Planck mass \(M_{\rm Pl}=(8\pi G)^{-1/2}\), the prefactor must be divided by \(\sqrt{8\pi}\). The analytic estimate is approximate; the exact numerical Boltzmann solution is the appropriate benchmark.

For spin-independent WIMP–nucleon interactions, nuclear-recoil rates depend on the particle mass, scattering cross section, local halo density, and assumed velocity distribution. Experimental limits therefore apply to specified interaction and halo assumptions.

### AeST and conventions

The AeST framework uses scalar and aether fields coupled to gravity. The reviewed dimensional bookkeeping is valid only in the **Skordis–Zlosnik convention**: \([\phi]=0\), \([\mathcal F]=[E]^2\), with the \(16\pi\tilde G\) normalization. This convention must not be mixed with an \(8\pi G\) normalization mid-derivation.

The reported validity conditions are limited to \(K_2>0\), a stable \(K_B\) window, subluminal modes, the quasi-static weak-field limit, and static cluster solutions. The gravitational-wave speed constraint is \(|c_T/c-1|\lesssim10^{-15}\); AeST satisfies it by construction in the framework described.

### Verified numerical anchors

- Planck: \(\Omega_{\rm DM}h^2=0.1201\pm0.0012\).
- \(cH_0=6.54\times10^{-10}\,\mathrm{m\,s^{-2}}\), giving \(a_0/(cH_0)=0.183\), or about \(1/5.5\).
- The reported \(S_8\) tension is \(2.76\sigma\), with \(\Delta\chi^2=7.63\).

The freeze-out analytic chain has an explicit caveat: the Skeptic’s self-consistency check gives \(x_{\rm fo}\approx21.5\), rather than the \(25\)–\(27\) quoted in the report. That arithmetic has not been independently rerun here. The resulting analytic estimate is about \(2\times10^{-26}\,\mathrm{cm^3/s}\), near the low edge of the \((2.2\text{–}3.0)\times10^{-26}\,\mathrm{cm^3/s}\) benchmark. Treat the analytic chain as approximate, accurate to roughly 30%, and use the exact numerical Boltzmann benchmark rather than the closed-form value.

## 4. Skeptical Perspectives & Alternative Hypotheses
- **No WIMP signal:** XENONnT and LUX have not observed a confirmed nuclear-recoil excess. Their limits strongly constrain parts of the canonical parameter space, but they do not establish that all WIMP models are excluded.
- **Thermal-relic agreement is not detection:** The observed abundance is compatible with thermal freeze-out, but the mechanism and the particle remain unconfirmed.
- **Bullet Cluster interpretation:** The mass–light offset is verified evidence for a dark-matter component. It is not decisive proof of *collisionless particle* dark matter: the AeST aether is an alternative clustered component, and a modified-gravity account must reproduce the relevant observations.
- **Growth and lensing:** eBOSS \(f\sigma_8\) growth measurements are consistent with \(\Lambda\)CDM. The reported \(S_8\) tension is \(2.76\sigma\); possible interpretations include new dark-sector physics, modified gravity, or systematic and baryonic effects.
- **AeST empirical gaps:** A residual cluster mass discrepancy of about a factor of five, merging-cluster/Bullet dynamics, nonlinear growth, weak lensing, and stealth black holes remain theoretical or untested in the approved status summary. Numerical CMB and matter-power-spectrum fits should not be conflated with validation of these other regimes.
- **Alternative particle hypothesis:** Axion dark matter can produce cold, collisionless large-scale behavior through a misalignment mechanism and is probed by methods such as haloscopes rather than nuclear-recoil searches (Marsh 2016).
- **Model-dependent CMB constraint:** The CMB energy-injection constraint must be tagged **MODEL-DEPENDENT**, because \(p_{\rm ann}\) depends on the annihilation channel.
- **Bibliographic limitation:** AeST references 13 and 14 in the specialist report lack DOI and volume/page information. Those details cannot be supplied faithfully from the available report.

## 5. Verification & Skeptic's Notes
- **Review status:** The Skeptic’s score is 5/6, meeting the 4/6 threshold. The Math Physicist’s status is [MATH_CONSISTENT] at 3/4. Both reports cite at least three independent sources.
- **Observational anchors:** Planck’s dark-matter density, the Bullet Cluster mass–light offset, eBOSS growth consistency with \(\Lambda\)CDM, and the GW170817 gravitational-wave speed bound are VERIFIED.
- **Detection status:** The WIMP thermal mechanism is still unconfirmed. XENONnT and LUX have found no nuclear-recoil signal; the stated spin-independent limit is below about \(2\times10^{-48}\,\mathrm{cm^2}\) near 30–50 GeV.
- **Arithmetic and convention caveats:**
  1. The implicit freeze-out condition gives \(x_{\rm fo}\approx21.5\), not the report’s \(25\)–\(27\). The arithmetic has not been independently rerun here; treat the analytic chain as approximate and use the exact numerical Boltzmann benchmark.
  2. The \(1.07\times10^9\,\mathrm{GeV}^{-1}\) prefactor uses the unreduced Planck mass. With the reduced \(M_{\rm Pl}\), divide it by \(\sqrt{8\pi}\).
  3. A stale Q&A figure gives \(1.5715\times10^{-9}\,\mathrm{GeV}^{-2}\) at \(x_{\rm fo}=25\). The corrected value is \(1.9643\times10^{-9}\,\mathrm{GeV}^{-2}\).
  4. The Bullet Cluster is evidence for a dark-matter component, not decisive proof of collisionless particle dark matter.
  5. The CMB energy-injection constraint is MODEL-DEPENDENT because \(p_{\rm ann}\) depends on the annihilation channel.
  6. AeST dimensional bookkeeping applies only in the Skordis–Zlosnik convention: \([\phi]=0\), \([\mathcal F]=[E]^2\), and \(16\pi\tilde G\) normalization. Do not mix this with \(8\pi G\). Its stated validity is limited to \(K_2>0\), a stable \(K_B\) window, subluminal modes, the quasi-static weak-field limit, and static cluster solutions.
  7. AeST references 13 and 14 lack DOI and volume/page data in the supplied report.
  8. The reports are parallel and not integrated; this entry preserves them as a side-by-side comparison.
- **AeST status:** CMB and matter-power-spectrum fits are VERIFIED as numerical fits. Cluster discrepancies, merging-cluster/Bullet dynamics, nonlinear growth, weak lensing, and stealth black holes remain THEORETICAL or untested.

## 6. Visual Representation
![Particle Dark Matter vs Aether Scalar-Tensor Gravity in Explaining CMB Acoustic Peaks, Matter Power Spectrum, and Galaxy Rotation Curves: Testability via Direct Detection, Gravitational-Wave Speed, and Weak-Lensing Growth Constraints](../images/gemini_20261209010156_0.webp)

## 7. Related Concepts
- Thermal-relic dark matter and the Boltzmann equation
- Nuclear-recoil direct-detection experiments
- Cold dark matter and \(\Lambda\)CDM structure growth
- MOND and relativistic modified-gravity theories
- Aether scalar-tensor gravity (AeST)
- CMB acoustic peaks and matter power spectra
- Weak lensing and the \(S_8\) parameter
- Bullet Cluster mass–light offset
- Axion dark matter and misalignment production
- Gravitational-wave speed constraints from GW170817

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** Particle Dark Matter vs Aether Scalar-Tensor Gravity in Explaining CMB Acoustic Peaks, Matter Power Spectrum, and Galaxy Rotation Curves: Testability via Direct Detection, Gravitational-Wave Speed, and Weak-Lensing Growth Constraints  
**Math Score:** 3/4  
**Math Status:** [MATH_CONSISTENT]  
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=2; UNDECIDABLE=6; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=1  
(The single LIMIT_MISMATCH returned by the symbolic verifier was checked by hand and is a false positive: SymPy returned the unsimplified form 2.4623e-9·√(2/π), which is numerically identical to the expected 1.965e-9; the Physics Calculator independently confirmed 1.9643e-9 ✓. The one CLAIM_MISMATCH is a real but non-blocking stale number — see Benchmarks.)

### Conventions & Validity Audit
- **Metric signature:** (−,+,+,+) declared in both reports — consistent with crew baseline. ✓
- **Unit basis:** ħ = c = k_B = 1 natural units, with explicit SI conversions (1 GeV⁻² = 1.168×10⁻¹⁷ cm³/s) — correct. ✓
- **Planck mass convention:** Both reports explicitly distinguish reduced M_Pl = 2.435×10¹⁸ GeV from unreduced m_Pl = 1.22091×10¹⁹ GeV (m_Pl = √8π·M_Pl = 5.013 M_Pl). Critically, the WIMP report correctly states the 1.07×10⁹ GeV⁻¹ freeze-out prefactor belongs to the *unreduced* m_Pl — this is the textbook (Kolb–Turner) convention and the earlier M_Pl error was properly retracted. ✓
- **Symbol tables:** Present in both reports with mass dimensions; WIMP table is complete and self-consistent. The AeST table declares [φ]=0, [𝒴]=0, [ℱ]=[E]² (Skordis–Zlosnik convention), with [GENERAL]/[MODEL-DEPENDENT] validity domains clearly separated. ✓
- **Conflict noted:** AeST action uses 16πG̃ normalization vs crew-baseline 8πG = M_Pl⁻²; the report flags this explicitly and absorbs the factor of 2 into the authors' convention — acceptable but must not be mixed mid-derivation.

### Equations Extracted
E1: AeST action S = ∫d⁴x √(−g)/(16πG̃){R − 2Λ − (K_B/2)F̂² + (2−K_B)(2J·∇φ − 𝒴) − ℱ(𝒴,𝒬) − λ(ÂÂ+1)} + S_m  
E2: Bekenstein–Milgrom equation ∇·[μ(|∇Φ|/a₀)∇Φ] = 4πGρ_b; g ≃ √(g_N a₀); v⁴ = GMa₀  
E3: WIMP Boltzmann equation dY/dx = −(1/3)(⟨σv⟩ s/H)(Y² − Y_eq²)  
E4: Ω_χh² ≈ (1.07×10⁹ GeV⁻¹/m_Pl)·x_fo/(√g_*⟨σv⟩) and the M_Pl/√8π-rescaled inverse  
E5: σ_SI = (4μ²_χn/π)[Zf_p + (A−Z)f_n]²  
E6: dR/dE_R = (ρ₀/M_X m_N)∫d³v v (dσ/dE_R) f(**v**)  
E7: H²(a) ≃ (8πG/3)[ρ_b + ρ_eff + ρ_Λ], ρ_eff ∝ a⁻³  
E8: Stability Hamiltonian positive-kinetic bracket; c_T² = 1, 0 < c_s² ≤ 1  
E9: cH₀ = (2.998×10⁸ m/s × 67.36 km/s)/(3.08568×10²² m) = 6.54×10⁻¹⁰ m s⁻²

### Dimensional Consistency
- **E1 (AeST action):** DIMENSION_FLAG → **DISMISSED** (see below). With the report's declared convention ([φ]=0, [ℱ]=[E]², [λ]=[E]², [R]=[Λ]=[E]², dimensionless coordinates in the aether sector), every bracket term carries [E]² and the prefactor 1/(16πG̃) supplies [E]⁴ for the Lagrangian density. The corrected bookkeeping (v2 revision) is internally coherent.
- **E5 (σ_SI):** CONSISTENT — all terms [E]². ✓
- **E7 (Friedmann):** CONSISTENT — all terms [E]². ✓
- **E3, E4, E6, E8, E9:** UNDECIDABLE by pattern table; **manual cross-check against the Symbol Table passes**: E4: [GeV⁻¹/m_Pl]·[x]/[⟨σv⟩] = [E]⁰·[E]⁰/[E]⁻² ·[E]² ... → [GeV⁻¹·GeV]/(GeV⁻²) = GeV² / GeV² · ... — explicitly: (1.07×10⁹ GeV⁻¹/m_Pl [GeV⁻²])·x/√g_·/(⟨σv⟩ [GeV⁻²]) is dimensionless = Ωh² ✓. E3: [⟨σv⟩s/H] = [E]⁻²·[E]³/[E]¹ = [E]⁰ = dY/dx ✓. E6: [ρ₀/(M_X m_N)]·[dσ/dE_R]·[d³v] = [E]²·[E]⁻¹·[E]⁻³·[E]³ = [E]¹ = dR/dE_R ✓ (with declared SI-normalized rate dimension). E2: SI units, [∇·(μ∇Φ)] = m s⁻² per length = s⁻² vs 4πGρ_b ✓.
- **E9 (cH₀):** dimensionally verified in SI and numerically verified (below).

### Dismissed Dimension Flags
1. **E1: 'Â^μÂ_μ' [E]² vs '1' [E]⁰** — Dismissed: Â is unit-timelike (dimensionless); the mismatch flag arises because λ carries [E]², so λ(Â·Â+1) is homogeneous [E]²; the bracket itself is dimensionless by construction of the constraint term.
2. **E1: '2J·∇φ' vs '𝒴' [E]⁰ inhomogeneity** — Dismissed as a convention artifact: in the Skordis–Zlosnik convention the coordinates/scalar sector is dimensionless ([∇φ]=0 in that sector, per the report's corrected table); the checker's default [∇]=[E]¹ inference does not apply to the declared convention. Caveat: this convention must be stated consistently (it now is, post-revision).

### Topological Analysis
Not topological. Both frameworks are metric scalar-tensor / kinetic-field theories defined on smooth Lorentzian 4-manifolds; no fiber-bundle, homotopy, or Chern-class arguments are invoked. The Hamiltonian constraint classification (4 first-class + 4 second-class) is an algebraic/symplectic result, not a topological one. No topological claims to validate.

### Numerical Benchmarks
- **cH₀ = 6.544×10⁻¹⁰ m s⁻²**: CLAIM_VERIFIED (calculator: 6.5444×10⁻¹⁰, rel. err 0.07%). The retracted 2.02×10⁻⁹ figure was indeed wrong by ×3.1; the corrected a₀/(cH₀) = 0.183 is confirmed. ✓
- **S₈ tension**: Calculator confirms 2.7631σ, Δχ² = 7.635 (Planck 0.832±0.013 vs KiDS 0.759±0.023, ρ=0) — matches the report's corrected 2.76σ / 7.63. The previous 2.81σ was properly corrected. ✓
- **Freeze-out (E3/E4):** Calculator: (1.07×10⁹/(√8π·M_Pl))·25/(√86.25·0.1201) = 1.9643×10⁻⁹ GeV⁻² → ×1.168×10⁻¹⁷ = 2.29×10⁻²⁶ cm³/s, confirming the E3 chain value 2.30×10⁻²⁶ at x_fo=25 ✓, and consistent with the Steigman–Dasgupta–Beacom benchmark (2.2–3.0)×10⁻²⁶ within the stated ~30% analytic accuracy.
- **CLAIM_MISMATCH (1, non-blocking):** The "Answers to Direct Questions" section still quotes ⟨σv⟩ = 1.5715×10⁻⁹ GeV⁻² for x_fo = 25; the calculator gives 1.9643×10⁻⁹ (the quoted 1.5715×10⁻⁹ is the stale x_fo = 20 value; ratio 1.25). The main E3 chain and the 2.30×10⁻²⁶ result are correct; only this residual figure in the Q&A summary must be updated to 1.9643×10⁻⁹.
- **Planck Ω_DM h² = 0.1201, H₀ = 67.36±0.54, SH0ES 73.04±1.04, a₀ = 1.2×10⁻¹⁰ m s⁻², GW170817 |c_T/c−1|≲10⁻¹⁵:** all match published benchmark values. ✓

### Assessment
The revised draft is mathematically sound in structure: conventions are explicit (mostly-plus signature, correctly separated M_Pl vs m_Pl, self-consistent dimensional bookkeeping for both the WIMP freeze-out chain and the AeST action), both DIMENSION_FLAGS on the AeST action are legitimate convention artifacts tied to the declared Skordis–Zlosnik normalization, and the key worked numbers (cH₀, a₀/cH₀, S₈ tension 2.76σ, and the corrected freeze-out cross section 2.3×10⁻²⁶ cm³/s) are independently calculator-verified. No INCONSISTENT verdicts and no invalid derivation steps were found. One residual arithmetic inconsistency remains — the stale 1.5715×10⁻⁹ GeV⁻² value in the Q&A summary (should read 1.9643×10⁻⁹ at x_fo = 25) — which does not propagate into the verified E3 chain but should be corrected; accordingly the report is rated [MATH_CONSISTENT] at 3/4 rather than [MATH_PROVEN].
