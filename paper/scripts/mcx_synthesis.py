"""
mcx_synthesis.py

CX cost of an ancilla-free multi-controlled X under the two ancilla-free
synthesis plugins of the frozen Qiskit version, and which of them the paper's
counts use.

What it does
------------
1. For ``k = 2, ..., 15`` controls, builds a bare ``(k + 1)``-qubit circuit with
   one ``mcx`` and synthesizes it with each plugin pinned:

   ``noaux_v24``
       Vale et al. (2024).  The plugin pinned by
       :data:`dgssp.transpilation.MCX_NOAUX_PLUGIN` for the paper's
       ancilla-free reference, so ``g(w)`` of Sect. 4 is this column at
       ``k = w - 1``.
   ``noaux_hp24``
       Huang and Palsberg (2024).

   Method: ``HighLevelSynthesis(hls_config=HLSConfig(mcx=[plugin]))``, then
   ``transpile(basis_gates=["cx", "u"], optimization_level=0)``; the count is
   the number of ``cx`` gates.
2. Synthesizes the same bare circuit with Qiskit's *default* MCX plugin.  With
   no idle qubit to borrow, the default falls back to one of the two
   ancilla-free plugins; the column records which one it picks at each ``k``.
3. Checks that the ``noaux_v24`` column equals
   :func:`dgssp.transpilation.mcx_noaux_cx_cost`, the function the closed forms
   and ``resources_fits.json`` use.  A mismatch is an error.
4. Records the largest number of controls the resource grid of
   ``resource_scaling.py`` uses (multi-controlled Z of width ``max(n, b)``) and
   the smallest ``k`` from which ``noaux_hp24`` needs fewer CX gates than
   ``noaux_v24`` at every ``k`` up to 15.
5. Writes ``paper/data/mcx_synthesis.json`` with a ``metadata`` block (Qiskit
   version, method, plugins) and the provenance block of every results file.

No circuit of the paper is built or transpiled here, and nothing is executed.

Run
---
::

    python paper/scripts/mcx_synthesis.py
"""

from __future__ import annotations

import argparse
import inspect
import json
import sys
from pathlib import Path
from typing import Any

from qiskit import QuantumCircuit, transpile
from qiskit.transpiler import PassManager
from qiskit.transpiler.passes import HighLevelSynthesis
from qiskit.transpiler.passes.synthesis import HLSConfig
from qiskit.transpiler.passes.synthesis import hls_plugins

from _common import DATA_DIR, record_provenance
from dgssp.transpilation import MCX_NOAUX_PLUGIN, mcx_noaux_cx_cost
from resource_scaling import B_VALUES, N_VALUES

#: Controls measured.  2 is the smallest ``mcx`` the plugins accept as such
#: (one control is a ``cx``); 15 matches the range the closed form of g(w) was
#: checked on (resource_model.md §5.2).
CONTROLS: tuple[int, ...] = tuple(range(2, 16))

#: The two ancilla-free plugins compared.
PLUGINS: tuple[str, ...] = ("noaux_v24", "noaux_hp24")

#: The basis the counts are taken in (``dgssp.transpilation.LOGICAL_BASIS``).
BASIS: tuple[str, ...] = ("cx", "u")

OUT = DATA_DIR / "mcx_synthesis.json"


def bare_mcx(num_controls: int) -> QuantumCircuit:
    """A ``(num_controls + 1)``-qubit circuit holding one ``mcx`` and nothing else."""
    circuit = QuantumCircuit(num_controls + 1)
    circuit.mcx(list(range(num_controls)), num_controls)
    return circuit


def cx_count(num_controls: int, plugin: str | None) -> int:
    """
    CX count of one ancilla-free ``mcx`` synthesized by ``plugin``.

    Parameters
    ----------
    num_controls:
        Number of controls.
    plugin:
        An MCX plugin name of :class:`HLSConfig`, or ``None`` for Qiskit's
        default MCX synthesis.

    Returns
    -------
    int
        Number of ``cx`` gates after basis translation at optimization level 0.
    """
    circuit = bare_mcx(num_controls)
    if plugin is not None:
        pm = PassManager([HighLevelSynthesis(hls_config=HLSConfig(mcx=[plugin]))])
        circuit = pm.run(circuit)
    out = transpile(circuit, basis_gates=list(BASIS), optimization_level=0)
    return int(out.count_ops().get("cx", 0))


def first_k_cheaper_from(rows: list[dict[str, Any]]) -> int | None:
    """Smallest ``k`` such that HP24 < V24 at every measured ``k' >= k``."""
    result: int | None = None
    for row in reversed(rows):
        if row["noaux_hp24"] < row["noaux_v24"]:
            result = row["controls"]
        else:
            break
    return result


def docstring_head(cls: type) -> str:
    """First sentence-sized piece of a plugin's docstring, whitespace collapsed."""
    return " ".join((inspect.getdoc(cls) or "").split())[:300]


def build() -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    for k in CONTROLS:
        v24 = cx_count(k, "noaux_v24")
        hp24 = cx_count(k, "noaux_hp24")
        default = cx_count(k, None)
        reference = mcx_noaux_cx_cost(k)
        if reference != v24:
            raise AssertionError(
                f"k = {k}: dgssp.transpilation.mcx_noaux_cx_cost = {reference}, "
                f"noaux_v24 = {v24}; the reference is not V24."
            )
        if default == v24 and default != hp24:
            picks = "noaux_v24"
        elif default == hp24 and default != v24:
            picks = "noaux_hp24"
        elif default == v24 == hp24:
            picks = "either (equal)"
        else:
            picks = "neither"
        rows.append({
            "controls": k,
            "width_mcz": k + 1,
            "noaux_v24": v24,
            "noaux_hp24": hp24,
            "hp24_minus_v24": hp24 - v24,
            "default_bare": default,
            "default_bare_picks": picks,
            "reference_mcx_noaux_cx_cost": reference,
        })

    grid_width = max(max(N_VALUES), max(B_VALUES))
    grid_controls = grid_width - 1
    at_grid = next(r for r in rows if r["controls"] == grid_controls)
    cheaper_from = first_k_cheaper_from(rows)

    return {
        "metadata": {
            "description": (
                "CX count of one multi-controlled X with k controls and no auxiliary "
                "qubit, synthesized on a bare (k + 1)-qubit circuit by each ancilla-free "
                "plugin of the installed Qiskit."
            ),
            "qiskit_version": __import__("qiskit").__version__,
            "method": (
                "PassManager([HighLevelSynthesis(hls_config=HLSConfig(mcx=[plugin]))]), "
                "then transpile(basis_gates=['cx', 'u'], optimization_level=0); count of 'cx'. "
                "default_bare: no HLSConfig, same transpile."
            ),
            "basis": list(BASIS),
            "controls": [CONTROLS[0], CONTROLS[-1]],
            "plugins": {
                "noaux_v24": {
                    "class": "MCXSynthesisNoAuxV24",
                    "bib_key": "Vale2024",
                    "docstring": docstring_head(hls_plugins.MCXSynthesisNoAuxV24),
                },
                "noaux_hp24": {
                    "class": "MCXSynthesisNoAuxHP24",
                    "bib_key": "HuangPalsberg2024",
                    "docstring": docstring_head(hls_plugins.MCXSynthesisNoAuxHP24),
                },
            },
            "paper_reference_plugin": MCX_NOAUX_PLUGIN,
            "paper_reference_plugin_source": (
                "dgssp.transpilation.MCX_NOAUX_PLUGIN, pinned by to_logical_basis; "
                "mcx_noaux_cx_cost equals the noaux_v24 column (checked here)"
            ),
            "paper_compiled_synthesis": (
                "Qiskit default MCX plugin (dgssp.transpilation.find_best_seed passes no "
                "hls_config): ancilla-using methods first when idle qubits exist; on a bare "
                "circuit it falls back as recorded in default_bare_picks"
            ),
        },
        "rows": rows,
        "summary": {
            "grid_max_width_mcz": grid_width,
            "grid_max_controls": grid_controls,
            "v24_at_grid_max": at_grid["noaux_v24"],
            "hp24_at_grid_max": at_grid["noaux_hp24"],
            "hp24_cheaper_from_controls": cheaper_from,
            "hp24_cheaper_from_width_mcz": None if cheaper_from is None else cheaper_from + 1,
            "v24_at_max_controls": rows[-1]["noaux_v24"],
            "hp24_at_max_controls": rows[-1]["noaux_hp24"],
        },
        "provenance": record_provenance(),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--out", type=Path, default=OUT, help="Output JSON path.")
    args = parser.parse_args(argv)

    payload = build()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    print(f"Qiskit {payload['metadata']['qiskit_version']}; reference plugin "
          f"{payload['metadata']['paper_reference_plugin']}")
    print(f"{'controls':>8} {'noaux_v24':>10} {'noaux_hp24':>11} {'default':>8}  default picks")
    for r in payload["rows"]:
        print(f"{r['controls']:>8} {r['noaux_v24']:>10} {r['noaux_hp24']:>11} "
              f"{r['default_bare']:>8}  {r['default_bare_picks']}")
    s = payload["summary"]
    print(f"grid max: {s['grid_max_controls']} controls (width {s['grid_max_width_mcz']}): "
          f"V24 {s['v24_at_grid_max']}, HP24 {s['hp24_at_grid_max']}")
    print(f"HP24 cheaper from {s['hp24_cheaper_from_controls']} controls on")
    print(f"wrote {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
