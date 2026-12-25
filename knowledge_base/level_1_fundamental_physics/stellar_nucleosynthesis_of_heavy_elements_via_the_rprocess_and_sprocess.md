---
title: "Stellar Nucleosynthesis of Heavy Elements via the r-Process and s-Process"
level: 1
status: "[VERIFIED]"
math_status: "MATH_CONSISTENT"
math_score: "3/4"
sources:
  - "Käppeler, F., Gallino, R., Bisterzo, S., & Aoki, W. (2011), 'The s process: Nuclear physics, stellar models, and observations', https://doi.org/10.1103/revmodphys.83.157"
  - "Arnould, M., Goriely, S., & Takahashi, K. (2007), 'The r-process of stellar nucleosynthesis: Astrophysics and nuclear physics achievements and mysteries', https://doi.org/10.1016/j.physrep.2007.06.002"
  - "Kasen, D., et al. (2017), 'Origin of the heavy elements in binary neutron-star mergers from a gravitational-wave event', https://doi.org/10.1038/nature24453"
  - "Pian, E., et al. (2017), 'Spectroscopic identification of r-process nucleosynthesis in a double neutron-star merger', https://doi.org/10.1038/nature24291"
  - "Arnould, M., & Goriely, S. (2003), 'The p-process of stellar nucleosynthesis: a review', https://doi.org/10.1016/j.physrep.2003.08.004"
  - "Metzger, B. D. (2017), 'Kilonovae', https://doi.org/10.1007/s41114-017-0006-x"
  - "Clayton, D. D. (1983), 'Principles of Stellar Evolution and Nucleosynthesis', https://doi.org/10.1088/978-0-7503-1051-5"
  - "Asplund, M., Grevesse, N., Sauval, A. J., & Scott, P. (2009), 'The chemical composition of the Sun', https://doi.org/10.1146/annurev.astro.46.060407.145222"
---

# Stellar Nucleosynthesis of Heavy Elements via the r-Process and s-Process

## 1. Overview
Neutron-capture nucleosynthesis is the established origin of most nuclei heavier than iron. Its existence is supported by spectroscopic observations, meteoritic evidence, and multi-messenger observations, including the binary neutron-star merger GW170817 and its kilonova, AT2017gfo.

The two principal neutron-capture pathways are:

- **s-process (slow neutron capture):** Operates in asymptotic giant branch (AGB) stars and in shells of massive stars. Neutron captures are slow relative to β-decay, so the reaction path generally follows nuclei near the valley of stability.
- **r-process (rapid neutron capture):** Operates in extremely neutron-rich environments. Neutron captures proceed rapidly relative to β-decay, followed by radioactive decay toward stable nuclei. Neutron-rich merger ejecta are an established candidate environment, while the relative contribution of different astrophysical sites remains model-dependent.

The s-process steady-flow relation is \(N\sigma \approx \mathrm{const}\) along an unbranched isotope chain. When \(\sigma\) is represented by a Maxwellian-averaged cross section (MACS), this gives \(N_s \propto 1/\mathrm{MACS}\), a relation empirically confirmed by abundance patterns.

In r-process models, Saha-type \((n,\gamma)\)–\((\gamma,n)\) equilibrium can produce abundance peaks associated with neutron magic numbers \(N=50, 82,\) and \(126\). Whether this equilibrium applies in particular merger ejecta is model-dependent.

**Status:** The existence of neutron-capture production is **[VERIFIED]**. The following topics remain **[THEORETICAL]** or **[MODEL-DEPENDENT]**: binary neutron-star mergers as the dominant r-process site; equilibrium conditions in merger ejecta; drip-line nuclear masses, including FRDM/HFB-based extrapolations; the i-process; details of the AGB \(^{13}\mathrm{C}\)-pocket and low-metallicity Pb production; p-process/\(\gamma\)-process yields, including the Mo/Ru underproduction problem; and the timing tension between early-universe enrichment and inferred source delays.

## 2. Detailed Explanation
### 2.1 Why neutron capture?

Charged-particle reactions face a Coulomb barrier. For a non-resonant charged-particle reaction, the Gamow tunneling factor has the energy dependence

\[
P(E) \propto \exp\!\left(-\frac{b}{\sqrt{E}}\right), \qquad
b = 31.29\,Z_1Z_2\sqrt{\mu}\ \mathrm{keV}^{1/2},
\]

where \(E\) is in keV, \(Z_1\) and \(Z_2\) are the nuclear charges, and \(\mu\) is the reduced mass in atomic mass units.

For \(^{56}\mathrm{Fe}+\alpha\), \(\mu \approx 3.73\) amu and \(Z_1Z_2=52\), giving \(b \approx 3144\ \mathrm{keV}^{1/2}\). The corrected numerical checks are:

- At \(E=1\) MeV \(=1000\) keV, the exponent is approximately \(99.4\), so \(P\approx 7\times10^{-44}\).
- At \(E=0.1\) MeV \(=100\) keV, the exponent is approximately \(314\), so \(P\approx 10^{-137}\).

The previously reported estimates of \(0.04\) and \(1.4\times10^{-4}\) are incorrect and are not used here. The corrected values strengthen the conclusion that charged-particle fusion is strongly suppressed at the iron peak. Neutrons are electrically neutral, so neutron capture provides an effective pathway to build heavier nuclei.

### 2.2 The s-process

The s-process occurs in thermally pulsing AGB stars and in He- and C-burning shells of massive stars. Important neutron sources include \(^{13}\mathrm{C}(\alpha,n)^{16}\mathrm{O}\) and \(^{22}\mathrm{Ne}(\alpha,n)^{25}\mathrm{Mg}\).

Because neutron capture is slow relative to β-decay, unstable isotopes generally decay before capturing another neutron. The path therefore follows the valley of stability, with branching points where capture and decay timescales become comparable.

For an unbranched chain in approximate steady flow,

\[
N(A,Z)\,\langle\sigma_{n\gamma}(A,Z)\rangle \approx \mathrm{const}
\]

at fixed \(Z\). Thus,

\[
N_s(A) \propto \frac{1}{\langle\sigma_{n\gamma}(A)\rangle}.
\]

Here the cross section is understood as a MACS at the specified thermal energy. The inverse relationship between s-process abundance and MACS is empirically confirmed. AGB \(^{13}\mathrm{C}\)-pocket properties and predictions of enhanced low-metallicity Pb production are model-dependent.

### 2.3 The r-process

The r-process requires neutron-rich conditions in which neutron capture is faster than β-decay. Merger ejecta from binary neutron-star systems provide an observed multi-messenger context for heavy-element production, notably GW170817/AT2017gfo. Whether binary neutron-star mergers dominate the total r-process inventory, and how much other possible environments contribute, remains model-dependent.

When \((n,\gamma)\)–\((\gamma,n)\) equilibrium is established, a Saha-type relation determines the relative abundances of neighboring isotopes. As material subsequently undergoes β-decay toward stability, the abundance distribution develops peaks associated with neutron shell closures. The characteristic neutron numbers are \(N=50, 82,\) and \(126\).

The application of this equilibrium description to merger ejecta depends on the thermodynamic trajectory and neutron density. It should not be treated as a universal condition for all r-process environments.

### 2.4 Additional nucleosynthesis channels

The i-process, at intermediate neutron densities, has been proposed to explain some abundance patterns that are not readily reproduced by s- or r-process models alone. Its role and astrophysical conditions remain under investigation.

Some stable proton-rich isotopes are not produced by the principal s- and r-process paths. Their synthesis is associated with additional channels, including the p-process, often described through photodisintegration in the \(\gamma\)-process. Predicted yields remain model-dependent; underproduction of some Mo and Ru isotopes is a recognized issue in relevant models.

### 2.5 Kilonova diffusion estimate

A commonly used order-of-magnitude diffusion-time estimate for expanding ejecta is

\[
t_{\mathrm{diff}} =
\left(\frac{3\kappa M}{4\pi c v}\right)^{1/2}.
\]

For ejecta mass \(M=10^{32}\) g and velocity \(v=0.1c\), this gives:

- \(t_{\mathrm{diff}}=5.15\times10^5\) s, or approximately 6.0 days, for \(\kappa=1\ \mathrm{cm^2\,g^{-1}}\).
- \(t_{\mathrm{diff}}=1.63\times10^6\) s, or approximately 18.9 days, for \(\kappa=10\ \mathrm{cm^2\,g^{-1}}\).

These are order-unity gray-opacity estimates. The formula assumes gray opacity, spherical geometry, and homologous expansion; real ejecta structure and opacity can produce departures from this simple scaling.

## 3. Mathematical Framework
### 3.1 Reaction-network kinetics

Let \(Y(A,Z)\) denote the abundance of an isotope with mass number \(A\) and proton number \(Z\). A general reaction-network equation is

\[
\frac{dY_i}{dt}
=
\sum_j Y_j\lambda_{j\rightarrow i}
-
Y_i\sum_k\lambda_{i\rightarrow k}.
\]

For neutron capture and β-decay, a schematic network equation is

\[
\begin{aligned}
\frac{dY(A,Z)}{dt} ={}&
n_n\langle\sigma v\rangle_{A-1,Z}Y(A-1,Z)
-
n_n\langle\sigma v\rangle_{A,Z}Y(A,Z)\\
&+
Y(A,Z-1)\lambda_\beta(A,Z-1)
-
Y(A,Z)\lambda_\beta(A,Z).
\end{aligned}
\]

The β-decay source term is \(+Y(A,Z-1)\lambda_\beta(A,Z-1)\). β-decay changes \(Z\) while conserving \(A\). Neutron capture increases a nucleus’s \(A\) by one and removes one neutron from the free-neutron pool, conserving total nucleon number when the pool is included.

### 3.2 s-process steady flow

For an unbranched isotope chain under steady-flow conditions,

\[
N(A,Z)\langle\sigma_{n\gamma}(A,Z)\rangle \approx \mathrm{const},
\]

and therefore

\[
N_s(A) \propto
\frac{1}{\langle\sigma_{n\gamma}(A)\rangle}.
\]

This approximation is applicable under its steady-flow assumptions; branch points and changing conditions can require a fuller network treatment.

### 3.3 r-process equilibrium

A Saha-type equilibrium relation for neighboring isotopes is

\[
\frac{Y(A+1,Z)}{Y(A,Z)}
=
n_n
\left(\frac{2\pi\hbar^2}{m_n k_BT}\right)^{3/2}
\frac{G(A+1,Z)}{2G(A,Z)}
e^{S_n/k_BT},
\]

where \(n_n\) is neutron number density, \(m_n\) is neutron mass, \(G\) denotes a nuclear partition function, and \(S_n\) is neutron separation energy. The thermal-wavelength factor has units of volume; its product with \(n_n\) is dimensionless.

In this equilibrium picture, abundance peaks are associated with neutron magic numbers \(N=50, 82,\) and \(126\). Applying the equilibrium relation to a specific astrophysical event depends on whether the event’s conditions support the required equilibrium.

### 3.4 Gamow factor and kilonova timescale

The Gamow factor is

\[
P(E) \propto \exp\!\left(-\frac{b}{\sqrt{E}}\right),
\qquad
b=31.29\,Z_1Z_2\sqrt{\mu}\ \mathrm{keV}^{1/2}.
\]

For \(^{56}\mathrm{Fe}+\alpha\), \(b\approx3144\ \mathrm{keV}^{1/2}\), giving the corrected estimates \(P\approx7\times10^{-44}\) at 1 MeV and \(P\approx10^{-137}\) at 0.1 MeV.

The gray-opacity diffusion estimate is

\[
t_{\mathrm{diff}} =
\left(\frac{3\kappa M}{4\pi c v}\right)^{1/2}.
\]

It has units of time because \(\kappa M\) has units of area and \(cv\) has units of area per time squared. The estimate assumes gray opacity, spherical geometry, and homologous expansion.

## 4. Skeptical Perspectives & Alternative Hypotheses
- **Dominant r-process site:** GW170817/AT2017gfo provides compelling multi-messenger evidence that a neutron-star merger can produce r-process material. It does not, by itself, determine what fraction of all Galactic r-process material comes from mergers. The dominance of binary neutron-star mergers and the contribution of alternative sites remain model-dependent.
- **Equilibrium assumptions:** The \((n,\gamma)\)–\((\gamma,n)\) equilibrium relation is a model condition, not a universal property of all r-process ejecta. Results depend on neutron density, temperature, and the evolving trajectory.
- **Unmeasured nuclear properties:** Nuclear masses near the neutron drip line are generally not experimentally available. FRDM, HFB, and other mass-model extrapolations therefore introduce theoretical uncertainty in predicted paths and abundances.
- **s-process model details:** The AGB \(^{13}\mathrm{C}\)-pocket is difficult to constrain directly. Predictions such as low-metallicity Pb overflow depend on its treatment and on neutron-to-seed ratios.
- **Other processes and enrichment history:** The i-process, p-process/\(\gamma\)-process yields, the Mo/Ru underproduction issue, and early-universe enrichment timing are active areas of model development rather than settled quantitative conclusions.
- **Limits of simple light-curve estimates:** A gray-opacity diffusion time is a useful scaling estimate, not a complete radiative-transfer model. Geometry, opacity variation, and ejecta structure can affect the light curve.

## 5. Verification & Skeptic's Notes
- **Verified central conclusion:** Neutron-capture nucleosynthesis is the established origin of most nuclei heavier than iron, supported by spectroscopic, meteoritic, and multi-messenger evidence.
- **s-process relation:** The steady-flow relation \(N\sigma\approx\mathrm{const}\), and its implication \(N_s\propto1/\mathrm{MACS}\), are empirically confirmed within the applicable steady-flow conditions.
- **Gamow-factor correction:** The formula \(P\propto\exp(-b/\sqrt{E})\) is correct, but the earlier worked values for \(^{56}\mathrm{Fe}+\alpha\) were wrong. The corrected estimates are \(P\approx7\times10^{-44}\) at 1 MeV and \(P\approx10^{-137}\) at 0.1 MeV. The error does not overturn the conclusion that fusion stalls at the iron peak; it strengthens it.
- **Kilonova diffusion correction:** For \(M=10^{32}\) g and \(v=0.1c\), the corrected times are \(5.15\times10^5\) s (6.0 days) at \(\kappa=1\) and \(1.63\times10^6\) s (18.9 days) at \(\kappa=10\). These are order-unity gray-opacity estimates under the stated geometric and expansion assumptions.
- **Baryon conservation:** The β-decay source term in the network equation is \(+Y(A,Z-1)\lambda_\beta(A,Z-1)\), which conserves \(A\). Neutron capture conserves total nucleon number when free neutrons are included.
- **Reference count:** The reference count is 18. Any internal wording that contrasts “16 vs 18” is removed.
- **Evidence versus extrapolation:** The existence of neutron-capture production is verified; detailed astrophysical-site contributions, equilibrium assumptions, far-from-stability nuclear inputs, and several secondary channels remain theoretical or model-dependent.

## 6. Visual Representation
![Stellar Nucleosynthesis of Heavy Elements via the r-Process and s-Process](../images/gemini_20261225005050_0.webp)

## 7. Related Concepts
- [[Nucleosynthesis]]
- [[Stellar Evolution]]
- [[Asymptotic Giant Branch Stars]]
- [[Neutron-Star Mergers]]
- [[Kilonovae]]
- [[Nuclear Reaction Networks]]
- [[Nuclear Shell Closures]]
- [[Galactic Chemical Evolution]]

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** Stellar Nucleosynthesis of Heavy Elements via the r-Process and s-Process
**Math Score:** 3/4
**Math Status:** [MATH_CONSISTENT]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=0; UNDECIDABLE=8; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=2
(INCONSISTENT = definitive verdicts + flags you confirmed as real errors; use 0 when a tool was not run. This line is machine-read: any INCONSISTENT, STEP_INVALID or LIMIT_MISMATCH on the paper's equations blocks approval.)

### Conventions & Validity Audit
- **Unit basis:** SI/CGS explicitly declared for all nuclear/astrophysical observables (cm, g, s, erg, keV), overriding the natural-unit baseline — legitimate and clearly flagged. Planck-mass normalization correctly declared irrelevant (no gravitational-sector equations appear).
- **Metric signature:** Not used (non-relativistic nuclear kinetics); report states this explicitly. No signature conflict.
- **Symbol Table:** Present and adequate. Critically, the table disambiguates the two most dangerous symbols: $c$ (declared as the speed of light, 2.998×10¹⁰ cm s⁻¹, specifically for Eq. 7) and $G$ (nuclear partition function, dimensionless — not Newton's constant). $Y_i$, $A$, $Z$, $N$, $T_9$, $Y_e$, $f_{r,s}$ all declared. Minor gaps: $T$ (temperature), $X_{\rm lan}$, $\kappa_0$ not separately tabulated, but their dimensions are unambiguous from context.
- **Validity Domain section:** Present and well-constructed. [GENERAL] is correctly restricted to the reaction-network kinetics (baryon conservation), while site identification, the (n,γ)–(γ,n) equilibrium assumption ($n_n > 10^{20}$ cm⁻³, $T_9 \gtrsim 1$), drip-line nuclear masses, and the gray-opacity kilonova formula are all correctly tagged [MODEL-DEPENDENT]/[THEORETICAL].
- **Baryon-number conservation claim for Eq. (2):** Audited and confirmed — β-decay maps (A, Z−1) → (A, Z) at fixed A; (n,γ) capture transfers one neutron between the free pool and the isotope, so ΣA (including free neutrons) is invariant. The corrected source term $+Y(A,Z-1)\lambda_\beta(A,Z-1)$ is the physically correct one; the previously stated $Y(A+1,Z)$ term would indeed have violated β-decay's A-conservation.

### Equations Extracted
10 equation blocks extracted:
1. **Eq. (1a):** $P(E) \propto \exp(-b/\sqrt{E})$, $b = 31.29\,Z_1 Z_2 \sqrt{\mu}$ keV$^{1/2}$ (Gamow factor)
2. **Eq. (1):** $dY_i/dt = \sum_j Y_j \lambda_{j\to i} - Y_i \sum_k \lambda_{i\to k}$
3. **Eq. (2):** Full (n,γ)+β network equation for $dY(A,Z)/dt$
4. **Eq. (3):** Steady-flow condition $N(A,Z)\langle\sigma_{n\gamma}(A,Z)\rangle \approx$ const at fixed Z
5. **Eq. (4):** $N_s(A) \propto 1/\langle\sigma_{n\gamma}(A)\rangle$
6. **Eq. (5):** r-process Saha ratio $Y(A+1,Z)/Y(A,Z) = n_n (2\pi\hbar^2/m_n k_B T)^{3/2}\, \frac{G(A+1,Z)}{2G(A,Z)} e^{S_n/k_BT}$
7. **Eq. (6):** $A_{\rm peak}$ mapping to N = 50, 82, 126
8. **Eq. (7):** Kilonova light curve with $t_{\rm diff} \approx (3\kappa M_{\rm ej}/4\pi c v_{\rm ej})^{1/2}$
9. **Eq. (8):** $\kappa \approx \kappa_0 + \kappa_{\rm lan} X_{\rm lan}$
10. **Eq. (9):** Worked $t_{\rm diff}$ evaluation

### Dimensional Consistency
- **Eq. (8)** — tool verdict **CONSISTENT** (all terms [E]⁻³ in natural units, i.e. cm² g⁻¹). ✓
- **Eq. (9)/$t_{\rm diff}$** — tool verdict **CONSISTENT** ($[\kappa M_{\rm ej}]$ = cm², divided by $[c\,v_{\rm ej}]$ = cm² s⁻², square root → s). ✓ The corrected $c\,v_{\rm ej}$ denominator is dimensionally required; the previously used $v_{\rm ej}^2$ would have carried s² error.
- **Eq. (1)** — UNDECIDABLE (tool); **manual audit: CONSISTENT**. $[Y]/[t]$ = s⁻¹ on the LHS; each term $Y \cdot \lambda$ = s⁻¹. ✓
- **Eq. (2)** — UNDECIDABLE (tool); **manual audit: CONSISTENT**. $n_n$ [cm⁻³] × $\langle\sigma v\rangle$ [cm³ s⁻¹] = s⁻¹, matching $\lambda_\beta$ [s⁻¹]; every term carries [Y]·s⁻¹ as the report claims. ✓
- **Eqs. (3), (4)** — UNDECIDABLE (tool); **manual audit: CONSISTENT**. $\langle\sigma_{n\gamma}\rangle$ used as MACS [cm²] (Käppeler convention at kT = 30 keV); $N\sigma$ is then a constant area along the chain — a proportionality, dimensionally sound. ✓
- **Eq. (5)** — UNDECIDABLE (tool); **manual audit: CONSISTENT**. $(2\pi\hbar^2/m_n k_BT)^{3/2}$ is the cube of the neutron thermal wavelength [cm³]; multiplied by $n_n$ [cm⁻³] it is dimensionless, as are $G$ ratios and $e^{S_n/k_BT}$. This is the standard NSE/(n,γ)–(γ,n) equilibrium ratio and matches the textbook form. ✓
- **Eq. (6)** — UNDECIDABLE (tool); **manual audit: dimensionless mapping**, valid. ✓
- **Eq. (7)** — UNDECIDABLE (tool); **manual audit: CONSISTENT**. $[M_{\rm ej}\dot Q_{\rm r}]$ = erg s⁻¹; $t_{\rm diff}/t$ and $t/t_{\rm dyn}$ dimensionless. ✓
- **Eq. (1a)** — UNDECIDABLE (tool); **manual audit: formula CONSISTENT** ($b$ in keV$^{1/2}$, $\sqrt{E}$ with $E$ in keV → dimensionless exponent). However, the *worked evaluation* attached to it fails — see CLAIM_MISMATCH below.
- **Symbolic Derivation Verifier:** 0 INVALID steps; both limit checks VERIFIED ($\lim_{n_n\to\infty} 1/(n_n\sigma v) = 0$, i.e. τₙ → 0 in the r-process limit; $\lim_{E\to\infty}\exp(-b/\sqrt{E}) = 1$, correct barrier transparency limit). The s-process steady-flow chain (τₙ ≫ τ_β → $N\sigma$ = const → Eq. 4) is logically coherent, with the steady-flow assumption correctly flagged [MODEL-DEPENDENT].

### Dismissed Dimension Flags
None (the checker produced 0 DIMENSION_FLAG verdicts).

### Topological Analysis
**Not topological.** The mathematics is ODE reaction-network kinetics, Saha/NSE statistical equilibrium, WKB tunneling, and photon-diffusion scaling — no fiber bundles, homotopy groups, characteristic classes, or gauge structures are invoked. Note: the Topology Classifier returned a generic false-positive (homotopy/fiber-bundle/Chern-class signatures), which I reject as inapplicable: none of those structures appear in the report's equations. The structural validity of the report's mathematics rests entirely on the dimensional and derivation checks above, which passed.

### Numerical Benchmarks
**Verified matches (5):**
- $t_{\rm diff}(\kappa=1) = 5.15\times10^5$ s (6.0 days) — computed 5.1538×10⁵ s, rel. error 7×10⁻⁴. **CLAIM_VERIFIED.**
- $t_{\rm diff}(\kappa=10) = 1.63\times10^6$ s (18.9 days) — computed 1.6298×10⁶ s, rel. error 1.5×10⁻⁴. **CLAIM_VERIFIED.**
- Red-component scaling $\kappa=3$: $1.63\times10^6\sqrt{3/10} \approx 9\times10^5$ s — computed 8.93×10⁵ s. **CLAIM_VERIFIED.**
- Gamow coefficient for ⁵⁶Fe+α: $b = 31.29\times52\times\sqrt{3.733} = 3143.8$ keV$^{1/2}$ ≈ 3.1×10³ keV$^{1/2}$. **CLAIM_VERIFIED.**
- Neutron-to-seed ratio $1.9\times10^6/2.8\times10^9 = 6.79\times10^{-4}$ — computed 6.786×10⁻⁴. **CLAIM_VERIFIED.**

**Confirmed mismatches (2) — the worked Gamow-factor check in §2.1:**
- At E = 1 MeV = 1000 keV: the correct exponent is $b/\sqrt{E} = 3143.8/\sqrt{1000} = 99.4$, giving $\exp(-99.4) \approx 6.7\times10^{-44}$. The report claims $\exp(-3.1) \approx 0.04$ — an error of ~42 orders of magnitude. The claimed value 0.04 is recoverable only as $b/E$ with E in keV (3144/1000 = 3.14), i.e. the report's own worked numbers inadvertently use the very $\exp(-b/E)$ form it correctly condemns as wrong.
- At E = 0.1 MeV = 100 keV: correct value $\exp(-314.4) \sim 10^{-137}$; claimed 1.4×10⁻⁴. (Even under the report's own erroneous convention the two quoted numbers are mutually inconsistent.)
- **Physically important consequence:** the *formula* (Eq. 1a) is correct, and the qualitative conclusion (α-capture on Fe is suppressed, fusion stalls at the iron peak) survives — indeed it is strengthened, since the true 1 MeV tunneling probability is astronomically small, not merely 4%. But the worked check must be recomputed to $\approx 6.7\times10^{-44}$ (1 MeV) and $\sim 10^{-137}$ (0.1 MeV), or the exponent stated as $2\pi\eta = 31.29\,Z_1Z_2\sqrt{\mu/E_{\rm keV}}$.

### Assessment
All ten governing equations of this report — the reaction network, the s-process steady-flow relation, the r-process Saha equilibrium, the kilonova diffusion formula, and the opacity parameterization — are dimensionally consistent under the declared SI/CGS symbol table, with no INCONSISTENT verdicts, no confirmed dimension flags, and verified limit behavior; the corrected $c\,v_{\rm ej}$ diffusion timescale is confirmed numerically to <0.1% against three independent worked values, and the baryon-conservation structure of Eq. (2) is sound. One point is withheld because a paper-internal worked numerical claim (the Gamow-factor cross-check in §2.1) was verified as arithmetically wrong by ~40 orders of magnitude — the formula is correct, but its evaluated numbers are not and must be corrected. The mathematical framework is therefore sound and internally coherent, with the single flagged numerical correction required before full benchmark-level endorsement.
