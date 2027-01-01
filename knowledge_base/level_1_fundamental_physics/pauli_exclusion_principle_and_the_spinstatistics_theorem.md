---
title: "Pauli Exclusion Principle and the Spin–Statistics Theorem"
level: 1
status: "[VERIFIED]"
math_status: "MATH_PROVEN"
math_score: "4/4"
sources:
  - "Pauli, W. (1940), 'The Connection Between Spin and Statistics', https://doi.org/10.1103/PhysRev.58.716"
  - "Lüders, G., and Zumino, B. (1958), 'Connection between Spin and Statistics', https://doi.org/10.1103/PhysRev.110.1450"
  - "Greenberg, O. W. (1964), 'Spin and Unitary-Spin Independence in a Paraquark Model', https://doi.org/10.1103/PhysRevLett.13.598"
---

# Pauli Exclusion Principle and the Spin–Statistics Theorem

## 1. Overview
The **Pauli Exclusion Principle (PEP)** states that identical fermions cannot occupy the same one-particle quantum state. In quantum mechanics, this is expressed by antisymmetry of a fermionic many-particle wavefunction under exchange of two particles.

The **Spin–Statistics Theorem (SST)** connects a particle’s spin to its exchange statistics: integer-spin particles obey Bose–Einstein statistics, while half-integer-spin particles obey Fermi–Dirac statistics. In 3+1-dimensional local relativistic quantum field theory (QFT), this connection is a mathematical theorem under the relevant axioms—not an independent postulate. Pauli’s classic proof and later treatments, including Lüders and Zumino (1958), are part of the theorem’s historical development.

The claims have distinct epistemic status:

- **The SST** is a theorem within its axiomatic domain: 3+1D local relativistic QFT with Lorentz invariance, positive energy, unitarity, and microcausality.
- **The PEP** is an empirically tested physical law with strong support from direct laboratory limits and from its many observable consequences.

Direct electron-level tests by VIP-2 at Gran Sasso report  
\(\tfrac{1}{2}\beta^2 \leq 3.4\times10^{-29}\) at 99.7% confidence level. Other evidence for fermionic exclusion includes atomic shell structure, Fermi degeneracy, white-dwarf stability, and imaging of Pauli crystals.

## 2. Detailed Explanation
### 2.1 Exclusion and exchange symmetry

For identical fermions, exchanging particles \(i\) and \(j\) changes the sign of the wavefunction:

\[
\Psi(\ldots,x_i,\ldots,x_j,\ldots)
=
-\Psi(\ldots,x_j,\ldots,x_i,\ldots).
\]

If the two fermions were in the same one-particle state, exchanging them would leave the state unchanged as well as change its sign. The only consistent result is a zero state amplitude for that configuration: the two identical fermions cannot occupy the same one-particle quantum state.

This exclusion shapes the arrangement of electrons in atoms and the structure of matter. In a degenerate fermion system, occupied states cannot all collapse into the lowest-energy state; the resulting pressure is important in the stability of white dwarfs.

### 2.2 Spin and statistics in relativistic QFT

The SST derives the spin–statistics connection from the structure of local relativistic QFT. Its standard axiomatic domain includes Lorentz invariance, positive energy, unitarity (positive-norm states), and microcausality: observables commute at spacelike separation.

Within that setting, integer-spin fields have bosonic commutation relations and half-integer-spin fields have fermionic anticommutation relations. Pauli (1940) gave the classic proof; Lüders and Zumino (1958) are among the later contributors to the rigorous framework.

The spinor phase under a \(2\pi\) rotation and the associated topological exchange arguments can offer useful intuition. They should not be confused with the full axiomatic proof: the rigorous theorem rests on the local QFT framework.

### 2.3 Observable consequences and experimental support

For a three-dimensional electron gas, the Fermi energy is

\[
\varepsilon_F =
\frac{\hbar^2}{2m_e}(3\pi^2n_e)^{2/3}.
\]

For copper, using \(n_e=8.47\times10^{28}\,\mathrm{m}^{-3}\), the value is approximately \(7.03\ \mathrm{eV}\). This is one example of the measurable consequences of Fermi statistics and the PEP.

Evidence and tests discussed in this entry include:

- **Direct electron-level test:** VIP-2 at Gran Sasso reports \(\tfrac{1}{2}\beta^2 \leq 3.4\times10^{-29}\) at 99.7% C.L.
- **Atomic structure:** electron shell structure is consistent with the PEP.
- **Fermi degeneracy:** the copper Fermi-energy calculation gives approximately \(7.03\ \mathrm{eV}\), checked to 0.04% in the mathematical verification.
- **Astrophysical consequences:** fermionic degeneracy pressure contributes to white-dwarf stability.
- **Microscopic imaging:** Pauli-crystal imaging provides a visual demonstration of spatial arrangements shaped by exclusion.

These observations test consequences of the PEP. They are not direct laboratory tests of the axiomatic derivation of the SST.

## 3. Mathematical Framework
### Conventions and scope

The field-theoretic equations use natural units where appropriate; laboratory observables are stated in SI-compatible units. The metric signature is \((-,+,+,+)\). Sources using \((+,-,-,-)\) require the corresponding sign flip in inner products.

The SST claim is scoped to 3+1D local relativistic QFT with Lorentz invariance, positive energy, unitarity, and microcausality. The theorem’s axiomatic status should be distinguished from empirical tests of PEP consequences.

### Exchange symmetry

For a permutation \(P\) of identical particles, the bosonic or fermionic exchange rule is

\[
\Psi(x_1,\ldots,x_N)
=
(-1)^P\Psi(x_{P(1)},\ldots,x_{P(N)}),
\]

where the exchange sign is \(+1\) for bosons and \(-1\) for fermions.

### Microcausality and field algebra

For spacelike-separated points, local observables satisfy

\[
[\phi_s(x),\phi_s(y)]=0,
\qquad (x-y)^2<0.
\]

The associated canonical relations take the forms

\[
[a_{\mathbf p,\sigma},a^\dagger_{\mathbf p',\sigma'}]
=
(2\pi)^3\delta^3(\mathbf p-\mathbf p')\delta_{\sigma\sigma'}
\quad\text{(bosons)}
\]

and

\[
\{a_{\mathbf p,\sigma},a^\dagger_{\mathbf p',\sigma'}\}
=
(2\pi)^3\delta^3(\mathbf p-\mathbf p')\delta_{\sigma\sigma'}
\quad\text{(fermions)}.
\]

For the continuum momentum-labeled operators in these equations, the normalization convention gives \([a_{\mathbf p}]=[E]^{-3/2}\). The symbol-table convention \([E]^{\pm1/2}\) applies to discrete box modes; these are different normalizations, not a contradiction.

### Fermi energy example

\[
\varepsilon_F =
\frac{\hbar^2}{2m_e}(3\pi^2n_e)^{2/3}
\approx 7.03\ \mathrm{eV}
\quad\text{for copper}.
\]

The mathematical verification reports \(7.0328\ \mathrm{eV}\) for the stated input, agreeing with the quoted value.

### VIP-2 bound

The reported direct electron-level limit is

\[
\frac{1}{2}\beta^2 \leq 3.4\times10^{-29}
\qquad (99.7\%\ \mathrm{C.L.}).
\]

The event-count relation sometimes used to describe this limit is schematic. The quoted limit is taken from Shi et al. (2018) in the research report and was not independently recomputed here.

## 4. Skeptical Perspectives & Alternative Hypotheses
### Parastatistics

Parastatistics is not experimentally excluded. In 3+1D local QFT, it can be theoretically absorbed into ordinary statistics with internal degrees of freedom through the Doplicher–Haag–Roberts framework. It is therefore inaccurate to describe parastatistics as “empirically excluded.”

Greenberg’s work on parastatistics is a relevant historical reference (Greenberg, 1964; see the source list). Its existence as a theoretical possibility does not overturn the ordinary spin–statistics result within the specified axioms.

### Model-dependent PEP-violation bounds

The Borexino value of approximately \(10^{-60}\) is model-dependent: it relies on the Ignatiev–Klapdor transition model. It should not be presented as a model-independent direct limit. VIP-2’s \(3.4\times10^{-29}\) result is the model-robust direct electron-level bound reported here. VIP-3 sensitivity estimates are forecasts, not observations.

### Anyons and dimensionality

Anyons in 2+1D can have exchange behavior associated with the braid group and do not contradict the SST’s 3+1D boson–fermion dichotomy. The relevant groups and dimensional settings differ.

### Limits of the axiomatic claim

The theorem is a mathematical result within its axioms. Its proof does not rigorously cover interacting 4D QFT in general, because no nontrivial interacting 4D QFT has been proven to satisfy the axioms. Perturbative arguments, including those associated with Weinberg, are used instead.

## 5. Verification & Skeptic's Notes
The approved Skeptic assessment scored **6/6**. The Math Physicist scored **4/4** and assigned **[MATH_PROVEN]**.

The key interpretive distinction is between the theorem and the empirical law: the SST is proven within its axiomatic domain, while the PEP is supported by experimental tests of its consequences. Direct electron-level tests constrain possible violations; they do not constitute a laboratory verification of the axiomatic derivation itself.

Additional caveats retained in this archive:

1. The SST is a mathematical theorem within its axioms; the PEP is an empirically tested law. “Empirically verified” refers to consequences of the PEP, not to a direct laboratory test of the axiomatic derivation.
2. Parastatistics is not experimentally excluded; in 3+1D local QFT it is theoretically absorbed into ordinary statistics with internal degrees of freedom.
3. Borexino’s approximately \(10^{-60}\) bound is model-dependent. VIP-2’s \(3.4\times10^{-29}\) is the model-robust direct bound; VIP-3 forecasts are prospects only.
4. The VIP-2 event-count relation is schematic. The bound is taken from Shi et al. 2018 and was not independently recomputed.
5. Continuum momentum-labeled operators in Eq. (2) use \([a_{\mathbf p}]=[E]^{-3/2}\); the \([E]^{\pm1/2}\) symbol-table convention applies to discrete box modes.
6. Anyons in 2+1D, with braid-group exchange, do not contradict a dichotomy specific to 3+1D.
7. The proof does not rigorously cover interacting 4D QFT in general; perturbative arguments are used where the axiomatic result does not apply.
8. The metric signature is \((-,+,+,+)\). Inner products from sources using \((+,-,-,-)\) require a sign flip.

## 6. Visual Representation
![Pauli Exclusion Principle and the Spin-Statistics Theorem](../images/gemini_20270101004651_0.webp)

## 7. Related Concepts
- Fermi–Dirac statistics
- Bose–Einstein statistics
- Microcausality and locality in relativistic QFT
- Wightman axioms
- Parastatistics and internal degrees of freedom
- Anyons and braid-group statistics in 2+1D
- Fermi energy and degeneracy pressure
- Atomic shell structure
- White-dwarf stability

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** Pauli Exclusion Principle and the Spin–Statistics Theorem  
**Math Score:** 4/4  
**Math Status:** [MATH_PROVEN]  
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=1; UNDECIDABLE=7; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=0

*(Note on CLAIM_MISMATCH: my first `verify_claim` run flagged ε_F as mismatched because I passed the expression in joules without converting to eV; re-running with the e→eV division yields 7.0328 eV vs claimed 7.03 eV — CLAIM_VERIFIED. This was an artifact of my query, not of the report.)*

### Conventions & Validity Audit
The report contains both required sections (`### Conventions & Symbol Table` and `### Validity Domain & Claim Scope`). Audit findings:
- **Unit basis:** Correctly dual-declared — natural units (ħ = c = k_B = 1) for field-theoretic equations, SI explicitly declared for laboratory observables (ε_F in eV, n_e in m⁻³). No mixing errors.
- **Metric signature:** (−,+,+,+) declared, with an explicit note that (+,−,−,−) axiomatic-QFT sources require a sign flip in inner products. Compliant with the crew baseline.
- **Planck mass:** Not invoked (appropriate for this concept); the statement M_Pl = (8πG)^(−1/2) = 2.435×10¹⁸ GeV ≠ m_Pl = G^(−1/2) = 1.221×10¹⁹ GeV is quoted correctly should it be needed.
- **Symbol table:** 18 symbols declared with dimensions; the key ambiguous letters (β, P, θ, E, n_e, ε_F) are all disambiguated. Note: the table's a_α ∼ [E]^(±1/2) applies to discrete box-mode operators; the continuum (momentum-labeled) commutators in Eq. (2) require [a_p] = [E]^(−3/2) — a normalization-convention distinction, not an error (see below).
- **Validity scope:** Correctly tagged [GENERAL] (3+1D Wightman axioms: Lorentz invariance, positivity, locality, positive energy) vs [MODEL-DEPENDENT] (anyons in 2+1D/braid group B_N; Greenberg quon algebra |q|<1; Ignatiev–Klapdor phenomenological PEP-violation model). Framing hygiene is exemplary — the report explicitly warns that Borexino's 10⁻⁶⁰ is model-derived and VIP-2's 3.4×10⁻²⁹ is the model-robust direct bound.

### Equations Extracted
11 core relations were audited (the pre-check extracted 33 relational statements overall; all reduce to these structures):
1. Ψ(x₁,…,x_N) = (−1)^P Ψ(x_{P(1)},…,x_{P(N)}), P ∈ S_N
2. [a_{pσ}, a†_{p′σ′}] = (2π)³ δ³(p−p′) δσσ′ (bosons)
3. {a_{pσ}, a†_{p′σ′}} = (2π)³ δ³(p−p′) δσσ′ (fermions)
4. [φ_s(x), φ_s(y)] = 0 for (x−y)² < 0
5. Two-point function: ⟨0|φ(x)φ(y)|0⟩ = ∫ d³p/(2π)³ 2E_p [e^{−ip·(x−y)}θ(+t) + e^{+ip·(x−y)}θ(−t)] 𝒫_s
6. ε_F = ħ²(3π²n_e)^{2/3}/2m_e = 7.03 eV (Cu, n_e = 8.47×10²⁸ m⁻³)
7. N_X ≥ ½β² N_new · (1/10) · N_int
8. β²/2 ≤ 3ΔN_X/6.0×10³⁰ = 3.4×10⁻²⁹ (VIP-2, 99.7% C.L.)
9. Quon algebra: a_i a_j† − q a_j† a_i = δ_ij, |q| < 1
10. Anyonic exchange: Ψ(…,r_i,…,r_j,…) = e^{iθ} Ψ(…,r_j,…,r_i,…), θ ∈ [0,2π)
11. Spinor rotation phase: e^{i2πs} = −1 for s = 1/2

### Dimensional Consistency
Tool run (with Symbol Table passed as `symbol_dimensions_json`): CONSISTENT=3, DIMENSION_FLAG=1, UNDECIDABLE=7, INCONSISTENT=0.

- **ε_F = ħ²(3π²n_e)^{2/3}/2m_e** — **CONSISTENT** [E]¹ both sides (n_e[E]³ → n_e^{2/3}[E]²; ħ²/m_e in natural units contributes [E]⁻¹... in SI the explicit check below confirms). ✓
- **N_X ≥ ½β² N_new·(1/10)·N_int** — **CONSISTENT** (dimensionless event counts). ✓
- **Ψ_anyon = e^{iθ}Ψ** — **CONSISTENT** (dimensionless phase). ✓
- **[φ_s(x), φ_s(y)] = 0** — trivially consistent ([E]² = 0 both sides with [φ_s]=[E]¹); UNDECIDABLE by pattern table, manually cleared. ✓
- **Ψ = (−1)^P Ψ** and **e^{i2πs} = −1** — dimensionless identity relations; manually cleared. ✓
- **Commutator/anticommutator (2π)³δ³(p−p′)** — UNDECIDABLE by tool; manual cross-check: with standard continuum normalization the measure-compatible operators carry [a_p] = [E]^(−3/2), giving LHS [E]⁻³ = RHS δ³(p)[E]⁻³. Internally consistent as a pair (bosonic and fermionic versions identical in form, differing only in bracket type). The Symbol Table's [E]^(±1/2) entries are the discrete box-mode convention where δ³ → Kronecker δ (dimensionless) — a normalization artefact, not an inconsistency. ✓
- **β²/2 ≤ 3ΔN_X/6.0×10³⁰** — dimensionless counts over dimensionless normalization constant; manually cleared. ✓

**Dismissed flag (1):** The two-point function (Eq. 5) was flagged as [E]² vs [E]¹. **Dismissed:** the tool's canonical default mis-assigned the Lorentz-invariant measure d³p/((2π)³·2E_p), which carries [E]³/[E]¹ = [E]², exactly matching the LHS ⟨φ(x)φ(y)⟩ ∼ [E]² for a scalar field of dimension [E]¹. This is the standard textbook result — the mismatch is a tool-default artefact, not a paper error.

### Benchmarks & Limits
- **Fermi energy (worked claim):** Physics Calculator, `verify_claim`: ħ²(3π²n_e)^{2/3}/2m_e/e = **7.0328 eV** vs claimed 7.03 eV — relative error 3.9×10⁻⁴ → **CLAIM_VERIFIED** (within the stated 0.5%).
- **CODATA/PDG benchmarks:** 2 MATCHES — Planck constant h = 6.62607015×10⁻³⁴ J·s (SI exact) and electron mass m_e = 9.1093837015×10⁻³¹ kg, both entering Eq. (6). **BENCHMARK_MATCHES**.
- **VIP-2 limit 3.4×10⁻²⁹ (99.7% C.L.), N_X = 54 ± 67:** consistent with the published VIP-2 electron-level bound; correctly flagged by the report as model-robust, whereas the Borexino ~10⁻⁶⁰ nucleon bound is correctly labeled model-dependent (Ignatiev–Klapdor transition model). No recomputation possible without the full experimental normalization chain — reported as stated, not independently tool-verified.

### Topological Analysis
Topology Classifier: **is_topological = true, structures VALID.** Detected: (i) LIE_GROUP_STRUCTURE — the SU(2) double cover of SO(3,1) underpinning the 2π-rotation spinor phase e^{i2πs} = −1 and the Fierz–Pauli ribbon/double-rotation exchange argument; (ii) LIE_ALGEBRA / representation theory — permutation group S_N representation dichotomy in 3+1D vs braid group B_N in 2+1D (anyons, arbitrary exchange phase q = e^{iθ}), with the Doplicher–Haag–Roberts gauge-equivalence of parastatistics. The report correctly identifies the topological ribbon argument as *heuristic* and the rigorous proof as residing in the Wightman axiomatic framework — an honest and structurally sound treatment.

### Verdict
Score: **4/4** — (1) equations extracted; (2) all equations CONSISTENT (3 tool-verified, 7 UNDECIDABLE-by-pattern-table manually cleared, 1 flag dismissed as a tool-default artefact on the Lorentz-invariant measure); (3) topological structures VALID; (4) numerical benchmarks MATCH (h, m_e) and the ε_F = 7.03 eV worked calculation verifies to 0.04%. No INCONSISTENT, STEP_INVALID, or LIMIT_MISMATCH verdicts.

### Assessment
The report's mathematical content is fully sound: the permutation-symmetry postulate, canonical (anti)commutation relations, microcausality condition, two-point function, and Fermi-energy formula are all dimensionally consistent, and the one dimensional flag raised on the two-point function is a tool-default artefact (the invariant measure d³p/2E_p correctly carries [E]²). The numerical centerpiece ε_F = 7.03 eV for copper verifies to 3.9×10⁻⁴ relative error, and all cited constants match CODATA 2018. The topological structures (SU(2) double cover, S_N vs B_N dichotomy) are valid, and the report's careful separation of the [GENERAL] Wightman-axiom theorem from [MODEL-DEPENDENT] violation searches (VIP-2, quons, anyons) is exemplary scope hygiene — this report earns a Math Score of 4/4 with status [MATH_PROVEN].
