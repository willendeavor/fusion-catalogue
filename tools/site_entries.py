# The page of each system.

import collections
import re

import corrections
from build_catalogue import RECOVERED
from fibre_products import SHOWN
from paper_systems import MISPRINT
from simplicity import FROM_PAPERS, FROM_SUBGROUP, is_product
from small_systems import COUNTED_BY_THEORY, outside_brackets
from site_text import (
    AUT_S, CORE, FOCAL, FUSION, HYPERFOCAL, LIST_LIMIT, OUT_S, REDUCTION, RESIDUAL, cite, family_name, group, group_html,
    id_list, listed_html, math, page, paper_label, paper_list, plural, power, sentence, shape_html, system_name, typeset)


################################ Parts of a page ################################

E_NAME, E_ORDER = math("<i>E</i>"), math("|<i>E</i>|")
AUT_E, OUT_E = f"Aut<sub>{FUSION}</sub>(<i>E</i>)", f"Out<sub>{FUSION}</sub>(<i>E</i>)"


def facts_list(facts):
    return f'<dl class="facts">{"".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in facts)}</dl>'


def known_as(related, papers):
    """What the papers call this fusion system, and the family it belongs to, as the first row of the facts."""
    said = [f'<a href="../families.html#{key}">{typeset(title)}</a>: {math(family_name(name))}' for key, title, name in related.families]
    return [("In the papers", "<br>".join(said))] if said else []


def with_punctured(r, facts, related, papers):
    """The facts, with whether an exotic fusion system has a punctured group after whether it comes from a finite group."""
    x = related.punctured
    if not x:
        return facts
    link = lambda i: f'<a href="{i}.html">{i}</a>'
    n = len(x["systems"])
    smaller = ("one of " if n > 1 else "") + ", ".join(map(link, x["systems"][:4])) + (f" and {n - 4} more" if n > 4 else "")
    centraliser, small = math(f"C<sub>{FUSION}</sub>(<i>X</i>)"), f"subgroup {math('<i>X</i>')} of order {r['p']}"
    here = f"This was calculated here, and nobody has reviewed it. {methods_link('punctured')}"
    text = {
        ("yes", "paper"): lambda: f"Yes, by {cite(papers, ', '.join(x['source']), '../')}",
        ("no", "paper"): lambda: f"No, by {cite(papers, ', '.join(x['source']), '../')}",
        ("yes", "calculated"): lambda: f"Yes, because {centraliser} is constrained for every {small}. {here}",
        ("no", "calculated"): lambda: f"No, because {centraliser}/{math('<i>X</i>')} is exotic for a {small}: it is {smaller}. {here}",
        ("no", "product"): lambda: f"No, because its factor {smaller} is exotic. {methods_link('punctured')}",
        ("open", "calculated"): lambda: f"Not known. For a {small}, {centraliser} is not constrained, so the usual argument for a punctured group fails. The usual argument against one fails too, because {centraliser}/{math('<i>X</i>')} comes from a finite group: it is {smaller}. {here}",
        ("todo", "calculated"): lambda: f"Not worked out. {methods_link('punctured')}",
    }[x["answer"], x["because"]]()
    k = [a for a, _ in facts].index("From a finite group") + 1
    return facts[:k] + [("Punctured group", full_stop(text))] + facts[k:]


def first_line(r, what="A fusion system"):
    """The sentence under the title. It does not name S, because the facts below it start with S."""
    classes = len(r["essentials"])
    essentials = plural(classes, f"{math(FUSION)}-conjugacy class", f"{math(FUSION)}-conjugacy classes") + " of essential subgroups" if classes else "no essential subgroups"
    return f'<p class="lead">{what} on a group of order {math(power(r["p"], r["order"]))}, with {essentials}.</p>'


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


def added_facts(r, s, out_s, realised, source, papers=None):
    """The facts about a system that was added later. All of these are almost reduced, and none is constrained."""
    g, p = r["group"], r["p"]
    return [
        (math("<i>S</i>"), s),
        (math("|Z(<i>S</i>)|, |<i>S</i>′|"), math(f"{power(p, g['centre_order'])}, {power(p, g['derived_order'])}")),
        (math(f"|{AUT_S}|"), f"{r['out_S']['aut_order']:,}"),
        out_s,
        (math(f"|{CORE}|"), math("1")),
        (math(f"|{FOCAL}|"), math(power(p, r["order"])) + " (all of <i>S</i>)"),
        *almost_reduced_facts(r, papers),
        ("Constrained", "No"),
        ("From a finite group", full_stop(realised)),
        ("Source", source),
    ]


def almost_reduced_facts(r, papers=None):
    """Whether F is almost reduced, reduced and simple. The last two were calculated here, unless they follow from the first."""
    if not r["almost_reduced"]:
        return [("Almost reduced", "No, and so not reduced or simple.")]
    how = '. <b>Calculated with <a href="../methods.html#simple">FusionConstructions</a>.</b>'
    if r["id"] in FROM_PAPERS:
        how = f", by {cite(papers, 'GPSvB25, Proposition 7.1', '../')} and {cite(papers, 'OR17, Proposition 4.1', '../')}."
    elif r["id"] in FROM_SUBGROUP:
        how = f": it is {link(FROM_SUBGROUP[r['id']])}, the fusion system of the simple normal subgroup of index {r['residual_index']}."
    elif r.get("residual_source") == "lists":
        how = f", according to {cite(papers, 'PS26', '../')}’s lists."
    if not r["reduced"]:
        reduced, simple = f"No, because {math(RESIDUAL)} has index {r['residual_index']}{how}", "No, because it is not reduced."
    else:
        reduced, simple = f"Yes{how}", "No, because it is a direct product." if is_product(r) else f"Yes{how}"
    return [("Almost reduced", "Yes"), ("Reduced", reduced), ("Simple", simple)]


def out_s_order(r):
    return math(f"|{OUT_S}|"), f"{r['out_S']['order']:,}"


def system_list(heading, systems, show=id_list):
    """A heading and links to the first LIST_LIMIT systems, or nothing if there are none."""
    if not systems:
        return ""
    note = f'\n<p class="note">Showing the first {LIST_LIMIT} of {len(systems):,}.</p>' if len(systems) > LIST_LIMIT else ""
    return f"\n<h2>{heading}</h2>\n{show(systems[:LIST_LIMIT])}{note}"


def related_lists(r, related):
    """The other entries that an entry links to, and the ones before and after it."""
    small, body = r["group"].get("small_group_id"), ""
    if related.same_group:
        body += f"\n<h2>Other fusion systems on this group</h2>\n{paper_list(related.same_group[:LIST_LIMIT])}"
        if len(related.same_group) > LIST_LIMIT:
            body += (f'\n<p><a href="../browse.html?q=SmallGroup({small[0]},{small[1]})">All {related.with_id} fusion systems on this group</a></p>' if small
                     else f'\n<p class="note">Showing the first {LIST_LIMIT} of {len(related.same_group):,}.</p>')
        if "listed_in" not in r and (not small or r.get("small_group_source", "magma") != "magma"):
            body += "\n<p>This list may be incomplete, because many direct products of this order have no SmallGroup ID here.</p>"
    body += system_list("Direct products with this factor", related.products, paper_list)
    body += system_list("Direct products with this factor, calculated with FusionConstructions", related.computed_products, paper_list)
    body += system_list("Other fusion systems built from this one", related.built_on, paper_list)
    before, after = related.neighbours
    return body + '\n<nav class="step" aria-label="Neighbouring fusion systems">' + "".join(
        f'<a href="{x}.html">{text}</a>' if x else "<span></span>"
        for x, text in ((before, f"← {before}"), (after, f"{after} →"))) + "</nav>"


def link(i):
    return f'<a href="{i}.html">{i}</a>'


def duplicate_note(r, copy):
    """What the page of a duplicate says, and the page of the fusion system that it is a duplicate of."""
    if r["duplicate_of"]:
        return (f'\n<p class="warning"><b>Duplicate of {link(r["duplicate_of"])}.</b> Both are in the original Magma library, so both IDs are kept. '
                '<a href="../methods.html#duplicates">How duplicates were checked</a>.</p>')
    return f'\n<p class="note">{link(copy)} is a duplicate of this entry.</p>' if copy else ""


def full_stop(text):
    """The text with a full stop at the end, if it has none."""
    return text if re.sub("<[^>]*>", "", text).endswith(".") else text + "."


def factors_are_exotic(ids):
    ids = list(dict.fromkeys(ids))
    return f"No, because its factor{'s' * (len(ids) > 1)} {' and '.join(map(link, ids))} {'is' if len(ids) == 1 else 'are'} exotic"


def from_factors(names):
    """That F comes from a finite group because its factors do. names are those of groups realising the factors, if all have one."""
    if not names:
        return "Yes, because all of its factors are"
    return math("<i>G</i> =") + " " + math(" × ").join(f"({group(x)})" if re.search(r"[.:*]", x) else group(x) for x in names) + ", from its factors"


CONSTRAINED = "Yes, because it is constrained"


def product_group(r, by_id):
    """Names of groups realising each direct factor, if every one of them has a name."""
    if r["fusion_group"]:
        return [r["fusion_group"]]
    parts = [product_group(by_id[f], by_id) for f in r.get("factors") or []]
    return [x for part in parts for x in part] if parts and all(parts) else []


BY_THEOREM = 'by <a href="../methods.html#by-theorem">a theorem, checked by computer</a>'
CALCULATED = 'calculated with <a href="../methods.html#splittings">FusionConstructions</a>'
CALCULATED_LABEL = f"<b>C{CALCULATED[1:]}.</b>"
INDECOMPOSABLE = f"Indecomposable. {CALCULATED_LABEL}"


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
    own = r["computed_factors"] is not None
    factors = [f["system"] for f in r["computed_factors"] if f["system"]] if own else r["factors"]
    status = {f: by_id[f]["realisation"] for f in factors}
    decides = [f for f in factors if status[f] == ("exotic" if own else r["realisation"])]
    if r["realisation"] == "exotic_by_splitting":
        return f"{factors_are_exotic(decides)}. <b>{'The factors were' if own else 'That was'} {CALCULATED}.</b>"
    return f"Yes, because all of its factors are. <b>{'The factors were' if own else status_of(decides) + ' was'} {CALCULATED}.</b>"


def status_of(ids):
    return "The status of " + " and ".join(map(link, dict.fromkeys(ids)))


def because_of_theorem(reason, exotic, source):
    """An answer that a theorem gives, once a calculation has shown that it applies."""
    return f"{'No' if exotic else 'Yes'}, because {reason}. <b>B{BY_THEOREM[1:]}:</b> {source}."


def factors_by_theorem(ids, exotic):
    """The same for a direct product. ids are the factors with a status of that kind."""
    if exotic:
        return f"{factors_are_exotic(ids)}. <b>That is {BY_THEOREM}.</b>"
    return f"Yes, because all of its factors are. <b>{status_of(ids)} is {BY_THEOREM}.</b>"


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
    exotic, smaller = r["realisation"] == "exotic_by_theorem", r["hyperfocal_system"] or r["reduces_to"]
    if not smaller:
        return factors_by_theorem(sorted({f for f in r["factors"] if by_id[f]["realisation"] == r["realisation"]}), exotic)
    theorem = ("Lemma 1.15" if r["hyperfocal_system"] else "Lemmas 1.6 and 1.15") if exotic else "Theorem A" if r["hyperfocal_system"] else "Corollary D"
    theorems = cite(papers, f"BMOR21, {theorem}", "../") + (f", and {cite(papers, 'BCGLO07, Theorem 4.3', '../')}" if exotic else "")
    reason = f"{math(HYPERFOCAL if r['hyperfocal_system'] else REDUCTION)} is {link(smaller)}, which {'is exotic' if exotic else 'comes from a finite group'}"
    return because_of_theorem(reason + ("" if r["hyperfocal_system"] else f". Here {math(f'<i>Q</i> = {CORE}')}"), exotic, theorems)


def reference_list(r, papers):
    """The papers on this system, the general theorems that its status rests on, then the papers on its group."""
    smaller = r.get("centraliser") or r.get("hyperfocal_system") or r.get("reduces_to")
    def item(k, found):
        p, said = papers[k], []
        for x in found:
            name = f", as {math(system_name(x['name']))}" if x.get("name") else ""
            said.append((typeset(x["place"]) if x["place"] else "") + name + (". " if (x["place"] or name) and x.get("claim") else "")
                        + (typeset(sentence(x["claim"])) if x.get("claim") else "")
                        + (" We have only seen this cited in other papers." if x.get("evidence") == "cited" else ""))
        year = f" ({p['published'].split('(')[-1].split(')')[0]})" if "(" in p["published"] else ""
        said = [x for x in said if x]
        if found[0]["about"] == "theorem" and smaller:
            said = [x.replace(f"so would {smaller},", f"so would {link(smaller)},").replace(f"because {smaller} does", f"because {link(smaller)} does") for x in said]
        return f'<li>{cite(papers, k, "../")}, <cite>{typeset(p["title"])}</cite>{year}{": " + " ".join(said) if said else ""}</li>'
    out = ""
    for about, heading in (("system", "Papers on this fusion system"), ("theorem", "Theorems used here"), ("group", f"Papers on fusion systems on {math('<i>S</i>')}")):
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
        if r["projects_to"]:
            realised = f"No, because it maps onto {link(r['projects_to'])}, which is exotic. See {said(r['exotic_source'])}"
        elif r["exotic_source"]:
            realised = f"No, it is exotic, according to {said(r['exotic_source'])}"
        else:
            realised = factors_are_exotic(sorted({f for f in r["factors"] if exotic(f)}))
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
        realised = CONSTRAINED
    elif r["realisation"] == "product":
        realised = from_factors(product_group(r, by_id))
    elif r["realisation"] == "realised":
        realised = f"Yes, according to {said(r['realised_source'])}"
        if r["projects_to"]:
            realised = f"Yes, from a subgroup of index 2 in a product of two groups. See {said(r['realised_source'])}"
    else:
        realised = 'Not known here. <a href="../about.html#realised">This does not mean it is exotic</a>.'
    return realised


def factors_text(r):
    """The direct factors, and whether they were recorded or calculated."""
    if r["factors"]:
        return math(" × ").join(f'<a href="{f}.html">{f}</a>' for f in r["factors"])
    elif r["computed_factors"]:
        return math(" × ").join(map(factor_html, r["computed_factors"])) + (
            f", where a group means its fusion system at {math('<i>p</i> = ' + str(r['p']))}" if any(not f["system"] for f in r["computed_factors"]) else "") + f". {CALCULATED_LABEL}"
    return "Indecomposable" if r["indecomposable"] else INDECOMPOSABLE


def original_source(r):
    """Where an entry of the original database is in Magma, or what happened to its file there."""
    if r["repaired"]:
        damage = "The file was damaged and has been repaired"
    elif r["status"] == "restored":
        damage = "The file is damaged"
        if not r["duplicate_of"]:
            damage += ", so this was " + ("rebuilt from the undamaged part" if r["id"] in RECOVERED else "found again by a later search")
    else:
        return f"Original Magma library, as <code>SmallFusionSystem({r['order']}, {r['index']})</code>"
    return f'Original Magma library. {damage}. {methods_link("damaged")}'


def methods_link(anchor):
    return f'<a href="../methods.html#{anchor}">More in Methods</a>.'


def entry(r, by_id, papers, related):
    """The page of a system of the original database. related has the links to other entries, from Links in build_site.py."""
    g, p, i = r["group"], r["p"], r["id"]
    classes = len(r["essentials"])
    small = g["small_group_id"]
    yes = lambda x: "Yes" if x else "No"
    facts = [
        (math("<i>S</i>"), group(g["name"]) + (f", SmallGroup({small[0]}, {small[1]})" if small else "")),
        (math("|Z(<i>S</i>)|, |<i>S</i>′|"), math(f"{power(p, g['centre_order'])}, {power(p, g['derived_order'])}")),
        (math(AUT_S), f"{group(r['out_S']['aut_name'])}, order {r['out_S']['aut_order']:,}"),
        (math(f"|{OUT_S}|"), f"{r['out_S']['order']:,}"),
        (math(f"|{CORE}|"), math(power(p, r["core_order"]))),
        (math(f"|{FOCAL}|"), math(power(p, r["focal_order"])) + (" (all of <i>S</i>)" if r["p_perfect"] else "")),
        *almost_reduced_facts(r),
        ("Constrained", yes(r["constrained"])),
        ("Direct factors", factors_text(r)),
        ("From a finite group", full_stop(realised_text(r, by_id, papers))),
        ("Source", original_source(r)),
    ]
    body = f"""
<h1>{i}</h1>
{first_line(r)}{duplicate_note(r, related.copy)}
{facts_list(known_as(related, papers) + with_punctured(r, facts, related, papers))}"""
    if r["flags_source"] == "recomputed":
        body += '\n<p class="note">The core and focal subgroup were calculated separately, because the Magma file doesn’t have them. <a href="../methods.html#checks">How this was checked</a>.</p>'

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
        notice = f"Listed by {cite(papers, 'PS21', '../')}, and found again with their GAP package."
        source = cite(papers, "PS21, " + r["references"][0]["place"], "../")
        realised, heading = f"No, it is exotic, according to {source}", f'{r["id"]}: {paper_label(r)}'
    else:
        notice = f"Counted but not listed by {cite(papers, 'PS21', '../')}. Found with their GAP package, and the finite group was worked out here."
        if i == 240:
            base = f'two copies of <a href="{r["built_from"]}.html">{r["built_from"]}</a>'
        else:
            base = f'<a href="{r["built_from"]}.html">{r["built_from"]}</a>, the fusion system of {group("PSL(3,25)")},'
        realised = f"{math('<i>G</i> =')} {group(r['fusion_group'])}. This extends {base} by {r['extension']}"
        heading = f"{r['id']}: fusion system of {group(r['fusion_group'])}"
    out_s = (math(OUT_S), f"{group(r['out_S']['name'])}, order {r['out_S']['order']}") if r["out_S"]["name"] else out_s_order(r)
    facts = added_facts(r, f"{group(g['name'])}, SmallGroup({r['order']}, {i})", out_s, realised, f"{notice} {methods_link('paper')}")

    def automiser(e):
        if not e["out_name"]:
            return unknown
        return (f"index {e['out_index']} in " if e["out_index"] > 1 else "") + group(e["out_name"])
    columns = added_columns(5, "abelian")
    columns.insert(3, (math(OUT_E), False, automiser))
    body = f"""
<h1>{heading}</h1>
{first_line(r)}
{facts_list(known_as(related, papers) + with_punctured(r, facts, related, papers))}"""
    body += essentials_table(r, columns)
    if r["id"] == MISPRINT:
        body += '\n<p class="note">Parker and Semeraro’s paper gives order 25 for the second essential subgroup, which looks like a misprint. <a href="../references.html#misprints">Why</a>.</p>'
    body += reference_list(r, papers)
    body += related_lists(r, related)
    return page(f"{r['id']}: fusion system on {g['name']}", body, root="../",
                description=f"Fusion system {r['id']} on {g['name']}, order 5^6, not in the original database.")


def built_entry(r, papers, related, by_id):
    """The page of a system that was built from a direct product."""
    g, p, classes = r["group"], r["p"], len(r["essentials"])
    m = r["index_in_product"]
    if r["factors"]:
        what = f"The direct product of {' and '.join(map(link, r['factors']))}."
        parts = [product_group(by_id[f], by_id) for f in r["factors"]]
    elif r["swaps_factors"]:
        what = f"{'A subsystem of index ' + str(m) + ' in the' if m > 1 else 'The'} product of two copies of {link(r['inside'][0])}, extended by an automorphism that swaps them."
        if m > 1:
            what += " Some of its own automorphisms swap the two copies."
    else:
        what = f"A subsystem of index {m} in the product of {link(r['inside'][0])} and {link(r['inside'][1])} that maps onto both."
    exotic = [i for i in dict.fromkeys(r["inside"]) if by_id[i]["realisation"] == "exotic"]
    realised = {
        "named": lambda: f"{math('<i>G</i> =')} {group(r['fusion_group'])}, because {link(r['inside'][0])} is the fusion system of {group(by_id[r['inside'][0]]['fusion_group'])}",
        "exotic": lambda: factors_are_exotic(exotic),
        "product": lambda: from_factors([x for part in parts for x in part] if all(parts) else []),
        "exotic_by_theorem": lambda: because_of_theorem(
            f"it maps onto {' and '.join(map(link, exotic))}, which {'is' if len(exotic) == 1 else 'are'} exotic", True, cite(papers, "PS21, Appendix A", "../")),
        "realised_by_theorem": lambda: because_of_theorem(
            "all of its components come from finite simple groups", False, cite(papers, "BMOR21, Corollary B", "../")),
    }
    if r["factors"] and r["realisation"].endswith("_by_theorem"):
        realised = factors_by_theorem([i for i in r["factors"] if by_id[i]["realisation"] == r["realisation"]], r["realisation"] == "exotic_by_theorem")
    else:
        realised = realised[r["realisation"]]()
    small = ", SmallGroup({}, {})".format(*g["small_group_id"]) if g["small_group_id"] else ""
    if g.get("direct_factors"):
        parts = [f"SmallGroup({x[0]}, {x[1]})" if len(x) == 2 else group(x[0]) for x in g["direct_factors"]]
        small = f", the direct product of {', '.join(parts[:-1])} and {parts[-1]}"
    facts = added_facts(r, group(g["name"]) + small, out_s_order(r), realised, f"{what} {methods_link('built')}")
    body = f"""
<h1>{r["id"]}: {paper_label(r)}</h1>
{first_line(r)}
{facts_list(known_as(related, papers) + with_punctured(r, facts, related, papers))}"""
    body += essentials_table(r, added_columns(p, "not recorded"))
    body += related_lists(r, related)
    return page(f"{r['id']}: fusion system on {g['name']}", body, root="../",
                description=f"Fusion system {r['id']} on {g['name']}, order {p}^{r['n']}, not in the original database.")


# The simple group whose extensions give the systems on a Sylow subgroup of it, by the number of the SmallGroup of order 7^6
SIMPLE = {302: "PSL<sub>3</sub>(49)", 773: "PSL<sub>4</sub>(7)", 780: "PSU<sub>4</sub>(7)"}


def named_entry(r, papers, related):
    """The page of a system that was built from a finite group, because a paper lists it and the database does not have it."""
    g, p, classes = r["group"], r["p"], len(r["essentials"])
    s = shape_html(g["name"]) + (f", {typeset(r['about_group'])}" if r["about_group"] else "")
    realised, source = f"{math('<i>G</i> =')} {group(r['fusion_group'])}", "Built from the finite group in the title"
    if r["built"]:
        if r["built"] == "essential subgroups":
            source = "Built from its essential subgroups, because the finite group is large"
        elif r["built"][0].isdigit():
            source = f"Built from {link(r['built'])} and an automorphism of {math('<i>S</i>')}"
        elif r["built"] != "finite group":
            source = f"Built from {typeset(r['built'])}, because the group in the title is large"
    elif r["references"]:
        first = r["references"][0]
        realised += f", from {cite(papers, first['paper'] + ', ' + first['place'], '../')}"
        source = "Built from a finite group in a published list"
    if r["same_for"]:
        realised += f". It is also the fusion system of {typeset(r['same_for'])}"
    body = f"""
<h1>{r["id"]}: fusion system of {group(r["fusion_group"])}</h1>
{first_line(r)}
{facts_list(known_as(related, papers) + with_punctured(r, added_facts(r, s, out_s_order(r), realised, f"{source}. {methods_link('named')}"), related, papers))}"""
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
    listed = "it is exotic" if known == "probably_exotic" else "it comes from a finite group"
    agree = f"but {source('PS26')}’s lists also say {listed}. {methods_link('searched')}"
    conjecture = f"<b>This is a conjecture</b>, {agree}"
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
    elif known == "exotic_by_theorem":
        x = math("<i>X</i>")
        realised = because_of_theorem(f"{math(f'C<sub>{FUSION}</sub>(<i>X</i>)')}/{x} is exotic for a subgroup {x} of order {p} in {math('Z(<i>S</i>)')}: it is {link(r['centraliser'])}",
                                      True, source("HLL22", "proof of Proposition 5.7"))
    elif simple:
        realised = f"Probably, from {'' if k == 1 else 'an extension of '}{math(simple)}{'' if k == 1 else f' by a group of order {k}'}. {conjecture}"
    else:
        below = [by_id[i] for i in r["reduces_to"] or []]
        residual = math(f"O<sup>{p}′</sup>({FUSION})")
        smaller = f"{residual} is {' or '.join(link(x['id']) for x in below)}"
        because = {
            "isomorphism": lambda: f", from {math(typeset(r['probable_group']))}",
            "classical": lambda: f", from {math(typeset(r['probable_group']))}, because {math(f'Aut<sub>{FUSION}</sub>(5<sup>6</sup>)')} and {math(f'|{OUT_S}|')} are the same",
            "strongly_closed": lambda: ", because a subgroup of order 3<sup>6</sup> is strongly closed, and no normal subsystem is on it",
            "polynomial": lambda: f", because {math(FUSION)} has the same {math(f'O<sup>{p}′</sup>')} as {link(largest)}, which is exotic",
            "residual": lambda: f", because {smaller}, {'and both are exotic' if len(below) > 1 else 'which is exotic' if known == 'probably_exotic' else 'which comes from a finite group' if below[0]['realisation'] != 'probably_realised' else 'which probably comes from one'}",
        }[r["reason"]]()
        if r["reason"] == "isomorphism":
            conjecture = f"A calculation in GAP found an isomorphism, <b>but nobody has reviewed it</b>. {source('PS26')}’s lists also say {listed}. {methods_link('searched')}"
        realised = f"{'Probably not' if known == 'probably_exotic' else 'Probably'}{because}. {conjecture}"
    return realised


def searched_entry(r, papers, related, found):
    """The page of a system that a search found, and that is neither in the paper nor built from products."""
    g, p, classes = r["group"], r["p"], len(r["essentials"])
    small = "SmallGroup({}, {})".format(*g["small_group_id"]) if g["small_group_id"] else ""
    named = not g["name"].startswith("SmallGroup")
    name = (group(g["name"]) + (f", {small}" if small else "")) if named else small
    if r["about_group"]:
        name += f", {typeset(r['about_group'])}"
    facts = added_facts(r, name, out_s_order(r), searched_realised(r, papers, found),
                        f"Found with {cite(papers, 'PS26', '../')}’s GAP package, and also in their lists. {methods_link('searched')}", papers=papers)
    title = f"{r['id']}: fusion system of {group(r['fusion_group'])}" if r["fusion_group"] else r["id"]
    body = f"""
<h1>{title}</h1>
{first_line(r)}
{facts_list(known_as(related, papers) + with_punctured(r, facts, related, papers))}"""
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
    s = f"Number {number[1]} in D. Burrell’s library of groups of order 3<sup>9</sup>" if number else name
    if re.match(r"[ST]\(", g["name"]):
        s += f" in {source}’s notation"
        if re.search(r"\(.*w", g["name"]):
            s += f", where {math('w')} generates the multiplicative group of the field with 9 elements"
    s += f", {typeset(r['about_group'])}" if r["about_group"] else ""
    if r["realisation"] == "exotic_by_list":
        realised = f"No, it is exotic, according to {source}’s lists. "
    else:
        realised = f"Yes, from {math(listed_html(r['listed_finite_groups']))}, according to {source}’s lists. "
    realised += "<b>The proofs are not published yet.</b>"
    found = (f'Found by {source}, number {r["listed_number"]} in <a href="{r["listed_url"]}">this file of their repository</a>. If you use it, please cite their '
             f'<a href="../references.html#PS21">paper</a> and <a href="../references.html#PS26">repository</a>. {methods_link("listed")}')
    facts = added_facts(r, s, out_s_order(r), realised, found, papers=papers)
    body = f"""
<h1>{r["id"]}</h1>
{first_line(r)}
{facts_list(known_as(related, papers) + with_punctured(r, facts, related, papers))}"""
    body += essentials_table(r, added_columns(p, "not recorded"))
    body += reference_list(r, papers)
    body += related_lists(r, related)
    return page(f"{r['id']}: fusion system on {g['name']}", body, root="../",
                description=f"Fusion system {r['id']} on {g['name']}, order {p}^{r['n']}, found by Parker and Semeraro.")


def small_entry(r, papers, related):
    """The page of a system that is not almost reduced, and was added later: see small_systems.py."""
    g, p, i, classes = r["group"], r["p"], r["id"], len(r["essentials"])
    s = f"{group(g['name'])}, SmallGroup({r['order']}, {g['small_group_id'][1]})"
    if r["constrained"]:
        realised = CONSTRAINED
    else:
        exotic = r["realisation"] == "exotic_by_theorem"
        realised = because_of_theorem(f'its <a href="../methods.html#small">reduction</a> {link(r["reduction"])} is' + " exotic" * exotic, exotic,
                                      cite(papers, f"BMOR21, {'Lemma 1.6' if exotic else 'Corollary D'}", "../"))
    found = "Found with Parker and Semeraro’s GAP package."
    if tuple(g["small_group_id"]) in COUNTED_BY_THEORY:
        found = "Found with a theoretical argument, then built and tested in GAP."
    if g["small_group_id"] == [15625, 38]:
        found = "Found with a theoretical argument, then built and tested in GAP. A separate search gave the same number on this group."
    facts = [
        (math("<i>S</i>"), s),
        (math("|Z(<i>S</i>)|, |<i>S</i>′|"), math(f"{power(p, g['centre_order'])}, {power(p, g['derived_order'])}")),
        (math(f"|{AUT_S}|"), f"{r['out_S']['aut_order']:,}"),
        out_s_order(r),
        (math(f"|{CORE}|"), math(power(p, r["core_order"]))),
        (math(f"|{FOCAL}|"), math(power(p, r["focal_order"])) + (" (all of <i>S</i>)" if r["focal_order"] == r["order"] else "")),
        *almost_reduced_facts(r),
        ("Constrained", "Yes" if r["constrained"] else "No"),
        ("Direct factors", factors_text({"factors": None, **r}) if r["computed_factors"] else INDECOMPOSABLE),
        ("From a finite group", full_stop(realised)),
        ("Source", f"{found} {methods_link('small')}"),
    ]
    body = f"""
<h1>{i}</h1>
{first_line(r)}
{facts_list(known_as(related, papers) + with_punctured(r, facts, related, papers))}"""
    body += essentials_table(r, added_columns(p, "not recorded"))
    body += related_lists(r, related)
    return page(f"{i}: fusion system on {g['name']}", body, root="../",
                description=f"Fusion system {i} on {g['name']}, order {p}^{r['n']}, not in the original database.")


def fibre_entry(r, papers, related, same):
    """The page of a system that was built from an almost simple group, and is not almost reduced: see fibre_products.py. same: the entries with the same A and R."""
    g, p, x = r["group"], r["p"], r["fibre_product"]
    shown, simple, extra = SHOWN[x["almost_simple"]]
    G, A, L, R = (math(f"<i>{letter}</i>") for letter in "GALR")
    added = f", with {extra}" if extra else ""
    if r["fusion_group"]:
        realised = f"{G} = {group(r['fusion_group'])}"
    else:
        realised = (f"{G} is the group of all pairs {math('(<i>a</i>, <i>r</i>)')} in {math('<i>A</i> × <i>R</i>')} with the same image in {math('<i>A</i>/<i>L</i>')}. "
                    f"Here {A} = {group(shown)}{added}, {L} = {group(simple)}, and {R} = SmallGroup({x['R'][0]}, {x['R'][1]}) has a map onto {math('<i>A</i>/<i>L</i>')}, which has order {x['quotient_order']}")
        others = [i for i in same if i != r["id"]]
        if others:
            realised += f". Other maps from {R} onto {math('<i>A</i>/<i>L</i>')} give {', '.join(map(link, others[:6]))}" + (f" and {len(others) - 6} more" if len(others) > 6 else "")
    facts = [
        (math("<i>S</i>"), f"{group(g['name'])}, SmallGroup({r['order']}, {g['small_group_id'][1]})"),
        (math("|Z(<i>S</i>)|, |<i>S</i>′|"), math(f"{power(p, g['centre_order'])}, {power(p, g['derived_order'])}")),
        (math(f"|{AUT_S}|"), f"{r['out_S']['aut_order']:,}"),
        out_s_order(r),
        (math(f"|{CORE}|"), math(power(p, r["core_order"]))),
        (math(f"|{FOCAL}|"), math(power(p, r["focal_order"]))),
        *almost_reduced_facts(r),
        ("Constrained", "No"),
        ("Direct factors", INDECOMPOSABLE),
        ("From a finite group", full_stop(realised)),
        ("Source", f"Built from {G}. Its reduction is {link(r['reduction'])}, the fusion system of {group(simple)}. {methods_link('almost-simple')}"),
    ]
    body = f"""
<h1>{r["id"]}</h1>
{first_line(r)}
{facts_list(known_as(related, papers) + with_punctured(r, facts, related, papers))}"""
    body += essentials_table(r, added_columns(p, "not recorded"))
    body += related_lists(r, related)
    return page(f"{r['id']}: fusion system on {g['name']}", body, root="../",
                description=f"Fusion system {r['id']} on {g['name']}, order {p}^{r['n']}, not in the original database.")


def other_product_entry(r, papers, related, by_id):
    """The page of a direct product that is not almost reduced: see other_products.py."""
    g, p, i, classes = r["group"], r["p"], r["id"], len(r["essentials"])
    number = f", SmallGroup({r['order']}, {g['small_group_id'][1]})" if g["small_group_id"] else ""
    entries = list(dict.fromkeys(f["system"] for f in r["computed_factors"]))
    decides = [f for f in entries if by_id[f]["realisation"] == r["realisation"]]
    realised = {
        "constrained": lambda: CONSTRAINED,
        "product": lambda: from_factors([]),
        "exotic": lambda: factors_are_exotic(decides),
    }.get(r["realisation"], lambda: factors_by_theorem(decides, r["realisation"] == "exotic_by_theorem"))()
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
        ("From a finite group", full_stop(realised)),
        ("Source", f"Built from its direct factors. {methods_link('products')}"),
    ]
    body = f"""
<h1>{i}</h1>
{first_line(r, "A direct product of fusion systems,")}
{facts_list(known_as(related, papers) + with_punctured(r, facts, related, papers))}"""
    body += essentials_table(r, added_columns(p, "not recorded"))
    body += related_lists(r, related)
    return page(f"{i}: fusion system on {g['name']}", body, root="../",
                description=f"Fusion system {i} on {g['name']}, order {p}^{r['n']}, a direct product.")


def removed_entry(i, copy):
    return page(f"{i}: removed", f"""
<h1>{i}</h1>
<p class="lead">Removed, because it was a damaged copy of <a href="{copy}.html">{copy}</a>.</p>
<p>{methods_link("damaged")}</p>""", root="../", description=f"{i} was a damaged copy of {copy}.")
