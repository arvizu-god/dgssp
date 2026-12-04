# Thesis literature review, read for Sect. 2 (2026-12-03)

Source: Chapter 1 of the MSc thesis ("Literature review and problem
statement", `estado-arte.tex`), checked against the entries of
`paper/tex/soa-draper-thesis.bib` (title, venue, and abstract where the entry
has one). This note is a source for Sect. 2 and Table 1 in the sense of the
writing prompts: a claim about another paper may be used only at the level
stated here.

Three levels of evidence are used below:

- **bib abstract**: the `.bib` entry's abstract field says it. Usable.
- **bib title**: only the title and venue are known. Usable for "X studied Y"
  at the level of the title, nothing more.
- **thesis says**: the thesis text claims it and the `.bib` entry does not
  show it. Not usable as fact; needs the paper itself (TODO-verify).

## 1. Prior work with hardware data that the notes do not list

`paper_outline.md` §1.4 says no hardware data exist for Grover search on
Subset Sum with an adder oracle. Two pool entries bear on that claim.

- **Zheng2021** (Zheng et al., Sci. China Inf. Sci. 65, 182501). Bib
  abstract: a Subset Sum algorithm that combines amplitude amplification with
  quantum phase estimation; it uses n + t + 1 qubits (t qubits store the
  eigenvalues) and O(2^{(0.5+o(1))n}) operations; simulated with Qiskit on
  ibmq_simulator and **run on two IBM devices, ibmq_santiago and
  ibmq_bogota**; compared with brute force. The abstract does not give the
  largest n run on hardware, any error mitigation, or whether items may be
  negative. The sum is held as a phase and read by phase estimation; whether
  that counts as an "arithmetic oracle" in the sense of Sect. 3 needs the
  full text.
  Consequence: the novelty sentence in `discussion.tex`
  (`sec:disc-prior`, "the first hardware data for Grover search on Subset
  Sum with an arithmetic oracle") cannot stand as written. Narrow it to what
  Zheng2021 certainly lacks or what the abstract does not show (see the
  session-6 prompt, J7), and check the full text before submission.
- **Chang2009** (WASE 2009 conference, "Quantum Algorithms of the
  Subset-Sum Problem on a Quantum Computer"). Bib title only. Thesis says:
  Grover search for Subset Sum on an NMR quantum computer. Unverified whether
  the paper reports an experiment. Do not use it as hardware data until read.
- **Anikeeva2021** (PRX Quantum, "Number Partitioning with Grover's
  Algorithm in Central Spin Systems"). Bib title only. Number partitioning is
  a special case of Subset Sum. Whether it reports an experiment: not known.

## 2. Arithmetic background (Sect. 2.1; one sentence may go to Sect. 3)

- **Draper2000**: the Draper adder; already cited in Sect. 3.
- **beauregard2003** ("Circuit for Shor's algorithm using 2n+3 qubits").
  Thesis says: a quantum-classical Fourier adder that adds a classical
  number by rotations. Our oracle adds classical items a_k, each controlled
  by one index qubit (`algorithm.tex`, lines 16-17), which is this form.
  Cite at the level "Beauregard adds a classical constant in the Fourier
  basis"; check the paper's own name for the gate before using it.
- **RuizPerez2017** (QIP, "Quantum arithmetic with the quantum Fourier
  transform"). Bib title: QFT-based arithmetic. The thesis says it allows
  non-modular sums. If you claim it covers weighted sums with classical
  weights (that is, sum_k a_k x_k), check the paper first.
- **Sahin2020** (Int. J. Quantum Inf., "Quantum arithmetic operations based
  on quantum Fourier transform on signed integers"). Bib title. This is the
  prior work the signed encoding (offset + guard bit, Sect. 3.2) must be set
  against: Sahin treats signed integers in QFT arithmetic; our encoding adds
  an offset so every encoded sum is non-negative. Do not state how Sahin
  represents signs without reading the paper.
- **Cuccaro2004** (ripple-carry adder), **Gidney2018** ("Halving the cost of
  quantum addition"): carry-based adders, the contrast to the Draper adder.
  Benoit et al. (`benoit2024oracle`) use a ripple-carry adder
  (`paper_outline.md` §1.4).
- **Paler2022** ("Quantum Fourier addition simplified to Toffoli
  addition"): optional, one clause.

## 3. Asymptotic quantum algorithms for Subset Sum (one sentence in 2.1)

- **Bernstein2013**. Bib abstract: heuristic asymptotic cost exponent below
  0.25, from the Howgrave-Graham-Joux algorithm plus quantum walks on Johnson
  graphs.
- **Bonnetain2020** ("Improved classical and quantum algorithms for
  subset-sum"). Thesis says O(2^{0.218n}). Do not quote the exponent: it
  needs checking against the paper (it may be 0.226n).
- **Helm2020** ("The power of few qubits and collisions: Subset Sum below
  Grover's bound"). Bib title.
- **Howgrave2010**. Thesis says O(2^{0.3113n}); that exponent needs checking
  (it may have been corrected to about 0.337n). Not needed in Sect. 2.

These works target the asymptotic, fault-tolerant regime; Sect. 2 may say
that, citing Bernstein2013 for the stated exponent only.

## 4. Non-Grover approaches (one sentence in 2.1, optional)

- **Zheng2024**: Subset Sum as a quantum Ising model, variational
  optimization (bib title).
- **Jiang2023**: classification and benchmark of quantum annealing
  algorithms on QUBO problems (bib title).

## 5. Zero-noise extrapolation (Sect. 2.3)

Already planned in the session-6 prompt (J4): Temme2017, Li2017 (Li and
Benjamin, PRX 2017), Kandala2019 (ZNE on superconducting hardware, Nature),
GiurgicaTiron2020 (digital folding), LaRose2022 (Mitiq), Cai2023 (review).

New from the thesis, each usable at title level:

- **Schultz2022** ("Impact of time-correlated noise on zero-noise
  extrapolation", PRA). Thesis says: noise scaling is hard to make accurate
  under time-correlated noise. Relevant to the fold-grid result and to the
  error factor that did not carry over to the third job.
- **Pascuzzi2022** ("Computationally efficient zero-noise extrapolation for
  quantum-gate-error mitigation", PRA). Thesis says: trade-off between gate
  overhead of noise scaling and statistical uncertainty. Relevant to "the
  fold grid decides".
- **Russo2024** ("Quantum error mitigation by layerwise Richardson
  extrapolation"). Optional.

Framing point for 2.3: the ZNE applications the thesis lists (VQE and
chemistry energies, sensing, simulation) estimate expectation values. One
sentence with Kandala2019 can make that contrast before Liu and Cai
(`liu2025sampling`) and the sampling case.

## 6. Introduction only (session 7)

Karp1972 (NP-completeness of Subset Sum), Preskill_2018 (NISQ), Garey1979
(optional). Bellman1954503 is already cited.

## 7. Errors in the thesis text: do not copy

- Howgrave-Graham-Joux exponent 0.3113n and Bonnetain et al. 0.218n: unchecked (Sect. 3 above).
- AbdAlsabour2020 is cited as Grover evidence; its title ("The Subset-Sum
  Problem as an Optimization Problem") does not say quantum.
- Biesner2022 is described as specialized hardware; its title says
  "quantum inspired optimization algorithms".
- Zielewski2022 is about pausing in quantum annealing in general, not Subset
  Sum.
- Stacked citations ("\cite{Anikeeva2021, Helm2020, AbdAlsabour2020}") for
  one claim.
- "Giurca-Tiron" is misspelled; Beauregard is referred to as "she".

## 8. Not used in the paper

QFT and quantum-computing history (Feynman, Deutsch, Deutsch-Jozsa, Shor,
Coppersmith, Barenco); carry-save, carry-lookahead and qudit adders
(Gossett1998, Draper2004, Pavlidis2021, pavlidis2013); cryptography and
finance citations for Subset Sum; the photonic solver (Jiang2023a); UNITED,
CDR, ML-based mitigation, effective quantum volume, sensing and
digital-analog applications; the commented-out dynamic-circuits section
(at most one future-work sentence in Sect. 9).
