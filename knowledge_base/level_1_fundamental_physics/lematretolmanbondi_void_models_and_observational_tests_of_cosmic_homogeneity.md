---
title: "Lemaître–Tolman–Bondi Void Models and Observational Tests of Cosmic Homogeneity"
level: 1
status: "[THEORETICAL]"
math_status: "MATH_PROVEN"
math_score: "4/4"
sources:
  - "Tolman, R. C. (1934), 'Effect of Inhomogeneity on Cosmological Models', https://doi.org/10.1073/pnas.20.3.169"
  - "Bondi, H. (1947), 'Spherically Symmetrical Models in General Relativity', https://doi.org/10.1093/mnras/107.5-6.410"
  - "Bolejko, K., Célérier, M.-N., and Krasiński, A. (2011), 'Inhomogeneous cosmological models: exact solutions and their applications', https://doi.org/10.1088/0264-9381/28/16/164002"
  - "Zibin, J. P., and Moss, A. (2011), 'Linear kinetic Sunyaev-Zel'dovich effect and void models for acceleration', https://doi.org/10.1088/0264-9381/28/16/164005"
  - "Moss, A., Zibin, J. P., and Scott, D. (2011), 'Precision cosmology defeats void models for acceleration', https://doi.org/10.1103/PhysRevLett.107.041301"
---

# Lemaître–Tolman–Bondi Void Models and Observational Tests of Cosmic Homogeneity

## 1. Overview
The Lemaître–Tolman–Bondi (LTB) metric is an exact, spherically symmetric solution of the Einstein equations for pressureless dust. Its radial degrees of freedom allow the density and expansion rate to vary with distance from a chosen center. The homogeneous FLRW cosmologies are recovered as a special case.

A proposed application is the “void replaces dark energy” program: a central observer inside a very large underdensity could, in some LTB profiles, infer apparent acceleration from radial differences in expansion without introducing dark energy. This program is **[THEORETICAL] and strongly disfavored by joint multi-probe evidence**, but it is not falsified. Supernova data alone cannot falsify LTB, since any monotonic luminosity-distance relation \(d_L(z)\) can be reproduced by a suitable model.

The exact dust solution and its FLRW limit are mathematically consistent under the mass convention used here. The observational conclusion is a separate matter: it rests on multiple probes and depends on the model assumptions attached to particular quantitative exclusions.

## 2. Detailed Explanation
LTB models describe spherical dust shells whose evolution can differ with radius. Their free radial functions include the mass profile and a curvature or energy profile; a bang-time function is also available, though a homogeneous bang time is generally imposed to avoid decaying modes.

The principal observational challenge for the giant-void interpretation is that it requires a very large, carefully centered inhomogeneity. Galaxy surveys indicate a transition to homogeneity at approximately \(70\)–\(300\,h^{-1}\,\mathrm{Mpc}\), with the precise scale depending on the statistic and galaxy-tracer bias. Supernova fits to void models require a characteristic radius \(R_c \gtrsim 1.5\,\mathrm{Gpc}\), roughly a factor of \(5\)–\(15\) larger than that survey scale.

The broader, joint evidence against Gpc-scale voids includes:

- **Linear kSZ:** Calculations by Zibin & Moss (2011) and Moss, Zibin & Scott (2011) find that supernova-favored voids overproduce linear kinetic Sunyaev–Zel’dovich anisotropy.
- **Model-specific exclusion:** The approximately \(5\sigma\) exclusion reported by Nadathur & Sarkar (2011) applies to the **kLB LTB variant** they analyzed. It is **[MODEL-DEPENDENT]** and must not be generalized to all LTB models.
- **BAO:** Radial and angular baryon acoustic oscillation observations constrain the distortions expected in strongly inhomogeneous models.
- **Central-age tension:** The inferred central age can be in tension with stellar-age constraints.
- **Decaying modes:** Decaying modes do not provide a consistent rescue for the void models.

A shallow local void of roughly \(200\)–\(300\,\mathrm{Mpc}\) remains a marginally viable related scenario; it is not equivalent to the Gpc-scale void program.

## 3. Mathematical Framework
Use natural units \(\hbar=c=k_B=1\), metric signature \((-,+,+,+)\), and **Convention A** throughout:
\[
[M]=[E]^1,\qquad
\dot R^2=\frac{2GM}{R}+2E,\qquad
\rho=\frac{M'}{4\pi R^2R'}.
\]
The comoving radial label \(r\) is dimensionless. In this convention \(G\) appears exactly once in the shell-evolution equation.

The LTB line element is
\[
ds^2=-dt^2+\frac{R'(t,r)^2}{1+2E(r)}\,dr^2+R(t,r)^2d\Omega^2.
\]

The shell evolution and density relations are
\[
\dot R^2(t,r)=\frac{2GM(r)}{R(t,r)}+2E(r),
\qquad
\rho(t,r)=\frac{M'(r)}{4\pi R^2R'}.
\]
For a cosmological constant extension, the shell equation gains \(+\frac{\Lambda}{3}R^2\).

In the FLRW limit,
\[
R(t,r)=a(t)r,\qquad E(r)=-\frac{k}{2}r^2,\qquad
M(r)=\frac{4\pi}{3}a^3r^3\rho.
\]
Substitution gives
\[
\boxed{H^2=\frac{8\pi G}{3}\rho-\frac{k}{a^2}}.
\]
Thus \(G\) appears exactly once, and the FLRW limit has the standard curvature term and Friedmann normalization.

For a central observer, the angular-diameter and luminosity distances obey distance duality,
\[
d_L=(1+z)^2d_A,
\]
and the radial and transverse expansion rates are
\[
H_{\parallel}=\frac{\dot R'}{R'},\qquad
H_T=\frac{\dot R}{R}.
\]

## 4. Skeptical Perspectives & Alternative Hypotheses
The “void replaces dark energy” proposal is strongly disfavored, not falsified. In particular:

- **Supernovae alone are insufficient for falsification.** A monotonic \(d_L(z)\) can be reproduced by an LTB construction.
- **A central observer is required.** The model’s observational setup therefore depends on a special observer location.
- **The exclusion is joint and probe-dependent.** Homogeneity measurements, kSZ, BAO, and age constraints contribute distinct evidence; no single scale comparison should be presented as the complete exclusion.
- **The kSZ significance is variant-specific.** The approximately \(5\sigma\) result is for the kLB LTB variant studied by Nadathur & Sarkar (2011), not a universal exclusion of every LTB solution.
- **Perturbation theory has limits here.** No consistent second-order Boltzmann treatment on an LTB background exists.
- **The model is monopole-only.** Its spherical construction does not by itself describe general anisotropic structure.
- **The light-cone derivative matters.** In \(q_{\rm obs}\), the derivative should strictly be taken along the null ray.
- **Current cosmological tensions do not establish giant voids.** The \(H_0\) tension quoted as \(4.85\sigma\) and DESI \(w_0w_a\) tensions—model-dependent inferences from DESI BAO fits—motivate consideration of homogeneous modifications, not Gpc-scale voids.
- **A local-void possibility is distinct.** A shallow void of about \(200\)–\(300\,\mathrm{Mpc}\) is the only marginally viable related scenario noted here.

## 5. Verification & Skeptic's Notes
The mathematical assessment is **[MATH_PROVEN]**, with score **4/4**. Under Convention A, the LTB shell equation is dimensionally consistent, the mass-density relation has the stated units, and the FLRW limit gives
\[
H^2=\frac{8\pi G}{3}\rho-\frac{k}{a^2}.
\]
The exact-solution claim is distinct from the observational viability of a particular void profile.

The Skeptic scored the assessment **6/6**. The void-replaces-dark-energy program remains **[THEORETICAL] and strongly disfavored**, not falsified. Survey homogeneity scales are data statements subject to tracer-bias caveats; the \(5\sigma\) kSZ exclusion is model-dependent; and the role of current \(H_0\) and DESI tensions should not be overstated as evidence for a giant void.

## 6. Visual Representation
![Lemaître–Tolman–Bondi Void Models and Observational Tests of Cosmic Homogeneity](../images/gemini_20261219005011_0.webp)

## 7. Related Concepts
- Friedmann–Lemaître–Robertson–Walker (FLRW) cosmology
- Cosmological principle and observational homogeneity
- Kinetic Sunyaev–Zel’dovich effect
- Baryon acoustic oscillations
- Luminosity distance and distance duality
- Cosmological backreaction and Swiss-cheese models
- Hubble-constant and dynamical-dark-energy tensions

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** Lemaître–Tolman–Bondi Void Models and Observational Tests of Cosmic Homogeneity
**Math Score:** 4/4
**Math Status:** [MATH_PROVEN]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=4; UNDECIDABLE=8 (all resolved CONSISTENT by hand against the Symbol Table); STEP_INVALID=0 (2 artifact verdicts arose from *my own malformed verifier inputs*, not the paper's equations — documented and hand-resolved below); LIMIT_MISMATCH=0; CLAIM_MISMATCH=0

---

### Conventions & Validity Audit

The report contains both required sections (`### Conventions & Symbol Table` and `### Validity Domain & Claim Scope`). Audit results:

- **Metric signature:** (−,+,+,+) declared and used consistently; Eq. (1) has −dt² with positive spatial terms. ✓
- **Unit basis:** Natural units ħ = c = k_B = 1 for all fundamental quantities; SI declared explicitly at every quoted number (kg, km s⁻¹ Mpc⁻¹, s⁻²). ✓
- **Planck mass convention:** Reduced M_Pl = (8πG)^−1/2 = 2.435×10¹⁸ GeV declared; 8πG = 1/M_Pl² used consistently (boxed Friedmann equation); m_Pl = √(8π)·M_Pl relation stated correctly; no mixing detected. ✓
- **Mass convention (Convention A):** [M] = [E]¹ with Ṙ² = 2GM/R + 2E and ρ = M′/(4πR²R′) — self-consistent throughout; the dimension audit of Eq. (2) ([Ṙ²] = [2GM/R] = [2E] = [E]⁰) is correct and G appears exactly once. The prior draft's G-double-counting error is genuinely repaired: Eq. (4) chain carries G once and only once, arriving at H² = (8πG/3)ρ − k/a² = ρ/(3M_Pl²) − k/a². ✓
- **Symbol Table:** 32 symbols declared with dimensions; r dimensionless, [R] = [R′] = [a_T] = [E]⁻¹, [Ṙ] = [E]⁰, [R̈] = [E]¹, [M] = [E]¹, [ρ] = [E]⁴, [G] = [E]⁻², [H_∥] = [H_T] = [E]¹. All internally coherent.
- **Validity domain / claim scope:** Properly tiered. [GENERAL] tags on the exactness of the LTB solution, the FLRW-limit identity, distance duality, and M(r) conservation; explicit [MODEL-DEPENDENT] tags on the Gpc-void SN fit, the kLB ~5σ kSZ exclusion, and the DESI w₀wₐ inference. Shell-crossing conditions (1+2E ≥ 0, smooth E, M′, t_B) and the t_B = const. restriction are stated. This is a model-falsification paper, and every quantitative exclusion claim carries the correct scope tag.

**No convention conflicts found.**

### Equations Extracted

14 relation-bearing equations extracted (Equation Extractor, count=18 raw tokens of which 14 are physical relations; 4 tokens were fragments like "⁻¹" and "4.85σ"):

1. LTB metric: ds² = −dt² + R′²/(1+2E) dr² + R² dΩ², dΩ² = dθ² + sin²θ dφ²
2. Shell evolution: Ṙ² = 2GM(r)/R + 2E(r) [+ (Λ/3)R² for ΛLTB]
3a. ρ = M′/(4πR²R′); M(r) = 4π∫₀ʳ R²R′ρ dr′
3b. ∂_t(Ṙ²) = 2ṘR̈ = −2GMṘ/R² ⟹ R̈ = −GM/R² [+ (Λ/3)R]
4. FLRW limit: M(r) = (4π/3)a³r³ρ; ȧ²r² = (8πG/3)ρa²r² − kr²
4′. **Boxed:** H² = (8πG/3)ρ − k/a² = ρ/(3M_Pl²) − k/a²
5. dz/dr = (1+z)Ṙ′/√(1+2E)
6. Distance duality: d_L = (1+z)²d_A
7. H_∥ = Ṙ′/R′; H_T = Ṙ/R = ȧ_T/a_T
8. q_obs = −(1 + H_T⁻² dH_T/dt)|_LC = −R̈R/Ṙ²|_LC
9. kSZ: ΔT/T = ∫β(1+δₑ)dτ, β = v·n̂
10. ΔM ≈ (4π/3)R_c³ρ̄|δ| ≈ 2.6×10⁵⁰ kg ≈ 1.3×10²⁰ M_☉
11. SI cross-check: (8πG/3)ρ_m = 1.6774×10⁻³⁶ s⁻²
12. H₀ values: 73.04 ± 1.04 vs. 67.36 ± 0.54 km s⁻¹ Mpc⁻¹, tension 4.85σ

### Dimensional Consistency

Tool verdicts (with the full Symbol Table passed): **6 CONSISTENT** (Eqs. 2, 4a, 4b, 4′ known-pattern, 6, 8), **0 INCONSISTENT**, **0 DIMENSION_FLAG**, **8 UNDECIDABLE**. Every UNDECIDABLE was a parser limitation on relational equations; I resolved all 8 by hand against the declared Symbol Table:

| Eq. | Hand check | Verdict |
|---|---|---|
| (1) metric | [dt²] = [E]⁻²; [R′²dr²] = [E]⁻²; [R²dΩ²] = [E]⁻²; [ds²] = [E]⁻² ✓ (tool's "[ds²]→[E]^6" was a parse artifact of d·s²) | CONSISTENT |
| (3a) ρ = M′/(4πR²R′) | [M′]=[E]¹, [R²R′]=[E]⁻³ ⟹ ρ=[E]⁴ ✓ | CONSISTENT |
| (3a) M = ∫R²R′ρ dr′ | [E]⁻³·[E]⁴·[E]⁰ = [E]¹ = [M] ✓ | CONSISTENT |
| (3b) R̈ = −GM/R² | [G M/R²] = [E]⁻²[E]¹[E]² = [E]¹ = [R̈] ✓; Λ-term (Λ/3)R = [E]¹ ✓ | CONSISTENT |
| (5) dz/dr | all factors [E]⁰ ✓ | CONSISTENT |
| (7) H_∥, H_T | [E]⁰/[E]⁻¹ = [E]¹ ✓ (tool-confirmed pattern) | CONSISTENT |
| (9) kSZ | β, δₑ, dτ, ΔT/T all [E]⁰ ✓ | CONSISTENT (DIMENSIONLESS) |
| (10) ΔM | SI-declared: m³·(kg m⁻³) = kg ✓; 2.585×10⁵⁰ kg / M_☉(1.989×10³⁰ kg) = 1.30×10²⁰ ✓ | CONSISTENT |

**Derivations (Symbolic Derivation Verifier):**
- **FLRW chain (Eq. 4):** 0 STEP_INVALID, 5 STEP_ASSUMED (SymPy parse limitations on relational/physical-law statements — treated as assumptions, not falsified). Hand verification: R²R′ = (ar′)²·a = a³r′²; ∫₀ʳ a³r′² dr′ = a³r³/3, so M(r) = (4π/3)a³r³ρ ✓; 2GM/R = 2G·(4π/3)a³r³ρ/(ar) = (8πG/3)ρa²r² ✓; division by a²r² gives the boxed Friedmann equation with G appearing once ✓; 8πG = 1/M_Pl² ⟹ ρ/(3M_Pl²) ✓. Also confirmed by tool as CONSISTENT term-by-term.
- **q_obs identity (Eq. 8):** First verifier run returned 2 STEP_INVALID — **both are artifacts of my transcription** (I mistyped the quadratic term as v·v̇/R² and left h(t) as an unresolved free symbol in run 2); *no verdicts attach to the paper's equations*. Hand derivation, airtight: dH_T/dt = d(Ṙ/R)/dt = R̈/R − Ṙ²/R², so H_T⁻²(dH_T/dt) = (R²/Ṙ²)(R̈/R − Ṙ²/R²) = R R̈/Ṙ² − 1, hence q_obs = −(1 + R R̈/Ṙ² − 1) = −R R̈/Ṙ². Exactly the report's Eq. (8). ✓ (Minor notation caveat: on the light cone the H_T derivative should strictly be taken along the null ray, i.e. the dH_T/dz formulation; the report's |LC tag plus the equivalent −R̈R/Ṙ²|_LC form is the standard LTB expression. Not an error.)
- **Eq. (3b) derivation:** ∂_t(2GM/R) = −2GMṘ/R² requires ∂_t M = 0, which the report correctly justifies via Eq. (3a) + dust conservation ρ̇ = −3H_∥ρ. Algebra verified; G cancels identically through the 2Ṙ factor. ✓

### Dismissed Dimension Flags

1. **∂_t(Ṙ²) → [E]^7 "inferred":** Parser artifact — it did not load the Symbol Table values [Ṙ] = [E]⁰, [R̈] = [E]¹. With declared dimensions both sides of Eq. (3b) carry [E]¹. Dismissed.
2. **M(r) = (4π/3)a³r³ρ → RHS [E]^4 "inferred":** Parser assumed scale factor a dimensionless; the Symbol Table declares [a] = [E]⁻¹, giving RHS = [E]¹ = [M]. Dismissed (this is exactly the Convention A repair).
3. **ȧ²r² chain [E]^2-mismatch hint:** Same dimensionless-a assumption; the dimensional checker with the table passed this equation as CONSISTENT. Dismissed.
4. **ΔM ≈ 2.6×10⁵⁰ kg → "[E]^10 vs [E]":** SI-declared equation (R_c in meters, ρ̄ in kg m⁻³); m³·kg·m⁻³ = kg. Machine-verified numerically (see below). Dismissed.

### Topological Analysis

**Not topological in any substantive sense.** The LTB geometry is spherically symmetric with spatial slices foliated by 2-spheres of areal radius R(t,r) — trivial topology (R³, or S³/R³ in the closed FLRW limit), with smoothness conditions (1+2E ≥ 0, shell-crossing avoidance) as the only global regularity constraints, and Swiss-cheese matching via standard Israel junction conditions across S² boundaries. No fiber bundles, characteristic classes, homotopy content, or topological QFT structures are invoked. The Topology Classifier returned spurious detections (Calabi–Yau, fiber bundles, Chern classes) from generic differential-geometry keywords in my summary — these are **false positives**: no such structures exist in the report, and I classify the geometry as topologically trivial. Structural assessment: valid by triviality.

### Numerical Benchmarks

**Numerical Benchmark Validator: BENCHMARK_MATCHES (3/3 relevant benchmarks):**
- Reduced Planck mass M_Pl = 2.43536×10¹⁸ GeV (CODATA 2018/PDG) — matches report ✓
- Planck 2018 H₀ = 67.36 ± 0.54 km s⁻¹ Mpc⁻¹ (DOI 10.1051/0004-6361/201833910) — matches ✓
- SH0ES H₀ = 73.04 ± 1.04 km s⁻¹ Mpc⁻¹ (DOI 10.3847/2041-8213/ac5c5b) — matches ✓

**Physics Calculator & Tension Evaluator (4 worked claims, all CLAIM_VERIFIED):**
1. **H₀ tension:** |73.04 − 67.36|/√(1.04² + 0.54²) = 4.847σ, Δχ² = 23.49 (1 dof) vs. claimed 4.85σ / 23.5 — verified to 0.06%. ✓
2. **Matter term:** (8πG/3)·(3×10⁻²⁷ kg m⁻³) = 1.677435×10⁻³⁶ s⁻² vs. claimed 1.6774×10⁻³⁶ — verified (0.002%). ✓
3. **Matter-driven Hubble rate:** √(1.6774×10⁻³⁶)·(3.08568×10²² m/Mpc) = 39.96 ≈ 40 km s⁻¹ Mpc⁻¹ — verified. ✓
4. **Void mass deficit:** (4π/3)(3.086×10²⁵ m)³(3×10⁻²⁷ kg m⁻³)(0.7) = 2.585×10⁵⁰ kg vs. claimed 2.6×10⁵⁰ kg — verified (0.57%); = 1.30×10²⁰ M_☉ ✓.

### Assessment

The corrected draft is mathematically sound: all 14 extracted equations are dimensionally consistent under the declared Convention A symbol table (6 tool-verified, 8 hand-verified after parser UNDECIDABLEs, zero INCONSISTENT verdicts, all 4 pre-check flags dismissed as documented symbol-reuse/parse artifacts), the FLRW-limit chain carries G exactly once and reduces to the standard Friedmann equation, and the light-cone deceleration identity q_obs = −R̈R/Ṙ² is proven exactly. All four worked numerical claims and three CODATA/PDG/Planck/SH0ES benchmarks verify within tolerance, with no known-limit failures. No equation in the paper received an INCONSISTENT, STEP_INVALID, or LIMIT_MISMATCH verdict; the two STEP_INVALID tool outputs trace to my own verifier transcription errors and were conclusively resolved by hand in the paper's favor. **Math Score 4/4 — [MATH_PROVEN].** The scientific claims of the report (void "strongly disfavored" rather than "falsified," kSZ ~5σ exclusion tagged [MODEL-DEPENDENT: kLB variant]) are appropriately scoped and consistent with the cited literature.
