# The fusion systems of order 2^8 that are not almost reduced and were built from almost simple groups by gap-library/fibre_products.g. Imported by
# tools/build_catalogue.py, which keeps them apart from the original records.
#
# Each is the fusion system of G = A x_Q R, the pairs (a, r) with a in A, r in R and the same image in Q. A is an almost simple group
# with simple normal subgroup L, Q = A/L is a 2-group, and R is a 2-group with a map onto Q. All R and all maps were used for each A in
# GROUPS, but the calculation did not finish for 6 of the groups G. Other groups A, and central products, were not used for this order, so the
# order is not complete.
#
# tools/fibre_products.jsonl has a line for each, with the fields of small_systems.jsonl except the direct factors, and A and the SmallGroup ID of R.
# The package found that each is indecomposable. All passed the full saturation test. None is constrained. The constrained ones with A = S5 were left out, because that
# list is not complete.
#
# red(F) is the fusion system of a simple group, which was found by an isomorphism. It is in REDUCTION.

import json
import math
from pathlib import Path

from paper_systems import found_systems
from small_systems import group_name

FACTS = Path(__file__).with_name("fibre_products.jsonl")
# A: |Q|, and the entry for red(F), which is the fusion system of L
GROUPS = {
    "S6": (2, "8.1"), "PGL2(9)": (2, "8.1"), "M10": (2, "8.1"), "Aut(A6)": (4, "8.1"), "PGL2(31)": (2, "32.4"), "PGL2(127)": (2, "128.2"),
    "PGL2(81)": (2, "16.1"), "PSL2(81).2, field": (2, "16.1"), "PSL2(81).2, mixed": (2, "16.1"), "PGL2(81).2": (4, "16.1"),
    "PSL2(81).4, field": (4, "16.1"), "PSL2(81).4, mixed": (4, "16.1"), "Aut(PSL2(81))": (8, "16.1"), "PGL2(961)": (2, "64.1"),
    "PSL2(961).2, field": (2, "64.1"), "PSL2(961).2, mixed": (2, "64.1"), "Aut(PSL2(961))": (4, "64.1"), "Aut(PSL3(3))": (2, "16.3")}
# A and L as they are written on the page, and the automorphism of L that A has in addition to L or PGL2(q), if the name does not say it
SHOWN = {
    "S6": ("S6", "A6", ""), "PGL2(9)": ("PGL(2,9)", "A6", ""), "M10": ("M10", "A6", ""), "Aut(A6)": ("PGammaL(2,9)", "A6", ""),
    "PGL2(31)": ("PGL(2,31)", "PSL(2,31)", ""), "PGL2(127)": ("PGL(2,127)", "PSL(2,127)", ""),
    "PGL2(81)": ("PGL(2,81)", "PSL(2,81)", ""), "PSL2(81).2, field": ("PSL(2,81).C2", "PSL(2,81)", "a field automorphism of order 2"),
    "PSL2(81).2, mixed": ("PSL(2,81).C2", "PSL(2,81)", "the product of a diagonal automorphism and a field automorphism of order 2"),
    "PGL2(81).2": ("PGL(2,81).C2", "PSL(2,81)", "a field automorphism of order 2"),
    "PSL2(81).4, field": ("PSL(2,81).C4", "PSL(2,81)", "a field automorphism of order 4"),
    "PSL2(81).4, mixed": ("PSL(2,81).C4", "PSL(2,81)", "the product of a diagonal automorphism and a field automorphism of order 4"),
    "Aut(PSL2(81))": ("PGammaL(2,81)", "PSL(2,81)", ""), "PGL2(961)": ("PGL(2,961)", "PSL(2,961)", ""),
    "PSL2(961).2, field": ("PSL(2,961).C2", "PSL(2,961)", "the field automorphism of order 2"),
    "PSL2(961).2, mixed": ("PSL(2,961).C2", "PSL(2,961)", "the product of a diagonal automorphism and the field automorphism of order 2"),
    "Aut(PSL2(961))": ("PGammaL(2,961)", "PSL(2,961)", ""), "Aut(PSL3(3))": ("PSL(3,3).C2", "PSL(3,3)", "the inverse transpose map")}
# The groups A that are G itself, because R = Q
WHOLE = {"PGL2(127)": "PGL(2,127)", "Aut(PSL2(961))": "PGammaL(2,961)"}


def plain_name(name):
    """group_name, without brackets around the whole name."""
    name, depth = group_name(name), 0
    for k, c in enumerate(name):
        depth += {"(": 1, ")": -1}.get(c, 0)
        if depth == 0:
            return name[1:-1] if k == len(name) - 1 and c == ")" and name[0] == "(" else name
    return name


def fibre_products(records):
    by_id = {r["id"]: r for r in records}
    added = {i: d for i, d in found_systems().items() if d["found_by"] == "fibre_products.g"}
    facts = {f["id"]: f for f in map(json.loads, FACTS.read_text(encoding="utf-8").splitlines())}
    if added.keys() != facts.keys():
        raise ValueError("fibre_products.jsonl does not have the fusion systems from fibre_products.g in found.jsonl")
    for smaller in {s for _, s in GROUPS.values()}:
        if by_id[smaller]["realisation"] != "named" or not by_id[smaller]["almost_reduced"]:
            raise ValueError(f"{smaller} is not the fusion system of a simple group")
    names = {tuple(r["group"]["small_group_id"]): r["group"]["name"] for r in reversed(records) if r["group"]["small_group_id"]}
    systems = []
    for i, d in added.items():
        f, (order, index) = facts[i], map(int, i.split("."))
        (quotient, smaller), (size, number) = GROUPS[f["A"]], f["R"]
        essentials = [{"order": size_E, "name": plain_name(name), "aut_order": aut, "out_order": aut // inner} for size_E, name, aut, inner in f["essentials"]]
        if sorted((e["order"], e["aut_order"]) for e in essentials) != sorted((2 ** len(e["basis"]), e["order"]) for e in d["essentials"]) or not essentials:
            raise ValueError(f"{i}: the essential subgroups in fibre_products.jsonl and found.jsonl differ")
        inner = order // f["centre"]
        if f["saturated"] is not True or d["aut_S"]["order"] % inner or f["reduction"] != smaller:
            raise ValueError(f"{i} is not one of the fusion systems that this file describes")
        # |S| = |S n L| |R|, and O_2(F) is a part of the kernel of R -> Q
        if by_id[smaller]["order"] * size != order or size // quotient % f["core"]:
            raise ValueError(f"{i}: the orders do not fit {f['A']} and R")
        if f["focal"] == order:
            raise ValueError(f"{i} could be almost reduced")
        small = [order, int(d["group"].split(".")[1])]
        whole = size == quotient
        if whole != (f["A"] in WHOLE):
            raise ValueError(f"{i}: the finite group is not described")
        systems.append({
            "id": i, "index": index, "p": 2, "n": round(math.log2(order)), "order": order,
            "group": {"name": names.get(tuple(small)) or plain_name(f["group"]), "centre_order": f["centre"], "derived_order": f["derived"], "small_group_id": small},
            "almost_reduced": False, "out_S": {"order": d["aut_S"]["order"] // inner, "aut_order": d["aut_S"]["order"]}, "essentials": essentials,
            "core_order": f["core"], "focal_order": f["focal"], "constrained": False, "reduction": smaller, "computed_factors": None,
            "fusion_group": WHOLE[f["A"]] if whole else None, "fibre_product": {"almost_simple": f["A"], "quotient_order": quotient, "R": [size, number]},
            "realisation": "named", "references": []})
    systems.sort(key=lambda r: r["index"])
    return systems
