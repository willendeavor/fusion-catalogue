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

from references import misprints
from site_entries import built_entry, entry, named_entry, paper_entry, removed_entry, small_entry
from site_pages import about, browse, methods, missing, overview, reference_page, small_orders_page
from site_text import paper_label, shape_html

CATALOGUE = Path("catalogue")
ASSETS = Path(__file__).parent / "site_assets"
OUT = Path("site")


def find_twins(records):
    """For each system, the others that agree with it in every listed property and could not be compared with it.

    All other such pairs were compared in GAP, and only DUPLICATES in build_catalogue.py are isomorphic: pairs on one
    copy of S by a search for an isomorphism, or by the structure of Out_F(E), and direct products by their factors.
    Systems matched to different rows of a paper's table are different.
    """
    unsound = {r["id"] for r in records if r["status"] in ("damaged", "suspect")}
    alike = collections.defaultdict(list)
    for r in records:
        alike[json.dumps([r["group"], r["out_S"], sorted(map(json.dumps, r["essentials"])),
                          r["core_order"], r["focal_order"], r["constrained"],
                          [x["place"] for x in r["references"] if x["about"] == "system"]])].append(r["id"])
    pairs = {i: [x for x in ids if x != i and (i in unsound or x in unsound)] for ids in alike.values() for i in ids}
    return {i: others for i, others in pairs.items() if others}


def browse_data(records, extra):
    names = {}
    position = lambda name: names.setdefault(name, len(names))
    rows = [[r["order"], r["index"], r["p"], r["n"], position(r["group"]["name"]),
             r["group"]["small_group_id"][1] if r["group"]["small_group_id"] else 0,
             [position(e["name"]) for e in r["essentials"]], r["out_S"]["order"], r["core_order"], r["focal_order"],
             int(r["almost_reduced"]), r["realisation"], position(r["fusion_group"]) if r["fusion_group"] else -1,
             2 if r["computed_factors"] else int(r["factors"] is not None), {"ok": 0, "restored": 0, "damaged": 1}.get(r["status"], 2)] for r in records]
    rows += [[r["order"], r["index"], r["p"], r["n"], position(r["group"]["name"]), r["group"]["small_group_id"][1] if r["group"]["small_group_id"] else 0,
              [position(e["name"] or f"order {e['order']}") for e in r["essentials"]], r["out_S"]["order"], r.get("core_order", 1), r.get("focal_order", r["order"]), int(r["almost_reduced"]),
              r["realisation"], position(r["fusion_group"]) if r["fusion_group"] else -1, 2 if r.get("computed_factors") else int(bool(r.get("factors"))), 0,
              [r["id"], r.get("label") or r["fusion_group"] or " x ".join(r.get("inside", [])), paper_label(r),
               "products" if "inside" in r else "groups" if "same_for" in r else "small" if "reduction" in r else "paper"]] for r in extra]
    data = {"names": [[n, shape_html(n)] for n in names], "rows": rows}
    return "const CATALOGUE = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n"


class Links:
    """The systems that an entry links to: those on the same group, and the products that it is a factor of."""

    def __init__(self, data):
        self.records, self.removed = data["fusion_systems"], data["removed"]
        self.twins = find_twins(self.records)
        self.replaced = {copy: i for i, copy in self.removed.items()}
        self.copies = {r["duplicate_of"]: r["id"] for r in self.records if r["duplicate_of"]}
        self.on_group, self.products, self.computed_products, self.added, self.built_on, self.small, self.small_products = (
            collections.defaultdict(list) for _ in range(7))
        for r in self.records:
            if r["group"]["small_group_id"]:
                self.on_group[tuple(r["group"]["small_group_id"])].append(r["id"])
            for f in sorted(set(r["factors"] or [])):
                self.products[f].append(r["id"])
            for f in sorted({f["system"] for f in r["computed_factors"] or []} - {None}):
                self.computed_products[f].append(r["id"])
        for r in data["paper_systems"]:
            self.added[tuple(r["group"]["small_group_id"])].append(r)
        for r in data["product_systems"]:     # most products in the database have no SmallGroup ID, so these go by the name of S
            self.added[r["order"], r["group"]["name"]].append(r)
            for f in set(r["inside"]):
                self.built_on[f].append(r)
        for r in data["named_systems"]:
            self.added[r["order"], r["group"]["name"]].append(r)

        for r in data["small_systems"]:
            self.small[tuple(r["group"]["small_group_id"])].append(r)
            for f in sorted({f["system"] for f in r["computed_factors"] or []} - {None}):
                self.small_products[f].append(r)

    def entry(self, k):
        """What the page of the k-th record of the original database links to."""
        r = self.records[k]
        i, small, name = r["id"], tuple(r["group"]["small_group_id"] or ()), (r["order"], r["group"]["name"])
        near = [self.records[j]["id"] if 0 <= j < len(self.records) and self.records[j]["order"] == r["order"] else None for j in (k - 1, k + 1)]
        return SimpleNamespace(
            neighbours=near, same_group=[x for x in self.on_group.get(small, []) if x != i],
            added=self.added.get(small, []) + self.added.get(name, []) if r["almost_reduced"] else [],
            small=self.small.get(small, []), small_products=self.small_products[i],
            products=self.products[i], computed_products=self.computed_products[i], built_on=self.built_on[i],
            twins=self.twins.get(i, []), replaces=self.replaced.get(i), copy=self.copies.get(i))

    def others(self, r, key):
        """The other systems on the group of r that were added later. Direct products can have groups of the same name that
        are not isomorphic, and then the direct factors of the groups tell them apart."""
        return [x for x in self.added[key] if x is not r and x["group"].get("direct_factors") == r["group"].get("direct_factors")]


def write(name, text):
    (OUT / name).write_text(text, encoding="utf-8", newline="\n")


def write_entries(data, links):
    records, papers = data["fusion_systems"], data["papers"]
    by_id = {r["id"]: r for r in records}
    for k, r in enumerate(records):
        write(f"fs/{r['id']}.html", entry(r, by_id, papers, links.entry(k)))
    for r in data["paper_systems"]:
        key = tuple(r["group"]["small_group_id"])
        write(f"fs/{r['id']}.html", paper_entry(r, papers, links.others(r, key), links.on_group[key]))
    for r in data["product_systems"]:
        write(f"fs/{r['id']}.html", built_entry(r, papers, links.others(r, (r["order"], r["group"]["name"])), by_id))
    for r in data["named_systems"]:
        in_library = [x["id"] for x in records if x["order"] == r["order"] and x["almost_reduced"] and x["group"]["name"] == r["group"]["name"]]
        write(f"fs/{r['id']}.html", named_entry(r, papers, links.others(r, (r["order"], r["group"]["name"])), in_library))
    for r in data["small_systems"]:
        key = tuple(r["group"]["small_group_id"])
        write(f"fs/{r['id']}.html", small_entry(r, papers, [x for x in links.small[key] if x is not r], links.on_group[key], links.small_products[r["id"]]))
    for i, copy in data["removed"].items():
        write(f"fs/{i}.html", removed_entry(i, copy))


def main():
    source = CATALOGUE / "fusion_systems.json"
    if not source.exists():
        sys.exit(f"{source} not found: run tools/build_catalogue.py first")
    data = json.loads(source.read_text(encoding="utf-8"))
    records, coverage, papers = data["fusion_systems"], data["coverage"], data["papers"]
    extra, built, named = (data[k] for k in ("paper_systems", "product_systems", "named_systems"))
    small, small_orders = data["small_systems"], data["small_orders"]
    later, links = extra + built + named, Links(data)

    (OUT / "fs").mkdir(parents=True, exist_ok=True)
    (OUT / "data").mkdir(exist_ok=True)
    write_entries(data, links)
    write("index.html", overview(records, coverage, later, small))
    write("browse.html", browse(records, later + small))
    write("about.html", about(records, coverage, data["removed"], papers, extra, built, named, small))
    write("methods.html", methods(records, coverage, links.twins, data["removed"], papers, extra, built, named, small))
    write("small-orders.html", small_orders_page(records, papers, small, small_orders))
    write("404.html", missing())
    write("references.html", reference_page(records, papers, misprints(), extra, named))
    write("catalogue.js", browse_data(records, later + small))
    for name in ("style.css", "browse.js", "icon.svg", "geist.woff2", "geist-licence.txt"):
        shutil.copyfile(ASSETS / name, OUT / name)
    for name in ("fusion_systems.json", "fusion_systems.sqlite"):
        shutil.copyfile(CATALOGUE / name, OUT / "data" / name)
    print(f"Wrote {len(records):,} entries and {len(later) + len(small)} added later to {OUT}/")


if __name__ == "__main__":
    main()
