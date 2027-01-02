# Links the catalogue to the literature: which systems and groups S are described in which papers.
# Imported by tools/build_catalogue.py.
#
# paper_tables.json holds Tables 1 to 29 of Parker and Semeraro's paper (PS21 below), except those for groups
# that are not in the library (Tables 20, 22 and 23, see paper_systems.py), with each group replaced by its order:
#   row         row of the table, or the possible rows if the orders here cannot separate them
#   id          the matching system, or null if the library does not have it
#   out_s       |Out_F(S)|
#   essentials  [|E|, |Out_F(E)|] for each class of essential subgroups E
#   example     a finite group realising the system, in MAGMA's notation
#   exotic      true if the paper gives no example, which there means that the system is exotic
#   drv         "3^4,3" for the system that DRV07 calls F(3^4, 3), and "3^4,3.2" for its extension by 2
#   misprint    [what, printed, used] where the order printed cannot be right (see MISPRINTS)
#
# Every match is checked again when the catalogue is built. Rows with equal orders were separated by the
# action on the abelian subgroup A, and groups with no SmallGroup ID by their structure: history/check_paper.py
# repeats that.

import json
from pathlib import Path

import corrections
import literature

TABLES = Path(__file__).parent / "paper_tables.json"
LIBRARY = Path(__file__).resolve().parent.parent / "gap-library" / "systems"
REDUCTIONS = Path(__file__).parent / "reductions.txt"

PAPERS = {
    "PS21": ("C. Parker, J. Semeraro", "Algorithms for fusion systems with applications to p-groups of small order", "Math. Comp. 90 (2021), 2415–2461", "10.1090/mcom/3634", "2003.01600"),
    "PS26": ("C. Parker, J. Semeraro", "Saturated fusion systems on p-groups of small order", "GitHub repository (2026)", "https://github.com/semeraro3733-glitch/FusionSystems", None),
    "BFM19": ("E. Baccanelli, C. Franchi, M. Mainardis", "Fusion systems on a Sylow 3-subgroup of the McLaughlin group", "J. Group Theory 22 (2019), 689–711", "10.1515/jgth-2019-2045", None),
    "Cle07": ("M. R. Clelland", "Saturated fusion systems and finite groups", "PhD thesis, University of Birmingham, 2007", "https://etheses.bham.ac.uk/id/eprint/70/", None),
    "COS17": ("D. A. Craven, B. Oliver, J. Semeraro", "Reduced fusion systems over p-groups with abelian subgroup of index p: II", "Adv. Math. 322 (2017), 201–268", "10.1016/j.aim.2017.10.001", "1606.05133"),
    "CP10": ("M. Clelland, C. Parker", "Two families of exotic fusion systems", "J. Algebra 323 (2010), 287–304", "10.1016/j.jalgebra.2009.07.023", None),
    "DRV07": ("A. Díaz, A. Ruiz, A. Viruel", "All p-local finite groups of rank two for odd prime p", "Trans. Amer. Math. Soc. 359 (2007), 1725–1764", "10.1090/s0002-9947-06-04367-4", None),
    "Gra18": ("V. Grazian", "Fusion systems containing pearls", "J. Algebra 510 (2018), 98–140", "10.1016/j.jalgebra.2018.05.029", "1710.07088"),
    "Gra19": ("V. Grazian", "Fusion systems on p-groups of sectional rank 3", "J. Algebra 537 (2019), 39–78", "10.1016/j.jalgebra.2019.06.036", "1804.00883"),
    "KLLS19": ("R. Kessar, M. Linckelmann, J. Lynd, J. Semeraro", "Weight conjectures for fusion systems", "Adv. Math. 357 (2019), 106825", "10.1016/j.aim.2019.106825", "1810.01453"),
    "Mon18": ("R. Moragues Moncho", "Fusion systems on p-groups with an extraspecial subgroup of index p", "PhD thesis, University of Birmingham, 2019", "https://etheses.bham.ac.uk/id/eprint/8790/", None),
    "Oli14": ("B. Oliver", "Simple fusion systems over p-groups with abelian subgroup of index p: I", "J. Algebra 398 (2014), 527–541", "10.1016/j.jalgebra.2013.09.012", None),
    "OR20": ("B. Oliver, A. Ruiz", "Reduced fusion systems over p-groups with abelian subgroup of index p: III", "Proc. Roy. Soc. Edinburgh Sect. A 150 (2020), 1187–1239", "10.1017/prm.2018.107", "1708.08710"),
    "PS18": ("C. Parker, J. Semeraro", "Fusion systems over a Sylow p-subgroup of G2(p)", "Math. Z. 289 (2018), 629–662", "10.1007/s00209-017-1969-x", "1608.08399"),
    "PS19": ("C. Parker, J. Semeraro", "Fusion systems on maximal class 3-groups of rank two revisited", "Proc. Amer. Math. Soc. 147 (2019), 3773–3786", "10.1090/proc/14552", "1809.01957"),
    "RV04": ("A. Ruiz, A. Viruel", "The classification of p-local finite groups over the extraspecial group of order p³ and exponent p", "Math. Z. 248 (2004), 45–65", "10.1007/s00209-004-0652-1", None),
}
PAPERS |= literature.PAPERS

# The library has no system on nine of these groups: see paper_systems.py.
# (|S|, i) for S = SmallGroup(|S|, i): the section of PS21 on S, and the papers it cites for S, with the place if given
GROUPS = {
    (81, 7): ("A.3.1", ["CP10", "Oli14", "COS17"]),
    (81, 8): ("A.3.2", [("DRV07", "Theorem 5.10, Table 3"), "Oli14", "COS17"]),
    (81, 9): ("A.3.3", [("DRV07", "Theorem 5.10, Table 2"), "Oli14", "COS17"]),
    (625, 7): ("A.3.4", ["CP10", "Oli14", "COS17"]),
    (2401, 7): ("A.3.5", ["CP10", "Oli14", "COS17"]),
    (243, 26): ("A.4.1", [("DRV07", "Theorem 5.10, Table 6"), "CP10", "Oli14", "COS17"]),
    (243, 51): ("A.4.2", ["COS17"]),
    (3125, 30): ("A.4.3", ["CP10", "Oli14", "COS17"]),
    (16807, 32): ("A.4.4", ["CP10", "Oli14", "COS17"]),
    (16807, 37): ("A.4.5", ["Gra18", ("Gra19", "Theorem C")]),
    (729, 95): ("A.5.1", [("DRV07", "Theorem 5.10, Table 4"), "Oli14"]),
    (729, 97): ("A.5.2", [("DRV07", "Theorem 5.10, Table 5"), "Oli14"]),
    (729, 98): ("A.5.3", [("DRV07", "Theorem 5.10, Table 5"), "Oli14"]),
    (729, 99): ("A.5.4", [("PS19", "Theorem 1.1(i)")]),
    (729, 100): ("A.5.5", [("PS19", "Theorem 1.1(ii)")]),
    (729, 149): ("A.5.6", [("PS18", "Theorem 7.2")]),
    (729, 307): ("A.5.7", []),
    (729, 321): ("A.5.8", ["BFM19"]),
    (729, 453): ("A.5.9", []),
    (729, 469): ("A.5.10", [("Cle07", "Theorem 4.5.1")]),
    (729, 479): ("A.5.11", ["COS17"]),
    (15625, 240): ("A.5.12", []),
    (15625, 276): ("A.5.13", [("Cle07", "Theorem 4.5.1")]),
    (15625, 609): ("A.5.14", []),
    (15625, 616): ("A.5.15", ["Mon18"]),
    (15625, 630): ("A.5.16", ["OR20"]),
    (15625, 632): ("A.5.18", ["OR20"]),
    (15625, 633): ("A.5.19", ["OR20"]),
    (15625, 634): ("A.5.20", ["OR20"]),
    (15625, 636): ("A.5.21", ["Gra18"]),
    (15625, 639): ("A.5.22", ["Gra18"]),
    (15625, 640): ("A.5.23", ["Gra18"]),
    (15625, 641): ("A.5.24", ["Gra18"]),
    (15625, 642): ("A.5.25", ["Gra18"]),
    (15625, 631): ("A.5.17", ["Oli14", "COS17"]),
    (15625, 643): ("A.5.26", [("PS18", "Theorem 5.1")]),
    (2187, 366): ("A.6.1", ["COS17"]),
    (2187, 386): ("A.6.2", [("DRV07", "Theorem 5.10, Table 6"), "Oli14"]),
    (2187, 2007): ("A.6.3", []),
    (2187, 8705): ("A.6.4", []),
    (2187, 8707): ("A.6.5", []),
    (2187, 8709): ("A.6.6", []),
    (2187, 8713): ("A.6.7", []),
    (2187, 9035): ("A.6.8", []),
}
EXTRASPECIAL = {(27, 3), (125, 3), (343, 3)}     # RV04 for all three; PS21 describes them in section A.2

# The library gives no SmallGroup ID for these orders. The almost reduced systems on each group of the paper's list:
IDENTIFIED = {
    (2187, 366): [1, 2], (2187, 386): range(3, 10), (2187, 2007): range(10, 13), (2187, 8705): range(13, 43),
    (2187, 8707): range(43, 53), (2187, 8709): range(53, 87), (2187, 8713): [87], (2187, 9035): [88],
    (15625, 240): [38, 39, 40, 44, 45, 49], (15625, 276): [61, 305, 306, 307], (15625, 609): [59, *range(294, 301)],
    (15625, 616): [60, *range(301, 305)], (15625, 631): range(6, 38), (15625, 643): range(1, 6),
    (16807, 32): range(2, 12), (16807, 37): [1],
}

# Order p^3: (|Out_F(S)|, |Out_F(E)| for each class of essential subgroups E), and a finite group, or None if exotic.
# The list is in RV04, Tables 1.1 and 1.2, and was read here from KLLS19, Table 1.
RUIZ_VIRUEL = {
    27: [(4, [48, 48], "PSL(3,3)"), (8, [48, 48], "2F(4,2)'"), (8, [48], "PSL(3,3).C2"), (16, [48], "J4")],
    125: [(16, [480, 480], "PSL(3,5)"), (32, [480], "PSL(3,5).C2"), (96, [480], "Th")],
    343: [(12, [672, 672], "PSL(3,7)"), (24, [672], "PSL(3,7).C2"), (36, [2016, 2016], "PSL(3,7).C3"),
          (72, [2016], "PSL(3,7).S3"), (18, [336], "He"), (36, [672], "He.C2"), (36, [672, 672], "Fi24'"),
          (72, [672], "Fi24"), (24, [672, 672], "O'N"), (48, [672], "O'N.C2"),
          (72, [672, 2016], None), (48, [672, 672], None), (96, [672], None)],
}

# Systems (O^p'(F1) x O^p'(F2)):2 on S1 x S2 with S1 = SmallGroup(27, 3), which are not products. F2 is found from
# the orders of the essential subgroups S1 x E: (|E|, |Out_F2(E)|) -> F2. PS21, A.6.4 to A.6.6.
DIAGONAL = {
    (2187, 8705): {((27, 48), (27, 48)): "81.4", ((9, 48), (27, 48)): "81.5", ((9, 48),): "81.6"},
    (2187, 8707): {((9, 48),): "81.17"},
    (2187, 8709): {((9, 24), (9, 48)): "81.24", ((9, 24),): "81.25", ((9, 48),): "81.26"},
}

ARXIV = "arXiv:2003.01600"


def signature(r):
    return r["out_S"]["order"], sorted([e["order"], e["out_order"]] for e in r["essentials"])


def describe(r, group, exotic, source):
    """Record that source gives this finite group for r, or says that r is exotic."""
    if exotic and (r["fusion_group"] or r["constrained"]):
        raise ValueError(f"{r['id']} comes from a finite group but {source} says that it is exotic")
    if exotic:
        r["exotic_source"] = source
    elif not r["fusion_group"]:
        r["fusion_group"], r["fusion_group_source"] = group, source
    elif group != r["fusion_group"]:
        r["other_group"] = group


def identify_groups(records, by_id):
    """The SmallGroup IDs that come from the paper."""
    for (order, i), indices in IDENTIFIED.items():
        for k in indices:
            r = by_id[f"{order}.{k}"]
            if r["group"]["small_group_id"] or not r["almost_reduced"]:
                raise ValueError(f"{r['id']} should be an almost reduced fusion system on a group with no ID")
            r["group"]["small_group_id"], r["small_group_source"] = [order, i], "paper"
    for r in records:
        if r["almost_reduced"] and r["order"] in (2187, 15625, 16807) and not r["group"]["small_group_id"]:
            raise ValueError(f"{r['id']} is on a group that is not in the paper's list")


def add_library_groups(by_id):
    """The SmallGroup IDs that were worked out for the GAP version of the library. history/build_library.py wrote each fusion
    system on the generators of that SmallGroup, with an isomorphism that it checked. Direct products are covered by other_products.add_numbers."""
    for order in (2187, 15625, 16807):
        for line in (LIBRARY / f"{order}.jsonl").read_text(encoding="utf-8").splitlines():
            d = json.loads(line)
            r, i = by_id.get(d["id"]), d.get("group", "u").partition(".")[2]
            if r and i.isdigit():
                if not r["group"]["small_group_id"]:
                    r["group"]["small_group_id"], r["small_group_source"] = [order, int(i)], "library"
                elif r["group"]["small_group_id"] != [order, int(i)]:
                    raise ValueError(f"the group of {r['id']} in gap-library is not the one in the catalogue")


def add_tables(reduced, by_id):
    """Tables 1 to 29 of PS21."""
    tables = json.loads(TABLES.read_text(encoding="utf-8"))
    for t in tables:
        rows = [row for row in t["rows"] if row["id"]]
        here = {r["id"] for r in reduced if r["group"]["small_group_id"] == [t["order"], t["group"]]}
        if here != {row["id"] for row in rows} or len(rows) != len(here):
            raise ValueError(f"Table {t['table']} does not list the fusion systems on SmallGroup({t['order']}, {t['group']})")
        for row in rows:
            r, n = by_id[row["id"]], row["row"]
            if signature(r) != (row["out_s"], row["essentials"]):
                raise ValueError(f"{r['id']} does not have the orders in Table {t['table']}, row {n}")
            place = f"Table {t['table']}, row {n if isinstance(n, int) else ' or '.join(map(str, n))}"
            if r["id"] not in corrections.CORRECTED:
                describe(r, row.get("example"), row.get("exotic", False), f"{ARXIV}, {place}")
            r["references"].append({"paper": "PS21", "place": place, "about": "system"})
            if "drv" in row:
                name, extension = row["drv"].removesuffix(".2"), row["drv"].endswith(".2")
                table = dict(x for x in GROUPS[t["order"], t["group"]][1] if isinstance(x, tuple))["DRV07"]
                r["references"].append({"paper": "DRV07", "place": table, "about": "system",
                                        "name": f"F({name.replace(',', ', ')})" + (".2" if extension else "")})


def add_extraspecial(reduced):
    """The systems of order p^3."""
    for order, listed in RUIZ_VIRUEL.items():
        here = [r for r in reduced if r["order"] == order]
        if len(here) != len(listed):
            raise ValueError(f"RV04 lists {len(listed)} fusion systems of order {order}, not {len(here)}")
        for out_s, essentials, group in listed:
            found = [r for r in here if (r["out_S"]["order"], sorted(e["out_order"] for e in r["essentials"])) == (out_s, essentials)]
            if len(found) != 1:
                raise ValueError(f"{group or 'exotic'} of order {order} fits {[r['id'] for r in found]}")
            describe(found[0], group, group is None, "RV04, Tables 1.1 and 1.2")
            found[0]["references"] += [{"paper": "RV04", "place": "Tables 1.1 and 1.2", "about": "system"},
                                       {"paper": "KLLS19", "place": "Table 1", "about": "system"}]


def add_described_together(reduced, by_id):
    """The groups whose systems PS21 describes together."""
    for r in reduced:
        key = tuple(r["group"]["small_group_id"] or ())
        if key == (729, 453) and not r["fusion_group"]:
            r["realised_source"] = f"{ARXIV}, A.5.9"
        if key in DIAGONAL and not r["factors"]:
            # E x S2 for the one class in S1 has these orders. Out_F(S1 x E) is |Out_F(S)| / |Out_F2(S2)| times Out_F2(E),
            # and |Out_F2(S2)| = 4 for every F2 here.
            out_s, seen = signature(r)
            seen.remove([729, 96])
            seen = [(o // 27, x * 4 // out_s) for o, x in seen]
            second = by_id[DIAGONAL[key][tuple(seen)]] if tuple(seen) in DIAGONAL[key] else None
            if not second:
                raise ValueError(f"cannot tell which fusion system {r['id']} projects to")
            r["projects_to"] = second["id"]
            source = f"{ARXIV}, A.{ {8705: '6.4', 8707: '6.5', 8709: '6.6'}[key[1]] }"
            r["exotic_source" if second["exotic_source"] else "realised_source"] = source


def add_group_papers(records):
    """The papers on the group of each system."""
    for r in records:
        key = tuple(r["group"]["small_group_id"] or ())
        about = [("PS21", GROUPS[key][0]), *(x if isinstance(x, tuple) else (x, None) for x in GROUPS[key][1])] if key in GROUPS else \
            [("RV04", None), ("PS21", "A.2")] if key in EXTRASPECIAL else []
        have = {x["paper"] for x in r["references"] if x["paper"] != "PS21"}
        r["references"] += [{"paper": k, "place": place, "about": "group"} for k, place in about if k not in have]


def add_other_papers(by_id):
    """The systems whose finite group, or exoticity, is in one of the papers of literature.py."""
    for ids, orders, group, source in literature.SETTLED:
        for i in ids.split():
            if signature(by_id[i]) != orders:
                raise ValueError(f"{i} does not have the orders in {source}")
            describe(by_id[i], group, group is None, source)


def add_smaller_systems(by_id):
    """The smaller systems that settle others. This was computed here and is not in a paper: see realisation_status."""
    settled = lambda r: r["exotic_source"] or r["fusion_group"]
    for i, smaller in literature.HYPERFOCAL.items():
        r = by_id[i]
        if r["focal_order"] >= r["order"] or by_id[smaller]["order"] != r["focal_order"] or not settled(by_id[smaller]):
            raise ValueError(f"{smaller} cannot settle {i}")
        r["hyperfocal_system"] = smaller
    for line in REDUCTIONS.read_text(encoding="utf-8").splitlines():
        if not line.startswith("#"):
            smaller, members = line.split(": ")
            for i in members.split():
                r = by_id[i]
                if r["core_order"] == 1 or r["constrained"] or r["factors"] or by_id[smaller]["order"] >= r["order"] or not settled(by_id[smaller]):
                    raise ValueError(f"{smaller} cannot settle {i}")
                r["reduces_to"] = smaller


def add_references(records):
    """Fill in what the papers say. Sets on every record

    fusion_group_source   "magma", or the place in the paper that names fusion_group
    other_group           another finite group with the same fusion system, named in the paper
    exotic_source         the place that shows the system is exotic
    realised_source       the place that shows it comes from a finite group, when no group is named
    small_group_source    "magma", "paper" or "library", for group.small_group_id. "library" is from add_library_groups. Later,
                          other_products.add_numbers sets "factors" for direct products
    hyperfocal_system     O^p(F) as computed here, for a system whose status is only inferred from it
    reduces_to            O^p(C_F(Q)/Z(Q)) with Q = O_p(F), likewise
    references            [{"paper", "place", "about"}], where about is "system", "group" or, for a general theorem
                          that its status rests on, "theorem". The ones from literature.py
                          also have "claim", what the paper says, and "evidence": "read", or "cited" if only seen elsewhere

    and raises if a match is no longer what it was.
    """
    by_id = {r["id"]: r for r in records}
    reduced = [r for r in records if r["almost_reduced"]]
    for r in records:
        r["fusion_group_source"] = "magma" if r["fusion_group"] else None
        r["other_group"] = r["exotic_source"] = r["realised_source"] = r["projects_to"] = r["hyperfocal_system"] = r["reduces_to"] = None
        r["small_group_source"] = "magma" if r["group"]["small_group_id"] else None
        r["references"] = []

    identify_groups(records, by_id)
    add_tables(reduced, by_id)
    add_extraspecial(reduced)
    add_described_together(reduced, by_id)
    add_group_papers(records)
    add_other_papers(by_id)
    add_smaller_systems(by_id)
    for r in records:
        if r["p"] == 2 and not (r["fusion_group"] or r["constrained"] or r["exotic_source"]):
            r["realised_source"] = next((source for order, source in literature.TWO_GROUPS if r["order"] <= order), None)
    literature.add_links(records)
    add_library_groups(by_id)


def misprints():
    """[(table, row, id, what, printed, used)] for the entries of PS21 that cannot be right as printed."""
    return [(t["table"], row["row"], row["id"], *row["misprint"])
            for t in json.loads(TABLES.read_text(encoding="utf-8")) for row in t["rows"] if "misprint" in row]
