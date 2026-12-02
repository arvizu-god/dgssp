# Style sheet for Paper A (2026-11-02)

One place for notation, terms, tense and rounding while the sections are
drafted. Built from `paper/notes/*.md`. "First note" is the earliest note, by
the date it was first committed, in which the symbol appears (order:
`resource_model` → `instance_family`, `future_work` → `status_after_wp3` →
`status_after_wp4` → `sim_results(.template)` → `status_after_wp6` →
`hw_results` → `zne_theory` → `hw_review_wp7`, `paper_outline` →
`alpha_robustness` → `prompts_steps6-7`).

Where the notes use two symbols for one thing, or one symbol for two things,
the row says **conflict Cn** and §6 lists it. Decisions taken so far are in
§0; the rest of §6 is still open.

## 0. Decisions (Arturo, 2026-11-03)

| Id | Decision | Resolves |
|---|---|---|
| D1 | "Pre-registered" means job 3's committed and pushed pre-registration only. The α = 1 survival test is "the a priori survival test"; the `plan_scales` grid is "the planned grid", chosen before the run. | C17 |
| D2 | λ is the "noise scale factor" (first use), "scale factor" after. Not "fold factor". | C16 |
| D3 | Random guessing is P_u (= M/2ⁿ). Not P_uniform. | C9 |
| D4 | P_sol in equations, "success probability" in words. Not P(solution), P(sol), P_hw, P_pred (write P_sol^hw, P_sol^pred if both are needed). | C10 |
| D5 | The exponential's amplitude is A: P_sol(λ) = P_u + A e^{−cλ}. Liu–Cai's sampling overhead Σ\|α_i\| becomes γ (per string γ_z). `zne_theory.md` changed to match (2026-11-03). | C1 (amplitude only), C2 |
| D6 | The discarded, unpushed plan of 2026-10-29 is not mentioned: nothing in the repository records it. | — |
| D7 | The push time of `198346d` is not known. Methods states the commit time (2026-10-30 04:48:44 UTC; 2026-10-29 local), and that the submit script refused to submit unless the commit was on GitHub, so it was pushed before job 3 was created (04:59:01 UTC). No push time is quoted. | — |

### Decisions of 2026-11-30 (Arturo, writing session 2)

| Id | Decision | Resolves |
|---|---|---|
| D8 | **The planner** is the procedure that fixes an instance's planned grid before the simulation campaign (`plan_scales`: predicted signal S_surv^λ (P_ideal − P_u), the candidates in increasing order up to the first one below 3 shot-noise SE at 8192 shots, thinned to 3 points). **The fallback grid** {1, 1.5, 2} replaces the planned grid where fewer than two candidates pass. **The planned run** is the run of all 463 instances with grid = planned, on a planned grid or the fallback grid. Defined once in Methods §5.3; Section 6 uses the three terms without redefining them. | prompt_s2_ch6 D1 |
| D9 | **P_rep** is the reported value: P_ZNE when the fit is resolved and identifiable, else P_1 (the λ = 1 value), marked as not extrapolated. | prompt_s2_ch6 D2 |
| D10 | **Recovery** R = (P_rep − P_1)/(P_ideal − P_1), exact ideal, instances with signal; defined once, in §6.2 (Eq. recovery). | C18 (prompt_s2_ch6 D3) |
| D11 | The survival estimate is **S_surv** (macro `\Ssurv` in main.tex); family S and the record prefix `S-…` keep the letter S (the Zenodo data use it). | C5 (prompt_s2_ch6 D4) |

### Decisions of 2026-12-01 (writing session 5, prompt_s5_ch34 H2, H3)

| Id | Decision | Resolves |
|---|---|---|
| D12 | Gate counts: **N_2q** and **N_1q** are the physical two- and single-qubit gates of a transpiled circuit (virtual Z rotations excluded); **N_2q^ref(n, b, r)** = r[4b(b−1) + 4n₊b + g(b) + g(n)] is the ancilla-free reference count (Eq. n2q-ref). S_surv = (1 − ε₂)^{N_2q}(1 − ε₁)^{N_1q} (Eq. ssurv). Replaces n₂, n₁ and #2Q(n, b, r), which read as the item count n. **g(w)** is the CX count of a width-w MCZ in the reference (Eq. gw); f(k) does not appear in the paper (C7). | Methods N_{2q} TODO; C7 (f(k)) |
| D13 | Sect. 3 writes **a₋** and **a₊** for the sums of the negative and positive items (code: sum_neg, sum_pos), not S₋, S₊ (D11), and **t̃** = T + ω for the encoded target (Fig. 1's O_t̃). | — |

The notes before 2026-11-03 keep their own symbols (P_uniform, P(solution));
the rules above govern the manuscript.

## 1. Notation

| Symbol | Meaning | First note |
|---|---|---|
| n | number of items = index-register width | `resource_model.md` §0 |
| b | sum-register width, guard bit included (code: `n_sum`) | `resource_model.md` §0 (C1, C11) |
| 2^b | modulus of the phase adder | `resource_model.md` §0 |
| a_k | item k; ã_k = a_k mod 2^b | `resource_model.md` §0 (C7) |
| n₊ | number of items with ã_k ≠ 0 | `resource_model.md` §0 |
| ω | offset mod 2^b (offset = −Σ negative items) | `resource_model.md` §0 |
| z | number of zero bits of the encoded target | `resource_model.md` §0 (C6) |
| v₂(x) | 2-adic valuation | `resource_model.md` §0 |
| r | Grover iterations | `resource_model.md` §0 (C4) |
| r_opt(n, M) | ⌊π / (4 arcsin √(M/2ⁿ))⌋, at least 1 | `resource_model.md` §8 |
| M | number of exact solutions; classes 0, 1, 2, 3+ | `resource_model.md` §0 (C14) |
| N | 2ⁿ (used as M/N) | `instance_family.md` §2.3 |
| θ | arcsin √(M/N) | `instance_family.md` §2.3 |
| a_max(n) | ⌊15/n⌋, item magnitude bound | `instance_family.md` §1.2 |
| g(w) | 2Q cost of the reference MCZ of width w | `resource_model.md` §5.2 |
| f(k) | CX cost of the reference MCX with k controls; notes only, not in the paper (D12) | `resource_model.md` §5.2 (C7) |
| N_2q^ref(n, b, r) | two-qubit count in the pinned reference (D12; notes: #2Q(n, b, r)) | `resource_model.md` §8 |
| N_2q, N_1q | physical two- and single-qubit gates of a transpiled circuit, virtual Z excluded (D12) | Methods §5.3; §4.4 |
| a₋, a₊ | sums of the negative and positive items (D13; code: sum_neg, sum_pos) | `encoding.py` |
| t̃ | encoded target T + ω (D13) | Fig. 1 |
| S_surv | survival estimate (1 − ε₂)^{N_2q}(1 − ε₁)^{N_1q}; `\Ssurv` (D11, D12; notes: S) | `resource_model.md` §10 (C5, resolved) |
| ε₁, ε₂ | median 1Q and 2Q gate errors of a calibration | `resource_model.md` §10 |
| P_est | S_surv·P_ideal + (1 − S_surv)·P_u | `instance_family.md` §2.2 |
| P_sol | success probability: the output is a solution (D4; notes: P(solution)) | `status_after_wp4.md` |
| P_ideal | noiseless P_sol | `future_work.md` |
| P_u | M/2ⁿ, random guessing (D3; notes: P_uniform) | `instance_family.md` §2.2 |
| P_1 | observed P_sol at λ = 1 (P_i with λ_i = 1) | Methods §5.4 |
| P_ZNE | zero-noise value of the fit, P_u + A | Methods §5.4 |
| P_rep | reported value: P_ZNE if resolved and identifiable, else P_1 (D9) | Methods §5.5, §6.2 |
| R | recovery, (P_rep − P_1)/(P_ideal − P_1), exact ideal (D10) | §6.2 Eq. recovery |
| λ | noise scale factor, realised by folding (D2) | `status_after_wp3.md` |
| c | decay rate in P_sol(λ) = P_u + A e^{−cλ} | `zne_theory.md` §1 |
| A | amplitude of that exponential (D5) | `paper_outline.md` §5 item 4 |
| c_max | rate cap, 10 (`EXP_RATE_MAX`) | `zne_theory.md` §4 |
| κ | λ₁/(λ₂ − λ₁) in the two-point error formula | `zne_theory.md` §2 |
| Δ, Δ* | step λ₂ − 1 and its SE-optimal value (≈ 1.109/c) | `zne_theory.md` §3 (C8) |
| SE_boot | bootstrap standard error, (hi − lo)/3.92, unclipped | `hw_results.md` §9.2 |
| SE_formula | delta-method SE at the observed points | `hw_results.md` §9.2 |
| SE_pred | delta-method SE at the predicted points | `zne_theory.md` §7 |
| B | bootstrap replicas | `hw_results.md` header |
| D_TV | total-variation distance | `status_after_wp4.md` (C12) |
| kept | signal kept, (P − P_u)/(P_ideal − P_u) | `resource_model.md` (word); defined `paper_outline.md` §5 item 2 (C18) |
| α | multiplier on every calibrated error | `status_after_wp6.md` (C3) |
| α̂ | α fitted to job 1, 3.176 [3.074, 3.348] | `status_after_wp6.md` |
| α_r | α fitted to one record's λ = 1 PUB | `hw_results.md` §3 (C3, C4) |
| α̂_2q | α on CZ errors only, 4.055 | `alpha_robustness.md` §1 |
| χ²/dof, χ²_red | reduced chi-squared (both spellings used) | `status_after_wp6.md` |
| z | standard score against a reference | `hw_results.md` (C6) |
| EPLG, LF_100 | IBM error per layered gate; layer fidelity of a 100-qubit chain | `hw_results.md` §9.2; `alpha_robustness.md` §5 |
| K | rotation-truncation level (future work only) | `future_work.md` (C7) |
| Π, Π_z | projector onto the solutions, onto string z | `zne_theory.md` §1 |
| F(λ) | depolarising survival e^{−cλ} | `zne_theory.md` §1 |
| α_i, γ | Liu–Cai linear coefficients and overhead γ = Σ\|α_i\| (D5; γ_z per string) | `zne_theory.md` §0 (C3) |

## 2. Terms

| Term | Use it for | Source |
|---|---|---|
| PUB | one primitive unified bloc: one circuit at one scale with its shots. Not a circuit: one circuit gives several PUBs (folds, drift copy). Count distinct circuits in prose. | `hw_results.md` §1 "PUBs are not circuits" |
| record | one instance (or iteration variant, or pinned layout) and all its PUBs in one job | `hw_results.md` |
| informative scale | a scale ≥ 2 SE above P_u on the ideal's side (rule v2, one-sided) | `sim_results.md` §2 |
| identifiable / identified | at least two informative scales | `paper_outline.md` §5 item 5 |
| resolved | every scale informative and the fit identifiable | `paper_outline.md` §5 item 5 |
| resolved interval | the bootstrap interval of a resolved fit, reported clipped to [P_u, 1]. "Resolved" is not "correct": on job 3, 2 of 4 resolved intervals excluded the ideal. An observation (n = 4), never a coverage rate. | `hw_results.md` §9.2; `paper_outline.md` §1.3 |
| reporting gate | report the extrapolation only if resolved; otherwise the λ = 1 value, flagged | `paper_outline.md` §1.2 |
| pre-registered | job 3 only (D1): committed and pushed in `198346d` before submission. The α = 1 survival test is "a priori"; the `plan_scales` grid is "planned" | `hw_results.md` §9 |
| noise scale factor | λ (D2); "scale factor" after first use; never "fold factor" | `status_after_wp3.md` |
| grids | odd {1,3,5}; odd7 {1,3,5,7}; planned (per instance, often {1,1.5,2}); gentle {1,1.25,1.5}; rule (from `plan_scales_spacing`, {1,2,2.5} on job 3) | `paper_outline.md` §5 item 3; scorecard |
| Clip / Raw | reported value under REPORT_BOUNDS = clip / unclipped fit or bootstrap (error comparisons, values the gate removes) | `prompts_steps6-7.md` "Pre-declared criteria" |
| in-sample / out-of-sample | fitted on these data / predicted before the job | `hw_results.md` §1 |
| post hoc | chosen after seeing job 3; a hypothesis, never a verdict | `hw_results.md` §9.3 |
| job 1, 2, 3 | the three ibm_fez jobs; give the UTC run date, not the folder label | `hw_results.md` header |
| L1, L2 | job 3 records pinned to the circuit job 1 or job 2 sent | `prompts_steps6-7.md` "The design" |
| signal kept vs recovery | kept: fraction of the ideal excess left at λ = 1. Recovery: fraction of the gap (ideal − λ = 1) the reported value closes; exact ideal, defined in §6.2 (D10) | `hw_results.md` §2, §7 ¶1 |
| the planner | the procedure that fixes the planned grid (D8); defined in Methods §5.3 | `sim_campaign.py` |
| fallback grid | {1, 1.5, 2}, used where the planner passes fewer than two candidates (D8) | `sim_campaign.py` PATHOLOGY_GRID |
| the planned run | all 463 instances with grid = planned, on a planned or the fallback grid (D8) | Methods §5.3 |
| with signal / feasible | with signal: P_ideal ≠ P_u (340 instances); feasible: M > 0 (347). The 7 with M = 2^{n−1} are feasible without signal. Name the population of every number. | `sim_per_instance.csv` signal_direction |
| strict / relaxed / raw rule | strict: report P_ZNE only if resolved and identifiable (the reporting gate); relaxed: if identifiable; raw: the fitted value always. §6.3. | `hw_results.md` §7 ¶3 |
| survival estimate | an estimate, optimistic; never "bound" | `hw_results.md` corrections log E |

## 3. Macros

- Every number in the text is a macro: `paper/tex/numbers_auto.tex`
  (generated by `paper/scripts/make_numbers.py`, do not edit) or
  `paper/tex/numbers_manual.tex` (hand-written, from notes only). Write
  `\AlphaHatAll{}` so the following space survives.
- Letters only. Record stems: `NTwo` P-n2-M1-11, `NThree` P-n3-M1-17,
  `NThreeROne` P-n3-M1-17_r1, `NThreeRThree` P-n3-M1-17_r3, `NThreeMTwo`
  P-n3-M2-17, `NFour` P-n4-M1-10, `NFourROne`/`RTwo`/`RFour` its sweep
  variants, `NFourMTwo` P-n4-M2-02, `SignedNFour` S-n4-g1-M2-00, `NTwoMTwo`
  P-n2-M2-03, `NTwoMZero`/`NThreeMZero`/`NFourMZero` the M = 0 records;
  `LOne`/`LTwo` the job-3 layouts. Prefix `JobOne`/`JobTwo`/`JobThree` for
  per-job values, `Q<n>` for scorecard questions, `Sim` for simulation.
- ZNE: `...ZneClip`, `...ZneClipLo`, `...ZneClipHi` are reported values;
  `...ZneRaw`, `...ZneRawHi`, `...SeBootRaw` are unclipped. Never one macro
  for both.
- Where a value exists on two calibrations, the name says which:
  `...ExecCal` / `...PlanCal`.

## 4. Tense and voice

- First person plural, active: "we ran", "we report".
- Past tense for what was done and what a job showed ("the gentle grid
  resolved all three M = 1 records"). Present tense for definitions, for what
  a figure or table shows, and for statements that stay true ("the gate
  reports the λ = 1 value when…").
- Pre-registered results: state the verdict in the scorecard's words (held,
  not held, indistinguishable, confirmed, not reproducible, does not reach)
  before any number, and quote §1 results of `hw_results.md` only with §9.1
  beside them.
- Post hoc material is labelled "post hoc" in the sentence that introduces it.
- Hedges the notes settled: "to our knowledge" for the novelty claim;
  "detectable but useless for search" for n = 4; "consistent, in-sample" for
  the survival band at α̂; "estimate", not "bound", for S; "for these
  instances the grid decided". No "advantage" or "speedup".

## 5. Rounding

The macro carries the rounding; the text never re-rounds a macro.

- Rounding is half-up on the stored value first rounded to 9 decimals (so a
  stored 3.1759999999997603 is 3.18 and 3.176).
- Probabilities, P(solution), kept, D_TV, deviations, RMS: 3 decimals.
  Intervals at the precision of their point value. Exact fractions (simplex
  D_TV 0.875, 0.9375) at 4 decimals.
- Percentages: integers (`...Pct`); one decimal only below 10 %
  (`...PctTenths`).
- α̂ and α̂_2q: 2 decimals in prose (3.18 [3.07, 3.35]); 3 decimals where the
  value used for a prediction is meant (Methods, pre-registration: 3.176,
  4.055). α_r: 2 decimals. Q6 shifts: 3 decimals, as the scorecard.
- χ²/dof: as the macro carries it (2 decimals for the scorecard and the α
  fit; 1 decimal for the λ-subset fits and the residual fit).
- z and σ: 1 decimal. Error-formula ratios: 3 decimals.
- Counts exact; "k of n". QPU seconds as charged (integers); estimates to
  0.1 s. Thousands with a thin space (12 288).
- Signed quantities (hardware − model, residuals, changes) carry an explicit
  sign.
- Times in UTC, HH:MM; dates ISO 8601; the run date, never the folder label.

## 6. Conflicts

Each lists the notes involved. Resolved ones say so; the others are open.

- **C1 `b`** (amplitude resolved by D5; `b` stays the register width): sum-register width (`resource_model.md`, `instance_family.md`,
  outline §3) and the exponential's amplitude in `zne_theory.md` §7.4
  ("P(λ) = P_u + b e^{−cλ}"). The outline writes the amplitude as `A`.
- **C2 `A`** (resolved, D5): the exponential's amplitude (outline §5 item 4) and Liu–Cai's
  overhead A = Σ|α_i| and per-string A_z (`zne_theory.md` §0, §5).
- **C3 `α`**: the noise multiplier (α̂, α_r, α̂_2q; `status_after_wp6.md` on),
  the effective exponents "~ b^α" (`resource_model.md` §10, with β for n),
  and Liu–Cai's coefficients α_i (`zne_theory.md` §0).
- **C4 `r`**: Grover iterations, and the record index in α_r
  (`hw_results.md` §3, `alpha_robustness.md`, scorecard). "α_r" reads as "α
  at r iterations".
- **C5 `S`** (resolved, D11: S_surv): the survival estimate (`resource_model.md` §10), and family S
  (signed instances, `instance_family.md` §1.1) with the record prefix
  `S-n4-…`.
- **C6 `z`**: zero bits of the target (`resource_model.md` §0, §5) and the
  z-score (`hw_results.md` and later).
- **C7 `k`/`K`**: controls of the reference MCX, f(k) (`resource_model.md`
  §5.2); the σ multiplier in `plan_scales` (k = 2, k = 3; `hw_results.md` §3,
  `zne_theory.md` §7.5); the item index a_k (`resource_model.md` §0); the
  truncation level K (`future_work.md`).
- **C8 `Δ`**: the fold step λ₂ − 1 and Δ* (`zne_theory.md` §3, §7.1), Δχ²
  (`alpha_robustness.md` §1), and ΔCP / Δ2Q for the guard bit
  (`resource_model.md` §7).
- **C9 `P_u` vs `P_uniform`** (resolved, D3): same quantity. P_uniform in
  `instance_family.md`, `sim_results.md`, `hw_results.md` §1–§8; P_u in
  `zne_theory.md`, `paper_outline.md` §5, `prompts_steps6-7.md`,
  `hw_results.md` §9.
- **C10 P(solution) / P(sol) / P_sol / P_hw, P_pred** (resolved, D4): same quantity in
  `status_after_wp4.md`, `hw_results.md`, `status_after_wp6.md`,
  `prompts_steps6-7.md` (Q1, Q7 rules).
- **C11 code names**: `n_sum` and `n_ind` (`resource_model.md` §0,
  `instance_family.md` §1.2) for b and n.
- **C12 D_TV vs TV**: `zne_theory.md` §0 writes TV (Liu–Cai's bound), every
  other note D_TV.
- **C13 `n` as a sample size**: n is the item count, but the notes also write
  "n = 4" for numbers of fits, records and instances (`zne_theory.md` §7.4,
  §7.5; `paper_outline.md` §1.3 "(n = 4)"; `alpha_robustness.md` §2 "(n)").
- **C14 M class "3+"**: `instance_family.md` §1.3 writes 3+; the instance
  ids write `M3p` (`P-n6-M3p-00`, `zne_theory.md` §7.4).
- **C15 `λ` vs `lambda`**: the generated `sim_results.md` and
  `status_after_wp4.md` write "lambda"; every other note λ.
- **C16 the name for λ** (resolved, D2): "scale", "scale factor" (`paper_outline.md` §1.4),
  "noise scale" (`wp5_cloud_brief.md`, `prompts_steps2-5.md`). The writing
  brief says "fold factor", which no note uses.
- **C17 "pre-registered"** (resolved, D1) means three different things:
  (a) the WP2 survival test at α = 1 ("this was the pre-registered test",
  `hw_results.md` §3; `hw_review_wp7.md` §2 D);
  (b) the WP4 scale grid chosen by `plan_scales` before simulation
  ("pre-registers the scale grid", `status_after_wp4.md`; "keep the
  pre-registered rule", `hw_results.md` §7 ¶3);
  (c) job 3's committed and pushed pre-registration (`198346d`,
  `hw_results.md` §9). Only (c) has a public timestamp.
- **C18 kept / survival / recovery** (resolved, D10): "kept" is (P − P_u)/(P_ideal − P_u)
  (outline §5 item 2) and also e^{−c} (`zne_theory.md` §1); "recovery" uses
  the sampled ideal (`aggregate.py`, 0.90 at n = 3) or the exact P_ideal
  (0.886) (`hw_results.md` §7 ¶1).
- **C19 day vs job**: "day 1/2/3" and "job 1/2/3" are used interchangeably;
  job 1 ran on 2026-10-26 UTC, folder label 2026-10-25 (`hw_results.md`
  header).
- **C20 rounding of the same stored value**: α_r of P-n2-M1-11 on day 1
  (stored 3.024999…) is 3.03 in `alpha_robustness.md` §4 and 3.02 in the
  scorecard and §7; its day-3 change (−0.675) is −0.67 in the notes, −0.68
  half-up; the simplex D_TV 0.9375 is 0.937 (`hw_results.md` §2) and 0.94
  (`hw_review_wp7.md`). The macros follow §5 (3.03, −0.68, 0.9375).
