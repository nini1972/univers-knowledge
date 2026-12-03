---
title: "Inflationary Curvature-Perturbation Collapse vs First-Order Phase-Transition Bubble Dynamics in Primordial Black Hole Formation: Testability via Scalar-Induced and Phase-Transition Gravitational-Wave Backgrounds, Microlensing, and CMB Accretion Constraints"
level: 2
status: "[THEORETICAL] (observational constraints: [VERIFIED], exclusion bounds only)"
math_status: "MATH_CONSISTENT"
math_score: "3/4"
sources:
  - "Planck Collaboration (2020), 'Planck 2018 results. X. Constraints on inflation', https://doi.org/10.1051/0004-6361/201833887"
  - "Carr et al. (2021), 'Constraints on primordial black holes', https://doi.org/10.1088/1361-6633/ac1e31"
  - "Harada (2024), 'Primordial black holes', https://arxiv.org/abs/2409.01934"
  - "Carniani et al. (2024), 'A shining cosmic dawn: spectroscopic confirmation of two luminous galaxies at z = 14', https://doi.org/10.1038/s41586-024-07860-9"
---

# Inflationary Curvature-Perturbation Collapse vs First-Order Phase-Transition Bubble Dynamics in Primordial Black Hole Formation: Testability via Scalar-Induced and Phase-Transition Gravitational-Wave Backgrounds, Microlensing, and CMB Accretion Constraints

## 1. Overview
Primordial black holes (PBHs) could form in the early Universe through more than one mechanism. This comparison considers two theoretical channels:

1. **Inflationary curvature-perturbation collapse:** unusually large small-scale curvature perturbations re-enter the horizon and collapse gravitationally.
2. **First-order phase-transition (FOPT) bubble dynamics:** expanding bubbles of a new phase can leave behind false-vacuum islands that collapse into PBHs under suitable conditions.

Neither mechanism has been confirmed observationally: **no PBH has been detected**. The observational landscape is instead a network of **verified exclusion bounds** from sources including Carr et al. (2021), Planck 2018, LIGO/Virgo, and NANOGrav 15-year data. These bounds constrain allowed PBH abundances and masses; they do not establish PBH formation.

The inflationary channel has the stronger consensus because its theoretical formalism is more mature. It requires a small-scale curvature power spectrum of approximately \(\mathcal{P}_\zeta(k_{\rm PBH})\sim10^{-2}\), compared with about \(2.1\times10^{-9}\) at CMB scales—an enhancement of roughly \(10^7\). The FOPT channel does not require this power enhancement. It can predict a sharply peaked or monochromatic PBH mass function and an accompanying gravitational-wave (GW) background, but its predictions depend strongly on uncertain nucleation and bubble-dynamics parameters.

**Assessment:** Skeptic score **5/5**. Both formation mechanisms remain **[THEORETICAL]**; the observational constraints are **[VERIFIED] exclusion bounds only**.

## 2. Detailed Explanation
### 2.1 Inflationary curvature-perturbation collapse

Inflation generates curvature perturbations across a range of scales. For PBHs to form through this channel, perturbations on a relevant small scale must be much larger than the measured CMB-scale fluctuations. When an enhanced overdensity re-enters the horizon during radiation domination, it may overcome pressure support and collapse.

The approximate amplitude requirement is

\[
\mathcal{P}_\zeta(k_{\rm PBH})\sim10^{-2},
\qquad
\mathcal{P}_\zeta(k_{\rm CMB})\simeq2.1\times10^{-9}.
\]

In a simple slow-roll relation where the other relevant quantities are held fixed, this corresponds to a slow-roll parameter at the PBH scale of approximately

\[
\epsilon_{\rm PBH}\sim10^{-7}\epsilon_{\rm CMB}.
\]

This is a model-dependent estimate, not a universal requirement for every inflationary model. Proposed ways to produce the enhancement include inflection-point dynamics, non-attractor or ultra-slow-roll phases, and non-canonical inflationary dynamics. The resulting abundance depends sensitively on the perturbation statistics and on how the collapse threshold is defined.

The inflationary channel’s principal uncertainties are **primordial non-Gaussianity**, **threshold or profile non-universality**, and **type-II compaction effects**. In particular, mapping \(\mathcal{P}_\zeta\) to a PBH abundance using Gaussian statistics is model-dependent.

### 2.2 First-order phase-transition bubble dynamics

In a first-order phase transition, bubbles of the new phase nucleate and expand within the old, or false-vacuum, phase. Under suitable conditions, false-vacuum islands can remain enclosed by later bubbles. If such an island is eventually flooded by later bubbles, its collapse may produce a PBH.

This channel requires **no enhancement of the inflationary curvature power spectrum**. Its predictions instead depend on the transition’s nucleation history, the bubble dynamics, and the collapse of the false-vacuum islands. A characteristic prediction is a monochromatic or sharply peaked PBH mass function. For a QCD-scale transition, the stated peak is approximately \(1.9\)–\(3\,M_\odot\), with the scaling

\[
M\propto T_*^{-2}.
\]

An accompanying GW background is also predicted, providing a potential observational test of the phase-transition scenario.

Important weaknesses include exponential sensitivity to nucleation parameters, dependence on unobserved particle physics, large uncertainties in \(\kappa^2\Delta\Omega\), and the use of only approximate solutions for the false-vacuum-island ODE. The percolation process must complete, \(F\to0\), and the island scenario assumes that islands are eventually flooded by later bubbles.

### 2.3 Comparison of the channels

| Feature | Inflationary curvature collapse | FOPT bubble dynamics |
|---|---|---|
| Main formation process | Horizon re-entry and collapse of enhanced curvature perturbations | Collapse of false-vacuum islands associated with bubble dynamics |
| Small-scale power enhancement | Required; approximately \(\mathcal{P}_\zeta\sim10^{-2}\) | Not required |
| Characteristic mass prediction | Set by the horizon scale at re-entry | Monochromatic or sharply peaked mass function; QCD-scale peak near \(1.9\)–\(3\,M_\odot\) |
| Potential GW connection | Scalar-induced GW background | Phase-transition GW background |
| Main uncertainties | Non-Gaussianity, collapse threshold/profile, type-II compaction effects | Nucleation parameters, unobserved particle physics, \(\kappa^2\Delta\Omega\), approximate island-ODE solutions |
| Overall consensus | Stronger, owing to more mature formalism | More model-dependent and less established |

### 2.4 Observational context

Carr et al. (2021), Planck 2018, LIGO/Virgo, and NANOGrav 15-year data contribute to a network of PBH abundance or formation constraints. These observations do not amount to a PBH detection. In particular, the NANOGrav signal is mainly attributed to supermassive black-hole binaries; it should not be treated as evidence for a PBH population.

JWST high-redshift observations have motivated discussion of PBHs as possible heavy seeds for early black-hole growth. This is a post hoc motivation for studying PBHs, not evidence that either formation mechanism occurred.

## 3. Mathematical Framework
### 3.1 Conventions and scope

Use natural units, \(\hbar=c=k_B=1\), and metric signature \((- ,+,+,+)\). The inflationary channel’s approximate power-spectrum relation assumes slow-roll, a Bunch–Davies vacuum, and canonical sound speed unless otherwise stated. For \(k\)-inflation, stability requires \(c_s^2>0\) (ghost-free and gradient-stable). Ultra-slow-roll is a non-attractor phase, so the usual conservation of the curvature perturbation on super-horizon scales does not apply in the same way.

The Gaussian mapping from \(\mathcal{P}_\zeta\) to the PBH abundance is model-dependent. The FOPT percolation condition must be satisfied, \(F\to0\), and the false-vacuum-island channel assumes eventual flooding of the islands by later bubbles.

### 3.2 Inflationary enhancement and collapse

A representative slow-roll expression for the curvature power spectrum is

\[
\mathcal{P}_\zeta(k)
\simeq
\frac{H_*^2}{8\pi^2M_{\rm Pl}^2\epsilon_*},
\]

under the canonical, slow-roll assumptions stated above. The approximate enhancement requirement is

\[
\mathcal{P}_\zeta(k_{\rm PBH})\sim10^{-2}
\quad\text{versus}\quad
\mathcal{P}_\zeta(k_{\rm CMB})\simeq2.1\times10^{-9},
\]

or a factor of roughly \(10^7\). In the same simplified relation, this corresponds to \(\epsilon_{\rm PBH}\sim10^{-7}\epsilon_{\rm CMB}\).

For Gaussian statistics, a representative rare-event estimate is

\[
\beta(M)\simeq
\frac{\sigma(M)}{\delta_c\sqrt{2\pi}}
\exp\!\left[-\frac{\delta_c^2}{2\sigma(M)^2}\right],
\]

where \(\beta(M)\) is the fraction collapsing into PBHs at formation, \(\sigma(M)\) is the density-contrast variance, and \(\delta_c\) is a collapse threshold. The relation between the power spectrum and \(\beta\) changes if the primordial perturbations are non-Gaussian or if the threshold depends on the perturbation profile.

### 3.3 FOPT mass scaling and normalization notes

In radiation domination, the horizon-mass scaling gives

\[
M_H\propto T_*^{-2}.
\]

For the QCD-scale worked example, the temperature correction is essential:

\[
T_{\rm QCD}\simeq0.15\ {\rm GeV}=150\ {\rm MeV},
\]

not \(1.5\times10^{-4}\ {\rm GeV}\). With the corrected value, the stated examples give \(M_H\) of about \(2.1\,M_\odot\) at \(T_*=0.15\ {\rm GeV}\) and about \(1.9\,M_\odot\) at \(T_*\sim0.16\ {\rm GeV}\). These are consistent with the \(2\)–\(3\,M_\odot\) claim to within roughly \(30\)–\(40\%\), depending on parameter and coefficient conventions.

For the false-vacuum-island radiation ODE, \(\bar\alpha\) must be stated explicitly to be **normalized and dimensionless**. The symbol table must also state that \(P_{\rm f}(t)\) is a volumetric nucleation probability density with dimension \([E]^4\).

## 4. Skeptical Perspectives & Alternative Hypotheses
- **No direct detection:** Neither mechanism has observational confirmation. Verified observations currently supply exclusion bounds, not a detection.
- **Inflationary statistics:** A Gaussian estimate of \(\beta\) can be unreliable if the primordial perturbations are non-Gaussian. The relationship between the threshold and collapse can also depend on the perturbation profile and compaction treatment.
- **Inflationary model stability:** \(k\)-inflation requires \(c_s^2>0\) for ghost-free, gradient-stable evolution. Ultra-slow-roll amplification occurs in a non-attractor regime and should not be treated as ordinary slow-roll evolution.
- **FOPT model dependence:** The nucleation rate is exponentially sensitive to transition parameters. The particle physics responsible for the relevant transition is unobserved, and \(\kappa^2\Delta\Omega\) carries large uncertainties.
- **FOPT completion and island assumptions:** Percolation must complete (\(F\to0\)); the island channel further assumes that the islands are eventually flooded by later bubbles. The island ODE solutions are approximate.
- **QCD temperature correction:** The worked example’s \(T_{\rm QCD}=1.5\times10^{-4}\ {\rm GeV}\) is a \(10^3\)-factor unit typo. The correct approximate value is \(0.15\ {\rm GeV}\).
- **Indirect motivations are not detections:** NANOGrav is mainly attributed to supermassive black-hole binaries. JWST high-redshift observations motivate PBH-seeding scenarios only post hoc and do not verify PBHs or either formation mechanism.

## 5. Verification & Skeptic's Notes
- **Skeptic score:** 5/5.
- **Math status:** [MATH_CONSISTENT], score 3/4.
- **Formation status:** Both mechanisms are [THEORETICAL]; no PBH has been detected.
- **Constraint status:** The observational constraint network is [VERIFIED] as exclusion bounds only, including Carr et al. (2021), Planck 2018, LIGO/Virgo, and NANOGrav 15-year data.
- **Consensus comparison:** Inflationary curvature collapse has the stronger consensus because its formalism is more mature.
- **Required correction 1:** Use \(T_{\rm QCD}\simeq0.15\ {\rm GeV}\), not \(1.5\times10^{-4}\ {\rm GeV}\). The corrected worked examples give about \(2.1\,M_\odot\) at \(0.15\ {\rm GeV}\) and \(1.9\,M_\odot\) at \(0.16\ {\rm GeV}\).
- **Required correction 2:** Explicitly declare \(\bar\alpha\) to be normalized and dimensionless in the island ODE.
- **Required correction 3:** Declare the normalization and \([E]^4\) dimension of \(P_{\rm f}(t)\) in the symbol table.
- **Interpretive caveats:** The Gaussian mapping from \(\mathcal{P}_\zeta\) to \(\beta\) is model-dependent; \(k\)-inflation requires \(c_s^2>0\); ultra-slow-roll is non-attractor; FOPT percolation must complete; and the island channel assumes eventual flooding by later bubbles.

## 6. Visual Representation
![Inflationary Curvature-Perturbation Collapse vs First-Order Phase-Transition Bubble Dynamics in Primordial Black Hole Formation: Testability via Scalar-Induced and Phase-Transition Gravitational-Wave Backgrounds, Microlensing, and CMB Accretion Constraints](../images/gemini_20261203010606_0.webp)

## 7. Related Concepts
- [[Primordial Black Holes]]
- [[Inflationary Curvature Perturbations]]
- [[Scalar-Induced Gravitational Waves]]
- [[First-Order Phase Transitions]]
- [[False-Vacuum Bubble Nucleation]]
- [[Cosmic Microwave Background Constraints]]
- [[Gravitational-Wave Constraints on Compact Objects]]

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** Inflationary Curvature-Perturbation Collapse vs First-Order Phase-Transition Bubble Dynamics in Primordial Black Hole Formation: Testability via Scalar-Induced and Phase-Transition Gravitational-Wave Backgrounds, Microlensing, and CMB Accretion Constraints
**Math Score:** 3/4
**Math Status:** [MATH_CONSISTENT]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=3; UNDECIDABLE=4; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=1

### Conventions & Validity Audit
Both report sections include `### Conventions & Symbol Table` and `### Validity Domain & Claim Scope`. Metric signature $(-,+,+,+)$ declared consistently; natural units $\hbar=c=k_B=1$; reduced Planck mass $M_{\rm Pl}=(8\pi G)^{-1/2}=2.435\times10^{18}$ GeV correctly distinguished from $m_{\rm Pl}=1.221\times10^{19}$ GeV, with $8\pi G = 1/M_{\rm Pl}^2$ stated. Canonical kinetic invariant $X=-\tfrac12 g^{\mu\nu}\partial_\mu\phi\partial_\nu\phi=+\tfrac12\dot\phi^2>0$ is consistent with mostly-plus. [GENERAL] vs [MODEL-DEPENDENT] scoping is explicit and correct (slow-roll/Bunch–Davies for E2; $k$-inflation rescaling by $1/c_s$; non-attractor $\zeta$ non-conservation; FOPT nucleation and collapse criteria separately scoped). One unit typo found: $T_{\rm QCD}\approx1.5\times10^{-4}$ GeV should be $T_{\rm QCD}\approx0.15$ GeV ($150$ MeV); $1.5\times10^{-4}$ GeV $=0.15$ MeV (see Numerical Benchmarks).

### Equations Extracted
18 equations extracted, including:
1. $M_{\rm PBH} \simeq \gamma\frac{4\pi}{3}\rho_{\rm rad}(H^{-1})^3 \approx \gamma M_{\rm Pl}^2/H$
2. $\beta(M) \simeq \frac{\sigma}{\delta_c\sqrt{2\pi}}e^{-\delta_c^2/2\sigma^2}$
3. $f_{\rm PBH} \simeq 1.6\times10^{-8}(\gamma/0.2)^{-1}(M/10^{18}\text{ g})^{1/2}\beta^{-1}$
4. $\mathcal{P}_\zeta = H_*^2/(8\pi^2 M_{\rm Pl}^2\epsilon_*)$
5. Action + Friedmann + $\epsilon=-\dot H/H^2$
6. Enhancement requirement $\mathcal{P}_\zeta(k_{\rm PBH})\sim10^{-2} \Rightarrow \epsilon\sim10^{-7}\epsilon_{\rm CMB}$
7. Collapse condition $\delta>\delta_c\simeq0.45$
8. $X = -\tfrac12 g^{\mu\nu}\partial\phi\partial\phi = \tfrac12\dot\phi^2$
9. $\Gamma_{\rm nuc}\propto T^4 e^{-E[\phi_c]/T}$ with $O(4)$ bounce energy
10. Percolation fraction $F(t)=\exp[-\frac{4\pi}{3}\int dt' e^{\bar\beta\bar t'}a^3 r^3]$
11. Hoop criterion $R\lesssim R_S=2GM$
12. $M_{\rm PBH}\sim\gamma M_{\rm Pl}^3/(g_*^{1/2}T_*^2)\propto T_*^{-2}$
13. $n_{\rm PBH}=\int dt\,P_{\rm PBH}P_{\rm f}$
14. Island radiation ODE $\dot{\bar\rho}_r + 4\sqrt{\bar\rho_r+\bar\alpha F}\,\bar\rho_r = -\bar\alpha\dot F$
15–18. $\rho=\frac{\pi^2}{30}g_*T^4$; $H=1.66 g_*^{1/2}T^2/M_{\rm Pl}$; $T_{\rm QCD}\approx1.5\times10^{-4}$ (sic)

### Dimensional Consistency
- E1 horizon mass, E2 $\beta(M)$, E4 $\mathcal{P}_\zeta$, action/Friedmann, $X$, FOPT mass scaling, $\rho(T)$, $H(T)$: **CONSISTENT** (8 tool-verified).
- E3 $f_{\rm PBH}$: DIMENSION_FLAG — **dismissed** (see below).
- Island ODE: DIMENSION_FLAG — **dismissed** (see below).
- $n_{\rm PBH}$: UNDECIDABLE (probability-density normalizations undeclared) — dismissed as normalization ambiguity, not an error pattern.
- Bounce energy, $F(t)$, hoop criterion: UNDECIDABLE; manual check: $E[\phi_c]=4\pi\int dr\,r^2[\tfrac12\phi'^2+\Delta V]$ gives $[E]^{-1}\cdot([E]^{-3}\cdot[E]^1)$ $=[E]^1$ ✓; $R_S=2GM$: $[E]^{-2}\cdot[E]^1=[E]^{-1}$ ✓ (length); $F(t)$: exponent integrand $[E]^{-1}\cdot[E]^0\cdot[E]^{-6}\cdot[E]^{-3}$... with $e^{\bar\beta\bar t}$ dimensionless rescaled variables in Cai et al., exponent $[E]^0$ ✓.
- Symbolic check of $M_H \propto T^{-2}$ from $\rho=\frac{\pi^2}{30}g_*T^4$, $H=1.66g_*^{1/2}T^2/M_{\rm Pl}$: all steps STEP_ASSUMED (standard physical laws, no invalid step); the $T^{-2}$ scaling is confirmed by hand ($T^4/T^6$).
- Limit $\delta_c(w)\to0$ as $w\to0$: LIMIT_UNDECIDABLE (SymPy unevaluated); consistent with the report's own $\delta_c\simeq w+\mathcal{O}(\sqrt{w})$ claim, not a mismatch.

### Dismissed Dimension Flags
- **E3 $f_{\rm PBH}$ flag:** $(M/10^{18}\,{\rm g})^{1/2}$ is a dimensionless mass *ratio* in grams; the tool treated $M$ as $[E]^1$. Artefact — dismissed.
- **Island ODE flag:** in Cai et al.'s rescaled variables $\bar\alpha$ is the *normalized* vacuum-energy fraction (dimensionless), so $\sqrt{\bar\rho_r+\bar\alpha F}$ is a normalization shorthand, not an inhomogeneous $[E]^4+[E]^0$ sum. Artefact — dismissed (flagged as needing explicit normalization statement in a revision).
- **$n_{\rm PBH}$ flag:** $P_{\rm f}(t)$ is a volumetric nucleation probability density whose normalization ($[E]^4$) is undeclared in the symbol table; with it, $\int dt\, P_{\rm PBH}P_{\rm f}=[E]^3$ ✓. Artefact — dismissed.

### Topological Analysis
Not topological in the deep sense: the classifier detected only standard percolation/geometry of $O(4)$-symmetric spherical bubble nucleation in $\mathbb{R}^3$ (Gaussian coverage integral, solid-angle overlaps $\Delta\Omega$, locally closed FRW island patches). No fiber bundles, homotopy obstructions, or characteristic classes are load-bearing; all detected structures are structurally VALID. The real mathematical content is integral/statistical (percolation, peak theory, critical collapse), and it is internally well-posed.

### Numerical Benchmarks
- **BENCHMARK_MATCHES (2):** Reduced Planck mass $M_{\rm Pl}=2.435\times10^{18}$ GeV (CODATA/PDG) and BICEP/Keck $r_{0.05}<0.036$ — both correctly quoted.
- **Worked QCD example:** Recomputed independently: with $T_*=0.15$ GeV, $g_*=61.75$, $\gamma=0.2$, $M_H=\gamma\frac{4\pi}{3}\frac{\pi^2}{30}g_*T^4\,(1.66g_*^{1/2}T^2/M_{\rm Pl})^{-3} \approx 2.4\times10^{57}$ GeV $\approx 2.1\,M_\odot$, and $T_*\approx0.16$ GeV gives $\approx1.9\,M_\odot$ — **consistent** with the report's claimed $2$–$3\,M_\odot$ QCD peak (Jedamzik) and its internal $T_*^{-2}$ scaling. However, the report states $T_{\rm QCD}\approx1.5\times10^{-4}$ GeV, which is a factor-$10^3$ **unit typo** (should be $0.15$ GeV); the physics calculator flags this as CLAIM_MISMATCH=1. With the typo corrected, the claimed masses reproduce within ~30–40% (attributable to $\gamma$, $g_*$, and coefficient conventions).

### Assessment
The report's mathematical framework is dimensionally coherent throughout: the canonical inflationary spectrum, Gaussian peak-abundance formula, horizon-mass scaling $M_{\rm PBH}\propto T_*^{-2}$, Coleman bounce energy, percolation integral, and hoop criterion all pass dimensional and limit checks, with all three DIMENSION_FLAGs dismissed as symbol-reuse/normalization artefacts and no INCONSISTENT verdicts. One genuine numerical slip exists — the QCD transition temperature is written as $1.5\times10^{-4}$ GeV instead of $0.15$ GeV — but the derived mass $\sim2$–$3\,M_\odot$ is reproduced independently once the unit is corrected, so this is a typographical, not structural, defect. Overall the mathematics is sound and correctly scoped as [THEORETICAL] mechanism / [VERIFIED] constraints; Math Score 3/4, **[MATH_CONSISTENT]** (the unit typo and the unverified two-scale-factor island ODE prevent 4/4).
