"""Whether the exotic fusion systems have a punctured group, from papers and from punctured.txt.

F has a punctured group if N_F(X) is constrained for every fully normalised subgroup X of order p, and it has none if some N_F(X) is
exotic: HLL22, Section 5. If C_F(X) is constrained then so is N_F(X), and if a finite group G realised N_F(X), then C_G(X) would realise
C_F(X), and C_G(X)/X would realise C_F(X)/X. punctured.g computes C_F(X), and punctured.txt has a line for every entry:

    ID yes                       every C_F(X) is constrained
    ID no IDs                    C_F(X)/O_p(C_F(X)) is one of these for some X, where the core is central. All of them are exotic
    ID open ID                   some C_F(X) is not constrained, and the ones that are not come from finite groups
    ID todo                      not worked out: an essential subgroup is not abelian and has order more than p^3

punctured() gives for each entry a record with answer ("yes", "no", "open" or "todo"), source (a paper and a place in it, or None if it was
calculated here), because (a reason, see site_entries.py) and systems (the IDs that the reason needs). Where a paper and the
calculation both have an answer, they have to agree.
"""

from pathlib import Path

RESULTS = Path(__file__).parent / "punctured.txt"


def from_papers(known, by_id):
    """{ID: (answer, paper, place)} from the families in families.py."""
    family = {f["key"]: f["members"] for f in known}
    out = {m["id"]: ("yes", "HLL22", "Theorem 4.1") for m in family["solomon"]}
    for m in family["polynomial"]:
        out[m["id"]] = "yes", "GPSvB25", "Remark 4.10"
    for m in family["clelland-parker"]:
        r = m["name"].endswith("R)")
        out[m["id"]] = ("yes", "HLL22", "Proposition 5.9") if r else ("no", "HLL22", "Proposition 5.11")
    for m in family["ruiz-viruel"]:
        out[m["id"]] = "yes", "HLL22", "Theorem 5.2(a)"
    for m in family["parker-stroth"]:
        if "second" not in m["name"]:
            out[m["id"]] = "yes", "HLL22", "Theorem 5.2(d)"
    for m in family["oliver"]:
        r = by_id[m["id"]]
        if m["aut_A"] or m["id"] in out:
            continue
        # With B, the cases are (a)(ii) and (iii). For p = 3 the paper leaves them out, because it takes them for fusion systems of 3D4(q).
        # If |S/Z| = p^3, Proposition 5.7(b) says that there is a punctured group. Theorem 5.2(b) leaves out this exception
        if not m["B"]:
            out[m["id"]] = "yes", "HLL22", "Proposition 5.7(a)"
        elif r["p"] > 3:
            out[m["id"]] = ("yes" if r["n"] == 4 else "no"), "HLL22", "Proposition 5.7(b)" if r["n"] == 4 else "Proposition 5.7"
    return out


def calculated():
    out = {}
    for line in RESULTS.read_text(encoding="utf-8").splitlines():
        if line and line[0] != "#":
            i, answer, *systems = line.split(" ")
            out[i] = answer, systems
    return out


def punctured(systems, known):
    by_id = {r["id"]: r for r in systems}
    exotic = lambda i: "exotic" in by_id[i]["realisation"]
    papers, results, out = from_papers(known, by_id), calculated(), {}
    for i, (answer, others) in results.items():
        if answer == "no" and not (others and all(map(exotic, others))) or answer == "open" and any(map(exotic, others)):
            raise ValueError(f"punctured.txt has the wrong reason for {i}")
    for r in systems:
        i = r["id"]
        if not exotic(i):
            continue
        if r.get("centraliser") and results[i] != ("no", [r["centraliser"]]):
            raise ValueError(f"punctured.txt and search_systems.py differ about {i}")
        factors = r.get("product_of") or r.get("factors") or [f["system"] for f in r.get("computed_factors") or []]
        bad = [f for f in dict.fromkeys(factors) if f and exotic(f)]
        paper, (answer, others) = papers.get(i), results.get(i, (None, []))
        if paper and answer in ("yes", "no", "open") and answer != paper[0]:
            raise ValueError(f"{i}: {paper[1]} says {paper[0]}, and punctured.txt says {answer}")
        if len(factors) > 1 and bad:
            out[i] = {"answer": "no", "source": None, "because": "product", "systems": bad[:1]}
        elif paper:
            out[i] = {"answer": paper[0], "source": [paper[1], paper[2]], "because": "paper", "systems": []}
        elif answer:
            out[i] = {"answer": answer, "source": None, "because": "calculated", "systems": others}
    missing = [r["id"] for r in systems if exotic(r["id"]) and r["almost_reduced"] and not r.get("inside") and r["id"] not in out]
    if missing:
        raise ValueError(f"no line in punctured.txt for {missing[:5]}, and {len(missing)} in all")
    return out
