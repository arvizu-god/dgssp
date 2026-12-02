# Status after writing session 3 (Section 7, Hardware results), 2026-11-30

Section 7 is drafted in full (7.1–7.5) in `paper/tex/sections/hardware.tex`.
Decisions E1–E6 of `paper/prompt_s3_ch7.md` are applied. Nothing is committed.

**Session 2 was not committed before this session started** (the prompt asked
for it). So there are two patches: one cumulative against HEAD (`5a32a0b`,
sessions 2 and 3) and one with session 3 alone, against a snapshot of the
working tree taken at the start (`git stash create`, object `f148a34`; no ref
or branch was touched).

Clean build (`latexmk -C`, then `latexmk -pdf`, in a scratch copy because a
PDF viewer held `paper/tex/main.pdf`): 0 errors, 0 overfull boxes, 0 undefined
references, 0 multiply defined labels; only the four TODO-verify citations are
undefined. The two older appendix warnings remain (family_table float too tall
by 44.7 pt; duplicate hyperref id `table.1`). `make_numbers.py --check` passes
(752 macros). Tests: `test_paper_plotting.py`, `test_paper_hw_aggregate.py`,
`test_paper_sim_campaign.py`, `test_paper_alpha_robustness.py`: 87 passed.
The PDF is in `paper/tex/main.pdf` and `Claude outputs/main_s3_ch7.pdf`.

**Cuts applied (Arturo, 2026-11-30).** All eight moves proposed in §7 were
made; each removed sentence stays in hardware.tex as a `% Cut for the word
budget` comment with its macros, for the supplement. Prose is now 1 614 words
(was 1 782). Sections 7.2–7.5 below describe the text before the cuts; what
left the main text is: the null control (7.1), Q9, P-n2-M1-11_L2, job 2's
survival non-separation and the α_r depth trend (7.2; one sentence now says
job 3 showed α̂ describes job 1, not the device), the Q4a ratios (7.3), job
2's Mitiq interval (7.4), and the n = 2 M = 0 clause (7.5). Fig. hw-dtv lands
after the Section 8 heading because Sections 8 and 9 are still empty stubs;
recheck placement once Section 8 has text.

## 1. What Section 7 now claims

Every reference value is the exact ideal; every flag is rule v2; job-3 grid
values come only from the per-grid fits (`hw_grids_2026-10-29.json`, Table 6,
scorecard), never from the pooled per-record fits of
`hw_summary_2026-10-29.json` (TRAP 2: there P-n3-M1-17_L1 is "identified, not
resolved" over five points, while its gentle-grid fit alone is resolved).

- **Opening.** Three jobs; job 1 the job of record (subset + sweeps, odd grid);
  job 2 four records with n ≤ 3 on the gentle grid; job 3 pre-registered,
  pinned circuits.
- **7.1.** Best cases (shallowest instance per cell). Kept: 0.466 at n = 2
  (0.600 [0.586, 0.614] vs P_u 0.250); 0.101–0.292 at n = 3 (112–350 2Q); at
  most 0.021 at n = 4, r_opt (3.6σ, 3.1σ; S-n4 1.2σ): "detectable but useless
  for search". Null control 0.494 vs 0.500. Sweep: highest at r = 1 at both n;
  P-n4-M1-10 at r = 4 contains P_u. One pointer to Sect. 6.7. Drift: every job
  within shot noise (largest |z| 1.76; Appendix nulls).
- **7.2.** Scorecard verdicts first, in its words: Q1 "not held" (3 of 3 out of
  sample, RMS 0.212, largest 0.350; 1 of 5 fitted, RMS 0.046), Q2
  "indistinguishable" (0.212 vs 0.214), Q6 "not reproducible" (8.04, shifts
  −0.589 / −0.572), Q9 not reproduced (reported, not tested). Then job 1: the
  execution-calibration model overstated P_sol on all 11 distinct circuits
  (−0.18) and all 4 of job 2 (−0.28); α̂ = 3.18 [3.07, 3.35], in-sample, λ = 1
  and λ = 3 alone 3.18 / 3.21. Job 2 prediction (made before, public after):
  RMS 0.058, 0.027 without P-n3-M2-17. P-n3-M2-17: at random on job 2 (12.8σ
  below job 1); Q7 "L2 random, L1 fine" with the pre-registered sentence; the
  failure reached P-n2-M1-11_L2 on job 3 (0.260 vs 0.610 predicted). A priori
  survival test: about twice too far out (233–350 vs 71–194; 7 of 11); at α̂
  10 of 11, consistent, in-sample, weak (any threshold in (112, 194]); job 2
  3 of 4 for both. α̂ is not a device constant; α_r trend −0.09 [−0.30, +0.12]
  per 100 2Q, χ²/dof 8.15. Post hoc paragraph (E5): the 4 records below
  prediction are the only ones on qubits 90–92; couplers' CZ 0.0022, 0.0019,
  0.0028 vs median 0.0024; Q6 would be 1.36; no further job tests it.
- **7.3.** Q3 first ("confirmed": same circuit, job, shots; odd "identified,
  not resolved", gentle "resolved", 0.659 [0.521, 0.839] vs 0.945). Jobs 1–2
  (Table 5): odd grid resolved only P-n2-M1-11 (0.953 [0.890, 1.000]); for
  n ≥ 3, 18 of 20 folded points at P_u (pointer to Methods), the two
  exceptions are the only identifiable fits. Gentle grid resolved every M = 1
  record; job 2 also changed shots, layout, transpilation (TRAP 9). Q4a held
  (1.023, 1.009, 1.042); Q4c held (rule 0.934 [0.895, 0.975], gentle 0.940
  [0.871, 1.000], ratio 1.875 vs 1.739). Q5 4 of 6; Q8 "does not reach".
  Recovery R on the 8 resolved fits 0.592–0.945 (recounted, exact ideal,
  clipped P_rep). Intervals: 4 of 4 (jobs 1–2), 2 of 4 (job 3); counts, not
  coverage rates; pointer to Sect. 6.2.
- **7.4.** Mitiq on the same counts: within 0.027 where we resolve. Where we
  decline, its floor (TRAP 1): job 1 P-n3-M2-17 points 0.243, 0.243 < 0.250 →
  3.547 [0.457, 4.100]; job 2 every point at or below P_u → 0.239, interval
  about [−1.1×10⁷, 1.4×10⁵]. Our raw fit: P-n4-M2-02 (the one relaxed-rule
  addition, Sect. 6.3 pointer) is the cap, 376.6; identified on one λ = 5
  point at z = 2.8, χ²/dof 8.4; about 0.5 false informative points expected;
  the gate has no goodness-of-fit test. P-n3-M2-17's 2275.0 is the cap too.
- **7.5.** Resolved fits of jobs 1–2: D_TV 0.354–0.698 → 0.047–0.157. Coin
  toss on the 11 unresolved records with signal of jobs 1–2 (5 lower, 6
  higher, up to 0.998); job 3 not recounted (TRAP 13). M = 0 (Fig. hw-dtv):
  0.021 → 0.748 / 0.8750 (n = 3), 0.035 → 0.811 / 0.9375 (n = 4), 0.020 →
  0.029 (n = 2); simplex = one string at n = 3, 4 (D_TV = 1 − 2⁻ⁿ); mechanism
  by pointer to Sect. 6.5.

All six forward pointers of Sect. 6 are honoured (6.1 → 7.3, 6.2 → 7.3,
6.3 → 7.4, 6.5 → 7.5 and Fig. hw-dtv, 6.6 → 7.4, 6.7 → 7.1 and Fig. hw-sweep).
Methods' promises: best cases (7.1), exact ideal (src comments), 18 of 20 by
pointer (7.3), rule v2 not repeated, pointwise on the hardware records with
folded points (7.5), Mitiq fit-only with its floor (7.4), execution vs plan
calibration (7.2), in-sample / made before but public after / pre-registered
(7.2).

## 2. Figures and tables (E1–E4)

- **E3 labels** (`make_figures.py`): `P(solution)` → `P_sol` (6 labels),
  `P_unif` → `P_u` (3), "noise scale λ" → "scale factor λ" (2), "Simulation,
  WP5" → "Simulation", the kept y label of fig_hw_signal in P_sol / P_u.
  `alpha_robustness.py`: exponent label `ln S` → `ln S_surv` (the s2 note said
  this was done; it was not). All figures regenerated (`--set sim`, `--set hw`,
  alpha_robustness `--figure-only`) and looked at.
- **fig_hw_dtv redrawn** (from existing data): one panel, the M = 0 scatter
  only, simulated instances of the odd grid (job 1's grid) plus the job-1
  M = 0 records. It was the three-panel fig_sim_dtv with hardware added, and
  its scatter mixed the odd, odd7 and planned rows of `sim_pathology.csv`.
  **fig_sim_dtv** (supplement) now draws the odd and planned rows only (the
  60 odd7 rows are not used, as in Sect. 6.5). A test fixture got its `grid`
  column. TODO(Arturo): confirm the one-panel design.
- **Placement**: fig_hw_signal, fig_hw_zne, fig_hw_dtv at 0.7\textwidth (their
  design width); all Section 7 floats now land inside Section 7.
- **E4 tables** (`hw_aggregate.py` writers only): booktabs, `P_u`, 2Q,
  half-up rounding in `_num` (style §5), P_u at 4 dp when it is an exact
  fraction (0.0625), kept at 3 dp, column groups of the grid table headed by
  the UTC run date (2026-10-26, not the folder label). Table 6's writer drops
  the λ column (grids named in the caption) and shows a not-resolved fit's
  λ = 1 value with a dagger. Regenerated in a scratch copy of `paper/data`
  first: every JSON is identical apart from provenance and the scratch path;
  no file under `paper/data` changed. Three tests updated to the 3-dp kept
  values; one new test for the rounding.
- **Tables 4 and 5 are sideways** (`sidewaystable`, loaded by sn-jnl): the
  generated tables are 425 pt and 470 pt wide at \scriptsize against a 372 pt
  text block. Each takes a page. Alternative if you prefer: drop columns in
  the writers (n and M are in the record names; the Predicted column of
  Table 5 is not used in the prose).
- Jobs 2 and 3 results tables, fig_hw_folding, fig_hw_example,
  fig_hw_grid_samejob, fig_alpha_depth: supplement, not \input.

## 3. New macros

`numbers_auto.tex` (make_numbers.py, 25 new):
`\JobOne{NTwo,NThree,NThreeMTwo,NFour,NFourMTwo}Pu`,
`\JobOneNThreeMTwoLambdaThree`, `\JobOneNThreeMTwoLambdaFive`,
`\JobTwo{NTwo,NThree,NThreeROne}Tv{Raw,Clip}`,
`\SurvivalJobTwoAgreementAlphaOne`, `\SurvivalJobTwoAgreementAlphaHat`,
`\SurvivalJobTwoRecords`, `\PostHocBelowCount`, `\PostHocAboveCount`,
`\PostHocQubit{A,B,C}`, `\PostHocCz{A,B,C}`, `\PostHocCzMedian`.

`numbers_manual.tex` (block "Hardware, Sect. 7", counted from data files):
`\HwResolvedFitsAll` (8), `\HwRecoveryMin` (0.592), `\HwRecoveryMax`
(0.945), `\DriftMaxAbsZ` (1.76).

Not used (kept): `\JobTwoRecovery*` (hw_results.md's own definition; the
recount is `\HwRecovery*`), `\JobTwoAlphaHatDev*` and `\JobTwoRmsAllExecCal*`
(execution-calibration resimulation; the prose uses the prediction made
before the job, `\JobTwoRmsAllPlanCal*`), `\AlphaLooMin/Max` and
`\ExponentSlope*` (now in comments, moved for the budget), `\JobTwoAlphaHatMaxOk`
(TRAP 5).

## 4. Open TODO(Arturo) items

New in hardware.tex:
- C3 (α is the multiplier only here), C4 (α_r is per record, not per r),
  C6 (z as standard score) — comments at 7.2.
- **TRAP 11 vs the repository.** The prompt's "one α describes circuits up to
  about 230 two-qubit gates; deeper circuits keep more signal than it
  predicts" comes from hw_results.md §3. alpha_robustness.md §2 (later, with
  `alpha_robustness.json`) says this holds for the shortcut S_surv^α only:
  the α_r of the full noise model has no resolvable depth trend (slope CI
  contains 0). The repository wins: 7.2 follows alpha_robustness.md. Confirm.
- fig_hw_dtv one-panel design (§2).
- The Q7 sentence is quoted verbatim and says "day-2" (C19); a comment says
  it is job 2.

Carried over unchanged: methods.tex C7, C14, x vs z, F_cl, N_{2q}, record-name
macro, P_1, k vs C7, \AlphaFitSimSeed grouping, α_r subscript, runtime
twirling citation, rule-grid survival wording; simulation.tex TRAP-1
cross-tab note.

## 5. Unverified citations

No new ones. Still undefined: `TODO-verify-sabre`, `TODO-verify-duchi2008`,
`TODO-verify-qiskit-aer`, `TODO-verify-qiskit` (all in Methods).

## 6. Claims that still need evidence

- "about 0.5 falsely informative points expected" (7.4) assumes independent
  Gaussian points: 20 × P(Z ≥ 2) = 0.455.
- "overstated P_sol on all 11 distinct circuits … all 4 of job 2" (7.2) rests
  on claims_check R10a/R10b and hw_results.md §1; no per-circuit table is in
  the main text (Appendix hw-pubs is a stub).
- The post hoc coupler CZ errors are from job 3's execution calibration; the
  T2 of qubit 91 (24–26 μs on all three days, `hw_crossjob.json`) is lower
  than its neighbours' and is not mentioned. It would be another post hoc
  observation; left out on purpose.
- "about twice too far out" (7.2) is the notes' summary of 233–350 vs 71–194.

## 7. Word count (prose only; macros and inline math count as one word)

| Part | Before cuts | After cuts |
|---|---|---|
| Opening | 61 | 61 |
| 7.1 Unmitigated and sweep | 254 | 239 |
| 7.2 Device and model | 613 | 512 |
| 7.3 ZNE and the grid | 405 | 385 |
| 7.4 The gate | 272 | 248 |
| 7.5 Pointwise | 177 | 169 |
| **Total** | **1 782** | **1 614** |

The eight moves below were applied (Arturo, 2026-11-30). They saved 168
words, not the ≈ 245 estimated; the section is still about 110 words over the
1 500 outline budget.

Already moved (duplicates of a table, figure or appendix): the sweep's ideal
values (Fig. hw-sweep), the leave-one-out range (Appendix alpha), the
exponent depth trend (supplement), job 2's resolved values except P-n3-M1-17
(Table 5).

**About 280 words over the 1 500 budget, 180 over 1 600.** Proposed further
moves, none changing a verdict (≈ 245 words):

1. 7.2: survival paragraph to two sentences; job 2's "does not separate" to
   the supplement (≈ 35).
2. 7.2: the α_r depth sentence to the supplement, keeping "α̂ is not a
   constant of the device" (≈ 45).
3. 7.2: Q9 clause to the supplement (reported, not tested) (≈ 25).
4. 7.2: P-n2-M1-11_L2 sentence to the supplement (≈ 35) — the outline lists
   it, so this one is your call.
5. 7.3: Q4a/Q4c to one sentence with the Q4c values only (≈ 40).
6. 7.4: job 2's Mitiq interval sentence to the supplement (≈ 30).
7. 7.1: the null-control sentence (Table 4 carries it) (≈ 20).
8. 7.5: the n = 2 M = 0 clause (Fig. hw-dtv shows it) (≈ 12).

## 8. What Sect. 8 (Discussion) and the abstract must build on

- **hw_review_wp7.md §6's abstract sentences are wrong after job 3.** "a
  factor that predicted a second run 43 h later to within 0.05 on three of its
  four instances" cannot stand without Q1 "not held" on job 3 (3 of 3 out of
  sample, RMS 0.212). "kept unsupported extrapolations, such as 3.55 for a
  probability, out" must say 3.547 was Mitiq's value through its floor, and
  our raw fits at the cap (376.6, 2275.0). "recovered the three-item
  instances only with a gentle fold grid" holds (Q3 confirmed), but a
  resolved interval excluded the ideal on 2 of 4 job-3 fits.
- Kept numbers for the abstract: 47 % at n = 2 (`\JobOneNTwoKeptPct`), 10–29 %
  at n = 3, at most 2 % at n = 4 (detectable, useless for search); best cases.
- α̂ = 3.18 [3.07, 3.35] is in-sample for job 1, and job 3 says it is not a
  device constant (Q1, Q6). Discussion options: the post hoc qubit 90–92
  pattern (hypothesis only), EPLG (reported, not tested; supplement), the
  untested readout/idling hypothesis from Sect. 6.2's comment.
- The gate's argument on hardware is the capped tail (376.6, 2275.0) plus
  Mitiq's floored values; it has no goodness-of-fit test (P-n4-M2-02).
- Grid choice: Q3 (same counts) and Q4c (rule grid halves the SE) are the
  pre-registered evidence; Q8 says the gentle grid did not reach n = 4 on
  job 3, with the qubit pattern as a competing post hoc explanation.

## 9. Files

hardware.tex; numbers_auto.tex, numbers_manual.tex, make_numbers.py;
make_figures.py, alpha_robustness.py and all figure PDFs/PNGs; hw_aggregate.py
and the eight regenerated `hw_table_*.tex`; tests/test_paper_hw_aggregate.py,
tests/test_paper_sim_campaign.py; this note. No Methods or Sect. 6 paragraph
was changed; style.md was not changed (no new term).

Patches (figures as binary, `git diff --binary --no-textconv`, new files via
`--no-index`), both checked by applying to a `git archive` export with
`core.autocrlf=false` and comparing every file byte for byte:

- `Claude outputs/paper_s3_ch7_cumulative.patch`: against HEAD `5a32a0b`,
  sessions 2 and 3, including the untracked notes and prompts (44 files).
- `Claude outputs/paper_s3_ch7_only.patch`: session 3 alone, against the
  start-of-session snapshot `f148a34` (29 files).

Line endings: the repository has `core.autocrlf=false` locally but `true` in
the system gitconfig, so apply the patches inside the repository (or with
`git -c core.autocrlf=false apply`). `hw_aggregate.py` writes its tables with
`Path.write_text`, which gives CRLF on Windows; the three job-3 tables were
already CRLF in HEAD and stay so, the other five are LF as in HEAD.
