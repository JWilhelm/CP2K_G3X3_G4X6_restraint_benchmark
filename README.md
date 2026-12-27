# Inputs with several `&G3X3` or `&G4X6` sections in CP2K

`&G3X3` and `&G4X6` keep the distances within a group of three or four atoms, as a constraint or, with `&RESTRAINT`, with
the energy K·Σ(d − d₀)². This repository tests inputs with several such sections with the current CP2K master and with
the pull request.

## Result

| | current CP2K master | pull request |
|---|---|---|
| right | 32 of 172 runs | 172 of 172 runs |

Three errors of the current CP2K master (all runs: `table_all_cases.md`):

1. All restrained groups of a molecule use the distances of the last section (hydrazine, ethane: energy and distances
   depend on the order of the sections).
2. The same runs end with a memory error, also with constraints. The runs of ENERGY_FORCE that got to the energy show it
   in `run.out`; others stop just before or in the timing report (`callgraph.F`). The ethane MD runs finish all steps.
3. A group with `INTERMOLECULAR` stops at the start if one of its atom numbers does not fit into the last molecule.

The 32 runs that are right are the two test cases whose groups belong to two different kinds of molecules.

## Test set

`cases.py` lists the 13 test cases. Ten were written down before the first run. Three (two with constraints only, one with a
group of three O atoms of different molecules) were added after the first runs had shown errors 2 and 3. No case was
removed. The very first runs had an error in the inputs (no bonds, because `CREATE_MOLECULES` was missing); all inputs were
corrected and run again.

Every case is run with the sections in both orders, with 1 and 2 MPI ranks, as ENERGY_FORCE, DEBUG (forces against central
differences), GEO_OPT and MD. Cases with a constraint have no GEO_OPT, because GEO_OPT does not apply constraints; cases with
constraints only have MD only, because a constraint has no energy.

The reference values are calculated in `make_table.py` from the input alone. CP2K leaves out bonds and angles inside a group,
therefore the restraint energy is the energy minus that of a run with force constant 0 (folder `force_constant_zero`).
The criteria for "right" are at the top of `make_table.py`.

## Run it again

```
python3 make_inputs.py
./run_all.sh <cp2k.psmp> <CP2K data directory> current_master 1 4     # name of the results, MPI ranks, parallel runs
./run_all.sh <cp2k.psmp> <CP2K data directory> current_master 2 2     # the same with the build of the pull request
python3 make_table.py current_master pull_request
```

Versions: current CP2K master: commit f4bf64eda0 (22 December 2026); pull request: commit 9db05bb9e (27 December 2026) with the pull request (and cp2k/cp2k#7405 and cp2k/cp2k#7478, which do not concern these inputs), GCC 14.3, Open MPI 5.0.8. The memory
error writes into released memory, so the exact place where a run stops can differ from machine to machine.

The cluster account name and the scratch path in the outputs were replaced by `user` and `/scratch/...` (`neutral_paths.py`).
