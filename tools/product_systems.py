# Almost reduced systems that were built from direct products by gap-library/products.g, and that neither the MAGMA library
# nor the paper of Parker and Semeraro has. Imported by tools/build_catalogue.py, which keeps them apart from both.
#
# They are in gap-library/found.jsonl, with found_by "products.g", the two factors ("inside"), the index in the product and
# "swap" if some automorphisms swap the two factors. One of them is a direct product, and has "factors" instead.
# The names and centralisers of the subgroups are those of the entry for the product, because the subgroups are the same.
#
# Whether there is a finite group is worked out here. F has the same O^p'(F) as the product up to the part that the index
# removes, so by BMOR21 it should come from a finite group exactly when both factors do. That was not checked by building a
# group, so the status is a "probably", except for F1 wr C2 where F1 has a named group G: that is the system of G wr C2.

import collections

from paper_systems import found_systems

# The SmallGroup IDs of these groups, where GAP can identify them
SMALL_GROUPS = {"117649.262": [117649, 262], "78125.32953": [78125, 32953]}
WREATH = "{}wrC2"


def product_systems(records):
    by_id = {r["id"]: r for r in records}
    product = {tuple(sorted(r["factors"])): r for r in records if r["factors"] and len(r["factors"]) == 2}
    here = {tuple(sorted(r["group"]["name"] for r in (by_id[a], by_id[b]))): r for (a, b), r in product.items()
            if by_id[a]["almost_reduced"] and by_id[b]["almost_reduced"]}
    systems = []
    for d in found_systems().values():
        if d["found_by"] != "products.g":
            continue
        inside, index, swap = d.get("inside") or d["factors"], d.get("index", 1), bool(d.get("swap"))
        F1, F2 = (by_id[i] for i in inside)
        order = F1["order"] * F2["order"]
        if not (F1["almost_reduced"] and F2["almost_reduced"]) or int(d["id"].split(".")[0]) != order:
            raise ValueError(f"{d['id']}: the factors do not fit")
        P = product.get(tuple(sorted(inside)))
        if P:
            whole = [{k: e[k] for k in ("order", "name", "out_order", "aut_order")} for e in P["essentials"]]
        else:       # only the direct product itself is new: E1 x S2 and S1 x E2, named as in another product on this group
            P = here[tuple(sorted((F1["group"]["name"], F2["group"]["name"])))]
            names = {e["order"]: e["name"] for e in P["essentials"]}
            whole = [{"order": e["order"] * Y["order"], "name": names[e["order"] * Y["order"]],
                      "out_order": e["out_order"] * Y["out_S"]["order"], "aut_order": e["aut_order"] * Y["out_S"]["aut_order"]}
                     for X, Y in ((F1, F2), (F2, F1)) for e in X["essentials"]]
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
        if not status <= {"named", "exotic"}:
            raise ValueError(f"{d['id']}: a factor has no definite status")
        name = None
        if swap and index == 1 and F1["fusion_group"]:
            G = F1["fusion_group"]
            name = WREATH.format(f"({G})" if any(c in G for c in ".*:") else G)
        exotic = "exotic" in status
        systems.append({
            "id": d["id"], "index": int(d["id"].split(".")[1]), "p": F1["p"], "n": F1["n"] + F2["n"], "order": order,
            "group": {**{k: P["group"][k] for k in ("name", "centre_order", "derived_order")}, "small_group_id": SMALL_GROUPS.get(d["group"])},
            "almost_reduced": True, "inside": inside, "index_in_product": index, "swaps_factors": swap, "factors": d.get("factors"),
            "out_S": {"order": n_out, "aut_order": n_aut}, "essentials": essentials, "fusion_group": name,
            "realisation": "named" if name else ("exotic" if exotic else "product") if "factors" in d else
                           "probably_exotic" if exotic else "probably_realised",
            "references": []})
    systems.sort(key=lambda r: (r["p"], r["n"], r["index"]))
    return systems


def summary(systems):
    return dict(collections.Counter(r["order"] for r in systems))
