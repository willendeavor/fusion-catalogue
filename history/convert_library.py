# Converts records of the Magma library to a plain data format.:
#
#   python -B convert_library.py 27.1 729.571 > converted.jsonl
#
# One JSON object per line. Elements of S are exponent vectors over its polycyclic generators g_1, ..., g_n.
#   S            p, n and the relations that are not trivial: "powers" g_i^p, "commutators" [g_i, g_j] for i > j
#   aut_S        order of Aut_F(S), and automorphisms that generate it together with Inn(S)
#   essentials   one E per F-class: "basis" is its canonical polycyclic sequence, "order" is |Aut_F(E)|, and
#                "automorphisms" generate Aut_F(E) together with Aut_S(E)
# An automorphism is the list of images of g_1, ..., g_n or of the basis, in that order.

import json
import math
import random
import re
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import magma_records as cat
from check_records import Automisers, Table


def canonical_basis(G, p, H):
    """The polycyclic sequence of H with leading exponents 1 and zeros at the other leading positions."""
    basis = []
    for g in reversed(H.pcgs):
        g = G.pow(g, pow(g[cat.depth(g)], -1, p))
        for h in basis:
            g = G.mul(g, G.pow(h, -g[cat.depth(h)] % p))
        basis.insert(0, g)
    return basis


def p_prime_part(table, base, phi, p):
    """The power of phi of order prime to p that generates the p'-part of <phi>."""
    then, k, x = Automisers._then, 1, phi
    while not np.array_equal(x[base], base):
        x, k = then(x, phi), k + 1
    q = 1
    while k % (q * p) == 0:
        q *= p
    x = phi
    for _ in range(q - 1):
        x = then(x, phi)
    return x


def few_generators(table, base, inner, maps, order, p):
    """A few p'-elements that generate <maps>, of the given order, together with inner."""
    base, rng = np.array(base), random.Random(1)
    if Automisers(table, base, inner, order).size() == order:
        return []
    pool = [maps[i % len(maps)] for i in range(max(10, len(maps)))]
    def element():
        for _ in range(20):
            i, j = rng.sample(range(len(pool)), 2)
            pool[i] = Automisers._then(pool[i], pool[j])
        return p_prime_part(table, base, pool[i], p)
    for size in range(1, 6):
        for _ in range(12):
            chosen = [element() for _ in range(size)]
            if Automisers(table, base, inner + chosen, order).size() == order:
                return chosen
    raise ValueError("no small generating set found")


def load(ident):
    """As check_paper.load, but the numberings of the generators of S are only worked out as they are needed."""
    order, index = map(int, ident.split("."))
    p = next(q for q in (2, 3, 5, 7) if order % q == 0)
    n = round(math.log(order, p))
    text = (cat.DATA / f"p_{p}/n_{n}/FS_p{p}_n{n}_{index:05}.m").read_text(encoding="latin-1")
    letter, code = re.search(r"\b([BS]) :=\s*PCGroup\(\\\[(.*?)\]\)", text, re.S).groups()
    G = cat.decode_compact([int(x) for x in code.split(",")])
    if letter == "S":
        return p, n, [G], text
    S = cat.MagmaGenerators(G, p, cat.parse_generators(G, re.search(r"S := sub<B \| \{(.*?)\}>", text, re.S)[1], "B"))
    return p, n, (x.presentation() for x in S.reorderings()), text


def convert(ident):
    p, n, candidates, text = load(ident)
    stored = text[text.index("EssentialData := [];"):text.rindex("R := rec< FusionRecord")]
    for G in candidates:
        try:
            essentials = cat.read_essentials(G, p, stored)
            break
        except ValueError:
            pass
    else:
        raise ValueError("no numbering of the generators fits")
    table, gens = Table(G, p), [G.gen(j) for j in range(n)]
    vector = lambda x: [int(x) // w % p for w in table.weights]
    rows = []
    for E, info, maps in essentials:
        basis = canonical_basis(G, p, E)
        index = [table.index(x) for x in basis]
        whole = lambda f: table.homomorphism(index, [table.index(f(x)) for x in basis])
        # N_S(E), as the stabiliser of the canonical basis of E under conjugation
        key = lambda K: tuple(canonical_basis(G, p, K))
        act = lambda basis, x: key(cat.Subgroup(G, p, cat.closure(G, p, [G.conj(b, x) for b in basis]).pcgs))
        normaliser = cat.stabiliser(cat.closure(G, p, gens), key(E), act).pcgs
        inner = [whole(lambda b, x=x: G.conj(b, x)) for x in normaliser]
        chosen = few_generators(table, index, inner, [whole(f) for f in maps], info["aut_order"], p)
        rows.append({"basis": [list(x) for x in basis], "order": info["aut_order"],
                     "automorphisms": [[vector(phi[i]) for i in index] for phi in chosen]})
    whole_group = next(r for r in rows if len(r["basis"]) == n)
    commutator = lambda i, j: G.mul(G.inv(G.mul(gens[j], gens[i])), G.mul(gens[i], gens[j]))
    return {"id": ident, "p": p, "n": n,
            "S": {"powers": [[i + 1, list(x)] for i in range(n) if any(x := G.pow(gens[i], p))],
                  "commutators": [[i + 1, j + 1, list(x)] for i in range(n) for j in range(i) if any(x := commutator(i, j))]},
            "aut_S": {k: whole_group[k] for k in ("order", "automorphisms")},
            "essentials": [r for r in rows if r is not whole_group]}


if __name__ == "__main__":
    sys.stdout.reconfigure(newline="\n")
    for ident in sys.argv[1:]:
        print(json.dumps(convert(ident), separators=(",", ":")))
