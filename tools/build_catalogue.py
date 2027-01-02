# Builds the catalogue: what is known about each fusion system in the library, with its sources.
#
#   python tools/build_catalogue.py            (run from the repo root)
#
# Reads  source/magma_library.json          what was extracted from the records of the MAGMA library, which does not change
#        gap-library/found.jsonl            the systems that were found later
#        the papers, in references.py and literature.py
#        tools/splittings.txt              the systems that were found here to be direct products
#        tools/indecomposable.txt          those that were found here not to be
#        tools/identifications.txt         the smaller systems that settle others by a theorem
#        tools/corrections.py              two entries where a paper cannot be right about the finite group
#        tools/listed.jsonl                 the systems that are from the lists in Parker and Semeraro's repository
#        tools/small_systems.jsonl, small_orders.txt      the systems that complete the smallest orders
#        tools/product_groups.txt          the numbers of the groups in other_products.py
# Writes catalogue/fusion_systems.json      one object per fusion system, plus totals and coverage
#        catalogue/fusion_systems.sqlite    the same data as tables
# Systems that are in the literature but not in the MAGMA library are kept apart, as paper_systems, and those that were
# built from direct products as product_systems, or from finite groups as named_systems. Any others that were found by a search
# are search_systems, or small_systems if they are not almost reduced. Those that are taken from the lists of Parker and Semeraro are
# list_systems. Standard library only.

import collections
import json
import re
import sqlite3
from pathlib import Path

import corrections
import families
import fibre_products
import identifications
import list_systems
import named_systems
import other_products
import paper_systems
import product_systems
import punctured
import search_systems
import simplicity
import small_systems
import literature
import references
import splittings

VERSION, YEAR = "1.20", 2027      # also in CITATION.cff. Change it when a system or a status changes
SOURCE = Path("source/magma_library.json")
OUT = Path("catalogue")

# Number of groups of order p^n, to put the searched groups in context
GROUP_COUNTS = {
    (2, 3): 5, (2, 4): 14, (2, 5): 51, (2, 6): 267, (2, 7): 2328, (2, 8): 56092,
    (3, 3): 5, (3, 4): 15, (3, 5): 67, (3, 6): 504, (3, 7): 9310,
    (5, 3): 5, (5, 4): 15, (5, 5): 77, (5, 6): 684, (5, 7): 34297,
    (7, 3): 5, (7, 4): 15, (7, 5): 83, (7, 6): 860,
}


################################ The catalogue ################################

FINITE = {"named", "constrained", "product", "realised"}      # the statuses that say there is a finite group


def realisation_status(record, factor_statuses, computed_statuses=(), smaller_status=None, identified=False):
    """What is known about F being the fusion system of a finite group.

    named         a group G with F = F_S(G) is recorded in MAGMA, or named in a paper, or F was built from G: see named_systems.py
    exotic        a paper says that there is no such group, or a direct factor has none
    constrained   C_S(O_p(F)) <= O_p(F), so F has a model by the model theorem
    product       every direct factor comes from a finite group, so the product of their groups works
    realised      a paper says that there is a group, without naming it
    exotic_by_splitting, realised_by_splitting
                  the same as exotic and product, except that a splitting into direct factors was computed here. No paper
                  states that splitting, so these are never counted with the others either.
    exotic_by_theorem, realised_by_theorem
                  a published theorem gives it from the status of a smaller system, and that system was identified here by an
                  isomorphism found by computer, or F has a direct factor with such a status. No paper states the
                  isomorphism, so these are never counted with the others either.
                  The two entries in corrections.py have these too.
    probably_exotic, probably_realised
                  conjectural: the same, but the smaller system was only compared with an entry, without an isomorphism
    exotic_by_list, realised_by_list
                  Parker and Semeraro's lists say so (PS26), and their paper is still being written. See list_systems.py
    unknown       none of these apply. This does not mean that F is exotic.

    smaller_status is the status of that smaller system R, which is O^p(F), or O^p(C_F(Q)/Z(Q)) with Q = O_p(F). Whether it was
    identified by an isomorphism is in identified. F is exotic exactly when R is:
    - If F is the system of G, then that of C_G(Q)/Z(Q) is C_F(Q)/Z(Q), by Lemma 1.6 of BMOR21. The hyperfocal subgroup is the
      Sylow subgroup of O^p of a group, by Lemma 1.15 there, and it has only one subsystem of p-power index, by Theorem 4.3
      of BCGLO07. So O^p of that group realises R.
    - F has the same reduction as R. For every R here that comes from a finite group, that is the fusion system of a finite
      simple group: it is R itself, except that 81.24 reduces to 81.20 and 625.11 to 625.1. So F comes from a finite group,
      by Corollary D of BMOR21. If O_p(F) = 1, Theorem A there is enough.

    factor_statuses holds the status of each direct factor, and is empty if none are recorded. computed_statuses is the
    same for the factors that were computed here, without those that have no essential subgroups: S is normal in such
    a system, so it always has a model. One exotic factor F1
    of F1 x F2 is enough: S2 is fully centralised, so if G realises F1 x F2 then C_G(S2) realises F1 x Z, where
    Z is the fusion system of Z(S2) on itself, and C_G(S2) / Z(S2) realises F1.
    """
    if record["id"] in corrections.CORRECTED:
        return corrections.CORRECTED[record["id"]]
    if record["fusion_group"]:
        return "named"
    if record["exotic_source"] or "exotic" in factor_statuses:
        return "exotic"
    if record["constrained"]:
        return "constrained"
    if factor_statuses and set(factor_statuses) <= FINITE:
        return "product"
    if record["realised_source"]:
        return "realised"
    if "exotic" in computed_statuses or "exotic_by_splitting" in factor_statuses:
        return "exotic_by_splitting"
    if (computed_statuses and set(computed_statuses) <= FINITE) or (factor_statuses and set(factor_statuses) <= FINITE | {"realised_by_splitting"}):
        return "realised_by_splitting"
    if "exotic_by_theorem" in factor_statuses or (identified and smaller_status == "exotic"):
        return "exotic_by_theorem"
    if (factor_statuses and set(factor_statuses) <= FINITE | {"realised_by_splitting", "realised_by_theorem"}) or (identified and smaller_status in FINITE):
        return "realised_by_theorem"
    if "probably_exotic" in factor_statuses or smaller_status in ("exotic", "probably_exotic"):
        return "probably_exotic"
    if factor_statuses and "unknown" not in factor_statuses:
        return "probably_realised"
    if smaller_status not in (None, "unknown"):
        return "probably_realised"
    return "unknown"


# From Parker and Semeraro, "Algorithms for fusion systems with applications to p-groups of small
# order", arXiv:2003.01600v4. Order of S: number of almost reduced systems (Theorems 5.1, 5.2, 5.5, 5.7).
PAPER_COUNTS = {3**4: 15, 3**5: 16, 3**6: 70, 3**7: 88, 5**4: 30, 5**5: 58, 5**6: 102, 7**4: 8, 7**5: 11}


def add_statuses(records):
    by_id, identified = {r["id"]: r for r in records}, identifications.identifications()
    # Factors always have smaller order, so they are done first
    for r in sorted(records, key=lambda r: r["order"]):
        smaller = by_id.get(r["hyperfocal_system"] or r["reduces_to"])
        r["realisation"] = realisation_status(
            r, [by_id[f]["realisation"] for f in r["factors"] or []],
            [by_id[f["system"]]["realisation"] for f in r["computed_factors"] or [] if f["system"]], smaller and smaller["realisation"],
            r["id"] in identified)
        if r["constrained"] and "exotic" in r["realisation"]:
            raise ValueError(f"{r['id']} is constrained, so it cannot be exotic")


def add_consistency(records, not_ok):
    """Mark the records that contradict themselves.

    restored    the MAGMA record is damaged, but the system was found again by a search, or built again from the sound
                part of its record: the GAP library has that copy
    ok          no contradiction was found
    """
    again = paper_systems.found_systems()
    for r in records:
        r["status"] = "restored" if not_ok.get(r["id"]) in ("damaged", "undecided") else "ok"      # the others are "renumbered"
        if r["status"] == "ok":
            continue
        if r["id"] not in again:
            raise ValueError(f"{r['id']} has a damaged record, and is not in found.jsonl")
        same = sorted((r["p"] ** len(e["basis"]), e["order"]) for e in again[r["id"]]["essentials"])
        if again[r["id"]]["aut_S"]["order"] != r["out_S"]["aut_order"] or same != sorted((e["order"], e["aut_order"]) for e in r["essentials"]):
            raise ValueError(f"{r['id']} is not the fusion system in found.jsonl")
        if (again[r["id"]]["found_by"] == "recover.g") != (r["id"] in RECOVERED):
            raise ValueError(f"RECOVERED does not agree with found.jsonl about {r['id']}")


# The damaged records that gap-library/recover.g builds again. The other ones were found by a search
RECOVERED = {"2187.853", "1024.15", "1024.16"}


# Two records of one system. In 625.44 and 625.49, S = 5^4 is the only subgroup with an automiser and Aut_F(S) is
# cyclic of order 312. That is divisible by 13, and 5 has order 4 modulo 13, so Aut_F(S) is irreducible and lies in a
# Singer cycle of GL_4(5). Those are all conjugate, and each has one subgroup of order 312.
# 1024.15 and 1024.16 are both that of PSU3(8).2: see gap-library/recover.g.
DUPLICATES = {"625.49": "625.44", "1024.16": "1024.15"}


def add_duplicates(records):
    by_id = {r["id"]: r for r in records}
    alike = lambda r: [r[k] for k in ("order", "group", "essentials", "out_S", "core_order", "focal_order")]
    for r in records:
        r["duplicate_of"] = DUPLICATES.get(r["id"])
        if r["duplicate_of"] and alike(r) != alike(by_id[r["duplicate_of"]]):
            raise ValueError(f"{r['id']} is not a duplicate of {r['duplicate_of']}")


def coverage(records, extra, built, named, found, listed, small, products, fibres, searched):
    """Per order: how many systems are known and how many groups S were searched for them."""
    rows = []
    for p, n in sorted({(r["p"], r["n"]) for r in records + built + listed + products}):
        here = [r for r in records if (r["p"], r["n"]) == (p, n)]
        rows.append({
            "p": p, "n": n, "order": p ** n, "total": len(here),
            "almost_reduced": sum(r["almost_reduced"] for r in here),
            "with_group": sum(r["fusion_group"] is not None for r in here),
            "exotic": sum(r["realisation"] == "exotic" for r in here),
            "exotic_by_theorem": sum(r["realisation"] == "exotic_by_theorem" for r in here),
            "probably_exotic": sum(r["realisation"] == "probably_exotic" for r in here),
            "exotic_by_splitting": sum(r["realisation"] == "exotic_by_splitting" for r in here),
            "decomposable": sum(r["factors"] is not None for r in here),
            "decomposable_computed": sum(r["computed_factors"] is not None for r in here),
            "groups_searched": searched.get(str(p ** n), 0),
            "groups_of_order": GROUP_COUNTS.get((p, n)),
            "paper_almost_reduced": PAPER_COUNTS.get(p ** n),
            "from_paper": sum(r["order"] == p ** n for r in extra),
            "from_products": sum(r["order"] == p ** n for r in built),
            "from_groups": sum(r["order"] == p ** n for r in named),
            "from_search": sum(r["order"] == p ** n for r in found),
            "from_lists": sum(r["order"] == p ** n for r in listed),
            "from_small": sum(r["order"] == p ** n for r in small),
            "from_other_products": sum(r["order"] == p ** n for r in products),
            "from_fibre_products": sum(r["order"] == p ** n for r in fibres),
            "reduced": sum(r["reduced"] for r in here),
            "simple": sum(r["simple"] for r in here),
            "reduced_later": sum(r["reduced"] for r in extra + built + named + found + listed if r["order"] == p ** n),
            "simple_later": sum(r["simple"] for r in extra + built + named + found + listed if r["order"] == p ** n),
        })
    return rows


# SQLite keeps this text as it is written here, so a change of indentation changes the file
SCHEMA = """
        CREATE TABLE fusion_system (
            id TEXT PRIMARY KEY, p INT, n INT, "order" INT, "index" INT,
            group_name TEXT, small_group_id INT, small_group_source TEXT, centre_order INT, derived_order INT,
            out_s_order INT, aut_s_order INT, aut_s_name TEXT, essential_classes INT,
            core_order INT, focal_order INT, core_trivial INT, p_perfect INT, almost_reduced INT,
            flags_source TEXT, constrained INT, indecomposable INT, fusion_group TEXT, fusion_group_source TEXT,
            other_group TEXT, realisation TEXT, realised_source TEXT, exotic_source TEXT,
            hyperfocal_system TEXT REFERENCES fusion_system(id), reduces_to TEXT REFERENCES fusion_system(id), status TEXT, repaired INT, issues TEXT,
            duplicate_of TEXT REFERENCES fusion_system(id),
            reduced INT, simple INT, residual_index INT,        -- calculated here: see tools/simplicity.py
            computed_indecomposable INT);                       -- calculated here: see tools/splittings.py
        CREATE TABLE release (version TEXT);
        CREATE TABLE removed (id TEXT PRIMARY KEY, copy_of TEXT REFERENCES fusion_system(id));
        CREATE TABLE essential (
            system_id TEXT REFERENCES fusion_system(id), position INT, "order" INT, name TEXT,
            aut_order INT, aut_name TEXT, out_order INT, PRIMARY KEY (system_id, position));
        CREATE TABLE factor (
            system_id TEXT REFERENCES fusion_system(id), position INT,
            factor_id TEXT REFERENCES fusion_system(id), PRIMARY KEY (system_id, position));
        CREATE TABLE computed_factor (  -- found for this catalogue, not in MAGMA or a paper: see tools/splittings.py
            system_id TEXT REFERENCES fusion_system(id), position INT, factor_id TEXT REFERENCES fusion_system(id),
            -- if factor_id is null, S and Out_F(S) of a factor with no essential subgroups
            group_name TEXT, "order" INT, small_group_id INT, out_name TEXT, out_order INT, PRIMARY KEY (system_id, position));
        CREATE TABLE coverage (
            p INT, n INT, "order" INT PRIMARY KEY, total INT, almost_reduced INT, with_group INT, exotic INT, exotic_by_theorem INT, probably_exotic INT,
            exotic_by_splitting INT, decomposable INT, decomposable_computed INT, groups_searched INT, groups_of_order INT, paper_almost_reduced INT, from_paper INT, from_products INT, from_groups INT, from_search INT, from_lists INT, from_small INT, from_other_products INT, from_fibre_products INT,
            reduced INT, simple INT, reduced_later INT, simple_later INT);
        CREATE TABLE paper_system (     -- not in the original database: see tools/paper_systems.py
            id TEXT PRIMARY KEY, label TEXT, p INT, n INT, "order" INT, group_name TEXT, small_group_id INT,
            centre_order INT, derived_order INT, out_s_order INT, out_s_name TEXT, aut_s_order INT, almost_reduced INT, listed INT,
            fusion_group TEXT, built_from TEXT REFERENCES fusion_system(id), extension TEXT, realisation TEXT, reduced INT, simple INT, residual_index INT);
        CREATE TABLE paper_essential (
            system_id TEXT REFERENCES paper_system(id), position INT, "order" INT, name TEXT,
            aut_order INT, out_order INT, out_name TEXT, out_index INT, PRIMARY KEY (system_id, position));
        CREATE TABLE paper_reference (system_id TEXT REFERENCES paper_system(id), paper TEXT REFERENCES paper(key), place TEXT, about TEXT);
        CREATE TABLE product_system (   -- not in the original database or the paper: see tools/product_systems.py
            id TEXT PRIMARY KEY, p INT, n INT, "order" INT, group_name TEXT, small_group_id INT, centre_order INT, derived_order INT,
            out_s_order INT, aut_s_order INT, almost_reduced INT, inside_1 TEXT REFERENCES fusion_system(id),
            inside_2 TEXT REFERENCES fusion_system(id), index_in_product INT, swaps_factors INT, fusion_group TEXT, realisation TEXT, reduced INT, simple INT, residual_index INT);
        CREATE TABLE product_essential (
            system_id TEXT REFERENCES product_system(id), position INT, "order" INT, name TEXT, aut_order INT, out_order INT,
            PRIMARY KEY (system_id, position));
        CREATE TABLE named_system (     -- not in the original database, but built from a finite group that is given: see tools/named_systems.py
            id TEXT PRIMARY KEY, p INT, n INT, "order" INT, group_name TEXT, about_group TEXT, centre_order INT, derived_order INT,
            out_s_order INT, aut_s_order INT, almost_reduced INT, fusion_group TEXT, same_for TEXT,
            same_group TEXT,                -- an entry on the same group, in fusion_system or here
            realisation TEXT, built TEXT, reduced INT, simple INT, residual_index INT);
        CREATE TABLE named_essential (
            system_id TEXT REFERENCES named_system(id), position INT, "order" INT, name TEXT, aut_order INT, out_order INT,
            PRIMARY KEY (system_id, position));
        CREATE TABLE named_reference (system_id TEXT REFERENCES named_system(id), paper TEXT REFERENCES paper(key), place TEXT, about TEXT, claim TEXT);
        CREATE TABLE search_system (    -- not in the original database, and not one of the kinds above: see tools/search_systems.py
            id TEXT PRIMARY KEY, p INT, n INT, "order" INT, group_name TEXT, small_group_id INT, about_group TEXT, centre_order INT,
            derived_order INT, out_s_order INT, aut_s_order INT, almost_reduced INT, fusion_group TEXT, realisation TEXT,
            status_source TEXT,             -- the paper that says whether it comes from a finite group. If null, that was worked out here
            reason TEXT, reduces_to TEXT, centraliser TEXT, probable_group TEXT, reduced INT, simple INT, residual_index INT);
        CREATE TABLE search_essential (
            system_id TEXT REFERENCES search_system(id), position INT, "order" INT, name TEXT, aut_order INT, out_order INT,
            PRIMARY KEY (system_id, position));
        CREATE TABLE search_reference (system_id TEXT REFERENCES search_system(id), paper TEXT REFERENCES paper(key), place TEXT, about TEXT, claim TEXT);
        CREATE TABLE list_system (      -- from the lists of Parker and Semeraro: see tools/list_systems.py
            id TEXT PRIMARY KEY, p INT, n INT, "order" INT, group_name TEXT, small_group_id INT, about_group TEXT, centre_order INT,
            derived_order INT, out_s_order INT, aut_s_order INT, almost_reduced INT, listed_in TEXT, listed_group TEXT, listed_number INT,
            listed_url TEXT, listed_finite_groups TEXT, realisation TEXT,
            residual_source TEXT,           -- whether residual_index was calculated here too, or is only from the lists
            reduced INT, simple INT, residual_index INT);
        CREATE TABLE list_essential (
            system_id TEXT REFERENCES list_system(id), position INT, "order" INT, name TEXT, aut_order INT, out_order INT,
            PRIMARY KEY (system_id, position));
        CREATE TABLE small_system (     -- not in the original database, and not almost reduced: see tools/small_systems.py
            id TEXT PRIMARY KEY, p INT, n INT, "order" INT, group_name TEXT, small_group_id INT, centre_order INT, derived_order INT,
            out_s_order INT, aut_s_order INT, core_order INT, focal_order INT, constrained INT,
            reduction TEXT REFERENCES fusion_system(id), realisation TEXT);
        CREATE TABLE small_essential (
            system_id TEXT REFERENCES small_system(id), position INT, "order" INT, name TEXT, aut_order INT, out_order INT,
            PRIMARY KEY (system_id, position));
        CREATE TABLE small_factor (     -- the columns of computed_factor. factor_id is in fusion_system or small_system
            system_id TEXT REFERENCES small_system(id), position INT, factor_id TEXT,
            group_name TEXT, "order" INT, small_group_id INT, out_name TEXT, out_order INT, PRIMARY KEY (system_id, position));
        CREATE TABLE other_product (    -- direct products that are not almost reduced: see tools/other_products.py
            id TEXT PRIMARY KEY, p INT, n INT, "order" INT, group_name TEXT, small_group_id INT, centre_order INT, derived_order INT,
            out_s_order INT, aut_s_order INT, core_order INT, focal_order INT, constrained INT,
            factor_1 TEXT, factor_2 TEXT, realisation TEXT);
        CREATE TABLE other_product_essential (
            system_id TEXT REFERENCES other_product(id), position INT, "order" INT, name TEXT, aut_order INT, out_order INT,
            PRIMARY KEY (system_id, position));
        CREATE TABLE other_product_factor (     -- the indecomposable factors, with the columns of computed_factor
            system_id TEXT REFERENCES other_product(id), position INT, factor_id TEXT,
            group_name TEXT, "order" INT, small_group_id INT, out_name TEXT, out_order INT, PRIMARY KEY (system_id, position));
        CREATE TABLE fibre_product (    -- built from almost simple groups, and not almost reduced: see tools/fibre_products.py
            id TEXT PRIMARY KEY, p INT, n INT, "order" INT, group_name TEXT, small_group_id INT, centre_order INT, derived_order INT,
            out_s_order INT, aut_s_order INT, core_order INT, focal_order INT, reduction TEXT REFERENCES fusion_system(id), fusion_group TEXT, realisation TEXT,
            almost_simple TEXT, quotient_order INT, r_order INT, r_small_group_id INT);     -- G is the fibre product of an almost simple group and R over the quotient
        CREATE TABLE fibre_product_essential (
            system_id TEXT REFERENCES fibre_product(id), position INT, "order" INT, name TEXT, aut_order INT, out_order INT,
            PRIMARY KEY (system_id, position));
        CREATE TABLE product_count (    -- direct products with an essential subgroup, by whether every indecomposable factor has one: see tools/other_products.py
            "order" INT PRIMARY KEY, fitting INT, fitting_listed INT, others INT, others_listed INT);
        CREATE TABLE small_order (      -- every group of the orders that were searched completely
            "order" INT, small_group_id INT, group_name TEXT, with_essentials INT,
            without_essentials INT,         -- null if not counted
            PRIMARY KEY ("order", small_group_id));
        CREATE TABLE punctured (system_id TEXT PRIMARY KEY, answer TEXT, source TEXT, because TEXT, systems TEXT);     -- whether an exotic one has a punctured group: see tools/punctured.py
        CREATE TABLE family (key TEXT PRIMARY KEY, title TEXT, about TEXT);     -- published families: see tools/families.py
        CREATE TABLE family_member (family TEXT REFERENCES family(key), name TEXT, system_id TEXT, note TEXT);     -- system_id is in any of the tables above
        CREATE TABLE paper (key TEXT PRIMARY KEY, authors TEXT, title TEXT, published TEXT, doi_or_url TEXT, arxiv TEXT);
        CREATE TABLE reference (
            system_id TEXT REFERENCES fusion_system(id), paper TEXT REFERENCES paper(key),
            place TEXT, about TEXT, name TEXT, claim TEXT, evidence TEXT);
        CREATE INDEX by_order ON fusion_system(p, n, "index");
        CREATE INDEX by_group ON fusion_system("order", small_group_id);
"""


def factor_row(f):
    """A direct factor that was computed here, as the end of a row."""
    return (f["system"], *((None,) * 5 if f["system"] else (f["group"], *f["small_group_id"], f["out"], f["out_order"])))


def simplicity_row(r):
    return r["reduced"], r["simple"], r["residual_index"]


def insert_records(db, records):
    """The systems of the original database."""
    for r in records:
        g, o = r["group"], r["out_S"]
        db.execute(f"INSERT INTO fusion_system VALUES ({','.join('?' * 38)})", (
            r["id"], r["p"], r["n"], r["order"], r["index"], g["name"],
            g["small_group_id"] and g["small_group_id"][1], r["small_group_source"], g["centre_order"], g["derived_order"],
            o["order"], o["aut_order"], o["aut_name"], len(r["essentials"]), r["core_order"], r["focal_order"],
            r["core_trivial"], r["p_perfect"], r["almost_reduced"], r["flags_source"], r["constrained"],
            r["indecomposable"], r["fusion_group"], r["fusion_group_source"], r["other_group"],
            r["realisation"], r["realised_source"], r["exotic_source"], r["hyperfocal_system"], r["reduces_to"], r["status"], r["repaired"], "; ".join(r["issues"]) or None, r["duplicate_of"], *simplicity_row(r), r["computed_indecomposable"]))
        db.executemany("INSERT INTO essential VALUES (?,?,?,?,?,?,?)", [
            (r["id"], i, e["order"], e["name"], e["aut_order"], e["aut_name"], e["out_order"])
            for i, e in enumerate(r["essentials"], 1)])
        db.executemany("INSERT INTO factor VALUES (?,?,?)", [
            (r["id"], i, f) for i, f in enumerate(r["factors"] or [], 1)])
        db.executemany("INSERT INTO computed_factor VALUES (?,?,?,?,?,?,?,?)", [
            (r["id"], i, *factor_row(f)) for i, f in enumerate(r["computed_factors"] or [], 1)])
        db.executemany("INSERT INTO reference VALUES (?,?,?,?,?,?,?)", [
            (r["id"], x["paper"], x["place"], x["about"], x.get("name"), x.get("claim"), x.get("evidence")) for x in r["references"]])


def insert_added(db, extra, built, named, found, listed, small, products, fibres):
    """The systems that were added later. Each kind has its own tables."""
    for r in extra:
        g, o = r["group"], r["out_S"]
        db.execute(f"INSERT INTO paper_system VALUES ({','.join('?' * 21)})", (
            r["id"], r["label"], r["p"], r["n"], r["order"], g["name"], g["small_group_id"][1], g["centre_order"],
            g["derived_order"], o["order"], o["name"], o["aut_order"], r["almost_reduced"], r["listed"], r["fusion_group"], r["built_from"],
            r["extension"], r["realisation"], *simplicity_row(r)))
        db.executemany("INSERT INTO paper_essential VALUES (?,?,?,?,?,?,?,?)", [
            (r["id"], i, e["order"], e["name"], e["aut_order"], e["out_order"], e["out_name"], e["out_index"])
            for i, e in enumerate(r["essentials"], 1)])
        db.executemany("INSERT INTO paper_reference VALUES (?,?,?,?)", [
            (r["id"], x["paper"], x["place"], x["about"]) for x in r["references"]])
    for r in built:
        g, o = r["group"], r["out_S"]
        db.execute(f"INSERT INTO product_system VALUES ({','.join('?' * 20)})", (
            r["id"], r["p"], r["n"], r["order"], g["name"], g["small_group_id"] and g["small_group_id"][1], g["centre_order"], g["derived_order"],
            o["order"], o["aut_order"], r["almost_reduced"], *r["inside"], r["index_in_product"], r["swaps_factors"], r["fusion_group"], r["realisation"], *simplicity_row(r)))
        db.executemany("INSERT INTO product_essential VALUES (?,?,?,?,?,?)", [
            (r["id"], i, e["order"], e["name"], e["aut_order"], e["out_order"]) for i, e in enumerate(r["essentials"], 1)])
    for r in named:
        g, o = r["group"], r["out_S"]
        db.execute(f"INSERT INTO named_system VALUES ({','.join('?' * 19)})", (
            r["id"], r["p"], r["n"], r["order"], g["name"], r["about_group"], g["centre_order"], g["derived_order"], o["order"], o["aut_order"],
            r["almost_reduced"], r["fusion_group"], r["same_for"], r["same_group"], r["realisation"], r["built"], *simplicity_row(r)))
        db.executemany("INSERT INTO named_essential VALUES (?,?,?,?,?,?)", [
            (r["id"], i, e["order"], e["name"], e["aut_order"], e["out_order"]) for i, e in enumerate(r["essentials"], 1)])
        db.executemany("INSERT INTO named_reference VALUES (?,?,?,?,?)", [
            (r["id"], x["paper"], x["place"], x["about"], x["claim"]) for x in r["references"]])
    for r in found:
        g, o = r["group"], r["out_S"]
        db.execute(f"INSERT INTO search_system VALUES ({','.join('?' * 22)})", (
            r["id"], r["p"], r["n"], r["order"], g["name"], g["small_group_id"] and g["small_group_id"][1], r["about_group"], g["centre_order"],
            g["derived_order"], o["order"], o["aut_order"], r["almost_reduced"], r["fusion_group"], r["realisation"],
            r["status_source"] and ", ".join(filter(None, r["status_source"])), r["reason"], " or ".join(r["reduces_to"] or []) or None, r["centraliser"], r["probable_group"], *simplicity_row(r)))
        db.executemany("INSERT INTO search_essential VALUES (?,?,?,?,?,?)", [
            (r["id"], i, e["order"], e["name"], e["aut_order"], e["out_order"]) for i, e in enumerate(r["essentials"], 1)])
        db.executemany("INSERT INTO search_reference VALUES (?,?,?,?,?)", [
            (r["id"], x["paper"], x["place"], x["about"], x["claim"]) for x in r["references"]])
    for r in listed:
        g, o = r["group"], r["out_S"]
        db.execute(f"INSERT INTO list_system VALUES ({','.join('?' * 22)})", (
            r["id"], r["p"], r["n"], r["order"], g["name"], g["small_group_id"] and g["small_group_id"][1], r["about_group"], g["centre_order"],
            g["derived_order"], o["order"], o["aut_order"], r["almost_reduced"], r["listed_in"], r["listed_group"], r["listed_number"],
            r["listed_url"], r["listed_finite_groups"], r["realisation"], r["residual_source"], *simplicity_row(r)))
        db.executemany("INSERT INTO list_essential VALUES (?,?,?,?,?,?)", [
            (r["id"], i, e["order"], e["name"], e["aut_order"], e["out_order"]) for i, e in enumerate(r["essentials"], 1)])
    for r in small:
        g, o = r["group"], r["out_S"]
        db.execute(f"INSERT INTO small_system VALUES ({','.join('?' * 15)})", (
            r["id"], r["p"], r["n"], r["order"], g["name"], g["small_group_id"][1], g["centre_order"], g["derived_order"], o["order"], o["aut_order"],
            r["core_order"], r["focal_order"], r["constrained"], r["reduction"], r["realisation"]))
        db.executemany("INSERT INTO small_essential VALUES (?,?,?,?,?,?)", [
            (r["id"], i, e["order"], e["name"], e["aut_order"], e["out_order"]) for i, e in enumerate(r["essentials"], 1)])
        db.executemany("INSERT INTO small_factor VALUES (?,?,?,?,?,?,?,?)", [
            (r["id"], i, *factor_row(f)) for i, f in enumerate(r["computed_factors"] or [], 1)])

    for r in products:
        g, o = r["group"], r["out_S"]
        db.execute(f"INSERT INTO other_product VALUES ({','.join('?' * 16)})", (
            r["id"], r["p"], r["n"], r["order"], g["name"], g["small_group_id"] and g["small_group_id"][1], g["centre_order"], g["derived_order"], o["order"], o["aut_order"],
            r["core_order"], r["focal_order"], r["constrained"], *r["product_of"], r["realisation"]))
        db.executemany("INSERT INTO other_product_essential VALUES (?,?,?,?,?,?)", [
            (r["id"], i, e["order"], e["name"], e["aut_order"], e["out_order"]) for i, e in enumerate(r["essentials"], 1)])
        db.executemany("INSERT INTO other_product_factor VALUES (?,?,?,?,?,?,?,?)", [
            (r["id"], i, *factor_row(f)) for i, f in enumerate(r["computed_factors"], 1)])
    for r in fibres:
        g, o, x = r["group"], r["out_S"], r["fibre_product"]
        db.execute(f"INSERT INTO fibre_product VALUES ({','.join('?' * 19)})", (
            r["id"], r["p"], r["n"], r["order"], g["name"], g["small_group_id"][1], g["centre_order"], g["derived_order"], o["order"], o["aut_order"],
            r["core_order"], r["focal_order"], r["reduction"], r["fusion_group"], r["realisation"], x["almost_simple"], x["quotient_order"], *x["R"]))
        db.executemany("INSERT INTO fibre_product_essential VALUES (?,?,?,?,?,?)", [
            (r["id"], i, e["order"], e["name"], e["aut_order"], e["out_order"]) for i, e in enumerate(r["essentials"], 1)])


def write_sqlite(path, records, orders, removed, extra, built, named, found, listed, small, products, fibres, product_counts, small_orders, known, local):
    path.unlink(missing_ok=True)
    db = sqlite3.connect(path)
    db.executescript(SCHEMA)
    insert_records(db, records)
    insert_added(db, extra, built, named, found, listed, small, products, fibres)
    db.executemany("INSERT INTO product_count VALUES (?,?,?,?,?)", [tuple(c.values()) for c in product_counts])
    db.executemany("INSERT INTO small_order VALUES (?,?,?,?,?)", [(o["order"], i, name, some, none) for o in small_orders for i, name, some, none in o["groups"]])
    db.executemany("INSERT INTO paper VALUES (?,?,?,?,?,?)", [(k, *v) for k, v in references.PAPERS.items()])
    db.executemany(f"INSERT INTO coverage VALUES ({','.join('?' * 27)})", [tuple(o.values()) for o in orders])
    db.execute("INSERT INTO release VALUES (?)", (VERSION,))
    db.executemany("INSERT INTO removed VALUES (?,?)", removed.items())
    db.executemany("INSERT INTO punctured VALUES (?,?,?,?,?)", [(i, x["answer"], x["source"] and ", ".join(x["source"]), x["because"], " ".join(x["systems"]) or None) for i, x in local.items()])
    db.executemany("INSERT INTO family VALUES (?,?,?)", [(f["key"], f["title"], f["about"]) for f in known])
    db.executemany("INSERT INTO family_member VALUES (?,?,?,?)", [(f["key"], m["name"], m["id"], m.get("note")) for f in known for m in f["members"]])
    db.commit()
    db.close()


def write_names(systems):
    """gap-library/names.json: the finite group of each system that has one, for FusionSystemName. 2A(n,q) is written as PSU(n+1,q)."""
    withheld = json.loads(Path("gap-library/withheld.json").read_text(encoding="utf-8"))
    names = {s["id"]: re.sub(r"2A\((\d+),(\d+)\)", lambda m: f"PSU({int(m[1]) + 1},{m[2]})", s["fusion_group"]) for s in systems
             if s.get("fusion_group") and s["id"] not in withheld}
    with open(Path("gap-library/names.json"), "w", encoding="utf-8", newline="\n") as f:
        f.write("{" + ",\n".join(f"{json.dumps(k)}:{json.dumps(v)}" for k, v in names.items()) + "}\n")


def main():
    source = json.loads(SOURCE.read_text(encoding="utf-8"))
    records, repaired, removed = source["records"], source["repaired"], source["removed"]
    references.add_references(records)
    other_products.add_numbers(records)
    splittings.add_splittings(records)
    add_statuses(records)
    literature.add_consequences(records)
    add_consistency(records, source["not_ok"])
    add_duplicates(records)
    for r in records:
        r["repaired"] = r["id"] in repaired
    extra = paper_systems.paper_systems(records)
    named = named_systems.named_systems(records)
    built = product_systems.product_systems(records, extra, named)
    identifications.check_all_used(records + built)
    small_orders = small_systems.small_orders(records)
    small = small_systems.small_systems(records, small_orders, extra)
    listed = list_systems.list_systems(built)
    fibres = fibre_products.fibre_products(records)
    products = other_products.other_products(records + extra + named + built + small)
    product_counts = other_products.counts(records + extra + named + built + small + products + fibres)
    described = {r["id"] for r in records if r["status"] == "restored"} | {r["id"] for r in extra + built + named + listed + small + products + fibres}
    if not described <= set(paper_systems.found_systems()):
        raise ValueError("found.jsonl does not have every fusion system")
    found = search_systems.search_systems(records, described)       # raises if any other system has no entry
    simplicity.add_simplicity(records + extra + built + named + found + listed + small + products + fibres)
    list_systems.check_totals(records + extra + built + named + found + listed + small + products + fibres)
    orders = coverage(records, extra, built, named, found, listed, small, products, fibres, source["groups_searched"])

    every = records + extra + built + named + found + listed + small + products + fibres
    known = families.families(every)
    local = punctured.punctured(every, known)

    papers = {k: dict(zip(("authors", "title", "published", "doi_or_url", "arxiv"), v)) for k, v in references.PAPERS.items()}

    OUT.mkdir(exist_ok=True)
    with open(OUT / "fusion_systems.json", "w", encoding="utf-8", newline="\n") as f:
        f.write('{"version": ' + json.dumps(VERSION) + ',\n"removed": ' + json.dumps(removed) + ',\n"papers": ' + json.dumps(papers, ensure_ascii=False) + ',\n"coverage": [\n' + ",\n".join(map(json.dumps, orders)))
        f.write('\n],\n"families": [\n' + ",\n".join(json.dumps(x, ensure_ascii=False) for x in known))
        f.write('\n],\n"punctured": {\n' + ",\n".join(f"{json.dumps(i)}: {json.dumps(x)}" for i, x in local.items()) + "\n}")
        f.write(',\n"paper_systems": [\n' + ",\n".join(map(json.dumps, extra)))
        f.write('\n],\n"product_systems": [\n' + ",\n".join(map(json.dumps, built)))
        f.write('\n],\n"named_systems": [\n' + ",\n".join(map(json.dumps, named)))
        f.write('\n],\n"search_systems": [\n' + ",\n".join(map(json.dumps, found)))
        f.write('\n],\n"list_systems": [\n' + ",\n".join(map(json.dumps, listed)))
        f.write('\n],\n"small_systems": [\n' + ",\n".join(map(json.dumps, small)))
        f.write('\n],\n"other_products": [\n' + ",\n".join(map(json.dumps, products)))
        f.write('\n],\n"fibre_products": [\n' + ",\n".join(map(json.dumps, fibres)))
        f.write('\n],\n"product_counts": [\n' + ",\n".join(map(json.dumps, product_counts)))
        f.write('\n],\n"small_orders": [\n' + ",\n".join(map(json.dumps, small_orders)))
        f.write('\n],\n"fusion_systems": [\n' + ",\n".join(map(json.dumps, records)) + "\n]}\n")
    write_sqlite(OUT / "fusion_systems.sqlite", records, orders, removed, extra, built, named, found, listed, small, products, fibres, product_counts, small_orders, known, local)

    write_names(records + extra + built + named + found + fibres)

    print(f"{len(records)} fusion systems, {sum(r['almost_reduced'] for r in records)} almost reduced")
    print(f"{len(extra)} more from the paper and {len(built)} built from products {product_systems.summary(built)}, kept apart")
    print(f"{len(named)} built from finite groups, kept apart")
    print(f"{len(found)} others found by a search {search_systems.summary(found)}, kept apart")
    print(f"{len(listed)} from the lists of Parker and Semeraro {list_systems.summary(listed)}, kept apart")
    print(f"{len(small)} others that are not almost reduced, for the orders {[o['order'] for o in small_orders]}, kept apart")
    print(f"{len(products)} direct products that are not almost reduced, kept apart")
    print(f"{len(fibres)} built from almost simple groups that are not almost reduced, kept apart")
    print(f"{sum(o['reduced'] for o in orders)} reduced, {sum(o['simple'] for o in orders)} simple, and "
          f"{sum(o['reduced_later'] for o in orders)} and {sum(o['simple_later'] for o in orders)} of those added later")
    print(f"{len({m['id'] for f in known for m in f['members']})} entries in {len(known)} published families")
    print("punctured groups:", dict(collections.Counter((x["answer"], x["because"]) for x in local.values())))
    print(f"flags recomputed for {sum(r['flags_source'] == 'recomputed' for r in records)} records")
    print(f"{len(repaired)} repaired, {len(removed)} removed")
    print(f"finite groups: {dict(collections.Counter(r['realisation'] for r in records))}")
    print(f"status: {dict(collections.Counter(r['status'] for r in records))}")
    for issue, count in collections.Counter(i for r in records for i in r["issues"]).most_common():
        print(f"  {count} x {issue}: {[r['id'] for r in records if issue in r['issues']][:8]}")


if __name__ == "__main__":
    main()
