# Almost reduced systems that were built from finite groups that have them, by gap-library/named.g, and that the MAGMA library
# does not have. Imported by tools/build_catalogue.py, which keeps them apart.
#
# Order 2^9: the four in Theorem 6.1 of AOV17 (in literature.py) with no entry in the MAGMA library. The other eight in that
# theorem are 512.2 to .7, .19 and .24. 512.54 is not in the theorem, because it is not reduced.
# Order 2^10: the four in Theorem 4.1 of BGLvB26 with no entry in the MAGMA library. The other nine in that theorem are
# 1024.1, .2, .4 to .9 and .17.
# Order 2^12: two that are like 512.54, on groups that were not searched.
#
# The 38 in SIMPLE_GROUPS, of orders 2^11 to 2^13, are from gap-library/simple_groups.g and large_simple_groups.g: those of 33 simple groups,
# and of 5 extensions of these by an automorphism of order 3. These are all the simple groups that were found by going through the families
# with the formulas for their orders, and nobody has reviewed that list. The groups S of these orders were not searched, so the orders
# are not complete.

import re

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

# What papers say about the fusion systems with O_2(F) = 1 on the groups of SIMPLE_GROUPS. All of these were read.
STROTH = ("Str26", "Proposition 6.3", "{}, one of the four core-free fusion systems on this group. The others are those of {}")
ALMOST_SIMPLE = "every core-free fusion system on this group comes from an almost simple group"
ON_THESE_GROUPS = {
    "2048.65": ("vB23r", "Proposition 3.1", "system", "the only core-free fusion system on this group"),
    "4096.120": ("vB23r", "Main Theorem", "group", "no fusion system on this group is exotic"),
    "4096.121": ("vB23r", "Main Theorem", "group", "no fusion system on this group is exotic"),
    "4096.123": ("vB21", "Main Theorem", "group", ALMOST_SIMPLE),
    "4096.124": ("vB23r", "Main Theorem", "group", "no fusion system on this group is exotic"),
    "4096.125": ("vB23r", "Main Theorem", "group", "no fusion system on this group is exotic"),
    "4096.126": ("vB21", "Main Theorem", "group", ALMOST_SIMPLE),
    "4096.127": ("vB23r", "Theorem A", "group", ALMOST_SIMPLE + " with socle 3D4(2)"),
    "4096.128": ("vB23r", "Theorem A", "group", ALMOST_SIMPLE + " with socle 3D4(2)"),
    "4096.130": (*STROTH[:2], "system", STROTH[2].format("the fusion system of Ω8+(2)", "Ω8+(2):3, PΩ8+(3) and PΩ8+(3):3")),
    "4096.131": (*STROTH[:2], "system", STROTH[2].format("the fusion system of Ω8+(2):3", "Ω8+(2), PΩ8+(3) and PΩ8+(3):3")),
    "4096.132": (*STROTH[:2], "system", STROTH[2].format("the fusion system of PΩ8+(3)", "Ω8+(2), Ω8+(2):3 and PΩ8+(3):3")),
    "4096.133": (*STROTH[:2], "system", STROTH[2].format("the fusion system of PΩ8+(3):3", "Ω8+(2), Ω8+(2):3 and PΩ8+(3)")),
}
# For which q a group has this fusion system. Theorem A of BMO12 is about the groups SLn(q), SUn(q) and Spin8+(q). The conditions on q
# were worked out here, and so was the step to the quotient by the centre. For PSL2(q) and PSL3(q) on dihedral and semidihedral
# groups it follows from AOV12, as there is only one reduced fusion system.
SAME_Q = ("BMO12", "Theorem A", "theorem", "gives the same fusion system for the other q. The conditions on q were worked out here")

# id: (name of S, what S is, |Z(S)|, |S'|, |Out_F(S)|, finite group, which other groups have the system,
#      |E:Z(E)| and the name of each essential subgroup, in the order of found.jsonl)
SIMPLE_GROUPS = {
    "2048.59": ("D1024", None, 2, 512, 1, "PSL(2,6143)", "PSL2(q) for all q = ±2047 mod 4096",
                 [(1, "C2^2"), (1, "C2^2")]),
    "2048.60": ("SD2048", None, 2, 512, 1, "PSL(3,3583)", "PSL3(q) for all q = 511 mod 1024",
                 [(1, "C2^2"), (4, "Q8")]),
    "2048.61": ("C32wrC2", "a Sylow 2-subgroup of PSL3(97)", 32, 32, 1, "PSL(3,97)", "PSL3(q) for all q = 33 mod 64, and PSU3(q) for all q = 31 mod 64",
                 [(4, None), (1, "C32^2")]),
    "2048.62": ("C4wrC2wrC2", "a Sylow 2-subgroup of PSL5(5)", 4, 128, 1, "PSL(5,5)", "PSL5(q) for all q = 5 mod 8, and PSU5(q) for all q = 3 mod 8",
                 [(32, None), (128, None), (8, None), (256, None)]),
    "2048.63": ("SD32wrC2", "a Sylow 2-subgroup of PSL5(7)", 2, 256, 1, "PSL(5,7)", "PSL5(q) for all q = 7 mod 16, and PSU5(q) for all q = 9 mod 16",
                 [(32, None), (64, None), (64, None), (16, None), (64, None)]),
    "2048.64": (None, "a Sylow 2-subgroup of PSL6(3)", 2, 128, 1, "PSL(6,3)", "PSL6(q) for all q = 3 mod 8, and PSU6(q) for all q = 5 mod 8",
                 [(128, None), (128, None), (256, None), (256, None), (512, None)]),
    "2048.65": (None, "a Sylow 2-subgroup of the Tits group", 2, 256, 1, "2F(4,2)'", None,
                 [(256, None), (256, None)]),
    "2048.66": (None, "a Sylow 2-subgroup of PSL4(47)", 2, 256, 1, "PSL(4,47)", "PSL4(q) for all q = 15 mod 32, and PSU4(q) for all q = 17 mod 32",
                [(32, None), (32, None), (16, None), (16, None), (64, None)]),
    "4096.118": ("D2048", None, 2, 1024, 1, "PSL(2,12289)", "PSL2(q) for all q = ±4095 mod 8192",
                 [(1, "C2^2"), (1, "C2^2")]),
    "4096.119": ("SD4096", None, 2, 1024, 1, "PSL(3,5119)", "PSL3(q) for all q = 1023 mod 2048",
                 [(1, "C2^2"), (4, "Q8")]),
    "4096.120": ("UT(3,16)", "a Sylow 2-subgroup of PSL3(16)", 16, 16, 75, "PSL(3,16)", None,
                 [(1, "C2^8"), (1, "C2^8")]),
    "4096.121": ("UT(3,16)", "a Sylow 2-subgroup of PSL3(16)", 16, 16, 225, "PGL(3,16)", None,
                 [(1, "C2^8"), (1, "C2^8")]),
    "4096.122": ("UT(4,4)", "a Sylow 2-subgroup of PSL4(4)", 4, 64, 27, "PSL(4,4)", None,
                 [(64, None), (256, None), (64, None)]),
    "4096.123": (None, "a Sylow 2-subgroup of PSU4(4)", 4, 64, 45, "2A(3,4)", None,
                 [(1, "C2^8"), (256, None)]),
    "4096.124": (None, "a Sylow 2-subgroup of PSp4(8)", 64, 64, 49, "C(2,8)", None,
                 [(1, "C2^9"), (1, "C2^9")]),
    "4096.125": (None, "a Sylow 2-subgroup of PSp4(8)", 64, 64, 147, "C(2,8).C3", None,
                 [(1, "C2^9"), (1, "C2^9")]),
    "4096.126": (None, "a Sylow 2-subgroup of G2(4)", 4, 256, 9, "G(2,4)", None,
                 [(256, None), (64, None)]),
    "4096.127": (None, "a Sylow 2-subgroup of 3D4(2)", 2, 256, 7, "3D(4,2)", None,
                 [(256, None), (512, None)]),
    "4096.128": (None, "a Sylow 2-subgroup of 3D4(2)", 2, 256, 21, "3D(4,2).C3", None,
                 [(256, None), (512, None)]),
    "4096.129": (None, "a Sylow 2-subgroup of Ω8-(2)", 2, 256, 3, "2D(4,2)", None,
                 [(512, None), (1024, None), (512, None)]),
    "4096.130": (None, "a Sylow 2-subgroup of Ω8+(2)", 2, 256, 1, "D(4,2)", None,
                 [(512, None), (1024, None), (1024, None), (1024, None)]),
    "4096.131": (None, "a Sylow 2-subgroup of Ω8+(2)", 2, 256, 3, "D(4,2).C3", None,
                 [(512, None), (1024, None)]),
    "4096.132": (None, "a Sylow 2-subgroup of Ω8+(2)", 2, 256, 1, "D(4,3)", "PΩ8+(q) for all q = ±3 mod 8",
                 [(512, None), (1024, None), (1024, None), (1024, None), (1024, None)]),
    "4096.133": (None, "a Sylow 2-subgroup of Ω8+(2)", 2, 256, 3, "D(4,3).C3", None,
                 [(512, None), (1024, None), (1024, None)]),
    "4096.134": (None, "a Sylow 2-subgroup of PSp6(7)", 2, 128, 1, "C(3,7)", "PSp6(q) for all q = ±7 mod 16",
                 [(256, None), (512, None), (512, None), (512, None), (1024, None), (1024, None)]),
    "4096.135": (None, "a Sylow 2-subgroup of Ω7(7)", 4, 256, 1, "B(3,7)", "Ω7(q) for all q = ±7 mod 16",
                 [(128, None), (128, None), (128, None), (128, None), (256, None)]),
    "4096.136": (None, "a Sylow 2-subgroup of PSp4(31)", 2, 512, 1, "C(2,31)", "PSp4(q) for all q = ±31 mod 64",
                 [(32, None), (32, None), (16, None), (128, None), (128, None)]),
    "4096.137": (None, "a Sylow 2-subgroup of G2(31)", 2, 512, 1, "G(2,31)", "G2(q) for all q = ±31 mod 64",
                 [(128, None), (128, None), (512, None)]),
    "8192.192": ("D4096", None, 2, 2048, 1, "PSL(2,8191)", "PSL2(q) for all q = ±8191 mod 16384",
                 [(1, "C2^2"), (1, "C2^2")]),
    "8192.193": ("SD8192", None, 2, 2048, 1, "PSL(3,6143)", "PSL3(q) for all q = 2047 mod 4096",
                 [(1, "C2^2"), (4, "Q8")]),
    "8192.194": (None, "a Sylow 2-subgroup of PSL4(17)", 2, 1024, 1, "PSL(4,17)", "PSL4(q) for all q = 17 mod 32, and PSU4(q) for all q = 15 mod 32",
                 [(128, None), (128, None), (64, None), (1024, None)]),
    "8192.195": (None, "a Sylow 2-subgroup of PSL6(5)", 4, 256, 1, "PSL(6,5)", "PSL6(q) for all q = 5 mod 8, and PSU6(q) for all q = 3 mod 8",
                 [(512, None), (1024, None), (256, None), (1024, None)]),
    "8192.196": ("SD16*(C4:SD16.C2^3)", "a Sylow 2-subgroup of PSL7(3)", 4, 256, 1, "PSL(7,3)", "PSL7(q) for all q = 3 mod 8, and PSU7(q) for all q = 5 mod 8",
                 [(256, None), (256, None), (256, None), (512, None), (1024, None), (512, None)]),
    "8192.197": (None, "a Sylow 2-subgroup of Suz", 2, 512, 3, "Suz", None,
                 [(1024, None), (2048, None), (1024, None)]),
    "8192.198": (None, "a Sylow 2-subgroup of Ω8-(7)", 4, 256, 1, "2D(4,7)", "Ω8-(q) for all q = ±7 mod 16",
                 [(256, None), (256, None), (256, None), (256, None), (256, None), (512, None)]),
    "8192.199": (None, "a Sylow 2-subgroup of PSL4(31)", 2, 1024, 1, "PSL(4,31)", "PSL4(q) for all q = 31 mod 64, and PSU4(q) for all q = 33 mod 64",
                 [(32, None), (32, None), (128, None), (32, None), (32, None)]),
    "8192.200": ("C64wrC2", "a Sylow 2-subgroup of PSL3(193)", 64, 64, 1, "PSL(3,193)", "PSL3(q) for all q = 65 mod 128, and PSU3(q) for all q = 63 mod 128",
                 [(4, None), (1, "C64^2")]),
    "8192.201": ("SD64wrC2", "a Sylow 2-subgroup of PSL5(47)", 2, 1024, 1, "PSL(5,47)", "PSL5(q) for all q = 15 mod 32, and PSU5(q) for all q = 17 mod 32",
                 [(32, None), (64, None), (128, None), (32, None), (128, None)]),
}
# What the fusion system was made from, if that is not the finite group in SIMPLE_GROUPS, its essential subgroups or another entry
BUILT = {"2048.66": "the group PSU4(17), which has the same fusion system", "4096.137": "matrices of the group G2(97), which has the same fusion system",
         "8192.201": "a Sylow 2-subgroup and its character of degree 5", "4096.133": "4096.132"}
# On the same group S
SAME_S = {"4096.131": "4096.130", "4096.132": "4096.130", "4096.133": "4096.130", "4096.125": "4096.124", "4096.128": "4096.127"}


def simple_group_systems(found):
    """The systems from simple_groups.g and large_simple_groups.g, in the order of their IDs."""
    if {i for i, d in found.items() if d["found_by"] in ("simple_groups.g", "large_simple_groups.g")} != SIMPLE_GROUPS.keys():
        raise ValueError("found.jsonl does not have the fusion systems that are described in SIMPLE_GROUPS")
    systems = []
    for i, (name, about, centre, derived, out, fusion_group, also, shapes) in SIMPLE_GROUPS.items():
        d, (order, index) = found[i], map(int, i.split("."))
        if d["aut_S"]["order"] != order // centre * out or len(shapes) != len(d["essentials"]):
            raise ValueError(f"{i} is not the fusion system in found.jsonl")
        if i in SAME_S and found[SAME_S[i]]["group"] != d["group"]:
            raise ValueError(f"{i} is not on the group of {SAME_S[i]}")
        essentials = []
        for e, (inner, shape) in zip(d["essentials"], shapes):
            if e["order"] % inner or e["order"] // inner % 2:
                raise ValueError(f"{i}: |Aut_F(E)| does not have the expected order")
            essentials.append({"order": 2 ** len(e["basis"]), "name": shape, "out_order": e["order"] // inner, "aut_order": e["order"]})
        group = {"name": name or f"order {order}", "centre_order": centre, "derived_order": derived, "small_group_id": None}
        if i == "8192.196":
            group["direct_factors"] = [[16, 8], [name.split("*", 1)[1][1:-1]]]      # also the group of 8192.77 = 16.3 x 512.7
        papers = []
        if name and re.fullmatch(r"S?D\d+", name):
            semi = name.startswith("SD")
            papers.append(("AOV12", f"Proposition 4.{4 if semi else 3}", "system", CLAIM.format("semidihedral" if semi else "dihedral")))
        elif also:
            papers.append(SAME_Q)
        if i in ON_THESE_GROUPS:
            papers.append(ON_THESE_GROUPS[i])
        systems.append({
            "id": i, "index": index, "p": 2, "n": len(f"{order:b}") - 1, "order": order, "group": group, "about_group": about,
            "almost_reduced": True, "out_S": {"order": out, "aut_order": d["aut_S"]["order"]}, "essentials": essentials,
            "fusion_group": fusion_group, "same_for": also, "same_group": SAME_S.get(i), "realisation": "named",
            "built": "essential subgroups" if papers and papers[0][0] == "AOV12" else BUILT.get(i, "finite group"),
            "references": [{"paper": k, "place": place, "about": kind, "claim": claim} for k, place, kind, claim in papers]})
    return systems


def named_systems(records):
    by_id = {r["id"]: r for r in records}
    everything = found_systems()
    found = {i: d for i, d in everything.items() if d["found_by"] == "named.g"}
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
            "about_group": None, "almost_reduced": True, "out_S": {"order": out.get(order, 1), "aut_order": d["aut_S"]["order"]}, "essentials": essentials,
            "fusion_group": fusion_group, "same_for": also, "same_group": same_group, "realisation": "named", "built": None,
            "references": [{"paper": k, "place": place, "about": about, "claim": claim} for k, place, about, claim in papers]})
    return systems + simple_group_systems(everything)
