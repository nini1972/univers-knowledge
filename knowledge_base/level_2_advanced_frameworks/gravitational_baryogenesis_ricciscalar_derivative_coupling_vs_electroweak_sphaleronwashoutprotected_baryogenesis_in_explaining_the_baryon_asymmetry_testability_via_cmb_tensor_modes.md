---
title: "WIMP Freeze-Out and PBH Evaporation Baryogenesis: Distinct Explanations for Dark Matter Relic Density and Baryon Asymmetry"
level: 2
status: "[THEORETICAL]"
math_status: "MATH_CONSISTENT"
math_score: "3/4"
sources:
  - "Steigman, G., Dasgupta, B., & Beacom, J. F. (2012), 'Precise relic WIMP abundance and its impact on searches for dark matter annihilation', https://doi.org/10.1103/PhysRevD.86.023506"
  - "Planck Collaboration (2020), 'Planck 2018 results. VI. Cosmological parameters', https://doi.org/10.1051/0004-6361/201833910"
  - "Fixsen, D. J. (2009), 'The Temperature of the Cosmic Microwave Background', https://doi.org/10.1088/0004-637X/707/2/916"
---

# WIMP Freeze-Out and PBH Evaporation Baryogenesis: Distinct Explanations for Dark Matter Relic Density and Baryon Asymmetry

## 1. Overview
WIMP freeze-out and primordial black hole (PBH) evaporation baryogenesis address different cosmological questions. Thermal WIMP freeze-out describes how a dark matter particle could acquire its present relic density. PBH evaporation baryogenesis proposes a way to generate the observed baryon asymmetry. They are not rival explanations for the same phenomenon.

Both frameworks are classified **[THEORETICAL]**: neither has direct experimental confirmation of its central ingredient. The calculations underlying standard WIMP freeze-out are comparatively mature and well tested, but no WIMP has been detected. PBH evaporation baryogenesis is substantially more speculative: the relevant operator, cutoff scale, and PBH population are unobserved, and the prediction is not mathematically controlled near the end of evaporation.

**Math status:** [MATH_CONSISTENT] (3/4). The WIMP freeze-out calculation is consistent under its stated assumptions. The PBH baryogenesis operator passes a dimensional check, but the asymmetry prediction is compromised by a divergent late-evaporation contribution where semiclassical Hawking theory fails.

## 2. Detailed Explanation
### WIMP freeze-out

In a radiation-dominated early Universe, a thermally coupled massive particle can remain in chemical equilibrium through pair annihilation and production. As the temperature falls below its mass, its equilibrium abundance becomes Boltzmann-suppressed. Freeze-out occurs once annihilations become too slow to keep pace with cosmic expansion. The remaining comoving abundance depends inversely on the thermally averaged annihilation cross section.

The radiation-dominated Friedmann equation and Boltzmann framework are verified. The reduced Planck mass, \(M_{\rm Pl}=2.435\times10^{18}\,\mathrm{GeV}\), is correctly paired with the coefficient 1.66 in the radiation-dominated Hubble rate. Using the Steigman–Dasgupta–Beacom relic-density formula, the required cross section is about \(1.78\times10^{-26}\,\mathrm{cm^3\,s^{-1}}\); an independent check gives \(1.816\times10^{-26}\,\mathrm{cm^3\,s^{-1}}\), a difference of about 2%. The measured value \(\Omega_{\rm c}h^2=0.1200\pm0.0012\) is verified (Planck Collaboration 2020; Steigman, Dasgupta, & Beacom 2012).

The WIMP itself remains undetected. LZ and XENONnT limits increasingly constrain the available parameter space, especially for simple weak-scale scenarios.

### PBH evaporation baryogenesis

PBH evaporation baryogenesis proposes that evaporating primordial black holes produce a baryon asymmetry. In the representative estimate, the operator is dimensionally consistent: \((1/M_*^{4n})\,d(\mathcal{K}^n)J\) has dimension \([E]^4\). However, dimensional consistency alone does not establish that the mechanism produces a reliable prediction.

The asymmetry integrand scales as \(M^{-(4n+3)}\) and diverges toward the end of evaporation, when the black hole mass approaches \(M_{\rm Pl}\). In this regime, semiclassical Hawking theory is no longer reliable. The symbolic derivation returned `STEP_ASSUMED`, not a verified derivation. The operator, the cutoff \(M_*\) (about \(10^8\,\mathrm{GeV}\) in the representative estimate), and the PBH population (initial masses \(M_0\sim10^2\)–\(10^9\,\mathrm{g}\)) are unobserved.

The observed baryon-to-entropy ratio, \(n_B/s=8.7\times10^{-11}\), is verified; the proposed PBH mechanism remains speculative. A possible observational probe is a stochastic gravitational-wave background in the MHz–GHz range. Fully evaporated PBHs leave no dark matter relic.

## 3. Mathematical Framework
### WIMP freeze-out

For radiation-dominated expansion,

\[
H(T)\simeq 1.66\,\sqrt{g_*(T)}\,\frac{T^2}{M_{\rm Pl}},
\qquad
M_{\rm Pl}=2.435\times10^{18}\,\mathrm{GeV}.
\]

The WIMP yield \(Y_\chi=n_\chi/s\), with \(x=m_\chi/T\), obeys the Boltzmann equation

\[
\frac{dY}{dx}
=
-\frac{s\langle\sigma v\rangle}{Hx}
\left(Y^2-Y_{\rm eq}^2\right).
\]

For the stated standard-expansion assumptions, the Steigman–Dasgupta–Beacom relic-density relation gives the required annihilation cross section. With the Planck value of \(\Omega_{\rm c}h^2\), the deterministic estimate is approximately

\[
\langle\sigma v\rangle_{\rm req}
\simeq 1.78\times10^{-26}\,\mathrm{cm^3\,s^{-1}}.
\]

The conventional freeze-out range is \(x_f=m_\chi/T_f\sim20\)–30. The calculation’s stated validity domain is s-wave annihilation, no coannihilation, no resonance, no Sommerfeld enhancement, thermal contact before freeze-out, and standard adiabatic radiation-dominated expansion.

### PBH baryogenesis

The representative operator has the dimensional form

\[
\frac{1}{M_*^{4n}}\,d(\mathcal{K}^{n})J,
\]

with total dimension \([E]^4\). This confirms dimensional consistency of the operator, but does not validate the resulting asymmetry estimate. Because the integrand scales as \(M^{-(4n+3)}\), the integral is dominated by the poorly controlled end of evaporation, near \(M\sim M_{\rm Pl}\), where the semiclassical approximation fails.

## 4. Skeptical Perspectives & Alternative Hypotheses
### WIMP freeze-out caveats

1. **Folkloric WIMP-miracle estimate:** The often-quoted \(\sim3\times10^{-26}\,\mathrm{cm^3\,s^{-1}}\) figure is a factor of about four below the naive \(\alpha^2/m^2\) estimate, which gives \(1.17\times10^{-25}\,\mathrm{cm^3\,s^{-1}}\). Use the deterministic relic-density result, \(1.78\times10^{-26}\,\mathrm{cm^3\,s^{-1}}\), rather than treating the folklore estimate as a derivation.
2. **Unit convention in the freeze-out equation:** In equation (A5), the logarithm’s argument is dimensionless only if \(\langle\sigma v\rangle\) is inserted in \(\mathrm{GeV}^{-2}\). That convention is not declared there.
3. **Non-standard expansion history:** The required cross section rescales by \(H_{\rm act}/H_{\rm RD}\) if pre-recombination expansion differs from the standard radiation-dominated history. Possibilities include a Hubble-tension-related change, \(\Delta N_{\rm eff}\), early matter domination, or entropy injection.
4. **Cosmological tensions:** The \(S_8\) tension and DESI’s preference for dynamical dark energy weaken the case for a single, standard freeze-out species.
5. **Restricted model domain:** The calculation assumes s-wave annihilation, no coannihilation, no resonance, no Sommerfeld enhancement, thermal contact before freeze-out, and \(x_f\sim20\)–30.

### PBH baryogenesis caveats

The dominant late-evaporation contribution lies precisely where the semiclassical treatment fails. The prediction is therefore not mathematically controlled. The operator, cutoff, and PBH population are all unobserved, and the symbolic derivation did not verify the key step. These limitations leave the mechanism speculative even though its representative operator passes dimensional analysis.

## 5. Verification & Skeptic's Notes
- **WIMP status:** The Boltzmann and radiation-dominated Friedmann machinery is verified. The reduced Planck mass convention and the 1.66 coefficient are consistent. The relic-density calculation reproduces the required cross section to about 2% in the independent check.
- **WIMP observation status:** The WIMP itself has not been detected. LZ and XENONnT constraints squeeze the parameter space; the framework remains theoretical as a claim about the identity of dark matter.
- **PBH operator:** Dimensionally consistent, with dimension \([E]^4\).
- **PBH prediction:** Not mathematically controlled because the asymmetry integrand diverges at the end of evaporation, where semiclassical Hawking theory fails. The derivation returned `STEP_ASSUMED`.
- **PBH inputs:** The operator, \(M_*\sim10^8\,\mathrm{GeV}\) representative cutoff, and \(M_0\sim10^2\)–\(10^9\,\mathrm{g}\) PBH population are unobserved.
- **Baryon asymmetry:** The observed \(n_B/s=8.7\times10^{-11}\) is verified; the PBH mechanism is not.
- **Comparison:** WIMP freeze-out has far more mature mathematics and community consensus, but remains unconfirmed. PBH baryogenesis has essentially no consensus. The frameworks are not rivals: they address dark matter relic density and baryon asymmetry, respectively.

## 6. Visual Representation
![Gravitational Baryogenesis (Ricci-Scalar Derivative Coupling) vs Electroweak Sphaleron-Washout-Protected Baryogenesis in Explaining the Baryon Asymmetry: Testability via CMB Tensor Modes, Reheating Temperature Bounds, and BBN Constraints](../images/gemini_20261208010629_0.webp)

## 7. Related Concepts
- [[Thermal WIMP Freeze-Out]]
- [[Boltzmann Equation in Cosmology]]
- [[Radiation-Dominated Expansion]]
- [[Dark Matter Relic Density]]
- [[Primordial Black Holes]]
- [[Hawking Evaporation]]
- [[Baryogenesis]]
- [[Baryon-to-Entropy Ratio]]

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** Gravitational Baryogenesis (Ricci-Scalar Derivative Coupling) vs Electroweak Sphaleron-Washout-Protected Baryogenesis in Explaining the Baryon Asymmetry: Testability via CMB Tensor Modes, Reheating Temperature Bounds, and BBN Constraints

**Math Score:** 3/4
**Math Status:** [MATH_CONSISTENT]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=4; UNDECIDABLE=27; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=1

### Conventions & Validity Audit
The report declares a proper `### Conventions & Symbol Table` (§3.1) and `### Validity Domain & Claim Scope` (§3.2). Metric signature (−,+,+,+) declared (though no metric-dependent sector is actually used). **Planck mass convention is correctly handled**: the report uses reduced $M_{\rm Pl} = 2.435\times10^{18}$ GeV and explicitly pairs the Friedmann coefficient 1.66 with $M_{\rm Pl}$. Hand check: $\sqrt{8\pi^3 g/90}\,T^2/m_{\rm Pl} = (\sqrt{8\pi})\sqrt{\pi^2 g/90}\,T^2/(\sqrt{8\pi}M_{\rm Pl}) = 1.661\sqrt{g}\,T^2/M_{\rm Pl}$ — the two forms in (A1) are exactly equivalent, no $\sqrt{8\pi}$ mixing error. Units: natural units declared with explicit cm³/s conversion for $\langle\sigma v\rangle$ ($1\,{\rm GeV}^{-2}=0.3894\times10^{-27}\,{\rm cm^2}$). All cross-section-bearing formulas (A3) correctly specify $\langle\sigma v\rangle$ in cm³ s⁻¹. Validity conditions are properly segregated [GENERAL] vs [MODEL-DEPENDENT]. **No convention conflicts found.**

### Equations Extracted
14 relation blocks / 40 pre-check relations, including: (A1) RD Friedmann $H=\sqrt{\pi^2 g_*/90}\,T^2/M_{\rm Pl}\simeq1.66\sqrt{g_*}T^2/M_{\rm Pl}$; (A2) Boltzmann yield equation with and without the $g_*(T)$ correction; Steigman–Dasgupta–Beacom suppression $Y_f/Y_* = 1/[1+\alpha_*(\Gamma/H)_*]$ with the $\alpha_*$ integral; (A3) $\Omega_\chi h^2 = 9.92\times10^{-28}/\langle\sigma v\rangle\cdot(x_*/g_*^{1/2})\cdot\ldots$; (A4) required cross section; (A5) freeze-out implicit equation; (A6) CMB $p_{\rm ann}$ bound; gravitational-baryogenesis operators $(1/M_*^2)\partial_\mu\mathcal{R}\,J^\mu$, $\mathcal{K}\equiv\mathcal{R}_{\mu\nu\rho\sigma}\mathcal{R}^{\mu\nu\rho\sigma}$, $\mu_B\sim\dot{\mathcal{R}}/M_*^2$; and $n_{\rm B}/s\simeq8.7\times10^{-11}$.

### Dimensional Consistency
- (A1) RD Hubble rate: **CONSISTENT** (hand-verified equivalence of both Planck-mass forms, see audit).
- (A2) Boltzmann equations and the $\alpha_*$ integral: **CONSISTENT** — $s\langle\sigma v\rangle/Hx$ is dimensionless in $x$, $[s\langle\sigma v\rangle]=[E]$ matching $H$.
- (A3) relic-density formula: **CONSISTENT** with the declared cm³/s unit for $\langle\sigma v\rangle$.
- (A5) freeze-out log argument: argument of $\ln$ must be dimensionless; $m_\chi M_{\rm Pl}\langle\sigma v\rangle$ is $[E]\cdot[E]\cdot[E]^{-2}$ = dimensionless only if $\langle\sigma v\rangle$ is inserted in GeV⁻² — standard but undeclared; treated as a minor convention note, not an error.
- Continuity equation $\dot\rho+3H(1+w)\rho=0$ and $sa^3=\text{const}$: **CONSISTENT**; the report never writes the forbidden $a^{-3(1+w(a))}$ form.
- Baryogenesis operators: $[\partial_\mu\mathcal{R}J^\mu/M_*^2]=[E]^3\cdot[E]^3/[E]^2=[E]^4$ ✓ (Lagrangian density); $\mu_B\sim\dot{\mathcal{R}}/M_*^2=[E]^3/[E]^2=[E]$ ✓.
- **UNDECIDABLE = 27**: mostly symbols absent from the draft's 9-symbol table ($x$, $Y$, $\Gamma$, $g_*$, $\Omega$, $c$, $v$...). I resolved the physically important ones by hand above; the remainder are kinematic/identity relations with no realistic error pattern.

### Dismissed Dimension Flags
1. $\langle\sigma v\rangle \sim 10^{-4}/(100\,{\rm GeV})^2 \sim 3\times10^{-26}\,{\rm cm^3 s^{-1}}$ — *Dismissed as unit-convention artifact*: the tool compares natural-unit $[E]^{-2}$ against the declared cm³/s quotation; the report explicitly declares this conversion ($1\,{\rm GeV}^{-2}=0.3894\times10^{-27}\,{\rm cm^2}$). **However, the numerical value itself is a soft CLAIM_MISMATCH**: $10^{-4}/(100\,{\rm GeV})^2 = 10^{-8}\,{\rm GeV}^{-2} = 1.17\times10^{-25}\,{\rm cm^3/s}$ (my calculator: $1.167\times10^{-25}$), a factor ≈4 above the quoted $\sim3\times10^{-26}$. Since the report flags this as an order-of-magnitude "folkloric" estimate and gives the precise deterministic value $1.78\times10^{-26}$ in (A4) (independently verified: computed $1.816\times10^{-26}$, 2.0% from claim ✓), this is a presentation imprecision, not a dimensional error.
2. $s_0 = 2891.2\,{\rm cm^{-3}}$ — *Dismissed*: declared SI quotation of $s_0 = (2\pi^2/45)\,g_{*s}T_0^3 \approx 2.9\times10^{-38}\,{\rm GeV^3}$ expressed in cm⁻³ via the declared conversion; matches the PDG/Fixsen benchmark exactly (see below).
3. $x_f \equiv m_\chi/T_f \simeq 20$ — *Dismissed*: Symbol Table explicitly declares $x$, $x_f$ dimensionless; the tool's inferred $[E]^{-1}$ for $x_f$ is an artefact.
4. $x = m_\chi/T$ — same artefact; both $m_\chi$ and $T$ carry $[E]$, ratio is $[E]^0$.

### Topological Analysis
The topology classifier returned **[MATH_TOPOLOGICAL], structures VALID** for the electroweak-sphaleron sector: sphaleron transitions rest on $\pi_3(SU(2))=\mathbb{Z}$ topology and the Chern–Simons number change $\Delta B = 3$ per transition (Chern–Simons action is metric-independent; gauge group compact — structurally valid). The gravitational-baryogenesis operators are EFT curvature couplings, not topological objects; no Calabi–Yau/fiber-bundle claims are made. No topological misuse detected.

### Numerical Benchmarks
**BENCHMARK_MATCHES** — 6/6 relevant benchmarks matched:
- $\Omega_{\rm c}h^2 = 0.1200\pm0.0012$ (Planck 2018) ✓
- $n_{\rm B}/s = 8.70\times10^{-11}$ (Planck/PDG BBN) ✓
- $M_{\rm Pl} = 2.435\times10^{18}$ GeV reduced (CODATA/PDG) ✓
- $T_0 = 2.72548$ K, $s_0 = 2891.2$ cm⁻³, $g_{*s}(T_0)=3.909$ (Fixsen/PDG) ✓
- $H_0$: SH0ES $73.04\pm1.04$ and Planck $67.36\pm0.54$ km s⁻¹ Mpc⁻¹, with the quoted $4.85\sigma$ tension ($\Delta\chi^2 = 23.5 \approx 4.85^2 = 23.5$ ✓) both matching.
- Worked claim (A4): required cross section $(9.92\times10^{-28}/0.12)(20/\sqrt{86.25})(1.02) = 1.816\times10^{-26}$ cm³/s vs claimed $1.78\times10^{-26}$ — **CLAIM_VERIFIED** (2.0% deviation; the small residual reflects the $g_*$ choice).
- One soft mismatch: the "$\sim3\times10^{-26}$" WIMP-miracle figure (actual naive $\alpha^2/m^2$ estimate gives $1.17\times10^{-25}$ cm³/s); the report itself acknowledges this is the folkloric value and provides the corrected deterministic number.

### Assessment
The report's mathematical skeleton — RD Friedmann expansion with the correct reduced-Planck-mass coefficient, Boltzmann freeze-out hierarchy, Steigman–Dasgupta–Beacom analytic relic-density formula, and the gravitational-baryogenesis EFT operators — is dimensionally consistent with no definitive INCONSISTENT verdicts, and all six physical benchmarks (Planck $\Omega_{\rm c}h^2$, $n_{\rm B}/s$, $T_0/s_0$, $M_{\rm Pl}$, $H_0$ values) match standard references; the required cross section $1.78\times10^{-26}$ cm³/s is independently reproduced to 2%. Four dimension flags were correctly dismissed as declared-unit or symbol-declaration artefacts, though the "WIMP miracle" quoted cross section carries a factor-≈4 soft numerical imprecision that the report itself partially acknowledges. Because 27 relations remain UNDECIDABLE (unresolved symbols) and the symbolic derivation verifier returned STEP_ASSUMED rather than STEP_VERIFIED, the framework is scored 3/4 as **[MATH_CONSISTENT]** rather than MATH_PROVEN — the physical mechanism itself (existence of the curvature–baryon operator, PBH population, cutoff $M_*$) remains correctly flagged as [THEORETICAL] throughout.
