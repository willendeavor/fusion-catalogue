# Direct products that are not almost reduced, imported by tools/build_catalogue.py. Those of almost reduced fusion systems are in
# product_systems.py.
#
# The rule for direct products in the catalogue:
#   - an order in small_orders.txt has a list of every fusion system with an essential subgroup, so all the products are there
#   - for any other order, a product is only added if each of its indecomposable factors has an essential subgroup. For the orders in
#     ORDERS all of these are there. For larger ones only those of almost reduced fusion systems were added
# The products that do not fit are F x C, where C has no essential subgroups. Each is F x C for one F of which every factor has essential
# subgroups, and one C, so counts() can count them, and SmallFusionProduct in gap-library/read.g builds them. The original database has
# some, and keeps them.
#
# The products here are in gap-library/found.jsonl, with found_by "other product" and two factors. Everything else follows from the
# factors. F1 x F2 is saturated if F1 and F2 are. If one of them is exotic, so is the product, and if both come from finite groups, so
# does the product. No two are isomorphic, and none is among the other entries, because the factorisation into indecomposable fusion
# systems is unique (Oliver).

import collections
import json
import math
import re
from pathlib import Path

from paper_systems import found_systems
from small_systems import outside_brackets

# The orders after those in small_orders.txt for which every product that fits the rule has an entry
ORDERS = (256, 2187, 78125, 117649)
# The orders for which the number of products that fit follows from complete lists: the factors have order at most 2^7, 3^6, 5^6 or 7^5
COUNTED = (256, 512, 1024, 2187, 6561, 19683, 78125, 390625, 1953125, 117649, 823543, 5764801)
# The orders for which that goes for the other products too
OTHERS_KNOWN = (256, 2187)
# The fusion systems without essential subgroups on the groups of order up to 2^5, 3^4, 5^3 and 7^2
WITHOUT = Path("gap-library/factors.jsonl")
# "ORDER FACTORS NUMBER": the direct factors of S as SmallGroup IDs, and the number of S in the SmallGroups library, or - if it is not known
GROUPS = Path("tools/product_groups.txt")
DECIDES = ("exotic", "exotic_by_theorem", "realised_by_theorem")
KNOWN = {"named", "realised", "constrained", *DECIDES}


def times(*names):
    """The name of a direct product of groups. The cyclic factors come first, and equal factors give a power."""
    count = {}
    for name in names:
        if name is None:
            return None
        extension = re.search(r"[:.]", outside_brackets(name))
        for x in [f"({name})"] if extension else split(name):
            m = re.fullmatch(r"(\w+|\(.*\))\^(\d+)", x)
            base, k = (m[1], int(m[2])) if m else (x, 1)
            count[base] = count.get(base, 0) + k
    count.pop("1", None)
    cyclic = lambda x: re.fullmatch(r"C(\d+)", x)
    order = sorted(count, key=lambda x: (0, int(cyclic(x)[1])) if cyclic(x) else (1, 0))
    return "*".join(x if count[x] == 1 else f"{x}^{count[x]}" for x in order) or "1"


def split(name):
    """The parts of a name between the * that are not in brackets."""
    out, depth = [""], 0
    for c in name:
        depth += (c == "(") - (c == ")")
        if c == "*" and depth == 0:
            out.append("")
        else:
            out[-1] += c
    return out


def indecomposable(r, by_id):
    """The indecomposable factors of an entry, as entries, or None for a factor without essential subgroups."""
    ids = r.get("factors") or [f["system"] for f in r.get("computed_factors") or []]
    return [x for i in ids for x in (indecomposable(by_id[i], by_id) if i else [None])] if ids else [r]


def product_groups():
    """The two tables in GROUPS: the number of each group with the given direct factors, and the direct factors of each group that is a factor."""
    lines = [l.split(" ") for l in GROUPS.read_text(encoding="utf-8").splitlines() if not l.startswith("#")]
    numbers = {(int(order), parts): None if n == "-" else int(n) for order, parts, n in lines if not order.startswith("=")}
    return numbers, {order[1:]: parts for order, parts, _ in lines if order.startswith("=")}      # "=GROUP FACTORS -"


def group_factors(pair, group_parts):
    """The direct factors of the product of the groups of two entries, as a key of the first table."""
    return ",".join(sorted(g for r in pair for g in group_parts[".".join(map(str, r["group"]["small_group_id"]))].split(",")))


def add_numbers(records):
    """The SmallGroup IDs of the direct products in the original database that are on a group in GROUPS."""
    by_id = {r["id"]: r for r in records}
    numbers, group_parts = product_groups()
    orders = {order for order, _ in numbers}
    for r in records:
        if r["order"] in orders and not r["group"]["small_group_id"]:
            if not r["factors"]:
                raise ValueError(f"{r['id']} has no SmallGroup ID, and is not known to be a direct product")
            number = numbers[r["order"], group_factors([by_id[i] for i in r["factors"]], group_parts)]
            r["group"]["small_group_id"], r["small_group_source"] = [r["order"], number], "factors"


def other_products(systems):
    by_id = {r["id"]: r for r in systems}
    numbers, group_parts = product_groups()
    names = {tuple(r["group"]["small_group_id"]): r["group"]["name"] for r in systems if r["group"].get("small_group_id")
             and not ("*" in r["group"]["name"] and "." in outside_brackets(r["group"]["name"]))}       # A*B.C could be (A*B).C
    out, seen = [], set()
    for d in found_systems().values():
        if d["found_by"] != "other product":
            continue
        a, b = (by_id[i] for i in d["factors"])
        order, index = map(int, d["id"].split("."))
        p = a["p"]
        bases = [x for r in (a, b) for x in indecomposable(r, by_id)]
        if not all(x and x["essentials"] for x in bases):
            raise ValueError(f"{d['id']} has a factor without essential subgroups")
        key = tuple(sorted(x["id"] for x in bases))
        if order not in ORDERS or a["order"] * b["order"] != order or key in seen or not {x["realisation"] for x in bases} <= KNOWN:
            raise ValueError(f"{d['id']}: the factors do not fit")
        seen.add(key)
        essentials = [{
            "order": e["order"] * y["order"], "name": times(e["name"], y["group"]["name"]), "out_order": e["out_order"] * y["out_S"]["order"],
            "aut_order": e["aut_order"] * y["out_S"]["aut_order"]} for x, y in ((a, b), (b, a)) for e in x["essentials"]]
        product = lambda get: math.prod(map(get, (a, b)))
        core, focal = product(lambda r: r.get("core_order", 1)), product(lambda r: r.get("focal_order", r["order"]))
        if core == 1 and focal == order:
            raise ValueError(f"{d['id']} is almost reduced")
        parts = group_factors((a, b), group_parts)
        number = numbers[order, parts]
        status = {x["realisation"] for x in bases}
        out.append({
            "id": d["id"], "index": index, "p": p, "n": round(math.log(order, p)), "order": order,
            "group": {"name": names.get((order, number)) or times(a["group"]["name"], b["group"]["name"]), "centre_order": product(lambda r: r["group"]["centre_order"]),
                      "derived_order": product(lambda r: r["group"]["derived_order"]), "small_group_id": number and [order, number], "group_factors": parts},
            "almost_reduced": False, "product_of": d["factors"], "out_S": {k: product(lambda r: r["out_S"][k]) for k in ("order", "aut_order")}, "essentials": essentials,
            "core_order": core, "focal_order": focal, "constrained": status == {"constrained"},
            "computed_factors": [{"system": x["id"]} for x in bases],
            "fusion_group": None, "realisation": next((s for s in DECIDES if s in status), "constrained" if status == {"constrained"} else "product"), "references": []})
    # the same group has the same name in all of these entries: the shortest one, if there is a choice
    best = {}
    for r in out:
        best.setdefault((r["order"], r["group"]["group_factors"]), set()).add(r["group"]["name"])
    for r in out:
        r["group"]["name"] = min(best[r["order"], r["group"]["group_factors"]], key=lambda name: (len(name), name))
    out.sort(key=lambda r: (r["p"], r["n"], r["index"]))
    others = [indecomposable(r, by_id) for r in systems if r["order"] in ORDERS]
    here = {tuple(sorted(x["id"] for x in factors)) for factors in others if None not in factors}
    if here & seen:
        raise ValueError(f"these products are in the catalogue twice: {sorted(here & seen)[:5]}")
    return out


def fitting(order, factors, last):
    """The products of this order as lists of IDs, in order and not before last. factors is a dictionary from an order to the IDs."""
    out = []
    for k in sorted(factors):
        if order % k == 0 and k >= last[0]:
            for i in factors[k]:
                if (k, i) >= last:
                    out += [[i]] if k == order else [[i, *rest] for rest in fitting(order // k, factors, (k, i))]
    return out


def counts(systems):
    """For each order in COUNTED: how many direct products fit the rule, and how many have an entry. Then the same for those with a factor
    without essential subgroups, for the orders where all of them follow from complete lists, and None for the other orders."""
    by_id = {r["id"]: r for r in systems}
    parts = {r["id"]: [x["id"] if x and x["essentials"] else None for x in indecomposable(r, by_id)] for r in systems if r["essentials"] and not r.get("duplicate_of")}
    factors, whole = collections.defaultdict(list), collections.Counter()
    for i, found in parts.items():
        whole[by_id[i]["order"]] += None not in found
        if len(found) == 1:
            factors[by_id[i]["order"]].append(i)
    without = collections.Counter(int(json.loads(line)["id"].split(".")[0]) for line in WITHOUT.read_text(encoding="utf-8").splitlines())
    out = []
    for order in COUNTED:
        here = [found for i, found in parts.items() if by_id[i]["order"] == order and len(found) > 1]
        listed = {tuple(sorted(found)) for found in here if None not in found}
        expected = {tuple(sorted(found)) for found in fitting(order, {k: v for k, v in factors.items() if k < order}, (0, ""))}
        if not listed <= expected or order in ORDERS and listed != expected:
            raise ValueError(f"the direct products of order {order} do not follow the rule")
        others = sum(n * without[order // k] for k, n in whole.items() if order % k == 0 and k < order) if order in OTHERS_KNOWN else None
        out.append({"order": order, "fitting": len(expected), "fitting_listed": len(listed), "others": others, "others_listed": sum(None in found for found in here)})
    return out
