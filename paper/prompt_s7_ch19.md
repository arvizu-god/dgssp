# Prompt: writing session 7, Section 1 (Introduction), Section 9 (Conclusion) and the abstract (prepared 2026-12-03)

Drafts the Introduction (`paper/tex/sections/introduction.tex`), the
Conclusion (`paper/tex/sections/conclusion.tex`) and the abstract (the
`\abstract{}` of `paper/tex/main.tex`), with one review at the end, in the
format of `prompt_s6_ch2.md`. Built from `paper/notes/status_after_s6.md`,
`status_after_s5.md` §10 (C1), `status_after_s4.md` §8 (C2, C3),
`paper_outline.md` Part 2 "Abstract", §1 and §9, and what Sects. 2–8 already
say. Where this prompt and the repository disagree, the repository wins: say
so and follow it. Commit session 6 (and `thesis_soa_review.md`,
`prompt_s6_ch2.md`) before starting, so this session's patch is against a
clean HEAD. Paste the block below into a new Claude Code session at the
repository root.

Why these three now: Sects. 2–8 are drafted, so the Introduction, the
Conclusion and the abstract can state exactly what they show. About 800 +
250 + 200 words.

Plan for the sessions left:

| Session | Work |
|---|---|
| 7 | Sect. 1, Sect. 9, the abstract (this prompt) |
| 8 | Appendices, declarations, one full read-through, submission files |

```
PROJECT CONTEXT — Paper A (Draper–Grover Subset Sum on heavy-hex hardware)

I am Arturo Arvizu. I am writing a journal paper for Quantum Information
Processing (Springer Nature, sn-jnl, sn-mathphys-num), US English, from my
repository github.com/arvizu-god/dgssp (package dgssp, Qiskit 2.x). The
evidence is frozen: a 463-instance simulation campaign on fake_marrakesh,
three ibm_fez jobs (the third pre-registered), and the resource sweep
(paper/data/resources.json), archived on Zenodo.

Environment: Windows, repo root C:\Users\Arturo Arvizu\python\dgssp. Run
Python as `conda run -n dgssp-paper python ...` (write multi-line Python to a
script file with the Write tool; conda run refuses arguments with newlines,
and a Bash heredoc can turn "\r" in a Python string into a carriage return).
The base `python` on PATH has no dgssp. Run latexmk through Git Bash (MiKTeX's
latexmk needs Perl), in paper/tex. If a PDF viewer locks paper/tex/main.pdf,
build in a copy in the scratchpad. Line endings: the repo has
core.autocrlf=false, the system gitconfig true. Edit files with the Edit tool
or with Python that writes bytes as read; Path.write_text on Windows turns LF
into CRLF. Never write a backslash through sed's replacement text (sed turned
"\raggedright" into a carriage return in session 6). Check
`git ls-files --eol -m` before the hand-off: no file may go from i/lf to
w/crlf.

State at the start of this session:
- Sections 2–8 are drafted. Sections 1 and 9 and the abstract are stubs; the
  title and keywords are TODO(Arturo) in main.tex.
- Clean build: only TODO-verify citations undefined (abughanem2025,
  bravomontes2024, gilliam, lancellotti2026, layer-fidelity, boyer1998,
  sabre, duchi2008, qiskit-aer, qiskit). Older warnings that are not this
  session's job: family_table float too tall by 45 pt, duplicate hyperref id
  table.1 (cause: the appendix restarts the table counter; status_after_s6
  §9; session 8), two "No positions in optional float specifier" in Sect. 7.
  Fig. hw-dtv (Fig. 7) is on page 27, two pages past the Section 8 heading
  (page 25); report where it lands after Sect. 9 has text.
- Read paper/notes/status_after_s6.md first (all: §1 what Sect. 2 claims,
  §10 the related-work and novelty sentences for the Introduction, §12 the
  changes made after the referee report, which override §1 where they
  differ), then
  status_after_s5.md §10 (C1), then status_after_s4.md §8 (C2, C3, the
  abstract warnings, the practitioner sentence).

USE THE WRITING SKILL. Load scientific-prose:scientific-prose before writing a
line and follow it for every sentence: one claim per paragraph, claim first;
say what a cited work shows, not that it exists; no inflated significance; no
"rather than"/"not X but Y" unless a real reader holds X; one name per object
("Draper adder" every time). Run the self-audit and the grep on
introduction.tex, conclusion.tex, the abstract and every paragraph you change
elsewhere.

Headings: the Introduction and the Conclusion have no subsections. If one is
needed, a plain noun phrase, no question, no story title.

Rules:
1. No QPU, no IBM service call, no new analysis or simulation, no web search
   unless I approve it in chat. The three parts report only results that
   Sects. 4–8 already state, each with a pointer (the abstract has no
   pointers and no citations).
2. Every number in prose and in the abstract is a macro that already exists
   (numbers_auto.tex or numbers_manual.tex). A new macro only for a number a
   note quotes, with "% src: <note> §<section>". Never estimate or re-round.
3. Citations: cite only keys in soa-draper-thesis.bib or refs.bib, at the
   level status_after_s6.md §5 and thesis_soa_review.md give. The
   Introduction must cite Karp1972 (NP-completeness of Subset Sum,
   thesis_soa_review.md §6) and Preskill_2018 (NISQ). Bellman1954503 is
   already cited in Methods. Garey1979 optional. A work Sect. 2 introduces is
   cited in the Introduction with the same claim, never a larger one. Never
   add or edit a .bib entry; a missing reference is \cite{TODO-verify-<topic>}
   and a line in your list.
4. Keep my notation (style.md D1–D13) and terminology: Draper adder; index
   register, sum register; target comparison; diffuser; reporting gate;
   scalar and pointwise extrapolation; ancilla-free reference; P_sol, P_u,
   D_TV, S_surv, α̂; "pre-registered" for job 3 only (D1); "post hoc"
   labelled; scorecard verdicts in their own words (held, not held,
   indistinguishable, confirmed, not reproducible, does not reach).
5. Prose is about the science: no commit hashes, job IDs, dates of our runs,
   function names. Provenance in "% src:" comments only.
6. "To our knowledge" once in the Introduction, for the narrowed hardware-data
   claim of status_after_s6.md §10, worded as there; nowhere in the
   Conclusion or the abstract. No "first" without it.
7. I commit and push myself. Never commit. Hand back files and a cumulative
   patch.

Working protocol:
- Decisions K1–K7 first, then the Introduction, then the Conclusion, then the
  abstract, then the status note. Do not stop between parts.
- After each part: make_numbers.py --check, a latexmk build, the skill's grep.
- Stop and ask me only if (i) a contribution sentence needs a number that no
  macro carries and no note quotes, (ii) a note contradicts this prompt in a
  way that changes a claim, or (iii) a part passes its budget by more than
  20 % and the cut is not obvious. Any other judgment call: make it, leave
  "% TODO(Arturo): ...", and list it.
- At the end: rebuild from clean (latexmk -C, then latexmk -pdf): 0 errors,
  0 overfull boxes, 0 undefined references, 0 multiply defined labels; only
  TODO-verify citations may be undefined; make_numbers.py --check passes;
  tests/test_paper_plotting.py passes. Report that in one line, then give
  me, outside the LaTeX: (a) open TODO(Arturo) items and new macros,
  (b) unverified citations, one line each with the claim it carries,
  (c) claims that still need evidence, (d) word count per part with proposed
  cuts if over budget, (e) where Fig. hw-dtv lands, (f) two or three title
  candidates and four to six keywords for me to choose from (do not set
  them in main.tex).
- Write "% src:" after every sentence that carries a number or a claim from
  a file, with a space before the %.

----------------------------------------------------------------

DECISIONS (defaults; I may override at review). Apply these first.

K1 Introduction, about 800 words, six paragraphs (outline Part 2 §1):
     (1) Subset Sum: the decision problem, NP-complete [Karp1972]; checking
         a candidate is an addition and a comparison, which makes it a
         Grover target (~120);
     (2) the arithmetic oracle: compute Σ x_k a_k in superposition with the
         Draper adder, compare with the target, uncompute; no carry qubit;
         pointer to Sect. 3 (~120);
     (3) NISQ hardware [Preskill_2018] and the three questions the paper
         answers: how many two-qubit gates a device affords this circuit,
         whether a calibration-based noise model predicts it, whether ZNE
         helps an algorithm whose output is a distribution (~150);
     (4) related work and the gap: the sentence of status_after_s6.md §10
         and the narrowed novelty sentence, pointer to Sect. 2 and Table 1
         (~150);
     (5) contributions C1–C3 as a three-item list (the one allowed list),
         each with its key number and a pointer (~200);
     (6) paper map, one sentence per section or grouped (~60).
K2 Contributions: C1 from status_after_s5.md §10, C2 and C3 from
   status_after_s4.md §8, each rechecked against Sects. 4, 7 and 8 as
   drafted; every number an existing macro. C1 says "transpiled circuits have
   1.25–2.08 (median 1.64) times the two-qubit gates of the ancilla-free
   reference", never "routing multiplies"; signed items "no two-qubit gate in
   the closed form" with the transpiled range.
K3 Conclusion, about 250 words (outline §9): one sentence per contribution
   with its number, the practitioner sentence of status_after_s4.md §8
   ("scale your simulator by a factor from the same job and expect it to
   carry over only roughly; plan the grid from the device's kept signal;
   report only resolved fits"), reworded as a statement of what the data
   showed, and the data and code availability sentence with \zenodourl and
   \repourl. No new claim, no future work beyond a pointer to Sect. 8.5.
K4 Abstract, about 200 words (outline Part 2 "Abstract"): problem; what we
   did (resource model, 463-instance simulation, three ibm_fez jobs, the
   third pre-registered); three findings with numbers; one closing line that
   code and data are open. No citation, no pointer, no "to our knowledge".
K5 Sect. 3.1 cut (C) of status_after_s5.md §8 (the definition of a solution
   in its first sentence): leave Sect. 3 unchanged even if the Introduction
   defines Subset Sum; list it for my decision.
K6 Title and keywords stay TODO(Arturo) in main.tex; propose candidates in
   the reply and the status note (start from outline Part 2 "Title"; the
   first candidate says "noise model carries over", which must match the Q1
   verdict "not held").
K7 Fig. hw-dtv: report the page of the Section 8 heading and of the figure;
   propose one fix in the status note; do not move it.

----------------------------------------------------------------

TASK: Writing phase, session 7 of 8 — Section 1 (Introduction), Section 9
(Conclusion) and the abstract.

Read first:
- paper/tex/sections/introduction.tex and conclusion.tex (stubs), main.tex
  (abstract, title, keywords), background.tex (all of Sect. 2 and Table 1),
  discussion.tex (Sect. 8, in particular 8.4 and 8.5), the first paragraph
  of each of Sects. 4–7.
- paper/notes/status_after_s6.md; status_after_s5.md §10; status_after_s4.md
  §8; paper_outline.md Part 1 §1.3 and Part 2 "Title", "Abstract", §1, §9;
  style.md (all); thesis_soa_review.md §6.
- The bib entries you cite (Karp1972, Preskill_2018, and any other).

TRAPS
1. outline Part 2 §1 says "their behaviour on hardware is not reported" and
   "Grover on hardware is studied only with simple phase oracles". Both are
   false after Zheng2021 (thesis_soa_review.md §1). Use the sentences of
   status_after_s6.md §10 instead.
2. Zheng2021: claim nothing beyond its bib abstract (no mitigation, largest
   n or signs). Keep the TODO(Arturo) to read it in full next to the novelty
   sentence.
3. Karp1972: cite for NP-completeness only; do not say what Karp named the
   problem or how it was reduced.
4. Preskill_2018: cite for the NISQ term and the regime; no claim about
   "advantage". No "advantage" or "speedup" anywhere. Grover's quadratic
   query bound is stated once, in Sect. 2.1; the Introduction may refer to
   it without the formula.
5. The abstract must not reuse hw_review_wp7.md §6: "within 0.05 on three of
   four" needs Q1 "not held" beside it, and "3.55 for a probability" is
   Mitiq's value through its floor (say so, or use the capped fits that the
   gate keeps out, 376.6 and 2275.0, Sect. 7.4).
6. α̂ carries over "only roughly": RMS 0.058 on job 2 (out of sample), "not
   held" on the pre-registered job 3 (RMS 0.212), per-circuit factor "not
   reproducible". Never write that the factor "predicts" the device without
   the job-3 verdict in the same sentence.
7. "Resolved" is not "correct": a resolved interval contained the ideal on
   2 of 4 job-3 fits; a count, not a coverage rate.
8. n = 4 is "detectable but useless for search" (style.md §4); the signal
   kept at n = 4 is at most 2 %, on the shallowest instance per cell.
9. The survival estimate is an estimate, never a bound; the a priori
   survival test was about twice too far out.
10. EPLG accounts for part of α (1.43–1.49 against 3.18), "reported, not
    tested"; do not name crosstalk as the cause.
11. Dynamic-circuit counting: no note defines it; leave it out of the
    Conclusion.
12. Do not restate Sect. 2's descriptions at length: the Introduction cites
    each work once with one claim and points to Sect. 2.

Hand-off at the end of the session:
- introduction.tex, conclusion.tex, main.tex (abstract only), every earlier
  paragraph you changed (say why), the numbers files if touched, a
  cumulative patch against the current HEAD (figures as binary: git diff
  --binary --no-textconv; new files via git diff --no-index; check it
  applies to a git archive export with core.autocrlf=false), and the
  compiled main.pdf.
- A status note paper/notes/status_after_s7.md: what Sects. 1 and 9 and the
  abstract claim and cite, every new macro, open TODO(Arturo) items,
  unverified citations, the word counts, where Fig. hw-dtv lands, the title
  and keyword candidates. End it with the prompt for session 8 (appendices,
  declarations, one full read-through, submission files) as
  paper/prompt_s8_final.md, in this format. Session 8 must fix the duplicate
  hyperref id table.1 (status_after_s6.md §9), resolve or list every
  TODO-verify citation, and check QIP's policy on AI-assisted writing.
```

## Why these decisions

- **K1** follows outline Part 2 §1, with the gap paragraph rebuilt from Sect.
  2: the outline's gap sentence predates Zheng2021 (TRAP 1).
- **K2** reuses the contribution texts already rechecked in sessions 4 and 5,
  so the Introduction, the Conclusion and the abstract say the same thing
  with the same numbers.
- **K4**: the abstract is read alone, so it carries no pointer or citation
  and no hedge that needs Sect. 2 to make sense.
- **K5, K6, K7** are decisions for Arturo; the session prepares them.
- **Rule 6**: "to our knowledge" then appears three times in the paper (Sects.
  1, 2 and 8.4), always for the same narrowed claim.
