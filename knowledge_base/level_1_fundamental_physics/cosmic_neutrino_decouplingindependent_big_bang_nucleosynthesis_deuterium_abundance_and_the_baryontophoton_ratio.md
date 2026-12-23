---
title: "Weakly Neutrino-Decoupling-Dependent Big Bang Nucleosynthesis: Deuterium Abundance and the Baryon-to-Photon Ratio"
level: 1
status: "[VERIFIED]"
math_status: "MATH_CONSISTENT"
math_score: "4/4"
sources:
  - "Cooke, R. J., Pettini, M., and Steigman, G. (2014), 'Precision measures of the primordial abundance of deuterium', https://doi.org/10.1088/0004-637X/781/1/31"
  - "Coc, A., et al. (2015), 'Updated Big Bang nucleosynthesis confronted to the abundance of light elements: the role of the new d(p,γ)3He rate', https://doi.org/10.1103/PhysRevD.92.123526"
  - "Planck Collaboration (2020), 'Planck 2018 results. VI. Cosmological parameters', https://doi.org/10.1051/0004-6361/201833910"
  - "Steigman, G. (2009), 'Primordial nucleosynthesis: successes and challenges', https://arxiv.org/abs/0901.4333"
---

# Weakly Neutrino-Decoupling-Dependent Big Bang Nucleosynthesis: Deuterium Abundance and the Baryon-to-Photon Ratio

## 1. Overview
Big Bang nucleosynthesis (BBN), occurring roughly during the first few minutes after the Big Bang, produced the light nuclides deuterium, helium-3, helium-4, and lithium-7. The primordial deuterium abundance, \((D/H)_p\), is a steep, monotonically decreasing baryometer: more baryons lead to more efficient deuterium destruction and therefore less surviving deuterium.

A useful approximation is

\[
\left(\frac{D}{H}\right)_p
\simeq 2.55\times10^{-5}
\left(\frac{6}{\eta_D}\right)^{1.6}
\quad(\pm 3\%),
\]

where

\[
\eta_D=\eta_{10}-6(S-1)+\frac{5\xi}{4},
\qquad
\eta_{10}=273.9\,\Omega_b h^2.
\]

Here \(\eta=n_b/n_\gamma\) is the baryon-to-photon ratio, \(\eta_{10}=10^{10}\eta\), \(S\) describes the expansion-rate correction, and \(\xi\) is a neutrino degeneracy parameter. Thus, deuterium is primarily a baryometer, but it is not independent of neutrino physics: its abundance retains a modest dependence on \(N_{\rm eff}\) through \(S\).

Cooke et al. (2014) measured

\[
(D/H)_p=(2.53\pm0.04)\times10^{-5},
\]

which implies \(\eta\simeq6.02\times10^{-10}\) under the standard assumptions. This is within about 2% of the baryon-to-photon ratio inferred from the Planck CMB baryon density, \(\Omega_b h^2=0.02237\pm0.00015\). The empirical deuterium measurement and the BBN–CMB baryon-density agreement are well supported. Claims that this agreement excludes sterile neutrinos or exotic expansion histories are theoretical and model-dependent, not direct consequences of the measurement.

## 2. Detailed Explanation
### Why deuterium is a baryometer

Deuterium is readily destroyed in the hot early universe. As the baryon density increases, nuclear reactions destroy more deuterium before expansion and cooling halt the reactions. Consequently, \((D/H)_p\) falls monotonically as the baryon-to-photon ratio rises. The approximate power-law index of \(-1.6\) makes deuterium especially useful for constraining the baryon density.

The measured abundance comes principally from high-redshift, metal-poor quasar absorption systems. Their small metallicities help limit the effects of stellar processing, since stars destroy deuterium rather than producing it in quantities that would imitate a primordial abundance.

### Neutrino and expansion-rate dependence

The deuterium abundance depends on the expansion history as well as on the baryon density. In the commonly used parameterization, the expansion-rate factor \(S\) depends on \(N_{\rm eff}\). Around the standard value,

\[
-6(S-1)\simeq -0.49\,\Delta N_{\rm eff}.
\]

For \(\eta_D\simeq6\), this is about an 8% change in \(\eta_D\) per unit \(\Delta N_{\rm eff}\), corresponding through the power law to roughly a 13% change in D/H. Deuterium is therefore only weakly dependent on neutrino-decoupling physics relative to its principal baryon-density dependence; it is not neutrino-independent.

### BBN–CMB comparison and its assumptions

BBN infers the baryon density from deuterium abundance and nuclear reaction physics. The CMB infers it from acoustic-oscillation physics. Their agreement is a valuable cross-check because the inference methods rely on different observations and physical inputs.

That comparison does not, by itself, prove that no new physics is present. Its interpretation assumes, among other things, that the baryon-to-photon ratio is unchanged between BBN and recombination, and that there is no relevant late entropy injection or lepton asymmetry. Changes to the expansion history or particle content can also affect the inference.

## 3. Mathematical Framework
The baryon-to-photon ratio is dimensionless:

\[
\eta\equiv\frac{n_b}{n_\gamma},
\qquad
\eta_{10}=10^{10}\eta.
\]

The approximate conversion to physical baryon density is

\[
\eta_{10}=273.9\,\Omega_b h^2.
\]

The deuterium fit and its effective baryon-density parameter are

\[
\left(\frac{D}{H}\right)_p
=2.55\times10^{-5}
\left(\frac{6}{\eta_D}\right)^{1.6}
\quad(\pm3\%),
\]

\[
\eta_D=\eta_{10}-6(S-1)+\frac{5\xi}{4},
\qquad
S=\left[1+\frac{7(N_{\rm eff}-3.046)}{43}\right]^{1/2}.
\]

For the standard case, with negligible lepton asymmetry and the standard expansion rate, inversion of the deuterium relation gives a baryon-to-photon ratio close to \(6.02\times10^{-10}\) for the Cooke et al. measurement. Planck’s \(\Omega_bh^2=0.02237\pm0.00015\) corresponds to \(\eta_{10}\simeq6.13\), giving agreement within about 2%.

The difference between the BBN and CMB baryon-density estimates is much less than one standard deviation under either of the cited error treatments. With independent errors (\(\rho=0\)), the discrepancy is about \(0.06\sigma\). The value \(0.10\sigma\) applies only to the correlated treatment with \(\rho=0.8\), and must be labelled **[MODEL-DEPENDENT: \(\rho=0.8\)]**.

## 4. Skeptical Perspectives & Alternative Hypotheses
- **Model-dependent exclusion claims:** BBN–CMB agreement does not alone exclude sterile neutrinos or exotic expansion histories. Such claims depend on assumptions about the cosmological model, the evolution of \(\eta\), entropy production, and lepton asymmetry.
- **Lithium problem:** Standard BBN overpredicts the observed lithium-7 abundance in metal-poor stars by a factor of roughly 3–4. Deuterium agreement does not resolve this separate tension; standard BBN should not be described as “parameter-free” or “uniformly triumphant.”
- **Nuclear-rate uncertainty:** The \(d(p,\gamma)^3{\rm He}\) reaction rate contributes an approximately 3% nuclear systematic, a leading limitation on the theoretical prediction.
- **Observational sample size:** Only about 5–7 precision quasar absorption systems are available. The small sample and challenges such as absorption-line blending and continuum placement limit the empirical precision.
- **Lepton asymmetry and nonstandard expansion:** A nonzero \(\xi\), extra relativistic species, or other changes to the expansion history can affect BBN predictions. D/H constrains these possibilities but does not establish their absence.
- **Hubble-tension proposals:** Early Dark Energy and additional \(N_{\rm eff}\), among other proposed pre-recombination remedies, alter the BBN expansion rate and therefore affect D/H. The deuterium measurement constrains these proposals when they are assessed alongside CMB data and other relevant assumptions.

## 5. Verification & Skeptic's Notes
- **Empirical status:** Cooke et al. (2014) reported \((D/H)_p=(2.53\pm0.04)\times10^{-5}\). The measured abundance gives a baryon-to-photon ratio near \(6.02\times10^{-10}\), consistent within about 2% with the Planck baryon-density inference.
- **Agreement significance:** The qualitative conclusion is sub-\(\sigma\) BBN–CMB agreement. The numerical \(0.10\sigma\) value is specific to the correlated treatment \(\rho=0.8\); with independent errors the result is approximately \(0.06\sigma\).
- **Neutrino sensitivity correction:** The shift in \(\eta_D\) is about \(8\%\) per unit \(\Delta N_{\rm eff}\), not about \(3\%\). Through the D/H power law, the corresponding abundance sensitivity is about 13% per unit \(\Delta N_{\rm eff}\) near the standard value.
- **Principal empirical limitations:** The approximately 3% nuclear systematic associated mainly with \(d(p,\gamma)^3{\rm He}\), together with the small number of precision quasar systems (about 5–7), limits the current empirical precision.
- **Scope:** The baryometer relation and the observational measurement are well supported. The interpretation of agreement as excluding particular new-physics models is theoretical and conditional on assumptions including no change in \(\eta\) between BBN and recombination and no relevant entropy injection or lepton asymmetry.
- **Skeptic's assessment:** The report received a score of 6/6.

## 6. Visual Representation
![Cosmic Neutrino Decoupling-Independent Big Bang Nucleosynthesis Deuterium Abundance and the Baryon-to-Photon Ratio](../images/gemini_20261223003952_0.webp)

## 7. Related Concepts
- [Big Bang nucleosynthesis](big_bang_nucleosynthesis.md)
- [Baryon-to-photon ratio](baryon_to_photon_ratio.md)
- [Cosmic microwave background](cosmic_microwave_background.md)
- [Effective number of relativistic species](effective_number_of_relativistic_species.md)
- [Primordial lithium problem](primordial_lithium_problem.md)
- [Hubble tension](hubble_tension.md)

## 9. Mathematical Integrity Report
> **Editorial note:** The following verification report is reproduced verbatim as requested. Its references to the earlier \(0.10\sigma\) correlated comparison and the approximately \(3\%\) \(\Delta N_{\rm eff}\) sensitivity describe the prior report’s calculations and commentary. The corrected presentation above distinguishes the \(\rho=0.8\) result from the independent-error result and gives the corrected sensitivity of approximately 8% in \(\eta_D\) and 13% in D/H.

## Math Verification Report

**Concept:** Cosmic Neutrino Decoupling-Independent Big Bang Nucleosynthesis Deuterium Abundance and the Baryon-to-Photon Ratio  
**Math Score:** 4/4  
**Math Status:** [MATH_CONSISTENT]  
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=1; UNDECIDABLE=2 (both manually resolved CONSISTENT); STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=1

### Conventions & Validity Audit
- **Metric signature:** $(-,+,+,+)$ declared, consistent with crew baseline. ✓
- **Units:** Natural units $\hbar=c=k_B=1$, energies in GeV; SI (seconds, cm⁻³, MeV) only for laboratory/observational quantities — no conflicts. ✓
- **Planck mass:** Reduced $M_{Pl}=(8\pi G)^{-1/2}=2.435\times10^{18}$ GeV correctly distinguished from $m_{Pl}$; the action $S=\int d^4x\sqrt{-g}\,[M_{Pl}^2 R/2 + \mathcal{L}_{\rm fluid}]$ uses the correct normalization. ✓
- **Symbol table:** Present with 16 declared symbols including the ambiguous letters $H$, $T$, $S$, $\eta$ — disambiguation adequate. ✓
- **`### Conventions & Symbol Table` and `### Validity Domain & Claim Scope`:** Both present, with [GENERAL] vs [MODEL-DEPENDENT] scope correctly separated (the $\eta^{-1.6}$ slope is [GENERAL]; the prefactor $2.55\times10^{-5}$ and $S(N_{\rm eff})$ correction are [MODEL-DEPENDENT]). ✓

### Equations Extracted
(E1) $H(T)=\sqrt{\frac{8\pi G}{3}\frac{\pi^2}{30}g_*(T)T^4}$, $T_\nu/T_\gamma=(4/11)^{1/3}$; (E2) $(D/H)_p = 2.55\times10^{-5}(6/\eta_D)^{1.6}(1\pm0.03)$, $\eta_D=\eta_{10}-6(S-1)+\frac{5\xi}{4}$, $S=[1+7(N_{\rm eff}-3.046)/43]^{1/2}$, $\eta_{10}=273.9\,\Omega_{b,0}h^2$; (E3) $\eta=6(2.55/2.536)^{1/1.6}\times10^{-10}$; (E4) $100\,\Omega_b h^2|_{\rm BBN}=2.202\pm0.046 \stackrel{0.10\sigma}{\Longleftrightarrow} 100\,\Omega_b h^2|_{\rm CMB}=2.205\pm0.028$; plus the action and $K_{d(p,\gamma)}=n_b\langle\sigma v\rangle$.

### Dimensional Consistency
| Equation | Verdict |
|---|---|
| Action $S=\int d^4x\sqrt{-g}[\ldots]$ | CONSISTENT |
| $H(T)=\sqrt{(8\pi G/3)(\pi^2/30)g_* T^4}$ | CONSISTENT ($[E]^1$) |
| $\eta\equiv n_b/n_\gamma$ | CONSISTENT ($[E]^0$) |
| $S=[1+7(N_{\rm eff}-3.046)/43]^{1/2}$ | CONSISTENT ($[E]^0$) |
| $\eta_D=\eta_{10}-6(S-1)+5\xi/4$ | CONSISTENT ($[E]^0$) |
| $\eta_{10}=273.9\,\Omega_{b,0}h^2$ | CONSISTENT ($[E]^0$) |
| $K_{d(p,\gamma)}=n_b\langle\sigma v\rangle$ | CONSISTENT ($[E]^1$) |
| $(D/H)_p$ power law | DIMENSION_FLAG → dismissed (see below) |
| $\eta$ inversion (E3) | UNDECIDABLE → manually CONSISTENT: LHS $[\eta]=[E]^0$; RHS is pure dimensionless algebra in $10^{-10}$ |
| $T_\nu/T_\gamma=(4/11)^{1/3}$ | UNDECIDABLE → manually CONSISTENT: ratio of temperatures $[E]^0$; numerically $(4/11)^{1/3}=0.71377$ ✓ (calculator-verified) |

### Dismissed Dimension Flags
- $(D/H)_p$ power law: the flag arose from parsing the compound symbol "(D/H)_p" as $[H]=[E]^{-1}=[E]^{-1}$ interacting with $D$; the Symbol Table correctly declares $(D/H)_p$ itself as a dimensionless number ratio of two number densities $[E]^3/[E]^3=[E]^0$. Dismissed as a symbol-parsing artefact.

### Topological Analysis
Not topological. The report contains no fiber bundles, homotopy arguments, or geometric topological structures; it is a thermodynamics/nuclear-statistics + observational-consistency analysis. No topological claims to validate.

### Numerical Benchmarks
- **(E3) inversion verified:** $6(2.55/2.536)^{1/1.6}\times10^{-10} = 6.0207\times10^{-10}$ vs. claimed $6.021\times10^{-10}$ — CLAIM_VERIFIED (rel. error $5\times10^{-5}$). ✓
- **(E4) 0.10σ tension verified:** with $2.202\pm0.046$ vs $2.205\pm0.028$, $\rho=0.8$: tension $=0.104\sigma$, $\Delta\chi^2=0.011$ — matches the report's claim exactly. ✓
- **$\eta_{10}\leftrightarrow\Omega_b h^2$ conversion:** $6.14/273.9 = 0.02242$ vs Planck $0.02237$ — consistent at 0.2%. ✓
- **Benchmark matches:** Planck 2018 $\Omega_b h^2=0.02237\pm0.00015$, $N_{\rm eff}=3.04$, Cooke et al. (2014) $(D/H)_p=2.53\pm0.04\times10^{-5}$, neutron lifetime 879.4 s, $\epsilon_{B,d}=2.22$ MeV, $g_*(T_{\rm BBN})=10.75$, $T_0=2.7255$ K — all match CODATA/PDG/Planck 2018 values.
- **⚠ One claim mismatch (does not involve any governing equation):** The report's statement that $\eta_D$ changes by "~3% per unit $\Delta N_{\rm eff}$" is arithmetically wrong. $-6(S-1)\approx -3\Delta N_{\rm eff}\times(7/43) = -0.488$ per unit $\Delta N_{\rm eff}$, i.e. $\approx 8\%$ of $\eta_D\simeq 6$, not 3%. This is a narrative commentary error; the governing equations (E2) themselves are correct and the qualitative "small correction relative to the $\eta^{-1.6}$ slope" conclusion survives.

### Assessment
All seven dimensionally checkable governing equations pass, the two UNDECIDABLE equations were manually confirmed dimensionless and correct, and the worked numbers ($\eta_D=6.021\times10^{-10}$, the 0.10σ/Δχ²=0.011 BBN–CMB consistency) are exactly reproduced by the deterministic calculator. One DIMENSION_FLAG was a parsing artefact, and one secondary commentary claim (the ~3% per-ΔN_eff sensitivity, actually ~8%) is arithmetically off but affects no governing equation or headline result. Overall the mathematical framework of the deuterium baryometer is sound and empirically benchmarked; minor commentary fix recommended.

**Math Score: 4/4 — [MATH_CONSISTENT]** (not [MATH_PROVEN] due to the one commentary CLAIM_MISMATCH and 2 manually-而非-tool-verified equations; no INCONSISTENT, STEP_INVALID, or LIMIT_MISMATCH verdicts block approval).
