# The page of each system.

import collections
import re

import corrections
from build_catalogue import RECOVERED
from paper_systems import MISPRINT
from simplicity import FROM_PAPERS, is_product
from small_systems import COUNTED_BY_THEORY, outside_brackets
from site_text import (
    AUT_S, CORE, FOCAL, FUSION, HYPERFOCAL, LIST_LIMIT, OUT_S, REDUCTION, RESIDUAL, built_label, cite, group, group_html,
    id_list, listed_html, math, page, paper_label, paper_list, plural, power, sentence, shape_html, system_name, typeset)


################################ Parts of a page ################################

E_NAME, E_ORDER = math("<i>E</i>"), math("|<i>E</i>|")
AUT_E, OUT_E = f"Aut<sub>{FUSION}</sub>(<i>E</i>)", f"Out<sub>{FUSION}</sub>(<i>E</i>)"


def facts_list(facts):
    return f'<dl class="facts">{"".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in facts)}</dl>'


def essentials_table(r, columns):
    """The table of the essential subgroups. A column is its heading, whether it holds numbers, and its text for a class E."""
    cell = lambda numbers: ' class="num"' if numbers else ""
    head = "".join(f"<th scope=col{cell(numbers)}>{title}</th>" for title, numbers, _ in columns)
    rows = "".join("<tr>" + "".join(f"<td{cell(numbers)}>{text(e)}</td>" for _, numbers, text in columns) + "</tr>" for e in r["essentials"])
    return f"""
<h2>Essential subgroups</h2>
<div class="scroll"><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>"""


def added_columns(p, no_name):
    """The columns for a system that was added later. Those have no names of automisers."""
    return [(E_NAME, False, lambda e: group(e["name"]) if e["name"] else no_name),
            (E_ORDER, True, lambda e: math(power(p, e["order"]))),
            (f"|{math(AUT_E)}|", True, lambda e: f"{e['aut_order']:,}"),
            (f"|{math(OUT_E)}|", True, lambda e: f"{e['out_order']:,}")]


def added_facts(r, s, out_s, realised, more=(), papers=None):
    """The facts about a system that was added later. All of these are almost reduced, and none is constrained."""
    g, p = r["group"], r["p"]
    return [
        (math("<i>S</i>"), s),
        (math("|Z(<i>S</i>)|, |<i>S</i>′|"), math(f"{power(p, g['centre_order'])}, {power(p, g['derived_order'])}")),
        *more,
        (math(f"|{AUT_S}|"), f"{r['out_S']['aut_order']:,}"),
        out_s,
        (math(f"|{CORE}|"), math("1")),
        (math(f"|{FOCAL}|"), math(power(p, r["order"])) + " (all of <i>S</i>)"),
        *almost_reduced_facts(r, papers),
        ("Constrained", "No"),
        ("From a finite group", realised),
    ]


def almost_reduced_facts(r, papers=None):
    """Whether F is almost reduced, reduced and simple. The last two were calculated here, unless they follow from the first."""
    if not r["almost_reduced"]:
        return [("Almost reduced", "No, so it is not reduced or simple either")]
    calculated = '. <b>Calculated with <a href="../methods.html#simple">FusionConstructions</a></b>.'
    if r["id"] in FROM_PAPERS:
        calculated = f". This follows from {cite(papers, 'GPSvB25, Proposition 7.1', '../')} and {cite(papers, 'OR17, Proposition 4.1', '../')}"
    elif r.get("residual_source") == "lists":
        calculated = f", according to the lists of {cite(papers, 'PS26', '../')}"
    if not r["reduced"]:
        reduced, simple = f"No, {math(RESIDUAL)} has index {r['residual_index']}{calculated}", "No, because it is not reduced"
    else:
        reduced, simple = f"Yes{calculated}", "No, because it is a direct product" if is_product(r) else f"Yes{calculated}"
    return [("Almost reduced", "Yes"), ("Reduced", reduced), ("Simple", simple)]


def out_s_order(r):
    return math(f"|{OUT_S}|"), f"{r['out_S']['order']:,}"


def system_list(heading, systems, show=id_list):
    """A heading and links to the first LIST_LIMIT systems, or nothing if there are none."""
    if not systems:
        return ""
    note = f'\n<p class="note">The first {LIST_LIMIT} of {len(systems):,}.</p>' if len(systems) > LIST_LIMIT else ""
    return f"\n<h2>{heading}</h2>\n{show(systems[:LIST_LIMIT])}{note}"


def related_lists(r, related):
    """The other entries that an entry links to, and the ones before and after it."""
    small, body = r["group"].get("small_group_id"), ""
    if related.same_group:
        body += f"\n<h2>Other fusion systems on this group</h2>\n{paper_list(related.same_group[:LIST_LIMIT])}"
        if len(related.same_group) > LIST_LIMIT:
            body += (f'\n<p><a href="../browse.html?q=SmallGroup({small[0]},{small[1]})">All {related.with_id} fusion systems on this group</a></p>' if small
                     else f'\n<p class="note">The first {LIST_LIMIT} of {len(related.same_group):,}.</p>')
        if "listed_in" not in r and (not small or r.get("small_group_source", "magma") != "magma"):
            body += "\n<p>Many direct products of this order have no SmallGroup ID here, so others on this group may not be listed.</p>"
    body += system_list("Products with this factor", related.products, paper_list)
    body += system_list("Products with this factor, calculated with FusionConstructions", related.computed_products, paper_list)
    body += system_list("Others built from this fusion system", related.built_on, paper_list)
    before, after = related.neighbours
    return body + '\n<nav class="step" aria-label="Neighbouring fusion systems">' + "".join(
        f'<a href="{x}.html">{text}</a>' if x else "<span></span>"
        for x, text in ((before, f"← {before}"), (after, f"{after} →"))) + "</nav>"


def link(i):
    return f'<a href="{i}.html">{i}</a>'


def warning(r, replaces, copies):
    why = '<a href="../methods.html#damaged">What this means</a>.'
    if r["duplicate_of"]:
        kind, text = "warning", f'<b>Duplicate.</b> This is the same fusion system as <a href="{r["duplicate_of"]}.html">{r["duplicate_of"]}</a>. Both IDs are kept, because both are in the Magma library. <a href="../methods.html#duplicates">How duplicates were checked</a>.'
        if r["status"] == "restored":
            text += f" The Magma file for this entry is damaged. {why}"
    elif r["status"] == "restored":
        how = "rebuilt from the undamaged part of the file" if r["id"] in RECOVERED else "found again by a later search"
        kind, text = "note", f"The Magma file for this entry is damaged. The fusion system was {how}, with the same properties as listed here. {why}"
        if copies:
            text += f' <a href="{copies}.html">{copies}</a> is the same fusion system.'
    elif r["repaired"]:
        kind, text = "note", f"The Magma file for this entry was damaged and has been repaired. {why}"
    elif replaces:
        kind, text = "note", f"{replaces} was a damaged copy of this fusion system and has been removed."
    elif copies:
        kind, text = "note", f'<a href="{copies}.html">{copies}</a> is the same fusion system.'
    else:
        return ""
    return f'\n<p class="{kind}">{text}</p>'


def product_group(r, by_id):
    """Names of groups realising each direct factor, if every one of them has a name."""
    if r["fusion_group"]:
        return [r["fusion_group"]]
    parts = [product_group(by_id[f], by_id) for f in r.get("factors") or []]
    return [x for part in parts for x in part] if parts and all(parts) else []


BY_THEOREM = 'by <a href="../methods.html#by-theorem">a theorem, checked by computer</a>'
CALCULATED = 'calculated with <a href="../methods.html#splittings">FusionConstructions</a>'


def factor_html(f):
    """A direct factor that was computed here: an entry, or a system in which S is normal."""
    if f["system"]:
        return f'<a href="{f["system"]}.html">{f["system"]}</a>'
    s, out = f["group"], f["out"]
    bracket = lambda x: f"({x})" if re.search(r"[:*.]", outside_brackets(x)) else x
    name = s if out == "1" else f"{bracket(s)}:{bracket(out)}"
    return math("(") + group(name) + math(")") if ":" in name else group(name)


def by_splitting(r, by_id):
    """Whether F comes from a finite group, for a status that depends on a splitting that was computed here."""
    link = lambda i: f'<a href="{i}.html">{i}</a>'
    names = lambda ids: " and ".join(map(link, dict.fromkeys(ids)))
    own = r["computed_factors"] is not None
    factors = [f["system"] for f in r["computed_factors"] if f["system"]] if own else r["factors"]
    status = {f: by_id[f]["realisation"] for f in factors}
    exotic = r["realisation"] == "exotic_by_splitting"
    answer = f"<b>{'No, it is exotic' if exotic else 'Yes'}, {CALCULATED}</b>. "
    if own:
        why = f"It is the direct product given above, and {names(f for f in factors if status[f] == 'exotic')} is known to be exotic" if exotic else \
            "It is the direct product given above, and all of its factors come from finite groups"
        return f"{answer}{why}."
    computed = [f for f in factors if status[f] == r["realisation"]]
    return f"{answer}That depends on its factor {names(computed)}, whose status was calculated in the same way."


def by_theorem_answer(r):
    """The start of the answer for a status that is given by a theorem and a calculation."""
    return f"<b>{'No, it is exotic' if r['realisation'] == 'exotic_by_theorem' else 'Yes'}, {BY_THEOREM}</b>. "


def corrected_text(r, papers):
    """Why one of the two entries in corrections.py has its status."""
    if r["id"] == "15625.15":
        return (f"It is reduced, and {math('<i>S</i>')} has an essential abelian subgroup of index 5. By {cite(papers, 'COS17, Theorem 2.8', '../')}, "
                "such a fusion system is exotic unless it is in Table 2.2 there, and this one is not. That it is reduced was calculated with FusionConstructions.")
    return (f"It is the fusion system of {group(corrections.GROUP[r['id']])}. By {cite(papers, 'PS21, Table 21', '../')}, {link('15625.35')} is that of {group('2A(5,4).C4')}, "
            f"which has a normal subgroup {group(corrections.GROUP[r['id']])}. So its fusion system is the only subsystem of index 2 in {link('15625.35')}, and a calculation with FusionConstructions "
            "found that this is isomorphic to the entry.")


def by_theorem(r, by_id, papers):
    """Whether F comes from a finite group, for a status that a theorem gives from a smaller system that was identified here."""
    if r["id"] in corrections.CORRECTED:
        return by_theorem_answer(r) + corrected_text(r, papers) + ' <a href="../references.html#misprints">Why this differs from the paper</a>.'
    smaller = r["hyperfocal_system"] or r["reduces_to"]
    if not smaller:
        decides = sorted({f for f in r["factors"] if by_id[f]["realisation"] == r["realisation"]})
        return f"{by_theorem_answer(r)}That depends on its factor {' and '.join(map(link, decides))}, whose status was found in the same way."
    exotic = r["realisation"] == "exotic_by_theorem"
    shape = HYPERFOCAL if r["hyperfocal_system"] else REDUCTION
    theorem = ("Lemma 1.15" if r["hyperfocal_system"] else "Lemmas 1.6 and 1.15") if exotic else "Theorem A" if r["hyperfocal_system"] else "Corollary D"
    theorems = cite(papers, f"BMOR21, {theorem}", "../") + (f" and {cite(papers, 'BCGLO07, Theorem 4.3', '../')}" if exotic else "")
    return (f"{by_theorem_answer(r)}{math(shape)} is {link(smaller)}, which {'is exotic' if exotic else 'comes from a finite group'}. "
            + ("" if r["hyperfocal_system"] else f"Here {math(f'<i>Q</i> = {CORE}')}. ")
            + f"A calculation made for this catalogue found the isomorphism, and {theorems} {'do' if exotic else 'does'} the rest.")


def reference_list(r, papers):
    """The papers on this system, then the others on its group."""
    def item(k, found):
        p, said = papers[k], []
        for x in found:
            name = f", as {math(system_name(x['name']))}" if x.get("name") else ""
            said.append((typeset(x["place"]) if x["place"] else "") + name + (". " if (x["place"] or name) and x.get("claim") else "")
                        + (typeset(sentence(x["claim"])) if x.get("claim") else "")
                        + (" Seen only as cited in other papers." if x.get("evidence") == "cited" else ""))
        year = f" ({p['published'].split('(')[-1].split(')')[0]})" if "(" in p["published"] else ""
        said = [x for x in said if x]
        return f'<li>{cite(papers, k, "../")}, <cite>{typeset(p["title"])}</cite>{year}{": " + " ".join(said) if said else ""}</li>'
    out = ""
    for about, heading in (("system", "This fusion system in the literature"), ("group", f"Papers on fusion systems on {math('<i>S</i>')}")):
        found = collections.defaultdict(list)
        for x in r["references"]:
            if x["about"] == about:
                found[x["paper"]].append(x)
        if found:
            out += f'\n<h2>{heading}</h2>\n<ul class="refs">{"".join(item(k, xs) for k, xs in found.items())}</ul>'
    return out


def realised_text(r, by_id, papers):
    """Whether the system comes from a finite group, and why."""
    said = lambda source: f"{cite(papers, source, '../')}"
    exotic = lambda f: by_id[f]["realisation"] == "exotic"
    if r["realisation"] == "named":
        realised = f"{math('<i>G</i> =')} {group(r['fusion_group'])}"
        if r["fusion_group_source"] != "magma":
            realised += f", from {said(r['fusion_group_source'])}"
        if r["other_group"]:
            first = next(x for x in r["references"] if x["paper"] == "PS21" and x["about"] == "system")
            realised += f". Also {group(r['other_group'])}, from {said('PS21, ' + first['place'])}"
    elif r["realisation"] == "exotic":
        realised = "No, it is exotic"
        if r["projects_to"]:
            f = r["projects_to"]
            realised += f', because it projects onto the exotic fusion system <a href="{f}.html">{f}</a>. See {said(r["exotic_source"])}'
        elif r["exotic_source"]:
            realised += f", according to {said(r['exotic_source'])}"
        else:
            bad = sorted({f for f in r["factors"] if exotic(f)})
            realised += ", because " + " and ".join(f'<a href="{f}.html">{f}</a>' for f in bad) + (" is" if len(bad) == 1 else " are")
    elif r["realisation"].endswith("_by_splitting"):
        realised = by_splitting(r, by_id)
    elif r["realisation"].endswith("_by_theorem"):
        realised = by_theorem(r, by_id, papers)
    elif r["realisation"].startswith("probably"):
        guess = "exotic" if r["realisation"] == "probably_exotic" else "yes"
        realised = f"<b>Conjectural: probably {guess}</b>. This is not proved, and no paper states it. "
        smaller = r["hyperfocal_system"] or r["reduces_to"]
        if smaller:
            known = "is exotic" if exotic(smaller) else "comes from a finite group"
            shape = HYPERFOCAL if r["hyperfocal_system"] else REDUCTION
            realised += f'A calculation made for this catalogue suggests that {math(shape)} is <a href="{smaller}.html">{smaller}</a>, which {known}'
            realised += "" if r["hyperfocal_system"] else f". Here {math(f'<i>Q</i> = {CORE}')}"
        else:
            unsure = sorted({f for f in r["factors"] if by_id[f]["realisation"] == r["realisation"]})
            realised += "It depends on " + " and ".join(f'<a href="{f}.html">{f}</a>' for f in unsure) + ", whose own status is conjectural"
        realised += '. <a href="../methods.html#conjectural">What this means</a>.'
    elif r["realisation"] == "constrained":
        realised = "Yes, because it is constrained. No particular group is recorded."
    elif r["realisation"] == "product":
        names = product_group(r, by_id)
        realised = "Yes, as a product of groups realising its factors" + (
            ": " + math(" × ").join(f"({group(x)})" if re.search(r"[.:*]", x) else group(x) for x in names) if names else ".")
    elif r["realisation"] == "realised":
        realised = f"Yes, according to {said(r['realised_source'])}. No particular group is named there."
        if r["projects_to"]:
            realised = f"Yes, by a subgroup of index 2 in a product of two groups. See {said(r['realised_source'])}"
    else:
        realised = 'Not known here. <a href="../about.html#realised">This does not mean it is exotic</a>.'
    return realised


def factors_text(r):
    """The direct factors, and whether they were recorded or calculated."""
    if r["factors"]:
        return math(" × ").join(f'<a href="{f}.html">{f}</a>' for f in r["factors"])
    elif r["computed_factors"]:
        return math(" × ").join(map(factor_html, r["computed_factors"])) + (
            ", where a group stands for its own fusion system" if any(not f["system"] for f in r["computed_factors"]) else "") + '. <b>' + "C" + CALCULATED[1:] + "</b>."
    return "Indecomposable" if r["indecomposable"] else "None recorded"


def entry(r, by_id, papers, related):
    """The page of a system of the original database. related has the links to other entries, from Links in build_site.py."""
    g, p, i = r["group"], r["p"], r["id"]
    classes = len(r["essentials"])
    small = g["small_group_id"]
    yes = lambda x: "Yes" if x else "No"
    facts = [
        (math("<i>S</i>"), group(g["name"]) + (f", SmallGroup({small[0]}, {small[1]})" if small else "")
         + (", ID from " + cite(papers, "PS21", "../") if r["small_group_source"] == "paper" else ", ID calculated for the GAP version" if r["small_group_source"] == "library" else "")),
        (math("|Z(<i>S</i>)|, |<i>S</i>′|"), math(f"{power(p, g['centre_order'])}, {power(p, g['derived_order'])}")),
        (math(AUT_S), f"{group(r['out_S']['aut_name'])}, order {r['out_S']['aut_order']:,}"),
        (math(f"|{OUT_S}|"), f"{r['out_S']['order']:,}"),
        (math(f"|{CORE}|"), math(power(p, r["core_order"]))),
        (math(f"|{FOCAL}|"), math(power(p, r["focal_order"])) + (" (all of <i>S</i>)" if r["p_perfect"] else "")),
        *almost_reduced_facts(r),
        ("Constrained", yes(r["constrained"])),
        ("Direct factors", factors_text(r)),
        ("From a finite group", realised_text(r, by_id, papers)),
    ]
    body = f"""
<h1>{i}</h1>
<p class="lead">Fusion system on {group(g["name"])}, a group of order {math(f"{p}<sup>{r['n']}</sup>")}, with {plural(classes, "class", "classes") if classes else "no classes"} of essential subgroups.</p>{warning(r, related.replaces, related.copy)}
{facts_list(facts)}"""
    if r["flags_source"] == "recomputed":
        body += '\n<p class="note">The core and focal subgroup were computed for this catalogue, not in Magma. <a href="../methods.html#checks">How this was checked</a>.</p>'

    if classes:
        body += essentials_table(r, [
            (E_NAME, False, lambda e: group(e["name"])),
            (E_ORDER, True, lambda e: math(power(p, e["order"]))),
            (math(AUT_E), False, lambda e: group(e["aut_name"])),
            (math(f"|{AUT_E}|"), True, lambda e: f"{e['aut_order']:,}"),
            (math(f"|{OUT_E}|"), True, lambda e: f"{e['out_order']:,}")])

    body += reference_list(r, papers)
    body += related_lists(r, related)
    return page(f"{i}: fusion system on {g['name']}", body, root="../",
                description=f"Fusion system {i} on {g['name']}, order {p}^{r['n']}, with {plural(classes, 'class', 'classes')} of essential subgroups.")


def paper_entry(r, papers, related):
    """The page of a system that is in the paper but not in the original database."""
    g, i = r["group"], r["group"]["small_group_id"][1]
    classes, unknown = len(r["essentials"]), '<span class="note">Not recorded</span>'
    if r["listed"]:
        notice = "The paper lists this fusion system, and it was found again for this catalogue with the authors’ GAP package."
        source = cite(papers, "PS21, " + r["references"][0]["place"], "../")
        realised, heading = f"No, it is exotic, according to {source}", f'{r["id"]}: {paper_label(r)}'
    else:
        notice = "The paper counts this fusion system but does not list it. It was found for this catalogue with the authors’ GAP package, and the finite group was worked out here."
        if i == 240:
            base = f'two copies of <a href="{r["built_from"]}.html">{r["built_from"]}</a>'
        else:
            base = f'<a href="{r["built_from"]}.html">{r["built_from"]}</a>, the fusion system of {group("PSL(3,25)")},'
        realised = f"{math('<i>G</i> =')} {group(r['fusion_group'])}. This extends {base} by {r['extension']}"
        heading = f"{r['id']}: fusion system of {group(r['fusion_group'])}"
    name = f"{group(r['out_S']['name'])}, order {r['out_S']['order']}" if r["out_S"]["name"] else f"Order {r['out_S']['order']:,}"
    facts = added_facts(r, f"{group(g['name'])}, SmallGroup({r['order']}, {i})", (math(OUT_S), name), realised)

    def automiser(e):
        if not e["out_name"]:
            return unknown
        return (f"index {e['out_index']} in " if e["out_index"] > 1 else "") + group(e["out_name"])
    columns = added_columns(5, "abelian")
    columns.insert(3, (math(OUT_E), False, automiser))
    body = f"""
<h1>{heading}</h1>
<p class="lead">Fusion system on {group(g["name"])}, a group of order {math("5<sup>6</sup>")}, with {plural(classes, "class", "classes")} of essential subgroups.</p>
<p class="warning"><b>Added later, from the list of {cite(papers, "PS21", "../")}. Not in the original database.</b> {notice} <a href="../about.html#added">About these entries</a>.</p>
{facts_list(facts)}"""
    body += essentials_table(r, columns)
    if r["id"] == MISPRINT:
        body += '\n<p class="note">The paper prints order 25 for the second essential subgroup, which appears to be a misprint. <a href="../references.html#misprints">Why</a>.</p>'
    body += reference_list(r, papers)
    body += related_lists(r, related)
    return page(f"{r['id']}: fusion system on {g['name']}", body, root="../",
                description=f"Fusion system {r['id']} on {g['name']}, order 5^6, not in the original database.")


def built_entry(r, papers, related, by_id):
    """The page of a system that was built from a direct product."""
    g, p, classes = r["group"], r["p"], len(r["essentials"])
    label, m = built_label(r, link), r["index_in_product"]
    if r["factors"]:
        what = f"It is the direct product of {' and '.join(map(link, r['factors']))}."
        parts = [product_group(by_id[f], by_id) for f in r["factors"]]
    elif r["swaps_factors"]:
        what = f"It is {'a subsystem of index ' + str(m) + ' in ' if m > 1 else ''}the product of two copies of {link(r['inside'][0])}, extended by an automorphism that swaps them."
        if m > 1:
            what += " It has automorphisms that swap the two copies."
    else:
        what = f"It is a subsystem of index {m} in the product of {link(r['inside'][0])} and {link(r['inside'][1])}, and maps onto both."
    exotic = [i for i in dict.fromkeys(r["inside"]) if by_id[i]["realisation"] == "exotic"]
    identified = "The images on the two factors were identified by a calculation made for this catalogue."
    realised = {
        "named": lambda: f"{math('<i>G</i> =')} {group(r['fusion_group'])}, because {link(r['inside'][0])} is the fusion system of {group(by_id[r['inside'][0]]['fusion_group'])}",
        "exotic": lambda: f"No, it is exotic, because its factor {link(exotic[0])} is",
        "product": lambda: "Yes, as a product of groups realising its factors: " + math(" × ").join(
            f"({group(x)})" if re.search(r"[.:*]", x) else group(x) for part in parts for x in part) if all(parts) else
            f"Yes, because its factors {' and '.join(map(link, dict.fromkeys(r['factors'])))} do",
        "exotic_by_theorem": lambda: f"{by_theorem_answer(r)}It maps onto {' and '.join(map(link, exotic))}, which {'is' if len(exotic) == 1 else 'are'} exotic, "
                                     f"and {cite(papers, 'PS21, Appendix A', '../')} shows that this is enough. {identified}",
        "realised_by_theorem": lambda: f"{by_theorem_answer(r)}All of its components come from finite simple groups, and by {cite(papers, 'BMOR21, Corollary B', '../')} that is enough. {identified}",
    }
    if r["factors"] and r["realisation"].endswith("_by_theorem"):
        why = [i for i in dict.fromkeys(r["factors"]) if by_id[i]["realisation"] == r["realisation"]]
        realised = f"{by_theorem_answer(r)}That depends on its factor {' and '.join(map(link, why))}, whose status is given in the same way"
    else:
        realised = realised[r["realisation"]]()
    small = ", SmallGroup({}, {})".format(*g["small_group_id"]) if g["small_group_id"] else ""
    if g.get("direct_factors"):
        small = ", the direct product of " + ", ".join(f"SmallGroup({x[0]}, {x[1]})" if len(x) == 2 else group(x[0]) for x in g["direct_factors"])
    facts = added_facts(r, group(g["name"]) + small, out_s_order(r), realised, more=[("Built from", label)])
    body = f"""
<h1>{r["id"]}: {paper_label(r)}</h1>
<p class="lead">Fusion system on {group(g["name"])}, a group of order {math(f"{p}<sup>{r['n']}</sup>")}, with {plural(classes, "class", "classes")} of essential subgroups.</p>
<p class="warning"><b>Added later. Not in the original database.</b> It was built for this catalogue from smaller fusion systems. {what} <a href="../methods.html#built">About these entries</a>.</p>
{facts_list(facts)}"""
    body += essentials_table(r, added_columns(p, "not recorded"))
    body += related_lists(r, related)
    return page(f"{r['id']}: fusion system on {g['name']}", body, root="../",
                description=f"Fusion system {r['id']} on {g['name']}, order {p}^{r['n']}, not in the original database.")


# The simple group whose extensions give the systems on a Sylow subgroup of it, by the number of the SmallGroup of order 7^6
SIMPLE = {302: "PSL<sub>3</sub>(49)", 773: "PSL<sub>4</sub>(7)", 780: "PSU<sub>4</sub>(7)"}


def named_entry(r, papers, related):
    """The page of a system that was built from a finite group, because a paper lists it and the database does not have it."""
    g, p, classes = r["group"], r["p"], len(r["essentials"])
    s = shape_html(g["name"])
    realised, source = f"{math('<i>G</i> =')} {group(r['fusion_group'])}", "It was built for this catalogue from that group"
    if r["references"]:
        first = r["references"][0]
        realised += f", from {cite(papers, first['paper'] + ', ' + first['place'], '../')}"
        source = "It is in a published list, and was built for this catalogue"
    if r["same_for"]:
        realised += f". It is also the fusion system of {typeset(r['same_for'])}"
    body = f"""
<h1>{r["id"]}: fusion system of {group(r["fusion_group"])}</h1>
<p class="lead">Fusion system on {s}, a group of order {math(f"{p}<sup>{r['n']}</sup>")}, with {plural(classes, "class", "classes")} of essential subgroups.</p>
<p class="warning"><b>Added later. Not in the original database.</b> {source}. <a href="../methods.html#named">About these entries</a>.</p>
{facts_list(added_facts(r, s, out_s_order(r), realised))}"""
    body += essentials_table(r, added_columns(p, "not recorded"))
    body += reference_list(r, papers)
    body += related_lists(r, related)
    return page(f"{r['id']}: fusion system of {r['fusion_group']}", body, root="../",
                description=f"Fusion system {r['id']} on {g['name']}, order {p}^{r['n']}, not in the original database.")


def searched_realised(r, papers, found):
    """Whether a system that a search found comes from a finite group, and why."""
    g, p, known, k = r["group"], r["p"], r["realisation"], r["extension_order"]
    by_id = {x["id"]: x for x in found}
    largest = next(x["id"] for x in found if x["library_group"] == "6561.u1" and x["out_S"]["order"] == 128 and x["realisation"] == "exotic")
    simple = SIMPLE.get(g["small_group_id"] and g["small_group_id"][1])
    size = f"{math(f'|{OUT_S}|')} is that of an extension of {math(simple)} by a group of order {k}" if simple else ""
    source = lambda key, place="": cite(papers, key + (f", {place}" if place else ""), "../")
    given = source(r["status_source"][0], r["status_source"][1] or "") if r["status_source"] else ""
    listed = "is exotic" if known == "probably_exotic" else "comes from a finite group"
    conjecture = f'<b>This is a conjecture</b>, worked out here. {source("PS26")} also say that it {listed}. <a href="../methods.html#searched">Why</a>'
    if known == "named":
        G = math(f"<i>G</i> = {group_html(r['fusion_group'])}")
        if simple:
            realised = f"{G}. There is a group by {given}. Which one was worked out here from {math(f'|{OUT_S}|')} and the number of essential classes"
        elif r["library_group"] == "117649.807":
            realised = f"{G}. {given} prove that two fusion systems on this group are not exotic, and this one has the automisers of {math(group_html(r['fusion_group']))}"
        else:
            realised = f"{G}, by {given}"
    elif known == "realised":
        realised = f"Yes, according to {given}. {size}. There is more than one of these, so the group is not named here"
    elif known == "exotic":
        realised = f"No, it is exotic, according to {given}"
    elif simple:
        realised = f"Probably, from {'' if k == 1 else 'an extension of '}{math(simple)}{'' if k == 1 else f' by a group of order {k}'}. {conjecture}"
    else:
        below = [by_id[i] for i in r["reduces_to"] or []]
        residual = math(f"O<sup>{p}′</sup>({FUSION})")
        smaller = f"{residual} is {'one of ' if len(below) > 1 else ''}{' and '.join(link(x['id']) for x in below)}"
        because = {
            "isomorphism": lambda: f"a calculation in GAP found an isomorphism with the fusion system of {math(typeset(r['probable_group']))}",
            "classical": lambda: f"{math(f'Aut<sub>{FUSION}</sub>(5<sup>6</sup>)')} and {math(f'|{OUT_S}|')} are those of {math(typeset(r['probable_group']))}",
            "strongly_closed": lambda: "a subgroup of order 3<sup>6</sup> is strongly closed, and no normal subsystem is on it",
            "polynomial": lambda: f"{math(FUSION)} has the same {math(f'O<sup>{p}′</sup>')} as the exotic fusion system {link(largest)}",
            "residual": lambda: f"{smaller}, and {'both are exotic' if len(below) > 1 else 'that is exotic' if known == 'probably_exotic' else 'that comes from a finite group' if below[0]['realisation'] != 'probably_realised' else 'that probably does'}",
        }[r["reason"]]()
        if r["reason"] == "isomorphism":
            conjecture = conjecture.replace("This is a conjecture</b>, worked out here", "This was computed here</b> and has not been reviewed")
        realised = f"{'Probably not' if known == 'probably_exotic' else 'Probably'}: {because}. {conjecture}"
    return realised


def searched_entry(r, papers, related, found):
    """The page of a system that a search found, and that is neither in the paper nor built from products."""
    g, p, classes = r["group"], r["p"], len(r["essentials"])
    small = "SmallGroup({}, {})".format(*g["small_group_id"]) if g["small_group_id"] else ""
    named = not g["name"].startswith("SmallGroup")
    name = (group(g["name"]) + (f", {small}" if small else "")) if named else small
    if r["about_group"]:
        name += f", {'which is ' if r['about_group'].startswith('a ') else ''}{typeset(r['about_group'])}"
    facts = added_facts(r, name, out_s_order(r), searched_realised(r, papers, found), papers=papers)
    title = f"{r['id']}: fusion system of {group(r['fusion_group'])}" if r["fusion_group"] else r["id"]
    on = group(g["name"]) if named else small
    body = f"""
<h1>{title}</h1>
<p class="lead">Fusion system on {on}, a group of order {math(f"{p}<sup>{r['n']}</sup>")}, with {plural(classes, "class", "classes")} of essential subgroups.</p>
<p class="warning"><b>Added later. Not in the original database.</b> It was found for this catalogue with the GAP package of {cite(papers, "PS26", "../")}, and is in their lists. <a href="../methods.html#searched">About these entries</a>.</p>
{facts_list(facts)}"""
    body += essentials_table(r, added_columns(p, "not recorded"))
    body += reference_list(r, papers)
    body += related_lists(r, related)
    return page(f"{r['id']}: fusion system on {g['name']}", body, root="../",
                description=f"Fusion system {r['id']} on {g['name']}, order {p}^{r['n']}, not in the original database.")


def listed_entry(r, papers, related):
    """The page of a system that is from the lists in Parker and Semeraro's repository."""
    g, p, classes, source = r["group"], r["p"], len(r["essentials"]), cite(papers, "PS26", "../")
    name = group(g["name"]) if not g["small_group_id"] else "SmallGroup({}, {})".format(*g["small_group_id"])
    number = re.fullmatch(r"GRPS39 (\d+)", g["name"])
    s = name + (f", which has this number in D. Burrell’s library of groups of order 3<sup>9</sup>" if number else "")
    s += f"{' and' if number else ', which'} is {typeset(r['about_group'])}" if r["about_group"] else ""
    if re.search(r"\(.*w", g["name"]) and "wr" not in g["name"]:
        s += f", in their notation. Here {math('w')} generates the multiplicative group of the field with 9 elements"
    if r["realisation"] == "exotic_by_list":
        realised = f"<b>No, it is exotic, according to the lists of {source}</b>. "
    else:
        realised = f"<b>Yes, according to the lists of {source}</b>, for {math(listed_html(r['listed_finite_groups']))}. "
    realised += '<a href="../methods.html#listed">What this rests on</a>.'
    facts = added_facts(r, s, out_s_order(r), realised, papers=papers)
    body = f"""
<h1>{r["id"]}</h1>
<p class="lead">Fusion system on {name}, a group of order {math(f"{p}<sup>{r['n']}</sup>")}, with {plural(classes, "class", "classes")} of essential subgroups.</p>
<p class="warning"><b>Added later. Not in the original database.</b> It was found by {source}, and is number {r["listed_number"]} in <a href="{r["listed_url"]}">this file of their repository</a>. If you use it, please cite their <a href="../references.html#PS21">paper</a> and their <a href="../references.html#PS26">repository</a>. <a href="../methods.html#listed">About these entries</a>.</p>
{facts_list(facts)}"""
    body += essentials_table(r, added_columns(p, "not recorded"))
    body += reference_list(r, papers)
    body += related_lists(r, related)
    return page(f"{r['id']}: fusion system on {g['name']}", body, root="../",
                description=f"Fusion system {r['id']} on {g['name']}, order {p}^{r['n']}, found by Parker and Semeraro.")


# "original_search" in small_systems.py
ORIGINAL_SEARCH = {
    "skipped": "The original search skipped this group.", "not finished": "The original search of this group did not finish.",
    "not reached": "The original search did not come to this group.",
    "only some": "The original search for all fusion systems did not come to this group, so the original database only has some of those on it.",
    "almost reduced only": "The original search went through this group only for almost reduced fusion systems."}


def small_entry(r, papers, related):
    """The page of a system that is not almost reduced, and was added later: see small_systems.py."""
    g, p, i, classes = r["group"], r["p"], r["id"], len(r["essentials"])
    s = f"{group(g['name'])}, SmallGroup({r['order']}, {g['small_group_id'][1]})"
    if r["constrained"]:
        realised = "Yes, because it is constrained. No particular group is recorded."
    elif r["realisation"] == "exotic_by_theorem":
        realised = (f"{by_theorem_answer(r)}Its <a href=\"../methods.html#small\">reduction</a> is {link(r['reduction'])}, which is exotic. "
                    f"A calculation made for this catalogue found the isomorphism, and {cite(papers, 'BMOR21, Lemma 1.6', '../')} is used for the rest.")
    else:
        realised = (f"{by_theorem_answer(r)}Its <a href=\"../methods.html#small\">reduction</a> is {link(r['reduction'])}, the fusion system of a finite group. "
                    f"A calculation made for this catalogue found the isomorphism, and {cite(papers, 'BMOR21, Corollary D', '../')} does the rest.")
    facts = [
        (math("<i>S</i>"), s),
        (math("|Z(<i>S</i>)|, |<i>S</i>′|"), math(f"{power(p, g['centre_order'])}, {power(p, g['derived_order'])}")),
        (math(f"|{AUT_S}|"), f"{r['out_S']['aut_order']:,}"),
        out_s_order(r),
        (math(f"|{CORE}|"), math(power(p, r["core_order"]))),
        (math(f"|{FOCAL}|"), math(power(p, r["focal_order"])) + (" (all of <i>S</i>)" if r["focal_order"] == r["order"] else "")),
        *almost_reduced_facts(r),
        ("Constrained", "Yes" if r["constrained"] else "No"),
        ("Direct factors", factors_text({"factors": None, **r}) if r["computed_factors"] else f"Indecomposable, <b>{CALCULATED}</b>."),
        ("From a finite group", realised),
    ]
    body = f"""
<h1>{i}</h1>
<p class="lead">Fusion system on {group(g["name"])}, a group of order {math(f"{p}<sup>{r['n']}</sup>")}, with {plural(classes, "class", "classes")} of essential subgroups.</p>
<p class="warning"><b>Added later. Not in the original database.</b> {ORIGINAL_SEARCH[r["original_search"]]} {"It was found for this catalogue by theory, and then built and tested. A search gave the same number of fusion systems on this group." if r["group"]["small_group_id"] == [15625, 38] else "It was found for this catalogue by theory and not by a search, and then built and tested." if tuple(r["group"]["small_group_id"]) in COUNTED_BY_THEORY else "It was found for this catalogue with Parker and Semeraro’s GAP package."} <a href="../methods.html#small">About these entries</a>.</p>
{facts_list(facts)}"""
    body += essentials_table(r, added_columns(p, "not recorded"))
    body += related_lists(r, related)
    return page(f"{i}: fusion system on {g['name']}", body, root="../",
                description=f"Fusion system {i} on {g['name']}, order {p}^{r['n']}, not in the original database.")


def other_product_entry(r, papers, related, by_id):
    """The page of a direct product that is not almost reduced: see other_products.py."""
    g, p, i, classes = r["group"], r["p"], r["id"], len(r["essentials"])
    number = f", SmallGroup({r['order']}, {g['small_group_id'][1]})" if g["small_group_id"] else ""
    entries = list(dict.fromkeys(f["system"] for f in r["computed_factors"]))
    decides = " and ".join(link(f) for f in entries if by_id[f]["realisation"] == r["realisation"])
    realised = {
        "constrained": lambda: "Yes, because it is constrained. No particular group is recorded.",
        "product": lambda: "Yes, because its factors come from finite groups",
        "exotic": lambda: f"No, it is exotic, because its factor {decides} is",
    }.get(r["realisation"], lambda: f"{by_theorem_answer(r)}That depends on its factor {decides}.")()
    factors = math(" × ").join(map(factor_html, r["computed_factors"]))
    facts = [
        (math("<i>S</i>"), group(g["name"]) + number),
        (math("|Z(<i>S</i>)|, |<i>S</i>′|"), math(f"{power(p, g['centre_order'])}, {power(p, g['derived_order'])}")),
        (math(f"|{AUT_S}|"), f"{r['out_S']['aut_order']:,}"),
        out_s_order(r),
        (math(f"|{CORE}|"), math(power(p, r["core_order"]))),
        (math(f"|{FOCAL}|"), math(power(p, r["focal_order"])) + (" (all of <i>S</i>)" if r["focal_order"] == r["order"] else "")),
        *almost_reduced_facts(r),
        ("Constrained", "Yes" if r["constrained"] else "No"),
        ("Direct factors", factors),
        ("From a finite group", realised),
    ]
    body = f"""
<h1>{i}</h1>
<p class="lead">Direct product of fusion systems on {group(g["name"])}, a group of order {math(f"{p}<sup>{r['n']}</sup>")}, with {plural(classes, "class", "classes")} of essential subgroups.</p>
<p class="warning"><b>Added later. Not in the original database.</b> It was built for this catalogue from its direct factors, and not found by a search. <a href="../methods.html#products">About these entries</a>.</p>
{facts_list(facts)}"""
    body += essentials_table(r, added_columns(p, "not recorded"))
    body += related_lists(r, related)
    return page(f"{i}: fusion system on {g['name']}", body, root="../",
                description=f"Fusion system {i} on {g['name']}, order {p}^{r['n']}, a direct product.")


def removed_entry(i, copy):
    return page(f"{i}: removed", f"""
<h1>{i}</h1>
<p class="lead">This entry was removed. Its record was a damaged copy of <a href="{copy}.html">{copy}</a>.</p>
<p><a href="../methods.html#damaged">Why some records were damaged</a>.</p>""", root="../", description=f"{i} was a damaged copy of {copy}.")
