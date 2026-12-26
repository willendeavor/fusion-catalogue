# Almost reduced systems that were built from finite groups that have them, by gap-library/named.g, and that the MAGMA library
# does not have. Imported by tools/build_catalogue.py, which keeps them apart.
#
# They are the four in Theorem 4.1 of BGLvB26 (in references.py) with no entry in the MAGMA library. The other nine in that
# theorem are 1024.1, .2, .4 to .9 and .17.

from paper_systems import found_systems

CLAIM = "the only reduced system on this {} group, and it is tame"
SPORADIC = "one of the three nonconstrained centre-free systems on this group. The others are those of PSL5(2) and {}"

# id: (name of S, |Z(S)|, |S'|, finite group, which other groups have the system, names of the essential subgroups by order,
#      a system of the MAGMA library on the same group, references as (paper, place, about, claim))
SYSTEMS = {
    "1024.20": ("D512", 2, 256, "PSL(2,5119)", "PSL2(q) for all q = ±1023 mod 2048", {4: "C2^2"}, None, [
        ("BGLvB26", "Theorem 4.1(a)", "system", "the system of PSL2(q), with q = ±1023 mod 2048"),
        ("AOV12", "Proposition 4.3", "system", CLAIM.format("dihedral"))]),
    "1024.21": ("SD1024", 2, 256, "PSL(3,1279)", "PSL3(q) for all q = 255 mod 512", {4: "C2^2", 8: "Q8"}, None, [
        ("BGLvB26", "Theorem 4.1(b)", "system", "the system of PSL3(q), with q = 255 mod 512"),
        ("AOV12", "Proposition 4.4", "system", CLAIM.format("semidihedral"))]),
    "1024.22": (None, 2, 64, "M24", None, {}, "1024.17", [
        ("BGLvB26", "Theorem 4.1(g)", "system", "the system of M24"),
        ("OV09", "Theorem 6.10", "system", SPORADIC.format("He"))]),
    "1024.23": (None, 2, 64, "He", None, {}, "1024.17", [
        ("BGLvB26", "Theorem 4.1(g)", "system", "the system of He"),
        ("OV09", "Theorem 6.10", "system", SPORADIC.format("M24"))]),
}


def named_systems(records):
    by_id = {r["id"]: r for r in records}
    found = {i: d for i, d in found_systems().items() if d["found_by"] == "named.g"}
    if found.keys() != SYSTEMS.keys():
        raise ValueError("found.jsonl does not have the systems that are described in named_systems.py")
    systems = []
    for i, (name, centre, derived, fusion_group, also, shapes, same_group, papers) in SYSTEMS.items():
        d, (order, index) = found[i], map(int, i.split("."))
        if same_group:
            g = by_id[same_group]["group"]
            if (g["centre_order"], g["derived_order"]) != (centre, derived):
                raise ValueError(f"{i} is not on the group of {same_group}")
            name = g["name"]
        inner = order // centre
        essentials = []
        for e in d["essentials"]:
            size, aut = 2 ** len(e["basis"]), e["order"]
            # Out_S(E) = N_S(E)/E has order 2 in all of these, and Out_F(E) is S3
            essentials.append({"order": size, "name": shapes.get(size), "out_order": 6, "aut_order": aut})
        if d["aut_S"]["order"] != inner:
            raise ValueError(f"{i}: Aut_F(S) is not Inn(S)")
        systems.append({
            "id": i, "index": index, "p": 2, "n": 10, "order": order,
            "group": {"name": name, "centre_order": centre, "derived_order": derived, "small_group_id": None},
            "almost_reduced": True, "out_S": {"order": 1, "aut_order": inner}, "essentials": essentials,
            "fusion_group": fusion_group, "same_for": also, "same_group": same_group, "realisation": "named",
            "references": [{"paper": k, "place": place, "about": about, "claim": claim} for k, place, about, claim in papers]})
    return systems
