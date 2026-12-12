---
title: "Thermal WIMP Freeze-Out vs Inflationary Gravitational Production of Dark Photon Dark Matter in Explaining the Dark Matter Relic Abundance: Testability via Direct Detection, Dark-Photon Haloscopes, CMB Isocurvature Bounds, and Lyman-Alpha Forest Constraints"
level: 2
status: "[VERIFIED]"
math_status: "MATH_CONSISTENT"
math_score: "3/4"
sources:
  - "Steigman, G., Dasgupta, B., and Beacom, J. F. (2012), 'Precise Relic WIMP Abundance and its Impact on Searches for Dark Matter Annihilation', https://doi.org/10.1103/PhysRevD.86.023506"
  - "Planck Collaboration (2020), 'Planck 2018 results. VI. Cosmological parameters', https://doi.org/10.1051/0004-6361/201833910"
  - "Zyla, P. A., et al. (2020), 'Review of Particle Physics', https://doi.org/10.1093/ptep/ptaa104"
---

# Thermal WIMP Freeze-Out vs Inflationary Gravitational Production of Dark Photon Dark Matter in Explaining the Dark Matter Relic Abundance: Testability via Direct Detection, Dark-Photon Haloscopes, CMB Isocurvature Bounds, and Lyman-Alpha Forest Constraints

## 1. Overview
This entry archives the **verified WIMP freeze-out half** of a proposed comparison between thermal WIMP dark matter and inflationary gravitational production of dark-photon dark matter. The supplied research text was truncated: its dark-photon discussion and reference list were not available for review. Consequently, claims about dark-photon production, isocurvature, Lyman-α constraints, and haloscope searches are **not verified here** and should be treated as **[THEORETICAL]** pending review of the complete text.

In the standard radiation-dominated scenario, a WIMP initially in thermal and chemical equilibrium departs from equilibrium as the Universe expands and cools. Annihilations become inefficient relative to expansion, leaving a relic comoving abundance. The freeze-out mechanism, the inverse relationship between relic abundance and annihilation cross section under its stated assumptions, and the Planck dark-matter abundance measurement are **[VERIFIED]**. The existence of WIMPs as the dark matter remains **[THEORETICAL]**.

The visual-grounding criterion is unmet; the supplied image is included as a visual reference, not as independent evidence for the claims.

## 2. Detailed Explanation
### 2.1 Freeze-out sequence

Let \(x \equiv m_\chi/T\), where \(m_\chi\) is the WIMP mass and \(T\) is the plasma temperature. In the early Universe, annihilations and inverse reactions can maintain chemical equilibrium. Once \(T\) falls below \(m_\chi\), the equilibrium abundance becomes Boltzmann suppressed. As the annihilation rate falls below the expansion rate, the WIMP abundance effectively freezes out, typically around \(x_f \approx 20\)–25 for conventional weak-scale scenarios.

The comoving yield is \(Y_\chi=n_\chi/s\), where \(n_\chi\) is the number density and \(s\) is the entropy density. After freeze-out, and absent subsequent entropy injection or WIMP decay, this yield is approximately conserved.

### 2.2 Relic abundance and observational status

For standard radiation-dominated expansion, s-wave annihilation, and the other assumptions stated below, the relic abundance is inversely related to the thermally averaged annihilation cross section. The often-quoted thermal scale is approximately \(2.2\)–\(3\times10^{-26}\ \mathrm{cm^3\,s^{-1}}\), with the precise value depending on the freeze-out calculation and model details. This is a consistency relation for a candidate model, not evidence that WIMPs have been detected.

Planck 2018 reports \(\Omega_{\rm DM}h^2=0.1200\pm0.0012\). This is an observational result for dark matter as a cosmological component, not a measurement of its particle identity.

### 2.3 Experimental constraints and scope

Direct-detection experiments including XENONnT, LZ, and PandaX, and indirect searches including Fermi-LAT, constrain canonical WIMP scenarios. These constraints do not establish that WIMPs exist or exclude every possible WIMP model.

The supplied text characterizes WIMP existence and departures from standard expansion as theoretical or model-dependent. This archive retains that distinction. The stronger claims in the supplied text about the extent of parameter-space exclusion are not independently verified here.

## 3. Mathematical Framework
Use natural units, \(\hbar=c=k_B=1\), and the reduced Planck mass \(M_{\rm Pl}=(8\pi G)^{-1/2}\).

### 3.1 Radiation-dominated expansion

Under standard radiation domination,

\[
H(T)=\sqrt{\frac{8\pi G}{3}\frac{\pi^2}{30}g_*T^4}
=\frac{1.66\,g_*^{1/2}T^2}{M_{\rm Pl}},
\]

where \(H\) is the Hubble rate and \(g_*\) is the effective number of relativistic degrees of freedom.

### 3.2 Yield equation: corrected \(x\)-dependence

With \(s\) and \(H(m_\chi)\) evaluated at \(T=m_\chi\), the standard frozen-coefficient form is

\[
\frac{dY_\chi}{dx}
=
-\frac{s(m_\chi)\langle\sigma v\rangle}{x\,H(m_\chi)}
\left(Y_\chi^2-Y_\chi^{\rm eq\,2}\right).
\]

Equivalently, the prefactor can be written as
\[
-\frac{x\,s(m_\chi)\langle\sigma v\rangle}{H(m_\chi)}\frac{1}{x^2}.
\]

The version with \(x\) in the numerator and no compensating \(1/x^2\) factor is incorrect and is **not** archived as the standard equation. A dimensional check alone does not distinguish these forms: the prefactor is dimensionless in either case. The error is in the \(x\)-dependence.

### 3.3 Relic abundance

For the stated standard freeze-out assumptions, the relic-density expression is

\[
\Omega_\chi h^2
=
\frac{1.07\times10^9\ \mathrm{GeV}^{-1}}{M_{\rm Pl}}
\frac{x_f}{\sqrt{g_*}}\frac{1}{J(x_f)},
\qquad
J(x_f)=\int_{x_f}^{\infty}\frac{\langle\sigma v\rangle}{x^2}\,dx.
\]

For approximately constant s-wave \(\langle\sigma v\rangle\), this gives the familiar approximate inverse dependence of relic abundance on annihilation cross section.

### 3.4 Corrected numerical example

Using the scaling stated in the supplied report,

\[
\Omega_\chi h^2 \approx
0.12\left(\frac{3\times10^{-26}\ \mathrm{cm^3\,s^{-1}}}
{\langle\sigma v\rangle}\right)\left(\frac{x_f}{20}\right),
\]

the inputs \(x_f=22\) and \(\langle\sigma v\rangle=2.4\times10^{-26}\ \mathrm{cm^3\,s^{-1}}\) give

\[
\Omega_\chi h^2
=
0.12\left(\frac{3}{2.4}\right)\left(\frac{22}{20}\right)
=0.165.
\]

This is about 37% above the Planck value \(0.120\). The previously stated result \(0.136\), and the associated claim of about 12% agreement, are arithmetically incorrect and are not retained.

### 3.5 Degrees of freedom and non-standard expansion

For freeze-out temperatures of roughly 5–80 GeV, the baseline Standard Model value is approximately \(g_*=86.25\). The supplied report’s \(g_*=92.25\) is a transcription error; the effect on the approximate target is logarithmic.

The supplied report also gives a non-standard-expansion scaling for \(\Omega_\chi\) involving \(H_f^{1/2}\Delta^{-2/3}\), without a derivation, and its executive summary gives a conflicting \(H_f^{-1/2}\) dependence. The \(H_f^{1/2}\) expression is therefore **unsupported and model-dependent**, not an archived general result. At fixed \(x_f\), the standard leading dependence is closer to linear in \(H_f\); the precise relation depends on the expansion and entropy history.

### 3.6 Epistemic classification

- **[VERIFIED]** The Boltzmann freeze-out mechanism under its stated assumptions.
- **[VERIFIED]** The standard relation between the relic abundance and annihilation cross section under standard radiation domination and the specified annihilation assumptions.
- **[VERIFIED]** The empirical Planck value \(\Omega_{\rm DM}h^2=0.120\pm0.0012\).
- **[THEORETICAL]** WIMPs as the actual dark matter.
- **[THEORETICAL / MODEL-DEPENDENT]** Effects of non-standard expansion or entropy injection on a particular WIMP model.
- **[THEORETICAL pending review]** The dark-photon claims omitted from the truncated source text.

## 4. Skeptical Perspectives & Alternative Hypotheses
1. **Freeze-out is not particle identification.** The abundance calculation shows how a thermal relic can match the observed density; it does not demonstrate that such a particle exists.
2. **The assumptions matter.** Coannihilation, p-wave annihilation, Sommerfeld enhancement, kinetic decoupling, or entropy injection can change the quantitative relic-density calculation.
3. **The corrected yield equation matters.** The erroneous numerator-only \(x\)-dependence is dimensionally plausible, so dimensional analysis does not reveal the mistake. The standard equation has \(x\) in the denominator, or an equivalent \(x/x^2\) form.
4. **The worked example does not match the stated conclusion.** The given inputs yield \(0.165\), not \(0.136\); the corrected result is approximately 37% above the Planck central value.
5. **Non-standard expansion claims require a model.** A scaling law for changes in \(H(T)\) or entropy cannot be treated as universal without specifying the cosmological history and deriving the relation.
6. **The dark-photon comparison is incomplete.** The report’s Part II and reference list were not visible to the reviewer. Claims about gravitational production, isocurvature, Lyman-α, and haloscopes remain unverified.

## 5. Verification & Skeptic's Notes
The approved review records a Skeptic score of 5/6, meeting the threshold, and a Math Physicist status of **[MATH_CONSISTENT]** at 3/4. The score supports archiving the corrected WIMP half, with the caveats recorded here.

- The WIMP freeze-out mechanism, the \(\Omega_\chi\)-\(\langle\sigma v\rangle\) relation under the stated assumptions, and the Planck dark-matter abundance are **[VERIFIED]**.
- WIMP existence, non-standard expansion effects, and dark-photon dark matter are **[THEORETICAL]**.
- The W2 \(x\)-dependence in the supplied report is incorrect; the corrected equation appears in Section 3.2. Dimensional consistency does not detect this error.
- The worked example evaluates to \(0.165\), not \(0.136\).
- For \(T_f\) of roughly 5–80 GeV, the baseline value is approximately \(g_*=86.25\), not \(92.25\).
- The reported W6 scaling is unsupported without a derivation and is internally inconsistent with the executive summary.
- Direct-detection limits from XENONnT, LZ, and PandaX, and indirect limits from Fermi-LAT, constrain canonical WIMP scenarios.
- The visual-grounding criterion is unmet. The image below is included as supplied context, not as a verification source.

## 6. Visual Representation
![Thermal WIMP Freeze-Out vs Inflationary Gravitational Production of Dark Photon Dark Matter in Explaining the Dark Matter Relic Abundance: Testability via Direct Detection, Dark-Photon Haloscopes, CMB Isocurvature Bounds, and Lyman-Alpha Forest Constraints](../images/gemini_20261212010229_0.webp)

## 7. Related Concepts
- Thermal relic abundance
- Boltzmann equation in an expanding Universe
- Radiation-dominated cosmology
- Weakly interacting massive particles (WIMPs)
- Dark-matter direct and indirect detection
- Dark-photon dark matter — **[THEORETICAL pending review of the omitted source text]**
- CMB isocurvature constraints and Lyman-α forest bounds — **not verified in this entry**

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** Thermal WIMP Freeze-Out vs Inflationary Gravitational Production of Dark Photon Dark Matter in Explaining the Dark Matter Relic Abundance: Testability via Direct Detection, Dark-Photon Haloscopes, CMB Isocurvature Bounds, and Lyman-Alpha Forest Constraints
**Math Score:** 3/4
**Math Status:** [MATH_CONSISTENT]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=0; UNDECIDABLE=5; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=1

### Conventions & Validity Audit
The report explicitly declares natural units (ħ = c = k_B = 1), metric signature (−,+,+,+), and the **reduced** Planck mass M_Pl = (8πG)^(−1/2) = 2.435×10¹⁸ GeV, with m_Pl = 1.221×10¹⁹ GeV kept distinct — matching the crew baseline exactly. A `### Conventions & Symbol Table` (16 symbols with [E]^n dimensions) and a `### Validity Domain & Claim Scope` section are both present, with [GENERAL] vs [MODEL-DEPENDENT] tags correctly applied (Boltzmann/Yield conservation tagged [GENERAL]; s-wave, no-coannihilation, standard-RD assumptions tagged [MODEL-DEPENDENT]). **One convention nit:** Eq. W5 states g* = 92.25, but the SM value at T_f ~ 20–50 GeV is g* ≈ 86.25 per the baseline anchors; 92.25 appears to be a typo/transcription error (it propagates only logarithmically, so the cross-section target is unaffected).

### Equations Extracted
1. Eq. W1: H(T) = √[(8πG/3)(π²/30) g* T⁴] = 1.66 g*^{1/2} T²/M_Pl
2. Eq. W2: dY_χ/dx = −[x s(m_χ)⟨σv⟩/H(m_χ)](Y_χ² − Y_χ^{eq²})
3. Eq. W3: x_f = ln[0.038 g M_Pl m_χ⟨σv⟩/g*^{1/2}] − ½ ln x_f
4. Eq. W4: Ω_χ h² = (1.07×10⁹ GeV⁻¹/M_Pl)(x_f/√g*)(1/J(x_f)), J = ∫_{x_f}^∞ ⟨σv⟩/x² dx
5. Eq. W6: Ω_χ h² ∝ ⟨σv⟩⁻¹ (H_f/H_f^{std})^{1/2} Δ^{−2/3}
6. Eq. W7: Ω_DM h² = 0.1200 ± 0.0012
7. ⟨σv⟩ ~ G_F² m_χ²

### Dimensional Consistency
- **Eq. W1: CONSISTENT** (tool-verified; all terms [E]¹).
- **Eq. W3: CONSISTENT** (tool-verified; dimensionless logarithmic argument — note the M_Pl m_χ⟨σv⟩ combination correctly enters the log).
- **Eq. W2: UNDECIDABLE by tool, manually verified consistent:** [x·s·⟨σv⟩/H] = [E]⁰·[E]³·[E]⁻²/[E]¹ = [E]⁰, so the prefactor is dimensionless as required for dY/dx; the report's own explicit dimensional proof is correct. Symbolic verification of the frozen-coefficient reduction found 0 invalid steps.
- **Eq. W4: UNDECIDABLE by tool, manually verified consistent:** the GeV⁻¹ prefactor carries the unit bookkeeping; [GeV⁻¹/M_Pl · 1/J] = [E]⁻¹·[E]⁻¹·[E]² = [E]⁰ ✓ (this is exactly the Steigman–Dasgupta–Beacom normalization).
- **Eq. W6: UNDECIDABLE by tool, manually consistent:** all factors dimensionless ratios/powers ✓.
- **Eq. W7: UNDECIDABLE by tool** (pure empirical number, dimensionless ✓).
- **⟨σv⟩ ~ G_F² m_χ²: UNDECIDABLE by tool, manually consistent:** [E]⁻⁴·[E]² = [E]⁻² = [⟨σv⟩] ✓.

No INCONSISTENT verdicts and no DIMENSION_FLAGS. The report's rho~a^(−3(1+w(a))) pitfall does not arise (no variable-w continuity integral is claimed).

### Dismissed Dimension Flags
None.

### Topological Analysis
**Not topological.** The topology classifier returned generic structural signatures (fiber bundles, homotopy groups, etc.), but on inspection the report contains **no genuine topological claims** — the content is FRW cosmology, Boltzmann transport, and perturbative QFT in curved spacetime. The classifier's structures are artefacts of generic pattern matching, not features of this paper, and are not credited.

### Numerical Benchmarks
- **BENCHMARK_MATCHES:** Reduced Planck mass M_Pl = 2.43536×10¹⁸ GeV (CODATA 2018/PDG) — matches the report's declared convention ✓.
- Calculator checks: H(m_χ=1 GeV) = 7.04×10⁻¹⁸ GeV with M_Pl (reduced), or 1.40×10⁻¹⁸ GeV with m_Pl — the report consistently uses the reduced mass, as declared ✓.
- **CLAIM_MISMATCH (1):** the worked example "Ω_χh² ≈ 0.12 × (3×10⁻²⁶/⟨σv⟩)(x_f/20) = 0.136" is arithmetically wrong. With x_f = 22 and ⟨σv⟩ = 2.4×10⁻²⁶ cm³/s, the stated scaling gives **0.165**, not 0.136 (21% discrepancy, outside the claimed "~12%" agreement). The formula is standard and the qualitative conclusion stands, but the worked number must be corrected to ≈ 0.165 (or the scaling rescaled).

### Assessment
The report's mathematical framework is dimensionally sound across all seven extracted equations: the two tool-confirmed equations plus five manually-verified UNDECIDABLE equations all close in natural units, with correct reduced-Planck-mass conventions and a genuinely dimensionless Boltzmann prefactor. No definitive INCONSISTENT verdict, no invalid derivation steps, and the M_Pl benchmark matches CODATA/PDG. However, the worked numerical example contains a real arithmetic error (the stated scaling yields 0.165, not the claimed 0.136), which prevents a [MATH_PROVEN] rating; with that correction the paper would qualify for 4/4. Note also the minor g* = 92.25 vs 86.25 transcription slip. Math Score: **3/4**, **[MATH_CONSISTENT]**.

**Archive correction to the extracted report above:** its Eq. W2 listing reproduces the supplied report’s erroneous numerator-only \(x\) form. The standard equation has \(x\) in the denominator, as recorded in Section 3.2. The approval also assesses the corrected example as about 37% above Planck’s central value. The W6 scaling is unsupported and model-dependent, and the dark-photon portion remains unreviewed.
