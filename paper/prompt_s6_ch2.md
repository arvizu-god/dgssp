# Prompt: writing session 6, Section 2 (Background and related work) with Table 1 (prepared 2026-12-01, updated 2026-12-03)

Update of 2026-12-03: the thesis literature review (Chapter 1) was read
against `soa-draper-thesis.bib`; the result is
`paper/notes/thesis_soa_review.md`. It adds Zheng et al. 2021 (a Subset Sum
algorithm run on two IBM devices), which forces the narrower novelty claim
of J7, plus citations for J3 and J4 and traps 7–10. Target journal changed
to Quantum Information Processing. Commit `thesis_soa_review.md` and this
file before starting.

Drafts Section 2 (`paper/tex/sections/background.tex`) and Table 1, the
positioning table (gap G1), with one review at the end, in the format of
`prompt_s5_ch34.md`. Built from `paper/notes/status_after_s5.md`,
`paper_outline.md` Part 1 §1.4 and Part 2 §2, and what Sects. 3–8 already say
about earlier work. Where this prompt and the repository disagree, the
repository wins: say so and follow it. Commit sessions 2–5 before starting,
so this session's patch is against a clean HEAD. Paste the block below into a
new Claude Code session at the repository root.

Why Section 2 now: Sects. 3–8 are drafted, so Sect. 2 can position exactly
what they claim, and Sect. 8.4 already names four earlier works that Sect. 2
must introduce first. About 700 words plus Table 1.

Plan for the sessions left:

| Session | Work |
|---|---|
| 6 | Sect. 2 and Table 1 (this prompt) |
| 7 | Sect. 1 (Introduction), Sect. 9 (Conclusion), the abstract |
| 8 | Appendices, declarations, one full read-through, submission files |

```
PROJECT CONTEXT — Paper A (Draper–Grover Subset Sum on heavy-hex hardware)

I am Arturo Arvizu. I am writing a journal paper for Quantum Information
Processing (Springer Nature, sn-jnl, sn-mathphys-num), US English, from my repository
github.com/arvizu-god/dgssp (package dgssp, Qiskit 2.x). The evidence is
frozen: a 463-instance simulation campaign on fake_marrakesh, three ibm_fez
jobs (the third pre-registered), and the resource sweep
(paper/data/resources.json), archived on Zenodo.

Environment: Windows, repo root C:\Users\Arturo Arvizu\python\dgssp. Run
Python as `conda run -n dgssp-paper python ...` (write multi-line Python to a
script file; conda run refuses arguments with newlines). The base `python`
on PATH has no dgssp. Run latexmk through Git Bash (MiKTeX's latexmk needs
Perl), in paper/tex. If a PDF viewer locks paper/tex/main.pdf, build in a
copy in the scratchpad. Line endings: the repo has core.autocrlf=false, the
system gitconfig true. Edit files with the Edit tool or with Python that
writes bytes as read; Path.write_text on Windows turns LF into CRLF. Check
`git ls-files --eol -m` before the hand-off: no file may go from i/lf to
w/crlf. In Bash heredocs, write regex backslashes through a file written
with the Write tool (a heredoc collapsed "\\" in session 5).

State at the start of this session:
- Sections 3–8 are drafted. Sections 1, 2 and 9 are stubs.
- background.tex holds its %% header and two TODO lines. No source file for
  Table 1 exists (G1): it is hand-written, not generated.
- Clean build: only TODO-verify citations undefined (boyer1998, sabre,
  duchi2008, qiskit-aer, qiskit). Older warnings that are not this session's
  job: family_table float too tall by 45 pt, duplicate hyperref id table.1
  (Table 1 itself may fix this: check), two "No positions in optional float
  specifier" in Sect. 7. Fig. hw-dtv floats one page past the Section 8
  heading; report where it lands, do not fix.
- Read paper/notes/thesis_soa_review.md first (all: what each pool citation
  can support, at which level of evidence, and the thesis errors not to
  copy), then status_after_s5.md (§0 the guard bit, §10 the C1 sentence),
  then status_after_s4.md §1 (8.4) and §8 (C2, C3).

USE THE WRITING SKILL. Load scientific-prose:scientific-prose before writing a
line and follow it for every sentence: one claim per paragraph, claim first;
say what a cited work shows, not that it exists (pattern E); no "has
attracted attention", no stacked citations (pattern D); no inflated
significance; no "rather than"/"not X but Y" unless a real reader holds X;
one name per object ("Draper adder" every time). Run the self-audit and the
grep on background.tex and every paragraph you change elsewhere.

Headings: plain noun phrases ("Grover oracles for Subset Sum", "Grover search
on hardware", "Zero-noise extrapolation"), no questions, no story titles.

Rules:
1. No QPU, no IBM service call, no new analysis or simulation, no web search
   unless I approve it in chat. Sect. 2 states what other papers show; it
   reports no result of ours beyond pointers to Sects. 4–8.
2. Every number in prose is a macro. A number from another paper (a qubit
   count, a success probability) goes in numbers_manual.tex with
   "% src: <note> §<section> (<paper>)" and only if a note quotes it. Never
   estimate.
3. Citations: cite only keys in soa-draper-thesis.bib or refs.bib. Every
   refs.bib entry is UNVERIFIED: attribute to it only what the notes say it
   shows, one claim per citation, and list each use. Works the notes cite
   without a key (writing_scaffold.md G13: Gilliam et al.; Lancellotti et al.;
   AbuGhanem; Bravo-Montes et al.; IBM layer fidelity / EPLG; Sankar et al.,
   which could not be found) get \cite{TODO-verify-<topic>} and a line in
   your list; do not invent bibliographic data. A pool entry
   (soa-draper-thesis.bib) carries only what thesis_soa_review.md says it
   shows, at the level given there (bib abstract, bib title, or "thesis
   says"; a "thesis says" claim is not usable as fact). Never add or edit a
   .bib entry. giurgicatiron2020folding
   (refs.bib) duplicates GiurgicaTiron2020 (pool, used in Methods): use the
   pool key and say so.
4. Keep my notation (style.md D1–D13) and terminology: Draper adder; index
   register, sum register; target comparison; diffuser; reporting gate;
   scalar and pointwise extrapolation; ancilla-free reference; P_sol, P_u,
   D_TV; "to our knowledge" once, for the hardware-data claim only.
5. Prose is about the science: no commit hashes, job IDs, dates of our runs,
   function names. Provenance in "% src:" comments only.
6. Table 1 positions this paper; it does not rank. Columns (outline §2):
   adder / oracle type, signed items?, hardware data?, largest n on hardware,
   mitigation. Each cell of another paper's row comes from a note
   (paper_outline.md §1.4, status_after_s4.md §1, thesis_soa_review.md §1)
   or is "not reported";
   never fill a cell from memory. Our row points to Sects. 4–7.
7. I commit and push myself. Never commit. Hand back files and a cumulative
   patch.

Working protocol:
- Decisions J1–J7 first, then Table 1, then the subsections in order, then
  the Sect. 8.4 recheck (J6, J7), then the status note. Do not stop between
  subsections.
- After each subsection: make_numbers.py --check, a latexmk build, the
  skill's grep.
- Stop and ask me only if (i) a note contradicts this prompt in a way that
  changes a claim about another paper, (ii) a Table 1 cell has no source in
  the notes and the row would be empty without it, or (iii) Sect. 2 passes
  about 850 words and the cut is not obvious. Any other judgment call: make
  it, leave "% TODO(Arturo): ...", and list it.
- At the end: rebuild from clean (latexmk -C, then latexmk -pdf): 0 errors,
  0 overfull boxes, 0 undefined references, 0 multiply defined labels; only
  TODO-verify citations may be undefined; make_numbers.py --check passes;
  tests/test_paper_plotting.py passes. Report that in one line, then give
  me, outside the LaTeX: (a) open TODO(Arturo) items and new macros,
  (b) unverified citations, one line each with the claim it carries,
  (c) claims that still need evidence, (d) word count per subsection with
  proposed cuts if over budget, (e) where Fig. hw-dtv lands.
- Write "% src:" after every sentence that carries a number or a claim from
  a file, with a space before the %.

----------------------------------------------------------------

DECISIONS (defaults; I may override at review). Apply these first.

J1 Structure, about 700 words, four subsections:
     2.1 sec:bg-oracles   Grover oracles for Subset Sum (~200; Table 1)
     2.2 sec:bg-hardware  Grover search on hardware (~150)
     2.3 sec:bg-zne       Zero-noise extrapolation and sampling (~200)
     2.4 sec:bg-models    Noise models of a device (~150)
   Keep the %% header block; the label sec:background stays.
J2 Table 1: label tab:positioning, placed in 2.1, booktabs, \footnotesize,
   one row per work the notes describe (Benoit et al. 2410.01775;
   Zheng et al. 2021 [Zheng2021]; Gilliam et al.; Lancellotti et al.;
   Tenev et al. 2604.23228; AbuGhanem 2025) and our row last. A work whose
   cells the notes do not give is left out of the table, not filled with
   guesses; say which in the status note. Zheng2021's cells come from its
   bib abstract (thesis_soa_review.md §1): amplitude amplification with
   quantum phase estimation; hardware data yes (ibmq_santiago,
   ibmq_bogota); signed items, largest n on hardware and mitigation "not
   reported". Chang2009 and Anikeeva2021 stay out of the table (title only).
J3 The Draper adder [Draper2000] is defined in Sect. 3, which already cites
   it; 2.1 does not redefine it. 2.1 gives one sentence each to:
   (a) the contrast with ripple-carry adders (Cuccaro2004; Gidney2018 only
   if the sentence uses it), which Benoit et al. use;
   (b) Fourier-basis addition of a classical constant (beauregard2003), the
   form of our item additions (algorithm.tex lines 16–17), at the level of
   thesis_soa_review.md §2;
   (c) QFT arithmetic on signed integers (Sahin2020), the prior work our
   offset encoding is set against, without describing how Sahin represents
   signs.
   RuizPerez2017 only for QFT arithmetic in general. At most one sentence
   each, optional: asymptotic quantum algorithms (Bernstein2013, exponent
   below 0.25, from its bib abstract, fault-tolerant regime) and
   variational or annealing approaches (Zheng2024, Jiang2023, title level).
   No gate counts of ours (they are Sect. 4's). If (b) shows that
   algorithm.tex line 17 should cite beauregard2003, add the citation there
   and list the change; reword nothing else in Sect. 3.
J4 2.3 introduces ZNE as Methods uses it (Temme2017, Li2017, Kandala2019 on
   hardware, GiurgicaTiron2020 folding, LaRose2022 Mitiq, Cai2023 review,
   zne2023bestpractices, miranskyy2026bounded). Kandala2019 is the place to
   say that ZNE on hardware has mitigated expectation values (energies);
   that sets up the sampling case. Schultz2022 (time-correlated noise and
   noise scaling) and Pascuzzi2022 (cost of noise scaling against
   statistical error) may carry one sentence each where they bear on the
   fold grid, at title level, each with "% TODO(Arturo): check against the
   paper". Then Liu and Cai (liu2025sampling): bitstring probabilities as
   projector expectations, in simulation. Our scalar and pointwise
   estimators are named and pointed to Sects. 5.4 and 5.6; their results
   stay in Sects. 6–8.
J5 2.4: Bravo-Montes et al. and Díaz Agreda et al. (diazagreda2026volunteer)
   compare devices with noise models; IBM's layer-fidelity benchmark (EPLG)
   as Sect. 8.2 uses it. One closing sentence says what Table 1's rows do not
   contain, with "to our knowledge" once, worded as in J7, matching
   Sect. 8.4.
J6 Recheck Sect. 8.4 (discussion.tex, label sec:disc-prior) against
   Sect. 2: every work 8.4 names must be introduced in Sect. 2 first, with
   the same claim; 8.4 keeps the comparison, Sect. 2 the description. Remove
   any sentence in Sect. 2 that repeats 8.4's comparison.
J7 Narrow the novelty claim. Zheng et al. (Zheng2021, bib abstract) ran a
   Subset Sum algorithm built from amplitude amplification and quantum
   phase estimation on ibmq_santiago and ibmq_bogota. So the sentence in
   sec:disc-prior, "the first hardware data for Grover search on Subset Sum
   with an arithmetic oracle", no longer holds as written. In 8.4 and in
   the closing sentence of 2.4, narrow it to the Draper-adder oracle and
   keep the error-factor part, for example: "to our knowledge,
   Sect.~\ref{sec:hardware} gives the first hardware data for Grover search
   on Subset Sum with a Draper-adder oracle, with one error factor tested
   on later jobs, including a pre-registered test that did not hold." Claim
   nothing about Zheng et al. beyond the bib abstract (nothing about their
   mitigation, largest n or signs). Put "% TODO(Arturo): read Zheng2021
   (and Chang2009) in full; confirm the narrowed claim" next to both
   sentences.

----------------------------------------------------------------

TASK: Writing phase, session 6 of 8 — Section 2 (Background and related work)
and Table 1.

Read first:
- paper/tex/sections/background.tex (stub), discussion.tex 8.4, methods.tex
  5.3–5.6 (what Sect. 2 must introduce), algorithm.tex 3.1 (Draper adder
  sentence), main.tex preamble.
- paper/notes/paper_outline.md Part 1 §1.4 (the novelty table: the source of
  Table 1) and Part 2 §2; writing_scaffold.md §3 (G1, G13); style.md (all);
  status_after_s5.md; status_after_s4.md §1 and §5; thesis_soa_review.md.
- paper/tex/refs.bib (all, with its UNVERIFIED comments) and the entries of
  soa-draper-thesis.bib you cite.

TRAPS
1. Benoit, Schwartz, Cytron (2410.01775): ripple-carry adder, positive items,
   gate counts; they say IBM hardware results were "disappointing" but report
   none (outline §1.4). Write "report no hardware data", as Sect. 8.4.
2. Tenev et al.: success peaks below r_opt on Heron with phase oracles,
   3–6 qubits. "Known qualitatively" (outline §1.4): Sect. 2 states their
   result; it does not claim ours is new on that point.
3. Liu and Cai: a framework, in simulation, PEC-focused; do not say they
   tested ZNE on hardware or analyzed the near-uniform failure.
4. Sankar et al. (npj QI 2024): could not be found. Leave it out.
5. "Grover on hardware is studied only with simple phase oracles" (outline
   §1) is false after Zheng2021 and was universal anyway. Do not write it:
   say what Tenev et al. and AbuGhanem used, and what Zheng et al. used.
6. No "advantage" or "speedup"; Grover's quadratic query bound may be stated
   once with Grover1997.
7. Do not copy numbers from the thesis literature review: the exponents
   0.3113n (Howgrave-Graham and Joux) and 0.218n (Bonnetain et al.) are
   unchecked. The only exponent allowed is Bernstein2013's "below 0.25"
   (bib abstract), and only if 2.1 needs it.
8. Do not cite AbdAlsabour2020, Biesner2022 or Zielewski2022 for quantum
   Subset Sum work (thesis_soa_review.md §7).
9. Chang2009: the thesis says it used an NMR quantum computer; the entry has
   no abstract. Do not cite it as hardware data. Leave it out of the prose,
   or mention it only in a TODO(Arturo) comment.
10. Do not reuse thesis sentences: they stack citations (pattern D) and
    misspell Giurgica-Tiron. Write Sect. 2 from the notes.

Hand-off at the end of the session:
- background.tex, every earlier paragraph you changed (say why), the numbers
  files if touched, a cumulative patch against the current HEAD (figures as
  binary: git diff --binary --no-textconv; new files via git diff
  --no-index; check it applies to a git archive export with
  core.autocrlf=false), and the compiled main.pdf.
- A status note paper/notes/status_after_s6.md: what Sect. 2 claims and
  cites, every new macro, open TODO(Arturo) items, unverified citations, the
  word count, where Fig. hw-dtv lands, and the related-work sentence the
  Introduction will reuse. End it with the prompt for session 7 (Sects. 1, 9
  and the abstract) as paper/prompt_s7_ch19.md, in this format. Session 7
  must cite Karp1972 (NP-completeness) and Preskill_2018 (NISQ) in the
  Introduction and reuse the narrowed novelty sentence of J7.
```

## Why these decisions

- **J2** keeps Table 1 to what `paper_outline.md` §1.4 says about each work;
  the outline's own verdict column ("novel", "known") is ours and belongs in
  Sect. 8.4 and the Introduction, not in the table.
- **J5** matches Sect. 8.4's novelty sentence, so "to our knowledge" appears
  once in Sect. 2 and once in 8.4, for the same claim.
- **J6**: session 4 wrote 8.4 before Sect. 2 existed; 8.4 names Tenev et al.,
  Benoit et al., Liu and Cai and Miranskyy et al.
- **J7**: Zheng2021 is in the thesis bibliography but in none of the notes,
  so outline §1.4's "no hardware data found" missed it. Its abstract is
  enough to rule out the old wording, not enough to say how far the
  narrowed wording holds; hence the TODO until Arturo reads the paper.
- **J3 (b), (c)**: the oracle adds classical items, which is Beauregard's
  form of Fourier addition, and the signed encoding (C1) needs to be placed
  next to Sahin's signed QFT arithmetic before a referee does it.
- **TRAP 4** is outline §1.4's "Open gap from WP0".
