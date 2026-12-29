# Almost reduced systems that were built from finite groups that have them, by gap-library/named.g, and that the MAGMA library
# does not have. Imported by tools/build_catalogue.py, which keeps them apart.
#
# Order 2^9: the four in Theorem 6.1 of AOV17 (in literature.py) with no entry in the MAGMA library. The other eight in that
# theorem are 512.2 to .7, .19 and .24. 512.54 is not in the theorem, because it is not reduced.
# Order 2^10: the four in Theorem 4.1 of BGLvB26 with no entry in the MAGMA library. The other nine in that theorem are
# 1024.1, .2, .4 to .9 and .17.
# Order 2^12: two that are like 512.54, on groups that were not searched.

from paper_systems import found_systems

CLAIM = "the only reduced fusion system on this {} group, and it is tame"
SPORADIC = "one of the three nonconstrained centre-free fusion systems on this group. The others are those of PSL5(2) and {}"

# id: (name of S, |Z(S)|, |S'|, finite group, which other groups have the system, names of the essential subgroups by order,
#      a system of the MAGMA library on the same group, references as (paper, place, about, claim))
SYSTEMS = {
    "512.50": ("D256", 2, 128, "PSL(2,3583)", "PSL2(q) for all q = ±511 mod 1024", {4: "C2^2"}, None, [
        ("AOV17", "Theorem 6.1(a)", "system", "the fusion system of PSL2(q), with q = ±511 mod 1024"),
        ("AOV12", "Proposition 4.3", "system", CLAIM.format("dihedral"))]),
    "512.51": ("SD512", 2, 128, "PSL(3,127)", "PSL3(q) for all q = 127 mod 256", {4: "C2^2", 8: "Q8"}, None, [
        ("AOV17", "Theorem 6.1(b)", "system", "the fusion system of PSL3(q), with q = 127 mod 256"),
        ("AOV12", "Proposition 4.4", "system", CLAIM.format("semidihedral"))]),
    "512.52": ("SmallGroup(512,60329)", 2, 64, "HS", None, {}, None, [
        ("AOV17", "Theorem 6.1(i) and Proposition 6.3", "system", "the fusion system of HS, the only reduced one on this group, and it is tame")]),
    "512.53": ("SmallGroup(512,58362)", 2, 64, "O'N", None, {}, None, [
        ("AOV17", "Theorem 6.1(j) and Proposition 6.3", "system", "the fusion system of O'N, the only reduced one on this group, and it is tame")]),
    "512.54": (None, 8, 8, "PSL(2,7)wrC3", None, {256: "C2^2*D4^2"}, "512.48", []),
    "1024.20": ("D512", 2, 256, "PSL(2,5119)", "PSL2(q) for all q = ±1023 mod 2048", {4: "C2^2"}, None, [
        ("BGLvB26", "Theorem 4.1(a)", "system", "the fusion system of PSL2(q), with q = ±1023 mod 2048"),
        ("AOV12", "Proposition 4.3", "system", CLAIM.format("dihedral"))]),
    "1024.21": ("SD1024", 2, 256, "PSL(3,1279)", "PSL3(q) for all q = 255 mod 512", {4: "C2^2", 8: "Q8"}, None, [
        ("BGLvB26", "Theorem 4.1(b)", "system", "the fusion system of PSL3(q), with q = 255 mod 512"),
        ("AOV12", "Proposition 4.4", "system", CLAIM.format("semidihedral"))]),
    "1024.22": (None, 2, 64, "M24", None, {}, "1024.17", [
        ("BGLvB26", "Theorem 4.1(g)", "system", "the fusion system of M24"),
        ("OV09", "Theorem 6.10", "system", SPORADIC.format("He"))]),
    "1024.23": (None, 2, 64, "He", None, {}, "1024.17", [
        ("BGLvB26", "Theorem 4.1(g)", "system", "the fusion system of He"),
        ("OV09", "Theorem 6.10", "system", SPORADIC.format("M24"))]),
    "4096.116": ("D8^3", 8, 64, "PSL(2,17)wrC3", None, {1024: "C2^2*D8^2"}, None, []),
    "4096.117": ("SD16^3", 8, 64, "PSL(3,3)wrC3", None, {1024: "C2^2*SD16^2", 2048: "Q8*SD16^2"}, None, []),
}


# |Out_F(E)| or |Out_F(S)| by the order of the subgroup, if it is not 6 or 1
OUT = {"512.53": {64: 60}, "512.54": {512: 3}, "4096.116": {4096: 3}, "4096.117": {4096: 3}}
SMALL_GROUPS = {"512.52": [512, 60329], "512.53": [512, 58362]}


def named_systems(records):
    by_id = {r["id"]: r for r in records}
    found = {i: d for i, d in found_systems().items() if d["found_by"] == "named.g"}
    if found.keys() != SYSTEMS.keys():
        raise ValueError("found.jsonl does not have the fusion systems that are described in named_systems.py")
    systems = []
    for i, (name, centre, derived, fusion_group, also, shapes, same_group, papers) in SYSTEMS.items():
        d, (order, index) = found[i], map(int, i.split("."))
        if same_group:
            g = by_id[same_group]["group"]
            if (g["centre_order"], g["derived_order"]) != (centre, derived):
                raise ValueError(f"{i} is not on the group of {same_group}")
            name = g["name"]
        n, inner, out = len(f"{order:b}") - 1, order // centre, OUT.get(i, {})
        essentials = []
        for e in d["essentials"]:
            size, aut = 2 ** len(e["basis"]), e["order"]
            # Out_F(E) is S3 for all of these but one, so N_S(E)/E has order 2
            essentials.append({"order": size, "name": shapes.get(size), "out_order": out.get(size, 6), "aut_order": aut})
        if d["aut_S"]["order"] != inner * out.get(order, 1):
            raise ValueError(f"{i}: Aut_F(S) does not have the expected order")
        systems.append({
            "id": i, "index": index, "p": 2, "n": n, "order": order,
            "group": {"name": name, "centre_order": centre, "derived_order": derived, "small_group_id": SMALL_GROUPS.get(i)},
            "almost_reduced": True, "out_S": {"order": out.get(order, 1), "aut_order": d["aut_S"]["order"]}, "essentials": essentials,
            "fusion_group": fusion_group, "same_for": also, "same_group": same_group, "realisation": "named",
            "references": [{"paper": k, "place": place, "about": about, "claim": claim} for k, place, about, claim in papers]})
    return systems
