# Rechecks the systems with a normal p-subgroup that were settled by computation, independently of the search that
# proposed them. With Q = O_p(F), the smaller system is R = O^p(C_F(Q)/Z(Q)), on a group T/(T n Z(Q)).
#
#   python -B history/check_reductions.py RECORDS.jsonl < pairs        (each line: a system and the entry it reduces to)
#
# For each pair it compares with that entry: the group, up to isomorphism; |Out_R|; and the number, orders and
# |O^p'(Out)| of the classes of essential subgroups. This does not construct an isomorphism of fusion systems.

import collections
import json
import math
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import magma_records as cat
import match_groups
from check_records import Automisers


class System:
    def __init__(self, d):
        self.d, self.p, self.n = d, d["p"], d["n"]
        self.G = match_groups.presentation(self.p, self.n, d["S"])
        self.C = C = match_groups.Coloured(self.G, self.p)
        self.t = t = C.t
        self.gens = [self.G.gen(j) for j in range(self.n)]
        every = np.arange(t.q)
        self.conj = [np.asarray(c) for c in C.conj]
        self.parts = []
        for e in [{"basis": [list(g) for g in self.gens], **d["aut_S"]}, *d["essentials"]]:
            basis = [t.index(x) for x in e["basis"]]
            maps = [t.homomorphism(basis, [t.index(x) for x in im]) for im in e["automorphisms"]]
            E = self.sub(e["basis"])
            mask = self.mask(E)
            # conjugation by N_S(E)
            for x in self.normaliser(mask):
                c = every
                for j, k in enumerate(x):
                    for _ in range(k):
                        c = self.conj[j][c]
                maps.append(np.where(mask, c, -1))
            self.parts.append((E, mask, maps, e["order"]))

    def vec(self, x):
        return tuple(int(x) // w % self.p for w in self.t.weights)

    def sub(self, elements, normal=()):
        return cat.closure(self.G, self.p, [tuple(x) for x in elements], normal_in=normal)

    def mask(self, H):
        m = np.zeros(self.t.q, dtype=bool)
        m[self.t.products([self.t.index(x) for x in H.pcgs])] = True
        return m

    def from_mask(self, m):
        """The subgroup with these elements"""
        H = self.sub([])
        idx = np.nonzero(m)[0]
        # elements are numbered by exponent vector, so one of each depth is enough
        first = {}
        for w, j in zip(self.t.weights, range(self.n)):
            of_depth = idx[(idx >= w) & (idx < w * self.p)]
            if len(of_depth):
                first[j] = self.vec(of_depth[0])
        return cat.Subgroup(self.G, self.p, list(first.values()))

    def normaliser(self, mask):
        start = np.packbits(mask).tobytes()
        def act(point, x):
            m = np.unpackbits(np.frombuffer(point, dtype=np.uint8))[:self.t.q].astype(bool)
            idx = np.nonzero(m)[0]
            for j, k in enumerate(x):
                for _ in range(k):
                    idx = self.conj[j][idx]
            new = np.zeros(self.t.q, dtype=bool)
            new[idx] = True
            return np.packbits(new).tobytes()
        return cat.stabiliser(self.sub(self.gens), start, act).pcgs

    def core(self):
        m = np.logical_and.reduce([mask for _, mask, _, _ in self.parts])
        maps = [phi for _, _, ms, _ in self.parts for phi in ms] + self.conj
        while True:
            new = m.copy()
            for phi in maps:
                idx = np.nonzero(new)[0]
                new[idx] = m[phi[idx]]
            if (new == m).all():
                return m
            m = new


def then(a, b):
    return np.where(a >= 0, b[a], -1)


def coprime(maps, base, p):
    """The p'-parts of enough elements of <maps> to generate O^p of it together with conjugates"""
    rng, res = np.random.default_rng(1), []
    if not maps:
        return []
    pool = [maps[i % len(maps)] for i in range(max(8, len(maps)))]
    for step in range(40 + 2 * len(pool)):
        i, j = rng.choice(len(pool), 2, replace=False)
        pool[i] = then(pool[i], pool[j])
        x = pool[i]
        k = 1
        while not np.array_equal(x[base], base):
            x, k = then(x, pool[i]), k + 1
        q = 1
        while k % (q * p) == 0:
            q *= p
        if k > q:
            y = pool[i]
            for _ in range(q - 1):
                y = then(y, pool[i])
            res.append(y)
    return res


def group_order(s, base, maps):
    """|<maps>| on <base>, by a randomised stabiliser chain run until it stops growing"""
    return Automisers(s.t, base, maps, 10 ** 30).size()


def fixing(s, part, Q):
    """Generators of the automorphisms in this part that are trivial on Q, with their order"""
    E, mask, maps, order = part
    lifts = []
    H = Q
    for x in reversed(E.pcgs):          # upwards, so that each step has index p
        if x not in H:
            H = s.sub(H.pcgs + [x])
            lifts.append(x)
    base = [s.t.index(x) for x in Q.pcgs + lifts]
    chain = Automisers(s.t, base, maps, order)
    if chain.size() != order:
        raise ValueError("automiser of the wrong order")
    k = len(Q.pcgs)
    return chain.levels[k][0] if k < len(base) else [], base


def reduce(s):
    p, t, G = s.p, s.t, s.G
    qmask = s.core()
    Q = s.from_mask(qmask)
    centre = np.ones(t.q, dtype=bool)
    every = np.arange(t.q)
    for x in Q.pcgs:
        centre &= s.C.mul(every, np.full(t.q, t.index(x))) == s.C.mul(np.full(t.q, t.index(x)), every)
    Z = qmask & centre                                       # Z(Q); centre is C_S(Q)
    # T: the hyperfocal subgroup of C_F(Q), closed under all of F
    found, kernels = [], []
    allmaps = [phi for _, _, ms, _ in s.parts for phi in ms]
    for part in s.parts:
        K, base = fixing(s, part, Q)
        kernels.append(K)
        inside = np.nonzero(part[1] & centre)[0]
        cen = s.from_mask(part[1] & centre)
        for phi in coprime(K, np.array(base), p):
            for x in cen.pcgs:
                i = t.index(x)
                found.append(s.vec(s.C.mul(s.C.inverse[[i]], phi[[i]])[0]))
    T = s.sub(found, normal=s.gens)
    while True:
        m = s.mask(T)
        out = [s.vec(phi[t.index(x)]) for phi in allmaps for x in T.pcgs if phi[t.index(x)] >= 0 and not m[phi[t.index(x)]]]
        if not out:
            break
        T = s.sub(T.pcgs + out, normal=s.gens)
    tm = s.mask(T)
    W = s.from_mask(tm & Z)
    # T/W on its own presentation
    comb = {cat.depth(x): (x, False) for x in W.pcgs}
    top = [x for x in T.pcgs if cat.depth(x) not in comb]
    adapted = cat.Subgroup(G, p, W.pcgs + top)
    keep = [cat.depth(x) not in comb for x in adapted.pcgs]
    coords = lambda x: tuple(e for e, k in zip(adapted.sift(x)[0], keep) if k)
    k = len(top)
    P = cat.PCGroup([p] * k, {i: coords(G.pow(x, p)) for i, x in enumerate(top)},
                    {(i, j): coords(G.conj(top[j], top[i])) for j in range(k) for i in range(j)})
    small = System.__new__(System)
    small.G, small.p, small.n = P, p, k
    small.C = match_groups.Coloured(P, p)
    small.t, small.conj, small.gens = small.C.t, small.C.conj, [P.gen(j) for j in range(k)]
    # the quotient map T -> T/W on elements
    down = np.full(t.q, -1)
    elements = t.products([t.index(x) for x in top])
    images = small.t.products([small.t.index(g) for g in small.gens])
    for w in np.nonzero(tm & Z)[0]:
        down[t.times(elements, int(w))] = images
    up = np.empty(small.t.q, dtype=np.int64)
    up[images] = elements
    def induced(phi, mask):
        """The map on (E n T)W/W, for phi on E"""
        have = np.nonzero(mask & tm)[0]
        res = np.full(small.t.q, -1)
        res[down[have]] = down[phi[have]]
        return res
    # Aut_R(T/W): automorphisms of TQ that fix Q, from the parts that contain TQ
    TQ = s.sub(T.pcgs + Q.pcgs)
    tqm = s.mask(TQ)
    maps = [np.where(tqm, phi, -1) for _, mask, ms, _ in s.parts if mask[tqm].all() for phi in ms] + [np.where(tqm, c, -1) for c in s.conj]
    lifts, H = [], Q
    for x in reversed(TQ.pcgs):
        if x not in H:
            H = s.sub(H.pcgs + [x])
            lifts.append(x)
    base = [t.index(x) for x in Q.pcgs + lifts]
    chain = Automisers(t, base, maps, 10 ** 30)
    K = chain.levels[len(Q.pcgs)][0] if lifts else []
    acts = [induced(phi, tqm) for phi in coprime(K, np.array(base), p)]
    sbase = [small.t.index(g) for g in small.gens]
    inner = [np.asarray(c) for c in small.conj]
    small_aut = acts + inner
    centre_small = np.logical_and.reduce([c == np.arange(small.t.q) for c in small.conj])
    out_T = group_order(small, sbase, small_aut) // (small.t.q // int(centre_small.sum()))
    # the essential subgroups
    classes = collections.Counter()
    seen = set()
    moves = small_aut
    outer = [induced(phi, np.ones(t.q, dtype=bool)) for phi in s.parts[0][2]] + [induced(c, np.ones(t.q, dtype=bool)) for c in s.conj]
    for part, K in zip(s.parts[1:], kernels[1:]):
        m = part[1] & tm
        idx = np.nonzero(m)[0]
        im = np.zeros(small.t.q, dtype=bool)
        im[down[idx]] = True
        if im.all() or not K:
            continue
        E = small.from_mask(im)
        eb = [small.t.index(x) for x in E.pcgs]
        full = [induced(phi, part[1]) for phi in K]
        # O^p' of the group on E n T: generated by its p-elements
        order = group_order(small, eb, full)
        # essential only if a Sylow p-subgroup of the action is not normal
        sylow = p ** next(k for k in range(60) if order % p ** (k + 1))
        inn = int(im.sum()) // int(np.logical_and.reduce([small.C.comm(np.nonzero(im)[0], np.full(int(im.sum()), b)) == 0 for b in eb]).sum())
        ps = p_generated(small, eb, full, p)
        if ps <= sylow:
            continue
        key = im.tobytes()
        orbit, todo = {key}, [im]
        while todo:
            a = np.nonzero(todo.pop())[0]
            for phi in outer:
                b = np.zeros(small.t.q, dtype=bool)
                b[phi[a]] = True
                if b.tobytes() not in orbit:
                    orbit.add(b.tobytes())
                    todo.append(b)
        orbit -= seen
        seen |= orbit
        left = set(orbit)
        while left:
            todo = [left.pop()]
            while todo:
                a = np.nonzero(np.frombuffer(todo.pop(), dtype=bool))[0]
                for phi in moves:
                    b = np.zeros(small.t.q, dtype=bool)
                    b[phi[a]] = True
                    b = b.tobytes()
                    if b in left:
                        left.remove(b)
                        todo.append(b)
            classes[int(im.sum()), ps // inn] += 1
    return int(qmask.sum()), small, out_T, classes


def p_generated(s, base, maps, p):
    """|O^p'(<maps>)|: the normal closure of the p-parts of some elements that include a Sylow p-subgroup's worth"""
    whole = group_order(s, base, maps)
    sylow = p ** next(k for k in range(60) if whole % p ** (k + 1))
    rng, res = np.random.default_rng(2), []
    pool = [maps[i % len(maps)] for i in range(max(8, len(maps)))]
    at = np.array(base)
    for _ in range(40):
        i, j = rng.choice(len(pool), 2, replace=False)
        pool[i] = then(pool[i], pool[j])
        x, k = pool[i], 1
        while not np.array_equal(x[at], at):
            x, k = then(x, pool[i]), k + 1
        r = k
        while r % p == 0:
            r //= p
        if r < k:
            y = pool[i]
            for _ in range(r - 1):
                y = then(y, pool[i])
            res.append(y)
    if not res:
        return 1
    # close under conjugation by the generators
    group = Automisers(s.t, base, res, 10 ** 30)
    inverse = []
    for h in maps:
        inv = np.full(len(h), -1)
        inv[h[h >= 0]] = np.nonzero(h >= 0)[0]
        inverse.append(inv)
    grown = True
    while grown:
        grown = False
        for g in list(res):
            for h, inv in zip(maps, inverse):
                y = then(then(inv, g), h)
                if tuple(y[at]) not in group:
                    res.append(y)
                    grown = True
                    group = Automisers(s.t, base, res, 10 ** 30)
    if group.size() % sylow:
        raise ValueError("not enough p-elements found")
    return group.size()


def signature(s):
    """The same numbers for a catalogue entry"""
    t, p = s.t, s.p
    centre = int(np.logical_and.reduce([c == np.arange(t.q) for c in s.conj]).sum())
    classes = collections.Counter()
    for E, mask, maps, order in s.parts[1:]:
        base = [t.index(x) for x in E.pcgs]
        idx = np.nonzero(mask)[0]
        inn = len(idx) // int(np.logical_and.reduce([s.C.comm(idx, np.full(len(idx), b)) == 0 for b in base]).sum())
        classes[len(idx), p_generated(s, base, maps, p) // inn] += 1
    return s.parts[0][3] // (t.q // centre), classes


def check(job):
    ident, record, target, small = job
    start = time.time()
    try:
        core, R, out, classes = reduce(System(record))
        T = System(small)
        want = signature(T)
        same = R.t.q == T.t.q and match_groups.isomorphism(R.C, T.C, limit=60) is not None
        ok = same and out == want[0] and classes == want[1]
        return ident, target, core, "agrees" if ok else f"DIFFERS group {same} {R.t.q}/{T.t.q} out {out}/{want[0]} essentials {dict(classes)}/{dict(want[1])}", round(time.time() - start, 1)
    except Exception as e:
        return ident, target, 0, f"FAILED {type(e).__name__}: {e}", round(time.time() - start, 1)


if __name__ == "__main__":
    records = {d["id"]: d for d in map(json.loads, open(sys.argv[1], encoding="utf-8"))}
    jobs = [(a, records[a], b, records[b]) for a, b in map(str.split, sys.stdin)]
    with ProcessPoolExecutor(int(sys.argv[2]) if len(sys.argv) > 2 else None) as e:
        for r in e.map(check, jobs):
            print(*r, flush=True)
