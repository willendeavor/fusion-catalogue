# Direct factors that were found for this catalogue, by calculation. The records of the MAGMA library do not have them.
#
# They are in splittings.txt, one system per line. splittings.g checks them against the library in GAP: it splits each
# system again and looks for an isomorphism from each part to the factor named here. Nobody has reviewed that calculation
# and no paper states these splittings, so they are kept in the field "computed_factors", apart from "factors", and a
# status that depends on them has its own name. See realisation_status in build_catalogue.py.
#
# indecomposable.txt has those that the same calculation found not to be direct products. They have "computed_indecomposable",
# apart from "indecomposable", which is what MAGMA recorded.

from math import prod
from pathlib import Path

LIST = Path(__file__).with_name("splittings.txt")
INDECOMPOSABLE = Path(__file__).with_name("indecomposable.txt")

# The groups S and Out_F(S) of the factors that have no essential subgroups. D4 has order 8, as in MAGMA's names.
SMALL_GROUPS = {
    "C2": [2, 1], "C4": [4, 1], "C2^2": [4, 2], "C8": [8, 1], "D4": [8, 3], "Q8": [8, 4], "C3": [3, 1], "C9": [9, 1], "C3^2": [9, 2],
    "C27": [27, 1], "He3": [27, 3], "C9:C3": [27, 4], "He3:C3": [81, 9], "C5": [5, 1], "C25": [25, 1],
}
OUT_ORDERS = {"1": 1, "C2": 2, "C3": 3, "C4": 4, "C2^2": 4, "C8": 8, "D4": 8, "Q8": 8, "SD16": 16}


def add_splittings(records):
    """Set computed_factors and computed_indecomposable, and check that the factors give every order in the record."""
    by_id = {r["id"]: r for r in records}
    for r in records:
        r["computed_factors"] = None
    for line in LIST.read_text(encoding="utf-8").splitlines():
        if line.startswith("#"):
            continue
        i, members = line.split(": ")
        r, factors, orders = by_id[i], [], []
        for name in members.split():
            if name in by_id:
                f = by_id[name]
                factors.append({"system": name})
                orders.append((f["order"], f["out_S"]["order"], f["core_order"], [(e["order"], e["out_order"]) for e in f["essentials"]]))
            else:       # S is normal, so O_p of the factor is all of it
                s, out = name.split("/")
                size = SMALL_GROUPS[s][0]
                factors.append({"system": None, "group": s, "small_group_id": SMALL_GROUPS[s], "out": out, "out_order": OUT_ORDERS[out]})
                orders.append((size, OUT_ORDERS[out], size, []))
        size, out, core = (prod(x[k] for x in orders) for k in range(3))
        essentials = sorted((e * size // s, o * out // x) for s, x, _, found in orders for e, o in found)
        if (size, out, core) != (r["order"], r["out_S"]["order"], r["core_order"]) or \
                essentials != sorted((e["order"], e["out_order"]) for e in r["essentials"]):
            raise ValueError(f"{members} is not a splitting of {i}")
        if r["factors"] or r["indecomposable"] or r["computed_factors"] or len(factors) < 2:
            raise ValueError(f"{i} cannot be given these factors")
        r["computed_factors"] = factors
    found = set()
    for line in INDECOMPOSABLE.read_text(encoding="utf-8").splitlines():
        if not line.startswith("#"):
            order, indices = line.split(": ")
            found.update(f"{order}.{i}" for i in indices.split())
    for r in records:
        r["computed_indecomposable"] = r["id"] in found
        if (r["id"] in found) != (not r["factors"] and not r["indecomposable"] and not r["computed_factors"]):
            raise ValueError(f"{r['id']} should be in one of the two lists, or have the answer from MAGMA")
