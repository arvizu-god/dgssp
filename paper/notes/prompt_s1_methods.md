# Prompt: writing session 1, Methods (2026-11-03)

The ChatGPT brief for session 1, merged with the status and decisions of
session 0 (`status_after_s0.md`, `style.md` §0). Where the two disagreed, the
session-0 decision or the repository's facts win; the changes are listed at the
end. Copy the block below into a new session at the repository root.

```
PROJECT CONTEXT — Paper A (Draper–Grover Subset Sum on heavy-hex hardware)

I am Arturo Arvizu. I am writing a journal paper (Quantum Information
Processing, Springer) from my repo (package dgssp, Qiskit 2.x). Windows +
PowerShell, conda env dgssp-paper. The evidence is frozen: three ibm_fez jobs
(the third pre-registered), scored, archived on Zenodo (version DOI
\ZenodoDOI = 10.5281/zenodo.23933951, release v0.1-update at 2f51a72).

Session 0 (scaffold) is done; summary in paper/notes/status_after_s0.md:
- paper/tex/main.tex (sn-jnl, sn-mathphys-num) with section stubs in
  paper/tex/sections/; compile with `latexmk -pdf main.tex` in paper/tex/,
  run from Git Bash (MiKTeX's latexmk needs Perl; PowerShell has none).
- paper/tex/numbers_auto.tex (643 macros, written by
  paper/scripts/make_numbers.py, do not edit) and numbers_manual.tex (76).
- paper/notes/style.md: notation, terms, macro names, tense, rounding,
  decisions D1–D7 (§0), open conflicts (§6).
- paper/notes/writing_scaffold.md: inventory (§1), pre-registration facts
  (§2), gaps G1–G15 (§3), template conflicts (§4).

Decisions already made (do not reopen):
- D1 "Pre-registered" means job 3 only. The α = 1 survival test is "the a
  priori survival test"; the plan_scales grid is "the planned grid".
- D2 λ is the "noise scale factor" (then "scale factor"); never "fold factor".
- D3 random guessing is P_u. D4 P_sol in equations, "success probability" in
  words. D5 the exponential's amplitude is A: P_sol(λ) = P_u + A e^{−cλ}.
- D6 the discarded, unpushed plan of 2026-10-29 is NOT mentioned anywhere.
- D7 no push time is quoted. State the commit time of 198346d and that the
  submit script refused to submit unless that commit was on GitHub.
- C3 carries "a resolved ZNE interval does not guarantee coverage of the
  ideal value (2 of 4 on job 3)" — an observation (n = 4), never a coverage
  rate. Methods defines the term only.
- Code MIT, data CC BY 4.0. Creators: name only for now.

Rules:
1. No QPU, no IBM service call, no new analysis. Raw records are never edited.
2. Every number in prose is a macro. Missing macro: machine-readable source →
   add to make_numbers.py and regenerate; only in a .md note → add to
   numbers_manual.tex with "% src: <file> §<section>". List every new macro.
3. Do not use the MSc thesis.
4. I commit and push myself: end with copy-paste git commands, nothing run.
5. Direct, plain, short sentences. If an instruction here contradicts the
   repository, say so and follow the repository.

----------------------------------------------------------------

TASK: Writing phase, Session 1 of 9 — Methods (paper/tex/sections/methods.tex).

Read first:
- paper/notes/status_after_s0.md; style.md (all; §0 decisions); 
  writing_scaffold.md §2 (pre-registration facts) and §3 (gaps).
- paper/notes/paper_outline.md: Part 1, and Part 2 "5 Methods" (~1 200
  words, Fig 3, Table 3).
- paper/notes/prompts_steps6-7.md ("The design", "Pre-declared criteria",
  "After step 7").
- paper/notes/hw_results.md §1–§9; alpha_robustness.md; zne_theory.md.
- resource_model.md, instance_family.md, sim_results.md: only for what Methods
  must define.

Scope: Methods says what was done and how, never what came out.
- Structure: the nine subsections already in methods.tex, in the outline's
  pipeline order (instances; metrics; noise scaling; scalar ZNE; reporting
  gate; pointwise; Mitiq cross-check; noise model and α; hardware protocol
  and pre-registration), plus the AI-use subsection.
- The circuit and the signed encoding (offset, guard bit) belong to Section 3
  (sec:algorithm), the closed forms to Section 4 (sec:resources). Methods
  points to them with \ref and does not repeat them.
- In scope: instance families and selection (463 instances, hardware subset =
  shallowest instance per cell, i.e. best cases); metrics; transpile-once and
  ISA-level folding, partial folding for non-integer λ; the named grids; the
  scalar and pointwise estimators; the Mitiq cross-check (same counts, same
  asymptote, same bootstrap); the bootstrap and the two reporting
  conventions; the calibration-scaled noise model and α̂; the three ibm_fez
  jobs (design, PUBs, shots, dates, QPU time); the job-3 pre-registration;
  the AI-use placeholder.
- Out of scope: resource results, simulation outcomes, scorecard verdicts,
  interpretation. State the pre-registered questions Q1–Q9 and their decision
  rules here (Q5 and Q9 are "reported, not tested"); their verdicts go in
  Hardware.

Specific requirements:
1. Pre-registration paragraph, truthful and exact (facts: writing_scaffold.md
   §2):
   - "Pre-registered" means: the pre-registration file
     (paper/hardware/preregistration_2026-10-29.json: questions, decision
     rules, thresholds and predictions), with the manifest, circuits, plan
     calibration and dry run, was committed to the public repository in commit
     \PreregCommit{} before job 3 was submitted. The design file it copies
     (design_job3.json) was committed earlier, in d84a6eb. Do not imply a
     third-party registry.
   - Give the commit time (\PreregCommitDate{} \PreregCommitTime{} UTC) and
     the job-3 creation time (\FezJobThreeCreatedDate{}
     \JobThreeCreatedTime{} UTC). Per D7, say the commit was on GitHub before
     submission because the submit script refused otherwise; quote no push
     time.
   - State that the scorecard was computed from the unchanged pre-registration
     file (its sha256 at scoring equals the one recorded at submission,
     \PreregShaShort{}…) with the analysis code frozen before the job, and
     that its deviations list is empty.
   - Per D6, do not mention the discarded plan.
   - Cite the archive with \ZenodoDOI.
2. ZNE reporting: define both conventions once. Reported values use
   REPORT_BOUNDS = clip (value and interval clipped to [P_u, 1]); error
   comparisons use the unclipped bootstrap. One sentence of reason each
   (clipping shrinks hi − lo at 1 and would bias SE_boot low:
   prompts_steps6-7.md "Pre-declared criteria").
3. Define "informative scale", "identifiable", "resolved" and "resolved
   interval" here (style.md §2), so Hardware and Discussion can use them.
   Methods does not state the coverage result.
4. Keep the "% TODO(Arturo): AI-use statement" placeholder. Do not write it.
5. Fig 3 (paper/figures/fig_pipeline.pdf, exists) and Table 3: write the
   captions and \label/\ref. Table 3 = the hardware protocol, one column per
   job, built in methods.tex from existing macros (device, optimisation
   level, SABRE seeds, twirling, DD, readout mitigation, grids, PUBs, shots,
   run dates, QPU seconds). This is a table of existing numbers, not a new
   analysis. If its rows are unclear, propose content in the report and leave
   a % TODO. Do not generate new figures.
6. Fix these known outline errors in the text, not in the outline
   (writing_scaffold.md G6–G8): twirling was 32 × 128 on job 1 and 32 × 384
   on jobs 2 and 3; hardware ZNE intervals used B = 500, the cross-job error
   comparison B = 2000; total QPU is \FezTotalQpuSeconds{} s, probe included.
7. Style: style.md exactly. At most three heading levels; past tense for what
   was done; present tense for equations and definitions; short sentences;
   no novelty claims.
8. Every sentence carrying a number or a fact from the notes gets a trailing
   "% src: <file> §<section>" comment, even when the number is a macro.
9. Open notation conflicts that Methods touches (style.md §6) — C4 (α_r),
   C5 (S survival vs family S), C6 (z), C7 (k), C13 (n as a count), C14
   ("3+" vs M3p), C18 (kept vs recovery), C19 (day vs job): do not resolve
   them. Write "% TODO(Arturo): <question>" at the spot and list them.

Done means:
- methods.tex drafted and compiling inside main.tex (no undefined macros or
  refs); make_numbers.py --check passes.
- Word count against the 1 200-word budget (flag outside ±15 %).
- Macros used, and macros added (with source).
- TODOs left in the file.
- Wording choices I should check (where the notes allowed more than one
  honest phrasing).
- Gaps the notes don't cover.
- Copy-paste git commands to commit and push.
```

## What changed against the ChatGPT brief, and why

| Brief said | Merged prompt says | Reason |
|---|---|---|
| State that an earlier plan was discarded, unrun, never pushed, identical design | Do not mention it | D6; and no evidence of it is in the repository (`writing_scaffold.md` §2 item 8) |
| "The design file was committed in 198346d" | The pre-registration file (with manifest, circuits, calibration, dry run) was committed in `198346d`; the design file earlier, in `d84a6eb` | `git show --stat 198346d` does not contain `design_job3.json`; `git log` puts it in `d84a6eb` |
| "Scorecard computed from the unchanged design file" | From the unchanged pre-registration file (sha256 match) | The scorecard reads the pre-registration, and its hash is the one checked |
| Job-3 submission time | Job-3 creation time from IBM (04:59:01 UTC), no push time | D7; IBM's record is the independent one |
| Questions Q1–Q8 | Q1–Q9, Q5 and Q9 "reported, not tested" | The pre-registration has nine questions |
| "Fold factors" | "Noise scale factor" | D2 |
| Methods covers the problem, signed encoding and circuit | Those stay in Sections 3 and 4; Methods points to them | The outline gives them their own sections; repeating them would cost words twice |
| Unanswered S0 questions (push time, DOI, license) | Answered; only the notation conflicts remain open | D7, DOIs and licenses were settled after S0 |
| (not in brief) | Fix G6–G8 in the text | Known errors in the outline's Methods plan |
