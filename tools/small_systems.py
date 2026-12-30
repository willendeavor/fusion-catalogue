# The saturated fusion systems with essential subgroups that the MAGMA library does not have, for the orders in small_orders.txt.
# Imported by tools/build_catalogue.py, which keeps them apart from the original records.
#
# None of them is almost reduced. Most of the groups S are nonabelian with |S:Z(S)| = p^2 and |S| >= p^4.
# Until December 2025 the MAGMA package skipped these groups, even in a search for every saturated fusion system. That is right only
# for almost reduced ones.
#
# The other groups are SmallGroup(128, n) with n >= 1009 and SmallGroup(729, n) with n >= 479. The original search went through those only
# for almost reduced fusion systems. For order 5^6 it stopped at SmallGroup(15625, 65), and for order 7^5 at SmallGroup(16807, 43), and never
# came to the groups after those. For some of the later groups of order 5^6, the original database still has the almost reduced ones.
# If only some of the missing ones of an order were added, the order has to be in PARTIAL.
#
# tools/small_systems.jsonl has a line for each, written by FactsLine in gap-library/complete.g: names of the groups, |Z(S)|,
# |S'|, |O_p(F)|, |foc(F)|, the direct factors, and the reduction. That is the ID of red(F), found by an isomorphism, or
# "constrained" if red(F) is trivial. Those come from finite groups by the model theorem. If red(F) is the fusion system of a
# finite group, then so is F, by Corollary D of BMOR21. If red(F) is in EXOTIC, F is exotic: the fusion system
# E = C_F(Q)/Z(Q), with Q = O_p(F), has an entry that says that it is exotic, and this is checked below. If F were the
# fusion system of G, then E would be that of C_G(Q)/Z(Q), by Lemma 1.6 of BMOR21. "central" in
# small_systems.jsonl is the ID of E, found by an isomorphism. For the direct products of order 5^6 it is that of the factor with
# essential subgroups, which gives the same: the other factors are constrained, so they have a trivial E.

import json
import math
import re
from pathlib import Path

from paper_systems import found_systems

FACTS = Path(__file__).with_name("small_systems.jsonl")
ORDERS = Path(__file__).with_name("small_orders.txt")
# Orders for which only some of the missing fusion systems were added
PARTIAL = ()
# Some direct products in the original database are on a group without its number. This is He5 x He5, by the factors of the entries
WITHOUT_NUMBER = {"He5^2": (15625, 240)}
# The first group of an order that the original search went through only for almost reduced fusion systems
ALMOST_REDUCED_FROM = {128: 1009, 729: 479}
# The groups on which the original search for all fusion systems did not finish
NOT_FINISHED = ((729, 479), (15625, 65), (16807, 43))
# The first group of an order that the original search did not come to
NOT_REACHED_FROM = {15625: 66, 16807: 44}
# The groups on which the fusion systems were found by theory and not by a search
COUNTED_BY_THEORY = ((128, 1009), (128, 1578), (128, 2163), (128, 2320), (15625, 38), (16807, 77))
# The fusion systems red(F) that occur, with a finite group. All of them are simple but 64.22
FINITE = {"8.1": "PSL(2,7)", "16.1": "PSL(2,17)", "16.3": "PSL(3,3)", "32.1": "PSL(3,5)", "32.4": "PSL(2,31)", "32.6": "PSL(3,7)",
          "64.6": "M12", "64.7": "G(2,3)", "64.14": "A8", "64.15": "C(2,3)", "64.22": "PSL(2,7)^2", "64.30": "PSL(3,4)", "27.1": "PSL(3,3)", "27.2": "2F(4,2)'",
          "81.1": "A9", "81.3": "C(2,3)", "81.20": "2A(2,8)", "81.23": "3D(4,4)",
          "125.1": "PSL(3,5)", "125.3": "Th", "625.1": "2A(4,4)", "625.21": "C(2,5)", "625.22": "Co1", "3125.20": "E(8,2)",
          "343.1": "PSL(3,7)", "343.2": "He", "343.3": "O'N", "343.6": "Fi24'", "2401.3": "C(2,7)"}
# Exotic reduced fusion systems that occur as red(F)
EXOTIC = {"81.2", "81.16", "81.21", "81.22", "343.8", "343.10", "625.2", "625.3", "625.4", "625.5", "625.6", "625.7", "625.8", "625.9", "625.10",
          "625.27", "2401.1", "2401.4", "3125.1", "3125.2", "3125.3", "3125.4", "3125.5", "3125.6", "3125.7", "3125.8", "3125.9", "3125.10",
          "3125.11", "3125.13", "3125.15", "3125.16", "3125.18", "3125.19", "3125.22", "3125.23", "3125.24", "3125.25", "3125.26", "3125.27",
          "3125.28", "3125.29", "3125.30", "3125.31", "3125.32", "3125.33", "3125.34", "3125.35", "3125.37", "3125.38", "3125.40", "3125.41",
          "3125.42", "3125.43", "3125.45", "3125.46", "3125.48", "3125.49", "3125.50", "3125.51", "3125.54", "3125.55", "3125.57"}


def original_search(order, number, skipped, known=False):
    """What the original search did with SmallGroup(order, number), if it is one of the groups in this file. known: the original database has
    some fusion systems on it."""
    if (order, number) in NOT_FINISHED:
        return "not finished"
    if number >= NOT_REACHED_FROM.get(order, math.inf):
        return "only some" if known else "not reached"
    return "skipped" if skipped else "almost reduced only" if number >= ALMOST_REDUCED_FROM.get(order, math.inf) else None


def group_name(name):
    """A name from GAP's StructureDescription in the style of the MAGMA library: C2 x C2 is C2^2, and D8 of order 8 is D4.
    GAP can give two names, as in C2 . S4 = SL(2,3) . C2, and then this is the first. It can also end a name in " : 1", for a
    product with the trivial group."""
    name = name.removesuffix(" : 1")
    while " = " in name:
        start = at = name.index(" = ")
        depth = 0
        while at < len(name) and depth >= 0:
            depth += {"(": 1, ")": -1}.get(name[at], 0)
            at += 1
        name = name[:start] + name[at - (depth < 0):]
    name = re.sub(r"\bQD(\d+)", r"SD\1", re.sub(r"\bD(\d+)", lambda m: f"D{int(m[1]) // 2}", name))
    name = re.sub(r"\((C[357]) x \1\) : \1(?!\d)", lambda m: f"He{m[1][1:]}", name)
    name = re.sub(r"\((He\d)\)", r"\1", name)
    name = re.sub(r"\bC\d+(?: x C\d+\b)+", lambda m: " x ".join(sorted(m[0].split(" x "), key=lambda c: int(c[1:]))), name)
    name = re.sub(r"\b(C\d+)((?: x \1\b)+)", lambda m: f"{m[1]}^{1 + m[2].count('x')}", name)
    name = re.sub(r"\((C\d+\^\d+)\)", r"\1", name)
    return name.replace(" x ", "*").replace(" : ", ":").replace(" . ", ".")


def outside_brackets(name):
    """The name of a group without everything that is in brackets."""
    while "(" in name:
        name = re.sub(r"\([^()]*\)", "", name)
    return name


def small_orders(records):
    """For each order, its groups as [number, name, with essential subgroups, without, or None if not counted]."""
    names = {tuple(r["group"]["small_group_id"]): r["group"]["name"] for r in reversed(records) if r["group"]["small_group_id"]}
    orders = {}
    for line in ORDERS.read_text(encoding="utf-8").splitlines():
        if not line.startswith("#"):
            order, i, some, none, name = line.split(" ", 4)
            key = int(order), int(i)
            orders.setdefault(key[0], []).append([key[1], names.get(key) or group_name(name), int(some), None if none == "?" else int(none)])
    for order, groups in orders.items():
        if [g[0] for g in groups] != list(range(1, len(groups) + 1)):
            raise ValueError(f"small_orders.txt does not have every group of order {order}")
    return [{"order": order, "groups": groups} for order, groups in orders.items()]


def factor(f):
    """A direct factor in the form of splittings.py: an entry, or S and Out_F(S) if it has no essential subgroups."""
    if isinstance(f, str):
        return {"system": f}
    return {"system": None, "group": group_name(f[0]), "small_group_id": f[1:3], "out": group_name(f[3]), "out_order": f[4]}


def small_systems(records, orders, others=()):
    """The entries. others: those that are not in the original database, but at these orders too."""
    by_id = {r["id"]: r for r in records}
    added = {i: d for i, d in found_systems().items() if d["found_by"] == "complete.g"}
    facts = {f["id"]: f for f in map(json.loads, FACTS.read_text(encoding="utf-8").splitlines())}
    if added.keys() != facts.keys():
        raise ValueError("small_systems.jsonl does not have the fusion systems from complete.g in found.jsonl")
    for i, name in FINITE.items():
        if by_id[i]["fusion_group"] != name:
            raise ValueError(f"{i} is not the fusion system of {name}")
    names = {(o["order"], g[0]): g[1] for o in orders for g in o["groups"]}
    names.update({tuple(r["group"]["small_group_id"]): r["group"]["name"] for r in records if r["order"] in PARTIAL and r["group"]["small_group_id"]})
    originals = {tuple(r["group"]["small_group_id"]) for r in records if r["group"]["small_group_id"]}
    systems = []
    for i, d in added.items():
        f, (order, index) = facts[i], map(int, i.split("."))
        p = next(q for q in (2, 3, 5, 7) if order % q == 0)
        essentials = [{"order": size, "name": group_name(name), "aut_order": aut, "out_order": aut // inner} for size, name, aut, inner in f["essentials"]]
        if sorted((e["order"], e["aut_order"]) for e in essentials) != sorted((p ** len(e["basis"]), e["order"]) for e in d["essentials"]) or not essentials:
            raise ValueError(f"{i}: the essential subgroups in small_systems.jsonl and found.jsonl differ")
        inner, number = order // f["centre"], int(d["group"].split(".")[1])      # |Inn(S)|, and S is SmallGroup(order, number)
        search = original_search(order, number, inner == p * p, (order, number) in originals)
        if not search or d["aut_S"]["order"] % inner or f["saturated"] is not True:
            raise ValueError(f"{i} is not one of the fusion systems that this file describes")
        if f["core"] == 1 and f["focal"] == order:
            raise ValueError(f"{i} is almost reduced, and the MAGMA library should have those")
        constrained = f["reduction"] == "constrained"
        exotic = f["reduction"] in EXOTIC
        if not constrained and not exotic and f["reduction"] not in FINITE:
            raise ValueError(f"{i}: it is not known that {f['reduction']} comes from a finite group")
        if exotic and by_id[f["central"]]["realisation"] not in ("exotic", "exotic_by_theorem"):
            raise ValueError(f"{i}: it is not known to be exotic")
        small = [order, number]
        name = names.get(tuple(small)) or group_name(f["group"])
        systems.append({
            "id": i, "index": index, "p": p, "n": round(math.log(order, p)), "order": order,
            "group": {"name": name, "centre_order": f["centre"], "derived_order": f["derived"], "small_group_id": small},
            "almost_reduced": False, "original_search": search, "out_S": {"order": d["aut_S"]["order"] // inner, "aut_order": d["aut_S"]["order"]}, "essentials": essentials,
            "core_order": f["core"], "focal_order": f["focal"], "constrained": constrained, "reduction": None if constrained else f["reduction"], **({"central": f["central"]} if exotic else {}),
            "computed_factors": [factor(x) for x in f["factors"]] if len(f["factors"]) > 1 else None,
            "fusion_group": None, "realisation": "constrained" if constrained else "exotic_by_theorem" if exotic else "realised_by_theorem", "references": []})
    known = {*by_id, *added}
    if any(x["system"] and x["system"] not in known for r in systems for x in r["computed_factors"] or []):
        raise ValueError("a direct factor has no entry")
    systems.sort(key=lambda r: (r["p"], r["n"], r["index"]))
    check_complete([*records, *others], systems, orders)
    return systems


def check_complete(records, systems, orders):
    """The search and the catalogue have the same number of fusion systems with essential subgroups on every group."""
    count = {}
    for r in records + systems:
        if r["essentials"] and not r.get("duplicate_of") and (r["group"]["small_group_id"] or r["group"]["name"] in WITHOUT_NUMBER):
            key = tuple(r["group"]["small_group_id"] or WITHOUT_NUMBER[r["group"]["name"]])
            count[key] = count.get(key, 0) + 1
    for o in orders:
        for i, name, some, _ in o["groups"]:
            if count.get((o["order"], i), 0) != some:
                raise ValueError(f"SmallGroup({o['order']}, {i}) has {count.get((o['order'], i), 0)} fusion systems here, and the search found {some}")
