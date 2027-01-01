# What the pages of the website have in common: the frame of a page, the notation, links and lists.

import html
import os
import re

from build_catalogue import VERSION

REPO = "https://github.com/willendeavor/fusion-catalogue"
MAGMA = "https://github.com/willendeavor/fusion-systems"
ORIGINAL = "https://github.com/chris1961parker/Fusion-Systems"
# The catalogue is a tab of this website, so every page starts with the website's menu.
# Set SITE to an empty text for links that work in a local preview of the website.
SITE = os.environ.get("SITE", "https://willendeavor.github.io")
SITE_MENU = [("Code", "/code/"), ("Maths", "/maths/"), ("Calligraphy", "/calligraphy/"), ("Small Fusion Systems", ""),
             ("Resources", "/resources/"), ("About", "/about/"), ("Now", "/now/")]
LIST_LIMIT = 60     # longest list of related systems shown on an entry


################################ Notation ################################

NAME = re.compile(
    r"(?P<library>SmallGroup\(\d+,\d+\))"
    r"|(?P<blackburn>B\(\d,\d;\d,\d,\d,\d\))"
    r"|(?P<semilinear>PGammaL)\((?P<over>\d+,\d+)\)"
    r"|(?P<twist>[23]?)(?<![A-Za-z])(?P<lie>[A-G])\((?P<rank>\d+),(?P<q>\d+)\)(?P<prime>'?)"
    r"|(?P<matrix>[A-Z]{2,4})(?P<sign>[+-]?)\((?P<dim>\d+),(?P<ring>[^)]+)\)"
    r"|(?P<wreath>wr)"
    r"|(?P<sporadic>M(?!\w)|HN|HS|McL|Suz|Ly|Th|O'N|He(?!\d)|B(?!\d))"
    r"|(?P<family>[A-Z][a-z]?|SD|OD)(?P<size>\d+)(?P<derived>'?)"
    r"|\^(?P<power>\d+)"
    r"|(?P<other>[*:.()])")
OPERATORS = {"*": " × ", ":": " ⋊ ", ".": " . ", "(": "(", ")": ")"}


# Names of groups in Parker and Semeraro's lists: see list_systems.py. Their other names are typeset like all groups
LISTED_NAME = re.compile(r"GRPS39 \d+|[ST]\([\d,w^]+\)|S_\w\(25\)|UT_3\(27\)")
GREEK = {"Omega": "Ω", "Gamma": "Γ", "sigma": "σ", "delta": "δ", "phi": "φ", "psi": "ψ", "gamma": "γ"}


def listed_html(text):
    """Typeset what those lists say, such as Omega_8^+(8) or PSU_5(49).<phi^2>."""
    text = html.escape(text, quote=False)
    for word, letter in GREEK.items():
        text = text.replace(word, letter)
    text = re.sub(r"\^([-+]|\d+)", r"<sup>\1</sup>", re.sub(r"_(\w)(?!\w)|_(\d+)", lambda m: f"<sub>{m[1] or m[2]}</sub>", text))
    return text.replace(" x ", " × ").replace(",", ", ").replace(",  ", ", ").replace("'", "′")


def group_html(name):
    """Typeset a MAGMA GroupName. Fails on anything it does not recognise rather than guess."""
    if LISTED_NAME.fullmatch(name):
        return listed_html(name)
    out, end = [], 0
    for m in NAME.finditer(name):
        if m.start() != end:
            raise ValueError(f"cannot typeset {name!r}")
        end = m.end()
        if m["library"]:
            out.append(m["library"].replace(",", ", "))
        elif m["blackburn"]:
            out.append(m["blackburn"].replace(",", ", ").replace(";", "; "))
        elif m["semilinear"]:
            out.append("PΓL<sub>{}</sub>({})".format(*m["over"].split(",")))
        elif m["lie"]:
            out.append((f"<sup>{m['twist']}</sup>" if m["twist"] else "") + f"{m['lie']}<sub>{m['rank']}</sub>({m['q']}){'′' * len(m['prime'])}")
        elif m["matrix"]:
            sign = f"<sup>{m['sign']}</sup>" if m["sign"] else ""
            out.append(f"{m['matrix']}{sign}<sub>{m['dim']}</sub>({m['ring'].replace('Z/', 'ℤ/')})")
        elif m["wreath"]:
            out.append(" ≀ ")
        elif m["sporadic"]:
            out.append(m["sporadic"].replace("'", "′"))
        elif m["family"]:
            out.append(f"{m['family']}<sub>{m['size']}</sub>{'′' * len(m['derived'])}")
        elif m["power"]:
            out.append(f"<sup>{m['power']}</sup>")
        else:
            out.append(OPERATORS[m["other"]])
    if end != len(name):
        raise ValueError(f"cannot typeset {name!r}")
    return "".join(out)


def group(name):
    return f'<span class="g" title="{html.escape(name)}">{group_html(name)}</span>'


def math(text):
    return f'<span class="g">{text}</span>'


FUSION = "<i>F</i>"
AUT_S, OUT_S = f"Aut<sub>{FUSION}</sub>(<i>S</i>)", f"Out<sub>{FUSION}</sub>(<i>S</i>)"
CORE = f"<i>O</i><sub><i>p</i></sub>({FUSION})"
FOCAL = f"foc({FUSION})"
RESIDUAL = f"<i>O</i><sup><i>p</i>′</sup>({FUSION})"
HYPERFOCAL = f"<i>O</i><sup><i>p</i></sup>({FUSION})"
REDUCTION = f"<i>O</i><sup><i>p</i></sup>(<i>C</i><sub>{FUSION}</sub>(<i>Q</i>)/<i>Z</i>(<i>Q</i>))"


def power(p, m):
    """The order m of a p-group, as 1 or p^k."""
    k = 0
    while m > 1:
        m, k = m // p, k + 1
    return "1" if k == 0 else f"{p}" if k == 1 else f"{p}<sup>{k}</sup>"


def plural(n, one, many=None):
    return f"{n:,} {one if n == 1 else many or one + 's'}"


def sentence(text):
    return text[0].upper() + text[1:] + "."


def system_name(name):
    """F(3^4, 3).2 as printed in a paper."""
    return re.sub(r"(\d)\^(\d)", r"\1<sup>\2</sup>", name).replace("F(", f"{FUSION}(")


def family_name(text):
    """What a paper calls a fusion system, from families.py, such as F_7^1(4_1) or O^7'(F(2, 9, R))."""
    text = html.escape(text, quote=False)
    text = re.sub(r"\bF(?=[_(,]|$)", FUSION, text)
    text = re.sub(r"\^(\w+)('?)", lambda m: f"<sup>{m[1]}{'′' * len(m[2])}</sup>", re.sub(r"_(P|\d+)", r"<sub>\1</sub>", text))
    text = text.replace("O<sup>", "<i>O</i><sup>").replace("<sub>P</sub>", "<sub><i>P</i></sub>")
    return re.sub(r"(?<![\w<&/])([QR](?=\))|[pr](?= =)|A(?= not))", r"<i>\1</i>", text)


def family_text(text):
    """The description of a family in families.py."""
    text = re.sub(r"\^\(([^)]+)\)", lambda m: f"^{m[1].replace(' ', '')}", text)
    text = re.sub(r"\^([\w+−]+)", r"<sup>\1</sup>", re.sub(r"\bF_(\d)\^(\d)", r"F<sub>\1</sub><sup>\2</sup>", html.escape(text, quote=False)).replace(")_P", ")<sub>P</sub>"))
    text = re.sub(r"(?<![A-Za-z])(PSL|PSp|SL|G)(\d)(?=\()", r"\1<sub>\2</sub>", text).replace("Spin7(", "Spin<sub>7</sub>(").replace("Co3", "Co<sub>3</sub>")
    return re.sub(r"(?<![A-Za-z</&’])([BFHPQRSVijnpqr]|A(?=,| is\b| of index))(?![A-Za-z>’′])", r"<i>\1</i>", text)


def typeset(text):
    """The mathematics in a title or a sentence from literature.py, which are plain text."""
    text = html.escape(text, quote=False)
    text = re.sub(r"\^(\w+)", r"<sup>\1</sup>", text)
    text = re.sub(r"\b3D4(?=\()", "<sup>3</sup>D<sub>4</sub>", text)
    text = re.sub(r"(?<![A-Za-z])(PSL|PSU|PGL|PSp|SL|SU|Sp|G|M|J|Co|Fi|PΩ|Ω|RV)(\d+)([+-]?)",
                  lambda m: f"{m[1]}<sub>{m[2]}</sub>" + (f"<sup>{m[3].replace('-', '−')}</sup>" if m[3] else ""), text)
    text = text.replace("F_Sol", "F<sub>Sol</sub>")
    return re.sub(r"(?<![A-Za-z<&/])([pqlnS])(?![A-Za-z>′’])", r"<i>\1</i>", text)


def shape_html(name):
    """The name of a group, or "order 3125" when only that is known."""
    if name.startswith("SmallGroup"):
        return name.replace(",", ", ")
    return f"order {int(name[6:]):,}" if name.startswith("order ") else group_html(name)


################################ Pages, links and lists ################################

def page(title, body, root="", current="", description=""):
    links = [("index.html", "Overview"), ("browse.html", "Browse"), ("families.html", "Families"), ("references.html", "References"), ("methods.html", "Methods"), ("about.html", "About")]
    nav = "".join(f'<a href="{root}{url}"{" aria-current=page" if url == current else ""}>{text}</a>' for url, text in links)
    menu = "".join(f'<li><a href="{SITE + path}">{text}</a></li>' if path else f'<li><a href="{root}index.html" aria-current="true">{text}</a></li>'
                   for text, path in SITE_MENU)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="icon" href="{root}icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{root}style.css">
</head>
<body{' class="entry"' if root else ""}>
<header>
<div class="site-menu"><a href="{SITE}/">Wilbur Halford</a><nav aria-label="Website"><ul>{menu}</ul></nav></div>
<div class="wrap"><a class="home" href="{root}index.html">Small Fusion Systems</a><nav aria-label="Catalogue">{nav}</nav></div>
</header>
<main class="wrap">
{body}
</main>
<footer><div class="wrap"><span>Version {VERSION}</span><a href="{root}about.html#cite">How to cite</a><a href="{root}about.html">Sources and limits</a></div></footer>
</body>
</html>
"""


def cite(papers, source, root=""):
    """A link to a paper on the references page, from "key, place"."""
    key, _, place = source.replace("arXiv:2003.01600", "PS21").partition(", ")
    names = re.sub(r"\b(?:[A-Z]\. )+", "", papers[key]["authors"]).split(", ")
    names = names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]
    return f'<a href="{root}references.html#{key}">{names}</a>' + (f", {typeset(place)}" if place else "")


def id_list(ids, folder=""):
    return '<ul class="ids">' + "".join(f'<li><a href="{folder}{i}.html">{i}</a></li>' for i in ids) + "</ul>"


def paper_label(r):
    """F(5^6, 630, 1) for a system listed in the paper, and the finite group for the others. For a system built from a
    product, what it is in that product."""
    if "inside" in r and not r["fusion_group"]:
        return built_label(r)
    if r.get("label"):
        return math(system_name(r["label"]))
    return group(r["fusion_group"]) if r["fusion_group"] else ""


def built_label(r, link=lambda i: i):
    a, b = r["inside"]
    whole = f"{link(a)} ≀ C<sub>2</sub>" if r["swaps_factors"] else f"{link(a)} × {link(b)}"
    return math((f"index {r['index_in_product']} in " if r["index_in_product"] > 1 else "") + whole)


def paper_list(systems, folder=""):
    return '<ul class="ids">' + "".join(f'<li><a href="{folder}{r["id"]}.html">{r["id"]}</a> {paper_label(r)}</li>' for r in systems) + "</ul>"


def factor_kind(r):
    """0 if no direct factors are known, 1 if they were recorded, 2 if they were calculated here."""
    return 1 if r.get("product_of") else 2 if r.get("computed_factors") else int(bool(r.get("factors")))
