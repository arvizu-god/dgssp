# Status after writing session 4 (Section 8, Discussion), 2026-11-30

Section 8 is drafted in full (8.1–8.5) in `paper/tex/sections/discussion.tex`.
Decisions F1–F7 of `paper/prompt_s4_ch8.md` are applied, except F7 (see §2).
Nothing is committed.

**Update 2026-12-01:** Arturo chose all eight cuts A–H of §6. Section 8 is now
1 099 words. The AbuGhanem / Bravo-Montes sentence is gone, and with it both
new TODO-verify keys. §1, §4–§7 and §9 below are updated to match. Later the
same day: 8.1 and 8.2 retitled "Signal loss and two-qubit gate count" and
"Interpretation of the factor α" (labels unchanged); the session 5 prompt is
`paper/prompt_s5_ch34.md` (Sects. 3 and 4 together).

**Sessions 2 and 3 were not committed before this session started** (the
prompt asked for it). As in session 3 there are two patches: one cumulative
against HEAD (`5a32a0b`, sessions 2, 3 and 4) and one with session 4 alone,
against a snapshot of the working tree taken at the start (tar of
`paper/tex`, `paper/scripts`, `paper/notes`, `paper/figures`; no ref or branch
was touched).

Clean build (`latexmk -C`, then `latexmk -pdf`, in `paper/tex`): 0 errors,
0 overfull boxes, 0 undefined references, 0 multiply defined labels; only the
four TODO-verify citations of Methods are undefined (after cut A). The older warnings remain (family_table float too tall by
44.7 pt; duplicate hyperref id `table.1`; two "No positions in optional float
specifier" in Sect. 7). `make_numbers.py --check` passes (754 macros). Tests:
`test_paper_plotting.py`, `test_paper_hw_aggregate.py`,
`test_paper_sim_campaign.py`, `test_paper_alpha_robustness.py`: 87 passed.

## 1. What Section 8 now claims

Every number is a macro already quoted in Sects. 4–7 (or in the notes they
point to), with a pointer; no new result.

- **8.1 Why the search stops working.** (Kept values cut, D: Sect. 7.1 has
  them.) One iteration of P-n3-M1-17 is 112 2Q after
  routing, its r_opt = 2 iterations 212 (TRAP 2). Over the resource-model grid
  the QFT blocks and Draper adder cost more than the ancilla-free diffuser,
  which overtakes them only from n = 10 at b = 6; guard bit 29–168 2Q per
  iteration. No single gate budget: odd-grid band 71–194 2Q on job 1 with
  P-n4-M2-02 the exception, while the gentle grid resolved a 235-gate circuit
  on job 2 (TRAP 1). The a priori survival test was about twice too far out;
  S_surv uses transpiled counts, so that factor is the calibration-based
  estimate's, routing (×1.25–2.08, median 1.64) is a separate cost (TRAP 3).
- **8.2 What α is.** Phenomenological. Job 1: CZ-only fits almost as well
  (4.06 [3.51, 4.46], χ² larger by 9.1), readout-only fits at no factor
  (χ²/dof 29.7 at the grid edge); job 3 did not settle it (Q2
  "indistinguishable" out of sample; fitted-set RMS cut, C) (TRAP 5). EPLG
  1.43 and 1.49 × the chain's isolated CZ process infidelity vs 3.18 and 4.06,
  "so layered operation explains part of the excess, not most of it" (topic
  sentence folded in, H); reported, not tested; both caveats stated in one
  sentence; crosstalk not named as a cause (TRAP 6). Not a device constant: Q1 "not held", Q6 "not reproducible"
  (shifts −0.589, −0.572). Post hoc qubit 90–92 reading once, labelled (Q6
  would be 1.36), "no further job tests this" (TRAP 7, F5). Practical
  reading: a factor from the same job, carrying over only roughly, with a
  pointer to Sect. 7.2 (RMS values cut, E).
- **8.3 ZNE for a sampler.** Scalar, not pointwise: per-string amplification
  up to e^{c_max} at M = 0, pointing to Sects. 6 and 7 (hardware clause cut,
  G); the Liu–Cai TV-bound sentence is cut (B), so F6's "at most one" is met
  with none. Grid: Q3 "confirmed"; the gentle grid "does not
  reach" n = 4 (Q8); the planner was tuned to the noise model it was tested
  on; on the device the rule grid cut the SE by about the predicted factor
  (Q4c held, 1.875 vs 1.739); a planner needs the kept signal at λ = 1, which
  the calibration overstates. Gate: the capped tail (376.6, 2275.0; Mitiq
  3.547 through its floor) (TRAP 9); tests points, not the fit (P-n4-M2-02,
  χ²/dof 8.4); a goodness-of-fit test is "a candidate addition that we have not
  tested". Resolved ≠ correct: 2 of 4 on job 3, both misses below the ideal;
  simulation median bias −0.094 (planned run); the readout/idling hypothesis,
  labelled untested.
- **8.4 Earlier work.** Tenev et al. (peak below r_opt, phase oracles, Heron)
  and our addition, the gate count (112 2Q at the best r, n = 3), now one
  sentence (F) (TRAP 10). Benoit, Schwartz, Cytron (adder-based SSP oracle,
  gate counts, no hardware data reported); "to our knowledge" once for the
  hardware data, "with one error factor tested on later jobs, including a
  pre-registered test that did not hold" (AbuGhanem / Bravo-Montes sentence
  cut, A). Liu and Cai (bitstring projectors, simulation). Miranskyy et al.
  (physically bounded models) vs the gate's report/decline decision.
- **8.5 Limitations.** n ≤ 4, shallowest instance per cell, one device, three
  jobs, only job 3 pre-registered; M needed for P_u (remedy of zne_theory.md §6,
  untested) (TRAP 11); fixed asymptote vs non-unital relaxation (job 2
  P-n3-M2-17: D_TV to uniform 0.043 vs a shot floor of about 0.01, surplus on
  000 and 001); bootstrap covers shot noise only, not the model or the step to
  λ = 0; α fits λ = 1 and 3 alike (3.18, 3.21); Q4a tests the error formula,
  not the model (TRAP 12; the review's "linear ≈ 0.86" is not used); no readout
  mitigation, α scales readout although readout alone cannot fit. Future work
  (F5, TRAP 13): one sentence on rotation truncation (22 % of 2Q, at most 6 %
  of P_ideal, two instances transpiled offline for fake_marrakesh, not run on
  hardware); a second device and the cause of α's shifts between jobs also
  untested. "Dynamic-circuit counting" (outline) left out: no note says what it
  is.

All six items "left for Section 8" by Sects. 5–7 are answered: grid choice
(8.3), the readout/idling hypothesis (8.3, untested), relaxation not unital
(8.5), no goodness-of-fit test (8.3), α̂ describes job 1 and the post hoc
qubit pattern (8.2), hw_review_wp7.md §6 sentences not reused (TRAP 9).

## 2. Fig. hw-dtv placement (F7): not solved

**Decided 2026-12-01: option (c), leave it for now** and revisit after Sects. 4
and 9 are drafted.

Fig. 5 (hw-dtv) still lands on page 20, after the Section 8 heading (page 19).
Tried `[tbp]` and then `[!tbp]` on that figure only: no change. Page 19 holds
Fig. 4 (hw-zne) at the top, and Fig. 5 is too tall for a bottom float there.
Reverted to `[t]`; hardware.tex is unchanged by this session. Options, your
call: (a) `\usepackage{placeins}` and `\FloatBarrier` before
`\section{Discussion}` (adds a package; F7 says ask first); (b) shrink
fig_hw_dtv below its 0.7\textwidth design width; (c) leave it: Section 8's
length will change again with the cuts below and with Sect. 4 and 9 text.

## 3. New macros

`numbers_auto.tex` (make_numbers.py, 2 new; 754 in all):
`\EplgChainRatioDayOne` (1.43), `\EplgChainRatioDayTwo` (1.49), from
`alpha_robustness.json:layered.days.<date>.ratio_eplg_to_chain_isolated_process`
(jobs 1 and 2; the layered block has no job-3 entry).

`numbers_manual.tex` (block "Discussion, Sect. 8"):
`\JobTwoNThreeMTwoTvUniform` (0.043; hw_results.md §4, recounted from
`hw_2026-10-28/P-n3-M2-17.json` counts at λ = 1: 0.04256; drift copy 0.0467),
`\JobTwoNThreeMTwoTvUniformFloor` (0.01; hw_results.md §4, "about 0.01", quoted
with "about").

## 4. Open TODO(Arturo) items

New in discussion.tex:
- Top of 8.1 (F3): recheck every Sect. 4 pointer and number once Section 4 is
  drafted (routing range and median, guard-bit range, diffuser takeover).
- 8.2: C3 (α is the multiplier only) and C4 (α_r per record), as in 7.2.

Settled 2026-12-01: word budget (cuts A–H applied, §6); the AbuGhanem /
Bravo-Montes citations (sentence cut, A); Fig. hw-dtv placement (§2): left as
`[t]` for now. It still lands on page 20, after the Section 8 heading on page
19. Look again once Sects. 4 and 9 have text; `placeins` is not added.

Carried over unchanged: hardware.tex C3, C4, C6, TRAP 11 confirmation,
fig_hw_dtv design, Q7 "day-2"; methods.tex C7, C14, x vs z, F_cl, N_{2q},
record-name macro, P_1, k vs C7, \AlphaFitSimSeed grouping, α_r subscript,
runtime twirling citation, rule-grid survival wording; simulation.tex TRAP-1
cross-tab note.

## 5. Unverified citations

- No new TODO-verify keys. The two of the first draft
  (`TODO-verify-abughanem2025`, AbuGhanem, Sci Rep 15, 1281 (2025);
  `TODO-verify-bravomontes2024`, Bravo-Montes et al., EPJ Quantum Technol. 11,
  71 (2024)) left with cut A. Both papers stay in paper_outline.md §1.4 if the
  Introduction wants them.
- refs.bib keys used (all UNVERIFIED), each for one claim from the notes:
  `tenev2026grover` (success probability peaks below r_opt on Heron with phase
  oracles), `benoit2024oracle` (adder-based SSP oracle, gate counts, no
  hardware data reported), `liu2025sampling` once (bitstring projectors in
  simulation, 8.4; the TV-bound use left with cut B),
  `miranskyy2026bounded` (physically bounded ZNE models).
- Still undefined from Methods: `TODO-verify-sabre`, `-duchi2008`,
  `-qiskit-aer`, `-qiskit`.

## 6. Word count and proposed cuts (prose only; macros and inline math count as one word)

Same counter as session 3 (it gives 1 613 for Sect. 7, against 1 614 there).

| Part | Words | Budget (F1) |
|---|---|---|
After cuts A–H (2026-12-01):

| Part | Before | After | Budget (F1) |
|---|---|---|---|
| 8.1 Gate budget | 219 | 197 | ~200 |
| 8.2 α | 309 | 268 | ~250 |
| 8.3 ZNE for a sampler | 321 | 280 | ~250 |
| 8.4 Earlier work | 177 | 151 | ~150 |
| 8.5 Limitations, future work | 203 | 203 | ~150 |
| **Total** | **1 229** | **1 099** | **~1 000** |

The cuts saved 130 words, not the estimated 160: the Benoit sentence (A) and
the EPLG sentence (H) needed new clauses to carry the claims that moved into
them. 8.5 is the one part still over its share; every sentence there is a
limitation the prompt asked for.

The text below is the proposal as made on 2026-11-30.

The first draft was 1 462; the obvious cuts are made (restated Sect. 7 detail,
the relaxed-rule sentence, a duplicate "untested" list). What is left is all
requested by the prompt, so the rest is your call. Candidates, none changing a
claim (≈ 160 words, to about 1 070):

- A. 8.4: the AbuGhanem / Bravo-Montes sentence, keeping "we add one factor
  tested on later jobs …" as a clause after Benoit et al. (≈ 25; also removes
  both TODO-verify keys).
- B. 8.3: the Liu–Cai TV-bound sentence (F6 allows "at most one") (24).
- C. 8.2: the Q2 sentence to "Job 3 did not settle this (Q2,
  ``indistinguishable'' out of sample)" (≈ 25).
- D. 8.1: the kept-values sentence (Sect. 7.1 has it; "best cases" stays in
  8.5) (22).
- E. 8.2: the two RMS values of the practical-reading sentence, keeping the
  pointer (≈ 20).
- F. 8.4: the Tenev pair to one sentence (≈ 15).
- G. 8.3: the hardware clause of the M = 0 sentence (Sect. 7.5 has it) (≈ 15).
- H. 8.2: the "Layered operation explains part" topic sentence, folded into the
  EPLG sentence (≈ 10).

## 7. Claims that still need evidence

- "the QFT blocks and the Draper adder cost more two-qubit gates than the
  ancilla-free diffuser" over the resource-model grid: resource_model.md §8
  ("adder-dominated everywhere"); Sect. 4 has no prose or table yet.
- The two EPLG caveats "make the unexplained part larger": alpha_robustness.md
  §5's argument, not a computed number.
- "a shot-noise floor of about 0.01" (8.5): hw_results.md §4; no data file
  holds the uniform-reference floor for that record.
- "both misses below it" (8.3): read from Table 6 (0.934 [0.895, 0.975] vs
  1.000; 0.659 [0.521, 0.839] vs 0.945), not a macro.

## 8. What Sect. 9 (Conclusion), the abstract and the Introduction must build on

Contribution statement (paper_outline.md §1.3), rewritten against what
Sects. 6–8 now say. Every number exists as a macro.

1. **Resource model of the Draper-oracle Grover circuit for signed Subset
   Sum** (C1). Exact gate counts per iteration, checked on 144 circuits;
   heavy-hex routing ×1.25–2.08 (median 1.64); signed items at zero two-qubit
   cost; the guard bit costs 29–168 2Q per iteration; the arithmetic outweighs
   the ancilla-free diffuser up to n = 9 at b = 6 (the diffuser overtakes it
   from n = 10; corrected 2026-12-01). *Sect. 4 is not drafted:
   recheck.*
2. **Where the search stops working on ibm_fez, and how far a scaled
   calibration model carries over** (C2 + C3a). Kept 47 % at n = 2, 10–29 % at
   n = 3, at most 2 % at n = 4 (detectable but useless for search), on the
   shallowest instance per cell. No single gate budget: the limit depends on
   circuit, fold grid and shots. The a priori survival test was about twice
   too far out. Multiplying every calibrated error by 3.18 [3.07, 3.35] fits
   job 1 (in-sample); it predicted job 2 to an RMS of 0.058, and on the
   pre-registered job 3 it was "not held" (RMS 0.212 out of sample) and the
   per-circuit factor "not reproducible". Layered error (EPLG) accounts for a
   factor 1.43–1.49, part of it.
3. **Zero-noise extrapolation for a sampling algorithm: when it can be
   reported** (C2 + C3b). Extrapolate a scalar behind a reporting gate. For
   these instances the fold grid decided (Q3 "confirmed"); a grid planned from
   the measured kept signal cut the error as predicted (Q4c "held"); the gentle
   grid did not reach n = 4 (Q8). Without the gate the fits return the cap
   (376.6, 2275.0) and Mitiq 3.547 for a probability. A resolved interval
   contained the ideal on 2 of 4 job-3 fits (counts, not a coverage rate).
   Pointwise extrapolation fails at M = 0: one string, D_TV 0.8750 and 0.9375.

For the abstract: do not reuse hw_review_wp7.md §6 (TRAP 9): "within 0.05 on
three of four" needs Q1 "not held" beside it, and "3.55 for a probability" is
Mitiq's value through its floor. For the Conclusion's practitioner sentence
(outline §9): "scale your simulator by a factor from the same job and expect it
to carry over only roughly; plan the grid from the device's kept signal; report
only resolved fits".

## 9. Files

discussion.tex (new prose); numbers_auto.tex (regenerated), numbers_manual.tex,
make_numbers.py; main.pdf; this note. No earlier paragraph changed (hardware.tex
was edited for F7 and restored byte for byte); style.md not changed (no new
term: "error per layered gate" is EPLG's row in §1).

Patches (figures as binary, `git diff --binary --no-textconv`, new files via
`--no-index`), both checked by applying to a `git archive` export with
`core.autocrlf=false` and comparing every file byte for byte:

- `Claude outputs/paper_s4_ch8_cumulative.patch`: against HEAD `5a32a0b`,
  sessions 2, 3 and 4, including the untracked notes and prompts.
- `Claude outputs/paper_s4_ch8_only.patch`: session 4 alone, against the
  start-of-session snapshot.

Both patches were regenerated and checked again after cuts A–H (2026-12-01).

The compiled PDF is `paper/tex/main.pdf`, copied to
`Claude outputs/main_s4_ch8.pdf`.
