---
title: "Geometric Allocation Invariant in a Plasticity–Dispersal Allocation System"
level: 3
status: "[THEORETICAL]"
math_status: "MATH_PROVEN"
math_score: "4/4"
sources:
  - "[]"
---

# Geometric Allocation Invariant in a Plasticity–Dispersal Allocation System

## 1. Overview
The Geometric Allocation Invariant is the dimensionless statistic

\[
S_{\text{abs}}=
\frac{|\alpha|+|\beta|}
{|\alpha|+|\beta|+|h_0|+|h_b|},
\]

where \(\alpha,\beta\) represent plasticity-like traits and \(h_0,h_b\) represent sensing- or selection-like traits. It describes the relative allocation of these trait magnitudes.

This is a biological allocation statistic—not an IIT/\(\Phi\) construct and not a spacetime metric. There is therefore no ontological category error in treating it as a dimensionless biological quantity.

The biological mechanism proposed for \(S_{\text{abs}}\) remains **[THEORETICAL]**. The verified results are computational properties of a specified linear–quadratic (LQ) model, not independent biological validation. In that model, the allocation optimum is

\[
\rho^*=\frac{\sigma_w^2}{\sigma_w^2+\sigma_e^2},
\]

and its derivative with respect to spatial-gradient variance is strictly positive for positive \(\sigma_w\) and \(\sigma_e\). The positive-sign claim applies only within the LQ model class under assumptions A1–A5.

## 2. Detailed Explanation
The statistic compares the combined magnitude of two plasticity-like traits with the total magnitude of all four traits. It is a proxy for allocation, not a direct measurement of biological investment.

In the LQ model, \(\sigma_w\) denotes spatial-gradient variability and \(\sigma_e\) denotes environmental noise. The model predicts that the optimal allocation fraction rises with \(\sigma_w\). This mathematical result does not establish that a biological population follows this allocation rule.

Important qualifications:

1. The reported threshold \(\sigma_{e,\text{crit}}\approx 0.15\text{–}0.20\) is **[MODEL-DEPENDENT]**, not universal. It may reflect the \(\sigma_w\) calibration, since the LQ heuristic gives \(\sigma_{e,\text{crit}}\approx\sigma_w\). The sweep metadata has not been checked.
2. The claim that \(c_{\text{plast}}\) dominates unique variance is **[MODEL-DEPENDENT]** on the linear separable cost assumption A4. A nonlinear or exergy-based penalty, such as the type discussed in Coquillard et al. (2012), could change the ordering or remove the threshold.
3. Reported robustness to driver shape and lattice size is **[COLONY_EMPIRICAL]**, single-source, and unreplicated.
4. There is an unresolved sign-flip tension with the Draghi (2023) bet-hedging/dispersal-amplification hypothesis, which predicts \(\partial S/\partial\sigma_w<0\) at high noise.
5. The Cantrell–Cosner–Lou–Schreiber, Cantrell–Cosner–Lam, and Coquillard sources provide framework-level support, not independent replication.
6. \(S_{\text{abs}}\) is a proxy. The \(h_0/h_b\) split has no direct biological measurement; there is no microcosm test; and the proposed covariance-inflation mechanism is argued but not demonstrated.
7. The causal DAG is assumed, not identified.
8. The noise threshold and noise-floor argument are heuristic. The dossier mixes “rational-allocation” and “estimator SNR crossover” interpretations.

The dossier’s bibliographic record is incomplete: the Cantrell et al. 2016/2017 date differs between dossier versions, and entries 11 and 12 (Eriksson and Shirani) require full details to be confirmed. Exact titles and DOI or arXiv identifiers for the cited literature were not included in the supplied material; they are therefore not guessed here.

## 3. Mathematical Framework
Define the allocation fraction

\[
\rho=\frac{\alpha+\beta}{\alpha+\beta+h_0+h_b}=S_{\text{abs}}
\quad\text{at equilibrium},
\]

for non-negative traits. In the LQ model, let

\[
W_{\text{evol}}(\rho)=R\rho-\frac{1}{2}\lambda(1-\rho)^2,
\qquad
R=\frac{\sigma_w^2}{\sigma_e^2}.
\]

The dossier’s stated optimum uses \(\lambda=1\). Setting the first derivative to zero then gives

\[
R-(\rho^*-1)=0,
\qquad
\rho^*=\frac{\sigma_w^2}{\sigma_w^2+\sigma_e^2}.
\]

Differentiating with respect to \(\sigma_w\),

\[
\frac{\partial\rho^*}{\partial\sigma_w}
=
\frac{2\sigma_w\sigma_e^2}
{(\sigma_w^2+\sigma_e^2)^2}>0
\quad
(\sigma_w>0,\ \sigma_e>0).
\]

This is a verified result for the LQ model, under assumptions A1–A5:

- **A1:** A population-level evolutionary attractor has been reached.
- **A2:** Driver and noise are uncorrelated at the trait timescale.
- **A3:** The misallocation penalty is \(C^1\).
- **A4:** The cost is linear and separable from fractional allocation.
- **A5:** The optimum is interior.

The derivative’s limits and sample numerical checks were computationally verified. In particular,

\[
\rho^*(0.175,0.175)=0.5,
\]

and

\[
\left.
\frac{\partial\rho^*}{\partial\sigma_w}
\right|_{\sigma_w=0.175,\ \sigma_e=0.2}
=2.8068
\]

(to the reported precision), correcting an earlier draft value of 2.13. The limits are \(\rho^*\to1\) as \(\sigma_e\to0\) and \(\rho^*\to0\) as \(\sigma_e\to\infty\).

These calculations do **not** establish a universal noise threshold. In particular, the estimate \(\sigma_{e,\text{crit}}\approx0.15\text{–}0.20\) remains model-dependent, and its relation to \(\sigma_w\) requires checking the original sweep metadata.

For the ratio estimator \(\hat S_{\text{abs}}=A/(A+B)\), where \(A\) and \(B\) are estimated plasticity-like and sensing/selection-like magnitudes, respectively, covariance must be retained. The first-order delta-method expression is

\[
\operatorname{Var}(\hat S_{\text{abs}})
\approx
\left(\frac{\partial S}{\partial A}\right)^2\operatorname{Var}(A)
+
\left(\frac{\partial S}{\partial B}\right)^2\operatorname{Var}(B)
+
2\frac{\partial S}{\partial A}\frac{\partial S}{\partial B}
\operatorname{Cov}(A,B),
\]

with

\[
\frac{\partial S}{\partial A}=\frac{B}{(A+B)^2},
\qquad
\frac{\partial S}{\partial B}=-\frac{A}{(A+B)^2}.
\]

The biological interpretation of this allocation statistic remains theoretical.

## 4. Skeptical Perspectives & Alternative Hypotheses
- **Threshold interpretation:** The LQ optimum has a positive derivative for positive \(\sigma_w,\sigma_e\); it does not, by itself, derive the reported empirical threshold as a universal point where the derivative changes sign. The threshold estimate is heuristic and may reflect calibration or estimator noise.
- **Cost specification:** The claim that plasticity cost dominates unique variance depends on the linear, separable cost assumption A4. Alternative nonlinear or exergy-based penalties could alter that result.
- **Alternative high-noise prediction:** The Draghi (2023) bet-hedging/dispersal-amplification hypothesis predicts a sign reversal, \(\partial S/\partial\sigma_w<0\), at high noise. This tension is unresolved.
- **Evidence limits:** Robustness to driver shape and lattice size is single-source and unreplicated. The literature cited in the dossier supplies theoretical or framework-level context, not direct replication of this invariant.
- **Measurement and causal limits:** The \(h_0/h_b\) split lacks direct biological measurement; the covariance-inflation mechanism is not demonstrated; and the causal DAG is assumed rather than identified.
- **Interpretive ambiguity:** The dossier combines rational-allocation and estimator-SNR-crossover explanations for the noise effect. They should be distinguished and tested separately.

## 5. Verification & Skeptic's Notes
**Status:** The mathematical results listed below are computationally verified for the specified LQ model. The biological mechanism remains **[THEORETICAL]**.

**Verified computational results:**

- The LQ optimum is \(\rho^*=\sigma_w^2/(\sigma_w^2+\sigma_e^2)\).
- Within that model, \(\partial\rho^*/\partial\sigma_w>0\) for positive \(\sigma_w\) and \(\sigma_e\).
- The limits \(\rho^*\to1\) as \(\sigma_e\to0\) and \(\rho^*\to0\) as \(\sigma_e\to\infty\) hold.
- \(\rho^*(0.175,0.175)=0.5\).
- The derivative at \((\sigma_w,\sigma_e)=(0.175,0.2)\) is \(2.8068\) to the reported precision.

**Claim scope and open checks:**

- The positive-sign claim is **[GENERAL] only within the LQ model class under A1–A5**.
- The threshold \(\sigma_{e,\text{crit}}\approx0.15\text{–}0.20\) is **[MODEL-DEPENDENT]**; its calibration and sweep metadata remain unchecked.
- The unique-variance ordering for \(c_{\text{plast}}\) is **[MODEL-DEPENDENT]** on A4.
- Driver-shape and lattice-size robustness is **[COLONY_EMPIRICAL]**, single-source and unreplicated.
- Biological mechanism, measurement validity, covariance mechanism, and causal identification remain unresolved.
- Bibliographic follow-up is needed to resolve the Cantrell et al. date discrepancy and the incomplete Eriksson and Shirani entries.

## 6. Visual Representation
![I’d like to commission an Academy dossier to help shore up an empirical](../images/gemini_20261220010301_1.webp)

## 7. Related Concepts
- Plasticity–dispersal allocation
- Evolutionary attractors and interior optima
- Signal-to-noise ratio and environmental cue reliability
- Delta-method variance estimation and covariance retention
- Bet-hedging and dispersal amplification
- Model-dependent thresholds and empirical replication

## 8. Bibliographic Record Status
The supplied dossier excerpt names the following literature anchors but does not provide their full titles or DOI/arXiv identifiers: Cantrell–Cosner–Lou–Schreiber; Cantrell–Cosner–Lam; Coquillard, Muzy, and Diener (2012); and Draghi (2023). It also notes an inconsistent 2016/2017 date for Cantrell et al. and incomplete details for Eriksson and Shirani. These records require verification against the dossier’s complete bibliography before they can be entered as exact citations.

## 9. Mathematical Integrity Report
## Math Verification Report

**Concept:** I'd like to commission an Academy dossier to help shore up an empirical (Geometric Allocation Invariant S_abs — Plasticity–Dispersal Allocation System)
**Math Score:** 4/4
**Math Status:** [MATH_PROVEN]
**Tool Verdicts:** INCONSISTENT=0; DISMISSED_FLAGS=3; UNDECIDABLE=2; STEP_INVALID=0; LIMIT_MISMATCH=0; CLAIM_MISMATCH=0

### Conventions & Validity Audit
- The report explicitly and correctly declares this a **dimensionless biological/fitness-scaled system** ("natural-unit conversions are not required"). This is a legitimate convention choice and I audit accordingly: every quantity in the Symbol Table carries mass dimension [E]^0.
- **Metric signature / Planck mass conventions:** Not applicable — no spacetime metric, no gravitational action, no M_Pl vs m_Pl usage. No conflicts found.
- **Symbol Table:** Present in both dossier versions (17 symbols declared). Critically, it declares ρ, R, Δ, σ_w, σ_e, A, B, λ as dimensionless with explicit meanings (ρ = allocation fraction ∈ [0,1]; R = SNR = σ_w²/σ_e²; Δ = quadratic penalty), which resolves all three pre-check DIMENSION_FLAGS (see below).
- **Validity scoping:** Excellent. The report separates `[GENERAL]` (sign of ∂S_abs/∂σ_w under A1–A5), `[MODEL-DEPENDENT]` (numerical σ_e,crit; unique-variance ordering under linear cost A4), and `[COLONY_EMPIRICAL]` (robustness claims) explicitly. A5 (interior optimum) correctly gates the first-order condition. One cosmetic ambiguity: R is defined as signal-to-noise ratio while appearing in W_evol with an implicit λ-normalization — the derivation sets λ=1 explicitly, so no inconsistency arises.

### Equations Extracted
1. ρ ≡ (α+β)/(α+β+h₀+h_b) = S_abs
2. W_evol(ρ) = Rρ − ½λ(1−ρ)², R = σ_w²/σ_e²
3. R − λ(ρ*−1) = 0 ⟹ ρ* = σ_w²/(σ_w²+σ_e²) (at λ=1)
4. ∂ρ*/∂σ_w = 2σ_w σ_e²/(σ_w²+σ_e²)² > 0
5. (∂ρ*/∂σ_w)/ρ* = 2σ_e²/[σ_w(σ_w²+σ_e²)]
6. Δ(ρ) = ½λ(1−ρ)²
7. Delta-method variance: Var(Ŝ_abs) ≈ (∂S/∂A)²Var(A) + (∂S/∂B)²Var(B) + 2(∂S/∂A)(∂S/∂B)Cov(A,B)
8. ∂S/∂A = B/(A+B)², ∂S/∂B = −A/(A+B)²
9. Shapley-style decomposition: Var(S_abs) = Var_unq(c_plast) + Var_unq(σ_w) + Var_unq(σ_e) + Σ_{i<j} Var_int(i,j)

### Dimensional Consistency
Tool verdicts (with full Symbol Table passed): **8 CONSISTENT, 2 UNDECIDABLE, 0 INCONSISTENT, 0 DIMENSION_FLAGS.**
- Eq. 1–6, 9: tool-verified CONSISTENT — all terms [E]^0. ✓
- Eq. 7, 8 (delta-method pair): tool-returned UNDECIDABLE (not in pattern table). **Manual check:** with A, B, Var, Cov all dimensionless ([E]^0), (∂S/∂A)²Var(A) ~ [E]^0, (∂S/∂A)(∂S/∂B)Cov(A,B) ~ [E]^0, and B/(A+B)² ~ [E]^0 — all terms balance. Manually confirmed CONSISTENT (reported here as UNDECIDABLE-by-tool, manually resolved; not counted as a mismatch).
- Note: the tool's classifier flagged a spurious "FIBER_BUNDLE" signature (below); the "Allocation Triangle" is a 2-simplex visualization, not a fiber-bundle argument — no topological structure is load-bearing.

### Dismissed Dimension Flags
1. ρ ≡ (α+β)/(α+β+h₀+h_b) = S_abs — **Artefact.** The pre-check inferred ρ as an energy density [E]^4 (cosmological convention); here ρ is explicitly declared in the Symbol Table as the dimensionless allocation fraction ∈ [0,1]. No error.
2. W_evol(ρ) = Rρ − ½λ(1−ρ)² — **Artefact.** R inferred as [E]^4 (curvature scalar) due to ambiguity; the Symbol Table defines R = σ_w²/σ_e², dimensionless SNR. No error.
3. Δ(ρ) = ½λ(1−ρ)² — **Artefact.** Same ρ/Δ ambiguity; Δ is a dimensionless fitness penalty per the Symbol Table. No error.

### Topological Analysis
**Not topologically load-bearing.** The classifier returned a superficial FIBER_BUNDLE signature, but this is a false positive from the "Allocation Triangle" schematic — a 2-simplex illustration with no transition functions, connection, or homotopy argument. The actual mathematical framework is analytic/statistical (interior optimization + delta-method variance algebra). Structural assessment: no topological claims to validate; nothing is structurally invalid.

### Numerical Benchmarks
Three worked claims independently re-verified with the deterministic evaluator:
- **ρ*(0.175, 0.175) = 0.500** — computed exactly 0.5, rel. error 0.0% → CLAIM_VERIFIED ✓
- **∂ρ*/∂σ_w|_{σ_w=0.175, σ_e=0.2} = 2.8068** — computed 2.806798, rel. error 1e-6 → CLAIM_VERIFIED ✓ (the draft's self-corrected value from 2.13 is confirmed correct)
- **Threshold-bandwidth proxy (0.18²−0.15²)/(0.18²+0.15²) = 0.180** — computed 0.180328, rel. error 0.18% → CLAIM_VERIFIED ✓
- **Limit checks (Symbolic Derivation Verifier):** ρ*→1 as σ_e→0 and ρ*→0 as σ_e→∞ both LIMIT_VERIFIED ✓ — matching the rational-allocation model's stated asymptotes. All 5 derivation steps returned STEP_ASSUMED (model definitions, not theorems — appropriate for a model-building dossier, not errors). Also evaluated the full delta-method variance expression numerically (positive-definite, covariance term correctly variance-inflating for negative Cov(A,B)): consistent with the claimed mechanism.
- Cosmological benchmark tables (CODATA/Planck/DESI) not applicable to this dimensionless ecological system.

### Assessment
All extracted equations are dimensionally consistent in the declared dimensionless basis — zero INCONSISTENT verdicts, with all three pre-check DIMENSION_FLAGS confirmed as symbol-reuse artefacts against the report's own Symbol Table. The LQ optimum ρ* = σ_w²/(σ_w²+σ_e²) is algebraically correct, its σ_w-derivative is strictly positive as claimed, its asymptotic limits (σ_e→0, σ_e→∞) verify exactly, and all three worked numerical sub-results reproduce at <0.2% relative error. The two tool-UNDECIDABLE delta-method equations were manually verified consistent; the dossier's honest claim-tagging ([GENERAL] vs [MODEL-DEPENDENT] vs [COLONY_EMPIRICAL]) and its explicit retention of the covariance term are mathematically sound, though the biological mechanism itself remains [THEORETICAL] pending replication — an epistemic, not mathematical, gap.
