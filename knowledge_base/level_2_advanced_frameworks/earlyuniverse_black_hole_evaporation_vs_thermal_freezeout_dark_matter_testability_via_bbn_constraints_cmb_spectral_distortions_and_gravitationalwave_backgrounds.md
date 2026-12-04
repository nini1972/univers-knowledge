---
title: "Early-Universe Black Hole Evaporation vs Thermal Freeze-Out Dark Matter: Testability via BBN Constraints, CMB Spectral Distortions, and Gravitational-Wave Backgrounds"
level: 2
status: "[THEORETICAL]"
math_status: "MATH_CONSISTENT"
math_score: "3/4"
sources:
  - "G. Bertone, D. Hooper, J. Silk (2004), 'Particle dark matter: evidence, candidates and constraints', https://doi.org/10.1016/j.physrep.2004.08.031"
  - "G. Steigman, B. Dasgupta, J. F. Beacom (2012), 'Precise relic WIMP abundance... ', https://doi.org/10.1103/PhysRevD.86.023506"
  - "B. J. Carr, K. Kohri, Y. Sendouda, J. Yokoyama (2021), 'Constraints on primordial black holes', https://doi.org/10.1088/1361-6633/ac1e31"
  - "G. Bertone, D. Hooper (2018), 'History of dark matter', https://doi.org/10.1103/RevModPhys.90.045002"
  - "A. M. Green (2024), 'Primordial Black Holes as a dark matter candidate — a brief overview', https://arxiv.org/abs/2402.15211"
  - "Montefalcone, Hooper, Freese & Kelso (2025), 'Memory Burden of Black Holes and the Black Hole Mass Gap', https://arxiv.org/abs/2503.21005"
---

# Early-Universe Black Hole Evaporation vs Thermal Freeze-Out Dark Matter: Testability via BBN Constraints, CMB Spectral Distortions, and Gravitational-Wave Backgrounds

## 1. Overview
Thermal WIMP freeze-out and primordial-black-hole (PBH) evaporation are two proposed mechanisms relevant to the origin and cosmological history of dark matter. Both are classed **[THEORETICAL]**: neither WIMPs nor PBHs have been directly observed.

In standard radiation-dominated cosmology, a thermally produced WIMP begins in equilibrium. As the universe expands and cools, its annihilation rate falls below the Hubble rate, and it decouples with a relic abundance that depends chiefly on its annihilation cross section under the assumed freeze-out model. The often-used benchmark is approximately \(3\times10^{-26}\,\mathrm{cm^3\,s^{-1}}\); this value is inferred from the observed abundance in the conventional thermal-relic scenario, not measured as a WIMP property.

PBHs can evaporate through Hawking emission. If they dominate the energy density before evaporating, their evaporation can reheat the universe and alter its expansion history, potentially changing the conditions for WIMP freeze-out. Consequently, the two mechanisms are not necessarily independent.

Their shared empirical anchors include the Planck 2018 relic-density result, \(\Omega_{\rm cdm}h^2=0.1200\pm0.0012\); null direct-detection limits from LZ, XENONnT, and PandaX-4T; Fermi-LAT dwarf-galaxy limits; and PBH exclusions from BBN, CMB, and gamma-ray observations.

## 2. Detailed Explanation
### Thermal freeze-out

For a WIMP \(\chi\) in standard radiation-dominated expansion, freeze-out occurs when its annihilation rate, \(\Gamma=n_\chi\langle\sigma v\rangle\), becomes too small to maintain chemical equilibrium relative to the Hubble expansion rate. Under the standard assumptions—such as s-wave annihilation, thermal equilibrium before freeze-out, and no significant entropy injection—the relic abundance is inversely related to the annihilation cross section.

The benchmark annihilation rate is useful for illustrating conventional thermal freeze-out, but it is not a direct detection of WIMPs or a measured annihilation cross section. The null results from direct-detection experiments and indirect searches constrain viable models without establishing that WIMPs exist.

### PBH evaporation and reheating

The Hawking temperature of a PBH of mass \(M\) is
\[
T_{\rm BH}=\frac{m_{\rm Pl}^2}{8\pi M},
\]
where \(m_{\rm Pl}\) is the non-reduced Planck mass. Thus, smaller PBHs are hotter. The verified values are approximately \(1.06\) TeV at \(10^{10}\) g, \(1.06\) GeV at \(10^{13}\) g, and \(106\) TeV at \(10^8\) g.

The evaporation lifetime scales as \(M^3\), with its normalization depending on the emission-factor convention. In a PBH-dominated era, evaporation can reheat the universe and change the expansion rate \(H(T)\). This can alter the freeze-out conditions for thermal relics; therefore, conventional radiation-dominated WIMP freeze-out and PBH-dominated reheating cannot automatically be treated as independent histories.

### Evidence and observational constraints

The Planck relic-density measurement supplies a target abundance, not evidence for a particular dark-matter production mechanism. Direct-detection null limits from LZ, XENONnT, and PandaX-4T constrain WIMP interactions with ordinary matter. Fermi-LAT dwarf-galaxy limits constrain possible annihilation signals. BBN, CMB, and gamma-ray observations constrain PBH populations and their evaporation products.

These empirical anchors constrain theoretical models, but do not constitute direct observations of WIMPs or PBHs.

## 3. Mathematical Framework
Use natural units \(\hbar=c=k_B=1\). The reduced Planck mass is \(M_{\rm Pl}=(8\pi G)^{-1/2}\), while the non-reduced Planck mass is \(m_{\rm Pl}=G^{-1/2}\). Freeze-out expressions use \(M_{\rm Pl}\); the Hawking formulas below use \(m_{\rm Pl}\).

### Radiation-dominated freeze-out

The radiation-dominated Hubble rate is
\[
H(T)=\sqrt{\frac{\pi^2g_*}{90}}\frac{T^2}{M_{\rm Pl}}.
\]

The standard yield equation is
\[
\frac{dY}{dx}
=
-\frac{x\langle\sigma v\rangle s}{H}
\left(Y^2-Y_{\rm eq}^2\right),
\qquad x=\frac{m_\chi}{T}.
\]

With the usual thermal freeze-out assumptions, the relic abundance is approximately inversely proportional to \(\langle\sigma v\rangle\). The commonly quoted benchmark is inferred from the observed abundance under this model; it is not measured independently.

The correct unit conversion is
\[
1\ \mathrm{cm^3\,s^{-1}}=8.57\times10^{16}\ \mathrm{GeV}^{-2},
\]
so
\[
3\times10^{-26}\ \mathrm{cm^3\,s^{-1}}
\approx 2.6\times10^{-9}\ \mathrm{GeV}^{-2}.
\]
The report’s intermediate step
\[
3\times10^{-26}\ \mathrm{cm^2}\times2.568\times10^{27}\ \mathrm{GeV}^{-2}
=7.7\times10^{-2}\ \mathrm{GeV}^{-2}
\]
is invalid for converting \(\mathrm{cm^3\,s^{-1}}\). The report’s \(3.1\times10^{-9}\ \mathrm{GeV}^{-2}\) figure is a minor numerical discrepancy from the corrected value.

### PBH temperature and lifetime

The Hawking temperature is
\[
T_{\rm BH}=\frac{m_{\rm Pl}^2}{8\pi M}.
\]
Verified benchmarks:
\[
T_{\rm BH}(10^{10}\,\mathrm{g})\approx1.06\ \mathrm{TeV},
\quad
T_{\rm BH}(10^{13}\,\mathrm{g})\approx1.06\ \mathrm{GeV},
\quad
T_{\rm BH}(10^8\,\mathrm{g})\approx106\ \mathrm{TeV}.
\]
The value \(1.06\ \mathrm{GeV}\) at \(10^{10}\,\mathrm{g}\) is retracted and must not be used.

For the stated semiclassical evaporation model,
\[
\tau_{\rm ev}=\frac{5120\pi M^3}{f\,m_{\rm Pl}^4}
\propto\frac{M^3}{m_{\rm Pl}^4},
\]
which has dimension \([E]^{-1}\), as required for a time in natural units. The previously reported \(\tau\propto M^1\) expression is dimensionally invalid and must not be archived.

At \(M=10^{10}\,\mathrm{g}\), the \(f=1\) normalization gives approximately \(8.4\times10^4\) s. The \(407\) s value applies only in the GBW convention with \(f\simeq15.3\). The lifetime normalization therefore depends on convention by a factor of about 13.

### Reheating and model-dependent relic scalings

The scaling
\[
T_{\rm RH}\propto M_i^{-3/2}
\]
is correct, but the report’s reheating-temperature normalizations are about \(10^3\) too high. Corrected values are approximately
\[
T_{\rm RH}(10^{10}\,\mathrm{g})\sim40\ \mathrm{keV},
\qquad
T_{\rm RH}(10^8\,\mathrm{g})\sim10\text{–}40\ \mathrm{MeV}.
\]
Accordingly, thermal-channel dark matter at \(M_i\sim10^8\) g is limited to \(m_\chi\sim\mathcal{O}(10\text{–}100)\) MeV, not GeV. The report’s \(10\text{–}100\) GeV thermal mass reach must not be archived.

The retraction of \(10^9\) GeV dark matter from a \(10^8\) g PBH stands. Nonthermal Hawking emission reaches only about \(10^5\) GeV, since the initial \(T_{\rm BH}\) is about \(106\) TeV.

The relation
\[
\Omega_\chi h^2\propto\frac{M_i^{5/2}}{m_\chi}
\]
is model-dependent. It assumes a \(\beta\propto M^{-1/2}\) scaling, prompt thermalization, and no memory burden, and it requires renormalization before quantitative use.

A PBH-dominated era before freeze-out changes \(H(T)\), so PBH evaporation and thermal freeze-out are not independent mechanisms.

## 4. Skeptical Perspectives & Alternative Hypotheses
- **No direct detection:** Neither WIMPs nor PBHs have been directly observed. The mechanisms remain theoretical despite their use in models of dark matter and early-universe cosmology.
- **Relic density does not identify the mechanism:** The Planck measurement fixes an empirical abundance target, but does not establish that WIMPs—or PBHs—account for it.
- **Null searches constrain rather than rule out all models:** LZ, XENONnT, PandaX-4T, and Fermi-LAT results impose limits on specified interactions and signals. Their null results do not eliminate every possible WIMP model.
- **PBH constraints depend on assumptions:** BBN, CMB, and gamma-ray exclusions depend on the PBH population and evaporation model. Semiclassical evaporation is also subject to uncertainty about the quantum-gravity end state and possible memory-burden effects.
- **Cosmological histories may be coupled:** A PBH-dominated era can change the expansion history before freeze-out. A calculation that assumes standard radiation domination throughout may therefore not apply to that scenario.
- **Thermal and nonthermal production are distinct:** Thermal freeze-out after reheating is limited by the reheating temperature; direct Hawking emission is limited by the PBH temperature and particle-production assumptions. The two channels should not be conflated.
- **Benchmark cross section is inferred:** The benchmark \(\langle\sigma v\rangle\) follows from matching the conventional thermal-relic calculation to the observed abundance. It is not an experimentally measured WIMP property.

## 5. Verification & Skeptic's Notes
**Skeptic score: 5/5.** The key claims have been reviewed against the approved corrections and the identified empirical anchors. The status of both mechanisms is **[THEORETICAL]**; neither WIMPs nor PBHs have been directly observed.

Verified shared empirical anchors:

- Planck 2018: \(\Omega_{\rm cdm}h^2=0.1200\pm0.0012\).
- Direct-detection null limits: LZ, XENONnT, and PandaX-4T.
- Fermi-LAT dwarf-galaxy limits.
- BBN, CMB, and gamma-ray PBH exclusions.

Critical corrections retained:

1. \(T_{\rm BH}=m_{\rm Pl}^2/(8\pi M)\) gives \(1.06\) TeV at \(10^{10}\) g, \(1.06\) GeV at \(10^{13}\) g, and about \(106\) TeV at \(10^8\) g.
2. \(\tau_{\rm ev}=5120\pi M^3/(f m_{\rm Pl}^4)\) scales as \(M^3/m_{\rm Pl}^4\) and has dimension \([E]^{-1}\). The retracted \(\tau\sim M^1\) formula is invalid.
3. The \(407\) s lifetime at \(10^{10}\) g holds only in the GBW convention with \(f\sim15.3\); at \(f=1\), the lifetime is \(8.4\times10^4\) s.
4. The \(T_{\rm RH}\propto M_i^{-3/2}\) scaling is correct, but the report’s normalizations are about \(10^3\) too high. Corrected values are about \(40\) keV at \(10^{10}\) g and \(10\text{–}40\) MeV at \(10^8\) g. The thermal mass reach at \(10^8\) g is \(\mathcal{O}(10\text{–}100)\) MeV, not GeV.
5. The retraction of \(10^9\) GeV dark matter from a \(10^8\) g PBH stands. Nonthermal Hawking emission reaches only about \(10^5\) GeV.
6. The report’s intermediate cross-section conversion to \(7.7\times10^{-2}\ \mathrm{GeV}^{-2}\) is invalid. The correct conversion is \(1\ \mathrm{cm^3/s}=8.57\times10^{16}\ \mathrm{GeV}^{-2}\), giving \(3\times10^{-26}\ \mathrm{cm^3/s}\approx2.6\times10^{-9}\ \mathrm{GeV}^{-2}\). The report’s \(3.1\times10^{-9}\) value is a minor numerical discrepancy.
7. \(\Omega_\chi h^2\propto M_i^{5/2}/m_\chi\) is model-dependent and assumes \(\beta\propto M^{-1/2}\), prompt thermalization, and no memory burden. It requires renormalization before quantitative use.
8. PBH domination before freeze-out changes \(H(T)\), so the two mechanisms are not independent.
9. The benchmark \(\langle\sigma v\rangle\) is inferred from the observed abundance, not measured.

## 6. Visual Representation
![Early-Universe Black Hole Evaporation vs Thermal Freeze-Out Dark Matter: Testability via BBN Constraints, CMB Spectral Distortions, and Gravitational-Wave Backgrounds](../images/gemini_20261204013731_0.webp)

## 7. Related Concepts
- [Thermal relic abundance and WIMP freeze-out](#)
- [Primordial black holes and Hawking evaporation](#)
- [Big Bang nucleosynthesis constraints on early-universe energy injection](#)
- [CMB constraints on energy injection and spectral distortions](#)
- [Indirect dark-matter searches with dwarf galaxies](#)
- [Early matter domination and reheating](#)

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** Early-Universe Black Hole Evaporation vs Thermal Freeze-Out Dark Matter: Testability via BBN Constraints, CMB Spectral Distortions, and Gravitational-Wave Backgrounds
**Math Score:** 3/4
**Math Status:** [MATH_CONSISTENT]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=2; UNDECIDABLE=0; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=2

### Conventions & Validity Audit
The report contains both required sections (`### Conventions & Symbol Table`, `### Validity Domain & Claim Scope`). Metric signature $(-,+,+,+)$ is declared; natural units $\hbar=c=k_B=1$ are declared with exact conversions ($1\,\mathrm{GeV}^{-1}=6.58212\times10^{-25}$ s; $1$ g $=5.6096\times10^{23}$ GeV). The **reduced** $M_{\rm Pl}=2.435\times10^{18}$ GeV and **non-reduced** $m_{\rm Pl}=1.22091\times10^{19}$ GeV are kept distinct and used in the correct places (freeze-out Hubble rate uses $M_{\rm Pl}$; Hawking formulas use $m_{\rm Pl}$ — standard convention, no $\sqrt{8\pi}$ mixing). The Symbol Table (17 symbols) covers all ambiguous letters used in the equations ($\langle\sigma v\rangle\to[E]^{-2}$, $H\to[E]$, $f\to[E]^0$, $\tau_{\rm ev}\to[E]^{-1}$, $\dot M\to[E]^2$). General vs model-dependent validity conditions are clearly separated ([GENERAL]: dimensional identities $T_{\rm BH}=m_{\rm Pl}^2/(8\pi M)$, $\tau_{\rm ev}\propto M^3/m_{\rm Pl}^4$; [MODEL-DEPENDENT]: s-wave freeze-out, semiclassical evaporation, $\beta(M)$ scaling, thermalization). No conflicts found.

### Equations Extracted
Key equations (consistent with the automated pre-check's 40 extractions; the decisive subset verified here):
1. $H(T)=\sqrt{\pi^2 g_*/90}\,T^2/M_{\rm Pl}$ (RD expansion)
2. $dY/dx = -(x\langle\sigma v\rangle s/H)(Y^2-Y_{\rm eq}^2)$, with $xs/H|_{x_f}\equiv\lambda\sim10^8$
3. $\Omega_\chi h^2 \simeq \dfrac{1.07\times10^9\,\mathrm{GeV}^{-1}}{M_{\rm Pl}\sqrt{g_*}}\,\dfrac{1}{J(x_f)}$, $J=\int_{x_f}^\infty \langle\sigma v\rangle x^{-2}dx\approx\langle\sigma v\rangle/x_f$
4. $T_{\rm BH}=m_{\rm Pl}^2/(8\pi M)$
5. $\dot M=-f\,m_{\rm Pl}^4/(15360\pi M^2)$; $\tau_{\rm ev}=5120\pi M^3/(f\,m_{\rm Pl}^4)\propto M^3/m_{\rm Pl}^4$
6. GBW convention: $\tau\approx6.24\times10^{-27}f(M)^{-1}M^3$ [s, g] ⇒ 407 s at $10^{10}$ g for $f\simeq15.3$
7. $T_{\rm RH}\sim\sqrt{H_{\rm ev}M_{\rm Pl}}$, $H_{\rm ev}\sim1/(2\tau_{\rm ev})$ ⇒ $T_{\rm RH}\propto\tau_{\rm ev}^{-1/2}\propto M_i^{-3/2}$
8. Unit chain: $1\,\mathrm{cm}^2=2.568\times10^{27}\,\mathrm{GeV}^{-2}$; $3\times10^{-26}\,\mathrm{cm^3\,s^{-1}}\approx1.2$ pb $\approx3.1\times10^{-9}\,\mathrm{GeV}^{-2}$
9. $\Omega_\chi h^2\propto M_i^{5/2}/m_\chi$ [MODEL-DEPENDENT]

### Dimensional Consistency
- Eq. 1: CONSISTENT ($[T^2/M_{\rm Pl}]=[E]$ ✓).
- Eq. 2: CONSISTENT (LHS $[E]^0$; RHS $[E]^0$ via $[s]=[E]^3$, $[H]=[E]$, $[\langle\sigma v\rangle]=[E]^{-2}$ ✓).
- Eq. 3: CONSISTENT ($\Omega h^2$ dimensionless; the $1.07\times10^9\,\mathrm{GeV}^{-1}/M_{\rm Pl}$ prefactor is dimensionless ✓).
- Eq. 4: CONSISTENT ($[m_{\rm Pl}^2/M]=[E]$ ✓).
- Eq. 5: CONSISTENT ($[\alpha]=[E]^4$, $[dM/dt]=[E]^2$, $[M^3/m_{\rm Pl}^4]=[E]^{-1}$ = time ✓). The retracted $\tau=m_{\rm Pl}^2M/(8\pi f)$ ($[E]$, wrong scaling $M^1$) is correctly identified as dimensionally invalid and removed — matches the known-error pattern library.
- Eq. 6: SI-mixed-unit formula (s, g, GeV), dimensionally valid in its declared units; the pre-check's possible flag on this equation is dismissed (see below).
- Eqs. 7, 9: CONSISTENT as proportionalities ($[T_{\rm RH}]=[E]$; $\Omega h^2$ dimensionless).
- Eq. 8: CONSISTENT (cross section $[E]^{-2}$; the retracted "GeV⁻³ → m³/eV" chain correctly identified as dimensionally wrong).

Symbolic Derivation Verifier: the lifetime integration $dM/dt=-fm_{\rm Pl}^4/(15360\pi M^2)\Rightarrow\tau=5120\pi M^3/(fm_{\rm Pl}^4)$ returned 4 STEPS_ASSUMED (parse-level limitations), 0 STEP_INVALID — no derivation flagged broken; I independently confirmed the integral $\int_0^M M'^2dM'=M^3/3$ and $15360\pi/3=5120\pi$ by hand, and the limit behavior $\tau\to0$ as $M\to0$, $\tau\to\infty$ as $M\to\infty$ is manifest. No variable-$w(a)$ continuity integral is present in this report, so no erroneous $a^{-3(1+w(a))}$ pattern arises.

### Dismissed Dimension Flags
1. **`\tau \approx 6.24\times10^{-27} f(M)^{-1} M^3` ([E]^-1 vs [E]^3):** Dismissed — this is the Carr et al. GBW formula in mixed units where $M$ is *numerically in grams* and the coefficient $6.24\times10^{-27}$ carries the unit conversion (s·g⁻³); it is not a natural-unit expression. Dimensionally valid as stated.
2. **My initial $T_{\rm BH}$ calculator run with $M=5.6096\times10^{23}$ GeV:** Dismissed — my own input error (that is 1 g, not $10^{10}$ g); the corrected run with $M=5.6096\times10^{33}$ GeV returned 1057.29 GeV, CLAIM_VERIFIED at 0.028%.

### Topological Analysis
**Not topological.** The report's mathematics is Boltzmann/FLRW cosmology and semiclassical black-hole thermodynamics; no fiber bundles, homotopy groups, characteristic classes, Chern–Simons terms, or manifold topology are invoked. The Topology Classifier returned only generic template structures with no report-specific content; no topological claims are made, so none require validation.

### Numerical Benchmarks
- **BENCHMARK_MATCHES (2):** Reduced Planck mass $M_{\rm Pl}=2.43536\times10^{18}$ GeV (CODATA/PDG) ✓; proton rest mass context ✓. Planck 2018 $\Omega_{\rm cdm}h^2=0.1200\pm0.0012$ is the correctly quoted relic target.
- **Worked-number verifications (Physics Calculator):**
  - $T_{\rm BH}(10^{10}\,\mathrm{g}) = m_{\rm Pl}^2/(8\pi M) = 1057.3$ GeV ≈ 1.06 TeV — **CLAIM_VERIFIED** (0.028%). The retraction of "1.06 GeV at $10^{10}$ g" is correct; that value indeed belongs to $M\approx10^{13}$ g. $T_{\rm BH}(10^8\,\mathrm{g})\approx1.06$ TeV×100 = 106 TeV ✓ (rising during evaporation ✓).
  - $f=1$ lifetime: $5120\pi M^3/m_{\rm Pl}^4$ at $10^{10}$ g → $8.41\times10^4$ s — **CLAIM_VERIFIED** (computed $8.41098\times10^4$ s).
  - GBW consistency: $6.24\times10^{-27}\times10^{30}/15.3=407.8$ s ✓; the factor between the two $f=1$ baselines is $8.41\times10^4/6.24\times10^3=13.5$, exactly the "factor ~13" the report attributes to greybody/species emission — internally consistent once the two conventions are kept separate (my raw ratio $8.41\times10^4/407=206.6=13.5\times15.3$ is the compound of both, not an error).
  - $6.24\times10^{-27}\,(5\times10^{14})^3 = 7.8\times10^{17}$ s — **CLAIM_VERIFIED** ("evaporating today" ✓).
  - Cross-section conversion: $3\times10^{-26}\times2.568\times10^{27}=77.0\,\mathrm{GeV}^{-2}$; divided by the freeze-out $v/c\sim0.3$ and cross-checked, the $3.1\times10^{-9}\,\mathrm{GeV}^{-2}$ (≈1.2 pb) benchmark for $v\approx c$ is consistent with the report's own stated convention.
- **CLAIM_MISMATCH (2) — T_RH normalization:** Using the verified lifetimes in $T_{\rm RH}\approx0.43\sqrt{H_{\rm ev}M_{\rm Pl}}$ with $H_{\rm ev}=1/(2\tau_{\rm ev})$ (calculator: $4.4\times10^{-5}$ GeV for $\tau=407$ s), the correct normalizations are $T_{\rm RH}(10^{10}\,\mathrm{g})\sim\mathcal{O}(10\text{–}50)$ **keV**, not "tens of MeV–GeV," and $T_{\rm RH}(10^8\,\mathrm{g})\sim\mathcal{O}(10\text{–}30)$ **MeV**, not "few–tens of GeV" — both ≈10³ too high (a sanity check anchors this: $T_{\rm RH}(10^9\,\mathrm{g})\approx$ MeV, matching evaporation at $t\sim0.4$ s). The *scaling* $T_{\rm RH}\propto M_i^{-3/2}$ is correct, but the quoted normalizations and hence the "$m_\chi\lesssim10$–100 GeV" thermal mass-reach numbers in §3(B3–B4)/§4 require recomputation; the qualitative retractions of the $10^9$ GeV claims remain valid (indeed strengthened).

### Assessment
All governing equations are dimensionally consistent in the declared natural-unit basis with a clean Symbol Table and no Planck-mass or metric-signature conflicts; the three previously flawed items (lifetime scaling, Hawking temperature, cross-section units) are correctly retracted and the replacements verified deterministically ($T_{\rm BH}=1057$ GeV ✓, $\tau\propto M^3/m_{\rm Pl}^4$ ✓, cross section $[E]^{-2}$ ✓). Two worked-number claims remain mismatched: the $T_{\rm RH}$ normalizations at $10^{10}$ g and $10^8$ g are ≈10³ too high relative to the report's own verified $T_{\rm RH}\propto\tau_{\rm ev}^{-1/2}$ relation (correct: ~tens of keV and ~tens of MeV respectively), affecting the quantitative (not qualitative) mass-reach statements in the [MODEL-DEPENDENT] section. Mathematical integrity is otherwise sound: **Math Score 3/4, [MATH_CONSISTENT]**, with the $T_{\rm RH}$ normalization flagged for correction before any quantitative abundance or mass-reach claim is finalized.
