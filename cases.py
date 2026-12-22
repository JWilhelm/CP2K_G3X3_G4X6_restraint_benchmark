"""Test set: every case is a list of groups; a group is one atom X (O, N, S, P, C) with its two or three H atoms.

A group carries one &G3X3 (XH2) or &G4X6 (XH3) section with its own requested distances X-H and H-H (Angstrom).
The table was written before the first run. The three cases at the end were added after the first runs, because these
showed two further errors (sections rejected at the start, crash at the end). No case was removed.
"""
import math

K = 5.0  # force constant of the restraint, hartree/bohr^2 (energy K*(d - d0)^2 for each distance)

# element of X, number of H, requested X-H, requested H-H, start X-H, start H-H (all in Angstrom)
WATER_SHORT = ("O", 2, 0.96, 1.52, 1.00, 1.58)
WATER_LONG = ("O", 2, 1.06, 1.68, 1.00, 1.58)
WATER_MIDDLE = ("O", 2, 1.01, 1.58, 1.00, 1.61)
SULFIDE = ("S", 2, 1.34, 1.93, 1.37, 1.98)
AMMONIA_SHORT = ("N", 3, 1.00, 1.60, 1.04, 1.66)
AMMONIA_LONG = ("N", 3, 1.10, 1.76, 1.04, 1.66)
PHOSPHINE = ("P", 3, 1.42, 2.08, 1.45, 2.13)
AMINO_SHORT = ("N", 2, 1.00, 1.60, 1.04, 1.66)
AMINO_LONG = ("N", 2, 1.10, 1.76, 1.04, 1.66)
METHYL_SHORT = ("C", 3, 1.07, 1.75, 1.11, 1.81)
METHYL_LONG = ("C", 3, 1.17, 1.91, 1.11, 1.81)

# name: (groups, distance between neighbouring X atoms, how a section names its atoms, force constant of each group, method)
#   INTERMOLECULAR   atom numbers of the whole system; all sections are in one list
#   MOLECULE         every group is a molecule kind of its own, one section for each kind; every kind has its own list
#   ONE_MOLECULE     both groups belong to the same molecule; both sections are in the list of this molecule kind
# force constant None: the section has no &RESTRAINT, i.e. the group is a constraint
CASES = {
    "two_water_molecules": ([WATER_SHORT, WATER_LONG], 3.3, "INTERMOLECULAR", [K, K], "FIST"),
    "two_ammonia_molecules": ([AMMONIA_SHORT, AMMONIA_LONG], 3.6, "INTERMOLECULAR", [K, K], "FIST"),
    "three_water_molecules_different_K": ([WATER_SHORT, WATER_LONG, WATER_MIDDLE], 3.3, "INTERMOLECULAR",
                                          [K, 0.8*K, 1.2*K], "FIST"),
    "two_water_molecules_xTB": ([WATER_SHORT, WATER_LONG], 2.9, "INTERMOLECULAR", [K, K], "xTB"),
    "hydrazine_two_NH2_groups": ([AMINO_SHORT, AMINO_LONG], 1.45, "ONE_MOLECULE", [K, K], "FIST"),
    "ethane_two_CH3_groups": ([METHYL_SHORT, METHYL_LONG], 1.53, "ONE_MOLECULE", [K, K], "FIST"),
    "water_restraint_and_water_constraint": ([WATER_SHORT, WATER_LONG], 3.3, "INTERMOLECULAR", [K, None], "FIST"),
    "water_and_hydrogen_sulfide": ([WATER_SHORT, SULFIDE], 3.7, "MOLECULE", [K, K], "FIST"),
    "ammonia_and_phosphine": ([AMMONIA_SHORT, PHOSPHINE], 3.9, "MOLECULE", [K, K], "FIST"),
    "two_water_molecules_same_distances": ([WATER_LONG, WATER_LONG], 3.3, "INTERMOLECULAR", [K, K], "FIST"),
    "two_water_molecules_constraints": ([WATER_SHORT, WATER_LONG], 3.3, "INTERMOLECULAR", [None, None], "FIST"),
    "ethane_two_CH3_groups_constraints": ([METHYL_SHORT, METHYL_LONG], 1.53, "ONE_MOLECULE", [None, None], "FIST"),
    "triangle_of_three_water_molecules": ([WATER_MIDDLE]*3, 3.3, "INTERMOLECULAR", [K], "FIST"),
}
# the only group that is not X with its H atoms: the O atoms of three molecules (0-based numbers), requested distances
OXYGEN_TRIANGLE = {"triangle_of_three_water_molecules": ([0, 3, 6], [3.2, 6.3, 3.3])}
# GEO_OPT does not apply constraints at all (separate error), so cases with a constraint have no GEO_OPT;
# a constraint has no energy, so cases with constraints only have MD only
RUN_TYPES = ["ENERGY_FORCE", "DEBUG", "GEO_OPT", "MD"]
ORDERS = ["sections_in_order", "sections_exchanged"]


def run_types(case):
    constants = CASES[case][3]
    if not any(constants):
        return ["MD"]
    return [r for r in RUN_TYPES if not (r == "GEO_OPT" and None in constants)]


def orders(case):
    return ORDERS[:len(CASES[case][3])]


def rotate(v, axis, angle):
    c, s = math.cos(angle), math.sin(angle)
    x, y, z = v
    return (x, c*y - s*z, s*y + c*z) if axis == "x" else (c*x - s*y, s*x + c*y, z)


def geometry(case, start_at_requested):
    """[(element, (x, y, z)), ...] in Angstrom; the X atoms lie on a line along x"""
    groups, spacing, _, _, method = CASES[case]
    atoms = []
    for i, (element, n_h, xh_requested, hh_requested, xh_start, hh_start) in enumerate(groups):
        xh, hh = (xh_requested, hh_requested) if start_at_requested else (xh_start, hh_start)
        origin = (4.0 + i*spacing, 6.0, 6.0)
        if case in OXYGEN_TRIANGLE:  # second O off the line, so that the start is no straight line
            (ab, ac, bc) = OXYGEN_TRIANGLE[case][1] if start_at_requested else (3.35, 6.45, 3.35)
            x = (ab**2 + ac**2 - bc**2)/(2.0*ac)
            origin = [(4.0, 6.0, 6.0), (4.0 + x, 6.0 + math.sqrt(ab**2 - x**2), 6.0), (4.0 + ac, 6.0, 6.0)][i]
        sine = hh/((2.0 if n_h == 2 else math.sqrt(3.0))*xh)  # angle between the axis of the group and X-H
        tilt = math.asin(sine)
        turn = (tilt if i == 0 else 0.0) if method == "xTB" else (math.pi if i == 0 else 0.0)  # xTB: hydrogen bond
        twist = math.radians(90.0 if n_h == 2 else 60.0)*i
        atoms.append((element, origin))
        for k in range(n_h):
            phi = 2.0*math.pi*k/n_h
            v = (xh*math.cos(tilt), xh*sine*math.cos(phi), xh*sine*math.sin(phi))
            v = rotate(rotate(v, "x", twist), "z", turn)
            atoms.append((element + "H", tuple(o + d for o, d in zip(origin, v))))
    return atoms


def pairs(case, i):
    """atom pairs (0-based, order of the keyword DISTANCES) of group i and their requested distances"""
    if case in OXYGEN_TRIANGLE:
        (a, b, c), (ab, ac, bc) = OXYGEN_TRIANGLE[case]
        return [((a, b), ab), ((a, c), ac), ((b, c), bc)]
    groups = CASES[case][0]
    first = sum(1 + g[1] for g in groups[:i])
    _, n_h, xh, hh = groups[i][:4]
    index = [(a, b) for a in range(n_h + 1) for b in range(a + 1, n_h + 1)]
    return [((first + a, first + b), xh if a == 0 else hh) for a, b in index]
