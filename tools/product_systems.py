# Almost reduced systems that were built from direct products by gap-library/products.g, and that neither the MAGMA library
# nor the paper of Parker and Semeraro has. Imported by tools/build_catalogue.py, which keeps them apart from both.
#
# They are in gap-library/found.jsonl, with found_by "products.g", the two factors ("inside"), the index in the product and
# "swap" if some automorphisms swap the two factors. The direct products themselves have "factors" instead. One is from
# products.g. The others, with found_by "direct product", are those of the orders in COMPLETE that were missing: see direct_product() and add_products.py.
# The names and centralisers of the subgroups are those of the entry for the product, because the subgroups are the same.
#
# Whether there is a finite group follows from published theorems, once the images F1 and F2 on the two factors are known. Those
# were identified in GAP: see identifications.py. So the status is "by theorem", except for F1 wr C2 where F1 has a named
# group G: that is the system of G wr C2.
# - If F1 or F2 is exotic, so is F: if G realises F, then N_G(S1)/S1 realises F2 (PS21, start of Appendix A). This needs S1 and
#   S2 to be strongly closed in the part of F that does not swap them. S1 is normal in S, so N_F(S1) lies in that part.
# - The components of F are those of F1 and F2. If they come from finite groups, so does F, by Corollary B of BMOR21. It is not
#   enough for p >= 5 that F1 and F2 do: see Example 6 of HL25. FROM_GROUPS has the factors whose components were checked.

import collections
import math

from identifications import identifications
from paper_systems import found_systems

# The SmallGroup IDs of these groups, where GAP can identify them
SMALL_GROUPS = {"117649.262": [117649, 262], "78125.32953": [78125, 32953]}
WREATH = "{}wrC2"
# The orders for which every direct product of almost reduced fusion systems of smaller order is here or in the MAGMA library
COMPLETE = (512, 1024, 2048, 4096, 8192, 19683, 59049, 390625, 1953125, 823543, 5764801)
# The components of the factors, each of which is the fusion system of a finite simple group, as computed with ComponentsOfFusionSystem
FROM_GROUPS = {
    "27.3": "27.1", "27.4": "27.2", "81.4": "81.3", "81.5": "81.1", "81.24": "81.20", "125.2": "125.1", "243.7": "81.20", "243.22": "243.17",
    "243.23": "243.18", "243.24": "243.21", "343.4": "343.1", "343.5": "343.1", "343.7": "343.2", "343.9": "343.3", "343.11": "343.1",
    "343.12": "343.6", "625.11": "625.1", "625.23": "625.1", "625.26": "625.21",
    "64.31": "64.30", "2401.6": "2401.3", "3125.12": "625.1", "3125.53": "625.1",
    "729.5": "729.1", "729.19": "729.18", "729.20": "243.17", "729.22": "729.18", "729.24": "729.18", "729.25": "729.23",
    "729.26": "729.21", "729.27": "729.18", "729.29": "729.28", "729.31": "729.28", "729.34": "729.30", "729.35": "729.28",
    "729.36": "729.571", "729.37": "729.28", "729.38": "729.28", "729.40": "729.28", "729.44": "27.1 27.1", "729.48": "27.1 27.1",
    "729.49": "27.1 27.1", "729.51": "27.1 27.2", "729.52": "27.1 27.1", "729.53": "27.2 27.2", "729.55": "27.1 27.2",
    "729.56": "27.2 27.2", "729.57": "27.1 27.1", "729.58": "27.2 27.2", "729.59": "27.2 27.2", "729.60": "27.2 27.2",
    "729.61": "27.2 27.2", "729.63": "729.62", "729.64": "729.62", "729.65": "729.62", "729.66": "729.62", "729.69": "729.68",
    "729.70": "729.67", "729.149": "729.16", "729.570": "729.28", "729.968": "27.1 27.1",
}


def base_factors(r, by_id):
    """The indecomposable direct factors of a system, which can have factors that are products themselves."""
    return [x for f in r["factors"] for x in base_factors(by_id[f], by_id)] if r.get("factors") else [r]


# Groups that are direct products although an indecomposable fusion system on them is a factor here. DirectFactorsOfGroup of GAP gave
# them, for every group of such a factor. The three of order 2^9 and 2^10 have no SmallGroup ID, so they have their name instead
SPLIT_GROUPS = {
    (243, 51): [(3, 1), (81, 7)], (729, 453): [(27, 3)] * 2, (729, 479): [(3, 1)] * 2 + [(81, 7)], (2187, 8705): [(27, 3), (81, 7)],
    (2187, 8707): [(27, 3), (81, 8)], (2187, 8709): [(27, 3), (81, 9)],
    (15625, 240): [(125, 3)] * 2, ("D4*D4^2",): [(8, 3)] * 3, ("D4^2.C2*D4",): [(8, 3), (128, 928)],
    ("C2^4.C2^5.C2",): [(8, 3), (128, 928)],
}


def group_factors(r, by_id):
    """The indecomposable direct factors of S, for an entry that is a direct product or was built from one. Otherwise None."""
    if not r.get("factors") and not r.get("inside"):
        given = r["group"].get("direct_factors")        # an entry that is not from a product, on a group that is one
        return tuple(sorted(map(tuple, given), key=str)) if given else None
    out = []
    for f in r.get("factors") or r["inside"]:
        g = tuple(by_id[f]["group"]["small_group_id"] or (by_id[f]["group"]["name"],))
        out += group_factors(by_id[f], by_id) or SPLIT_GROUPS.get(g, [g])
    return tuple(sorted(out, key=str))


def times(names):
    """The name of a direct product, with brackets around a factor that is an extension: D4*(D4:D4). Equal neighbours give a power."""
    if None in names:       # a few subgroups have no name in named_systems.py
        return None
    out = []
    for name in names:
        name = f"({name})" if any(c in name for c in ":.") or "wr" in name else name
        if out and out[-1][0] == name:
            out[-1][1] += 1
        else:
            out.append([name, 1])
    return "*".join(name if k == 1 else (f"({name})^{k}" if "^" in name and name[0] != "(" else f"{name}^{k}") for name, k in out)


# S = D4 x (D4 wr C2), the Sylow subgroup of Alt(14), is also in the library, where it has another name
SAME_GROUP = {((8, 3), (128, 928)): "1024.6"}


# A status that is given by a theorem and a calculation. A product has it if it depends on such a factor
BY_THEOREM = ("exotic_by_theorem", "realised_by_theorem")


def product_status(factors):
    status = {r["realisation"] for r in factors}
    return next((s for s in ("exotic", *BY_THEOREM) if s in status), "product")


def direct_product(d, by_id):
    """A direct product of two almost reduced systems. Its essential subgroups are E x S2 and S1 x E.

    Two groups of the same name can be different here, so the SmallGroup IDs of the factors of S are kept as well.
    """
    F1, F2 = (by_id[i] for i in d["factors"])
    factors = base_factors(F1, by_id) + base_factors(F2, by_id)
    groups = tuple(tuple(r["group"]["small_group_id"] or (r["group"]["name"],)) for r in factors)
    order = math.prod(r["order"] for r in factors)
    if not all(r["almost_reduced"] and r["realisation"] in ("named", "realised", "exotic", *BY_THEOREM) for r in factors) or int(d["id"].split(".")[0]) != order:
        raise ValueError(f"{d['id']}: the factors do not fit")
    essentials = []
    for i, r in enumerate(factors):
        rest = factors[:i] + factors[i + 1:]
        for e in r["essentials"]:
            essentials.append({
                "order": e["order"] * math.prod(x["order"] for x in rest),
                "name": times([e["name"] if x is r and j == i else x["group"]["name"] for j, x in enumerate(factors)]),
                "out_order": e["out_order"] * math.prod(x["out_S"]["order"] for x in rest),
                "aut_order": e["aut_order"] * math.prod(x["out_S"]["aut_order"] for x in rest)})
    product = lambda k: math.prod(r["group"][k] for r in factors)
    name = by_id[SAME_GROUP[groups]]["group"]["name"] if groups in SAME_GROUP else times([r["group"]["name"] for r in factors])
    return {
        "id": d["id"], "index": int(d["id"].split(".")[1]), "p": F1["p"], "n": F1["n"] + F2["n"], "order": order,
        "group": {"name": name, "centre_order": product("centre_order"), "derived_order": product("derived_order"),
                  "small_group_id": None, "direct_factors": [list(g) for g in groups]},
        "almost_reduced": True, "inside": d["factors"], "index_in_product": 1, "swaps_factors": False, "factors": d["factors"],
        "out_S": {k: math.prod(r["out_S"][k] for r in factors) for k in ("order", "aut_order")}, "essentials": essentials,
        "fusion_group": None, "realisation": product_status(factors), "references": []}


def all_direct_products(systems, order):
    """The factors, as IDs of indecomposable systems, of every direct product of this order of the almost reduced systems."""
    by_id = {r["id"]: r for r in systems}
    reduced = [r for r in systems if r["almost_reduced"] and not r.get("duplicate_of") and order % r["order"] == 0]
    of_order = collections.defaultdict(list)
    for r in reduced:
        of_order[r["order"]].append(sorted(x["id"] for x in base_factors(r, by_id)))
    return {tuple(sorted(a + b)) for m in of_order for a in of_order[m] for b in of_order.get(order // m, [])}


def product_systems(records, extra, named):
    """The systems. The factors can be from the MAGMA library (records), from the paper (extra) or from named_systems.py."""
    by_id = {r["id"]: r for r in records + extra + named}
    product = {tuple(sorted(r["factors"])): r for r in records if r["factors"] and len(r["factors"]) == 2}
    here = {tuple(sorted(r["group"]["name"] for r in (by_id[a], by_id[b]))): r for (a, b), r in product.items()
            if by_id[a]["almost_reduced"] and by_id[b]["almost_reduced"]}
    systems, identified = [], identifications()
    # by order, because the factors can be direct products from here
    for d in sorted((d for d in found_systems().values() if d["found_by"] == "direct product"), key=lambda d: int(d["id"].split(".")[0])):
        r = by_id[d["id"]] = direct_product(d, by_id)
        systems.append(r)
        product[tuple(sorted(d["factors"]))] = r
    # a product of three can be stored with other factors than the pair that is needed, so they are found by the indecomposable ones too
    pieces = lambda ids: tuple(sorted(x["id"] for i in ids for x in base_factors(by_id[i], by_id)))
    by_pieces = {pieces(ids): r for ids, r in product.items()}
    for d in found_systems().values():
        if d["found_by"] != "products.g":
            continue
        inside, index, swap = d.get("inside") or d["factors"], d.get("index", 1), bool(d.get("swap"))
        F1, F2 = (by_id[i] for i in inside)
        order = F1["order"] * F2["order"]
        if not (F1["almost_reduced"] and F2["almost_reduced"]) or int(d["id"].split(".")[0]) != order:
            raise ValueError(f"{d['id']}: the factors do not fit")
        P = product.get(tuple(sorted(inside))) or by_pieces.get(pieces(inside))
        if P:
            whole = [{k: e[k] for k in ("order", "name", "out_order", "aut_order")} for e in P["essentials"]]
        else:       # only the direct product itself is new: E1 x S2 and S1 x E2, named as in another product on this group
            P = here[tuple(sorted((F1["group"]["name"], F2["group"]["name"])))]
            names = {e["order"]: e["name"] for e in P["essentials"]}
            whole = [{"order": e["order"] * Y["order"], "name": names[e["order"] * Y["order"]],
                      "out_order": e["out_order"] * Y["out_S"]["order"], "aut_order": e["aut_order"] * Y["out_S"]["aut_order"]}
                     for X, Y in ((F1, F2), (F2, F1)) for e in X["essentials"]]
        if any(P["group"][k] != F1["group"][k] * F2["group"][k] for k in ("centre_order", "derived_order")):
            raise ValueError(f"{d['id']}: {P['id']} is on another group")      # groups can share a name
        n_out = F1["out_S"]["order"] * F2["out_S"]["order"] * (1 + swap) // index
        n_aut = F1["out_S"]["aut_order"] * F2["out_S"]["aut_order"] * (1 + swap) // index
        if "aut_S" in d:
            if d["aut_S"]["order"] != n_aut or len(d["essentials"]) * (1 + swap) != len(whole):
                raise ValueError(f"{d['id']}: the orders do not fit its product")
            essentials = []
            for e in d["essentials"]:
                size, aut = F1["p"] ** len(e["basis"]), e["order"]
                fits = {(w["name"], w["aut_order"] // w["out_order"]) for w in whole
                        if w["order"] == size and w["aut_order"] % aut == 0 and index % (w["aut_order"] // aut) == 0}
                if len({inner for _, inner in fits}) != 1:
                    raise ValueError(f"{d['id']}: {fits} for an essential subgroup of order {size}")
                name = fits.copy().pop()[0] if len(fits) == 1 else None
                essentials.append({"order": size, "name": name, "out_order": aut // fits.pop()[1], "aut_order": aut})
        else:
            essentials = whole
        status = {F1["realisation"], F2["realisation"]}
        if not status <= {"named", "realised", "product", "exotic"}:
            raise ValueError(f"{d['id']}: a factor has no definite status")
        name = None
        if swap and index == 1 and F1["fusion_group"]:
            G = F1["fusion_group"]
            name = WREATH.format(f"({G})" if any(c in G for c in ".*:") else G)
        exotic = "exotic" in status
        if "factors" not in d and not name:
            if sorted(identified.get(d["id"], [])) != sorted(inside):
                raise ValueError(f"{d['id']}: the images on the two factors were not identified")
            if not exotic and not all(by_id[c]["realisation"] == "named" for i in inside for c in FROM_GROUPS[i].split()):
                raise ValueError(f"{d['id']}: the components were not checked")
        systems.append({
            "id": d["id"], "index": int(d["id"].split(".")[1]), "p": F1["p"], "n": F1["n"] + F2["n"], "order": order,
            "group": {**{k: P["group"][k] for k in ("name", "centre_order", "derived_order")}, "small_group_id": SMALL_GROUPS.get(d["group"]),
                      **{k: v for k, v in P["group"].items() if k == "direct_factors"}},
            "almost_reduced": True, "inside": inside, "index_in_product": index, "swaps_factors": swap, "factors": d.get("factors"),
            "out_S": {"order": n_out, "aut_order": n_aut}, "essentials": essentials, "fusion_group": name,
            "realisation": "named" if name else ("exotic" if exotic else "product") if "factors" in d else
                           "exotic_by_theorem" if exotic else "realised_by_theorem",
            "references": []})
    # every direct product of these orders is in the MAGMA library or here, and only once
    for order in COMPLETE:
        direct = [tuple(sorted(x["id"] for f in r["factors"] for x in base_factors(by_id[f], by_id)))
                  for r in records + systems if r["order"] == order and r["almost_reduced"] and r["factors"]]
        if len(set(direct)) != len(direct) or set(direct) != all_direct_products(records + extra + named + systems, order):
            raise ValueError(f"the direct products of order {order} are not all here once")
    systems.sort(key=lambda r: (r["p"], r["n"], r["index"]))
    return systems


def summary(systems):
    return dict(collections.Counter(r["order"] for r in systems))
