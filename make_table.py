#!/usr/bin/env python3
"""Read all outputs, write table_all_cases.md and print the counts.  Usage: make_table.py <results name> [<results name> ...]

Reference values come from the input alone, not from CP2K: the restraint energy is the sum of K*(d - d0)^2 over the
distances d of every group with its own requested distances d0, the restraint force its negative derivative.
ENERGY_FORCE  right: restraint energy (run minus run with force constant 0) and all forces agree with the reference
DEBUG         right: the forces of all atoms agree with central differences of the energy
GEO_OPT       right: optimiser converged and every distance within 0.02 A of the requested one
MD            right: average of every distance over the last 300 of 400 steps within 0.02 A of the requested one
A run that does not end normally is never right; what it printed before is listed. The run with force constant 0 is
taken from the last results named on the command line, because it does not end normally in every build.
"""
import math
import pathlib
import re
import sys
from cases import CASES, geometry, orders, pairs, run_types

BOHR = 0.52917720859  # Angstrom, the value CP2K uses
ENERGY_TOLERANCE, FORCE_TOLERANCE, DISTANCE_TOLERANCE = 1.0E-7, 1.0E-6, 0.02  # hartree, hartree/bohr, Angstrom
DEBUG_TOLERANCE = 1.0E-3  # hartree/bohr, sum of the differences of all atoms


def reference(case):
    atoms = [tuple(c/BOHR for c in position) for _, position in geometry(case, start_at_requested=False)]
    energy, forces = 0.0, [[0.0]*3 for _ in atoms]
    for i, k in enumerate(CASES[case][3]):
        for (a, b), requested in pairs(case, i) if k is not None else []:
            d = math.dist(atoms[a], atoms[b])
            energy += k*(d - requested/BOHR)**2
            for x in range(3):
                f = -2.0*k*(d - requested/BOHR)*(atoms[a][x] - atoms[b][x])/d
                forces[a][x] += f
                forces[b][x] -= f
    return energy, forces


def energy_and_forces(folder):
    text = (folder/"run.out").read_text()
    energy = float(re.findall(r"ENERGY\| Total FORCE_EVAL .*?(-?\d+\.\d+)\s*$", text, re.M)[-1])
    forces = [[float(x) for x in line.split()[-4:-1]] for line in re.findall(r"^ *FORCES\| +\d+ .*$", text, re.M)]
    return energy, forces


def average_distances(case, folder, frames_used):
    lines = (folder/"run-pos-1.xyz").read_text().splitlines()
    n = int(lines[0])
    frames = [[tuple(map(float, l.split()[1:4])) for l in lines[i + 2:i + 2 + n]] for i in range(0, len(lines), n + 2)][-frames_used:]
    return [[(sum(math.dist(f[a], f[b]) for f in frames)/len(frames), requested) for (a, b), requested in pairs(case, i)]
            for i in range(len(CASES[case][3]))]


def values(case, base, zero_base, order, run_type):
    folder = base/case/order/run_type
    text = (folder/"run.out").read_text()
    if run_type == "ENERGY_FORCE":
        (e, f), (e0, f0), (e_ref, f_ref) = (energy_and_forces(folder), energy_and_forces(zero_base/case/"force_constant_zero"/run_type),
                                            reference(case))
        assert len(f) == len(f0) == len(f_ref)
        error = max(abs(f[a][x] - f0[a][x] - f_ref[a][x]) for a in range(len(f)) for x in range(3))
        return (abs(e - e0 - e_ref) < ENERGY_TOLERANCE and error < FORCE_TOLERANCE,
                f"energy {e - e0:.6f} (reference {e_ref:.6f}), largest force error {error:.6f}")
    if run_type == "DEBUG":
        difference = float(re.findall(r"DEBUG\| Sum of differences:\s+(\S+)", text)[-1])
        return difference < DEBUG_TOLERANCE, f"sum of differences {difference:.6f}"
    distances = average_distances(case, folder, 1 if run_type == "GEO_OPT" else 300)
    right = all(abs(d - requested) < DISTANCE_TOLERANCE for group in distances for d, requested in group)
    cell = "; ".join(f"{group[0][0]:.3f} ({group[0][1]:.2f})" for group in distances)
    if run_type == "GEO_OPT" and "GEOMETRY OPTIMIZATION COMPLETED" not in text:
        return False, cell + ", not converged"
    return right, cell


def evaluate(case, base, zero_base, order, run_type):
    folder = base/case/order/run_type
    text = (folder/"run.out").read_text()
    if "DO NOT match" in text:
        return False, "stops at the start: atoms DO NOT match"
    crashed = "PROGRAM ENDED AT" not in text[-4000:]
    if crashed and "T I M I N G" not in text:
        return False, "memory error before the timing report"
    right, cell = values(case, base, zero_base, order, run_type)
    if crashed:
        return False, cell + ", memory error at the end"
    return right, cell


names = sys.argv[1:]
LABELS = {"current_master": "current CP2K master"}
labels = [LABELS.get(name, name.replace("_", " ")) for name in names]
rows, counts = [], {name: {} for name in names}
for case in CASES:
    for order in orders(case):
        for run_type in run_types(case):
            for ranks in (1, 2):
                cells = []
                for name in names:
                    right, text = evaluate(case, pathlib.Path(f"results_{name}", f"{ranks}_rank"),
                                           pathlib.Path(f"results_{names[-1]}", f"{ranks}_rank"), order, run_type)
                    cells.append(("right: " if right else "WRONG: ") + text)
                    n = counts[name].setdefault(run_type, [0, 0])
                    n[0] += right
                    n[1] += 1
                rows.append(f"| {case} | {order.replace('_', ' ')} | {run_type} | {ranks} | " + " | ".join(cells) + " |")
header = "| case | order of the sections | run type | MPI ranks | " + " | ".join(labels) + " |"
summary = [f"- {label}: right in {sum(c[0] for c in counts[name].values())} of {sum(c[1] for c in counts[name].values())} runs ("
           + ", ".join(f"{t} {c[0]} of {c[1]}" for t, c in counts[name].items()) + ")" for name, label in zip(names, labels)]
pathlib.Path("table_all_cases.md").write_text(
    "# All test cases\n\nEnergies in hartree, forces in hartree/bohr. GEO_OPT and MD: first distance (X-H or O-O) of every group in Angstrom, "
    "the requested one in brackets.\n\n" + "\n".join(summary) + "\n\n" + header + "\n|" + "---|"*(4 + len(names)) + "\n" + "\n".join(rows) + "\n")
print("\n".join(summary))
