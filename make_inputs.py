#!/usr/bin/env python3
"""Write runs/<case>/<order of the sections>/<run type>/run.inp for every case of cases.py.

ENERGY_FORCE  start distances differ from the requested ones; also written with force constant 0
              (folder force_constant_zero: CP2K leaves out bonds and angles inside a group, so "no group" is no reference)
DEBUG         same geometry, forces against central differences of the energy
GEO_OPT       same start geometry; the optimised distances have to be the requested ones
MD            NVE, 40 fs from the requested distances; the average distances have to stay there
"""
import pathlib
from cases import CASES, OXYGEN_TRIANGLE, geometry, orders, pairs, run_types

# bond and angle parameters of the model force field: K (hartree/bohr^2, hartree/rad^2), equilibrium (Angstrom, degree)
BONDS = {"O OH": 1.00, "S SH": 1.34, "N NH": 1.04, "P PH": 1.42, "C CH": 1.11, "N N": 1.45, "C C": 1.53}
BENDS = {"OH O OH": 104.5, "SH S SH": 92.0, "NH N NH": 106.0, "PH P PH": 94.0, "CH C CH": 109.0, "NH N N": 109.0, "CH C C": 110.0}
MOTION = {
    "ENERGY_FORCE": "", "DEBUG": "",
    "GEO_OPT": "  &GEO_OPT\n    MAX_ITER 500\n    OPTIMIZER BFGS\n  &END GEO_OPT\n",
    "MD": "  &MD\n    ENSEMBLE NVE\n    STEPS 400\n    TEMPERATURE 10\n    TIMESTEP 0.1\n  &END MD\n",
}
DEBUG = "&DEBUG\n  DEBUG_DIPOLE F\n  DEBUG_FORCES T\n  DEBUG_POLARIZABILITY F\n  DEBUG_STRESS_TENSOR F\n  DX 0.0005\n&END DEBUG\n\n"


def section(case, i, factor=1.0):
    groups, _, atoms_named_by, constants, _ = CASES[case]
    name = "G3X3" if groups[i][1] == 2 else "G4X6"
    offset = 0 if atoms_named_by == "MOLECULE" else sum(1 + g[1] for g in groups[:i])
    numbers = OXYGEN_TRIANGLE[case][0] if case in OXYGEN_TRIANGLE else range(offset, offset + groups[i][1] + 1)
    atoms = " ".join(str(a + 1) for a in numbers)
    distances = " ".join(f"{d:.2f}" for _, d in pairs(case, i))
    where = {"INTERMOLECULAR": "INTERMOLECULAR", "MOLECULE": f"MOLECULE {i + 1}", "ONE_MOLECULE": "MOLECULE 1"}[atoms_named_by]
    restraint = "" if constants[i] is None else f"      &RESTRAINT\n        K {factor*constants[i]:.1f}\n      &END RESTRAINT\n"
    return f"    &{name}\n      ATOMS {atoms}\n      DISTANCES [angstrom] {distances}\n      {where}\n{restraint}    &END {name}\n"


def force_field(kinds):
    text = "  METHOD FIST\n  &MM\n    &FORCEFIELD\n"
    for kind in kinds:
        text += f"      &CHARGE\n        ATOM {kind}\n        CHARGE 0.0\n      &END CHARGE\n"
    for name, r0 in BONDS.items():
        if set(name.split()) <= set(kinds):
            text += f"      &BOND\n        ATOMS {name}\n        K 0.2\n        KIND HARMONIC\n        R0 [angstrom] {r0}\n      &END BOND\n"
    for name, angle in BENDS.items():
        if set(name.split()) <= set(kinds):
            text += f"      &BEND\n        ATOMS {name}\n        K 0.05\n        KIND HARMONIC\n        THETA0 [deg] {angle}\n      &END BEND\n"
    text += "      &NONBONDED\n"
    for a, kind in enumerate(kinds):
        for other in kinds[a:]:
            epsilon, sigma = (300.0, 3.0) if "H" not in kind + other else (0.0, 2.5)
            text += (f"        &LENNARD-JONES\n          ATOMS {kind} {other}\n          EPSILON [K_e] {epsilon}\n"
                     f"          RCUT [angstrom] 7.0\n          SIGMA [angstrom] {sigma}\n        &END LENNARD-JONES\n")
    return text + ("      &END NONBONDED\n    &END FORCEFIELD\n    &POISSON\n      &EWALD\n        EWALD_TYPE NONE\n"
                   "      &END EWALD\n    &END POISSON\n  &END MM\n")


XTB = ("  METHOD Quickstep\n  &DFT\n    &QS\n      EPS_DEFAULT 1.0E-12\n      METHOD xTB\n    &END QS\n    &SCF\n"
       "      EPS_SCF 1.0E-8\n      MAX_SCF 100\n      &OT\n        PRECONDITIONER FULL_SINGLE_INVERSE\n      &END OT\n"
       "    &END SCF\n  &END DFT\n")


def cp2k_input(case, run_type, sections):
    atoms = geometry(case, start_at_requested=run_type == "MD")
    kinds = list(dict.fromkeys(name for name, _ in atoms))
    text = f"&GLOBAL\n  PRINT_LEVEL LOW\n  PROJECT run\n  RUN_TYPE {run_type}\n&END GLOBAL\n\n"
    if run_type == "DEBUG":
        text += DEBUG
    text += "&MOTION\n"
    text += "  &CONSTRAINT\n" + "".join(sections) + "  &END CONSTRAINT\n"
    text += MOTION[run_type] + "  &PRINT\n    &TRAJECTORY\n      &EACH\n        GEO_OPT 1\n        MD 1\n      &END EACH\n    &END TRAJECTORY\n"
    text += "  &END PRINT\n&END MOTION\n\n&FORCE_EVAL\n"
    text += XTB if CASES[case][4] == "xTB" else force_field(kinds)
    text += "  &PRINT\n    &FORCES\n      NDIGITS 12\n    &END FORCES\n  &END PRINT\n"
    text += "  &SUBSYS\n    &CELL\n      ABC 20.0 16.0 16.0\n    &END CELL\n    &COORD\n"
    text += "".join(f"      {name} {x:.10f} {y:.10f} {z:.10f}\n" for name, (x, y, z) in atoms) + "    &END COORD\n"
    for kind in kinds:
        text += f"    &KIND {kind}\n      ELEMENT {'H' if len(kind) == 2 else kind}\n    &END KIND\n"
    return text + ("    &TOPOLOGY\n      CONNECTIVITY GENERATE\n      &GENERATE\n        CREATE_MOLECULES T\n      &END GENERATE\n    &END TOPOLOGY\n"
                   "  &END SUBSYS\n&END FORCE_EVAL\n")


for case in CASES:
    in_order = [section(case, i) for i in range(len(CASES[case][3]))]
    runs = {}
    if any(CASES[case][3]):
        runs["force_constant_zero", "ENERGY_FORCE"] = [section(case, i, factor=0.0) for i in range(len(CASES[case][3]))]
    for order, sections in zip(orders(case), (in_order, in_order[::-1])):
        runs.update({(order, run_type): sections for run_type in run_types(case)})
    for (order, run_type), sections in runs.items():
        folder = pathlib.Path("runs", case, order, run_type)
        folder.mkdir(parents=True, exist_ok=True)
        (folder/"run.inp").write_text(cp2k_input(case, run_type, sections))
