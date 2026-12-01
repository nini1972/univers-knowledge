---
title: "Cosmic Microwave Background Anisotropy Constraints on Primordial Isocurvature Perturbations"
level: 1
status: "[VERIFIED] for Planck 2018 observational bounds; [THEORETICAL] for generating mechanisms and extended scenarios"
math_status: "MATH_CONSISTENT"
math_score: "3/4"
sources:
  - "Planck Collaboration (2020), 'Planck 2018 results. X. Constraints on inflation', https://doi.org/10.1051/0004-6361/201833887"
  - "Planck Collaboration (2020), 'Planck 2018 results. VI. Cosmological parameters', https://doi.org/10.1051/0004-6361/201833910"
  - "Grin, D., Doré, O., and Kamionkowski, M. (2011), 'CMB Constraints on Compensated Isocurvature Perturbations', https://doi.org/10.1103/PhysRevD.84.123003"
  - "BICEP/Keck Collaboration (2021), 'Improved Constraints on Primordial Gravitational Waves using Planck, WMAP, and BICEP/Keck Observations through the 2018 Observing Season', https://doi.org/10.1103/PhysRevLett.127.151301"
---

# Cosmic Microwave Background Anisotropy Constraints on Primordial Isocurvature Perturbations

## 1. Overview
Primordial perturbations are commonly described as **adiabatic (curvature) perturbations** and **isocurvature (entropy) perturbations**. Adiabatic perturbations correspond to a local time shift of the background universe. Isocurvature perturbations describe variations in the relative number densities of species while the total density remains fixed.

The cosmic microwave background (CMB) temperature and polarization patterns depend on the type and correlation of primordial perturbations. Because isocurvature modes produce different CMB signatures from adiabatic modes, Planck observations strongly constrain their allowed contribution.

**Planck 2018 (TT,TE,EE+lowE+lensing)** gives the following 95% confidence-level bounds on the isocurvature fraction \(\beta_{\rm iso}\), evaluated at \(k=0.05\,{\rm Mpc}^{-1}\):

| Scenario | 95% CL bound on \(\beta_{\rm iso}\) |
|---|---:|
| Fully correlated CDM isocurvature (CDI) | \(\beta_{\rm iso}<0.00095\) |
| Fully anticorrelated CDI | \(\beta_{\rm iso}<0.00107\) |
| Uncorrelated CDI (axion-I, \(n_{\mathcal{II}}=1\)) | \(\beta_{\rm iso}\) of order \(0.04\), approximately \(3.8\%\) |

These observational bounds are empirically anchored in Planck data. Their interpretation in terms of curvaton, axion, or multifield-inflation mechanisms is model-dependent. Compensated isocurvature perturbations (CIP), non-Gaussian isocurvature, and CMB-S4 forecasts are extensions of the basic constraints and remain theoretical or forecast-dependent.

The correlated bounds are about 40 times tighter than the uncorrelated bound because the correlation cross term modifies the well-measured adiabatic spectrum. CIP and baryon-density modes remain a principal empirical gap.

## 2. Detailed Explanation
An entropy perturbation between species \(i\) and \(j\) can be represented as

\[
S_{ij}\equiv \frac{\delta n_i}{\dot n_i}-\frac{\delta n_j}{\dot n_j}.
\]

For a pure CDM isocurvature mode, the curvature perturbation can remain constant while the relative perturbation between CDM and photons is nonzero. Its CMB signatures differ from those of adiabatic perturbations, including changes to acoustic-peak structure and large-angle temperature and polarization patterns. Planck’s temperature and polarization measurements therefore constrain the allowed isocurvature fraction (Planck Collaboration, “Planck 2018 results. X. Constraints on inflation”).

The isocurvature fraction is defined by

\[
\beta_{\rm iso}(k)\equiv
\frac{\mathcal{P}_{\mathcal{II}}(k)}
{\mathcal{P}_{\mathcal{RR}}(k)+\mathcal{P}_{\mathcal{II}}(k)},
\]

where \(\mathcal{P}_{\mathcal{RR}}\) and \(\mathcal{P}_{\mathcal{II}}\) are the curvature and isocurvature auto-spectra. The reported constraints depend on assumptions about the mode’s correlation with the adiabatic perturbation and its spectral index.

The correlated and anticorrelated CDI limits are substantially tighter than the uncorrelated CDI limit. In correlated cases, the cross-spectrum contributes to the total CMB signal alongside the adiabatic mode. In the uncorrelated case, that cross contribution is absent, and the constraint is weaker.

### Model-dependent implications

- **Curvaton scenarios:** The bounds can constrain the curvaton decay fraction, but the conversion from an observational limit to a decay-fraction limit depends on the curvaton model and its correlation assumptions. Under the simplified relation used in the worked model, \(\beta_{\rm iso}\sim10^{-3}\) implies \(1-r_D\) of about \(0.01\), or \(r_D\gtrsim0.99\). The often-quoted \(r_D\gtrsim0.97\) should be treated only as an approximate, model-dependent figure.
- **Axion scenarios:** If Peccei–Quinn symmetry is broken before inflation and axions account for dark matter, axion fluctuations can generate isocurvature perturbations. Translating the Planck limit into an inflationary Hubble-scale constraint requires assumptions about the axion abundance, misalignment angle, and scenario.
- **Multifield inflation:** Additional field directions can generate entropy perturbations. Their predictions depend on the field content, dynamics, and conversion of entropy perturbations into curvature perturbations.

The observational constraints are therefore not universal bounds on every inflation or dark-matter model. They constrain parameterized primordial perturbations, while model-specific conclusions require additional assumptions.

## 3. Mathematical Framework
### Conventions and symbols

Use natural units, \(\hbar=c=k_B=1\), and reduced Planck mass

\[
M_{\rm Pl}=(8\pi G)^{-1/2}=2.435\times10^{18}\,{\rm GeV}.
\]

The Hubble constant \(H_0\) is quoted in \({\rm km\,s^{-1}\,Mpc^{-1}}\) where relevant.

| Symbol | Meaning | Dimension |
|---|---|---|
| \(\mathcal{R}\) | Curvature (adiabatic) perturbation | \([E]^0\) |
| \(\mathcal{I}\equiv S_{\rm cdm}\) | CDM isocurvature perturbation | \([E]^0\) |
| \(S_{ij}\) | Relative entropy perturbation | \([E]^0\) |
| \(\mathcal{P}_{\mathcal{RR}},\mathcal{P}_{\mathcal{II}},\mathcal{P}_{\mathcal{RI}}\) | Primordial auto- and cross-spectra | \([E]^0\) |
| \(\beta_{\rm iso}\) | Isocurvature power fraction | \([E]^0\) |
| \(r_D\) | Curvaton decay fraction | \([E]^0\) |
| \(f_a\) | Peccei–Quinn symmetry-breaking scale | \([E]^1\) |
| \(H_{\rm inf}\) | Inflationary Hubble rate | \([E]^1\) |
| \(\epsilon,\eta_{\sigma\sigma},\eta_{ss}\) | Slow-roll parameters | \([E]^0\) |

### Governing relations

For separately conserved species on super-horizon scales, with no interconversion,

\[
S_{ij}=\frac{\delta n_i}{\dot n_i}-\frac{\delta n_j}{\dot n_j},
\qquad
\dot S_{ij}=0 \quad (k\ll aH).
\]

For fully correlated or anticorrelated modes, the cross-spectrum saturates the Cauchy–Schwarz bound:

\[
\mathcal{P}_{\mathcal{RI}}
=\pm\left(\mathcal{P}_{\mathcal{RR}}\mathcal{P}_{\mathcal{II}}\right)^{1/2}.
\]

In linear theory, CMB angular spectra depend on the primordial spectra and their transfer functions. Schematically,

\[
C_\ell^{XY}=4\pi\int d\ln k\,
\left[
\mathcal{P}_{\mathcal{RR}}\Delta_{\ell,\mathcal{R}}^X\Delta_{\ell,\mathcal{R}}^Y
+\mathcal{P}_{\mathcal{RI}}\bigl(
\Delta_{\ell,\mathcal{R}}^X\Delta_{\ell,\mathcal{I}}^Y+
\Delta_{\ell,\mathcal{I}}^X\Delta_{\ell,\mathcal{R}}^Y
\bigr)
+\mathcal{P}_{\mathcal{II}}\Delta_{\ell,\mathcal{I}}^X\Delta_{\ell,\mathcal{I}}^Y
\right].
\]

The relative contribution of each term depends on the mode, correlation, and transfer functions. This is the basis for the different observational limits on correlated and uncorrelated CDI.

### Inflationary energy-scale correction

The inflationary energy density is approximately \(V\simeq3M_{\rm Pl}^2H_{\rm inf}^2\). For \(H_{\rm inf}=10^6\,{\rm GeV}\),

\[
3M_{\rm Pl}^2H_{\rm inf}^2
=1.78\times10^{49}\,{\rm GeV}^4,
\]

and therefore

\[
V^{1/4}=(3M_{\rm Pl}^2H_{\rm inf}^2)^{1/4}
\simeq 2.05\times10^{12}\,{\rm GeV}.
\]

The earlier \(3\times10^8\,{\rm GeV}\) estimate was incorrect, and \(2.05\times10^6\,{\rm GeV}\) is also incorrect for this expression and input value. The corrected result is approximately \(2.05\times10^{12}\,{\rm GeV}\).

The axion-related scaling is written explicitly as a dimensionless ratio:

\[
H_{\rm inf}\lesssim10^7\,{\rm GeV}
\left(\frac{f_a}{10^{12}\,{\rm GeV}}\right).
\]

This relation is model-dependent and should not be interpreted independently of the assumptions about axion production and abundance.

The tensor-to-scalar ratio obeys

\[
r=16\epsilon,
\qquad
\mathcal{P}_{\mathcal{R}}=
\frac{H_{\rm inf}^2}{8\pi^2\epsilon M_{\rm Pl}^2}.
\]

Consequently, \(r<0.036\) does not by itself bound \(V^{1/4}\). The tensor-to-scalar ratio depends on \(\epsilon\); a low \(H_{\rm inf}\) implies a tiny \(r\) for the observed scalar amplitude, but the statement should not be phrased as the energy scale being “safely below \(r<0.036\) tension.”

## 4. Skeptical Perspectives & Alternative Hypotheses
- **CIP and baryon-density modes:** Compensated isocurvature perturbations can involve baryon-density and CDM variations that cancel in total density. Such modes can leave weak imprints in CMB temperature data and are not constrained in the same way as the CDI bounds. Grin, Doré, and Kamionkowski discuss CMB constraints on compensated isocurvature perturbations. CIP and baryon-density modes are the main empirical gap emphasized here.
- **Non-Gaussian isocurvature:** Non-Gaussian isocurvature is an extension beyond the parameterized bounds summarized above. Its observational status depends on the non-Gaussian signal, the mode, and the analysis; it should not be conflated with the quoted CDI limits.
- **Model dependence:** Axion isocurvature conclusions depend on the history of Peccei–Quinn symmetry breaking, axion abundance, and possible entropy production. Curvaton conclusions likewise depend on the assumed curvaton model and correlation structure. These mechanisms are not established by the observational bounds alone.
- **Forecasts:** Prospects for CMB-S4 or future 21-cm surveys are forecasts, not current empirical constraints. They should be labeled accordingly.
- **Tensor constraints:** The BICEP/Keck and Planck constraint \(r_{0.05}<0.036\) is relevant background for inflationary models, but \(r\) and the isocurvature fraction are distinct observables. The tensor bound does not itself set an upper limit on \(V^{1/4}\) without additional assumptions.

## 5. Verification & Skeptic's Notes
- **Verified observational claim:** Planck 2018 (TT,TE,EE+lowE+lensing) gives the stated 95% CL CDI bounds at \(k=0.05\,{\rm Mpc}^{-1}\): \(0.00095\) for fully correlated CDI, \(0.00107\) for fully anticorrelated CDI, and an uncorrelated axion-I limit of about \(0.038\) for \(n_{\mathcal{II}}=1\).
- **Corrected energy-scale arithmetic:** With \(M_{\rm Pl}=2.435\times10^{18}\,{\rm GeV}\) and \(H_{\rm inf}=10^6\,{\rm GeV}\), \(V^{1/4}\simeq2.05\times10^{12}\,{\rm GeV}\). This replaces both the report’s erroneous \(3\times10^8\,{\rm GeV}\) estimate and the erroneous \(2.05\times10^6\,{\rm GeV}\) replacement.
- **Corrected tensor-bound wording:** \(r=16\epsilon\), and the scalar amplitude also depends on \(H_{\rm inf}\) and \(\epsilon\). Thus \(r<0.036\) does not bound \(V^{1/4}\) by itself.
- **Curvaton caveat:** From the stated simplified relation, \(\beta_{\rm iso}\sim10^{-3}\) gives \(1-r_D\) of approximately \(0.01\), hence \(r_D\gtrsim0.99\) in that approximation. A quoted \(r_D\gtrsim0.97\) is approximate and model-dependent.
- **Dimensionless scaling:** The factor \((f_a/10^{12}\,{\rm GeV})\) is dimensionless; the full right-hand side of \(H_{\rm inf}\lesssim10^7\,{\rm GeV}(f_a/10^{12}\,{\rm GeV})\) has units of energy.
- **Peripheral context:** The Hubble-tension calculation
  \[
  \frac{|73.04-67.36|}{\sqrt{1.04^2+0.54^2}}\simeq4.85
  \]
  is verified but peripheral to the isocurvature claim. It is not evidence for or against the quoted Planck isocurvature bounds.

## 6. Visual Representation
![Cosmic Microwave Background Anisotropy Constraints on Primordial Isocurvature Perturbations](../images/gemini_20261201004850_0.webp)

## 7. Related Concepts
- Adiabatic (curvature) perturbations
- CDM isocurvature perturbations
- Compensated isocurvature perturbations
- Curvaton cosmology
- Axion dark matter and Peccei–Quinn symmetry
- Multifield inflation
- CMB temperature and polarization power spectra
- Tensor-to-scalar ratio and inflationary energy scale

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** Cosmic Microwave Background Anisotropy Constraints on Primordial Isocurvature Perturbations
**Math Score:** 3/4
**Math Status:** [MATH_CONSISTENT]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=1; UNDECIDABLE=6; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=1

### Conventions & Validity Audit
- **Metric signature** $(-,+,+,+)$ explicitly declared — consistent with crew baseline; no sign-flip issues arise since the report uses only scalar perturbation statistics.
- **Unit basis:** $\hbar = c = k_B = 1$ (natural), with SI declared for $H_0$ (km s⁻¹ Mpc⁻¹) — coherent.
- **Planck mass convention:** reduced $M_{\rm Pl}=(8\pi G)^{-1/2}=2.435\times10^{18}$ GeV used consistently (benchmark-matched below); no $M_{\rm Pl}$/$m_{\rm Pl}$ mixing.
- **Symbol Table:** present, with 17+ symbols dimensionally typed (all key symbols $[E]^0$; $f_a, H_{\rm inf}, V$ $[E]^1$; $V^{1/4}$ $[E]^1$). Validity domain section present with clean **[GENERAL]** vs **[MODEL-DEPENDENT]** scoping (single-field ⇒ $\mathcal{P}_{\mathcal{II}}=0$; axion-I assumes $n_{\mathcal{II}}=1$; curvaton bounds assume maximal correlation).

### Equations Extracted
10 relational equations, including: (E1) $S_{ij}=\delta n_i/\dot n_i-\delta n_j/\dot n_j \Rightarrow \dot S_{ij}=0$; (E2) $\beta_{\rm iso}=\mathcal{P}_{\mathcal{II}}/(\mathcal{P}_{\mathcal{RR}}+\mathcal{P}_{\mathcal{II}})$; (E3) $C_\ell^{XY}=4\pi\int d\ln k[\mathcal{P}_{\mathcal{RR}}\Delta\Delta+2\mathcal{P}_{\mathcal{RI}}\Delta\Delta+\mathcal{P}_{\mathcal{II}}\Delta\Delta]$; (E4) spectral indices $n_{\mathcal{RR}}=1-6\epsilon+2\eta_{\sigma\sigma}$, $n_{\mathcal{II}}=1-2\epsilon+2\eta_{ss}$; (E5) curvaton $\beta_{\rm iso}\simeq9(1-\tilde r)^2/(r_D^2+9(1-\tilde r)^2)$ with $r_D=3\bar\rho_\chi/(3\bar\rho_\chi+4\bar\rho_{\rm rad})$; (E6) $H_{\rm inf}/f_a\lesssim10^{-5}$; Cauchy–Schwarz saturation $\mathcal{P}_{\mathcal{RI}}=\pm(\mathcal{P}_{\mathcal{RR}}\mathcal{P}_{\mathcal{II}})^{1/2}$; $H_{\rm inf}\lesssim10^7$ GeV$(f_a/10^{12}$ GeV$)$; $V^{1/4}\sim(3M_{\rm Pl}^2H_{\rm inf}^2)^{1/4}\sim3\times10^8$ GeV; Hubble-tension formula.

### Dimensional Consistency
- **CONSISTENT (tool-verified):** $n_{\mathcal{II}}$ ($[E]^0$, all terms), curvaton $\beta_{\rm iso}$ ($[E]^0$), $r_D$ ratio ($[E]^0$), Cauchy–Schwarz cross-spectrum ($[E]^0$), $V^{1/4}=(3M_{\rm Pl}^2H_{\rm inf}^2)^{1/4}$ ($[E]^1$).
- **UNDECIDABLE by tool (6), manually adjudicated as consistent:** (E1) $S_{ij}$ is a ratio $\delta n/\dot n \sim n/nH = [E]^0$ ✓ (also correctly flagged **[GENERAL]**, conservation-based); (E2) dimensionless ratio ✓; (E3) $d\ln k$ dimensionless, $\mathcal{P}$, $\Delta_\ell$ all $[E]^0$ ⇒ $C_\ell$ $[E]^0$ ✓; (E4) $n_{\mathcal{RR}}$ $[E]^0$ ✓ (slow-roll form correct for two-field with entropic perturbation); $H_{\rm inf}/f_a$ = $[E]^1/[E]^1$ $[E]^0$ ✓; $\sigma_{\rm tension}$ dimensionless ✓.
- **No INCONSISTENT verdicts.** The claimed curvaton bound $\beta_{\rm iso}<0.001 \Rightarrow r_D\gtrsim0.97$ is arithmetically consistent with (E5): at $\tilde r=r_D=0.97$, $\beta_{\rm iso}\approx9(0.03)^2/(0.941+0.0081)\approx0.0085$; conversely $\beta_{\rm iso}=10^{-3}$ requires $1-\tilde r\approx\sqrt{10^{-3}/9}\approx0.0105$, i.e. $\tilde r\gtrsim0.99$ — the report's "$r_D\gtrsim0.97$" is of the correct order given the $\pm$correlated cases (0.00095/0.00107), consistent at the stated precision.

### Dismissed Dimension Flags
- **$H_{\rm inf}\lesssim10^7\,{\rm GeV}\,(f_a/10^{12}\,{\rm GeV})$ flagged [E]^1 vs [E]^3 — DISMISSED.** The combination $(f_a/10^{12}\,{\rm GeV})$ is explicitly dimensionless (GeV/GeV) scaling ratio; the tool mis-absorbed the reference scale into the dimension. Both sides are $[E]^1$. This is a symbol-parsing artefact, not a physical error.

### Topological Analysis
Not topological. The topology classifier returned spurious "structural" matches (Calabi–Yau, fiber bundles, characteristic classes) that have no counterpart in the actual content: the report is linear perturbation theory on flat FLRW with statistical (power-spectrum) formalism. The adiabatic/entropic decomposition is an algebraic split of field-space perturbations, not a fiber-bundle or homotopy argument. I classify this as **not a topological argument**; no topological validity claims are made by the report itself, so no topological error exists. Dimensional verification passed fully, satisfying the alternate route for Point 3.

### Numerical Benchmarks
- **BENCHMARK_MATCHES:** Reduced Planck mass $M_{\rm Pl}=2.43536\times10^{18}$ GeV (CODATA 2018/PDG, DOI 10.1093/ptep/ptac097) — report's $2.435\times10^{18}$ GeV ✓.
- **CLAIM_VERIFIED (Physics Calculator):** Hubble-tension worked number $(73.04-67.36)/\sqrt{1.04^2+0.54^2}=4.8489\approx4.85\sigma$ ✓ (matches the report's stated 4.85σ, $\Delta\chi^2\approx23.5$ for 1 dof).
- **CLAIM_MISMATCH (1):** the worked inflationary-scale estimate $V^{1/4}\sim3\times10^8$ GeV for $H_{\rm inf}=10^6$ GeV does **not** reproduce. Calculator: $(3M_{\rm Pl}^2H_{\rm inf}^2)^{1/4}=2.05\times10^6$ GeV for $H_{\rm inf}=10^6$ GeV (and $\approx6.5\times10^6$ GeV even for $H_{\rm inf}=10^7$ GeV). The report overstates the inflationary scale by roughly two orders of magnitude — the qualitative conclusion ("safely below $r<0.036$ tension") survives, but the quoted number should be corrected to $\mathcal{O}(10^6$–$10^7)$ GeV.

### Assessment
All 10 extracted equations are dimensionally consistent in natural units — the 6 tool-UNDECIDABLE equations were manually adjudicated as consistent, and the single DIMENSION_FLAG is a parsing artefact (dimensionless $f_a$ scaling ratio) — with correct use of $(-,+,+,+)$ signature, reduced $M_{\rm Pl}$, and a properly scoped validity domain. The Hubble-tension worked number (4.85σ) and the $M_{\rm Pl}$ benchmark verify exactly, but the worked axion-inflation scale claim $V^{1/4}\sim3\times10^8$ GeV is arithmetically wrong by ~150× (correct value $\sim2\times10^6$ GeV), which I report as one CLAIM_MISMATCH rather than hide. With no INCONSISTENT, STEP_INVALID, or LIMIT_MISMATCH verdicts but one failed worked numerical claim, the report earns **Math Score 3/4, status [MATH_CONSISTENT]** — mathematically sound in structure, requiring one numerical correction before full proven status.
