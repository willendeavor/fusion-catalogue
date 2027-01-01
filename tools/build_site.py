# Builds the static website from the catalogue.
#
#   python tools/build_catalogue.py     only if catalogue/ is missing or out of date
#   python tools/build_site.py          (run from the repo root)
#
# Writes site/, which can be copied to any web host or opened straight from disk: every link is
# relative and nothing is loaded from elsewhere. Standard library only.

import collections
import json
import shutil
import sys
from pathlib import Path
from types import SimpleNamespace

from build_catalogue import VERSION
from other_products import indecomposable
from product_systems import group_factors
from references import misprints
from simplicity import level
from site_entries import built_entry, entry, fibre_entry, listed_entry, named_entry, other_product_entry, paper_entry, removed_entry, searched_entry, small_entry
from site_pages import OLD_PRODUCTS, about, browse, family_page, methods, missing, overview, reference_page, small_orders_page
from site_text import factor_kind, paper_label, shape_html

CATALOGUE = Path("catalogue")
ASSETS = Path(__file__).parent / "site_assets"
OUT = Path("site")


def browse_data(records, extra, families, punctured):
    names = {}
    position = lambda name: names.setdefault(name, len(names))
    rows = [[r["order"], r["index"], r["p"], r["n"], position(r["group"]["name"]),
             r["group"]["small_group_id"][1] if r["group"]["small_group_id"] else 0,
             [position(e["name"]) for e in r["essentials"]], r["out_S"]["order"], r["core_order"], r["focal_order"],
             level(r), r["realisation"], position(r["fusion_group"]) if r["fusion_group"] else -1,
             factor_kind(r)] for r in records]
    rows += [[r["order"], r["index"], r["p"], r["n"], position(r["group"]["name"]), r["group"]["small_group_id"][1] if r["group"]["small_group_id"] else 0,
              [position(e["name"] or f"order {e['order']}") for e in r["essentials"]], r["out_S"]["order"], r.get("core_order", 1), r.get("focal_order", r["order"]), level(r),
              r["realisation"], position(r["fusion_group"]) if r["fusion_group"] else -1, factor_kind(r),
              [r["id"], r.get("label") or r["fusion_group"] or " x ".join(r.get("inside", [])), paper_label(r),
               "others" if "product_of" in r else "products" if "inside" in r else "groups" if "same_for" in r else "search" if "library_group" in r else "lists" if "listed_in" in r else "almost-simple" if "fibre_product" in r else "small" if "reduction" in r else "paper"]] for r in extra]
    known = collections.defaultdict(list)
    for k, f in enumerate(families):
        for m in f["members"]:
            known[m["id"]].append([k, m["name"]])
    data = {"names": [[n, shape_html(n)] for n in names], "families": [[f["key"], f["search"]] for f in families], "known": known, "punctured": {i: x["answer"] for i, x in punctured.items()}, "rows": rows}
    return "const CATALOGUE = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n"


class Links:
    """What the page of each entry links to: the ones on the same group, and the ones that it is a factor of."""

    def __init__(self, data, library):
        self.copies = {r["duplicate_of"]: r["id"] for r in data["fusion_systems"] if r["duplicate_of"]}
        self.original = {r["id"] for r in data["fusion_systems"]}
        self.punctured = data["punctured"]
        self.families = collections.defaultdict(list)
        for f in data["families"]:
            for m in f["members"]:
                self.families[m["id"]].append((f["key"], f["title"], m["name"]))
        by_id = {r["id"]: r for r in library}
        self.parts = {r["id"]: group_factors(r, by_id) if r["almost_reduced"] else None for r in library}
        self.on_parts = collections.defaultdict(list)
        self.on_group, self.on_name, self.products, self.computed_products, self.built_on = (collections.defaultdict(list) for _ in range(5))
        self.on_same = collections.defaultdict(list)        # by the entry that named_systems.py says is on the same group
        self.step = {r["id"]: (before, after) for before, r, after in zip([None] + library, library, library[1:] + [None])}
        for r in library:
            if r["group"].get("small_group_id"):
                self.on_group[tuple(r["group"]["small_group_id"])].append(r)
            if self.parts[r["id"]]:
                self.on_parts[self.parts[r["id"]]].append(r)
            self.on_same[r.get("same_group") or r["id"]].append(r)
            for name in self.names(r):
                self.on_name[r["order"], name].append(r)
            for f in sorted(set(r.get("factors") or [])):
                self.products[f].append(r)
            for f in sorted({f["system"] for f in r.get("computed_factors") or []} - {None}):
                (self.products if "product_of" in r else self.computed_products)[f].append(r)
            if not r.get("factors"):
                for f in set(r.get("inside", [])):
                    self.built_on[f].append(r)

    @staticmethod
    def names(r):
        return {name for name in (r["group"]["name"], r.get("also_named")) if name and not name.startswith("order ")}

    def same_group(self, r, x):
        """Whether two entries with the same name of S are on the same group. A name can belong to several groups, so this only
        says yes for almost reduced ones, and not for two from the original database. Direct products can have groups of the same
        name that are not isomorphic, or groups with several names, and then the direct factors of the groups decide."""
        a, b = r["group"], x["group"]
        if self.parts[r["id"]] and self.parts[x["id"]]:
            return self.parts[r["id"]] == self.parts[x["id"]]
        if a.get("small_group_id") and b.get("small_group_id"):
            return a["small_group_id"] == b["small_group_id"]
        old = (r["id"] in self.original) + (x["id"] in self.original)
        return r["almost_reduced"] and x["almost_reduced"] and (old == 1 or old == 0 and a.get("direct_factors") == b.get("direct_factors"))

    def entry(self, r):
        i, small = r["id"], tuple(r["group"].get("small_group_id") or ())
        by_id = self.on_group.get(small, [])
        near = {x["id"]: x for x in by_id + self.on_parts.get(self.parts[i], []) + self.on_same[r.get("same_group") or i] + [x for name in self.names(r) for x in self.on_name[r["order"], name] if self.same_group(r, x)] if x is not r}
        return SimpleNamespace(
            neighbours=[x["id"] if x and x["order"] == r["order"] else None for x in self.step[i]],
            same_group=sorted(near.values(), key=lambda x: x["index"]), with_id=len(by_id),
            products=self.products[i], computed_products=self.computed_products[i], built_on=self.built_on[i],
            copy=self.copies.get(i), families=self.families.get(i, []), punctured=self.punctured.get(i))


def count_library(coverage, library):
    """Add the numbers of the whole library to those of each order, which count the original database."""
    for c in coverage:
        here = [r for r in library if r["order"] == c["order"]]
        c["library"] = {
            "total": len(here), "almost_reduced": sum(r["almost_reduced"] for r in here), "reduced": sum(r["reduced"] for r in here),
            "simple": sum(r["simple"] for r in here), "with_group": sum(r["fusion_group"] is not None for r in here),
            "exotic": sum(r["realisation"] == "exotic" for r in here), "products": sum(factor_kind(r) == 1 for r in here),
            "products_computed": sum(factor_kind(r) == 2 for r in here)}
    if sum(c["library"]["total"] for c in coverage) != len(library):
        sys.exit("The orders do not add up to the whole library")


def totals(records, library, coverage):
    """The numbers of fusion systems, for other sites. The main website reads this file when it is built."""
    orders = [{"p": c["p"], "n": c["n"], "total": c["library"]["total"]} for c in coverage]
    return json.dumps({"version": VERSION, "total": len(library), "original": len(records), "orders": orders}) + "\n"


def write(name, text):
    (OUT / name).write_text(text, encoding="utf-8", newline="\n")


def write_entries(data, links):
    records, papers, found = data["fusion_systems"], data["papers"], data["search_systems"]
    by_id = {r["id"]: r for r in records}
    known = by_id | {r["id"]: r for r in data["product_systems"] + data["named_systems"] + data["paper_systems"]}      # any of these can be a factor
    for r in records:
        write(f"fs/{r['id']}.html", entry(r, by_id, papers, links.entry(r)))
    for r in data["paper_systems"]:
        write(f"fs/{r['id']}.html", paper_entry(r, papers, links.entry(r)))
    for r in data["product_systems"]:
        write(f"fs/{r['id']}.html", built_entry(r, papers, links.entry(r), known))
    for r in data["named_systems"]:
        write(f"fs/{r['id']}.html", named_entry(r, papers, links.entry(r)))
    for r in found:
        write(f"fs/{r['id']}.html", searched_entry(r, papers, links.entry(r), found))
    for r in data["list_systems"]:
        write(f"fs/{r['id']}.html", listed_entry(r, papers, links.entry(r)))
    for r in data["small_systems"]:
        write(f"fs/{r['id']}.html", small_entry(r, papers, links.entry(r)))
    whole = known | {r["id"]: r for r in data["small_systems"]}
    for r in data["other_products"]:
        write(f"fs/{r['id']}.html", other_product_entry(r, papers, links.entry(r), whole))
    made_from = collections.defaultdict(list)
    key = lambda r: (r["fibre_product"]["almost_simple"], *r["fibre_product"]["R"])
    for r in data["fibre_products"]:
        made_from[key(r)].append(r["id"])
    for r in data["fibre_products"]:
        write(f"fs/{r['id']}.html", fibre_entry(r, papers, links.entry(r), made_from[key(r)]))
    for i, copy in data["removed"].items():
        write(f"fs/{i}.html", removed_entry(i, copy))


def main():
    source = CATALOGUE / "fusion_systems.json"
    if not source.exists():
        sys.exit(f"{source} not found: run tools/build_catalogue.py first")
    data = json.loads(source.read_text(encoding="utf-8"))
    records, coverage, papers = data["fusion_systems"], data["coverage"], data["papers"]
    extra, built, named, found = (data[k] for k in ("paper_systems", "product_systems", "named_systems", "search_systems"))
    small, small_orders, listed = data["small_systems"], data["small_orders"], data["list_systems"]
    products, fibres = data["other_products"], data["fibre_products"]
    later = extra + built + named + found + listed
    library = sorted(records + later + small + products + fibres, key=lambda r: (r["order"], r["index"]))      # the pages count all of these
    links = Links(data, library)
    count_library(coverage, library)
    entries, complete = {r["id"]: r for r in library}, {o["order"] for o in small_orders}
    if sum(r["order"] not in complete and r["essentials"] != [] and not all(x and x["essentials"] for x in indecomposable(r, entries)) for r in library) != OLD_PRODUCTS:
        sys.exit("The direct products do not follow the rule in tools/other_products.py")

    (OUT / "fs").mkdir(parents=True, exist_ok=True)
    (OUT / "data").mkdir(exist_ok=True)
    write_entries(data, links)
    write("index.html", overview(records, library, coverage))
    write("browse.html", browse(library, data["families"]))
    write("about.html", about(records, library, coverage, data["removed"], papers, extra, built, named, found, listed, small, products, fibres))
    write("methods.html", methods(records, library, coverage, data["removed"], papers, extra, built, named, found, listed, small, products, fibres, data["product_counts"], data["punctured"]))
    write("small-orders.html", small_orders_page(records, papers, small, small_orders, extra))
    write("404.html", missing())
    write("families.html", family_page(data["families"], entries, papers))
    write("references.html", reference_page(library, papers, misprints()))
    write("catalogue.js", browse_data(records, later + small + products + fibres, data["families"], data["punctured"]))
    write("data/totals.json", totals(records, library, coverage))
    for name in ("style.css", "browse.js", "icon.svg", "geist.woff2", "geist-licence.txt"):
        shutil.copyfile(ASSETS / name, OUT / name)
    for name in ("fusion_systems.json", "fusion_systems.sqlite"):
        shutil.copyfile(CATALOGUE / name, OUT / "data" / name)
    print(f"Wrote {len(library):,} entries to {OUT}/, {len(library) - len(records):,} of them added later")


if __name__ == "__main__":
    main()
