---
title: "Cosmic String Wake Structure Seeding vs Primordial Magnetic Field Seeding in Explaining 21-cm Cosmic Dawn Absorption and Early Galaxy Formation"
level: 2
status: "[THEORETICAL]"
math_status: "MATH_CONSISTENT"
math_score: "3/4"
sources:
  - "Hernandez, Wang, Brandenberger & Fong (2011), 'Angular 21 cm Power Spectrum of a Scaling Distribution of Cosmic String Wakes', https://arxiv.org/abs/1104.3337"
  - "Hernandez & Brandenberger (2012), 'The 21 cm Signature of Shock Heated and Diffuse Cosmic String Wakes', https://arxiv.org/abs/1203.2307"
  - "Maibach, Brandenberger, Crichton & Refregier (2021), 'Extracting the Signal of Cosmic String Wakes from 21-cm Observations', https://arxiv.org/abs/2107.07289"
  - "Hernández (2021), 'The Global 21 cm Signal of a Network of Cosmic String Wakes', https://arxiv.org/abs/2108.08220"
  - "Lizarraga et al. (2016), 'New CMB constraints for Abelian Higgs cosmic strings', https://arxiv.org/abs/1609.03386"
  - "Aghanim et al. (2020), 'Planck 2018 results. VI. Cosmological parameters', https://doi.org/10.1051/0004-6361/201833910"
  - "Riess et al. (2022), 'A Comprehensive Measurement of the Local Value of the Hubble Constant with 1 km s−1 Mpc−1 Uncertainty from the Hubble Space Telescope and the SH0ES Team', https://doi.org/10.3847/2041-8213/ac5c5b"
  - "Agazie et al. (2023), 'The NANOGrav 15-year Data Set: Evidence for a Gravitational-Wave Background', https://arxiv.org/abs/2306.16213"
  - "Ade et al. (2021), 'Improved Constraints on Primordial Gravitational Waves using Planck, WMAP, and BICEP/Keck Observations through the 2018 Observing Season', https://arxiv.org/abs/2110.00483"
---

# Cosmic String Wake Structure Seeding vs Primordial Magnetic Field Seeding in Explaining 21-cm Cosmic Dawn Absorption and Early Galaxy Formation

## 1. Overview
This document compares two theoretical mechanisms that could influence structure and the 21-cm signal during cosmic dawn: wake formation by Nambu–Goto or Abelian–Higgs cosmic strings, and seeding by primordial magnetic fields (PMFs). Both remain undetected. Observational constraints on both are upper bounds, not detections, and neither hypothesis has consensus as an explanation of cosmic-dawn absorption or early galaxy formation.

A moving cosmic string can gravitationally perturb matter and create a sheet-like wake. A PMF can affect baryons through magnetic stresses and heating. These mechanisms have different predicted signatures and constraints. In particular, PMF heating shallows the 21-cm absorption trough: PMFs can therefore constrain an EDGES-like absorption signal, but cannot explain a deeper absorption signal.

The comparison is classified **[THEORETICAL]**. The debate’s skeptic score is **5/5**. The mathematical assessment is **[MATH_CONSISTENT]**, score **3/4**, with **INCONSISTENT=0, STEP_INVALID=0, and LIMIT_MISMATCH=0**. Four CLAIM_MISMATCHes flagged in an earlier verification pass were corrected in the debate synthesis. The corrected values and conventions in this document are authoritative; historical source-report values that conflict with them are not carried forward as current results.

## 2. Detailed Explanation
### 2.1 Cosmic-string wakes

A cosmic string is a one-dimensional topological defect that can form when a symmetry breaks, \(G\to H\), with nontrivial \(\pi_1(G/H)\). A moving string produces a gravitational velocity perturbation in surrounding matter. In a scaling network, those perturbations can form plane-parallel overdensities called wakes. Their geometry and possible 21-cm signatures distinguish them in principle from Gaussian density perturbations.

For a string moving through matter, the wake kick scales approximately as \(4\pi G\mu\), with additional velocity and Lorentz-factor dependence. At \(G\mu=10^{-7}\),
\[
4\pi G\mu=1.26\times10^{-6}.
\]
Wake evolution, shock heating, and signal strength depend on the string network and thermal history; they are not observational detections.

A modern CMB constraint gives \(G\mu<2\times10^{-7}\) for Abelian–Higgs strings under the stated assumptions of flat \(\Lambda\)CDM and no primordial tensor contribution. It is an upper bound, not evidence for strings.

### 2.2 Primordial magnetic fields

PMFs can affect baryon density perturbations and thermal evolution through magnetic stresses and heating. Their influence on the global 21-cm absorption signal has an important direction: PMF heating raises the gas temperature and makes absorption shallower. Consequently, PMFs can be bounded using EDGES-like absorption, conditional on that signal being real, but they do not provide a mechanism for making the absorption deeper.

Representative bounds are \(B_{1\mathrm{Mpc}}<1.3\) nG for a scale-invariant spectrum and \(<4.7\) nG for a causal spectrum from Planck. EDGES-based constraints of \(B_0<0.1\)–\(0.4\) nG are conditional on EDGES being real. These remain constraints on an undetected field.

In inflationary magnetogenesis, the coupling function \(f(\tau)\) modifies the electromagnetic-field evolution. The canonical mode \(v_k=fA_k\) obeys
\[
v_k''+\left(k^2-\frac{f''}{f}\right)v_k=0.
\]
On super-horizon scales, \((f^2A_k')'=0\), so \(A_k'=C/f^2\). For \(f^2\propto(-\tau)^{-n}\), the dynamical branch scales as \(A_k\propto(-\tau)^{n+1}\), not as \(f^2\). Strong coupling, backreaction, and Schwinger production—the Demozzi–Mukhanov–Rubinstein triad—remain central obstructions.

### 2.3 Cosmic-dawn absorption and observational status

Use the standard brightness-temperature prefactor
\[
T_{21}\simeq 27\,\mathrm{mK}\;x_{\mathrm{HI}}
\left(\frac{1+z}{10}\right)^{1/2}
\left(1-\frac{T_{\mathrm{CMB}}}{T_s}\right).
\]
At \(z=17\), taking \(z_{\mathrm{dec}}\simeq150\) gives \(T_{\mathrm{gas}}\simeq5.85\) K and \(T_{\mathrm{CMB}}\simeq49.06\) K. Thus
\[
\frac{T_{\mathrm{gas}}-T_{\mathrm{CMB}}}{T_{\mathrm{gas}}}\simeq-7.39.
\]
At mean density, this corresponds to an adiabatic-floor absorption of roughly \(255\)–\(270\) mK; at \(1+\delta_b=2\), it is roughly \(535\)–\(540\) mK. The purported \(-72\) mK and \(-150\) mK saturation limits are withdrawn: as \(T_s\to0^+\), \(1-T_{\mathrm{CMB}}/T_s\to-\infty\), not \(-1\).

The EDGES value near \(-500\) mK is about \(2.5\sigma\) beyond the mean-density adiabatic floor, while SARAS 3 rejects the EDGES result at 95% confidence. The signal is disputed. Neither cosmic strings nor PMFs have been detected through it.

## 3. Mathematical Framework
### 3.1 Conventions and corrected benchmarks

Use natural units \(\hbar=c=k_B=1\), with SI or observational units restored where appropriate. The reduced and unreduced Planck masses are
\[
M_{\mathrm{Pl}}=2.435\times10^{18}\,\mathrm{GeV},\qquad
m_{\mathrm{Pl}}=\sqrt{8\pi}\,M_{\mathrm{Pl}}=1.221\times10^{19}\,\mathrm{GeV}.
\]
The convention adopted here is
\[
G\mu=\frac{\mu}{m_{\mathrm{Pl}}^2}
=\frac{\mu}{8\pi M_{\mathrm{Pl}}^2},
\qquad
\mu=2\pi\eta^2\ln\!\left(\frac{M_{\mathrm{Pl}}}{\eta}\right).
\]
This explicitly uses the directive’s \(\ln(M_{\mathrm{Pl}}/\eta)\) cutoff convention. The two earlier source reports used different logarithmic cutoffs; values from those conventions must not be mixed.

With this convention, \(G\mu=8.10\times10^{-5}\) at \(\eta=2\times10^{16}\) GeV and \(1.20\times10^{-6}\) at \(\eta=2\times10^{15}\) GeV. Reaching \(G\mu\sim10^{-7}\) requires \(\eta\sim5\times10^{14}\) GeV: \(G\mu=8.95\times10^{-8}\) at \(5\times10^{14}\) GeV and about \(1.06\times10^{-7}\) at \(5.4\times10^{14}\) GeV. It does not require \(\eta\sim10^{14}\) GeV.

For reference, the string report’s values \(1.08\times10^{-4}\) at \(2\times10^{16}\) GeV and \(3.97\times10^{-7}\) at \(10^{15}\) GeV use \(\ln(m_{\mathrm{Pl}}/\eta)\). They belong to that distinct convention and are not the adopted values here.

### 3.2 Key equations and dimensions

- String tension: \(\mu\) has dimension \([E]^2\); \(G\mu\) is dimensionless.
- Wake kick scale: \(4\pi G\mu=1.26\times10^{-6}\) at \(G\mu=10^{-7}\).
- Lensing: \(\delta\theta\simeq4\pi G\mu\). At \(G\mu=10^{-6}\), this is \(1.26\times10^{-5}\) rad, or about \(2.6\) arcsec. The \(8\pi\) coefficient belongs to the Kaiser–Stebbins CMB temperature step, \(\Delta T/T=8\pi G\mu v_{\mathrm{str}}\gamma_{\mathrm{str}}\), not to this lensing estimate.
- String density: \(\Omega_{\mathrm{str}}\sim9\epsilon G\mu\sim2\times10^{-6}\)–\(5\times10^{-6}\). Strings cannot constitute dark matter.
- Gravitational-wave density: \(\Omega_{\mathrm{gw}}h^2\) is dimensionless when normalized by \(\rho_c^{-1}=8\pi G/(3H_0^2)\).
- Magnetic stress dimensions: \(\Pi_B^{ij}\) is \([E]^1\), with no \(1/2\) prefactor; \(\Pi_{B,\mathrm{spec}}\) is \([E]^4\).
- Network and power-spectrum dimensions: \(n_{\mathrm{str}}\) and \(P_{\mathrm{gw}}\) are \([E]^2\).
- Baryon continuity: \(\delta_b'+\theta_b-3\Phi'=0\); on sub-horizon scales, \(\delta_b'=-\theta_b\).

## 4. Skeptical Perspectives & Alternative Hypotheses
1. **No detection:** Cosmic strings and PMFs remain hypothetical in this context. Their predicted signatures and observational limits should not be described as detections.
2. **Conditional constraints:** The EDGES-based PMF bound depends on EDGES being real. SARAS 3 rejects the reported EDGES signal at 95% confidence, so that conditional bound does not establish a PMF measurement.
3. **Model dependence:** The string CMB bound \(G\mu<2\times10^{-7}\) applies to Abelian–Higgs strings in flat \(\Lambda\)CDM without tensors. Network properties and wake signals also depend on model and thermal-history assumptions.
4. **Different physical effects:** Cosmic-string wakes can seed coherent overdensities. PMF heating instead reduces the depth of an absorption trough. They are not interchangeable explanations of a deep absorption signal.
5. **Standard alternatives and uncertainties:** The disputed global 21-cm signal must be evaluated against standard thermal evolution, astrophysical heating and coupling, foregrounds, calibration, and instrument/systematic uncertainties. Neither proposed mechanism presently resolves those issues by established detection.
6. **Skeptic score:** 5/5.

## 5. Verification & Skeptic's Notes
The corrected synthesis is assessed **[MATH_CONSISTENT]**, with a math score of **3/4**. The verifier reported **INCONSISTENT=0, STEP_INVALID=0, LIMIT_MISMATCH=0**. Four earlier CLAIM_MISMATCHes were corrected in the debate synthesis: the Planck-mass/log-cutoff convention, the 21-cm prefactor and thermal floor, the lensing coefficient, and related numerical claims. The corrected values in §§1–3 govern this document.

Observational limits remain upper bounds. Key examples are Planck \(B_{1\mathrm{Mpc}}<1.3\) nG for scale-invariant PMFs and \(<4.7\) nG for causal PMFs; conditional EDGES-based \(B_0<0.1\)–\(0.4\) nG; and \(G\mu<2\times10^{-7}\) for Abelian–Higgs strings under flat \(\Lambda\)CDM with no tensors. There is no consensus or detection for either hypothesis.

## 6. Visual Representation
![Cosmic String Wake Structure Seeding vs Primordial Magnetic Field Seeding in Explaining 21-cm Cosmic Dawn Absorption and Early Galaxy Formation: Testability via 21-cm Power Spectrum, CMB Temperature Anisotropy Bounds (Gμ), and Faraday Rotation Constraints](../images/gemini_20261220005728_0.webp)

## 7. Related Concepts
- Cosmic strings and topological defects
- Nambu–Goto and Abelian–Higgs string networks
- Cosmic-string wakes and the 21-cm power spectrum
- Cosmic-dawn thermal history and spin-temperature coupling
- Primordial magnetic fields and magnetogenesis
- CMB anisotropy and Kaiser–Stebbins signatures
- Gravitational-wave backgrounds from cosmic-string networks
- EDGES and SARAS 3 global 21-cm measurements
- Faraday rotation constraints on primordial magnetic fields

## 9. Mathematical Integrity Report
**Archival note:** The following is the requested historical Math Physicist’s verification report reproduced verbatim. Its blocker discussion and pre-correction figures are superseded by the approved corrected synthesis recorded in §§1–5; do not use those historical values in place of the corrected values above.

## Math Verification Report

**Concept:** Cosmic String Wake Structure Seeding vs Primordial Magnetic Field Seeding in Explaining 21-cm Cosmic Dawn Absorption and Early Galaxy Formation: Testability via 21-cm Power Spectrum, CMB Temperature Anisotropy Bounds (Gμ), and Faraday Rotation Constraints  
**Math Score:** 3/4  
**Math Status:** [MATH_CONSISTENT]  
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=2; UNDECIDABLE=17; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=4

⚠️ **Blocker note for approval:** The machine-blocking quantities are clean (INCONSISTENT=0, STEP_INVALID=0, LIMIT_MISMATCH=0), **but CLAIM_MISMATCH=4 (confirmed arithmetic/equation-vs-number inconsistencies) exceeds the directive's re-verification bar (CLAIM_MISMATCH = 0). The manuscript requires one revision pass before the comparative synthesis can be approved.** Details in "Confirmed CLAIM_MISMATCHes" below.

---

### Conventions & Validity Audit

- **Metric signature:** $(-,+,+,+)$ declared in both halves — coherent with the shared crew baseline.
- **Unit basis:** $\hbar=c=k_B=1$ declared; SI/K/CGS restored explicitly for observables (mK, gauss, Mpc$^{-1}$, K s$^{-1}$). Gaussian/Heaviside–Lorentz conversion for $B$ is stated ($[B]_{\rm HL}=[E]^2$).
- **Planck mass convention:** Reduced $M_{\rm Pl}=2.43536\times10^{18}$ GeV vs. unreduced $m_{\rm Pl}=\sqrt{8\pi}\,M_{\rm Pl}=1.22091\times10^{19}$ GeV are explicitly distinguished, with $G\mu=\mu/m_{\rm Pl}^2=\mu/(8\pi M_{\rm Pl}^2)$ — **benchmark-verified** (see Numerical Benchmarks). No hidden $8\pi$ inflation.
- **Symbol Tables & Validity Domain sections:** Present in both halves (35 symbols declared, with mass dimensions; `### Validity Domain & Claim Scope` present, with [GENERAL] vs [MODEL-DEPENDENT] tags correctly separating the conical-metric/Kaiser–Stebbins results (model-independent given Nambu–Goto) from scaling-network numerics, thermal-history assumptions, and the Lizarraga bound's ΛCDM-no-tensors condition). Good epistemic hygiene.
- **⚠ Convention conflict (confirmed, costs Point 2):** The string-report §3/§4 table uses $\mu=2\pi\eta^2\ln(m_{\rm Pl}/\eta)$, $G\mu=\mu/m_{\rm Pl}^2$, giving $1.0815\times10^{-4}$ ($\eta=2\times10^{16}$) and $3.97\times10^{-7}$ ($\eta=10^{15}$) — **both verified by calculator** (1.08147e-4; 3.966e-7). But the C1–C5 block quotes $\eta=2\times10^{16}\to 8.1\times10^{-5}$ and $\eta=2\times10^{15}\to 1.2\times10^{-6}$ while *writing the same formula* $\mu=2\pi\eta^2\ln(m_{\rm Pl}/\eta)$ — these numbers correspond to $\ln(M_{\rm Pl}/\eta)$ inside $\mu$ (calculator: 1.4697e-6, not 1.2e-6, at $\eta=2\times10^{15}$; 33.5% / 22.5% off the written formula). The two halves of the document therefore use **incompatible log-cutoff conventions under the same printed formula** and contradict each other. Must be reconciled (e.g., declare $\ln(m_{\rm Pl}/\eta)$ everywhere and use 1.0815e-4 / 1.4697e-6, or declare the hybrid convention explicitly).
- Minor caveat: $P_B(k)$ declared $[E]^0$ "per Minoda normalization" while $B_n$ carries CGS units and $k_n=2\pi\,{\rm Mpc}^{-1}$ explicitly — the mass dimension is absorbed into $B_n$'s quoted units; acceptable as a phenomenological normalization but should state that $P_B$ in pure natural units is $[E]^1$.

### Equations Extracted

17 relational equations, incl.: $\mu=2\pi\eta^2\ln(m_{\rm Pl}/\eta)$, $G\mu=\mu/m_{\rm Pl}^2=\mu/8\pi M_{\rm Pl}^2$; $\delta v_{\rm wake}\simeq4\pi G\mu v_{\rm str}\gamma_{\rm str}(1+v_{\rm str}^2)$; $T_{21}\simeq27\,{\rm mK}(1+z)^{1/2}x_{\rm HI}(1-T_{\rm CMB}/T_s)$; Kaiser–Stebbins $\Delta T/T=8\pi G\mu v_{\rm str}\gamma_{\rm str}$; lensing $\delta\theta$; $\Omega_{\rm gw}h^2=\frac{8\pi G}{3H_0^2}\frac{d\rho_{\rm gw}}{d\ln f}h^2$; $\rho_{\rm str}\simeq\epsilon\mu/t_0^2$, $\Omega_{\rm str}\simeq9\epsilon G\mu$; conical metric + $\Delta=8\pi G\mu$; $T_{\rm gas}(z)$ adiabatic scaling; Furlanetto $\delta T_b$; magnetogenesis mode ODE $A_k''+\frac{(f^2)'}{f^2}A_k'+k^2A_k=0$, solution $A_k'=C/f^2$, $A_k=A_{\rm const}+C\int d\tau'/f^2$; $v_k''+(k^2-f''/f)v_k=0$; $\delta_b^{\rm PMF}\sim k^2\Pi_{B,\rm spec}/[\rho_b(aH)^2]$; $\Pi_B^{ij}(k)$ FT; baryon continuity $\dot\delta_b+\theta_b-3\dot\Phi=0\to\dot\delta_b=-\theta_b$; $P_B(k)$, $B_\lambda^2$; $k_D$; $w_B=2(n_B+3)/(n_B+5)$.

### Dimensional Consistency

| Equation | Verdict |
|---|---|
| $\Delta T/T=8\pi G\mu v_{\rm str}\gamma_{\rm str}$ | CONSISTENT ([E]^0, tool) |
| $T_{\rm gas}(z)$ adiabatic scaling | CONSISTENT ([E]^1, tool) |
| $\Pi_{B,\rm spec}(k)=[k^3P_{\Pi_B}(k)/2\pi^2]^{1/2}$ | CONSISTENT ([E]^4, tool) |
| $w_B=2(n_B+3)/(n_B+5)$ | CONSISTENT (dimensionless, tool) |
| 17 others (μ/Gμ, δv_wake, T₂₁, Ω_gw, Ω_str, metric, mode equations, continuity, P_B, k_D…) | UNDECIDABLE (tool; **manually verified consistent**, see below) |
| $\delta_b^{\rm PMF}\sim k^2\Pi_{B,\rm spec}/[\rho_b(aH)^2]$ | DIMENSION_FLAG → **dismissed** (see below) |

**Manual natural-unit checks of UNDECIDABLE items** (all pass): $\mu\to[E]^2$ ✓; $G\mu\to[E]^0$ ✓; $\delta v_{\rm wake}\to[E]^0$ ✓; $T_{21}\to[E]^0$ (mK prefactor × dimensionless contrast) ✓; $\Omega_{\rm gw}h^2=[E]^{-4}[E]^4=[E]^0$ ✓ (ρ_c normalization correctly restored, [A5/C6] fixed as directed); $\rho_{\rm str}=\epsilon\mu/t_0^2=[E]^2/[E]^{-2}=[E]^4$ ✓; $\rho_c=3H_0^2/8\pi G=[E]^4$ ✓, and $\Omega_{\rm str}\simeq9\epsilon G\mu$ verified numerically (1.85e-6 at $\epsilon=0.2$, $G\mu=10^{-6}$, $t_0\simeq0.95\,H_0^{-1}$ — consistent with the quoted $2$–$5\times10^{-6}$); mode equations homogeneous with all terms $[E]^4$ (and $k^2,f''/f\to[E]^2$ in the $v_k$ equation) ✓; $\Pi_B^{ij}=\int d^3x\,B^2\to[E]^{-3}[E]^4=[E]^1$ ✓ (the erroneous $1/2$ prefactor removed, [B5] fixed); $\dot\delta_b,\theta_b,3\dot\Phi\to[E]$ ✓ (correct continuity form, garbled "$-\theta_b/3$" explicitly withdrawn); $B_\lambda^2=\int dk\,k^2P_B\to[E]^3[E]^1=[E]^4$ ✓; $k_D\to$ Mpc$^{-1}$ ✓.

### Dismissed Dimension Flags

1. **Pre-check flag: $\mu\sim2\pi\eta^2\ln(M_{\rm Pl}/\eta)$ — μ [E]^0 vs [E]^2.** *Dismissed:* symbol-table reading artefact — the report's Symbol Table declares $\mu:[E]^2$; the pre-check conflated $\mu$ with the dimensionless $G\mu$. Manual check: $2\pi\eta^2\ln(\cdot)\to[E]^2$ ✓.
2. **Run flag: $\delta_b^{\rm PMF}(k)$ RHS computed $[E]^{-2}$.** *Dismissed:* parser mis-resolution of the subscripted macro $\Pi_{B,\rm spec}$ (fell back to a lower-dimension symbol). Manual: $k^2\Pi_{B,\rm spec}/[\rho_b(aH)^2]=[E]^2[E]^4/[E]^6=[E]^0$ = LHS ✓ — exactly the check the report itself states. Symbols genuinely carry the declared meanings ($\Pi_{B,\rm spec}:[E]^4$; $\Pi_B^{ij}:[E]^1$), so the flag is not a real error.

**Confirmed CLAIM_MISMATCHes (4 — real errors, must be fixed; these are arithmetic/normalization, not dimensional):**
1. **Report-1 $T_{21}$ prefactor:** Eq. (A3) as written, $27\,{\rm mK}(1+z)^{1/2}\times(-7.39)$ at $z=17$ gives $-846$ mK, not the claimed $-268$ mK; the correct Furlanetto prefactor $\propto[(1+z)/10]^{1/2}$ gives $-274\approx-268$ mK ✓ (CLAIM_VERIFIED with the *correct* formula). The displayed prefactor drops the $/10$ — mis-normalized.
2. **Report-1 $T_{\rm gas}$ worked example:** formula written with $z_{\rm dec}\approx1100$ gives $T_{\rm gas}(17)=2.72548\times324/1101=0.80$ K (calculator: 0.802), **not** the claimed 5.85 K; 5.85 K requires the Compton-decoupling floor $z_{\rm dec}\approx150$ (calculator: $411.5\times(18/151)^2=5.85$ K ✓, as the PMF report correctly writes). Report-1 pairs a $z_{\rm dec}=1100$ formula with a $z_{\rm dec}=150$ number.
3. **Lensing angle (both reports):** Eq. states $\delta\theta\simeq8\pi G\mu v_{\rm str}\gamma_{\rm str}$, but the quoted $1.26\times10^{-5}$ rad $\approx2.6''$ at $G\mu=10^{-6}$ equals $4\pi G\mu$ (calculator with $v\gamma=1$: $8\pi G\mu=2.51\times10^{-5}$ rad $\approx5.2''$ — factor-2 mismatch). The number is correct per the directive fix ($\delta\theta\sim4\pi G\mu$, half the deficit angle); the **equation coefficient (8π) is the residual error** — the Kaiser–Stebbins coefficient was carried over to lensing.
4. **C1–C5 $G\mu$ numbers vs. written formula:** $\eta=2\times10^{16}\to$ claimed $8.1\times10^{-5}$ vs. formula-computed $1.0815\times10^{-4}$ (33.5% off); $\eta=2\times10^{15}\to$ claimed $1.2\times10^{-6}$ vs. computed $1.4697\times10^{-6}$ (22.5% off). These are $\ln(M_{\rm Pl}/\eta)$ numbers printed under a $\ln(m_{\rm Pl}/\eta)$ formula (see Conventions conflict).

**Verified correct claims (no mismatch):** $4\pi G\mu=1.26\times10^{-6}$ at $G\mu=10^{-7}$ ✓; $T_{\rm CMB}(17)=49.06$ K ✓; $(T_{\rm gas}-T_\gamma)/T_{\rm gas}=-7.39$ ✓; $\delta\theta$ rad→arcsec conversion $1.26\times10^{-5}\,{\rm rad}=2.60''$ ✓; EDGES $(-500\pm71)$ vs. $(-270\pm60)$ mK: **2.47σ, Δχ²=6.12** (tool) — matches the report's 2.47σ/Δχ²≈6.1 claim ✓; $\eta=10^{15}\to3.97\times10^{-7}$ ✓.

### Symbolic Derivations & Limits

- **Super-horizon magnetogenesis solution (B1–B3):** the product-rule step $\frac{d}{d\tau}(f^2A_k')=f^2(A_k''+\frac{(f^2)'}{f^2}A_k')$ is **STEP_VERIFIED**; $(f^2A_k')'=0\Rightarrow A_k'=C/f^2\Rightarrow A_k=A_{\rm const}+C\int d\tau'/f^2$ verified; for $f^2\propto(-\tau)^{-n}$ the dynamical branch $A_k\propto(-\tau)^{n+1}$ — **limit $\lim_{\tau\to0}(-\tau)^{n+1}=0$: LIMIT_VERIFIED** — while the naive $A_k\propto f^2\propto(-\tau)^{-n}$ leaves a divergent residual $\propto n(2n+1)(-\tau)^{-n-2}$, **limit → ∞: LIMIT_VERIFIED**. The directed fix is correctly implemented; the DMR triad (strong coupling/backreaction/Schwinger $|E|<m_e^2/e$) remains the controlling obstruction, as stated.
- **Canonical normalization** $v_k=fA_k\Rightarrow v_k''+(k^2-f''/f)v_k=0$: structurally verified (Mukhanov-type reduction); remaining steps flagged STEP_ASSUMED (model definitions), not invalid.
- **Withdrawn spurious limit:** the report correctly withdraws $(1-T_{\rm CMB}/T_s)\to-1$ as $T_s\to0$ (it diverges to $-\infty$) and substitutes the physical floor $T_s\ge T_{\rm gas}$ — the $-72$/$-150$ mK "saturation" bounds are correctly declared mathematically spurious, and the EDGES comparison is recast against the adiabatic floor ($-268$/$-274$ mK mean density; $\sim-535$ mK at $1+\delta_b=2$). STEP_INVALID=0.
- **Continuity equation:** $\dot\delta_b+\theta_b-3\dot\Phi=0\to\dot\delta_b=-\theta_b$ (sub-horizon, $\dot\Phi=0$): correct form; garbled variant explicitly rejected.

### Topological Analysis

**Topology type: HOMOTOPY_THEORY (π₁ defect classification) + conical orbifold geometry — TOPOLOGICAL_STRUCTURE_VALID.** The cosmic-string argument is topologically sound: $G\to H$ with $\pi_1(G/H)\neq0$ (Abelian–Higgs: $\pi_1(S^1)=\mathbb{Z}$) correctly licenses line defects; the conical metric $ds^2=-dt^2+dr^2+(1-4G\mu)^2r^2d\phi^2+dz^2$ with deficit $\Delta=8\pi G\mu$ is the correct wedge-identification solution. The PMF/magnetogenesis sector makes **no topological claims** (trivial U(1) bundle, ordinary stress tensor $\Pi_B^{ij}$) — correctly so. No false topological structure asserted. [MATH_TOPOLOGICAL] sub-verdict: valid.

### Numerical Benchmarks

**BENCHMARK_MATCHES (4/4):** $M_{\rm Pl}=2.43536\times10^{18}$ GeV / $m_{\rm Pl}=1.22091\times10^{19}$ GeV (CODATA/PDG, DOI 10.1093/ptep/ptac097) ✓; Planck 2018 $H_0=67.36\pm0.54$ (DOI 10.1051/0004-6361/201833910) ✓; SH0ES $H_0=73.04\pm1.04$ (DOI 10.387...ac5c5b) ✓; $T_0=2.72548\pm0.00057$ K (Fixsen/FIRAS) ✓. Tension evaluations: EDGES vs. standard floor 2.47σ/Δχ²=6.12 ✓; $\Omega_{\rm str}$, $4\pi G\mu$, lensing conversion, $T_{\rm gas}(17)$ at $z_{\rm dec}=150$, $G\mu(\eta)$ at $\ln(m_{\rm Pl}/\eta)$ all verified. The four CLAIM_MISMATCHes above are the only numerical defects; the $G\mu<2.0\times10^{-7}$ Lizarraga bound, NANOGrav $A_{\rm GWB}=2.4^{+0.7}_{-0.6}\times10^{-15}$, and all PMF constraints are correctly framed as **upper bounds** on an unobserved [THEORETICAL] sector.

### Assessment

The dimensional scaffolding is sound: all 21 extracted equations pass natural-unit checks (2 DIMENSION_FLAGS dismissed as parser artefacts after manual confirmation, 0 INCONSISTENT, 0 STEP_INVALID, 0 LIMIT_MISMATCH), the magnetogenesis super-horizon solution is symbolically verified with both asymptotic limits confirmed, the π₁/conical-defect topology is valid, and 4 CODATA/PDG/Planck benchmarks match. However, per the Global Coherence Rule I cannot certify full numerical coherence: **four confirmed CLAIM_MISMATCHes** remain — the mis-normalized $T_{21}$ prefactor $(1+z)^{1/2}$ (should be $\propto[(1+z)/10]^{1/2}$), the $z_{\rm dec}=1100$-vs-150 pairing behind the 5.85 K floor, the 8π-vs-4π lensing-coefficient inconsistency with its own 2.6″ number, and the internally contradictory $G\mu(\eta)$ values between the two halves ($\ln(m_{\rm Pl}/\eta)$ vs. $\ln(M_{\rm Pl}/\eta)$ conventions under one printed formula). With these four corrections the report plausibly reaches the directive bar (CLAIM_MISMATCH=0) and [MATH_PROVEN] territory; as submitted it stands at **Math Score 3/4, [MATH_CONSISTENT]** — mathematically coherent in structure and dimensions, pending one arithmetic/normalization revision pass.
