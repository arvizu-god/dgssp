# Prompt: writing session 4, Section 8 (Discussion) in one session (prepared 2026-11-30)

Drafts Section 8 in `paper/tex/sections/discussion.tex`, with one review at
the end, in the format of `prompt_s3_ch7.md`. Built from
`paper/notes/status_after_s3.md` §8 and from what sessions 2 and 3 found in
the notes. Where this prompt and the repository disagree, the repository wins:
say so and follow it. Commit sessions 2 and 3 before starting, so this
session's patch is against a clean HEAD. Paste the block below into a new
Claude Code session at the repository root.

```
PROJECT CONTEXT — Paper A (Draper–Grover Subset Sum on heavy-hex hardware)

I am Arturo Arvizu. I am writing a journal paper for EPJ Quantum Technology
(Springer Nature, sn-jnl, sn-mathphys-num), US English, from my repository
github.com/arvizu-god/dgssp (package dgssp, Qiskit 2.x). The evidence is
frozen: a 463-instance simulation campaign on fake_marrakesh, and three
ibm_fez jobs (the third pre-registered), archived on Zenodo.

Environment: Windows, repo root C:\Users\Arturo Arvizu\python\dgssp. Run
Python as `conda run -n dgssp-paper python ...` (write multi-line Python to a
script file; conda run refuses arguments with newlines). Run latexmk through
Git Bash (MiKTeX's latexmk needs Perl), in paper/tex. If a PDF viewer locks
paper/tex/main.pdf, build in a copy of paper/tex and paper/figures in the
scratchpad and copy the PDF back when the lock is gone. Line endings: the repo
has core.autocrlf=false, the system gitconfig true. Edit files with the Edit
tool or with Python that writes bytes as read (`newline=""`); Path.write_text
on Windows turns LF files into CRLF. Check `git ls-files --eol -m` before the
hand-off: no file may go from i/lf to w/crlf.

State at the start of this session:
- Sections 5 (Methods), 6 (Simulation results) and 7 (Hardware results) are
  drafted. Sections 1-4 and 9 are stubs (headers and notes, no prose). In
  particular Section 4 (Resource model, sec:resources) has no prose yet.
- Section 8 is a stub: one header, sec:discussion, and four comment lines.
- Clean build: only four TODO-verify citations undefined. Two older appendix
  warnings (family_table too tall by 45 pt; duplicate hyperref id table.1) are
  not this session's job. Fig. hw-dtv (Sect. 7.5) floats past the Section 8
  heading because Sections 8 and 9 are empty; recheck once Section 8 has text.
- Read paper/notes/status_after_s3.md first: §8 lists what Section 8 and the
  abstract must build on; §4 and §6 list open items and claims still needing
  evidence.

USE THE WRITING SKILL. Load the scientific-prose skill (scientific-prose:
scientific-prose) before writing a line, and follow it for every sentence:
one claim per paragraph, claim first, then the number with its uncertainty
and conditions; no inflated significance, no interpretive -ing tails, no
"rather than"/"not X but Y" unless a real reader holds X, no recap closers,
one name per object, em dashes at most about one per page. Pattern F
(formulaic challenges and future work) applies to this section above all:
name each limitation with its number; future work is one concrete paragraph
of things not tested, with no promises. Run the skill's self-audit checklist
and its grep on discussion.tex and on every paragraph you change elsewhere.

Rules:
1. No QPU, no IBM service call, no new analysis, no new simulation. Raw
   records are never edited. Counting or looking up values in existing data
   files is allowed; say so in the macro's source comment.
2. Every number in prose is a macro. Machine-readable source: add it to
   paper/scripts/make_numbers.py and regenerate (run --check afterwards).
   Source only in a .md note, or a count you made from data files: add it to
   paper/tex/numbers_manual.tex with "% src: <file> §<section>" or the
   count's definition. Never estimate. Before adding a macro, grep both
   numbers files (752 auto macros, about 200 manual); most numbers Section 8
   needs exist already (see NUMBERS below). List every new macro.
3. Citations: soa-draper-thesis.bib is the main pool, refs.bib holds the
   arXiv entries from the notes. Cite only keys from those two files. Every
   refs.bib entry is marked UNVERIFIED: attribute to it only what the notes
   say it shows (paper_outline.md Part 1 §1.4 and "Sources"), one claim per
   citation, and list each one you use under "unverified citations".
   Anything not in either file: \cite{TODO-verify-<topic>} and list it. Do
   not stack citations. Use GiurgicaTiron2020 (soa), never the duplicate
   giurgicatiron2020folding (refs.bib).
4. Keep my notation (paper/notes/style.md, D1-D11) and the skill's
   terminology list. Open conflicts stay as "% TODO(Arturo): Cn ..."
   comments. Section 8 touches C3 (α), C4 (α_r), C13 (n as a sample size),
   C17 (pre-registered: job 3 only), C19 (write "job", not "day").
5. Prose is about the science. No commit hashes, job IDs, clock times, file
   stamps or "the script wrote X" in the text. Provenance goes in "% src:"
   comments only.
6. The Discussion interprets; it does not report new results. Every number
   in Section 8 already appears in Sections 4-7 or in a note those sections
   point to; quote it with a pointer (Sect.~\ref{...}) and do not restate it
   with different rounding or a different population.
7. I commit and push myself. Never commit. Hand back files and a cumulative
   patch.

Working protocol (whole section in one go):
- Decisions F1-F7 first, then 8.1 to 8.5 in order, then the status note.
  Do not stop between subsections.
- After each subsection: make_numbers.py --check, a latexmk build, the
  skill's grep. Fix what fails before moving on.
- Stop and ask me only if (i) a note or data file contradicts this prompt in
  a way that changes a claim, or (ii) Section 8 passes about 1 100 words of
  prose and the cut is not obvious. Any other judgment call: make it, leave a
  "% TODO(Arturo): ..." comment, and list it at the end.
- At the end: rebuild from clean (latexmk -C, then latexmk -pdf): 0 errors,
  0 overfull boxes, 0 undefined references, 0 multiply defined labels; only
  TODO-verify citations may be undefined; make_numbers.py --check passes;
  tests/test_paper_plotting.py passes. Report that in one line, then give
  me, outside the LaTeX: (a) open TODO(Arturo) items and new macros,
  (b) unverified citations (TODO-verify keys and every refs.bib key used),
  (c) claims that still need evidence, (d) prose word count of Section 8 per
  subsection, with proposed cuts if over budget.
- Write "% src:" after every sentence that carries a number or a claim from
  a file, with a space before the %.
- Record names in prose: \mbox{P-n3-M2-17}, and \_ inside names with an
  underscore (\mbox{P-n2-M1-11\_L2}).

----------------------------------------------------------------

DECISIONS (defaults; I may override at review). Apply these first.

F1 Structure: five subsections with new labels, about 1 000 words in all.
   8.1 sec:disc-budget  Why the search stops working on the device (~200)
   8.2 sec:disc-alpha   What α is and what it is not (~250)
   8.3 sec:disc-zne     Zero-noise extrapolation for a sampling algorithm
                        (~250)
   8.4 sec:disc-prior   Relation to earlier hardware and mitigation work
                        (~150)
   8.5 sec:disc-limits  Limitations and future work (~150)
   Replace the four stub comment lines; keep the %% header.
F2 No figure or table in Section 8. Point to the existing ones (Figs.
   hw-signal, hw-zne, hw-dtv; Tables hw-results, hw-grids, hw-grids-job3,
   sim-grid, sim-gap) and to the supplement by name only.
F3 Section 4 has no prose yet. Quote resource-model numbers (routing factor,
   diffuser takeover, guard-bit cost) only through their existing macros with
   a pointer to Sect.~\ref{sec:resources}, and add one comment at the top of
   8.1: "% TODO(Arturo): recheck every Sect. 4 pointer and number once
   Section 4 is drafted."
F4 Prior work: Tenev et al. (tenev2026grover) for "the success probability
   peaks below r_opt on Heron with phase oracles"; Benoit, Schwartz and
   Cytron (benoit2024oracle) for "an adder-based SSP oracle, gate counts, no
   hardware data reported"; Liu and Cai (liu2025sampling) for "mitigating a
   sampling algorithm through bitstring projectors, in simulation";
   Miranskyy et al. (miranskyy2026bounded) for "bounded ZNE models". AbuGhanem
   (Sci Rep 2025) and Bravo-Montes et al. (EPJ QT 2024) are not in either bib
   file: \cite{TODO-verify-abughanem2025} and
   \cite{TODO-verify-bravomontes2024}. Novelty: "to our knowledge", once, for
   hardware data of an arithmetic-oracle Grover search for SSP.
F5 Future work: one paragraph, no results, no promises. Rotation truncation
   gets one sentence, labelled as measured offline on the noise model of
   fake_marrakesh for two instances, not on hardware (future_work.md: at
   most one sentence; the algorithm is frozen for this paper). The qubit
   90-92 pattern is not proposed as future work (decided 2026-10-30: no
   further job tests it); it may appear in 8.2 as the post hoc hypothesis it
   is, once.
F6 Liu-Cai's total-variation bound: at most one sentence, in 8.3, through
   zne_theory.md §0 and §5 (near-uniform distributions are the worst case
   for any mitigation of a sampler).
F7 Fig. hw-dtv placement: after drafting, check the float lands inside
   Section 7. If it still drifts, try [tbp] on that figure only; do not add a
   package for it without asking.

----------------------------------------------------------------

TASK: Writing phase, session 4 of 9 — Section 8, Discussion.

Read first:
- paper/tex/sections/discussion.tex (stub), hardware.tex (all of it,
  including its "% Cut for the word budget" comments: those sentences are
  supplement material, not main-text facts to restate), simulation.tex,
  methods.tex, resources.tex (stub header: which macros Sect. 4 will use),
  main.tex preamble.
- paper/notes/status_after_s3.md (all of it); status_after_s2.md §10;
  style.md (all of it); paper_outline.md Part 1 (contributions, §1.4 novelty
  table) and Part 2 "8 Discussion" and "Sources".
- paper/notes/alpha_robustness.md §1, §2, §5, §6, §7 (what α is; layered
  error; what goes where). Its §6 overrides the outline where they differ.
- paper/notes/hw_results.md §9 (all), §3 (survival, band), §4 (P-n3-M2-17
  before job 3), corrections log; hw_review_wp7.md §4 (what a referee will
  attack) and §6 (abstract sentences, now wrong; see TRAP 9).
- paper/notes/zne_theory.md §0, §1 ("Limits"), §3, §5, §6, §7.4, §7.8.
- paper/notes/future_work.md (all); resource_model.md §5, §8, §10 (only for
  the macros Sect. 4 will quote).
- paper/data/scorecard_2026-10-29.md; alpha_robustness.json (layered block)
  only to look up a value.

Scope. Section 8 interprets Sections 4-7 for a reader who has read them. It
answers four questions: why the search stops working where it does, what
the factor α is, what ZNE can and cannot do for a sampling algorithm, and
what this adds to earlier work. Then the limitations, each with its number,
and one paragraph of future work. It does not restate a verdict in other
words than the scorecard's, and it does not turn a post hoc observation, a
hypothesis or an untested idea into a finding.

WHAT EARLIER SECTIONS LEFT FOR SECTION 8 (each must be answered or
explicitly left open)
1. simulation.tex 6.1 comment: "Grid choice in general (what a planner needs
   to know about the device) is left to the Discussion." -> 8.3: the planner
   (S_surv^λ) was tuned to the noise model it was tested on (Sect. 6.1); on
   hardware the rule grid (planned from the kept signal at α̂) held on Q4c;
   the gentle grid did not reach n = 4 (Q8). What a planner needs: the
   device's kept signal at λ = 1, which the calibration overstates (8.2).
2. simulation.tex 6.2 comment, untested hypothesis (zne_theory.md §7.4):
   folding scales gate noise but not readout or idling, so a rate learned at
   λ ≥ 1 understates the decay from 0 to 1. -> 8.3, labelled as a hypothesis
   that this paper does not test; it is one candidate reason for the
   under-correction of Sect. 6.2 and the two job-3 intervals that excluded
   the ideal (Sect. 7.3).
3. methods.tex 5.4: "The model is still an assumption: relaxation is not
   unital." -> 8.5 limitation: the asymptote is fixed at P_u, and the fully
   noisy output is not exactly uniform (job 2, P-n3-M2-17: D_TV to uniform
   0.043 against a shot floor of about 0.01, skewed to 000 and 001;
   hw_results.md §4). Check which macros exist before quoting.
4. methods.tex 5.5: the gate tests points, not the fit (no goodness of fit).
   Sect. 7.4 shows P-n4-M2-02. -> 8.3 or 8.5, one sentence; a goodness-of-fit
   test is a candidate addition, not a result.
5. hardware.tex 7.2: α̂ describes job 1 on its calibration, not the device
   (Q1, Q6); the qubit 90-92 pattern is post hoc. -> 8.2.
6. status_after_s3.md §8: the abstract and the Discussion must not reuse
   hw_review_wp7.md §6's sentences (TRAP 9).

TRAPS (each one changes a sentence the notes propose)
1. "The useful budget on this device is roughly 100-230 two-qubit gates"
   (outline Part 2 §8) has no single source. The measured odd-grid band on
   job 1 is 71 to 194 two-qubit gates (\BandMeasuredLower,
   \BandMeasuredUpper; Sect. 7.2), with P-n4-M2-02 as the exception, and the
   gentle grid resolved a 235-gate circuit on job 2 (P-n3-M1-17). The band
   depends on the circuit and on the fold grid and shots (hw_results.md §3:
   "a property of the circuit and the fold grid and shots"). Say that.
2. "One Draper-Grover iteration at n = 3 already costs 112-212 after
   routing" (outline) is wrong: 112 and 126 are P-n3-M1-17 at r = 1 on jobs
   1 and 2; 212 and 235 are r = r_opt = 2. Quote gate counts per record and
   r from Table 4 (\JobOneNThreeROneTwoQ at r = 1, \JobOneNThreeTwoQ at
   r = 2).
3. "Routing ×1.64 and α ≈ 3.2 together mean a simulator built from
   calibration overstates the reachable size by ~2× in gate count" (outline)
   double-counts. S_surv uses the transpiled (already routed) gate counts, so
   the a priori survival test's "about twice too far" (Sect. 7.2) is the
   calibration's optimism alone. Routing (median \RoutingMedian, Sect. 4) is
   a separate cost that a logical gate count misses. Keep them in separate
   sentences.
4. "One α describes circuits up to about 230 two-qubit gates; deeper
   circuits keep more signal than it predicts" must not appear
   (alpha_robustness.md §2 and §6; Sect. 7.2 follows it). The depth effect
   is a failure of the S_surv^α shortcut, not of the α-scaled noise model.
5. "The excess is carried by the two-qubit gates" (alpha_robustness.md §1
   paper sentence) predates job 3. On job 3, Q2 out of sample was
   "indistinguishable" (\QTwoOosRmsAll vs \QTwoOosRmsTwoQ) and fitted
   circuits favoured all errors (\QTwoFittedRmsAll vs \QTwoFittedRmsTwoQ);
   post hoc, without P-n2-M1-11_L2, the order reverses (alpha_robustness.md
   §7). Write: on job 1 scaling CZ errors alone fits almost as well
   (α̂_2q = \AlphaHatTwoQ{} [\AlphaHatTwoQLo, \AlphaHatTwoQHi], Δχ² =
   \AlphaTwoQDeltaChiSq) and readout alone cannot fit at any factor
   (χ²/dof \AlphaReadoutChiSqRed at the grid edge); job 3 does not settle
   whether CZ errors carry it.
6. Layered error: IBM's layer fidelity explains part of α, not most of it
   (alpha_robustness.md §5): EPLG 1.4-1.5 times the chain's isolated CZ
   process infidelity, against α̂ = 3.18 on all errors and 4.06 on CZ errors.
   The 1.4-1.5 values are alpha_robustness.json:layered.days.<date>.
   ratio_eplg_to_chain_isolated_process: add them as auto macros. EPLG is
   "reported, not tested" (scorecard); state the two caveats of §5 or none of
   the comparison. Do not write "crosstalk causes α": no test isolates it.
7. "On a pre-registered third day the healthy circuits' α_r fell by about
   0.6" (outline) is post hoc (hw_results.md §9.3): label it so in the
   sentence that introduces it. The pre-registered facts are Q6 "not
   reproducible" with common shifts \QSixShiftDayOne and \QSixShiftDayTwo,
   and Q1 "not held". "Day" only where the text compares days, once; else
   "job" (C19).
8. "ZNE extended the reach from n = 2 to n = 3 here, not to n = 4" is true
   only per grid and with "resolved ≠ correct": the odd grid resolved n = 2
   only (job 1), the gentle grid resolved every M = 1 record up to n = 3
   (job 2), Q8 "does not reach" n = 4 (job 3), and 2 of 4 resolved job-3
   intervals excluded the ideal (\ZneCoverJobThree of \ZneResolvedJobThree).
   Never "ZNE recovers the ideal" or a coverage rate.
9. hw_review_wp7.md §6 (the two abstract sentences) is wrong after job 3: no
   "predicted a second run to within 0.05 on three of four" without Q1 "not
   held"; "3.55 for a probability" was Mitiq's value through its floor, not a
   value the gate removed from our fit (our raw fits at the cap are 376.6 and
   2275.0). Do not reuse either sentence in Section 8.
10. "Fewer iterations than optimal win" is known (Tenev et al.): cite, do
   not claim. Our addition is the gate count at which it happens for an
   arithmetic oracle, tied to the resource model (outline §1.4).
11. "M known in advance" is a real limitation of the scalar estimator (the
   asymptote P_u = M/2^n needs M). zne_theory.md §6 gives the remedy (apply
   it to one candidate string, asymptote 2^{-n}, or to a classically checked
   candidate set). That is untested here: say so.
12. The gentle grid's lever arm (extrapolating to λ = 0 from λ in [1, 1.5])
   and model choice are not in the bootstrap interval (hw_review_wp7.md §4
   item 4). The defence is one α fitting λ = 1 and λ = 3 alike
   (\AlphaLambdaOne, \AlphaLambdaThree) and Sect. 6.4's model comparison;
   Q4a "held" tests the error formula, not the model. Do not quote the
   review's "linear fit gives about 0.86" (not in a data file; check before
   any use, else leave it out).
13. Rotation truncation (future_work.md): "−22 % two-qubit gates at ≤ 6 %
   ideal loss" was measured on two instances (n = 4, 5) on the noise model,
   with a figure of merit the note calls "not rigorous". One sentence, as an
   untested possibility (\TruncKThreeTwoQSavingPct, \TruncKThreeIdealLossPct).
14. "Robust", "systematically", "consistently", "quantum advantage",
   "speedup": none, unless "robust" names the perturbation.
15. n is the item count (C13). For numbers of fits or records write "on 4
   fits", never "n = 4".

NUMBERS (existing macros; grep both files before adding any)
- Kept and band: \JobOneNTwoKeptPct, \JobOneNThreeRThreeKept,
  \JobOneNThreeROneKept, \JobOneNFourMTwoKept, \BandMeasuredLower/Upper,
  \BandAlphaOneLower/Upper, \SurvivalAlphaOneAgreement, \SurvivalRecords.
- α: \AlphaHatAll [\AlphaHatAllLo, \AlphaHatAllHi], \AlphaHatTwoQ
  [\AlphaHatTwoQLo, \AlphaHatTwoQHi], \AlphaTwoQDeltaChiSq,
  \AlphaReadoutChiSqRed, \AlphaLambdaOne, \AlphaLambdaThree,
  \EplgDay{One,Two,Three}, \EplgRatioDay{One,Two,Three}, \QSix*, \QOne*,
  \QTwo*, \PostHoc*.
- ZNE: \QThreeVerdict, \QFourCObserved, \QFourCPredicted, \QEightVerdict,
  \ZneCover*, \ZneResolved*, \HwRecoveryMin/Max, \JobOneNFourMTwoZneRaw,
  \JobOneNThreeMTwoZneRaw, \JobOneNThreeMTwoMitiq, \SimCoveragePct*,
  \SimResolvedBias*, \PointwiseCoinToss*, \JobOneN{Three,Four}MZeroTvSimplex.
- Resources (Sect. 4, stub): \RoutingMedian (\RoutingMin-\RoutingMax),
  \GuardTwoQMin-\GuardTwoQMax, \DiffuserTakeoverB{Six,Eight,Ten},
  \TruncKThreeTwoQSavingPct, \TruncKThreeIdealLossPct.
- Job 2 P-n3-M2-17 near-uniform output (D_TV to uniform 0.043, shot floor
  about 0.01): check numbers_*.tex; if absent, it is in hw_results.md §4 and
  hw_summary_2026-10-28.json (manual macro with its src).

Notation and terms to reuse exactly (Methods, Sects. 6-7; do not vary):
P_sol, P_ideal (exact), P_u, P_1, P_ZNE, P_rep, kept, R, D_TV, \Ssurv;
α, α̂, α_r, α̂_2q; the planner, the planned run, the fallback grid; odd,
gentle and rule grids; informative, identifiable, resolved, the reporting
gate; record, PUB, drift copy, L1/L2; plan and execution calibration; "with
signal" vs "feasible"; "the a priori survival test"; "pre-registered" for
job 3 only; "detectable but useless for search" for n = 4.

Specific requirements:
1. 8.1: where the signal goes (kept per n, best cases), the band as a
   property of circuit, grid and shots (TRAP 1), the gate count of one
   iteration at n = 3 (TRAP 2), routing and the calibration's optimism as
   separate costs (TRAP 3), and what dominates the gate count at these n
   (adder and guard bit, diffuser only from larger n; Sect. 4 pointer, F3).
2. 8.2: α as a phenomenological multiplier: what fits it on job 1 (all
   errors; CZ almost as well; readout cannot), what part layered error
   explains (TRAP 6), what job 3 showed (Q1, Q6, Q7 in the scorecard's
   words), the post hoc qubit pattern labelled once (TRAP 7), and the
   practical reading: scale a simulator by a factor measured on the same
   job, and expect it to carry over only roughly.
3. 8.3: scalar not pointwise; grid choice (item 1 above, Q3, Q4c, Q8); the
   gate's case (capped tail, Mitiq's floor; no goodness-of-fit test); why a
   resolved interval can miss (item 2 above, labelled untested); pointwise
   at M = 0 through Liu-Cai (F6).
4. 8.4: what is known and what this adds (F4, TRAP 10), one claim per
   citation.
5. 8.5: limitations, each with its number: n ≤ 4 and the shallowest
   instance per cell; one device; three jobs; M known in advance (TRAP 11);
   fixed asymptote (item 3 above); lever arm and model choice (TRAP 12); no
   readout mitigation; α includes readout errors although readout alone
   cannot fit. Then one future-work paragraph (F5, TRAP 13), no promises.

Hand-off at the end of the session:
- discussion.tex, any earlier paragraph you had to change (say why), the
  numbers files and make_numbers.py, style.md if a term was added, a
  cumulative patch against the current HEAD (figures as binary: git diff
  --binary --no-textconv; new files via git diff --no-index; check it applies
  to a git archive export with core.autocrlf=false), and the compiled
  main.pdf.
- A status note paper/notes/status_after_s4.md: what Sect. 8 now claims,
  every new macro, open TODO(Arturo) items, unverified citations, the word
  count, and what Sect. 9 (Conclusion), the abstract and the Introduction
  must build on (the contribution statement of paper_outline.md §1.3,
  rewritten against what Sections 6-8 now say).
```

## Why these traps (found while closing session 3)

- **TRAPS 1-3** are the outline's own "Why it fails" bullet (Part 2 §8),
  checked against Table 4 and the survival block of `hw_summary.json`: the
  100-230 range has no source, 212 is two iterations, and S_surv already uses
  routed gate counts.
- **TRAPS 4-6** come from `alpha_robustness.md` §2, §6 and §7: the depth
  sentence was withdrawn there, and "CZ errors carry it" was written before
  job 3's Q2.
- **TRAP 7** follows Sect. 7.2, which labels the qubit pattern post hoc and
  states Q6 with its pre-registered shifts.
- **TRAPS 8-9** follow Sect. 7.3 and status_after_s3.md §8 (resolved is not
  correct; the abstract sentences of hw_review_wp7.md §6 predate job 3).
- **F3** exists because Section 4 has no prose: every resource number in
  Section 8 must be rechecked when it is written.
- **F4**: AbuGhanem and Bravo-Montes are in paper_outline.md "Sources" but in
  neither bib file; every refs.bib entry is marked UNVERIFIED.
