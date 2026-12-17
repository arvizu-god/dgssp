# Prompt: rewrite of Section 2 (Background) into two subsections, with fewer references (prepared 2026-12-11)

Arturo's review of the session-6 draft of Sect. 2: the "X and Y did Z [ref]"
sentences work, but four short subsections read oddly for a background
section. Merge 2.1 + 2.2 and 2.3 + 2.4, drop the citations that carry no claim
the paper needs, and move the paper to its own bibliography file
(`paper/tex/paper.bib`, already written; it is untracked). Paste the block
below into a new Claude Code session at the repository root.

```
PROJECT CONTEXT: Paper A (Draper-Grover Subset Sum on heavy-hex hardware)

I am Arturo Arvizu. I am writing a journal paper for Quantum Information
Processing (Springer Nature, sn-jnl, sn-mathphys-num), US English, from my
repository github.com/arvizu-god/dgssp. The evidence is frozen. This session
edits prose and the bibliography setup only.

Environment: Windows, repo root C:\Users\Arturo Arvizu\python\dgssp. Run
Python as `conda run -n dgssp-paper python ...` (multi-line Python goes in a
script file). Run latexmk through Git Bash, in paper/tex; if a PDF viewer
locks main.pdf, build in a scratch copy. Line endings: edit with the Edit
tool or with Python that writes bytes as read (Path.write_text on Windows
turns LF into CRLF). Check `git ls-files --eol -m` before the hand-off: no
file may go from i/lf to w/crlf. Do not commit: I commit myself.

USE THE WRITING SKILL. Load scientific-prose before writing a line and follow
it for every sentence. Run its self-audit and its grep on background.tex at
the end.

TASK 1: Restructure paper/tex/sections/background.tex into two subsections.

Keep the section heading, \label{sec:background}, the %% header (update it:
two subsections, the date, this rewrite) and Table 1 (tab:positioning) with
its rows as they are. The four old labels sec:bg-oracles, sec:bg-hardware,
sec:bg-zne, sec:bg-models are referenced nowhere else (checked 2026-12-11;
grep again to confirm). Replace them with two:

2.1 \subsection{Quantum algorithms for Subset Sum and their hardware runs}
    \label{sec:bg-ssp}
  P1  Grover search and what the Subset Sum oracle must do (Grover1997).
      Benoit, Schwartz and Cytron: ripple-carry oracle, positive items,
      gate counts, IBM runs mentioned without results (benoit2024oracle);
      one clause on what a ripple-carry adder is (Cuccaro2004), contrasted
      with the Draper adder of Sect. sec:alg-iteration.
  P2  Fourier-basis arithmetic inside oracles: adding a classical constant
      by phase rotations (beauregard2003), which is the form of each item
      addition in our oracle; signed QFT arithmetic (Sahin2020) against our
      offset (Sect. sec:alg-encoding); Hamitouche et al., Draper arithmetic
      in Grover oracles for knapsack, simulation only
      (TODO-verify-hamitouche); Gilliam et al., QFT arithmetic in Grover
      adaptive search (TODO-verify-gilliam).
  P3  Other quantum algorithms for Subset Sum. Zheng et al. (Zheng2021):
      amplitude amplification + phase estimation on n + t + 1 qubits, run
      on ibmq_santiago and ibmq_bogota against brute force. Say this ONCE
      here; the old draft introduced Zheng2021 twice (2.1 and 2.2).
      Bernstein et al. and Lancellotti et al.: quantum walks, fault-tolerant
      regime (Bernstein2013, TODO-verify-lancellotti2026), one sentence.
  P4  Grover search on IBM hardware: Tenev, Nedev and Vitanov
      (tenev2026grover) and AbuGhanem (TODO-verify-abughanem2025), with
      their numbers as macros, as now. Then the pointer to Sect.
      sec:hardware and Sect. sec:disc-prior, and Table 1.

2.2 \subsection{Error mitigation and device noise models}
    \label{sec:bg-mitigation}
  P1  ZNE: Temme, Bravyi and Gambetta (Temme2017) and Li and Benjamin
      (Li2017); Kandala et al. on a superconducting processor, energies
      (Kandala2019); digital folding (GiurgicaTiron2020) as implemented in
      Mitiq (LaRose2022); extrapolation models: Richardson (Temme2017),
      exponential (Cai2023), physically bounded (miranskyy2026bounded).
  P2  ZNE extrapolates expectation values; Grover search samples. Liu and
      Cai, p(z) = Tr(Pi_z rho), simulation only (liu2025sampling). Our
      scalar and pointwise estimators, with their Methods pointers.
  P3  Noise models of a device: Bravo-Montes et al.
      (TODO-verify-bravomontes2024); IBM layer fidelity / EPLG
      (TODO-verify-layer-fidelity) and the pointer to sec:disc-alpha and
      sec:methods-alpha. Close with the existing novelty sentence ("To our
      knowledge, no earlier work ...") unchanged in substance.

Writing pattern: open each paragraph with its claim, then the "Authors did X
[ref]" sentences. Name all authors for up to three, else "First et al.".
Say what each work shows, never only that it exists. Delete the framing
sentences that only announce what comes next ("Other quantum approaches
differ in the algorithm or in the machine they target.", "Three earlier
works report runs on IBM hardware: ...", "Two works choose or build a noise
model for a specific device."); the paragraph's first real sentence carries
the claim. Target: no longer than the current text (count words of the
prose without comments and the table, before and after, and report both).

TASK 2: Drop these citations (they carry no claim the paper uses):
  RuizPerez2017            general QFT arithmetic; Sahin2020 covers signed
                           arithmetic, which is the point that matters here
  Zheng2024                Ising/variational Subset Sum; unrelated to the
                           oracle or to hardware runs
  zne2023bestpractices     "recommended practice is collected in": no claim
  Schultz2022              title-level only ("studied how ..."), no finding
                           stated
  diazagreda2026volunteer  digital twin for a different algorithm; Bravo-
                           Montes et al. and layer fidelity cover the point
Delete their sentences or clauses and their % cite / TODO(Arturo) comments.
Keep every other % src: / % cite: / TODO(Arturo) comment, moved with its
sentence. Grep the whole paper/tex tree to confirm none of the five keys is
cited elsewhere (they were not on 2026-12-11). Do not add any citation.

TASK 3: Switch to paper.bib.
In main.tex replace \bibliography{soa-draper-thesis,refs} with
\bibliography{paper} and update the comment above it. Do not delete
soa-draper-thesis.bib or refs.bib. Build. The only undefined citations
allowed are the eleven TODO-verify-* keys listed at the end of paper.bib.
If any other key is undefined, report it; never write a bib entry from
memory. Check that the reference list prints cleanly (no "Cited by", no
stray eprint URL, dashes as en dashes).

Rules:
1. No web search, no new numbers, no new claims. Every number in prose stays
   a macro.
2. Results of ours stay out of Sect. 2 beyond section pointers.
3. Do not touch any other section, except main.tex's \bibliography line.

Hand-off (in the reply, not in the files):
- the outline of the new section, paragraph by paragraph, one line each;
- word counts before and after;
- the citations removed and confirmation they are cited nowhere else;
- build log: undefined citations, new warnings, where Table 1 floats;
- the skill's grep output on background.tex and what you changed for each
  hit;
- `git status --short` and `git ls-files --eol -m`.
```
