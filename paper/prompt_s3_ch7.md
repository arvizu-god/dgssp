# Prompt: writing session 3, Section 7 (Hardware results) in one session (prepared 2026-11-30)

Drafts Section 7 in `paper/tex/sections/hardware.tex` (7.1 to 7.5), with one
review at the end, in the format of `prompt_s2_ch6.md`. Built from
`paper/notes/status_after_s2.md` §10 and from what session 2 found in the
data. Where this prompt and the repository disagree, the repository wins:
say so and follow it. Commit session 2 before starting, so this session's
patch is against a clean HEAD. Paste the block below into a new Claude Code
session at the repository root.

```
PROJECT CONTEXT — Paper A (Draper–Grover Subset Sum on heavy-hex hardware)

I am Arturo Arvizu. I am writing a journal paper for EPJ Quantum Technology
(Springer Nature, sn-jnl, sn-mathphys-num), US English, from my repository
github.com/arvizu-god/dgssp (package dgssp, Qiskit 2.x). The evidence is
frozen: a 463-instance simulation campaign on fake_marrakesh, and three
ibm_fez jobs (the third pre-registered), archived on Zenodo.

Environment: Windows, repo root C:\Users\Arturo Arvizu\python\dgssp. Run
Python as `conda run -n dgssp-paper python ...`. Run latexmk through Git Bash
(MiKTeX's latexmk needs Perl), in paper/tex. If a PDF viewer locks
paper/tex/main.pdf, build in a copy of paper/tex and paper/figures in the
scratchpad and copy the PDF back when the lock is gone.

State at the start of this session:
- Sections 5 (Methods) and 6 (Simulation results) are drafted and committed.
  Section 7 is five headed subsections with notes and no prose:
  sec:hw-unmitigated, sec:hw-model, sec:hw-zne, sec:hw-gate, sec:hw-pointwise.
- Clean build: only four TODO-verify citations undefined. Two older appendix
  warnings (family_table too tall by 45 pt; duplicate hyperref id table.1)
  are not this session's job.
- Read paper/notes/status_after_s2.md first: §10 lists what Section 7 must
  deliver, §5 lists the figure captions that must now carry the removed panel
  titles.

USE THE WRITING SKILL. Load the scientific-prose skill (scientific-prose:
scientific-prose) before writing a line, and follow it for every sentence:
one claim per paragraph, claim first, then the number with its uncertainty
and conditions; no inflated significance, no interpretive -ing tails, no
"rather than"/"not X but Y" unless a real reader holds X, no recap closers,
one name per object, em dashes at most about one per page. Run its self-audit
checklist and its grep on hardware.tex and on every paragraph you change
elsewhere.

Rules:
1. No QPU, no IBM service call, no new analysis. Raw records are never
   edited. Counting or looking up values in existing data files is allowed;
   say so in the macro's source comment. Redrawing a figure or regenerating
   a table from existing data files is allowed (E3, E4).
2. Every number in prose is a macro. Machine-readable source: add it to
   paper/scripts/make_numbers.py and regenerate (run --check afterwards).
   Source only in a .md note, or a count you made from data files: add it to
   paper/tex/numbers_manual.tex with "% src: <file> §<section>" or the
   count's definition. Never estimate. Before adding a macro, grep both
   numbers files: hundreds of hardware macros already exist (JobOne* 175,
   JobTwo* 70, JobThree* 78, Fez* 54, Alpha* 83, Q* scorecard, Prereg*,
   Pointwise*, Survival*). Use them before making new ones. List every new
   macro in the hand-off.
3. Citations: soa-draper-thesis.bib is the main pool, refs.bib holds the
   arXiv entries from the notes. Cite only keys from those two files.
   Anything else: \cite{TODO-verify-<topic>} and list it. Do not stack
   citations.
4. Keep my notation (paper/notes/style.md, including D8–D11 of 2026-11-30)
   and the skill's terminology list. Open conflicts stay as
   "% TODO(Arturo): Cn ..." comments, not resolved silently. Section 7
   touches C3 (α), C4 (α_r vs Grover r), C6 (z-score), C13 (n as a sample
   size), C19 (day vs job: write "job").
5. Prose is about the science. No commit hashes, job IDs, clock times, file
   stamps or "the script wrote X" in the text (Table 3 in Methods carries the
   job IDs and run times). Provenance goes in "% src:" comments only.
6. I commit and push myself. Never commit. Hand back files and a cumulative
   patch.

Working protocol (whole chapter in one go):
- Decisions E1-E6 first, then 7.1, 7.2, 7.3, 7.4, 7.5, then the status note.
  Do not stop between subsections.
- After each subsection: make_numbers.py --check, a latexmk build, the
  skill's grep. Fix what fails before moving on.
- Stop and ask me only if (i) a data file contradicts this prompt in a way
  that changes a claim, or (ii) Section 7 passes about 1 600 words of prose
  and the cut is not obvious. Any other judgment call: make it, leave a
  "% TODO(Arturo): ..." comment, and list it at the end.
- At the end: rebuild from clean (latexmk -C, then latexmk -pdf): 0 errors,
  0 overfull boxes, 0 undefined references, 0 multiply defined labels; only
  TODO-verify citations may be undefined; make_numbers.py --check passes;
  tests/test_paper_plotting.py passes. Report that in one line, then give
  me, outside the LaTeX: (a) open TODO(Arturo) items and new macros,
  (b) unverified citations, (c) claims that still need evidence, (d) prose
  word count of Section 7 per subsection, with proposed supplement moves if
  over budget.
- Write "% src:" after every sentence that carries a number or a claim from
  a file, with a space before the %.
- Record names in prose: \mbox{P-n3-M2-17}, and \_ inside names with an
  underscore (\mbox{P-n3-M1-17\_r1}).

----------------------------------------------------------------

DECISIONS (defaults; I may override at review). Apply these first.

E1 Figures in the main text: fig_hw_signal (signal kept vs 2Q count),
   fig_hw_zne (ours vs Mitiq per record), fig_hw_sweep (sweep, simulation
   and hardware), fig_hw_dtv (pointwise distances, M = 0 simulation and
   hardware). fig_hw_folding and fig_hw_example go to the supplement.
   fig_hw_grid_samejob: supplement; the same-job grid table carries Q3.
   Captions: \label{fig:hw-...}; each says job(s), grid(s), shots per PUB,
   and what the removed panel titles said (status_after_s2.md §5).
E2 Tables in the main text: Table 4 = job 1 results (hw_table_results.tex,
   the job of record); Table 5 = odd vs gentle grid, jobs 1 and 2
   (hw_table_grids.tex); Table 6 = the named grids fitted on the same counts
   in job 3 (hw_table_grids_job3.tex). Jobs 2 and 3 results tables go to the
   supplement. Before \input-ing any of them, apply TRAP 2 and TRAP 14.
E3 Axis-label pass before drafting, in make_figures.py, then rerun --set hw
   and --set sim and look at every PDF: "P(solution)" -> $P_{\mathrm{sol}}$
   (style D4), "P_unif" -> $P_u$ (D3), "noise scale $\lambda$" -> "scale
   factor $\lambda$" (D2), drop "WP5" from fig_hw_signal's legend
   ("simulation"). Keep Computer Modern and no titles (session-2 D5). cmr10
   draws "_" as a dot accent: any label with an underscore needs mathtext
   "\_" (see fig_hw_zne's y labels). Fix any test that breaks.
E4 Generated tables: never hand-edit. Fix notation and rounding in the
   table writer of hw_aggregate.py (TRAP 14) only if it has a table-only
   path or writes identical JSON. Run it into a scratch directory first and
   diff: if any file under paper/data would change, stop and ask me.
E5 The post hoc qubit 90-92 pattern (hw_results.md §9.3) goes in 7.2 as one
   paragraph, labelled post hoc in its first sentence, changing no verdict;
   no further job tests it (decided 2026-10-30).
E6 Word budget: about 1 500 words of prose (outline). Layer fidelity (EPLG,
   reported, not tested) and the drift tables go to the supplement; one
   sentence each at most in the main text.

----------------------------------------------------------------

TASK: Writing phase, session 3 of 9 — Section 7, Hardware results.

Read first:
- paper/tex/sections/hardware.tex (headers and notes), methods.tex (all of
  it: Sect. 7 uses its definitions and must keep its promises),
  simulation.tex (its forward pointers to Sect. 7), main.tex preamble.
- paper/notes/status_after_s2.md §5 and §10; style.md (all of it);
  paper_outline.md Part 2 "7 Hardware results".
- paper/notes/hw_results.md §1-§4, §6, §9 (with §9.4, "what this changes in
  §1-§6"), and the corrections log. Read §9 before quoting §1-§5.
- paper/notes/hw_review_wp7.md §2-§5. Its §5 draft predates job 3 and the
  Step 5 clipping: raw material with known errors (TRAPS), not text to paste.
- paper/notes/alpha_robustness.md §1-§4, §7; zne_theory.md §4, §5, §7.3,
  §7.8; writing_scaffold.md §2 (pre-registration facts that may be stated).
- paper/data/scorecard_2026-10-29.{json,md} (verdicts and their words).
- Data: hw_summary.json, hw_summary_2026-10-28.json,
  hw_summary_2026-10-29.json, hw_crossjob.json, claims_check.json,
  hw_alpha_exec_2026-10-25/fit.json, alpha_robustness.json,
  report_bounds_diff.json, zne_theory.json (hardware, pointwise_m0).

Scope. Section 7 reports what the three jobs showed. It does not redefine
anything Methods defines, it quotes simulation numbers only through a
pointer to Sect. 6, and it states verdicts on job 3 in the scorecard's
words before any number.

Subsections to draft (labels exist):
  7.1 sec:hw-unmitigated  Unmitigated performance and the iteration sweep
  7.2 sec:hw-model        The device and its calibration model
  7.3 sec:hw-zne          Zero-noise extrapolation and the fold grid
  7.4 sec:hw-gate         What the reporting gate prevents
  7.5 sec:hw-pointwise    Extrapolating whole distributions

PROMISES METHODS MADE THAT SECTION 7 MUST KEEP
1. §5.1: the hardware subset is the shallowest instance of each cell, the
   easiest of the family, not a random sample; P-n2-M2-03 is a null control.
   7.1 says the hardware numbers are best cases.
2. §5.2: kept is evaluated on the unfolded circuit; every reference value is
   the exact ideal. hw_summary*.json:records[].p_ideal is the exact ideal
   (hw_aggregate.py uses aggregate.exact_p_ideal); say so in src comments.
3. §5.4: Methods already quotes 18 of 20 folded points at P_u and names the
   two exceptions (P-n3-M1-17_r1 at λ = 3, P-n4-M2-02 at λ = 5). Section 7
   points to it; it does not restate it differently (TRAP 3).
4. §5.5: rule v2 changed none of the 75 hardware fit blocks. Methods says
   it; Section 7 does not repeat it.
5. §5.6: pointwise diagnostics exist for the 23 hardware records with folded
   scale factors.
6. §5.7: on hardware Mitiq fitted our counts at our realized scale factors,
   so the two hardware estimates differ in the fit alone; Mitiq floors points
   on the wrong side of P_u instead of failing (TRAP 1).
7. §5.8: the device performed worse than its calibration predicts
   (Sect. hw-model); comparisons with hardware use the execution calibration,
   predictions the plan calibration; α_r is defined for the per-circuit
   analysis.
8. §5.9: "the comparisons with the α model in Sect. hw-model are tests only
   where the prediction was fixed before the data existed". 7.2 labels job 1
   in-sample, job 2 a prediction made before the job but not made public
   until afterward, job 3 pre-registered. Drift tests and pooling of drift
   copies across jobs are defined there; the rule grid is defined there.

PROMISES SECTION 6 MADE (one forward pointer per subsection;
status_after_s2.md §10)
- 6.1 -> the odd and the gentle grid on ibm_fez (7.3).
- 6.2 -> the intervals of the resolved hardware fits (7.3; TRAP 8).
- 6.3 -> "the one hardware fit that the relaxed rule would add": P-n4-M2-02,
  identifiable but not resolved, raw value 376.6 at the rate cap (7.4;
  TRAP 12).
- 6.5 -> a figure with the simulated M = 0 distances and the hardware M = 0
  records (fig_hw_dtv, 7.5).
- 6.6 -> Mitiq against our fit on the same hardware counts (7.4).
- 6.7 -> the sweep on ibm_fez beside the simulation (fig_hw_sweep, 7.1).

TRAPS (each one changes a sentence the notes propose)
1. Mitiq's large hardware values come from its floor. Mitiq 1.1.0 raises
   sign·(y − P_u) to 1e-6 before the log-linear fit. Job 1 P-n3-M2-17: its
   λ = 3 and 5 points are 0.243 and 0.243 against P_u = 0.25, both floored,
   and Mitiq returns 3.547 [0.457, 4.100]. Job 2 P-n3-M2-17: all three points
   at or below 0.25; Mitiq returns 0.239 with an interval of about
   [−1.1e7, 1.4e5]. Never write that Mitiq "returns no value" on hardware
   (no resample failed in any record). Say what the floor did.
2. Job 3's per-record fits pool the grids. In hw_summary_2026-10-29.json
   (and hw_table_results_2026-10-29.tex) the "ZNE (ours)" and Mitiq values
   fit every scale factor of a record together: P-n2-M1-11_L1 uses five
   points (gentle and rule) and gives 0.922, while the per-grid fits on the
   same counts give 0.940 (gentle) and 0.934 (rule). Quote job-3 grid
   results only from hw_table_grids_job3.tex, the scorecard and
   hw_crossjob.json. Check the other job-3 records the same way before using
   any pooled value, and say in the caption which it is.
3. "Every n ≥ 3 point at λ = 3 is at random" (hw_review_wp7.md §2 J,
   hw_results.md §2 "Odd grid") is false: P-n3-M1-17_r1 at λ = 3 has z = 5.2.
   "Every n ≥ 3 λ = 5 point within |z| ≤ 2.3" (outline) is false too
   (P-n4-M2-02, z = 2.8). Use Methods' 18 of 20 with the two exceptions, or
   name the records the sentence is about (P-n3-M1-17: 0.128 against 0.125).
4. "Pre-registered" means job 3 only (style D1). hw_results.md §3 calls the
   α = 1 survival test "the pre-registered test": write "the a priori survival
   test". Job 2's prediction was made before the job but not made public
   until afterward (Methods); no clock times in prose.
5. Job 2's "predicted three of four records within 0.045" (hw_results.md §1,
   hw_review_wp7.md §5) must not appear without the job-3 scorecard: Q1 out of
   sample "not held" (missed 3 of 3, RMS 0.212), Q2 "indistinguishable",
   Q6 "not reproducible", Q7 "L2 random, L1 fine", Q8 "does not reach",
   Q9 "not reproduced". In 7.2 the verdicts come first, in those words.
6. PUBs are not circuits. Count distinct circuits (job 1: 11 distinct
   circuits with signal at λ = 1 plus 2 drift copies). No sign tests over
   PUBs: report counts and magnitudes (hw_review_wp7.md §4 item 2).
7. Post hoc material (qubits 90-92, α_r falling by about 0.6 on healthy
   circuits) is labelled post hoc in the sentence that introduces it and
   changes no verdict (E5).
8. "Resolved" is not "correct". Jobs 1-2: 4 of 4 resolved intervals contain
   the ideal; job 3: 2 of 4 (\ZneCoverJobThree{} of \ZneResolvedJobThree{}).
   An observation with its n, never a coverage rate (style.md
   "resolved interval"). Section 6 reports that simulated intervals of
   resolved fits under-cover (39-64 %); one pointer back is enough.
9. "The grid decided" needs its argument. Job 2 changed shots (3×), day,
   layout and transpilation along with the grid. Job 3's Q3 is the clean
   test: the same circuit (P-n3-M1-17_L1), job and shots, odd grid
   "identified, not resolved", gentle grid "resolved". Lead with Q3; keep
   "for these instances" (style hedge).
10. The survival estimate is \Ssurv (style D11), an estimate, optimistic,
   never a bound. At α = 1 it placed the limit about twice too far
   (233-350 2Q against 71-194 measured; 7 of 11). At α̂ it is "consistent,
   in-sample": any threshold in (112, 194] gives 10 of 11. Job 2 does not
   separate α = 1 from α̂ (3 of 4 each).
11. α̂ is not a device constant. One α describes job-1 circuits up to about
   230 two-qubit gates; deeper circuits keep more signal than it predicts
   (hw_results.md §3). Job 3 (post hoc): α_r fell by about 0.6 on the healthy
   circuits. Do not call α̂ "the device's" factor without the day.
12. P-n4-M2-02 (job 1) is "identified, not resolved" on one λ = 5 point at
   z = 2.8 with χ²_red = 8.4; with a one-sided 2σ rule on about 20 folded
   n ≥ 3 points about 0.5 false informative points are expected, so it is
   most likely that false positive. Its raw value, 376.6, is the cap:
   P_u + (P_1 − P_u)e^{c_max} (zne_theory.md §4). This is the record 6.3
   points to. P-n3-M2-17's 2275 is the cap too, on a fit that is not
   identifiable.
13. The pointwise "coin toss" (lower on 5 of 11, higher on 6, up to 0.998)
   is over jobs 1-2 records with signal whose scalar fit is not resolved
   (hw_results.md §2); §9.4 says it was not recomputed for job 3. Say which
   jobs, or count job 3 from its records and say you did.
14. Generated hardware tables say "flags under rule v2" and "clipped" in
   their headers (good), but use "P_unif" (style: P_u), \hline instead of
   booktabs, print P_u = 0.0625 as 0.062 (style §5 is half-up: 0.063, or
   0.0625 at 4 dp as an exact fraction), and print kept at 2 decimals (style:
   3). Fix in the writer (E4) or list the regeneration for me; never edit
   the .tex by hand.
15. QPU time: 220 s over three jobs and the probe (\FezTotalQpuSeconds,
   Methods Table 3). hw_review_wp7.md §5's "133 s" and "47 circuits" are out
   of date or wrong (PUBs).
16. Dates and names: "job 1/2/3", never "day 1/2/3" except where the post
   hoc analysis compares days (then say so once); UTC run dates live in
   Table 3, not in the prose.
17. Rounding: α̂ 3.18 [3.07, 3.35] in prose; 3.176 only where the value used
   for a prediction is meant (style §5). Use the macros as they are.
18. n = 4 at r_opt: "detectable but useless for search", at most 2 % of the
   ideal signal kept; S-n4-g1-M2-00 is consistent with random (1.2σ).

Notation and terms to reuse exactly (Methods and Sect. 6; do not vary):
P_sol, P_ideal (exact), P_u, P_1, P_ZNE, P_rep, kept (Eq. eq:kept), R
(Eq. eq:recovery), D_TV, F_cl, \Ssurv; α, α̂, α_r; the planner, the planned
run, the fallback grid; odd, gentle and rule grids; informative,
identifiable, resolved, the reporting gate; record, PUB, drift copy, L1/L2;
plan and execution calibration; "with signal" (P_ideal ≠ P_u) vs
"feasible" (M > 0).

Specific requirements:
1. 7.1: kept per n with the best-case caveat; the sweep with one pointer to
   Sect. 6.7 for the simulation; drift in one sentence (jobs 1-3, all within
   shot noise; job 3 z −1.76 and +0.07).
2. 7.2: scorecard verdicts first; α̂ fitted on job 1 (in-sample), job 2 per
   record with RMS (not a mean), job 3 verdicts; P-n3-M2-17 and Q7; the a
   priori survival test (TRAP 10); depth (TRAP 11); post hoc paragraph (E5).
3. 7.3: Q3 first (TRAP 9), then jobs 1-2 (Table 5), Q4a/Q4c and the rule
   grid (Table 6), Q5 and Q8; recovery R on the resolved hardware fits with
   the exact ideal and the clipped P_rep (recount it; hw_results.md's 0.95,
   0.89, 0.82 used its own definition); intervals as observations (TRAP 8).
4. 7.4: Mitiq on the same counts (agreement where we resolve, |Δ| ≤ 0.027,
   jobs 1-2); what it returns where we decline and why (TRAP 1); our raw fit
   at the cap (TRAP 12); one sentence that the gate has no goodness-of-fit
   test (Methods says so; P-n4-M2-02 shows it).
5. 7.5: pointwise where the scalar fit resolves, the coin toss elsewhere
   (TRAP 13), M = 0 with fig_hw_dtv (the simplex output puts all mass on one
   string, D_TV = 1 − 2^{−n}; mechanism by pointer to Sect. 6.5).
6. No "quantum advantage", "speedup", "robust" (unless to a named
   perturbation), "systematically", "consistently" unless every case agrees.

Hand-off at the end of the session:
- hardware.tex, any Methods or Sect. 6 paragraph you had to change (say
  why), the numbers files and make_numbers.py, make_figures.py and the
  regenerated figure PDFs (E3), hw_aggregate.py and the regenerated tables
  if E4 applied, style.md if a term was added, a cumulative patch against
  the current HEAD (figures as binary: git diff --binary --no-textconv),
  and the compiled main.pdf.
- A status note paper/notes/status_after_s3.md: what Sect. 7 now claims,
  every new macro, open TODO(Arturo) items, unverified citations, the word
  count, and what Sect. 8 (Discussion) and the abstract must build on
  (including hw_review_wp7.md §6's abstract sentences, which predate job 3
  and are wrong after it).
```

## Why these traps (found while closing session 2)

- **TRAP 1** comes from the Mitiq correction of 2026-11-30 (Methods 5.7 and
  Sect. 6.6 were fixed in session 2): Mitiq never fails on a point below
  P_u. On hardware its 3.547 and 0.239 are fits through floored points.
- **TRAP 2** was checked in the data: `hw_2026-10-29/P-n2-M1-11_L1.json`
  `zne_fit.scales` has five scale factors, and its value 0.922 differs from
  the per-grid 0.940 and 0.934 in `hw_table_grids_job3.tex`.
- **TRAPS 3, 12** follow Methods 5.4 (18 of 20, two named exceptions) and
  `zne_theory.md` §4.
- **TRAP 14** was checked in the generated tables' headers and rows.
- **E2, E3** are defaults; the outline lists only Tables 4 and 5, and
  fig_hw_grid_samejob is unplaced (writing_scaffold.md gap G3).
