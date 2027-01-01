# Almost reduced systems of order 3^8, 5^7 and 7^6 that a search in GAP found, and that are neither in the MAGMA
# library, nor in the list of Parker and Semeraro's paper, nor built from products. Imported by tools/build_catalogue.py,
# which keeps them apart from all of these.
#
# The orders are those of the systems in gap-library/found.jsonl. The names of the subgroups were worked out in GAP.
#
# A system has the status "exotic", "named" or "realised" only if a published theorem covers it, and status_source says
# where. That it satisfies the hypotheses was checked in GAP. "probably_exotic" and "probably_realised" were worked out
# here from published theorems, and reason says how. See add_reasons.
#
# Parker and Semeraro's repository (PS26) has complete lists for these orders. published_lists.txt says which entry of them each
# system is, and how that was found.

import collections
from pathlib import Path

import families
from paper_systems import found_systems, signature

# Group: first and last index, name of S, |Z(S)|, |S'|, and the essential subgroups by their order and the power of p in
# |Aut_F(E)|, which together determine the inner automorphisms of E: |E:Z(E)|, name
# S is named by its SmallGroup ID if nothing shorter says what it is.
GROUPS = {
    "6561.u1": (1206, 1224, "C3^6.C3^2", 9, 81, {(81, 9): (1, "C3^4"), (729, 9): (1, "C3^6")}),
    "6561.u7": (1225, 1229, "(C3wrC3)^2", 9, 81, {(729, 9): (1, "C3^6"), (729, 81): (27, "C3^2*C3wrC3"), (2187, 81): (27, "C3^3*C3wrC3"),
                                                 (2187, 729): (243, None)}),
    "6561.704148": (1230, 1234, None, 9, 81, {(81, 9): (1, "C3^4")}),
    "6561.704154": (1235, 1237, None, 9, 81, {(81, 9): (1, "C3^4")}),
    "78125.1287": (139, 143, None, 5, 3125, {(25, 5): (1, "C5^2"), (125, 125): (25, "He5"), (15625, 5): (1, "C5^2*C25^2")}),
    **{f"78125.{i}": (k, k, None, 5, 3125, {(25, 5): (1, "C5^2")}) for k, i in enumerate((1297, 1321, 1360, 1363, 1374, 1384), 144)},
    "78125.23224": (150, 178, "C5*C5wrC5", 25, 625, {(125, 5): (1, "C5^3"), (625, 125): (25, "C5*He5"), (15625, 5): (1, "C5^6")}),
    "117649.302": (247, 256, "UT(3,49)", 49, 49, {(2401, 49): (1, "C7^4")}),
    "117649.773": (257, 261, "UT(4,7)", 7, 343, {(16807, 2401): (343, None), (16807, 16807): (2401, None)}),
    "117649.780": (262, 269, None, 7, 343, {(2401, 49): (1, "C7^4"), (16807, 16807): (2401, None)}),
    "117649.794": (270, 348, "C7^5:C7", 7, 2401, {(49, 7): (1, "C7^2"), (343, 343): (49, "He7"), (16807, 7): (1, "C7^5")}),
    "117649.807": (349, 377, None, 7, 2401, {(49, 7): (1, "C7^2"), (16807, 2401): (343, None), (16807, 16807): (2401, None)}),
}
# A second name that the MAGMA library has for the same group
ALSO = {"6561.u1": "C3^4.C3^4"}
# What S is. Those of order 7^6 were compared in GAP with Sylow subgroups built from the simple groups.
ABOUT = {
    "6561.u1": "a Sylow 3-subgroup of PSp4(9)",
    "6561.u7": "a Sylow 3-subgroup of Alt(18)",
    **{f"78125.{i}": "of maximal class" for i in (1287, 1297, 1321, 1360, 1363, 1374, 1384)},
    "117649.302": "a Sylow 7-subgroup of PSL3(49)", "117649.773": "a Sylow 7-subgroup of PSL4(7)",
    "117649.780": "a Sylow 7-subgroup of PSU4(7)", "117649.794": "of maximal class", "117649.807": "a Sylow 7-subgroup of G2(7)",
}
# Papers on each group: (paper, place, claim)
ABELIAN = [("Oli14", None, None), ("COS17", None, None), ("OR20", None, None)]
MAXIMAL = [("GP25", None, None)]
PAPERS = {
    "6561.u1": [("GPSvB25", "Theorem 1.1", "describes every core-free fusion system on this group")],
    **{f"78125.{i}": MAXIMAL for i in (1297, 1321, 1360, 1363, 1374, 1384)},
    "78125.23224": ABELIAN, "78125.1287": ABELIAN + MAXIMAL, "117649.794": ABELIAN + MAXIMAL,
    "117649.302": [("GPSvB25", "Proposition 7.1", "every core-free fusion system on this group comes from a finite group whose generalised Fitting subgroup is PSL3(49)"),
                   ("Cle07", "Theorem 4.5.1", "the original source of Proposition 7.1 in the paper by Grazian, Parker, Semeraro and van Beek")],
    "117649.780": [("Mon20", None, "every fusion system on a Sylow p-subgroup of SU4(p), for p odd, comes from a finite group")],
    "117649.807": [("PS18", None, "there are 29 core-free fusion systems on this group, and 27 of them are exotic")],
}

# |Out_F(S)| and the orders of E and Out_F(E), sorted: the systems that are named. Each has to match exactly one system.
# For PSL3(49) and PSU4(7), |Out_F(S)| is |Out_L(S)| |G:L| with L simple, and two classes stay two unless G has a graph
# automorphism. The others with |G:L| = 2, 4 or 6 have equal orders, so they are not named.
LISTS = Path(__file__).parent / "published_lists.txt"
E1, E2 = 2401, 16807
L2_49 = 117600      # |SL2(49)|
NAMED = {
    "117649.302": [
        (768, [(E1, L2_49 * 16)] * 2, "PSL(3,49)"), (1536, [(E1, L2_49 * 32)] * 2, "PSL(3,49).C2"), (2304, [(E1, L2_49 * 48)] * 2, "PGL(3,49)"),
        (3072, [(E1, L2_49 * 32)], "PSL(3,49).C2^2"), (4608, [(E1, L2_49 * 96)] * 2, "PGammaL(3,49)"), (9216, [(E1, L2_49 * 96)], "PSL(3,49).D6")],
    "117649.780": [(72, None, "PSU(4,7)"), (576, None, "PSU(4,7).D4")],
    # 7^(1+4) with 3 x 2.S7 and 7^(2+1+2) with GL2(7) are 7-local subgroups of the Monster. G2(7) has GL2(7) twice.
    "117649.807": [(36, [(E2, 2016), (E2, 2016)], "G(2,7)"), (36, [(49, 336), (E2, 2016), (E2, 30240)], "M")],
}
# The second of the two systems of Henke and Shpectorov: O^3'(Aut_F(E)) = 2.PSL3(4) for E = 3^6, as in 6561.1
SHPECTOROV = ("6561.u1", 32, [(81, 2880), (729, 80640)])

# The index of O^p'(F) in F, that is |Out_F(S) : Out_O^p'(F)(S)|, if it is not 1. Computed with PPrimeResidualOfFusionSystem
# of the package FusionConstructions, except on 117649.794, where it is worked out below and only a sample was computed.
INDEX = {
    6561: {1207: 2, 1209: 2, 1210: 2, 1211: 4, 1212: 2, 1214: 4, 1215: 2, 1216: 4, 1217: 4, 1218: 8, 1219: 4, 1220: 8, 1221: 4,
           1222: 8, 1223: 8, 1224: 16, 1228: 2, 1229: 2, 1231: 2, 1232: 2, 1233: 2, 1234: 4, 1236: 2, 1237: 4},
    78125: {140: 2, 143: 4, 154: 2, 155: 2, 158: 2, 159: 2, 160: 2, 161: 2, 164: 2, 165: 2, 166: 4, 167: 4, 168: 4, 169: 4,
            170: 2, 171: 2, 172: 2, 175: 4, 176: 4, 177: 2, 178: 2},
}
# Reduced systems of finite simple groups in Table 2.2 of COS17. There A is the abelian subgroup of index p, and the
# table gives Aut_F(A) and the type of the other essential subgroups. D(6,11) is POmega12+(11).
OF_SIMPLE_GROUPS = {
    "78125.23224": [(8, [(15625, 5040), (625, 240)], "PSL(7,11)", "PSL7(q) for v_5(q - 1) = 1"), (8, [(15625, 23040), (625, 240)], "D(6,11)", "PΩ12+(q) for v_5(q - 1) = 1"),
                    (8, [(15625, 51840), (625, 240)], "E(6,11)", "E6(q) for v_5(q - 1) = 1"), (32, [(15625, 1474560), (125, 960)], "A30", "Alt(30)")],
    "117649.794": [(6, [(16807, 5040)] + [(49, 336)] * 7, "PSL(7,8)", "PSL7(q) for v_7(q - 1) = 1")],
}
# O^5'(F) is that of the classical groups with q = 2 or 3 modulo 5, which is exotic by OR17, Theorem A(c). F itself comes
# from a finite group if and only if it contains the system F0 there, of index at most 2 in that of the group. These two
# do: Aut_F(A) is G(4,2,6), as in POmega24+(2), or C4 wr S6, as in PSL24(2).
CLASSICAL = {171: "PΩ24+(2)", 176: "PSL24(2)"}
# IsIsomorphicFusionSystems found an isomorphism with the system of each of these groups, built as a permutation group in GAP
PROBABLE_GROUP = {1225: "PSL7(4)", 1226: "Alt(18)", 1227: "Ω12+(2)", 1229: "Sp12(2)"}

SIMPLE_OUT = {"117649.302": 768, "117649.773": 108, "117649.780": 72}       # |Out_F(S)| for the simple group


def subgroup_orders(group):
    """The orders of the subgroups K of Out(L), one for each class, for L = PSL3(49), PSL4(7), PSU4(7)."""
    return {"117649.302": [1, 2, 2, 2, 3, 4, 6, 6, 6, 12], "117649.773": [1, 2, 2, 2, 4], "117649.780": [1, 2, 2, 2, 4, 4, 4, 8]}[group]


def power_of(p, n):
    q = 1
    while n % p == 0:
        n, q = n // p, q * p
    return q


def search_systems(records, others):
    """The systems, in the order of their IDs. others has the IDs of the systems in found.jsonl that have another entry."""
    systems = []
    for d in found_systems().values():
        if d["id"] in others:
            continue
        g, (order, index) = d["group"], map(int, d["id"].split("."))
        first, last, name, centre, derived, shapes = GROUPS[g]
        if d["found_by"] != "search" or not first <= index <= last:
            raise ValueError(f"{d['id']} is not one of the fusion systems described in search_systems.py")
        p = {6561: 3, 78125: 5, 117649: 7}[order]
        essentials = []
        for e in d["essentials"]:
            size = p ** len(e["basis"])
            inner, shape = shapes[size, power_of(p, e["order"])]
            essentials.append({"order": size, "name": shape, "out_order": e["order"] // inner, "aut_order": e["order"]})
        if d["aut_S"]["order"] % (order // centre):
            raise ValueError(f"{d['id']}: |Aut_F(S)| is not a multiple of |Inn(S)|")
        small = None if ".u" in g else [order, int(g.split(".")[1])]
        systems.append({
            "id": d["id"], "index": index, "p": p, "n": {3: 8, 5: 7, 7: 6}[p], "order": order,
            "group": {"name": name or f"SmallGroup({order},{small[1]})", "centre_order": centre, "derived_order": derived, "small_group_id": small},
            "library_group": g, "also_named": ALSO.get(g), "about_group": ABOUT.get(g), "almost_reduced": True,
            "out_S": {"order": d["aut_S"]["order"] // (order // centre), "aut_order": d["aut_S"]["order"]}, "essentials": essentials,
            "fusion_group": None, "realisation": "unknown", "extension_order": None, "status_source": None, "reason": None,
            "reduces_to": None, "centraliser": None, "probable_group": None,
            "references": [{"paper": k, "place": place, "about": "group", "claim": claim} for k, place, claim in PAPERS.get(g, [])]})
    systems.sort(key=lambda r: (r["p"], r["n"], r["index"]))
    on = collections.defaultdict(list)
    for r in systems:
        on[r["library_group"]].append(r)
    for g, (first, last, *_) in GROUPS.items():
        if [r["index"] for r in on[g]] != list(range(first, last + 1)):
            raise ValueError(f"the fusion systems on {g} are not {first} to {last}")
    add_statuses(on, {r["id"]: r for r in records})
    add_lists(systems)
    return systems


def add_lists(systems):
    """Where each system is in the lists of PS26, which have to agree about whether it is exotic."""
    lines = (l.split() for l in LISTS.read_text(encoding="utf-8").splitlines() if not l.startswith("#"))
    listed = {ident: rest for ident, *rest in lines}
    if set(listed) != {r["id"] for r in systems}:
        raise ValueError("published_lists.txt does not have the same fusion systems")
    for r in systems:
        number, place, status = listed[r["id"]]
        if (status == "exotic") != ("exotic" in r["realisation"]):
            raise ValueError(f"{r['id']} is {status} in the lists of PS26")
        claim = "listed as exotic" if status == "exotic" else "listed as coming from a finite group"
        r["references"].append({"paper": "PS26", "place": f"SmallGroup({r['order']},{number}), number {place}", "about": "system", "claim": claim})


def only(systems, out_s, essentials, what):
    """The one system with these orders."""
    found = [r for r in systems if r["out_S"]["order"] == out_s and (essentials is None or signature(r)[1] == sorted(map(list, essentials)))]
    if len(found) != 1:
        raise ValueError(f"{len(found)} fusion systems match {what}")
    return found[0]


# C_F(X)/X for a subgroup X of order p in Z(S). If F came from a finite group G, then C_G(X)/X would realise this: see the proof of
# HLL22, Proposition 5.7. centralisers.g computes these with FusionConstructions, and finds an isomorphism to the entry
CENTRALISERS = {"78125.172": "15625.16", "78125.177": "15625.26", "117649.340": "16807.2"}


def add_statuses(on, by_id):
    for g, source in (("117649.302", ["GPSvB25", "Proposition 7.1"]), ("117649.780", ["Mon20", None])):
        for r in on[g]:
            r["realisation"], r["status_source"] = "realised", source
    for r in on["117649.807"]:
        r["realisation"], r["status_source"] = "exotic", ["PS18", None]
    for r in on["117649.773"]:
        r["realisation"] = "probably_realised"
    for g, simple in SIMPLE_OUT.items():
        if sorted(r["out_S"]["order"] for r in on[g]) != sorted(simple * k for k in subgroup_orders(g)):
            raise ValueError(f"the fusion systems on {g} do not fit the extensions of the simple group")
        for r in on[g]:
            r["extension_order"] = r["out_S"]["order"] // simple
    for g, rows in NAMED.items():
        for out_s, essentials, name in rows:
            r = only(on[g], out_s, essentials, name)
            r["fusion_group"], r["realisation"] = name, "named"
    if len(on["117649.807"]) != 29 or sum(r["realisation"] == "exotic" for r in on["117649.807"]) != 27:
        raise ValueError("PS18 has 29 fusion systems, of which 27 are exotic")
    g, out_s, essentials = SHPECTOROV
    r, first = only(on[g], out_s, essentials, "Henke and Shpectorov's fusion system"), by_id["6561.1"]
    # exactly these two have an automiser of 3^6 that is divisible by |PSL3(4)|
    large = [x["id"] for x in on[g] + [first] if any(e["order"] == 729 and e["out_order"] % 20160 == 0 for e in x["essentials"])]
    if sorted(large) != sorted([r["id"], first["id"]]) or first["out_S"]["order"] != 2 * out_s:
        raise ValueError("there should be two fusion systems of Henke and Shpectorov")
    r["realisation"], r["status_source"] = "exotic", ["GPSvB25", "Proposition 7.2"]
    r["references"].insert(0, {"paper": "GPSvB25", "place": "Theorem 1.1(2) and Proposition 7.2", "about": "system",
                               "claim": "one of the two exotic fusion systems found by Henke and Shpectorov. The other is 6561.1"})
    add_reasons(on, by_id)


def residual_index(r):
    """The index of O^p'(F) in F.

    On 117649.794, Out_F(S) is a group of pairs (s, t) in (F_7^*)^2, the actions on S/A and A/[A,S], where A = 7^5. An
    abelian pearl contributes the pairs (s, s), an extraspecial one (s, s^2), and A = 7^5 the pairs (s, s) with s^3 = 1.
    """
    if r["library_group"] != "117649.794":
        return INDEX.get(r["order"], {}).get(r["index"], 1)
    orders = {e["order"] for e in r["essentials"]}
    own = 6 if 343 not in orders else 36 if 49 in orders else 18
    if 343 in orders and not orders & {49, 16807}:
        raise ValueError(f"{r['id']} has a nontrivial core")
    return r["out_S"]["order"] // own


def residuals(r, systems):
    """The systems on the same group that have the orders of O^p'(F). It is one of them."""
    k, out = residual_index(r), r["out_S"]["order"]
    if k == 1:
        return [r]
    essentials = []
    for e in r["essentials"]:
        if r["library_group"] == "117649.794" and e["order"] == 49:       # one class of F can be several of O^p'(F)
            essentials += [[49, 336]] * (k * 336 // e["out_order"])
        else:
            essentials.append([e["order"], e["out_order"] // k])
    found = [x for x in systems if residual_index(x) == 1 and signature(x) == (out // k, sorted(essentials))]
    if not found:
        raise ValueError(f"no fusion system can be O^p'(F) for {r['id']}")
    return found


def add_reasons(on, by_id):
    """The systems that no theorem covers as a group.

    If F is reduced and S has an abelian subgroup A of index p, then Oli14, COS17 and OR20 say whether it is exotic. For
    others let E = O^p'(F), which is simple in all cases here.
    - If E comes from a finite group, then so does F, by BMOR21, Corollary D.
    - If E is exotic and F comes from a finite group G, choose G with O_p'(G) = 1. The system of F*(G) is normal in F, so
      it contains E, and F*(G) is a simple group L with O^p'(F_S(L)) = E. OR17, Theorem A, says that this is not exotic
      unless p >= 5 and L is a classical group with q not 0 or +-1 modulo p. Then A has rank at least p, which excludes
      117649.794 and 78125.1287, and on 78125.23224 leaves the E of the systems in CLASSICAL.
    """
    def settle(r, status, source=None, claim=None, reason=None):
        if r["realisation"] != "unknown":
            raise ValueError(f"{r['id']} already has a status")
        r["realisation"], r["status_source"], r["reason"] = status, source, reason
        if source and not any(x["paper"] == source[0] and x["about"] == "system" for x in r["references"]):
            r["references"].insert(0, {"paper": source[0], "place": source[1], "about": "system", "claim": claim})

    # GP25, Example 1.2, has these six groups, and says that each has one system with abelian pearls
    for i in (1297, 1321, 1360, 1363, 1374, 1384):
        r, = on[f"78125.{i}"]
        settle(r, "exotic", ["GP25", "Example 1.2"], "the only fusion system with abelian pearls on this group, simple and exotic")

    for g, rows in OF_SIMPLE_GROUPS.items():
        for out_s, essentials, name, family in rows:
            r = only(on[g], out_s, essentials, name)
            if residual_index(r) != 1:
                raise ValueError(f"{r['id']} should be reduced")
            settle(r, "named", ["COS17", "Theorem 2.8 and Table 2.2"], f"the fusion system of {family}")
            r["fusion_group"] = name
    for g, A in (("78125.1287", 15625), ("78125.23224", 15625), ("117649.794", 16807)):
        for r in on[g]:
            if r["realisation"] != "unknown" or residual_index(r) != 1:
                continue
            if all(e["order"] != A for e in r["essentials"]):
                settle(r, "exotic", ["Oli14", "Theorem 2.8"], "exotic, because it is simple, its abelian subgroup of index p is not essential, and p > 3")
            elif g == "78125.1287":
                settle(r, "exotic", ["OR20", "Theorem 4.5"], "exotic, because it is reduced, its abelian subgroup of index p is essential, and it is not in Table 4.2")
            else:
                settle(r, "exotic", ["COS17", "Theorem 2.8"], "exotic, because it is reduced, its abelian subgroup of index p is essential, and it is not in Table 2.2")

    # The two families on S_2(9), the Sylow 3-subgroup of PSp4(9), with essential subgroups R = 3^4 and with or without V = 3^6
    u1 = [r for r in on["6561.u1"] if r["realisation"] == "unknown"]
    settle(only(u1, 128, [(81, 11520), (729, 11520)], "F(2,9,R)"), "exotic", ["GPSvB25", "Section 4, after Proposition 4.2"], "F(2,9,R), which is exotic")
    settle(only(u1, 8, [(81, 720)], "O^3'(F(2,9,R)_P)"), "exotic", ["GPSvB25", "Proposition 4.5"], "O^3'(F(2,9,R)_P), which is simple and exotic")

    # Clelland and Parker's fusion systems. families.py checks the orders. HLL22 says that F(r, n, q, R) is exotic if and only if n > 2,
    # or n = 2 and q is not 3 or 5, and F(r, n, q, Q) if and only if n > 2. CP10 has the proofs, but we have not read it.
    own = {r["id"]: r for systems in on.values() for r in systems if r["realisation"] == "unknown"}
    settled = [(own[i], name) for name, i, *_ in families.clelland_parker() if i in own]
    if len(settled) != 7 or any(int(n) < 3 and q in ("3", "5") for _, name in settled for n, q in [name.split(", ")[1:3]]):
        raise ValueError("HLL22 should settle seven of Clelland and Parker's fusion systems here")
    for r, name in settled:
        below = residuals(r, on[r["library_group"]])
        if below != [r]:
            r["reduces_to"] = [x["id"] for x in below]
        settle(r, "exotic", ["HLL22", "Section 5.3"], f"{name}, which it says is exotic, citing Clelland and Parker")
        r["references"].insert(1, {"paper": "CP10", "place": None, "about": "system", "claim": f"constructs {name}, according to Henke, Libman and Lynd"})

    for r in (r for systems in on.values() for r in systems):
        if r["realisation"] != "unknown":
            continue
        g, i = r["library_group"], r["index"]
        below = residuals(r, on[g])
        if below != [r]:
            r["reduces_to"] = [x["id"] for x in below]
        if i in PROBABLE_GROUP and r["order"] == 6561:
            settle(r, "probably_realised", reason="isomorphism")
            r["probable_group"] = PROBABLE_GROUP[i]
        elif i in CLASSICAL and r["order"] == 78125:
            settle(r, "probably_realised", reason="classical")
            r["probable_group"] = CLASSICAL[i]
        elif g == "6561.u7":
            settle(r, "probably_realised", reason="residual")
        elif g in ("6561.704148", "6561.704154") or (g == "6561.u1" and len(r["essentials"]) == 1):
            settle(r, "probably_exotic", reason="strongly_closed")
        elif g == "6561.u1":
            settle(r, "probably_exotic", reason="polynomial")
        else:
            status = {x["realisation"] for x in below}
            if status not in ({"exotic"}, {"named"}):
                raise ValueError(f"the fusion systems that {r['id']} reduces to have the statuses {status}")
            if r["id"] in CENTRALISERS:
                smaller = CENTRALISERS[r["id"]]
                if status != {"exotic"} or by_id[smaller]["realisation"] != "exotic":
                    raise ValueError(f"{r['id']} should be exotic because {smaller} is")
                r["centraliser"] = smaller
                settle(r, "exotic_by_theorem", reason="centraliser")
                r["references"].insert(0, {"paper": "HLL22", "place": "Proof of Proposition 5.7", "about": "theorem",
                                           "claim": f"if this fusion system came from a finite group, then so would {smaller}, which is exotic"})
                continue
            settle(r, "probably_exotic" if status == {"exotic"} else "probably_realised", reason="residual")
    if any(r["realisation"] == "unknown" for systems in on.values() for r in systems):
        raise ValueError("some fusion systems have no status")


def summary(systems):
    return dict(collections.Counter(r["order"] for r in systems))
