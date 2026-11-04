# dgssp

**dgssp** implements a Draper-adder + Grover quantum algorithm for the Subset Sum
Problem (SSP), together with a classical dynamic-programming baseline, IBM Quantum
execution helpers, and zero-noise-extrapolation error mitigation.

- clear **instance** data structures,
- pluggable **solvers** (Draper--Grover, classical DP),
- backend-agnostic **execution** (ideal simulator, noisy simulators, real hardware),
- **error mitigation** via per-bitstring ZNE, with a Mitiq baseline for comparison,
- a **multi-instance batch runner** that submits a whole sweep as one job.

> Status: 0.1.0. APIs may change.

---

## Installation

```bash
# from GitHub
pip install "git+https://github.com/arvizu-god/dgssp.git"

# with the optional extras
pip install "dgssp[mitiq,viz,data] @ git+https://github.com/arvizu-god/dgssp.git"

# editable development install
git clone https://github.com/arvizu-god/dgssp.git
cd dgssp
pip install -e ".[dev,mitiq,viz,data]"
```

Verify:

```bash
python -c "import dgssp; print(dgssp.__version__)"   # -> 0.1.0
```

Extras:

| Extra   | Pulls in            | Needed for                                |
|---------|---------------------|-------------------------------------------|
| `mitiq` | `mitiq`             | the Mitiq ZNE comparison baseline         |
| `data`  | `pandas`            | `BatchResult.to_dataframe()`              |
| `viz`   | `matplotlib`        | plotting in the example notebook          |
| `dev`   | pytest, ruff, mypy  | running the test suite                    |

---

## Quickstart

```python
from dgssp import SubsetSumInstance, BatchConfig, run_batch

instance = SubsetSumInstance(items=[3, 5, -2, 7], target=8, name="demo")

batch = run_batch([instance], BatchConfig(shots=8192, seed_simulator=1234))
result = batch.results[0]

print(result.solution_bitstrings)     # correct outcomes, from classical DP
print(result.solution_probability)    # measured probability of hitting one
print(batch.summary())
```

Or from the command line:

```bash
dgssp-run solve --items 3,5,-2,7 --target 8
dgssp-run batch --n-instances 10 --n-items 4 --json runs/sweep.json
```

---

## Sweeping many instances

`run_batch` computes the classical ground truth for every instance, uses it to pick
each instance's optimal Grover iteration count, and submits **all** the circuits as a
single job:

```python
from dgssp import BatchConfig, run_random_batch

batch = run_random_batch(
    20, 4, max_value=15, seed=0,
    config=BatchConfig(shots=8192, seed_simulator=1234),
)

df = batch.to_dataframe()                 # needs dgssp[data]
batch.to_json("runs/sweep.json")
print(batch.summary())
```

---

## Real hardware

Credentials are saved only when you ask, and importing `dgssp` never touches the
network:

```python
from dgssp import save_account, get_service, BatchConfig, BackendSelectionConfig, run_random_batch

save_account("<API_TOKEN>", "<INSTANCE_CRN>")     # one time, opt-in
service = get_service()

batch = run_random_batch(
    5, 3,
    config=BatchConfig(
        executor="noisy",
        service=service,
        backend_config=BackendSelectionConfig(min_qubits=8, real=True),
        shots=4096,
    ),
)
```

Every submission is appended to `runs/jobs.jsonl`. If a run is interrupted while
queued, recover it rather than re-running it:

```python
from dgssp import read_job_log, fetch_result

for record in read_job_log():
    print(record["job_id"], record["stage"], record["shots"])

result = fetch_result(service, "<job_id>")
```

---

## Error mitigation

Two independent approaches, meant to be compared:

```python
from dgssp import ZNESamplingConfig, BatchConfig, run_batch

cfg = BatchConfig(
    executor="optimized",
    backend=my_noisy_backend,
    zne_config=ZNESamplingConfig(scales=[1, 3, 5], method="linear", shots_per_scale=8192),
    run_mitiq_baseline=True,          # needs dgssp[mitiq]
    shots=8192,
)
result = run_batch([instance], cfg).results[0]

result.solution_probability             # unmitigated
result.mitigated_solution_probability   # dgssp per-bitstring ZNE
result.mitiq_solution_probability       # Mitiq ZNE on P(solution)
```

The pipeline transpiles **once**, folds the resulting ISA-level circuit at each noise
scale, and submits every scale in one job. Folding a logical circuit and transpiling
afterwards would let the optimizer cancel the folds; re-searching the layout per scale
would put the fitted points on different noise curves.

---

## Negative items

Signed instances are supported directly. Sums are shifted by `offset = -sum(negative
items)` so every encoded value is non-negative, and the sum register carries one guard
bit so `modulus >= 2 * range_len` and the encoding can never wrap:

```python
from dgssp import build_encoding

enc = build_encoding([3, -2, 4], target=1)
enc.offset, enc.n_sum, enc.encoded_target
```

The offset is added as an *uncontrolled* constant and removed by the subtractor, so the
sum register still returns to `|0...0>` after each Grover step.

---

## Reproducing the paper

Everything below reads only committed files under `paper/` and runs offline (no
QPU, no IBM service call). Use the pinned environment
(`paper/requirements-lock.txt`), for example
`conda run -n dgssp-paper python <script>`. Run from the repository root, in
this order.

| Command | Regenerates |
|---|---|
| `python paper/scripts/aggregate.py` | `paper/data/sim_*.csv`, `sim_summary.json`; `paper/tex/sim_table_{odd,odd7,planned}.tex`; `paper/notes/sim_results.md` |
| `python paper/scripts/hw_aggregate.py --date 2026-10-25` (then `2026-10-28`, `2026-10-29`) | `paper/data/hw_summary*.json`, `hw_records*.csv`; `paper/tex/hw_table_results*.tex`, `hw_table_config*.tex`; job 3 also `hw_table_grids_job3.tex` |
| `python paper/scripts/hw_aggregate.py --grids 2026-10-28 --grids-prediction paper/data/hw_predict_plan_x3.176_2026-10-28` | `paper/tex/hw_table_grids.tex` (job 2 beside job 1) |
| `python paper/scripts/score_preregistration.py --date 2026-10-29` | `paper/data/scorecard_2026-10-29.{json,md}` (job 3 verdicts) |
| `python paper/scripts/hw_crossjob.py` | `paper/data/hw_crossjob.json` |
| `python paper/scripts/check_claims.py` | `paper/data/claims_check.json` |
| `python paper/scripts/make_figures.py --set sim` | `paper/figures/fig_sim_{psol,dtv,grid,sweep,models}.pdf` |
| `python paper/scripts/make_figures.py --set hw` | `paper/figures/fig_hw_{example,signal,folding,zne,grid_samejob,sweep,dtv}.pdf` |
| `python paper/scripts/build_diagrams.py` | `paper/figures/fig_circuit.pdf`, `fig_pipeline.pdf` (needs `pdflatex`) |
| `python paper/scripts/resource_scaling.py --figure-only` | `paper/figures/fig_resources.pdf`, `paper/tex/resources_table.tex` from the stored JSON; without the flag it re-measures (about six minutes) |
| `python paper/scripts/family_table.py --out paper/tex/family_table.tex` | `paper/tex/family_table.tex` |
| `python paper/scripts/zne_theory_check.py --figure-only paper/data/zne_theory.json` | `paper/figures/fig_zne_grid_theory.pdf` |
| `python paper/scripts/alpha_robustness.py --figure-only paper/data/alpha_robustness.json` | `paper/figures/fig_alpha_depth.pdf` |
| `python paper/scripts/make_numbers.py` | `paper/tex/numbers_auto.tex` (every number macro; `--check` says whether it is current) |
| `cd paper/tex && latexmk -pdf main.tex` | `paper/tex/main.pdf` |

Figures are written without a creation date. On 2026-11-02 the
`make_figures.py` figures and the hardware and family tables regenerated
byte-identical to the committed files. Hand-written numbers
that exist only in the notes are in `paper/tex/numbers_manual.tex`, each with
its source. Script-by-script details: [`paper/README.md`](paper/README.md).

---

## Development

```bash
pip install -e ".[dev,data]"
ruff check src tests
mypy src/dgssp
pytest
```

CI runs on Python 3.10--3.12. Hardware tests are skipped there; only ideal and
fake-backend paths execute.

---

## Documentation

Per-module reference lives in [`docs/modules/`](docs/modules/). Start with
[`docs/modules/overview.md`](docs/modules/overview.md).

---

## License

Code: MIT, see [LICENSE](LICENSE). Data (`paper/data/`, `paper/hardware/`,
`paper/instances/`): CC BY 4.0, see [LICENSE-data](LICENSE-data).
