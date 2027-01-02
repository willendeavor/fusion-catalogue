# The pages that are not about one system.

import collections
import html
import json
import re
import sys
from math import comb, log

import corrections
import fibre_products
import literature
from build_catalogue import RECOVERED, VERSION, YEAR
from paper_systems import MISPRINT
from simplicity import FROM_PAPERS, FROM_SUBGROUP
from small_systems import ALMOST_REDUCED_FROM, COUNTED_BY_THEORY, NOT_FINISHED, NOT_REACHED_FROM, PARTIAL
from site_text import (
    AUT_S, CORE, FOCAL, FUSION, HYPERFOCAL, MAGMA, ORIGINAL, OUT_S, REDUCTION, REPO, RESIDUAL, cite, family_name, family_text, group, factor_kind, id_list,
    math, page, paper_label, paper_list, plural, power, typeset)


def missing():
    """The page for addresses that do not exist. The host shows it at any address, so its links are set by a script."""
    text = page("Page not found – Small Fusion Systems", """
<h1>Page not found</h1>
<p class="lead">There is no page at this address. IDs look like 27.1: the order of <i>S</i>, a dot, then an index.</p>
<p><a href="browse.html">Search the catalogue</a></p>""", description="Page not found.")
    fix = '<script>document.write(`<base href="${location.pathname.split("/fs/")[0].replace(/[^/]*$/, m => location.pathname.includes("/fs/") ? m + "/" : "")}">`)</script>'
    return text.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n' + fix)


def overview(records, library, coverage):
    kinds = [       # the choices above the table: the key, the value of the filter on the Browse page, the button and the words for links
        ("total", "", "All", ""), ("almost_reduced", "1", "Almost reduced", "almost reduced "),
        ("reduced", "2", "Reduced", "reduced "), ("simple", "3", "Simple", "simple ")]
    counts = {(c["p"], c["n"]): [c["library"][key] for key, *_ in kinds] for c in coverage}
    count = {order: numbers[0] for order, numbers in counts.items()}
    primes, exponents = sorted({p for p, _ in count}), sorted({n for _, n in count})
    most = max(count.values())
    rows = []
    for n in exponents:
        row = f"<th scope=row><i>p</i><sup>{n}</sup></th>"
        for p in primes:
            c = count.get((p, n))
            shade = round(100 * log(c) / log(most)) if c else 0     # by logarithm, so that 5 and 1,318 can both be seen
            row += (f'<td style="--shade: {shade}%" data-counts="{" ".join(map(str, counts[p, n]))}"><a href="browse.html?p={p}&amp;n={n}" aria-label="Order {p}^{n}: {plural(c, "fusion system")}">'
                    f'<span class="total">{c:,}</span></a></td>' if c else '<td class="none">–</td>')
        rows.append(f"<tr>{row}</tr>")
    choices = "".join(
        f'<label><input type="radio" name="show" value="{key.replace("_", "-")}"{" checked" if key == "total" else ""}>'
        f'<span>{text} <b>{sum(numbers[k] for numbers in counts.values()):,}</b></span></label>' for k, (key, _, text, _) in enumerate(kinds))

    last = {c["order"]: max(r["index"] for r in library if r["order"] == c["order"]) for c in coverage}
    almost = lambda r: r["almost_reduced"]
    views = [       # each has to be what the link shows on the Browse page
        (almost, "reduced=1", "Almost reduced fusion systems"),
        (lambda r: r["reduced"], "reduced=2", "Reduced fusion systems"),
        (lambda r: r["simple"], "reduced=3", "Simple fusion systems"),
        (lambda r: almost(r) and r["realisation"] == "named", "reduced=1&real=named", "Almost reduced fusion systems with a named finite group"),
        (lambda r: almost(r) and r["realisation"] == "exotic", "reduced=1&real=exotic", "Almost reduced exotic fusion systems"),
        (lambda r: almost(r) and r["realisation"] == "unknown" and not factor_kind(r), "reduced=1&real=unknown&factors=no",
         "Almost reduced fusion systems with no recorded factors, not known here to be exotic or not"),
        (lambda r: factor_kind(r) == 1, "factors=yes", "Direct products of smaller fusion systems"),
        (lambda r: factor_kind(r) == 2, "factors=computed", "More direct products, calculated with FusionConstructions"),
        (lambda r: not r["essentials"], "classes=0", "Fusion systems with no essential subgroups"),
    ]
    views = [(sum(map(bool, map(shown, library))), "browse.html?" + query, text) for shown, query, text in views]
    items = "".join(f'<li><b>{n:,}</b><a href="{html.escape(url)}">{text}</a></li>' for n, url, text in views if n)
    return page("Small Fusion Systems", f"""
<h1>Small Fusion Systems</h1>
<p class="lead">A catalogue of {len(library):,} saturated fusion systems on small {math("<i>p</i>")}-groups, with their essential subgroups, automisers and basic properties.</p>
<form class="jump" id="jump"><label>Go to a fusion system by ID, such as 27.1
<input type="text" name="id" inputmode="decimal" autocomplete="off" required pattern="\\s*\\d+\\.\\d+\\s*" title="An ID is the order of S, a dot, then an index: 27.1"></label><button>Open</button></form>
<h2>Fusion systems by order of <i>S</i></h2>
<p class="note">Each number counts the fusion systems in the catalogue on groups of that order. All simple fusion systems are reduced (except on a group of order {math("<i>p</i>")}), and all reduced ones are almost reduced. Which ones are reduced or simple was mostly <a href="methods.html#simple">calculated with FusionConstructions</a>, a {math("GAP")} package that can determine many properties of a given fusion system. The About page has <a href="about.html#simple">those numbers in one table</a>.</p>
<fieldset class="show" id="show" hidden><legend>Fusion systems to count</legend>{choices}</fieldset>
<table class="grid" id="orders">
<thead><tr><th scope=col>|<i>S</i>|</th>{"".join(f"<th scope=col><i>p</i> = {p}</th>" for p in primes)}</tr></thead>
<tbody>{"".join(rows)}</tbody>
</table>
<p class="note">{len(records):,} of these come from the original database, the library SmallFusionSystems of the Magma package <a href="{MAGMA}">fusion-systems</a>. The other {len(library) - len(records):,} were <a href="about.html#added">added later</a>. The About page has <a href="about.html#complete">the original number for each order</a>.</p>
<p class="note">These are the fusion systems found so far, not a classification. The About page says <a href="about.html#complete">what each order is complete for</a>. <a href="small-orders.html">The smallest orders</a> are complete for fusion systems with an essential subgroup, according to a computer search.</p>
<h2>Places to start</h2>
<ul class="views">{items}</ul>
<script>
document.querySelector("#jump").addEventListener("submit", e => {{
  e.preventDefault();
  const [order, index] = e.target.elements.id.value.trim().split(".").map(Number);
  const last = {json.dumps(last)};
  location.href = index >= 1 && index <= last[order] ? `fs/${{order}}.${{index}}.html` : `browse.html?q=${{order}}.${{index}}`;
}});
(() => {{
  const kinds = {json.dumps([[key.replace("_", "-"), value, words] for key, value, _, words in kinds])};
  const show = document.querySelector("#show"), cells = [...document.querySelectorAll("#orders [data-counts]")];
  const counts = cells.map(cell => cell.dataset.counts.split(" ").map(Number));
  function update() {{
    const k = kinds.findIndex(([key]) => key === show.querySelector(":checked").value), [key, value, words] = kinds[k];
    const most = Math.max(...counts.map(numbers => numbers[k]));
    cells.forEach((cell, i) => {{
      const n = counts[i][k], link = cell.firstElementChild, url = new URLSearchParams(link.search);
      cell.style.setProperty("--shade", n ? `${{Math.round(100 * Math.log(n) / Math.log(most))}}%` : "0%");
      cell.classList.toggle("zero", !n);
      if (value) url.set("reduced", value); else url.delete("reduced");
      link.search = url;
      link.firstElementChild.textContent = n.toLocaleString("en");
      link.setAttribute("aria-label", `Order ${{url.get("p")}}^${{url.get("n")}}: ${{n.toLocaleString("en")}} ${{words}}fusion system${{n === 1 ? "" : "s"}}`);
    }});
    history.replaceState(null, "", k ? `?show=${{key}}` : location.pathname);
  }}
  const wanted = [...show.querySelectorAll("input")].find(input => input.value === new URLSearchParams(location.search).get("show"));
  if (wanted) wanted.checked = true;
  show.hidden = false;
  show.addEventListener("change", update);
  update();
}})();
</script>""", current="index.html", description=f"A catalogue of {len(library):,} saturated fusion systems on small p-groups, with their essential subgroups, automisers and basic properties.")


def browse(library, families):
    def options(values, first):
        return f'<option value="">{first}</option>' + "".join(f"<option>{v}</option>" for v in values)

    def head(key, text):
        return f'<th scope=col class="num" data-key="{key}"><button type="button">{text}</button></th>'

    classes = sorted({len(r["essentials"]) for r in library})
    return page("Browse – Small Fusion Systems", f"""
<h1>Browse</h1>
<form class="filters">
<label class="wide"><span>ID, SmallGroup ID, or name of <i>S</i>, <i>G</i> or {FUSION}</span><input type="search" name="q" placeholder="27.1, SmallGroup(27,3), He3, PSL(3,3) or RV1" autocomplete="off"></label>
<label><span><i>p</i></span><select name="p">{options(sorted({r["p"] for r in library}), "Any")}</select></label>
<label><span><i>n</i></span><select name="n">{options(sorted({r["n"] for r in library}), "Any")}</select></label>
<label>Classes of essential subgroups<select name="classes">{options(classes, "Any")}</select></label>
<label>Finite group<select name="real"><option value="">Any</option><optgroup label="A paper, or a theorem"><option value="any">From a finite group</option><option value="named">Named group</option><option value="constrained">Constrained</option><option value="product">Product</option><option value="realised">Realised, not named</option><option value="exotic">Exotic</option></optgroup><optgroup label="Calculated with FusionConstructions"><option value="exotic_by_splitting">Exotic, calculated</option><option value="realised_by_splitting">From a finite group, calculated</option></optgroup><optgroup label="By a theorem, checked by computer"><option value="exotic_by_theorem">Exotic, by a theorem</option><option value="realised_by_theorem">From a finite group, by a theorem</option></optgroup><optgroup label="From the lists of Parker and Semeraro"><option value="exotic_by_list">Exotic, by the lists</option><option value="realised_by_list">From a finite group, by the lists</option></optgroup>{'<optgroup label="Conjectural"><option value="probably_exotic">Probably exotic</option><option value="probably_realised">Probably from a finite group</option></optgroup>' if any(r["realisation"].startswith("probably") for r in library) else ""}{'<option value="unknown">Not known</option>' if any(r["realisation"] == "unknown" for r in library) else ""}</select></label>
<label>Direct factors<select name="factors"><option value="">Any</option><option value="yes">Recorded</option><option value="computed">Calculated with FusionConstructions</option><option value="no">None listed</option></select></label>
<label>Source<select name="source"><option value="">Any</option><option value="database">Original database</option><option value="later">Added later</option><option value="products">Built from direct products</option><option value="lists">Parker and Semeraro’s lists</option><option value="search">Found by a search</option><option value="paper">Parker and Semeraro’s paper</option><option value="groups">Built from finite groups</option><option value="small">Complete the smallest orders</option><option value="others">Other direct products</option><option value="almost-simple">Built from almost simple groups</option></select></label>
<label>Published family<select name="family"><option value="">Any</option>{"".join(f'<option value="{f["key"]}">{f["title"]}</option>' for f in families)}</select></label>
<label>Punctured group<select name="punctured"><option value="">Any</option><option value="yes">Exotic, with one</option><option value="no">Exotic, without one</option><option value="open">Not known</option><option value="todo">Not worked out yet</option></select></label>
<label>Reduced or simple<select name="reduced"><option value="">Any</option><option value="1">Almost reduced</option><option value="2">Reduced</option><option value="3">Simple</option></select></label>
<button type="reset">Clear</button>
</form>
<noscript><p>This page needs JavaScript. The full data can be downloaded from the <a href="about.html#data">About page</a>.</p></noscript>
<div class="bar"><p id="count" role="status"></p><div class="pager"><button type="button" data-step="-1">Previous</button><button type="button" data-step="1">Next</button></div></div>
<div class="scroll"><table class="results">
<thead><tr><th scope=col>ID</th><th scope=col><i>S</i></th><th scope=col data-key="classes"><button type="button">Essential subgroups</button></th>
{head("out", f"|{OUT_S}|")}{head("core", f"|{CORE}|")}{head("focal", f"|{FOCAL}|")}<th scope=col>Kind</th><th scope=col>Finite group</th></tr></thead>
<tbody></tbody></table></div>
<div class="bar"><span></span><div class="pager"><button type="button" data-step="-1">Previous</button><button type="button" data-step="1">Next</button></div></div>
<script src="catalogue.js"></script>
<script src="browse.js"></script>""", current="browse.html", description="Search and filter the Small Fusion Systems catalogue.")


def entry_links(records):
    return ", ".join(f'<a href="fs/{r["id"]}.html">{r["id"]}</a>' for r in records)


def duplicates_text(records):
    return [f'<a href="fs/{r["id"]}.html">{r["id"]}</a> is the same fusion system as <a href="fs/{r["duplicate_of"]}.html">{r["duplicate_of"]}</a>'
            for r in records if r["duplicate_of"]]


# What the catalogue has every one of, by order: everything with an essential subgroup, the almost reduced ones, or the reduced ones.
# 3^7 is in the paper of Parker and Semeraro, and the larger orders with "Almost reduced" are in the lists in their repository.
COMPLETE_FOR = {(p, n): "All" for p, last in ((2, 7), (3, 6), (5, 6), (7, 5)) for n in range(3, last + 1)}
COMPLETE_FOR |= {order: "Almost reduced" for order in ((3, 7), (3, 8), (3, 9), (5, 7), (5, 8), (7, 6), (7, 7))}
COMPLETE_FOR |= {order: "Reduced" for order in ((2, 8), (2, 9), (2, 10))}


def check_products(library):
    """Stop if an order in COMPLETE_FOR does not have every direct product of the smaller fusion systems of that kind."""
    for kind, test in (("Almost reduced", "almost_reduced"), ("Reduced", "reduced")):
        rows = [r for r in library if r[test] and not r.get("duplicate_of")]
        for p in {p for p, _ in COMPLETE_FOR}:
            single, products = collections.Counter(), collections.Counter()
            for r in rows:
                if r["p"] == p:
                    (products if factor_kind(r) else single)[r["n"]] += 1
            ways = [1] + [0] * max(single)      # the number of multisets of indecomposable ones, by the order of their product
            for n, count in single.items():
                ways = [sum(ways[m - k * n] * comb(count + k - 1, k) for k in range(m // n + 1)) for m in range(len(ways))]
            for (q, n), what in COMPLETE_FOR.items():
                if q == p and what in ("All", kind) and products[n] != ways[n] - single[n]:
                    sys.exit(f"{kind} direct products of order {p}^{n}: {products[n]} in the catalogue, but there are {ways[n] - single[n]}")


def coverage_rows(coverage):
    """The table on the About page with a row for each order."""
    def row(c):
        k = c["library"]
        return k["total"], c["total"], k["almost_reduced"], c["paper_almost_reduced"], k["with_group"], k["exotic"], k["products"], k["products_computed"]

    cells = lambda numbers: "".join(f'<td class="num">{f"{n:,}" if n else "–"}</td>' for n in numbers)
    totals = [sum(n or 0 for n in column) for column in zip(*map(row, coverage))]
    totals[3] = None        # the paper does not cover every order
    return "".join(f'<tr><th scope=row>{c["p"]}<sup>{c["n"]}</sup></th>{cells(row(c))}<td>{COMPLETE_FOR.get((c["p"], c["n"]), "–")}</td></tr>' for c in coverage) + (
        f"<tr><th scope=row>All</th>{cells(totals)}<td></td></tr>")


def searched_rows(coverage):
    """The table on the Methods page of how many groups of each order the original search went through."""
    return "".join(
        f'<tr><th scope=row>{c["p"]}<sup>{c["n"]}</sup></th><td class="num">{c["groups_searched"]:,}</td><td class="num">{f"{c['groups_of_order']:,}" if c["groups_of_order"] else "–"}</td></tr>'
        for c in coverage if c["groups_searched"])


def kind_rows(coverage):
    """The table on the About page of the almost reduced, reduced and simple systems of each order."""
    def cells(numbers):
        return "".join(f'<td class="num">{n:,}</td>' for n in numbers)

    kinds = ("almost_reduced", "reduced", "simple")
    return "".join(f'<tr><th scope=row><a href="browse.html?p={c["p"]}&amp;n={c["n"]}&amp;reduced=1">{c["p"]}<sup>{c["n"]}</sup></a></th>{cells(c["library"][k] for k in kinds)}</tr>' for c in coverage) + (
        f"<tr><th scope=row>All</th>{cells(sum(c['library'][k] for c in coverage) for k in kinds)}</tr>")


def status_rows(library):
    """The table on the About page of what an entry can say about a finite group."""
    status = collections.Counter(r["realisation"] for r in library)
    kinds = [
        ("A paper, or a theorem", [
            ("Named group", "named", "The entry gives a finite group that it comes from"),
            ("Constrained", "constrained", "It has a model, by the model theorem"),
            ("Product", "product", "Every recorded factor comes from a finite group"),
            ("Realised, not named", "realised", "A paper shows that there is a group, but does not name it"),
            ("Exotic", "exotic", "A paper says so, or a recorded factor is exotic")]),
        ("Calculated with FusionConstructions", [
            ("Exotic", "exotic_by_splitting", "A direct factor is exotic. The factors were calculated"),
            ("From a finite group", "realised_by_splitting", "Every direct factor comes from one. The factors were calculated")]),
        ("By a theorem, checked by computer", [
            ("Exotic", "exotic_by_theorem", "A smaller fusion system is exotic. Which one it is was calculated"),
            ("From a finite group", "realised_by_theorem", "A smaller fusion system comes from one. Which one it is was calculated")]),
        ("From the lists of Parker and Semeraro", [
            ("Exotic", "exotic_by_list", "Their lists say so. The proofs are not published yet"),
            ("From a finite group", "realised_by_list", "Their lists say so, and name a group. The proofs are not published yet")])]
    if status["probably_exotic"] or status["probably_realised"]:
        kinds.append(("Conjectural", [
            ("Probably exotic", "probably_exotic", 'Not proved. <a href="methods.html#searched">Methods</a> has the reasons'),
            ("Probably from a finite group", "probably_realised", 'Not proved. <a href="methods.html#searched">Methods</a> has the reasons')]))
    if status["unknown"] or sum(status[k] for _, rows_ in kinds for _, k, _ in rows_) != len(library):
        sys.exit("The table of statuses on the About page does not have every fusion system")
    return "".join(
        f'<tr><th scope=rowgroup colspan=3 class="kind">{title}</th></tr>' + "".join(
            f'<tr><td><a href="browse.html?real={k}">{name}</a></td><td class="num">{status[k]:,}</td><td>{why}</td></tr>' for name, k, why in rows_)
        for title, rows_ in kinds)


def about(records, library, coverage, removed, papers, extra, built, named, found, listed, small, products, fibres):
    """The About page."""
    repaired = [r for r in records if r["repaired"]]
    check_products(library)
    doubles = [r for r in records if r["duplicate_of"]]
    calculated = len(small) + len(fibres) + sum(r["computed_factors"] is not None or r["computed_indecomposable"] for r in records)
    restored = [r for r in records if r["status"] == "restored"]
    return page("About – Small Fusion Systems", f"""
<h1>About the catalogue</h1>
<p class="lead">What is known about {len(library):,} saturated fusion systems on small {math("<i>p</i>")}-groups. As the name suggests, the catalogue is designed to be used much like the SmallGroups library.</p>
<p>{len(records):,} of them come from the original database, which combined systematic searches of given groups with ad hoc additions: fusion systems of finite simple and almost simple groups, and direct products of fusion systems already found. It was made with a <a href="{MAGMA}">refactored version</a> of the Magma package that <a href="{ORIGINAL}">Chris Parker and Jason Semeraro</a> wrote for their paper <a href="references.html#PS21">“Algorithms for fusion systems with applications to <i>p</i>-groups of small order”</a>. The other {len(library) - len(records):,} were <a href="#added">added later</a>.</p>
<p>The ID 27.1 denotes the first fusion system listed for order 27, which is <code>SmallFusionSystem(27, 1)</code> in {math("GAP")} and in the original Magma library. IDs do not change.</p>

<h2>What the entries mean</h2>
<dl class="facts">
<dt>Essential subgroups</dt><dd>One representative of each {FUSION}-conjugacy class, with its automiser {math(f"Aut<sub>{FUSION}</sub>(<i>E</i>)")}.</dd>
<dt>Almost reduced</dt><dd>{math(f"{CORE} = 1")} and {math(f"<i>O</i><sup><i>p</i></sup>({FUSION}) = {FUSION}")}. The second condition is the same as {math(f"{FOCAL} = <i>S</i>")}.</dd>
<dt>Reduced</dt><dd>Almost reduced, and {math(f"{RESIDUAL} = {FUSION}")}. If only the second condition fails, the entry gives the index of {math(RESIDUAL)}, which is the index of {math(f"Aut<sub>{RESIDUAL}</sub>(<i>S</i>)")} in {math(f"Aut<sub>{FUSION}</sub>(<i>S</i>)")}.</dd>
<dt>Simple</dt><dd>{math("<i>F</i>")} has no normal subsystem other than itself and the trivial one. Reduced and simple were <a href="methods.html#simple">calculated with FusionConstructions</a>, unless the entry says otherwise.</dd>
<dt>Constrained</dt><dd>{math(CORE)} contains its own centraliser in {math("<i>S</i>")}.</dd>
<dt>Direct factors</dt><dd>The fusion systems that {FUSION} is a direct product of, or “Indecomposable” if it is not a direct product. For {calculated:,} entries this was <a href="methods.html#splittings">calculated with FusionConstructions</a>, and they say so. If {FUSION} was built as a direct product, the factors may be under Source instead.</dd>
</dl>

<h2 id="realised">Exotic, or from a finite group?</h2>
<p>{FUSION} comes from a finite group if it is the fusion system of some finite group {math("<i>G</i>")} on a Sylow subgroup {math("<i>S</i>")}. If there is no such group, {FUSION} is exotic. Not every answer here is equally certain, so each entry says what it rests on:</p>
<div class="scroll"><table>
<thead><tr><th scope=col>Status</th><th scope=col class="num">Fusion systems</th><th scope=col>What it rests on</th></tr></thead>
<tbody>{status_rows(library)}</tbody></table></div>
<p><b>Only the results from a paper or a theorem are counted as exotic or realised on this site.</b> Nobody has reviewed the others in detail. I believe the ones calculated with FusionConstructions, and the ones by a theorem, checked by computer. I have only briefly reviewed the methods behind Parker and Semeraro’s lists and the conjectures. The lists are likely to be confirmed first, when the paper with the proofs appears. If you rely on any of these, please check it first. <a href="methods.html">Methods</a> has the arguments, and what was assumed.</p>

<h2 id="complete">Is it complete?</h2>
<p><b>No. This is a record of what was found, not a classification.</b> The last column says what each order is complete for:</p>
<ul>
<li><b>All:</b> every fusion system with an essential subgroup, <b>according to a computer search</b> that is not a proof. <a href="small-orders.html">The smallest orders</a> has the numbers for each group.</li>
<li><b>Almost reduced:</b> for 3<sup>7</sup>, by <a href="references.html#PS21">Parker and Semeraro’s paper</a>. For larger orders, by the lists in <a href="references.html#PS26">their repository</a>. The proofs for those are not published yet.</li>
<li><b>Reduced:</b> by {cite(papers, "AOV17")} for 2<sup>8</sup> and 2<sup>9</sup>, and by {cite(papers, "BGLvB26")} for 2<sup>10</sup>.</li>
</ul>
<div class="scroll"><table>
<thead><tr><th scope=col>|<i>S</i>|</th><th scope=col class="num">Fusion systems</th><th scope=col class="num">In the original database</th><th scope=col class="num">Almost reduced</th><th scope=col class="num">Paper’s count</th><th scope=col class="num">Named group</th><th scope=col class="num">Exotic</th><th scope=col class="num">Products</th><th scope=col class="num">Products, calculated</th><th scope=col>Complete for</th></tr></thead>
<tbody>{coverage_rows(coverage)}</tbody></table></div>
<p>Every column counts the whole catalogue, except the one for the original database. <a href="methods.html#complete">Methods</a> says what was searched.</p>

<h2 id="simple">Reduced and simple fusion systems</h2>
<p>All simple fusion systems are reduced (except on a group of order {math("<i>p</i>")}), and all reduced ones are almost reduced. There may be more reduced or simple ones at the orders with a “–” under “Complete for” <a href="#complete">above</a>.</p>
<div class="scroll"><table>
<thead><tr><th scope=col>|<i>S</i>|</th><th scope=col class="num">Almost reduced</th><th scope=col class="num">Reduced</th><th scope=col class="num">Simple</th></tr></thead>
<tbody>{kind_rows(coverage)}</tbody></table></div>
<p>The last two columns were <a href="methods.html#simple">calculated with FusionConstructions</a>. Nobody has reviewed the calculation.</p>

<h2 id="added">Fusion systems added later</h2>
<p>{len(library) - len(records):,} fusion systems are not in the original database. The Source on each page says where it came from.</p>
<ul>
<li><b>Almost reduced ({len(extra) + len(built) + len(named) + len(found) + len(listed):,}):</b> {len(built):,} <a href="methods.html#built">built from direct products</a>, {len(listed)} <a href="methods.html#listed">from the lists in Parker and Semeraro’s repository</a>, {len(found)} <a href="methods.html#searched">found by a search</a>, {len(extra)} <a href="methods.html#paper">from Parker and Semeraro’s paper</a>, and {len(named)} <a href="methods.html#named">built from finite groups</a>.</li>
<li><b>Not almost reduced ({len(small) + len(products) + len(fibres):,}):</b> {len(small):,} <a href="small-orders.html">complete the lists for the smallest orders</a>, {len(products):,} are <a href="methods.html#products">direct products of larger orders</a>, and {len(fibres):,} of order 2<sup>8</sup> were <a href="methods.html#almost-simple">built from almost simple groups</a>.</li>
</ul>
<p>They are included in the numbers on this site, unless those are about the original database. <a href="browse.html?source=later">Browse can show or hide them</a>, and the downloads keep them apart. The {math("GAP")} library can load all of them, but the original Magma library can’t.</p>

<h2 id="problems">Known problems</h2>
<p><b>{["No", "One", "Two", "Three"][len(doubles)]} entries are duplicates:</b> {", and ".join(f'<a href="fs/{r["id"]}.html">{r["id"]}</a> is the same fusion system as <a href="fs/{r["duplicate_of"]}.html">{r["duplicate_of"]}</a>' for r in doubles)}. No other problems are known. {len(repaired) + len(restored)} of the original Magma records were damaged and have been recovered, and {len(removed)} damaged copies of other entries were removed. <a href="methods.html#damaged">How this was found</a>.</p>

<h2 id="data">Data</h2>
<p>Download everything as <a href="data/fusion_systems.json" download>JSON</a> or <a href="data/fusion_systems.sqlite" download>SQLite</a>. The <a href="{REPO}">repository</a> has generators for every fusion system, and {math("GAP")} functions to load one by its ID or find the ID of one you have.</p>

<h2 id="cite">How to cite</h2>
<p>Give the version and the IDs of the fusion systems you use, because what is known about a fusion system can change between versions:</p>
<p class="cite">Wilbur Halford, <i>Small Fusion Systems: a catalogue of saturated fusion systems on small p-groups</i>, version {VERSION}, {YEAR}. {REPO.removeprefix("https://")}</p>
<p>If an entry gives a paper or a repository for a result, please cite that too.</p>

<h2>Notation</h2>
<p>Groups are named as in Magma’s <code>GroupName</code>, which describes a group’s structure but often does not determine it, and may not be the “best” name for the group. Hover over a name to see Magma’s spelling. For the fusion systems <a href="methods.html#small">added later that are not almost reduced</a>, most names come from {math("GAP")} and are written in the same way.</p>
<dl class="facts">
<dt>{math("× &nbsp; ⋊ &nbsp; . &nbsp; ≀")}</dt><dd>Direct product, split extension, non-split or unspecified extension, wreath product</dd>
<dt>{math("C<sub>n</sub>, D<sub>n</sub>")}</dt><dd>Cyclic of order <i>n</i>, dihedral of order 2<i>n</i></dd>
<dt>{math("Q<sub>n</sub>, SD<sub>n</sub>, OD<sub>n</sub>")}</dt><dd>Generalised quaternion, semidihedral and modular 2-groups of order <i>n</i></dd>
<dt>{math("He<sub>p</sub>, F<sub>q</sub>")}</dt><dd>Heisenberg group of order <i>p</i><sup>3</sup>, Frobenius group of order <i>q</i>(<i>q</i> − 1)</dd>
<dt>{math("B(5, 6; 0, 0, 2, 0)")}</dt><dd>One of Blackburn’s <i>p</i>-groups of maximal class, here of order 5<sup>6</sup>, with the parameters used by {cite(papers, "PS21")}</dd>
<dt>{math("HN, McL, Co<sub>2</sub>, …")}</dt><dd>Sporadic simple groups, with their usual names. {math("M")} is the Monster, {math("B")} the Baby Monster and {math("Th")} the Thompson group.</dd>
<dt>{math("<sup>2</sup>A<sub>2</sub>(<i>q</i>), C<sub>2</sub>(<i>q</i>), …")}</dt><dd>Simple groups of Lie type, so {math("<sup>2</sup>A<sub>2</sub>(<i>q</i>)")} is {math("PSU<sub>3</sub>(<i>q</i>)")}. A letter with brackets is Lie type; {math("C<sub>2</sub>")} alone is cyclic.</dd>
<dt>{math("PSL, PSU, PGL, …")}</dt><dd>Linear and unitary groups, with their usual names</dd>
<dt>{math("A<sub>n</sub>, S<sub>n</sub>")}</dt><dd>Alternating and symmetric groups. {math("<i>S</i>")} alone is the <i>p</i>-group.</dd>
<dt>{math("UT<sub>4</sub>(7)")}</dt><dd>Upper unitriangular 4 × 4 matrices over the field with 7 elements</dd>
<dt>{math("He<sub>5</sub><sup>2</sup>")}</dt><dd>Direct product of two copies, here of {math("He<sub>5</sub>")}</dd>
</dl>""",
                current="about.html", description="What the entries mean, how certain they are, what is complete, and how to cite the Small Fusion Systems catalogue.")


def punctured_text(library, papers, local):
    """The section on punctured groups. local is what punctured.py found, for each exotic fusion system."""
    count = collections.Counter((x["answer"], x["because"]) for x in local.values())
    x, centraliser = math("<i>X</i>"), math(f"C<sub>{FUSION}</sub>(<i>X</i>)")
    opened = list_text([f'<a href="fs/{i}.html">{i}</a>' for i, a in local.items() if a["answer"] == "open"])
    rows = [("From a paper, which the entry names", "paper"), ("Calculated here", "calculated"), ("Direct products", "product")]
    numbers = [[count["yes", b], count["no", b], count["open", b] + count["todo", b]] for _, b in rows]
    if sum(map(sum, numbers)) != len(local):
        sys.exit("The table of punctured groups does not have every entry")
    order = {r["id"]: r["order"] for r in library}
    without = sum("exotic" in r["realisation"] and r["id"] not in local for r in library)
    weaker = sum(a["because"] == "calculated" and any(order[s] in (3 ** 8, 5 ** 7, 7 ** 6) for s in a["systems"]) for a in local.values())
    return f"""<h2 id="punctured">Punctured groups</h2>
<p>A <i>punctured group</i> for {FUSION} is a transporter system, or a locality, on all the nontrivial subgroups of {math("<i>S</i>")}, as in {cite(papers, "HLL22")}. If {FUSION} comes from a finite group, it always has one. An exotic {FUSION} may not, so {len(local):,} exotic entries say what is known. The other {without:,} say nothing, because this was not worked out for <a href="#built">extensions of direct products</a>, or for fusion systems that are neither almost reduced nor direct products.</p>
<div class="scroll"><table>
<thead><tr><th></th><th scope=col class="num">Has one</th><th scope=col class="num">Has none</th><th scope=col class="num">Not known</th></tr></thead>
<tbody>{"".join(f'<tr><th scope=row>{name}</th>{"".join(f"""<td class="num">{f"{n:,}" if n else "–"}</td>""" for n in row)}</tr>' for (name, _), row in zip(rows, numbers))}</tbody></table></div>
<p><b>Nobody has reviewed the ones calculated here.</b></p>
<p><b>How it works.</b> The calculation finds {centraliser} for every subgroup {x} of order {math("<i>p</i>")}, up to conjugation in {FUSION}. It uses two results from {cite(papers, "HLL22")}:</p>
<ul>
<li><b>If every {centraliser} is constrained, {FUSION} has a punctured group.</b> Then {FUSION} is of characteristic {math("<i>p</i>")}-type, and Theorem 2.21 applies.</li>
<li><b>If one of them is exotic, {FUSION} has none.</b> Then {math(f"N<sub>{FUSION}</sub>(<i>X</i>)")} is exotic too, and Lemma 5.1 applies. {centraliser} is exotic if {centraliser}/{x} is. In a direct product with an exotic factor, any {x} in another factor will do.</li>
</ul>
<p><b>Not known.</b> Neither result applies to {opened}. The other {count["todo", "calculated"]} have a nonabelian essential subgroup of order more than {math("<i>p</i><sup>3</sup>")}, which the calculation does not cover.</p>
<p><b>Finding {centraliser}/{x}.</b> It was looked up here by the order of the group, its SmallGroup ID if it has one, and the orders of {math(OUT_S)}, the essential subgroups and their automisers. If several entries fit, the page lists them, and all of them are exotic. For {weaker} entries the smaller one has order 3<sup>8</sup>, 5<sup>7</sup> or 7<sup>6</sup>, where only the almost reduced fusion systems are complete, so those are less certain. The calculation agrees with the papers wherever both have an answer. <code>tools/punctured.g</code> repeats it.</p>"""


def methods(records, library, coverage, removed, papers, extra, built, named, found, from_lists, small, products, fibres, product_counts, local):
    """The Methods page. status counts the whole library, and the lists of records are of the original database."""
    status = collections.Counter(r["realisation"] for r in library)
    recomputed = sum(r["flags_source"] == "recomputed" for r in records)
    repaired = [r for r in records if r["repaired"]]
    restored = [r for r in records if r["status"] == "restored"]
    again, recovered = ([r for r in restored if (r["id"] in RECOVERED) == x] for x in (False, True))
    duplicates = duplicates_text(records)
    listed, he5 = [r for r in extra if r["listed"]], math("He<sub>5</sub> × He<sub>5</sub>")
    direct = sum(r["exotic_source"] is not None for r in records) + sum(r["realisation"] == "exotic" and not r.get("factors") and not r.get("product_of") for r in library if "exotic_source" not in r)
    later_named = status["named"] - sum(r["realisation"] == "named" for r in records)
    later_theorem = {kind: sum(r["realisation"].endswith("_by_theorem") for r in rows) for kind, rows in (("built", built), ("small", small), ("products", products), ("found", found))}
    by_thm = [r for r in records if r["realisation"].endswith("_by_theorem")]
    split = [r for r in records if r["computed_factors"]]
    by_split = [r for r in records if r["realisation"].endswith("_by_splitting")]
    inherited = sum(r["computed_factors"] is None for r in by_split)
    alone = sum(bool(r["computed_indecomposable"]) for r in records)
    small_split = sum(factor_kind(r) == 2 for r in small)
    if len(by_split) != status["exotic_by_splitting"] + status["realised_by_splitting"]:
        sys.exit("Some entries with a status by their direct factors are not explained on the Methods page")
    identified = [r for r in by_thm if r["reduces_to"] or r["hyperfocal_system"]]
    corrected = [r for r in by_thm if r["id"] in corrections.CORRECTED]
    inside = [r for r in built if r.get("inside") and not r.get("factors")]
    theorem_counts = lambda rows: [sum(r["realisation"] == kind + "_by_theorem" for r in rows) for kind in ("exotic", "realised")]
    theorem_rows = [
        (f'The reduction of {FUSION}, for the <a href="#small">smallest orders</a>', small, cite(papers, "BMOR21, Lemma 1.6") + " and Corollary D"),
        (f"{math(REDUCTION)} with {math(f'<i>Q</i> = {CORE}')}, in the original database", identified, f"The same, with Lemma 1.15, and {cite(papers, 'BCGLO07, Theorem 4.3')}"),
        (f'The images of {FUSION} on two factors of {math("<i>S</i>")}, for <a href="#built">extensions of direct products</a>', inside, f"{cite(papers, 'PS21, Appendix A')}, and {cite(papers, 'BMOR21, Corollary B')}"),
        ("A direct factor that has this label itself", [r for r in by_thm if r not in identified and r not in corrected] + [r for r in built if r.get("factors")] + products, "The factors"),
        (f'{math(f"C<sub>{FUSION}</sub>(<i>X</i>)/<i>X</i>")} for a subgroup {math("<i>X</i>")} of order {math("<i>p</i>")} in {math("Z(<i>S</i>)")}, <a href="#searched">found by a search</a>', found, cite(papers, "HLL22, proof of Proposition 5.7")),
        (" and ".join(f'<a href="fs/{r["id"]}.html">{r["id"]}</a>' for r in corrected) + ", which differ from the paper that lists them", corrected, '<a href="references.html#misprints">See References</a>')]
    by_theorem = sum(r["realisation"] == "realised" and r["realised_source"] == "AOV17, Theorem B" for r in records)
    from_paper = [r for r in records if (r["fusion_group_source"] or "magma") != "magma"]
    compared = [c for c in coverage if c["paper_almost_reduced"]]
    short = [c for c in compared if c["almost_reduced"] != c["paper_almost_reduced"]]
    words = ["no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
    after = {r["group"]["small_group_id"][1] for r in records if r["order"] == 2187 and r["group"]["small_group_id"] and r["group"]["small_group_id"][1] > 961}
    # The text below states these as facts, so it has to be rewritten if they stop being true
    two = {(n, old): sum(r["order"] == n and r["reduced"] and not factor_kind(r) and not r.get("duplicate_of") for r in (records if old else library)) for n in (512, 1024) for old in (True, False)}
    if two != {(512, True): 8, (512, False): 12, (1024, True): 9, (1024, False): 13} or {c["order"] for c in compared} != {81, 243, 729, 2187, 625, 3125, 15625, 2401, 16807}:
        sys.exit("The table of what the catalogue was compared with is out of date")
    if any(r["realisation"] == "unknown" and (r["almost_reduced"] or r["p"] == 2) for r in records):
        sys.exit("Some almost reduced fusion system or 2-group is not settled: rewrite the paragraph about it")
    if any(c["library"]["almost_reduced"] != c["paper_almost_reduced"] for c in compared):
        sys.exit("Some fusion system in the paper has no entry: rewrite the paragraph about it")
    if [r["id"] for r in library if r["p"] == 2 and "exotic" in r["realisation"]] != ["1024.2", "8192.37"]:
        sys.exit("The exotic fusion systems on 2-groups have changed: rewrite the sentence about them")
    if [sum(n) for n in zip(*(theorem_counts(rows) for _, rows, _ in theorem_rows))] != [status["exotic_by_theorem"], status["realised_by_theorem"]]:
        sys.exit("Some entries with a status by a theorem are not explained on the Methods page")
    if [(c["order"], c["almost_reduced"], c["from_paper"]) for c in short] != [(5 ** 6, 60, 42)]:
        sys.exit("The comparison with the paper has changed: rewrite the paragraph about it")
    return page("Methods – Small Fusion Systems", f"""
<h1>Methods</h1>
<p class="lead">Where each kind of statement in the catalogue comes from, and what could be wrong with it. The <a href="about.html">About page</a> has the short version.</p>
<nav aria-label="On this page"><ul class="ids"><li><a href="#realised">Published results</a></li><li><a href="#splittings">Direct products</a></li><li><a href="#simple">Reduced and simple</a></li><li><a href="#by-theorem">By a theorem, checked by computer</a></li><li><a href="#punctured">Punctured groups</a></li><li><a href="#complete">Searches</a></li><li><a href="#added">Added later</a></li><li><a href="#duplicates">Duplicates</a></li><li><a href="#damaged">Damaged records</a></li><li><a href="#checks">Checks</a></li></ul></nav>

<h2 id="realised">Results from papers and theorems</h2>
<ul>
<li><b>Named group</b> ({status["named"]:,}): a finite group {math("<i>G</i>")} is known to realise the fusion system. For {status["named"] - later_named - len(from_paper):,} of them it was recorded in Magma. For {len(from_paper)} it comes from a paper, and the entry says which. The other {later_named} were <a href="#added">added later</a>, and the sections about those say where the group comes from.</li>
<li><b>Constrained</b> ({status["constrained"]:,}): no group was recorded, but a saturated constrained fusion system always has a model, by the model theorem, so it comes from a finite group.</li>
<li><b>Product</b> ({status["product"]:,}): every direct factor comes from a finite group, so the product of those groups realises the fusion system.</li>
<li><b>Realised, not named</b> ({status["realised"]:,}): a paper shows that there is a group, but does not name it. For {by_theorem:,} of these, that is a theorem of {cite(papers, "AOV17")} about every fusion system on a 2-group of order at most 2<sup>9</sup>.</li>
<li><b>Exotic</b> ({status["exotic"]:,}): a paper says that {direct:,} of these are exotic. The other {status["exotic"] - direct:,} are direct products with an exotic factor. If {math("<i>G</i>")} realised {math("<i>F</i><sub>1</sub> × <i>F</i><sub>2</sub>")}, then {math("C<sub><i>G</i></sub>(<i>S</i><sub>2</sub>)/Z(<i>S</i><sub>2</sub>)")} would realise {math("<i>F</i><sub>1</sub>")}, so one exotic factor is enough.</li>
</ul>
<p>The only exotic fusion systems here with {math("<i>p</i> = 2")} are 1024.2, the smallest Benson–Solomon fusion system Sol(3), and 8192.37, its product with 8.1. That agrees with a preprint by {cite(papers, "BGLvB26")}, who show that 1024.2 is the only one on any 2-group of order at most 2<sup>10</sup>.</p>
<p>Fusion systems were matched to the papers by {math("<i>S</i>")} and the orders of the automisers. <a href="references.html">The references</a> list every paper with the fusion systems it describes.</p>

<h2 id="splittings">Direct products calculated with FusionConstructions</h2>
<p><a href="https://github.com/willendeavor/FusionConstructions">FusionConstructions</a> is a {math("GAP")} package that was written alongside the catalogue, and it extends Parker and Semeraro’s. In December 2026 it was used to look for direct factors of the {len(split) + alone + len(small):,} fusion systems that had none recorded and are in the original database or <a href="#small">complete the smallest orders</a>. <b>No paper states these results, and nobody has reviewed them.</b></p>
<div class="scroll"><table>
<thead><tr><th></th><th scope=col class="num">Direct products</th><th scope=col class="num">Indecomposable</th></tr></thead>
<tbody><tr><th scope=row>Original database</th><td class="num">{len(split):,}</td><td class="num">{alone:,}</td></tr>
<tr><th scope=row>Added to complete the smallest orders</th><td class="num">{small_split:,}</td><td class="num">{len(small) - small_split:,}</td></tr>
<tr><th scope=row>Built from almost simple groups</th><td class="num">–</td><td class="num">{len(fibres):,}</td></tr></tbody></table></div>
<p>Magma had already recorded another {sum(r["indecomposable"] is True for r in records)} as indecomposable, all of order {power(3, 729)}.</p>
<p><b>How it works.</b> The calculation looks for two strongly closed subgroups that {math("<i>S</i>")} is the direct product of, and compares {math(f"|{OUT_S}|")} with the orders for the images of {FUSION} on those two subgroups. Each factor with essential subgroups was then matched to an entry here by an isomorphism. For the {len(split):,}, the factors also predict the orders of {math(OUT_S)}, {math(CORE)} and the essential subgroups, and these agree with Magma. An error in a stored record would still make an entry wrong.</p>
<p><b>Factors without essential subgroups.</b> These are written as a group, such as {group("C3:C2")}, and the factor is the fusion system of that group. The first part is a Sylow subgroup, and the second is isomorphic to {math(OUT_S)}.</p>
<p><b>Statuses that depend on this.</b> {status["exotic_by_splitting"]:,} entries are exotic because a factor is, and {status["realised_by_splitting"]:,} come from finite groups because every factor does. In {inherited} of these, Magma recorded the factors, but the status of a factor was calculated. They all say “calculated with FusionConstructions”, and the numbers of exotic or realised fusion systems on this site leave them out. In the downloads they are marked <code>exotic_by_splitting</code> and <code>realised_by_splitting</code>.</p>

{simple_text(coverage, papers, from_lists)}

<h2 id="by-theorem">By a theorem, checked by computer</h2>
<p>{status["exotic_by_theorem"] + status["realised_by_theorem"]:,} entries say “by a theorem, checked by computer”. The theorems are published, but each needs a related fusion system to be identified first. <b>That was done by a calculation that no paper states and nobody has reviewed.</b> So the numbers of exotic or realised fusion systems on this site leave these entries out. In the downloads they are marked <code>exotic_by_theorem</code> and <code>realised_by_theorem</code>.</p>
<div class="scroll"><table>
<thead><tr><th scope=col>What was identified</th><th scope=col class="num">Exotic</th><th scope=col class="num">From a finite group</th><th scope=col>By</th></tr></thead>
<tbody>{"".join(f'<tr><td>{what}</td>{"".join(f"""<td class="num">{f"{n:,}" if n else "–"}</td>""" for n in theorem_counts(rows))}<td>{by}</td></tr>' for what, rows, by in theorem_rows)}</tbody></table></div>
<p><b>Why {FUSION} is exotic.</b> Let {math(f"<i>Q</i> = {CORE}")}. If a group {math("<i>G</i>")} realised {FUSION}, then {math("C<sub><i>G</i></sub>(<i>Q</i>)/Z(<i>Q</i>)")} would realise {math(f"C<sub>{FUSION}</sub>(<i>Q</i>)/Z(<i>Q</i>)")}, by Lemma 1.6, and {math("O<sup><i>p</i></sup>")} of that group would realise {math(REDUCTION)}, by Lemma 1.15 and Theorem 4.3. So if either of these is exotic, {FUSION} is too. The argument for {math(f"C<sub>{FUSION}</sub>(<i>X</i>)/<i>X</i>")} is similar.</p>
<p><b>Why {FUSION} comes from a finite group.</b> By Corollary D, it does if its reduction does. By Corollary B, it does if all of its components do. Both use the classification of finite simple groups.</p>
<p>An error in a stored record or in the calculation would make an entry wrong. <code>tools/identifications.g</code> and <code>tools/centralisers.g</code> repeat the calculations for the original entries and for the {words[later_theorem["found"]]} found by a search.</p>

{punctured_text(library, papers, local)}

<h2 id="complete">What was searched</h2>
<p>The <a href="about.html#complete">About page</a> says what each order is complete for. This table has the number of groups that the original search went through:</p>
<div class="scroll"><table>
<thead><tr><th scope=col>|<i>S</i>|</th><th scope=col class="num">Groups searched</th><th scope=col class="num">Groups of that order</th></tr></thead>
<tbody>{searched_rows(coverage)}</tbody></table></div>
<p>The numbers come from the search logs. The other orders were not searched group by group.</p>
<p><b>What the original search missed.</b> For orders up to 2<sup>7</sup>, 3<sup>6</sup>, 5<sup>6</sup> and 7<sup>5</sup>, <a href="#small">the missing fusion systems have been added</a>. For larger orders, some that are not almost reduced can still be missing:</p>
<ul>
<li><b>On nonabelian groups of order at least {math("<i>p</i><sup>4</sup>")} with {math("|<i>S</i>:Z(<i>S</i>)| = <i>p</i><sup>2</sup>")}.</b> The search skipped these by mistake. The Magma package was corrected in December 2025, after the searches. Almost reduced fusion systems are not affected.</li>
<li><b>On groups that were searched only for almost reduced ones.</b> The logs do not say directly which groups these were. For order 2<sup>8</sup> it seems to have been all of them: for at least 272 groups, the search recorded nothing although there are direct products with an essential subgroup.</li>
<li><b>On SmallGroup(2187, 961).</b> The log of this search has no end, so it was probably stopped. After this group, the original database only has entries on {words[len(after)]} groups of order 3<sup>7</sup>.</li>
</ul>
<p><b>How completeness was checked.</b></p>
<div class="scroll"><table>
<thead><tr><th scope=col>Compared with</th><th scope=col>What it lists</th><th scope=col>Result</th></tr></thead>
<tbody>
<tr><td><a href="references.html#PS21">Parker and Semeraro’s paper</a></td><td>Every almost reduced fusion system for {words[len(compared)]} orders: 3<sup>4</sup> to 3<sup>7</sup>, 5<sup>4</sup> to 5<sup>6</sup>, 7<sup>4</sup> and 7<sup>5</sup></td><td>All are here. For order 5<sup>6</sup>, the original database had {short[0]["almost_reduced"]} of the {short[0]["paper_almost_reduced"]}, and the other {len(extra)} were <a href="#paper">added</a>.</td></tr>
<tr><td>A new search in December 2026, with their {math("GAP")} package</td><td>The almost reduced ones on the 15 groups of order 5<sup>6</sup> and 11 of order 3<sup>6</sup> in the paper</td><td>It found 102 and 70, as the paper does.</td></tr>
<tr><td>The lists in <a href="references.html#PS26">their repository</a></td><td>The almost reduced ones of orders 3<sup>8</sup>, 3<sup>9</sup>, 5<sup>7</sup>, 5<sup>8</sup>, 7<sup>6</sup> and 7<sup>7</sup> that are not direct products</td><td>All are here, and {sum(r["order"] != 59049 for r in from_lists)} were <a href="#listed">added from the lists</a>. The proofs are not published yet.</td></tr>
<tr><td>{cite(papers, "AOV17")}</td><td>Every reduced one on a 2-group of order at most 2<sup>9</sup> that is not a direct product</td><td>All are here. Four of the 12 of order 2<sup>9</sup> were <a href="#named">added</a>.</td></tr>
<tr><td>{cite(papers, "BGLvB26")}</td><td>The same for order 2<sup>10</sup></td><td>All 13 are here. Four were <a href="#named">added</a>.</td></tr>
</tbody></table></div>

<h2 id="added">Fusion systems added later</h2>
<p>{len(library) - len(records):,} fusion systems are not in the original database. This is where they come from:</p>
<div class="scroll"><table>
<thead><tr><th scope=col>Source</th><th scope=col class="num">Fusion systems</th><th scope=col>Orders</th></tr></thead>
<tbody>{added_rows(extra, built, named, found, from_lists, small, products, fibres)}</tbody></table></div>
<h3 id="paper">From Parker and Semeraro’s paper</h3>
<p>{len(extra)} fusion systems of order 5<sup>6</sup>, {extra[0]["id"]} to {extra[-1]["id"]}, are in {cite(papers, "PS21").replace("</a>", "’s paper</a>")} but not in the original database. We found them again with the authors’ GAP package, which also tested that they are saturated and almost reduced. Each was matched to the paper by {math("<i>S</i>")} and the orders of the automisers. Three pairs have equal orders, and were told apart by their structure.</p>
<p><b>Whether each comes from a finite group is taken from the paper, not from the search:</b></p>
<ul>
<li><b>Listed in the paper ({len(listed)}):</b> all are exotic. Labels such as {paper_label(listed[0])} are the paper’s: row 1 on SmallGroup(5<sup>6</sup>, {listed[0]["group"]["small_group_id"][1]}).</li>
<li><b>Only counted in the paper ({len(extra) - len(listed)}):</b> these are on {he5} and on a Sylow subgroup of {math("PSL<sub>3</sub>(25)")}. The paper only says that the fusion systems there correspond to classes of subgroups of outer automorphism groups. We worked out a finite group for each one from how the outer automorphisms permute the essential subgroups, and the orders this predicts agree with the fusion systems found. As a test, the same method gives all 21 fusion systems on SmallGroup(3<sup>6</sup>, 453), where the database is complete.</li>
</ul>
{built_text(built, records).replace("{BCGLO}", cite(papers, "BCGLO07")).replace("{PS26}", cite(papers, "PS26")).replace("{BMOR}", cite(papers, "BMOR21")).replace("{PS21}", cite(papers, "PS21")).replace("{HL25}", cite(papers, "HL25")).replace("{vB24}", cite(papers, "vB24")).replace("{BGLvB}", cite(papers, "BGLvB26")).replace("{Hal26}", cite(papers, "Hal26"))}
{named_text(named, papers)}
{searched_text(found, coverage, papers)}
{listed_text(from_lists, papers)}
{small_text(small, papers)}
{products_text(products, product_counts)}
{fibre_text(fibres, library)}

<h2 id="duplicates">Duplicates</h2>
<p>We compared all fusion systems in the original database that agree in every property listed here. They are all different, with {"one exception" if len(duplicates) == 1 else f"{words[len(duplicates)]} exceptions"}: {", and ".join(duplicates)}. Both IDs are kept and counted. For direct products, the comparison uses Oliver’s <a href="https://arxiv.org/abs/2103.11158">theorem</a> that a factorisation into indecomposable fusion systems is unique up to isomorphism. For the fusion systems added later, see the parts above.</p>

<h2 id="damaged">Damaged records</h2>
<p>{len(repaired) + len(restored)} records of the original database were damaged and have been recovered, and {len(removed)} damaged copies were removed. We found them with a simple test: if an automorphism of {math("<i>S</i>")} in the fusion system maps an essential subgroup to itself, then its restriction must be one of that subgroup’s own automorphisms. If this fails for every way of numbering the generators, then the file cannot describe a fusion system. Most likely, the automorphisms were attached to the wrong generators when the file was saved.</p>
<ul>
<li><b>Removed ({len(removed)}):</b> {list_text([link_page(i) for i in removed])}. These were damaged copies of almost reduced fusion systems that a later search had found again. Their IDs are not reused.</li>
<li><b>Repaired ({len(repaired)}):</b> {entry_links(repaired)}. Three were restored from an earlier version of the library, and two were rebuilt as products of their factors. A separate program checked the repairs, but they have not been loaded in Magma.</li>
<li><b>Found again ({len(again)}):</b> {entry_links(again)}. These files could not be repaired, but the later search found fusion systems with the same properties, and nothing else on these groups that was missing. So those have the same IDs in the GAP library.</li>
<li><b>Rebuilt ({len(recovered)}):</b> {entry_links(recovered)}. Some of what is in these files does not depend on how the generators are numbered, and that is enough to recover them. For all three it includes the group {math("<i>S</i> ⋊ Out<sub><i>F</i></sub>(<i>S</i>)")}. For the two of order {power(2, 1024)} it also includes a finite group with the fusion system. That is {group("2A(2,8).C2")} for both, so they are the same fusion system. For the one of order {power(3, 2187)}, a search of all fusion systems on {math("<i>S</i>")} found just one that was missing, and its {math(AUT_S)} is the one in the file.</li>
</ul>

<h2 id="checks">Checks on the data</h2>
<p>A separate program extracted the entries of the original database from the Magma files. It checked that every stored automorphism really is one, and recomputed the core and the focal subgroup of every fusion system. The results agree with Magma for all {len(records) - recomputed:,} records where its answer was stored. For the other {recomputed:,}, we use the recomputed values, and the entry says so.</p>""",
                current="methods.html", description="How the entries of the Small Fusion Systems catalogue were found and checked.")


def order_ranges(rows):
    """The orders of these fusion systems, such as 2^9 to 2^13, 3^8 and 5^7."""
    out = []
    for p in (2, 3, 5, 7):
        runs = []
        for n in sorted({r["n"] for r in rows if r["p"] == p}):
            if runs and runs[-1][-1] == n - 1:
                runs[-1].append(n)
            else:
                runs.append([n])
        for run in runs:
            out += [" to ".join(f"{p}<sup>{n}</sup>" for n in (run[0], run[-1]))] if len(run) > 2 else [f"{p}<sup>{n}</sup>" for n in run]
    return ", ".join(out)


def added_rows(extra, built, named, found, listed, small, products, fibres):
    """The table on the Methods page of where the fusion systems that were added later come from."""
    kinds = [("Almost reduced", [("Built from direct products", "built", built), ("Parker and Semeraro’s lists", "listed", listed), ("Found by a search", "searched", found),
                                 ("Parker and Semeraro’s paper", "paper", extra), ("Built from finite groups", "named", named)]),
             ("Not almost reduced", [("Complete the smallest orders", "small", small), ("Built from almost simple groups", "almost-simple", fibres), ("Other direct products", "products", products)])]
    return "".join(
        f'<tr><th scope=row>{kind}</th><td class="num"><b>{sum(len(rows) for _, _, rows in parts):,}</b></td><td></td></tr>' + "".join(
            f'<tr><td><a href="#{anchor}">{name}</a></td><td class="num">{len(rows):,}</td><td>{order_ranges(rows)}</td></tr>' for name, anchor, rows in parts)
        for kind, parts in kinds)


def built_text(built, records):
    """The part of the Methods page on these systems. records: the original database."""
    direct, others = [r for r in built if r["factors"]], [r for r in built if not r["factors"]]
    status = collections.Counter(r["realisation"] for r in others)
    he7 = [r for r in built if r["group"]["small_group_id"] == [7 ** 6, 262]]
    known = sum(r["almost_reduced"] and r["order"] == 7 ** 6 and r["group"]["name"] == "He7^2" for r in records)
    if known + len(he7) != 142:
        sys.exit("The fusion systems on He7 x He7 are not all there")
    size = lambda p, n: math(f"{p}<sup>{n}</sup>")
    number = lambda n: f'<td class="num">{f"{n:,}" if n else "–"}</td>'
    rows = "".join(f"<tr><th scope=row>{size(p, n)}</th>" + "".join(number(sum((r["p"], r["n"]) == (p, n) for r in kind)) for kind in (direct, others)) + "</tr>"
                   for p, n in sorted({(r["p"], r["n"]) for r in built}))
    if status["named"] + status["exotic_by_theorem"] + status["realised_by_theorem"] != len(others):
        sys.exit("Some fusion system built from a direct product has a status that the Methods page does not explain")
    at = lambda n: sum(r["order"] == n for r in others)
    return f"""<h3 id="built">Built from direct products</h3>
<p>{len(built):,} almost reduced fusion systems were built from pairs of smaller ones, most in December 2026 and the {at(7 ** 8)} on groups of order 7<sup>8</sup> that are not direct products in January 2027. Most of them are direct products, and the others are closely related to one:</p>
<div class="scroll"><table>
<thead><tr><th scope=col>{math("|<i>S</i>|")}</th><th scope=col class="num">Direct products</th><th scope=col class="num">Related to them</th></tr></thead>
<tbody>{rows}<tr><th scope=row>Total</th><td class="num"><b>{len(direct):,}</b></td><td class="num"><b>{len(others):,}</b></td></tr></tbody></table></div>
<p><b>Direct products.</b> Together with the ones in the original database, these are all the products of two or more almost reduced fusion systems in the catalogue that have these orders. No two are isomorphic, because a factorisation into indecomposable fusion systems is unique. Everything about a product follows from its factors, so it is exotic if one of them is.</p>
<p><b>What can still be missing.</b> A product is easy to find, but other fusion systems of the same order are not. For orders 3<sup>8</sup>, 3<sup>9</sup>, 5<sup>7</sup>, 5<sup>8</sup>, 7<sup>6</sup> and 7<sup>7</sup>, the almost reduced ones that are not products are in <a href="#listed">the lists of Parker and Semeraro</a>. For orders 2<sup>9</sup> and 2<sup>10</sup>, the reduced ones are in <a href="#complete">two papers</a>. For order 2<sup>10</sup>, Table 2 of {{BGLvB}} also has 23 groups on which every reduced fusion system is a direct product. Each of them has at least one here, and the group of 1024.6 has two. Some products, such as {next(r["id"] for r in direct if "64.31" in r["factors"])}, are almost reduced but not reduced. Neither paper lists those, so others like them may be missing. We have not searched the groups of the other orders, so <b>there are more fusion systems of those orders that are not direct products</b>.</p>
<p><b>Related to direct products.</b> If {math("<i>F</i><sub>1</sub>")} and {math("<i>F</i><sub>2</sub>")} are saturated, then so are the subsystems of {math("<i>F</i><sub>1</sub> × <i>F</i><sub>2</sub>")} of index prime to {math("<i>p</i>")}. If the two are equal and {math("<i>p</i>")} is odd, there are also fusion systems with automorphisms that swap them. For every pair that was used, we built all of these that map onto both factors. They are saturated by {{BCGLO}}, Theorems 5.4 and 5.7.</p>
<p><b>How these were checked:</b></p>
<ul>
<li><b>Saturated and almost reduced:</b> for orders 3<sup>8</sup>, 5<sup>7</sup> and 7<sup>6</sup>, a GAP package tested both. For larger orders the test for saturation takes too long. For order 3<sup>9</sup>, it was done for 25 of the {at(3 ** 9)}, on 13 of the 15 groups, and all {at(3 ** 9)} were tested to have O<sub>3</sub>(<i>F</i>) = 1 and O<sup>3</sup>(<i>F</i>) = <i>F</i>. For order 7<sup>8</sup>, all {at(7 ** 8)} passed the same two tests, and five passed a test of conditions that are necessary for saturation. The full test was too slow, so that they are saturated rests on those theorems.</li>
<li><b>Order 7<sup>8</sup>:</b> the number was first worked out from the groups {math('Out<sub><i>F</i></sub>(<i>S</i>)')}, and the construction gave the same {at(7 ** 8)}. These are all the ones inside products of two almost reduced entries. Order 7<sup>8</sup> is not complete.</li>
<li><b>Orders 3<sup>6</sup>, 3<sup>7</sup> and 5<sup>6</sup>:</b> the same method gives every fusion system that Parker and Semeraro’s paper has on He<sub>3</sub> × He<sub>3</sub> and He<sub>5</sub> × He<sub>5</sub>, and the number it has on three groups of order 3<sup>7</sup>.</li>
<li><b>Order 3<sup>9</sup>:</b> {{PS26}} have 649 fusion systems on the 17 groups of this order where we built any. These constructions give 643 of them. The other six are not built from a fusion system on each factor, and were <a href="#listed">taken from the lists</a>.</li>
<li><b>He<sub>7</sub> × He<sub>7</sub>, of order 7<sup>6</sup>:</b> the original database has {known} almost reduced fusion systems on this group. With these {len(he7)} there are {known + len(he7)}, and that is all of them. By the main theorem of {{vB24}}, and by Proposition 4.3.9 of {{Hal26}}, {math("<i>O</i><sup><i>p</i>′</sup>(<i>F</i>)")} is always a direct product here, so the construction finds every one. We calculated the number, and it is not published.</li>
</ul>
<p><b>Exotic, or from a finite group?</b> Of the {len(others)} that are not direct products, {status["named"]} are the fusion systems of a wreath product {math("<i>G</i> ≀ C<sub>2</sub>")}. For the other {status["exotic_by_theorem"] + status["realised_by_theorem"]}, this is known <a href="#by-theorem">by a theorem, checked by computer</a>: {status["exotic_by_theorem"]} are exotic, and {status["realised_by_theorem"]} come from finite groups. We identified the images {math("<i>F</i><sub>1</sub>")} and {math("<i>F</i><sub>2</sub>")} on the two factors of {math("<i>S</i>")} in GAP, by isomorphisms. If one of them is exotic then so is {math("<i>F</i>")}, by the argument at the start of Appendix A of {{PS21}}. In all the other cases every component of {math("<i>F</i>")} comes from a finite simple group, so {math("<i>F</i>")} comes from a finite group, by Corollary B of {{BMOR}}. For {math("<i>p</i>")} at least 5 it would not be enough to know that both images come from finite groups: Example 6 of {{HL25}} is exotic.</p>"""


def named_text(named, papers):
    """The part of the Methods page on these systems."""
    simple, named = [r for r in named if r["built"]], [r for r in named if not r["built"]]
    extensions = [r for r in simple if r["residual_index"] > 1]
    link = {r["id"]: f'<a href="fs/{r["id"]}.html">{r["id"]}</a>' for r in named + simple}
    count, later = collections.Counter(r["n"] for r in named), collections.Counter(r["n"] for r in simple)
    on_cyclic = [r for r in simple if r["built"] == "essential subgroups"]
    if len(extensions) != 5 or {r["residual_index"] for r in extensions} != {3} or not all(r["simple"] for r in simple if r not in extensions):
        sys.exit("The fusion systems from simple_groups.g have changed: rewrite the text about them")
    return f"""<h3 id="named">Built from finite groups</h3>
<p>{len(named)} fusion systems on 2-groups were built in December 2026: {count[9]} of order 2<sup>9</sup>, {count[10]} of order 2<sup>10</sup> and {count[12]} of order 2<sup>12</sup>. The ones of orders 2<sup>9</sup> and 2<sup>10</sup>, except {link["512.54"]}, are in Theorem 6.1 of {cite(papers, "AOV17")} or Theorem 4.1 of {cite(papers, "BGLvB26")}, and were missing from the original database. All {len(named)} were tested in GAP to be saturated and almost reduced.</p>
<ul>
<li><b>{link["512.50"]}, {link["512.51"]}, {link["1024.20"]} and {link["1024.21"]}</b> are on dihedral and semidihedral groups. They were built from their essential subgroups, because even the smallest finite groups with the ones of order 2<sup>10</sup> are large. By {cite(papers, "AOV12")}, each is the only reduced fusion system on its group.</li>
<li><b>{link["512.52"]}, {link["1024.22"]} and {link["1024.23"]}</b> were computed from HS, M<sub>24</sub> and He as permutation groups, and the stored automorphisms were then compared with those groups again. The last two are on the same group as <a href="fs/1024.17.html">1024.17</a>, the fusion system of PSL<sub>5</sub>(2), and no two of the three are isomorphic.</li>
<li><b>{link["512.53"]}</b> is the only almost reduced fusion system that a complete search found on SmallGroup(512, 58362). By Proposition 6.3 of {cite(papers, "AOV17")}, it is the fusion system of O′N. We did not compare it with that group.</li>
<li><b>{link["512.54"]}</b> is the fusion system of PSL<sub>2</sub>(7) ≀ C<sub>3</sub>, where C<sub>3</sub> permutes three copies of PSL<sub>2</sub>(7). It is on the same group as <a href="fs/512.48.html">512.48</a>, the direct product of the three. It is almost reduced but not reduced, so the paper does not list it.</li>
<li><b>{link["4096.116"]} and {link["4096.117"]}</b> are like 512.54, and come from {group("PSL(2,17)wrC3")} and {group("PSL(3,3)wrC3")}. They were built from <a href="fs/16.1.html">16.1</a> and <a href="fs/16.3.html">16.3</a>, the fusion systems of the smaller groups. Others of this kind may be missing.</li>
</ul>
<h3 id="simple-groups">Fusion systems of simple groups of orders 2<sup>11</sup> to 2<sup>13</sup></h3>
<p>{len(simple)} more were added in January 2027: {later[11]} of order 2<sup>11</sup>, {later[12]} of order 2<sup>12</sup> and {later[13]} of order 2<sup>13</sup>. {len(simple) - len(extensions)} are the fusion systems of finite simple groups, and the other {len(extensions)} come from extensions of simple groups by an automorphism of order 3. <b>These orders are not complete.</b> We have not searched their groups, so there can be others that are almost reduced. We went through the families of finite simple groups with the formulas for their orders, and every one that we found with a fusion system of these orders is here. Nobody has reviewed that list. At least one other fusion system is missing: Sol(9), the Benson–Solomon fusion system of order 2<sup>13</sup>, which is exotic.</p>
<ul>
<li><b>Computed from the group ({len(simple) - len(on_cyclic) - 1}):</b> as a check, we counted the classes of elements of 2-power order twice, and the numbers agree. The number for {math("<i>F</i>")} comes from the automisers alone. The one for the group comes from its character table, from eigenvalues, or from testing conjugacy in the group. In the first 24 simple groups, a second calculation found no essential subgroup that had been missed. In the other nine, every subgroup of {math("<i>S</i>")} that could be essential was tested.</li>
<li><b>With help from another group:</b> {list_text([link[i] for i in ("2048.66", "4096.137", "8192.201")])} are among these, but their groups are too large to compute in. For {group("PSL(4,47)")} and {group("G(2,31)")} we used {group("PSU(4,17)")} and {group("G(2,97)")}, which have the same fusion systems by {cite(papers, "BMO12, Theorem A")}. For {group("PSL(5,47)")} we used {math("<i>S</i>")} and its character of degree 5, because two embeddings of a 2-group in this group are conjugate if they have the same character. On smaller groups that have an entry, these methods gave that entry.</li>
<li><b>On dihedral and semidihedral groups ({len(on_cyclic)}):</b> {list_text([link[r["id"]] for r in on_cyclic])} were built from their essential subgroups, like the smaller ones above. By {cite(papers, "AOV12")}, each is the only reduced fusion system on its group.</li>
<li><b>{link["4096.133"]}</b>, of {group("D(4,3).C3")}, was built from {link["4096.132"]} and an automorphism of {math("<i>S</i>")} of order 3. Since {math("|Aut(<i>S</i>)|")} is 3 times a power of 2, all subgroups of order 3 of {math("Aut(<i>S</i>)")} are conjugate, and hence there is only one such extension up to isomorphism. A preprint by {cite(papers, "Str26")} uses the same argument, and shows that {list_text([link[f"4096.{k}"] for k in range(130, 134)])} are all the fusion systems with {math(f"{CORE} = 1")} on this group.</li>
<li><b>Saturation:</b> the fusion system of a finite group is always saturated, so this only tests the stored data. 17 passed the full test, and all of the nine that were added last are among them. For 20 larger ones we only tested necessary conditions, and they passed. For {link["8192.197"]}, of Suz, even that did not finish.</li>
<li><b>Other groups with the same fusion system:</b> for {sum(r["same_for"] is not None for r in simple)} of these entries, infinitely many groups give the same fusion system. Which {math("<i>q</i>")} do follows from {cite(papers, "BMO12, Theorem A")}. We worked out the conditions on {math("<i>q</i>")}, and the step from the groups in that theorem, such as {math("SL<sub><i>n</i></sub>(<i>q</i>)")}, to the simple groups, such as {math("PSL<sub><i>n</i></sub>(<i>q</i>)")}, and nobody has reviewed them.</li>
</ul>"""


def fibre_text(fibres, library):
    """The part of the Methods page on fibre_products.py."""
    G, A, L, R, Q, S = (math(f"<i>{letter}</i>") for letter in "GALRQS")
    by = {r["id"]: r for r in library}
    rows = ""
    for name, (quotient, smaller) in fibre_products.GROUPS.items():
        here, (shown, simple, extra) = [r for r in fibres if r["fibre_product"]["almost_simple"] == name], fibre_products.SHOWN[name]
        size = {r["fibre_product"]["R"][0] for r in here}
        if len(size) != 1:
            sys.exit(f"The fusion systems from {name} have groups R of several orders, or there are none")
        rows += (f'<tr><td>{group(simple)}</td><td>{group(shown)}{", with " + extra if extra else ""}</td><td class="num">{quotient}</td><td class="num">{size.pop()}</td>'
                 f'<td class="num">{len(here)}</td><td><a href="fs/{smaller}.html">{smaller}</a></td></tr>')
    whole = [r for r in fibres if r["fusion_group"]]
    return f"""<h3 id="almost-simple">Built from almost simple groups</h3>
<p>{len(fibres):,} fusion systems of order 2<sup>8</sup> were built in January 2027, on {len({tuple(r["group"]["small_group_id"]) for r in fibres})} groups {S}. None of them is almost reduced, constrained or a direct product. <b>Order 2<sup>8</sup> is not complete.</b></p>
<p><b>How they are made.</b> Let {L} be a simple group, and {A} a group between {L} and {math("Aut(<i>L</i>)")} for which {Q} = {math("<i>A</i>/<i>L</i>")} is a 2-group. Let {R} be a 2-group with a map onto {Q}. Then {G} is the group of all pairs {math("(<i>a</i>, <i>r</i>)")} in {math("<i>A</i> × <i>R</i>")} with the same image in {Q}. So {L} is a normal subgroup of {G}, and {math("<i>G</i>/<i>L</i>")} is {R}. For each {A} in the table we used every {R} that gives order 2<sup>8</sup>, and every map from {R} onto {Q}:</p>
<div class="scroll"><table>
<thead><tr><th scope=col>{L}</th><th scope=col>{A}</th><th scope=col class="num">|{Q}|</th><th scope=col class="num">|{R}|</th><th scope=col class="num">Fusion systems</th><th scope=col>Reduction</th></tr></thead>
<tbody>{rows}</tbody></table></div>
<p>Different groups can have the same fusion system. Then it has one entry, which names one of the groups. {list_text([f'<a href="fs/{r["id"]}.html">{r["id"]}</a>' for r in whole])} come from {A} itself, and are the only ones here with {math(f"{CORE} = 1")}.</p>
<p><b>What is missing:</b></p>
<ul>
<li><b>Other groups {A}.</b> The table does not have all almost simple groups that fit. For example, {group("S8")} and {math("<i>R</i> = C<sub>4</sub>")} give a fusion system of this order that is not here.</li>
<li><b>Six of the groups {G}</b> from the table, for which the calculation did not finish.</li>
<li><b>Constrained ones</b> of this kind, such as those from {group("S5")}. We left them out because we do not have all of them.</li>
<li><b>Groups with other normal subgroups,</b> such as {math("SL<sub>2</sub>(<i>q</i>)")}.</li>
</ul>
<p><b>How these were checked.</b> Each was computed from {G}, so it comes from a finite group and is saturated. The stored data passed the full test for saturation too. No two are isomorphic, and none is isomorphic to another entry. Nobody has reviewed this. <code>gap-library/fibre_products.g</code> repeats the construction.</p>"""


def searched_text(found, coverage, papers):
    """The part of the Methods page on these systems."""
    counts = ", ".join(f"{c['from_search']} of order {c['p']}<sup>{c['n']}</sup>" for c in coverage if c["from_search"])
    groups = len({r["library_group"] for r in found})
    totals = [str(c["library"]["almost_reduced"]) for c in coverage if c["from_search"]]
    second = next(r["id"] for r in found if r["status_source"] == ["GPSvB25", "Proposition 7.2"])
    psl4 = [r for r in found if r["library_group"] == "117649.773"]
    index_p = [r for r in found if r["status_source"] and r["status_source"][0] in ("Oli14", "COS17", "OR20")]
    guesses = [r for r in found if r["realisation"].startswith("probably_")]
    guessed = collections.Counter(r["realisation"] for r in guesses)
    classical = [r["id"] for r in found if r["reason"] == "classical"]
    alt18 = [r for r in found if r["library_group"] == "6561.u7"]
    polynomial = [r for r in found if r["status_source"] and r["status_source"][0] == "HLL22"]
    pearls = [r for r in found if r["status_source"] and r["status_source"][0] == "GP25"]
    return f"""<h3 id="searched">Found by a search</h3>
<p>{len(found)} fusion systems were found in December 2026 with {cite(papers, "PS26").replace("</a>", "’s")}</a> GAP package: {counts}. They are on {groups} groups. For each group, the search reported that it had found every almost reduced fusion system, and the package tested separately that each one is saturated and almost reduced. <b>We took the list of groups from Parker and Semeraro’s own work on these orders, in the same repository, and did not search any others at the time.</b></p>
<p>The repository now has complete lists for these orders, and all {len(found)} are in them. Each entry gives its number in the list. For {len(found) - len(FROM_PAPERS)} of them, GAP found an isomorphism with the one in the list. The other {len(FROM_PAPERS)}, on a Sylow subgroup of {math("PSL<sub>3</sub>(49)")}, are too large for that, so they were matched by the orders and by the action of {math(OUT_S)} on {math("<i>S</i>/Φ(<i>S</i>)")} and {math("Z(<i>S</i>)")}. We agree with the lists on which ones are exotic and which are simple. The catalogue now has {", ".join(totals[:-1])} and {totals[-1]} almost reduced fusion systems of these orders, as the lists do.</p>
<p><b>What the papers say about finite groups.</b> The groups of order 7<sup>6</sup> that are described as Sylow subgroups were compared in GAP with Sylow subgroups built from those simple groups, or recognised by their structure.</p>
<ul>
<li><b>Sylow subgroup of {math("G<sub>2</sub>(7)")}:</b> {cite(papers, "PS18")} prove that there are 29 fusion systems with {math(f"{CORE} = 1")}, of which 27 are exotic. The search found 29. We named the other two by comparing their automisers with those in {math("G<sub>2</sub>(7)")} and the Monster.</li>
<li><b>Sylow subgroups of {math("PSL<sub>3</sub>(49)")} and {math("PSU<sub>4</sub>(7)")}:</b> {cite(papers, "GPSvB25, Proposition 7.1")} and {cite(papers, "Mon20")} prove that every such fusion system comes from a finite group. An entry only names the group if the orders leave one possibility.</li>
<li><b>Sylow subgroup of {math("PSp<sub>4</sub>(9)")}:</b> {cite(papers, "GPSvB25")} describe the fusion systems on it, and say of three of those found here that they are exotic.</li>
<li><b><a href="fs/{second}.html">{second}</a>:</b> this is the second of the two exotic fusion systems of Henke and Shpectorov, described by {cite(papers, "GPSvB25, Proposition 7.2")}. The first is <a href="fs/6561.1.html">6561.1</a>. No other fusion system on that group has an automiser of a subgroup 3<sup>6</sup> with order divisible by that of {math("PSL<sub>3</sub>(4)")}.</li>
<li><b>An abelian subgroup of index {math("<i>p</i>")}:</b> on {len({r["library_group"] for r in index_p})} groups that have one, {cite(papers, "Oli14, Theorem 2.8")}, {cite(papers, "COS17, Theorem 2.8")} and {cite(papers, "OR20, Theorem 4.5")} say which reduced fusion systems are exotic. That settles {len(index_p)} fusion systems, of which {sum(r["realisation"] == "named" for r in index_p)} come from simple groups. To see which are reduced, we computed {math(f"O<sup><i>p</i>′</sup>({FUSION})")} in GAP or by hand.</li>
<li><b>Other groups of maximal class of order 5<sup>7</sup>:</b> {cite(papers, "GP25, Example 1.2")} has seven such groups, each with one fusion system that has <a href="families.html#grazian">pearls</a>. The {len(pearls)} with abelian pearls are here, and it says that they are exotic. The seventh, on SmallGroup(78125, 1308), is not almost reduced.</li>
<li><b>Clelland and Parker:</b> {len(polynomial)} are in <a href="families.html#clelland-parker">their family</a>. {cite(papers, "HLL22, Section 5.3")} say that they are exotic, and cite Clelland and Parker for it. We have not read the original proof.</li>
</ul>
<p>{list_text([link_page(r["id"]) for r in found if r["realisation"] == "exotic_by_theorem"])} are exotic <a href="#by-theorem">by a theorem, checked by computer</a>.</p>
<p id="conjectural"><b>Conjectures.</b> For another {len(guesses)}, the entry says “Probably not” ({guessed["probably_exotic"]}) or “Probably” ({guessed["probably_realised"]}). <b>These are not proved.</b> We worked them out from published theorems, and nobody has reviewed them, but {cite(papers, "PS26")} give the same answer for all of them. The reasons are:</p>
<ul>
<li><b>From {math(f"O<sup><i>p</i>′</sup>({FUSION})")}:</b> if it comes from a finite group then so does {FUSION}, by {cite(papers, "BMOR21, Corollary D")}. If it is simple and exotic, and {FUSION} comes from a finite group, then it is {math("O<sup><i>p</i>′</sup>")} of the fusion system of a simple group. By {cite(papers, "OR17, Theorem A")} that is a classical group, and {math("<i>p</i>")} is at least 5. Here that is only possible for {link_page(classical[0])} and {link_page(classical[1])}. They have the automisers of such groups, so they say “Probably”.</li>
<li><b>Sylow subgroup of {math("PSL<sub>4</sub>(7)")}:</b> there are {len(psl4)} fusion systems, and also {len(psl4)} classes of groups between {math("PSL<sub>4</sub>(7)")} and its automorphism group, with the same values of {math(f"|{OUT_S}|")}. So they say “Probably”, but we did not construct the groups.</li>
<li><b>Three groups of order 3<sup>8</sup>:</b> on these, the fusion systems whose essential subgroups all have order 3<sup>4</sup> have a strongly closed subgroup of order 3<sup>6</sup>, and no normal subsystem on it. By {cite(papers, "vB25, Theorem 3.12")} such a fusion system is exotic.</li>
<li><b>Sylow subgroup of {math("Alt(18)")}:</b> four of its {len(alt18)} fusion systems are those of {math("PSL<sub>7</sub>(4)")}, {math("Alt(18)")}, {math("Ω<sub>12</sub><sup>+</sup>(2)")} and {math("Sp<sub>12</sub>(2)")}, according to a calculation in GAP that built the groups and found an isomorphism. The fifth has the first of these as its {math("O<sup>3′</sup>")}.</li>
</ul>"""


# On how many groups one of these entries was tested to be saturated, by calculation in GAP
SATURATED_GROUPS = 74


def listed_text(listed, papers):
    """The part of the Methods page on these systems."""
    counts = collections.Counter((r["p"], r["n"]) for r in listed)
    status = collections.Counter(r["realisation"] for r in listed)
    source = cite(papers, "PS26")
    groups = len({(r["order"], r["listed_group"]) for r in listed})
    return f"""<h3 id="listed">From the lists of Parker and Semeraro</h3>
<p>{len(listed)} fusion systems were found by {source}, and are here with their agreement: {list_text([f"{k} of order {p}<sup>{n}</sup>" for (p, n), k in sorted(counts.items())])}. They are on {groups} groups. <b>The classification of the almost reduced fusion systems of these orders is their work, not ours.</b> Each entry links to their file and gives the number there. If you use one, please cite <a href="references.html#PS21">their paper</a> and <a href="references.html#PS26">their repository</a>.</p>
<ul>
<li><b>Complete orders:</b> with these, the catalogue has as many almost reduced fusion systems as their lists for orders 3<sup>8</sup>, 3<sup>9</sup>, 5<sup>7</sup>, 5<sup>8</sup>, 7<sup>6</sup> and 7<sup>7</sup>. The {counts[3, 10]} of order 3<sup>10</sup> are on one family of groups. That order is not finished, so there may be more.</li>
<li><b>Finite groups:</b> according to the lists, {status["exotic_by_list"]} are exotic and {status["realised_by_list"]} come from finite groups. The proofs are not published yet, so we do not count these with the published results.</li>
<li><b>Tests:</b> we loaded every stored entry in GAP, which checks that the maps are automorphisms and that the automisers have the right orders. For 318 it also found that {math(f"{CORE} = 1")} and {math(f"{HYPERFOCAL} = {FUSION}")}. For the two on a Sylow subgroup of {math("PSL<sub>3</sub>(27)")}, this follows from the two essential subgroups, because the automisers act irreducibly on them. The orders of all essential subgroups and their automisers agree with the lists, and so does the index of {math(RESIDUAL)} wherever it was <a href="#simple">computed here</a>.</li>
<li><b>Duplicates:</b> in January 2027 we compared those on the same group with each other, in the same way as for <a href="#small">order 5<sup>6</sup></a>. No two are isomorphic. This is our own calculation, and nobody has reviewed it.</li>
<li><b>Saturation:</b> we only tested this for one entry on each group, and the test finished on {SATURATED_GROUPS} of the {groups}.</li>
</ul>"""


def simple_text(coverage, papers, listed):
    """The part of the Methods page on reduced and simple fusion systems."""
    almost, reduced, simple = (sum(c["library"][k] for c in coverage) for k in ("almost_reduced", "reduced", "simple"))
    by_list = [r for r in listed if r["residual_source"] == "lists"]
    return f"""<h2 id="simple">Reduced and simple fusion systems</h2>
<p>{FUSION} is <i>reduced</i> if {math(f"{CORE} = 1")} and {math(f"{HYPERFOCAL} = {RESIDUAL} = {FUSION}")}, as in {cite(papers, "AOV12")}. It is <i>simple</i> if its only normal subsystems are itself and the one on the trivial group. Only almost reduced fusion systems can be reduced, and all simple ones are reduced (except on a group of order {math("<i>p</i>")}). So only the {almost:,} almost reduced ones had to be checked, in December 2026 and January 2027. {reduced:,} are reduced, and {simple:,} of those are simple. <b>Nobody has reviewed this.</b></p>
<p><b>Reduced.</b> FusionConstructions calculated {math(RESIDUAL)} and compared it with {FUSION}. If they differ, the entry gives the index. For these, the index comes from somewhere else:</p>
<div class="scroll"><table>
<thead><tr><th scope=col>Fusion systems</th><th scope=col>Where the index comes from</th></tr></thead>
<tbody>
<tr><td>{FROM_FACTORS:,} built from direct products</td><td>The factors, because {math("<i>O</i><sup><i>p</i>′</sup>(<i>F</i><sub>1</sub> × <i>F</i><sub>2</sub>) = <i>O</i><sup><i>p</i>′</sup>(<i>F</i><sub>1</sub>) × <i>O</i><sup><i>p</i>′</sup>(<i>F</i><sub>2</sub>)")} by {cite(papers, "OR17, Lemma 2.6")}. For another {BOTH_WAYS} it was found both ways, with the same result.</td></tr>
<tr><td>58 of order 7<sup>8</sup>, <a href="#built">related to direct products</a></td><td>The factors too, because {FUSION} and {math("<i>F</i><sub>1</sub> × <i>F</i><sub>2</sub>")} have the same {math(f"<i>O</i><sup><i>p</i>′</sup>")}.</td></tr>
<tr><td>{len(by_list)} <a href="#listed">from Parker and Semeraro’s lists</a></td><td>The lists, and the entries say so.</td></tr>
<tr><td>{len(FROM_PAPERS)} on a Sylow subgroup of {math("PSL<sub>3</sub>(49)")}</td><td>They were too large to calculate. Each comes from a group {math("<i>G</i>")} with {math("F*(<i>G</i>) = PSL<sub>3</sub>(49)")}, by {cite(papers, "GPSvB25, Proposition 7.1")}. The fusion system of {math("PSL<sub>3</sub>(49)")} is simple by {cite(papers, "OR17, Proposition 4.1")}, so it is {math(RESIDUAL)}.</td></tr>
<tr><td>{list_text([f'<a href="fs/{i}.html">{i}</a>' for i in FROM_SUBGROUP])}</td><td>The calculation did not finish. Each comes from a group with a simple normal subgroup of index 3. Its fusion system is also on {math("<i>S</i>")} and is reduced, so it is {math(RESIDUAL)}.</td></tr>
</tbody></table></div>
<p><b>Simple.</b> For every strongly closed subgroup {math("<i>T</i>")} of {math("<i>S</i>")}, FusionConstructions tried every possible normal subsystem on {math("<i>T</i>")}. By {cite(papers, "Cra11n, Corollary 8.2")}, such a subsystem is determined by {math("<i>T</i>")} and its automorphisms of {math("<i>T</i>")}, so there are few to try. For {sum(r["simple"] for r in by_list)} fusion systems, the lists say that they are simple. Direct products are never simple, so most of them were not tested. All {reduced - simple:,} reduced fusion systems that are not simple are direct products.</p>
<p><b>A check.</b> If {FUSION} is almost reduced and is the fusion system of a known finite simple group, then {math(RESIDUAL)} is simple, by {cite(papers, "OR17, Theorem 4.8")}. So {FUSION} is simple if it is reduced. Of the {FROM_SIMPLE_GROUPS} entries that name a simple group, {FROM_SIMPLE_GROUPS_REDUCED} are reduced, and all of those were found to be simple. The other {["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"][FROM_SIMPLE_GROUPS - FROM_SIMPLE_GROUPS_REDUCED]}, such as the fusion system of {math("A<sub>11</sub>")} at {math("<i>p</i> = 3")}, are not reduced.</p>
<p>In the downloads these are the fields <code>reduced</code>, <code>simple</code> and <code>residual_index</code>, and <code>tools/simplicity.g</code> repeats the calculation.</p>"""


# Almost reduced entries whose fusion_group is a finite simple group. All of them were compared with Theorem 4.8 of OR17
FROM_SIMPLE_GROUPS, FROM_SIMPLE_GROUPS_REDUCED = 156, 147
# Systems from direct products: those with the index taken from the factors, and those where it was also computed
FROM_FACTORS, BOTH_WAYS = 5888, 335


def partial(small):
    """Those of an order for which only some of the missing ones were added."""
    return [r for r in small if r["order"] in PARTIAL]


def small_text(small, papers):
    """The part of the Methods page on these systems."""
    constrained, split = sum(r["constrained"] for r in small), sum(r["computed_factors"] is not None for r in small)
    exotic = [r for r in small if r["realisation"] == "exotic_by_theorem"]
    realised = len(small) - constrained - len(exotic)
    links = lambda ids: ", ".join(f'<a href="fs/{i}.html">{i}</a>' for i in sorted(ids, key=lambda i: [int(x) for x in i.split(".")]))
    reductions = lambda rows: links({r["reduction"] for r in rows})
    def by_order(ids):
        """How many of them there are of each order. For lists that are too long to print."""
        n = collections.Counter(int(i.split(".")[0]) for i in ids)
        return list_text([f"{k} of order {power(next(q for q in (2, 3, 5, 7) if order % q == 0), order)}" for order, k in sorted(n.items())])
    by = lambda search: [r for r in small if r["original_search"] == search]
    skipped, reduced_only, stopped = map(by, ("skipped", "almost reduced only", "not finished"))
    not_reached = by("not reached") + by("only some")
    on = lambda number: sum(r["group"]["small_group_id"] == list(number) for r in small)
    by_theory = [g for g in COUNTED_BY_THEORY if g[0] == 128]
    theory = sum(map(on, COUNTED_BY_THEORY))
    groups = lambda rows: len({tuple(r["group"]["small_group_id"]) for r in rows})
    why = [("The original search skipped them", skipped, f"Nonabelian of order at least {math('<i>p</i><sup>4</sup>')}, with {math('|<i>S</i>:Z(<i>S</i>)| = <i>p</i><sup>2</sup>')}"),
           ("It only looked for almost reduced ones", reduced_only, " and ".join(f"Order {power(q, n)} from {listed([(n, ALMOST_REDUCED_FROM[n])])} on" for n, q in ((128, 2), (729, 3))).replace(" and Order", ", and order")),
           ("It did not finish", stopped, list_text([listed([g]) for g in NOT_FINISHED])),
           ("It did not come to them", not_reached, " and ".join(f"Order {power(q, n)} from {listed([(n, NOT_REACHED_FROM[n])])} on" for n, q in ((15625, 5), (16807, 7))).replace(" and Order", ", and order"))]
    if sum(len(rows) for _, rows, _ in why) != len(small):
        sys.exit("The table of why fusion systems were missing does not have every one")
    return f"""<h3 id="small">Fusion systems added later that are not almost reduced</h3>
<p>{len(small):,} fusion systems on {groups(small)} groups were found in December 2026: {len(small) - theory:,} with Parker and Semeraro’s GAP package, and {theory:,} by theory. They have essential subgroups but are not almost reduced, and they complete the lists for <a href="small-orders.html">the smallest orders</a>. That page also says how the lists were checked. The original search missed them for four reasons:</p>
<div class="scroll"><table>
<thead><tr><th scope=col>Why they were missing</th><th scope=col>Which groups</th><th scope=col class="num">Groups</th><th scope=col class="num">Added</th></tr></thead>
<tbody>{"".join(f'<tr><td>{reason}</td><td>{where}</td><td class="num">{groups(rows)}</td><td class="num">{len(rows):,}</td></tr>' for reason, rows, where in why)}</tbody></table></div>
<p>For {groups(by("only some"))} of the groups in the last row, the original database does have some almost reduced fusion systems.</p>
<p><b>What these lists rest on.</b> Some groups were too slow to search directly, so part of the work was done by theory or by separate calculations. Except for the count on SmallGroup(16807, 77), nobody has reviewed these. If one of them is wrong, more fusion systems could be missing on those groups, but the ones that were found would still be right.</p>
<ul>
<li><b>Order {power(2, 128)}:</b> on some groups, a few subgroups were left out of the search because a separate calculation says that they cannot be essential. The last four groups, {listed(by_theory)}, were too slow to search. Their {sum(map(on, by_theory))} fusion systems were found by theory, and built one by one.</li>
<li><b>Order {power(3, 729)}:</b> on {listed(EXCLUDED_BY_CALCULATION)}, a separate calculation says that some subgroups cannot be essential. For {listed(COUNTED_BY_THEORY_ONLY)}, the number of fusion systems was found by theory, and the original database already had that many.</li>
<li><b>Order {power(5, 3125)}:</b> the number on {listed([(3125, 72)])} comes from one search. For one kind of subgroup, it used a table of the possible automisers that we made, and checked in a second way, instead of listing them itself. We did not repeat the search, but the count by theory for order {power(7, 16807)} gives the same number here.</li>
<li><b>Order {power(5, 15625)}, the tables:</b> the search used such tables for the subgroups {math("C<sub>5</sub><sup>4</sup>")} and {math("C<sub>5</sub><sup>5</sup>")}. The one for {math("<i>E</i> = C<sub>5</sub><sup>4</sup>")} with {math("|N<sub><i>S</i></sub>(<i>E</i>):<i>E</i>| = 25")} matters for 334 of the 684 groups. On 193 others, the package finds no subgroup that could be essential, and we did not check this in another way.</li>
<li><b>Order {power(5, 15625)}, two slow groups:</b> SmallGroup(15625, 39) was too slow to search, and has none by an argument of ours. SmallGroup(15625, 38), which is {group("C5^3*He5")}, was too slow for the package as it is. Its {on((15625, 38)):,} fusion systems were found by theory and built one by one, in the same way as for order {power(7, 16807)}. A second search, which used nothing from that argument, gives the same number. It took the possible {math(f"Out<sub>{FUSION}</sub>(<i>S</i>)")} from a separate program. The two lists also agree in how often each combination of orders of {math(f"Aut<sub>{FUSION}</sub>(<i>S</i>)")} and the {math(f"Aut<sub>{FUSION}</sub>(<i>E</i>)")} occurs.</li>
<li><b>Order {power(7, 16807)}:</b> the search used such tables for the subgroups {math("C<sub>7</sub><sup>4</sup>")}. SmallGroup(16807, 77), which is {group("C7^2*He7")}, was too slow to search. Its {on((16807, 77)):,} fusion systems were found by theory and built one by one. Wilbur Halford has checked the argument that there are no others on this group, but it is not published. For seven groups on which a search finished, the same argument gives the number that was found.</li>
</ul>
<p><b>How the entries were checked.</b> We read the stored records back into GAP, which tested that every one is saturated. To make sure that there are no duplicates, each one was moved to a copy of {math("<i>S</i>")} on other generators and looked up in the library, and it only found itself. There are three exceptions, and there are no duplicates among those either:</p>
<ul>
<li><b>{link_page("128.1232")} and {link_page("128.1256")}:</b> looking them up is too slow, but their factors tell them apart from the others on the same group.</li>
<li><b>Order {power(7, 16807)}:</b> looking them up is too slow here too, so we compared the fusion systems on each group with each other. No two are isomorphic.</li>
<li><b>Order {power(5, 15625)}:</b> here we compared all the entries of this order, in January 2027. The orders of the essential subgroups and the automisers tell some apart, and the action of {math(OUT_S)} on {math("<i>S</i>")} tells apart nearly all of the others. For the last 23 pairs, Parker and Semeraro’s GAP package found that they are not isomorphic. This is our own calculation, and nobody has reviewed it.</li>
</ul>
<p>{split:,} of them are direct products and {len(small) - split:,} are indecomposable. This was <a href="#splittings">calculated with FusionConstructions</a>.</p>
<p><b>Exotic, or from a finite group?</b> The <i>reduction</i> of {FUSION} is what is left after taking {math(f"C<sub>{FUSION}</sub>(<i>Q</i>)/Z(<i>Q</i>)")} with {math(f"<i>Q</i> = {CORE}")}, and then {math("<i>O</i><sup><i>p</i></sup>")} and {math("<i>O</i><sup><i>p</i>′</sup>")} until nothing changes. It settles every one of these that is not constrained, <a href="#by-theorem">by a theorem, checked by computer</a>:</p>
<ul>
<li><b>Constrained ({constrained:,}):</b> these have a model, by the model theorem, so they come from finite groups.</li>
<li><b>From a finite group ({realised:,}):</b> the reduction is one of {reductions([r for r in small if r["realisation"] == "realised_by_theorem"])}. Those are fusion systems of finite groups, so {FUSION} comes from one too, by {cite(papers, "BMOR21, Corollary D")}.</li>
<li><b>Exotic ({len(exotic):,}):</b> {list_text([f"{sum(r['order'] == n for r in exotic):,} of order {power(p, n)}" for n, p in ((729, 3), (15625, 5), (2401, 7), (16807, 7)) if any(r["order"] == n for r in exotic)])}. Their reductions are {len({r["reduction"] for r in exotic})} exotic fusion systems in the catalogue: {by_order({r["reduction"] for r in exotic})}. In each case {math(f"C<sub>{FUSION}</sub>(<i>Q</i>)/Z(<i>Q</i>)")} is exotic too, and is one of {len({r["central"] for r in exotic})} fusion systems here. If {FUSION} came from a finite group then so would this, by {cite(papers, "BMOR21, Lemma 1.6")}.</li>
</ul>
<p>The isomorphisms were found by computer. For the direct products of order {power(5, 15625)}, they were found for the factors.</p>"""


def list_text(items):
    """a, b and c"""
    return " and ".join(filter(None, [", ".join(items[:-1]), items[-1]]))


def products_text(products, counts):
    """The part of the Methods page on other_products.py."""
    size = lambda order: next(power(p, order) for p in (2, 3, 5, 7) if order % p == 0)
    number = lambda n: '<td class="num">' + ("not counted" if n is None else f"{n:,}") + "</td>"
    rows = "".join(f'<tr><th scope=row>{math(size(c["order"]))}</th>{"".join(number(c[k]) for k in ("fitting", "fitting_listed", "others", "others_listed"))}</tr>' for c in counts)
    here = collections.Counter(r["order"] for r in products)
    orders = lambda found: list_text([size(c["order"]) for c in found])
    return f"""<h3 id="products">Which direct products are listed</h3>
<p>For <a href="small-orders.html">the smallest orders</a> every fusion system with an essential subgroup has an entry, and so does every direct product with one. For larger orders there are too many products for that, and most of them say very little. So there is a rule: <b>a direct product is only listed if each of its indecomposable factors has an essential subgroup.</b> All products of almost reduced fusion systems fit this rule.</p>
<p><b>Not every product that fits has been added.</b> For orders {orders(c for c in counts if c["fitting"] == c["fitting_listed"])}, all of them have an entry. For orders {orders(c for c in counts if c["fitting"] != c["fitting_listed"])}, and for the larger ones that are not in this table, all products of almost reduced fusion systems in the catalogue have an entry, but most of the others that fit do not:</p>
<div class="scroll"><table>
<thead><tr><th scope=col rowspan=2>|<i>S</i>|</th><th scope=colgroup colspan=2 class="num">Fit the rule</th><th scope=colgroup colspan=2 class="num">Do not fit</th></tr>
<tr><th scope=col class="num">All</th><th scope=col class="num">With an entry</th><th scope=col class="num">All</th><th scope=col class="num">With an entry</th></tr></thead>
<tbody>{rows}</tbody></table></div>
<p>These numbers only count products with an essential subgroup. They come from the lists for the smallest orders, because a factorisation into indecomposable fusion systems is unique, by a theorem of Oliver. So they are right if those lists are complete. “Not counted” means that we would need the list for a larger order.</p>
<p><b>Products that do not fit.</b> These have a factor without essential subgroups, which is the fusion system of {math("<i>T</i> ⋊ <i>K</i>")} for a {math("<i>p</i>")}-group {math("<i>T</i>")} and a group {math("<i>K</i>")} of automorphisms of {math("<i>T</i>")} of order prime to {math("<i>p</i>")}. There are many of them, and an entry would say little more than its factors do. The original database was kept whole, so {OLD_PRODUCTS} of them do have an entry. You can build any of the others with the function <code>SmallFusionProduct</code> in the <a href="{REPO}/tree/main/gap-library#direct-products-that-are-not-listed">GAP library</a>, which also has a list of factors.</p>
<p><b>Products that are not almost reduced.</b> {len(products)} of the ones that fit were built in December 2026: {list_text([f"{n} of order {size(o)}" for o, n in here.items()])}. A direct product of saturated fusion systems is saturated. We loaded each one in GAP and split it again, which gave the right factors.</p>"""


# The direct products in the original database with a factor without essential subgroups, at the orders that are not in small_orders.txt.
# build_site.py checks this number
OLD_PRODUCTS = 759


def small_orders_page(records, papers, small, orders, extra):
    """The numbers of saturated fusion systems on every group of the smallest orders. extra: those from Parker and Semeraro's paper."""
    small = [r for r in small if r["order"] not in PARTIAL]
    def total(numbers):
        """The sum, or a lower bound if some number is not known."""
        return ("at least " if None in numbers else "") + f"{sum(n or 0 for n in numbers):,}"

    def count(n):
        return "not counted" if n is None else f"{n:,}" if n else "–"

    rows, tables = "", ""
    prime = lambda order: next(q for q in (2, 3, 5, 7) if order % q == 0)
    for o in sorted(orders, key=lambda o: (prime(o["order"]), o["order"])):
        order, groups = o["order"], o["groups"]
        p = prime(order)
        name = math(power(p, order))
        had = sum(r["order"] == order and bool(r["essentials"]) and not r["duplicate_of"] for r in records)
        added = sum(r["order"] == order for r in [*small, *extra])
        some, none = [g[2] for g in groups], [g[3] for g in groups]
        if had + added != sum(some):
            sys.exit(f"The numbers for order {order} do not add up")
        rows += (f'<tr><th scope=row><a href="#order{order}">{name}</a></th><td class="num">{len(groups):,}</td><td class="num">{had:,}</td><td class="num">{f"{added:,}" if added else "–"}</td>'
                 f'<td class="num">{sum(some):,}</td><td class="num">{total(none)}</td></tr>')
        lines = "".join(
            f'<tr><td class="num">{i}</td><td>{group(g)}</td><td class="num">'
            + (f'<a href="browse.html?q=SmallGroup({order},{i})">{n}</a>' if n else "–") + f'</td><td class="num">{count(m)}</td></tr>' for i, g, n, m in groups if n or len(groups) <= LONG)
        if len(groups) > LONG:
            lines += f'<tr><td colspan=4>The other {sum(not n for n in some):,} groups have no fusion systems with essential subgroups.</td></tr>'
        tables += (f'<details id="order{order}"><summary>Order {name}: {plural(len(groups), "group")}</summary><div class="scroll"><table><thead><tr><th scope=col class="num">SmallGroup number</th>'
                   f'<th scope=col>{math("<i>S</i>")}</th><th scope=col class="num">With essential subgroups</th><th scope=col class="num">Without</th></tr></thead><tbody>{lines}</tbody></table></div></details>')
    unknown = [(o["order"], g[1]) for o in orders for g in o["groups"] if g[3] is None]
    several = [n for n, k in collections.Counter(n for n, _ in unknown).items() if k > 9]      # too many to name
    uncounted = [f"{group(g)} (order {n:,})" for n, g in unknown if n not in several] + [f"{sum(m == n for m, _ in unknown)} groups of order {power(prime(n), n)}" for n in several]
    note = (f' For {list_text(uncounted)} the count is too slow, so '
            f'{"it is" if len(unknown) == 1 else "they are"} not counted.') if unknown else ""
    by_number = [r for r in records if tuple(r["group"]["small_group_id"] or ()) in BY_NUMBER and r["essentials"]]
    skipped = [r for r in small if r["original_search"] == "skipped"]
    unreached = [r for r in small if r["original_search"] in ("not reached", "only some")]
    counted = sum(g[3] is not None and (o["order"], g[0]) not in (*FROM_SEARCH, (15625, 38)) for o in orders for g in o["groups"])
    return page("The smallest orders – Small Fusion Systems", f"""
<h1>The smallest orders</h1>
<p class="lead">How many saturated fusion systems there are on each group {math("<i>S</i>")}, for {len(orders)} small orders. They are counted up to isomorphism, according to a computer search.</p>
<div class="scroll"><table>
<thead><tr><th scope=col rowspan=2>|<i>S</i>|</th><th scope=col rowspan=2 class="num">Groups</th><th scope=colgroup colspan=3 class="num">With essential subgroups</th><th scope=col rowspan=2 class="num">Without</th></tr>
<tr><th scope=col class="num">Original database</th><th scope=col class="num">Added later</th><th scope=col class="num">Total</th></tr></thead>
<tbody>{rows}</tbody></table></div>
<p>Every one with an essential subgroup has an entry in the catalogue. <b>This is a computer search and not a proof</b>, and nobody has reviewed it. For orders {power(2, 128)}, {power(3, 729)}, {power(5, 3125)}, {power(5, 15625)} and {power(7, 16807)} it also rests on <a href="methods.html#small">arguments and calculations, nearly all of them unreviewed</a>.</p>

<h2>Why some are only counted</h2>
<p>If {FUSION} has no essential subgroups, then it is the fusion system of {math("<i>S</i> ⋊ <i>K</i>")}, where {math("<i>K</i>")} is a group of automorphisms of {math("<i>S</i>")} of order prime to {math("<i>p</i>")}. So these fusion systems correspond to the classes of such subgroups in {math("Out(<i>S</i>)")}. There are many of them, and an entry would say little more than that, so we only give the number.{note} The original database does have {sum(not r["essentials"] and r["order"] in {o["order"] for o in orders} for r in records)} of them, and those keep their entries.</p>

<h2>Why some were missing</h2>
<p>{len(small):,} of the entries at these orders are not almost reduced and were missing from the original database. {len(skipped):,} of them are on groups that the original search skipped by mistake, and the others are on groups that it did not finish, did not come to, or only searched for almost reduced fusion systems. On every other group, the original database already had the right number with essential subgroups. <a href="methods.html#small">Methods says which groups these are</a>.</p>

<h2>How the numbers were checked</h2>
<ul>
<li><b>Against the original database:</b> its search used Parker and Semeraro’s Magma package, and the new one their GAP package. The new search found every fusion system with an essential subgroup in the original database again, exactly once. Not all of them were matched one by one:
<ul>
<li>The 21 direct products on SmallGroup(15625, 240), where both factors have essential subgroups, were matched by their factors.</li>
<li>For the {len(by_number)} on {listed(BY_NUMBER)}, we know that they are saturated and that no two are isomorphic. The search finds the same number, so it finds the same ones.</li>
<li>For the groups of orders {power(2, 128)} and {power(3, 729)} on which nothing was missing, we only compared the numbers. For {listed(COUNTED_BY_THEORY_ONLY)}, the number to compare with <a href="methods.html#small">was found by theory</a> and not by a search.</li>
</ul></li>
<li><b>Without essential subgroups:</b> a separate program counted the classes of subgroups of {math("Out(<i>S</i>)")} for {counted:,} groups. The search was also run on {CHECKED:,} of those, and gives the same numbers. For {list_text([listed([g]) for g in FROM_SEARCH])}, the number comes from the search alone. For SmallGroup(15625, 38) we used another program, which gives the same numbers as before on SmallGroup(625, 12) and SmallGroup(3125, 72).</li>
<li><b>Against finite groups:</b> for orders 2<sup>3</sup>, 2<sup>4</sup>, 2<sup>5</sup>, 3<sup>3</sup> and 3<sup>4</sup>, we computed the fusion systems of many finite groups with these Sylow subgroups. Each of them is in the lists exactly once.</li>
<li><b>Essential subgroups:</b> the search starts by choosing the subgroups that could be essential. For orders 2<sup>4</sup>, 2<sup>5</sup> and 3<sup>3</sup>, and about half of the groups of order 3<sup>4</sup>, we repeated it with every centric subgroup, and it found nothing more.</li>
</ul>

<h2>Group by group</h2>
<p>Groups are numbered as in the SmallGroups library. The numbers of fusion systems with essential subgroups link to their entries.</p>
{tables}
<script>
const openOrder = () => {{ const d = location.hash && document.querySelector(location.hash); if (d) d.open = true; }};
addEventListener("hashchange", openOrder); openOrder();
</script>""", current="about.html", description="How many saturated fusion systems there are on each p-group of the smallest orders.")


# Groups for which AllFusionSystems also gave the number without essential subgroups. It is too slow for some of the abelian groups
CHECKED = 789 + 473
# The groups for which only AllFusionSystems gave that number, and those on which the original entries were tested, and then only counted by the search
FROM_SEARCH = ((3125, 72), (15625, 31), (15625, 40), (15625, 65), (15625, 92), (15625, 240), (16807, 80))
BY_NUMBER = ((3125, 61), (3125, 62))
# Groups of order 3^6 where the number rests on an argument that nobody has reviewed. There are more of order 2^7
EXCLUDED_BY_CALCULATION = ((729, 65), (729, 67), (729, 425))
COUNTED_BY_THEORY_ONLY = ((729, 290), (729, 325))


# With more groups than this, only those with an essential subgroup in some fusion system are listed
LONG = 600


def family_members(f, entries):
    """The table of a family: the name in the paper, then the entries."""
    link = lambda i: f'<a href="fs/{i}.html">{i}</a>'
    head = lambda *columns: "<thead><tr>" + "".join(f"<th scope=col{' class=num' if c[:1] == '#' else ''}>{c.lstrip('#')}</th>" for c in columns) + "</tr></thead>"
    size = lambda i: math(power(entries[i]["p"], entries[i]["order"]))
    if f["key"] == "oliver":
        a, wide = math("<i>A</i>"), lambda m: f"{'' if m['aut_A'] else 'not '}essential"
        rows = "".join(f"<tr><td>{link(m['id'])}</td><td>{size(m['id'])}</td><td class=num>{m['rank']}</td><td class=num>{m['exponent']}</td><td class=num>{format(m['aut_A'], ',') if m['aut_A'] else 'not essential'}</td>"
                       f"<td>{m['name'][6:-1] if m['aut_A'] else '–'}</td><td class=num>{m['H']}</td><td class=num>{m['B']}</td></tr>" for m in f["members"])
        table = head("Entry", math("|<i>S</i>|"), f"#Rank of {a}", f"#Exponent of {a}", "#" + math(f"|Aut<sub>{FUSION}</sub>(<i>A</i>)|"), "Case", "#Classes " + math("<i>H</i>"), "#Classes " + math("<i>B</i>"))
        return f'<details><summary>Show the {len(f["members"])} fusion systems</summary><div class="scroll"><table>{table}<tbody>{rows}</tbody></table></div></details>'
    if f["key"] == "tables":
        groups = collections.defaultdict(list)
        for m in f["members"]:
            groups[tuple(entries[m["id"]]["group"]["small_group_id"])].append((m["name"].replace(")", "").split(", ")[-1] if " or " not in m["name"] else " or ".join(x.strip(")").split(", ")[-1] for x in m["name"].split(" or ")), m["id"]))
        rows = "".join(f'<tr><td>SmallGroup({a}, {b})</td><td><ul class="ids">' + "".join(f"<li>{j}: {link(i)}</li>" for j, i in sorted(here, key=lambda x: int(x[0].split()[0]))) + "</ul></td></tr>" for (a, b), here in sorted(groups.items()))
        return f'<details><summary>Show the {len(f["members"])} fusion systems</summary><div class="scroll"><table>{head(math("<i>S</i>"), math("<i>j</i>") + ", then the entry")}<tbody>{rows}</tbody></table></div></details>'
    named = collections.defaultdict(list)
    for m in f["members"]:
        named[m["name"], entries[m["id"]]["order"], m.get("note", "")].append(m["id"])
    notes = any(note for _, _, note in named)
    rows = "".join(f'<tr><td>{math(family_name(name))}</td><td>{math(power(entries[ids[0]]["p"], order))}</td><td><ul class="ids">{"".join(f"<li>{link(i)}</li>" for i in ids)}</ul></td>'
                   + (f"<td>{family_name(note)}</td>" if notes else "") + "</tr>" for (name, order, note), ids in named.items())
    return f'<div class="scroll"><table>{head("Name in the paper", math("|<i>S</i>|"), "Entry", *(["Note"] if notes else []))}<tbody>{rows}</tbody></table></div>'


def family_page(families, entries, papers):
    """The published families, with what the papers call each fusion system."""
    every = {m["id"] for f in families for m in f["members"]}
    contents = "".join(f'<li><b>{len(f["members"])}</b> <a href="#{f["key"]}">{typeset(f["title"])}</a></li>' for f in families)
    sections = "".join(f"""
<h2 id="{f["key"]}">{typeset(f["title"])}</h2>
<p>{family_text(f["about"])}</p>
<p class="note">From {"; ".join(cite(papers, k) for k in f["papers"])}. <a href="browse.html?family={f["key"]}">Browse {"it" if len(f["members"]) == 1 else "them"}</a></p>
{family_members(f, entries)}""" for f in families)
    return page("Families – Small Fusion Systems", f"""
<h1>Families</h1>
<p class="lead">If a paper names a fusion system, this page says which entry it is.</p>
<p>It covers {len(every)} entries. An entry can be in several families, and then it has several names. You can also search for a name on the <a href="browse.html">Browse page</a>, such as <a href="browse.html?q=RV1">RV1</a> or <a href="browse.html?q=F(3^5, 2)">F(3^5, 2)</a>.</p>
<p>The names were matched by {math("<i>S</i>")}, {math(f"|{OUT_S}|")} and the orders of the essential subgroups and their automorphism groups, not by constructing isomorphisms. Where that wasn’t enough, a calculation told them apart. Nobody has reviewed the matches, so please <a href="{REPO}/issues">tell us</a> if one is wrong.</p>
<ul class="views">{contents}</ul>{sections}""", current="families.html", description="Published families of exotic fusion systems, with the name of each fusion system in the paper and its entry in the catalogue.")


def listed(groups):
    """The names of these groups in the SmallGroups library."""
    return list_text([f"SmallGroup({a}, {b})" for a, b in sorted(groups)])


def link_page(i):
    return f'<a href="fs/{i}.html">{i}</a>'


def reference_page(library, papers, misprints):
    """Every paper, with the systems and groups it is linked to."""
    order = sorted(papers, key=lambda k: (k != "PS21", re.sub(r"\b(?:[A-Z]\. )+", "", papers[k]["authors"]).lower(), re.findall(r"\b(?:19|20)\d\d\b", papers[k]["published"])[-1]))
    out, further = [], []
    cited = [k for k in order if any(x.get("evidence") == "cited" for r in library for x in r["references"] if x["paper"] == k)]
    def key(r):
        """The group of an entry. If it has no name, what about_group says: a Sylow 2-subgroup of some finite group."""
        name = r["group"]["name"]
        return tuple(r["group"].get("small_group_id") or (r["order"], r["about_group"] if (name or "").startswith("order ") and r.get("about_group") else name))

    group_text = lambda b: typeset(b[0].upper() + b[1:]) if b.startswith("a Sylow") else group(b)
    on_group = collections.Counter(key(r) for r in library if r["almost_reduced"])
    for k in order:
        p = papers[k]
        doi = p["doi_or_url"]
        links = [f'<a href="{doi}">{"GitHub" if "github.com" in doi else "Thesis"}</a>' if doi.startswith("http") else f'<a href="https://doi.org/{doi}">doi:{doi}</a>'] if doi else []
        if p["arxiv"]:
            links.append(f'<a href="https://arxiv.org/abs/{p["arxiv"]}">arXiv:{p["arxiv"]}</a>')
        systems = [r["id"] for r in library if any(x["paper"] == k and x["about"] == "system" for x in r["references"])]
        groups = {key(r) for r in library
                  if r["almost_reduced"] and any(x["paper"] == k and (x["about"] == "group" or "claim" not in x) for x in r["references"])}
        listed = f'<p>{typeset(literature.GENERAL[k])}{" Not read directly." if k in literature.UNREAD else ""}</p>' if k in literature.GENERAL else ""
        if systems:
            listed += f'<details><summary>{plural(len(systems), "fusion system")}</summary>{id_list(systems, "fs/")}</details>'
        used = [r["id"] for r in library if any(x["paper"] == k and x["about"] == "theorem" for x in r["references"])]
        if used:
            listed += f'<details><summary>Theorems used for {plural(len(used), "fusion system")}</summary>{id_list(used, "fs/")}</details>'
        listed += "" if not groups else f'<details><summary>{plural(len(groups), "group")} {math("<i>S</i>")}</summary><ul class="ids">' + "".join(
            (f'<li><a href="browse.html?q=SmallGroup({a},{b})&amp;reduced=1">SmallGroup({a}, {b})</a>' if isinstance(b, int) else f"<li>{group_text(b)}, of order {a:,}") + f": {on_group[a, b]}</li>"
            for a, b in sorted(groups, key=lambda g: (g[0], isinstance(g[1], str), g[1]))) + "</ul></details>"
        (further if k in literature.GENERAL else out).append(
            f'<li id="{k}"><p>{p["authors"]}, <cite>{typeset(p["title"])}</cite>, {p["published"]}. {", ".join(links)}</p>{listed}</li>')
    rows = "".join(f'<tr><td>Table {t}, row {n}</td><td><a href="fs/{i}.html">{i}</a></td><td>{math(what.replace("Out(", "Out<sub><i>F</i></sub>(<i>").replace(")", "</i>)"))}</td>'
                   f'<td class="num">{a:,}</td><td class="num">{b:,}</td></tr>' for t, n, i, what, a, b in misprints)
    return page("References – Small Fusion Systems", f"""
<h1>References</h1>
<p>These are the papers that describe fusion systems or groups in the catalogue. What a paper shows about a fusion system is on the page of that entry. The number after each group says how many almost reduced fusion systems the catalogue has on it.</p>
<h2>How fusion systems were matched</h2>
<p>We matched fusion systems to the papers by {math("<i>S</i>")}, {math(f"|{OUT_S}|")} and the orders of the essential subgroups and their outer automisers, not by constructing isomorphisms. The tables in {cite(papers, "PS21")} were read directly, but those in {cite(papers, "RV04")} only as they are given in {cite(papers, "KLLS19")}. For some papers on particular groups, the link and any theorem number are the ones that Parker and Semeraro give.</p>
<p>The other papers come from a literature search in December 2026. For {len(cited)} of them, we have only read papers that cite them, and the entries that link to them say so: {"; ".join(cite(papers, k) for k in cited)}. If a paper is given as the reason that a fusion system is exotic or comes from a finite group, we checked that in the paper itself.</p>
<h2>Papers about these fusion systems</h2>
<ul class="papers">{"".join(out)}</ul>
<h2 id="further">Further reading</h2>
<p>General papers, and papers that are not linked to particular entries.</p>
<ul class="papers">{"".join(further)}</ul>
<h2 id="misprints">Differences from the paper</h2>
<p>There are six places where we think that {cite(papers, "PS21").replace("</a>", "’s paper</a>")} has a misprint. In four rows of its tables, one order differs from the catalogue. In each case Sylow’s theorem, applied to the automisers in the same row, rules out the printed value.</p>
<div class="scroll"><table><thead><tr><th scope=col>Row</th><th scope=col>Fusion system</th><th scope=col>Group</th><th scope=col class="num">Order printed</th><th scope=col class="num">Order here</th></tr></thead><tbody>{rows}</tbody></table></div>
<p><b>The fifth</b> is in Table 21, row 4, which is {link_page(MISPRINT)}. The row has {math(f"Out<sub>{FUSION}</sub>(<i>A</i>) = S<sub>5</sub>")}, and prints {math("SL<sub>2</sub>(5)")} for an essential subgroup of order 25. A complete search on this group found no such fusion system. It did find one that the paper does not list, with an essential subgroup of order 125 instead, so the value was probably printed in the wrong column. A calculation supports this: {math("SL<sub>2</sub>(5)")} on a subgroup of order 25 needs an automorphism of order 4 on {math("Z(<i>S</i>)")}, but with {math("S<sub>5</sub>")} acting on {math("<i>A</i>")} only order 2 is possible.</p>
<p><b>The sixth</b> is a finite group in the same table. The paper gives {group("2A(5,4).C2")}, which it writes as {math("PSU<sub>6</sub>(4).2")}, in row 15, and no group in row 22. We think that it belongs in row 22:</p>
<ul>
<li><b>Row 22, {link_page("15625.22")}:</b> its {math(RESIDUAL)} has index 2 and is isomorphic to the fusion system of {group("2A(5,4)")}. It is also the subsystem of index 2 in the fusion system of {group("2A(5,4).C4")}. So it is the fusion system of {group("2A(5,4).C2")}.</li>
<li><b>Row 15, {link_page("15625.15")}:</b> this one is reduced, and the fusion system of {group("2A(5,4).C2")} is not. By {cite(papers, "COS17, Theorem 2.8")} it is exotic.</li>
</ul>
<p>{cite(papers, "PS26").replace("</a>", "’s lists</a>")} also have this group at number 15 and give number 22 as exotic, so we think that the lists have the same mix-up.</p>
<p>We found this by calculation with FusionConstructions, and no paper states it. So both entries say “by a theorem, checked by computer”. <code>tools/corrections.g</code> repeats the calculation.</p>""",
                current="references.html", description="Papers on the fusion systems in the catalogue, linked to the fusion systems and groups they describe.")
