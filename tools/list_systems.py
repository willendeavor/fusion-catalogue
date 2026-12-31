# Almost reduced systems of orders 3^9, 3^10, 5^8 and 7^7 that were taken from the lists in Parker and Semeraro's repository (PS26 in
# references.py), with their agreement. They are neither in the MAGMA library nor built from products. Imported by
# tools/build_catalogue.py, which keeps them apart from all others.
#
# listed.jsonl has one line for each: the ID, the folder, the group and the number in their folder "results" (commit in COMMIT), what
# they say about finite groups, and |Z(S)|, |S'|, |Out_F(S)| and the essential subgroups, which were worked out here from their
# generators. The generators are in gap-library, in the format of this library. "residual_source" says where the index of O^p'(F) in
# simplicity.txt is from: "calculation" if it was calculated here too, or "lists" if it is only from their lists.
#
# Whether a system comes from a finite group is what their lists say. Their paper with the proofs is still being written, so the
# status is exotic_by_list or realised_by_list, and never counted with the published results.

import collections
import json
from pathlib import Path

from paper_systems import found_systems

LISTED = Path(__file__).with_name("listed.jsonl")
COMMIT = "4d9ee5b69d8ced35657cc44ca5e0533abed442f8"
FILES = f"https://github.com/semeraro3733-glitch/FusionSystems/blob/{COMMIT}/results/"
PRIMES = {19683: (3, 9), 59049: (3, 10), 390625: (5, 8), 823543: (7, 7)}
# How many almost reduced fusion systems their lists have for each order, for the orders that they treat completely
TOTALS = {6561: 305, 19683: 734, 78125: 147, 390625: 1030, 117649: 273, 823543: 219}

# Their names for the groups that have no SmallGroup ID in GAP. The numbers at 3^9 are those of D. Burrell's library GRPS39
NAMES = {"UT3_27": "UT_3(27)", "S_0": "S_0(25)", "S_1": "S_1(25)", "S_w": "S_w(25)", "7.1287.10020": "B(5,8;0,0,0,0)",
         "7.1287.10120": "B(5,8;0,1,0,0)", "C5wrC5_x_C5_x_C5": "C5wrC5*C5^2"}
ABOUT = {
    "17595": "a Sylow 3-subgroup of PGL3(163)", "89091561": "a Sylow 3-subgroup of an extension of PSL3(19) × PSL3(19) by a group of order 3",
    "89099491": "a Sylow 3-subgroup of an extension of PSU3(8) × PSU3(8) by a group of order 3", "91796221": "a Sylow 3-subgroup of Ω7(3)",
    "91817415": "a Sylow 3-subgroup of PSp6(3) and of Co1", "91871892": "a Sylow 3-subgroup of PSL5(19)",
    "4034177555": "a Sylow 3-subgroup of an extension of PSU3(8) × PSU3(8) by a group of order 3", "4034084638": "a Sylow 3-subgroup of Alt(21)",
    "UT3_27": "a Sylow 3-subgroup of PSL3(27)", "S_0": "a Sylow 5-subgroup of PSp4(25)", "7.1287.10020": "a Sylow 5-subgroup of PSU5(49)",
    "C5wrC5_x_C5_x_C5": "a Sylow 5-subgroup of Alt(35)", "2393": "a Sylow 7-subgroup of PGL7(8)",
}
# A direct product that has other entries here too: the indecomposable factors of S and the name of S there
PRODUCTS = {"4034084638": [[3, 1], [81, 7], [81, 7]]}


def group_name(folder, name):
    if name in NAMES:
        return NAMES[name]
    if folder == "7_7":
        return f"SmallGroup(823543,{name})"
    if name.isdigit():
        return f"GRPS39 {name}"
    letter, *parts = name.split("_")        # S_w1_1_w4 is S(w,1,w^4), where w generates the multiplicative group of GF(9)
    return f"{letter}({','.join({'w0': '1', 'w1': 'w'}.get(x, x.replace('w', 'w^')) for x in parts)})"


def list_systems(products):
    """The systems, in the order of their IDs. products are the systems that were built here, for the name of a group they share."""
    found, systems = found_systems(), []
    for d in map(json.loads, LISTED.read_text(encoding="utf-8").splitlines()):
        order, index = map(int, d["id"].split("."))
        (p, n), centre, line = PRIMES[order], d["centre"], found[d["id"]]
        essentials = [{"order": size, "name": shape, "out_order": aut // inner, "aut_order": aut} for size, aut, inner, shape in d["essentials"]]
        if line["found_by"] != "Parker and Semeraro" or line["aut_S"]["order"] != d["out_S"] * order // centre or (
                [(p ** len(e["basis"]), e["order"]) for e in line["essentials"]] != [(e["order"], e["aut_order"]) for e in essentials]):
            raise ValueError(f"{d['id']}: listed.jsonl does not fit found.jsonl")
        group = {"name": group_name(d["folder"], d["group"]), "centre_order": centre, "derived_order": d["derived"],
                 "small_group_id": [order, int(d["group"])] if d["folder"] == "7_7" else None}
        if d["group"] in PRODUCTS:
            group["direct_factors"] = PRODUCTS[d["group"]]
            # Links in build_site.py compares the direct factors, so any name of the group will do
            group["name"] = min(r["group"]["name"] for r in products if r["order"] == order and r["inside"] == ["81.1", "243.17"])
        place = f"results/{d['folder']}/{d['group']}.g, number {d['number']}"
        systems.append({
            "id": d["id"], "index": index, "p": p, "n": n, "order": order, "group": group, "about_group": ABOUT.get(d["group"]),
            "listed_in": d["folder"], "listed_group": d["group"], "listed_number": d["number"], "listed_url": f"{FILES}{d['folder']}/{d['group']}.g",
            "listed_finite_groups": d["finite"] or None, "almost_reduced": True, "out_S": {"order": d["out_S"], "aut_order": line["aut_S"]["order"]},
            "essentials": essentials, "fusion_group": None, "realisation": "exotic_by_list" if d["status"] == "exotic" else "realised_by_list",
            "residual_source": d["residual_source"],
            "references": [{"paper": "PS26", "place": place, "about": "system",
                            "claim": "listed as exotic" if d["status"] == "exotic" else "listed as coming from a finite group"}]})
    if [r["id"] for r in systems] != [i for i, d in found.items() if d["found_by"] == "Parker and Semeraro"]:
        raise ValueError("listed.jsonl and found.jsonl do not have the same fusion systems from the lists")
    return systems


def check_totals(library):
    """With these, every order that the lists treat completely has as many almost reduced fusion systems here as there."""
    here = collections.Counter(r["order"] for r in library if r["almost_reduced"] and not r.get("duplicate_of"))
    if any(here[order] != total for order, total in TOTALS.items()):
        raise ValueError(f"the lists of PS26 have other totals: {[(o, here[o], t) for o, t in TOTALS.items() if here[o] != t]}")


def summary(systems):
    return dict(collections.Counter(r["order"] for r in systems))
