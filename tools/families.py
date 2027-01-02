"""The published families of exotic fusion systems, and what the papers call each one that is in the catalogue.

families() returns a list of families. Each has a key, a title, the papers, a description, and its members: the name in the
paper, the ID here, and a note if there is something to add. Names are plain text such as F_7^1(4_1): see family_name in site_text.py.

Every member is checked when the catalogue is built. The definition of the family gives |Out_F(S)| and the orders of the
essential subgroups and their outer automisers, and an entry with other orders stops the build. Where two members have the same
orders, a calculation in tools/families.g tells them apart, and its result is written next to them below.
"""

import json
from math import gcd
from pathlib import Path

ABELIAN = Path(__file__).parent / "abelian_index_p.json"     # from families.g


def gl2(q):
    return (q * q - 1) * (q * q - q)


################################ The families ################################

RUIZ_VIRUEL = [("RV1", "343.10"), ("RV2", "343.8"), ("RV3", "343.13")]


def diaz_ruiz_viruel():
    """Tables 2 to 6 of DRV07. The groups are B(3, r; 0, c, 0), and V and E are essential subgroups of order 9 and 27."""
    ids = {
        (4, 0): {"1": "81.22", "2": "81.21", "2.2": "81.25", "1.2": "81.26"}, (4, 2): {"3": "81.16", "3.2": "81.17"},
        (6, 0): {"1": "729.3", "2": "729.2", "2.2": "729.6", "1.2": "729.7"}, (6, 1): {"3": "729.8", "3.2": "729.9"}, (6, 2): {"4": "729.10", "4.2": "729.11"},
        (8, 0): {"1": "6561.4", "2": "6561.3", "2.2": "6561.7", "1.2": "6561.8"},
        (8, 1): {"3": "6561.9", "3.2": "6561.10"}, (8, 2): {"4": "6561.11", "4.2": "6561.12"},     # families.g: c = 1 on 6561.u3, and c = 2 on 6561.u4
        (5, 0): {"1": "243.5", "2": "243.4", "3": "243.6", "4": "243.2", "5": "243.3"},
        (7, 0): {"1": "2187.7", "2": "2187.5", "3": "2187.8", "4": "2187.4", "5": "2187.6"},
        (9, 0): {"1": "19683.648", "2": "19683.646", "3": "19683.649", "4": "19683.645", "5": "19683.647"}}
    v, e, both = [9, 48], [27, 24], [27, 48]
    for (r, _), here in sorted(ids.items()):
        abelian = [3 ** (r - 1), 48]
        odd = {"1": [abelian, e], "2": [abelian, both], "3": [abelian, v], "4": [abelian, v, e], "5": [v, e]}
        for name, i in here.items():
            number, extended = name.split(".")[0], name.endswith(".2")
            if r % 2:
                expected = 4, odd[number]
            elif number == "2":
                expected = (4, [[9, 24]]) if extended else (2, [[9, 24], [9, 24]])
            else:
                expected = (4, [[9, 48]]) if extended else (2, [[9, 24]])
            note = "Not a fusion system of 3 · ³D₄(q), as the paper has it. The name is from Grazian and Parker" if r % 2 and number == "5" else ""
            yield f"F(3^{r}, {number})" + (".2" if extended else ""), i, note, expected


# F(r, n, q, R) and F(r, n, q, Q), by (n, q) and r. Every F-automorphism group is worked out from r, so the orders identify most of
# them. For q = 9 and 25 there are three with the orders of r = 1 or 2, and families.g finds the one where Aut_F(R) has all scalars
CLELLAND_PARKER = {
    ("R", 2, 5): {1: "625.25", 2: "625.16", 4: "625.9"}, ("R", 2, 7): {1: "2401.7", 2: "2401.4"},
    ("R", 3, 5): {1: "3125.51"}, ("Q", 3, 5): {1: "3125.35"},                                   # families.g: Aut_F(V) is irreducible on V
    ("R", 3, 7): {1: "16807.8"}, ("Q", 3, 7): {1: "16807.10", 3: "16807.5"},
    ("R", 4, 5): {1: "15625.25", 2: "15625.11"}, ("Q", 4, 5): {1: "15625.31", 2: "15625.18", 4: "15625.328"},
    ("R", 4, 7): {1: "117649.341", 2: "117649.327", 3: "117649.310", 6: "117649.293"}, ("Q", 4, 7): {1: "117649.339", 2: "117649.318"},
    ("R", 5, 7): {1: "823543.135"}, ("Q", 5, 7): {1: "823543.137"},
    ("R", 2, 9): {1: "6561.1219", 2: "6561.1210", 4: "6561.1208"}, ("R", 2, 25): {1: "390625.963", 2: "390625.953", 4: "390625.942"}}


def clelland_parker():
    for (x, n, q), here in CLELLAND_PARKER.items():
        divides = gcd(n + 2 if x == "R" else n, q - 1)
        if sorted(here) != [r for r in range(1, divides + 1) if divides % r == 0]:
            raise ValueError(f"F(r, {n}, {q}, {x}) is not there for every r that divides {divides}")
        for r, i in here.items():
            yield f"F({r}, {n}, {q}, {x})", i, "", ((q - 1) ** 2 // r, [[q ** (n + 1), gl2(q) // r], [q ** (2 if x == "R" else 3), gl2(q) // r]])


HENKE_SHPECTOROV = [("O^3'(F)", "6561.1213", "", (32, [[729, 80640], [81, 2880]])), ("F", "6561.1", "", (64, [[729, 161280], [81, 5760]]))]


def polynomial(by_id):
    """The subsystems of F(2, q, R) of index prime to p, and those of the same with V pruned. q is 9 or 25."""
    for q, order, largest, smallest, count in (9, 6561, "6561.1223", "6561.1206", 18), (25, 390625, "390625.966", "390625.935", 28):
        whole = by_id[largest]["out_S"]["order"]
        found = [r for r in by_id.values() if r["order"] == order and r["group"]["name"] == by_id[largest]["group"]["name"] and r["realisation"] in ("exotic", "exotic_by_list", "probably_exotic")
                 and r["id"] not in ("6561.1", "6561.1213") and {e["order"] for e in r["essentials"]} <= {q ** 2, q ** 3}]
        if len(found) != count:
            raise ValueError(f"{len(found)} polynomial fusion systems for q = {q}")
        for r in found:
            pruned, out = len(r["essentials"]) == 1, r["out_S"]["order"]
            name, index = f"F(2, {q}, R)" + ("_P" if pruned else ""), whole // out
            name = f"O^{by_id[largest]['p']}'({name})" if r["id"] == smallest else name if index == 1 else f"index {index} in {name}"
            yield name, r["id"], "", (whole // index, [[q ** 2, gl2(q) * (2 if q in (9, 25) else 1) // index]] + ([] if pruned else [[q ** 3, gl2(q) * 2 // index]]))


PARKER_STROTH = [
    ("p = 5", "625.27", "", (16, [[125, 480], [25, 120]])), ("p = 5, second", "625.29", "One class of essential subgroups", (16, [[25, 120]])),
    ("p = 7", "117649.375", "", (36, [[16807, 2016], [49, 336]])), ("p = 7, second", "117649.377", "One class of essential subgroups", (36, [[49, 336]]))]

# Table 5.1 of PS18. W, Q and R are the essential subgroups there. The systems with W only are named by a set of the classes 1 to 6 of W,
# up to multiplication: 3_1 is {1, 2, 3}. The number of classes and |Out_F(S)| do not tell all of them apart, and the sets do. They are
# read from the generators of W in gap-library, which are g1 g2^c and the centre, with c the class
W, Q, R, Q7, RES = [49, 336], [16807, 2016], [16807, 2016], [16807, 30240], "index prime to 7"
EITHER = "The paper leaves open which of its two names is which: 3_2 and 3_3 swap if the classes are numbered the other way round"
G2_7 = [
    ("F_7^0", "117649.372", "", 36, [R, Q7]), ("F_7^1(1_1)", "117649.361", "", 6, [W]),
    ("F_7^1(2_1)", "117649.359", "", 6, [W] * 2), ("F_7^1(2_2)", "117649.358", "", 6, [W] * 2), ("F_7^1(2_3)", "117649.367", "", 12, [W]), ("O^7'(F_7^1(2_3))", "117649.360", "", 6, [W] * 2),
    ("F_7^1(3_1)", "117649.354", "", 6, [W] * 3), ("F_7^1(3_2) or F_7^1(3_3)", "117649.355", EITHER, 6, [W] * 3), ("F_7^1(3_2) or F_7^1(3_3)", "117649.356", EITHER, 6, [W] * 3),
    ("F_7^1(3_4)", "117649.369", "", 18, [W]), ("O^7'(F_7^1(3_4))", "117649.357", "", 6, [W] * 3),
    ("F_7^1(4_1)", "117649.352", "", 6, [W] * 4), ("F_7^1(4_2)", "117649.351", "", 6, [W] * 4), ("F_7^1(4_3)", "117649.366", "", 12, [W] * 2), ("O^7'(F_7^1(4_3))", "117649.353", "", 6, [W] * 4),
    ("F_7^1(5_1)", "117649.350", "", 6, [W] * 5),
    ("F_7^1(6_1)", "117649.377", "", 36, [W]), ("index 2 in F_7^1(6_1)", "117649.368", "", 18, [W] * 2), ("index 3 in F_7^1(6_1)", "117649.364", "", 12, [W] * 3), ("O^7'(F_7^1(6_1))", "117649.349", "", 6, [W] * 6),
    ("F_7^2(1)", "117649.365", "", 12, [W, [16807, 672]]), ("F_7^2(2)", "117649.363", "", 12, [W, W, [16807, 672]]), ("F_7^2(3)", "117649.376", "", 36, [W, R]), ("O^7'(F_7^2(3))", "117649.362", "", 12, [W] * 3 + [[16807, 672]]),
    ("F_7^3", "117649.375", "", 36, [W, Q]), ("F_7^4", "117649.374", "", 36, [W, Q7]), ("F_7^5", "117649.371", "", 36, [W, R, Q])]
SETS = {
    "1_1": {1}, "2_1": {1, 2}, "2_2": {1, 3}, "2_3": {1, 6}, "3_1": {1, 2, 3}, "3_2": {1, 2, 5}, "3_3": {1, 2, 6}, "3_4": {1, 2, 4}, "4_1": {1, 2, 3, 4}, "4_2": {1, 2, 3, 5}, "4_3": {1, 2, 5, 6},
    "5_1": {1, 2, 3, 4, 5}, "6_1": {1, 2, 3, 4, 5, 6}}


def check_sets():
    """That F_7^1(j_i) has the classes of W in SETS. A stored class stands for all those that Aut_F(S) takes it to."""
    stored = {}
    for line in (Path(__file__).parent.parent / "gap-library/systems/117649.jsonl").read_text(encoding="utf-8").splitlines():
        d = json.loads(line)
        if d.get("group") == "117649.807":
            stored[d["id"]] = {e["basis"][0][1] for e in d["essentials"] if len(e["basis"]) == 2}, d["aut_S"]["automorphisms"]
    for name, i, _, out_s, _ in G2_7:
        if "F_7^1" not in name:
            continue
        classes, automorphisms = stored[i]
        turns = {(a[1][1] * pow(a[0][0], -1, 7)) % 7 for a in automorphisms}      # what each does to c
        while True:
            more = classes | {c * t % 7 for c in classes for t in turns}
            if more == classes:
                break
            classes = more
        wanted = [SETS[x] for x in SETS if f"({x})" in name]
        if not any({k * c % 7 for c in x} == classes for x in wanted for k in range(1, 7)):
            raise ValueError(f"{i} is not {name}: it has the classes {sorted(classes)}")


PEARLS_3 = [
    ("(i)(a), r = 6", "729.12", "", (2, [[9, 24]])), ("(ii)(c), r = 6", "729.13", "", (2, [[9, 24]] * 2)),
    ("(ii)(a) or (b), r = 6", "729.14", "", (2, [[9, 24]])), ("(ii)(a) or (b), r = 6", "729.15", "", (2, [[9, 24]])),
    ("(i)(a), r = 8", "6561.13", "", (2, [[9, 24]])), ("(ii)(c), r = 8", "6561.14", "", (2, [[9, 24]] * 2)),
    ("(ii)(a) or (b), r = 8", "6561.15", "", (2, [[9, 24]])), ("(ii)(a) or (b), r = 8", "6561.16", "", (2, [[9, 24]]))]

PEARLS = [("F(7^5, 37, 1)", "16807.1", "", (6, [[49, 336]]))] + [(f"F(5^6, {g}, 1)", f"15625.{i}", "", (4, [[25, 120]])) for g, i in ((636, 345), (639, 346), (640, 347), (641, 348), (642, 349))] + [
    (f"on SmallGroup(78125, {g})", f"78125.{i}", "", (4, [[25, 120]])) for g, i in ((1297, 144), (1321, 145), (1360, 146), (1363, 147), (1374, 148), (1384, 149))] + [
    ("on B(5, 8; 0, 1, 0, 0)", f"390625.{i}", "", (4, [[25, 120]] * k)) for i, k in ((1011, 5), (1012, 4), (1013, 3), (1014, 3), (1015, 2), (1016, 2), (1017, 1))]

SOLOMON = [("Sol(3)", "1024.2")]


def oliver(by_id):
    """The exotic simple fusion systems on groups with exactly one abelian subgroup A of index p, by the case of COS17, Theorem 2.8. H and B are
    the essential subgroups other than A that are abelian and not abelian."""
    data = json.loads(ABELIAN.read_text(encoding="utf-8"))
    for i, d in data.items():
        r, p = by_id[i], by_id[i]["p"]
        essentials = [[p * d["centre"], a] for a in d["H"]] + [[p * p * d["centre"], a] for a in d["B"]] + ([[r["order"] // p, d["aut_A"]]] if d["aut_A"] else [])
        if not r["simple"] or sorted(essentials) != sorted([e["order"], e["aut_order"]] for e in r["essentials"]):
            raise ValueError(f"{i} is not the fusion system in {ABELIAN.name}")
        m = r["n"]
        size = d["centre"]
        while size > 1:
            size, m = size // p, m - 1       # |S/Z(S)| = p^m
        if d["H"] and d["B"]:
            case = {0: "i", p - 2: "ii"}[m % (p - 1)]       # the theorems allow no other m
        else:
            case = "iii" if d["H"] else "iv"
        yield i, d | {"case": case if d["aut_A"] else None}


def tables(systems):
    """F(p^n, i, j) for row j of the table for SmallGroup(p^n, i) in PS21."""
    for r in systems:
        for x in r["references"]:
            if x["paper"] == "PS21" and x["about"] == "system" and (x["place"] or "").startswith("Table") and "row " in x["place"]:
                order = f"{r['p']}^{r['n']}, {r['group']['small_group_id'][1]}"
                yield " or ".join(f"F({order}, {j})" for j in x["place"].split("row ")[1].split(" or ")), r["id"], ""


FAMILIES = [
    ("ruiz-viruel", "Ruiz–Viruel fusion systems", "Ruiz-Viruel", ["RV04", "KLLS25"],
     "The three exotic fusion systems on the group of order 7^3 and exponent 7. They were among the first ones found at an odd prime. The names RV1, RV2 and RV3 are from later papers."),
    ("diaz-ruiz-viruel", "Díaz–Ruiz–Viruel fusion systems", "Diaz-Ruiz-Viruel", ["DRV07", "GP25"],
     "Exotic fusion systems on 3-groups of maximal class and rank 2. F(3^r, i) is on a group of order 3^r, and F(3^r, i).2 is an extension of it by an automorphism of order 2."),
    ("parker-semeraro-3", "Parker–Semeraro fusion systems on 3-groups of maximal class", "Parker-Semeraro", ["PS19"],
     "Exotic fusion systems on 3-groups of maximal class that Díaz, Ruiz and Viruel missed. The paper gives them no names, so these are the cases in its Theorem 1.1. S has order 3^r. Cases (a) and (b) of (ii) have the same orders, so we don’t say which entry is which."),
    ("clelland-parker", "Clelland–Parker fusion systems", "Clelland-Parker", ["CP10", "HLL22", "GPSvB25"],
     "F(r, n, q, R) and F(r, n, q, Q) are on the semidirect product of V with a Sylow p-subgroup of SL2(q), where V is the space of homogeneous polynomials of degree n in two variables over the field with q elements. So |S| = q^(n+2). V is essential, and so is R, of order q^2, or Q, of order q^3. F(r, n, q, R) is a subsystem of index r in F(1, n, q, R), where r divides n + 2 and q − 1, and for Q, r divides n and q − 1. We read the definition in the paper by Henke, Libman and Lynd. That paper also says, in Section 5.3, that F(r, 2, 5, R) is not exotic, and cites Clelland and Parker for it. Here 625.9, 625.16 and 625.25 are exotic, as in Table 4 of Parker and Semeraro’s paper. We have not read the original proof, so we can’t say where the difference comes from."),
    ("polynomial", "Polynomial fusion systems", "polynomial", ["GPSvB25"],
     "Fusion systems on the same groups S as the Clelland–Parker ones, for q larger than p. F(2, q, R) also has the field automorphisms, so it is larger than F(1, 2, q, R). In F(2, q, R)_P, V is no longer essential. The others are subsystems of these of index prime to p. Several can have the same index."),
    ("henke-shpectorov", "Henke–Shpectorov fusion systems", "Henke-Shpectorov", ["GPSvB25", "PS21"],
     "Two exotic fusion systems on a Sylow 3-subgroup of PSp4(9), where the automorphism group of the abelian subgroup of order 3^6 involves PSL3(4). Henke and Shpectorov’s paper is not published, and we have only seen it cited."),
    ("parker-stroth", "Parker–Stroth fusion systems", "Parker-Stroth", ["PSt15", "HLL22"],
     "One exotic fusion system on a group of order p^(p−1) for each prime p at least 5. A remark at the end of the paper gives a second one on the same group, with one class of essential subgroups."),
    ("parker-semeraro-g2", "Parker–Semeraro fusion systems on a Sylow 7-subgroup of G2(7)", "Parker-Semeraro G2(7)", ["PS18"],
     "The exotic fusion systems in Table 5.1 of the paper, which are all for the prime 7, and their subsystems of index prime to 7. F_7^6 is the fusion system of the Monster, 117649.370."),
    ("grazian", "Fusion systems with pearls", "Grazian Grazian-Parker pearls", ["Gra18", "GP25", "PS21", "PS26"],
     "A pearl is an essential subgroup that is elementary abelian of order p^2, or extraspecial of order p^3 and exponent p. Grazian and Parker study fusion systems that have one. These are the exotic ones in the catalogue for p at least 5, where S has maximal class and no abelian subgroup of index p, and is not a Sylow subgroup of G2(p). Many fusion systems in the other families have pearls too."),
    ("solomon", "Benson–Solomon fusion systems", "Benson-Solomon Solomon Sol(q)", ["LO02", "BGLvB26"],
     "Sol(q), the only known family of simple exotic fusion systems at the prime 2. The smallest is on a Sylow 2-subgroup of Spin7(3), which is also one of Co3."),
    ("oliver", "Fusion systems on groups with an abelian subgroup of index p", "Oliver Craven-Oliver-Semeraro Oliver-Ruiz abelian subgroup of index p", ["Oli14", "COS17", "OR20"],
     "The papers don’t name these. They describe a fusion system by the abelian subgroup A, its automorphism group, and the other essential subgroups. Those are H, which are abelian, and B, which are not. The case is the one in Theorem 2.8 of the second paper, or Theorem 4.5 of the third. The first paper covers those where A is not essential. The list has the simple exotic ones in the catalogue where S has exactly one abelian subgroup of index p."),
    ("tables", "Fusion systems in Parker and Semeraro’s tables", "Parker-Semeraro tables", ["PS21"],
     "F(p^n, i, j) is row j of the table for SmallGroup(p^n, i). This includes the fusion systems of finite groups."),
]


def families(systems):
    """systems are all the entries."""
    by_id = {r["id"]: r for r in systems}
    check_sets()
    abelian = dict(oliver(by_id))
    plain = lambda rows: [(name, i, "", None) for name, i in rows]
    members = {
        "ruiz-viruel": plain(RUIZ_VIRUEL), "diaz-ruiz-viruel": list(diaz_ruiz_viruel()), "parker-semeraro-3": PEARLS_3, "clelland-parker": list(clelland_parker()),
        "polynomial": sorted(polynomial(by_id), key=lambda x: (by_id[x[1]]["order"], len(by_id[x[1]]["essentials"]) == 1, -by_id[x[1]]["out_S"]["order"])),
        "henke-shpectorov": HENKE_SHPECTOROV, "parker-stroth": PARKER_STROTH, "parker-semeraro-g2": [(a, i, note, (out, e)) for a, i, note, out, e in G2_7], "grazian": PEARLS, "solomon": plain(SOLOMON),
        "oliver": [(f"case ({d['case']})" if d["case"] else "A not essential", i, "", None) for i, d in abelian.items()], "tables": [(*x, None) for x in tables(systems)]}
    out = []
    for key, title, words, papers, about in FAMILIES:
        rows = []
        for name, i, note, expected in members[key]:
            r = by_id[i]
            found = r["out_S"]["order"], sorted([e["order"], e["out_order"]] for e in r["essentials"])
            if expected and found != (expected[0], sorted(expected[1])):
                raise ValueError(f"{i} is not {name}: it has the orders {found}, not {expected}")
            if key != "tables" and "exotic" not in r["realisation"]:
                raise ValueError(f"{i} is not exotic, so it is not {name}")
            rows.append({"name": name, "id": i} | ({"note": note} if note else {}) | ({k: abelian[i][k] for k in ("rank", "exponent", "aut_A")} | {"H": len(abelian[i]["H"]), "B": len(abelian[i]["B"])} if key == "oliver" else {}))
        if len({x["id"] for x in rows}) != len(rows):
            raise ValueError(f"{title} has an entry twice")
        out.append({"key": key, "title": title, "search": words, "papers": papers, "about": about, "members": rows})
    named = {(x["name"], r["id"]) for r in systems for x in r["references"] if x["paper"] == "DRV07" and x.get("name")}
    if not named <= {(x["name"], x["id"]) for f in out if f["key"] == "diaz-ruiz-viruel" for x in f["members"]}:
        raise ValueError("The names from DRV07 in paper_tables.json are not those in families.py")
    return out
