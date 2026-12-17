# Status after writing session 7 (Introduction, Conclusion, abstract), 2026-12-12

Section 1 (`paper/tex/sections/introduction.tex`), Section 9
(`paper/tex/sections/conclusion.tex`) and the abstract (`\abstract{}` in
`paper/tex/main.tex`) are drafted. Decisions K1–K7 of `paper/prompt_s7_ch19.md`
are applied as defaults. Nothing is committed.

**State of the tree at the start.** HEAD `df1e8b5`. Session 6 is committed,
but the working tree was not clean: the Sect. 2 rewrite of
`paper/prompt_bg_merge.md` (2026-12-11/12) was done and not committed
(`background.tex`, `main.tex` `\bibliography{paper}`, the `\cite` keys in
`algorithm.tex`, `methods.tex`, `resources.tex`, the untracked
`paper/tex/paper.bib` and `paper/prompt_bg_merge.md`). The repository wins over
the prompt, so this session follows it:

- The bibliography is `paper.bib`, not `soa-draper-thesis.bib` + `refs.bib`.
  `Karp1972` and `Preskill_2018` exist only in `soa-draper-thesis.bib`, and
  rule 3 forbids adding a .bib entry, so they are cited as
  `TODO-verify-karp1972` and `TODO-verify-preskill2018` (§5).
- Hamitouche et al. were removed from Sect. 2 (workshop proceedings), so the
  related-work sentence of `status_after_s6.md` §10 is used without them.
- The TODO-verify list of the prompt is out of date: the Sect. 2 rewrite
  resolved abughanem2025, bravomontes2024, gilliam, lancellotti2026,
  layer-fidelity, boyer1998, sabre, duchi2008 and qiskit with real keys.

Two patches (§11): the cumulative one against HEAD contains the uncommitted
Sect. 2 rewrite as well as this session; the session-only one is against the
tree as it was when this session started. `paper/tex/main_new.pdf`
(untracked) was not read, used or touched, and is in neither patch.

Clean build (`latexmk -C`, then `latexmk -pdf`, in a scratch copy of
`paper/tex` because a viewer locks `paper/tex/main.pdf`): 0 errors, 0 overfull
boxes, 0 undefined references, 0 multiply defined labels; undefined citations:
`TODO-verify-karp1972`, `TODO-verify-preskill2018` (new),
`TODO-verify-qiskit-aer` (Methods, as before). 35 pages (33 before). Older
warnings unchanged: family_table float too tall by 44.7 pt, duplicate hyperref
id `table.1` (`status_after_s6.md` §9), two "No positions in optional float
specifier" in Sect. 7. `make_numbers.py --check` passes (765 macros,
unchanged). `tests/test_paper_plotting.py`: 10 passed. No file went from i/lf
to w/crlf.

## 1. What Section 1 claims and cites

Six paragraphs (K1); one list, the contributions; no subsection.

1. **Subset Sum.** The decision problem; NP-complete
   (`TODO-verify-karp1972`, NP-completeness only, TRAP 3). Items of either
   sign. Checking a candidate is an addition and a comparison, so a circuit
   marks every solution at once: the oracle Grover search needs (Grover1997).
   Quadratically fewer oracle queries than exhaustive search, pointer to
   Sect. 2.1, no formula (TRAP 4).
2. **The oracle.** Compute, compare, uncompute (same sentence as Sect. 2.1).
   Draper adder (Draper2000): Fourier basis, controlled phases, no carry qubit;
   each item a classical number, so a set of rotations controlled by one qubit
   (beauregard2003, as in Sect. 3.1). Offset for negative items; no ancilla;
   index register (n) and sum register (b); pointer to Sect. 3. M is known for
   every instance, the paper characterizes the circuit (Sect. 3.3).
3. **NISQ and the three questions.** NISQ devices, gate errors limit the size
   of circuits that run reliably (`TODO-verify-preskill2018`; nothing on
   advantage). On ibm_fez the signal was lost to two-qubit gates and the QFT
   blocks and the Draper adder set their number (Sect. 8.1, its own sentence).
   Three questions: how many two-qubit gates the device affords; whether a
   calibration model with every error multiplied by one factor predicts later
   jobs; whether ZNE, which extrapolates expectation values, helps an algorithm
   whose output is a distribution.
4. **Earlier work and the gap.** Benoit, Schwartz and Cytron (ripple-carry
   adder, gate counts, IBM runs mentioned without results); Zheng et al.
   (amplitude amplification + phase estimation on two IBM devices, bib
   abstract only); Tenev, Nedev and Vitanov (phase oracles on Heron, highest
   success below the noiseless optimum); Liu and Cai (each bitstring
   probability as an expectation value, simulation). Each with the claim
   Sect. 2 makes, not larger. Then the narrowed novelty sentence of
   `status_after_s6.md` §10, verbatim, the one "to our knowledge" of Sect. 1,
   with the TODO to read Zheng2021, Chang2009 and the two referee leads. Pointer
   to Sect. 2 and Table 1.
5. **Contributions** (K2), each with its pointer:
   - C1 (Sect. 4): closed forms agreed with all 144 circuits; transpiled
     circuits have 1.25–2.08 (median 1.64) times the two-qubit gates of the
     ancilla-free reference (never "routing multiplies"); negative items add no
     two-qubit gate in the closed form, transpiled change −15 to 0.
   - C2 (Sects. 7.1, 7.2): kept 47 % at n = 2, 10–29 % at n = 3, at most 2 % at
     n = 4, "detectable but useless for search", on the shallowest instance per
     cell; α̂ = 3.18 [3.07, 3.35] described job 1 (fitted), predicted job 2 to
     RMS 0.058; job 3 "not held" (RMS 0.212), α_r "not reproducible" (TRAP 6:
     verdict in the same sentence).
   - C3 (Sects. 5.5, 7.3, 7.4): scalar extrapolation behind the reporting gate;
     the grid decided (Q3 "confirmed", on one circuit of job 3); without the
     gate our fits return their cap (376.6, 2275.0) and Mitiq, which floors
     points below random guessing, returned 3.547 (TRAP 5); a resolved interval
     contained the ideal on 2 of 4 job-3 fits (a count, TRAP 7).
6. **Paper map**, grouped.

Not in Sect. 1 (budget; TODO in the file): the guard bit (29–168 reference
two-qubit gates, needed by no target here), the diffuser takeover (n = 10 at
b = 6), the pointwise failure at M = 0, Q8 "does not reach", the a priori
survival test (about twice too far), EPLG.

## 2. What Section 9 claims

One paragraph of results, each with a pointer: C1 (closed forms, negative
items no two-qubit gate, 1.25–2.08, median 1.64); C2 (kept 47 %, 10–29 %, at
most 2 %; α̂ = 3.18 predicted job 2 to RMS 0.058 and its pre-registered test
on job 3 was "not held", RMS 0.212); C3 (the grid decided; the gate kept out
the capped fits 376.6 and 2275.0; the simplex output at M = 0 put all its mass
on one string). Then the practitioner sentence (K3), as what the data showed:
α̂ described the job it was fitted to and carried over only roughly; on job 3
the rule grid, planned from the kept signal in simulation at α̂, cut the SE by
about the predicted factor ("held", 1.875 against 1.739); a fit that passed
the gate could still miss (2 of 4 on job 3). Pointer to Sect. 8.5 for the
limits. Data and code: `\zenodourl`, `\repourl`. No citation, no "to our
knowledge", no future work beyond the pointer, no dynamic circuits (TRAP 11).

## 3. What the abstract claims

Problem; the Draper adder and the offset; what we did (exact gate counts, 463
instances simulated on a calibration-based noise model, three jobs on
ibm_fez, the third pre-registered); C1 (1.25–2.08, negative items add none in
the closed form); C2 (kept 47 %, 10–29 %, at most 2 %, "detectable, but
useless for search"; 3.18 fitted to the first job, predicted the second to RMS
0.058, pre-registered test on the third "not held", 0.212); C3 (the grid
decided; the reporting gate keeps out Mitiq's 3.547, obtained by flooring
points below random guessing; a resolved interval contained the ideal on 2 of
4 job-3 fits; per-string extrapolation collapsed onto one string at M = 0);
"Code and data are open." No citation, pointer or hedge (K4). Abstract sources
are listed per sentence in a `%%` block above `\abstract{}` (a comment inside
the argument would swallow the rest of the line).

## 4. Earlier paragraphs changed (and why)

- `background.tex` Table 1, AbuGhanem row: `AbuGhanem~\cite{...}` →
  `AbuGhanem \cite{...}`, so the citation can wrap in the 2.0 cm cell. It was
  the one overfull box of the build (1.3 pt), introduced by the Sect. 2
  rewrite when the key became a number. No word changed.
- `main.tex`: the abstract and its comment block only. Title and keywords stay
  TODO (K6).
- K5: Sect. 3.1 is unchanged. Its first sentence defines a solution
  (`\sum_k x_k a_k = T`); Sect. 1 now defines Subset Sum in words. Cut (C) of
  `status_after_s5.md` §8 is for you to decide.

## 5. Unverified citations (one line each, with the claim it carries)

New keys without an entry in `paper.bib`:
- `TODO-verify-karp1972`: Subset Sum (decision) is NP-complete (Sect. 1 ¶1).
  The entry exists, `soa-draper-thesis.bib:863` (`Karp1972`); copy it into
  paper.bib and change the key in introduction.tex.
- `TODO-verify-preskill2018`: NISQ devices; gate errors limit the size of the
  circuits that run reliably (Sect. 1 ¶3). The entry exists,
  `soa-draper-thesis.bib:428` (`Preskill_2018`); copy it and change the key.
  The wording follows what I take to be the paper's abstract; check it.

Already open, unchanged: `TODO-verify-qiskit-aer` (Methods, Aer noise model).

Entries in paper.bib still marked UNVERIFIED (incomplete author lists), now
also cited in Sect. 1: `benoit2024oracle` (ripple-carry oracle, gate counts,
IBM runs mentioned without results), `tenev2026grover` (phase oracles on
Heron, highest success below the noiseless optimum), `liu2025sampling`
(bitstring probability as an expectation value, simulation). Also
`miranskyy2026bounded` (Sects. 2, 8; not cited in Sect. 1).

## 6. Open TODO(Arturo) items

New in introduction.tex:
- Copy Karp1972 and Preskill_2018 into paper.bib, replace the two TODO keys.
- "Quadratically fewer oracle queries than a classical search through the
  subsets": true against exhaustive search; classical meet-in-the-middle
  algorithms need about 2^(n/2) steps, and a referee may raise it. The
  sentence claims nothing against them; add a clause if you want to pre-empt.
- Novelty sentence: read Zheng2021, Chang2009 and the referee leads
  (arXiv:2310.06623; the purported arXiv:2610.33139) before it is final. The
  same TODO stands in background.tex and discussion.tex.
- C1 and C3 leave out the guard bit, the diffuser takeover and the pointwise
  failure (budget); add any back in place of a number now there.

Other decisions for you: K5 (Sect. 3.1 first sentence, §4); title and
keywords (§9); the abstract, Sect. 1 and Sect. 9 are over budget (§7).

Carried over unchanged: every TODO(Arturo) of `status_after_s6.md` §4 that the
Sect. 2 rewrite kept, and `status_after_s5.md` §5.

New macros: none. `numbers_auto.tex` and `numbers_manual.tex` are unchanged.

## 7. Word count (prose only; comments, citations removed; macros and inline math one word)

| Part | Words | Budget | Over |
|---|---|---|---|
| Sect. 1 Introduction | 867 | ~800 | +8 % |
| Sect. 9 Conclusion | 296 | ~250 | +18 % |
| Abstract | 238 | ~200 | +19 % |

All within the 20 % of the stop rule. Proposed cuts, none removing a
contribution:
- Sect. 1 (≈ 70 words): (A) the Liu and Cai sentence (≈ 20; Sect. 2.2 has
  it); (B) "We allow items of either sign." (6; ¶2 says it); (C) the paper map
  in two sentences (≈ 20); (D) "with a simulation campaign and three jobs" in
  ¶3 (≈ 8; C2 says it).
- Sect. 9 (≈ 45): (A) the M = 0 sentence (≈ 20); (B) the Q4c parenthesis
  (≈ 8); (C) "of one iteration of the Draper-adder Grover circuit for signed
  Subset Sum" → "of the circuit" (≈ 10).
- Abstract (≈ 40): (A) the resolved-interval clause (≈ 15); (B) the M = 0
  sentence (≈ 12); (C) "the IBM Heron processor" (4); (D) "of the ideal excess
  over random guessing" → "of the ideal signal" (4; less exact).

## 8. Fig. hw-dtv placement (K7)

After this session: Sect. 7.5 starts on page 27, Fig. hw-dtv (Fig. 7) is at
the top of page 28, and the Section 8 heading is lower on page 28. The figure
now precedes the Sect. 8 heading on the page after its first reference (before:
two pages past the heading). Sect. 1 moved everything by two pages and the
float caught up. Proposed fix if it drifts again in session 8: load
`placeins` and put `\FloatBarrier` before `\section{Discussion}`, which keeps
every Sect. 7 float ahead of Sect. 8; not applied.

## 9. Title and keyword candidates (K6; not set in main.tex)

Titles:
1. *Draper-adder Grover search for Subset Sum on a heavy-hex processor:
   resource counts, a noise model that carries over only roughly, and when
   zero-noise extrapolation can be reported* (outline candidate 1, with "how
   far a scaled noise model carries over" made to match Q1 "not held").
2. *Grover search for signed Subset Sum on an IBM Heron processor: gate counts,
   signal loss and gated zero-noise extrapolation*
3. *Characterizing a Draper-adder Grover oracle for Subset Sum on noisy
   superconducting hardware*

Keywords (choose four to six): Grover search; Subset Sum; Draper adder;
quantum Fourier transform arithmetic; zero-noise extrapolation; noise model
calibration; superconducting qubits; pre-registration.

## 10. Claims that still need evidence

- Sect. 1 ¶1: NP-completeness (Karp1972, entry not yet in paper.bib).
- Sect. 1 ¶3: the NISQ sentence (Preskill_2018, wording to check).
- Sect. 1 ¶4: Benoit, Zheng, Tenev, Liu–Cai at the levels of Sect. 2
  (UNVERIFIED entries; Zheng2021 at bib-abstract level), and the novelty
  sentence (Zheng2021, Chang2009 and the two leads unread in full).
- Everything else in Sects. 1 and 9 and the abstract restates Sects. 4–8.

## 11. Files

`introduction.tex`, `conclusion.tex`, `main.tex` (abstract), `background.tex`
(Table 1 tie, §4), this note, `paper/prompt_s8_final.md`.

Patches, written with `git diff --binary --no-textconv` (new files via
`--no-index`), checked by applying to a `git archive` export of HEAD with
`core.autocrlf=false`:
- `Claude outputs/paper_s7_ch19_cumulative.patch`: against HEAD `df1e8b5`;
  holds the uncommitted Sect. 2 rewrite (with `paper.bib` and
  `prompt_bg_merge.md`) and this session.
- `Claude outputs/paper_s7_ch19_only.patch`: this session alone, against the
  tree at the start of the session (apply it after committing the Sect. 2
  rewrite). It carries no PDF (the PDF at the start was not saved); the
  cumulative patch carries `main.pdf` as a binary hunk. `.pdf` was forced to
  binary through a scratch attributes file, because git's heuristic takes
  this PDF for text.

The compiled PDF: `Claude outputs/main_s7_ch19.pdf` (`paper/tex/main.pdf` is
locked by a viewer; rebuild there after closing it).
