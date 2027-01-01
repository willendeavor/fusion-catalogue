# Which almost reduced fusion systems are reduced, and which are simple. This was calculated for this catalogue.
#
# simplicity.txt has one almost reduced system per line: the ID, the index of O^p'(F) in F, and for a reduced system whether
# it is simple. The other systems are not almost reduced, so they are neither reduced nor simple. simplicity.g repeats the
# calculation in GAP. Nobody has reviewed it.
#
# O^p'(F1 x F2) = O^p'(F1) x O^p'(F2), by Lemma 2.6(b) of B. Oliver and A. Ruiz, arXiv:2007.07578. So the index of a direct product, or
# of a system built inside one, follows from its factors. For the largest ones that is how it was found. For all of them it is
# compared with the list. 4096.116 and 4096.117 have the third power of a simple fusion system as O^p'(F), and the index is 3.

from math import prod
from pathlib import Path

LIST = Path(__file__).with_name("simplicity.txt")

# The fusion systems on SmallGroup(117649, 302), a Sylow 7-subgroup of PSL3(49), need more memory than was available. Two papers
# settle them. Each is F_S(G) for a group G with F*(G) = PSL3(49), by Proposition 7.1 of GPSvB25. The fusion system of PSL3(49) is
# simple, by Proposition 4.1(b) of OR17, and has |Out_F(S)| = 768. So it is O^p'(F), and the index is |Out_F(S)| / 768. The same rule
# gives the computed index for all 15 fusion systems on the Sylow subgroups of PSL3(9) and PSL3(25).
FROM_PAPERS = {f"117649.{k}" for k in range(247, 257)}

# For these three the calculation of O^p'(F) did not finish in 25 minutes. Each is the fusion system of a group that has a simple normal
# subgroup of index 3, and the fusion system of that subgroup, on the same S, is the other entry. That one is reduced, by calculation.
# So it is O^p'(F), and the index is the quotient of the two orders |Out(S)|.
FROM_SUBGROUP = {"4096.128": "4096.127", "4096.131": "4096.130", "4096.133": "4096.132"}


def add_simplicity(systems):
    """Set reduced, simple and residual_index, the index of O^p'(F), which is None if F is not almost reduced."""
    known = {}
    for line in LIST.read_text(encoding="utf-8").splitlines():
        if line.startswith("#"):
            continue
        i, index, *rest = line.split()
        if i in known or bool(rest) != (index == "1") or rest not in ([], ["simple"], ["product"]):
            raise ValueError(f"this line of simplicity.txt is wrong: {line}")
        known[i] = int(index), rest == ["simple"]
    by_id = {r["id"]: r for r in systems}
    original = lambda r: r.get("duplicate_of") or r["id"]
    unknown = set(known) - {r["id"] for r in systems}
    if unknown:
        raise ValueError(f"simplicity.txt has unknown systems: {sorted(unknown)}")
    for r in systems:
        index, simple = known.get(original(r), (None, False))
        r["reduced"], r["simple"], r["residual_index"] = index == 1, simple, index
        if r["almost_reduced"] != (r["residual_index"] is not None):
            raise ValueError(f"simplicity.txt has to have {r['id']} if and only if it is almost reduced")
        # A reduced system here is either simple or a direct product. A simple one is not a product.
        if r["reduced"] and r["simple"] == is_product(r):
            raise ValueError(f"{r['id']} is reduced, and has to be either simple or a direct product")
    for i in FROM_PAPERS & set(by_id):
        if by_id[i]["residual_index"] * 768 != by_id[i]["out_S"]["order"]:
            raise ValueError(f"the index of {i} is not |Out_F(S)| / 768")
    for i, j in FROM_SUBGROUP.items():
        if i in by_id and (not by_id[j]["reduced"] or by_id[i]["residual_index"] * by_id[j]["out_S"]["order"] != by_id[i]["out_S"]["order"]):
            raise ValueError(f"the index of {i} does not follow from {j}")
    for r in systems:
        index = index_from_factors(r, by_id)
        if r["almost_reduced"] and index and index != r["residual_index"]:
            raise ValueError(f"the factors of {r['id']} give the index {index}, not {r['residual_index']}")


def index_from_factors(r, by_id):
    """The index of O^p'(F) from those of the factors, or None if F is not from a direct product."""
    if r.get("inside"):
        whole = prod(by_id[i]["residual_index"] for i in r["inside"]) * (2 if r["swaps_factors"] else 1)
        return whole / r["index_in_product"]
    if not is_product(r):
        return None
    indices = [by_id[f]["residual_index"] for f in r.get("factors") or [f["system"] for f in r["computed_factors"]] if f]
    return None if None in indices else prod(indices)


def is_product(r):
    """Whether the entry has direct factors, recorded or calculated."""
    return len(r.get("factors") or r.get("computed_factors") or []) > 1


def level(r):
    """0 not almost reduced, 1 almost reduced, 2 reduced, 3 simple. Each kind is part of the one before it."""
    return bool(r["almost_reduced"]) + r["reduced"] + r["simple"]
