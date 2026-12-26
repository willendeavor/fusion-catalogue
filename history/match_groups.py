# Isomorphisms between p-groups given by polycyclic presentations, for groups that have no SmallGroup ID in the library.
#
# isomorphism(G, H) returns an isomorphism as an array on the numbered elements, or None if there is none. Every
# isomorphism returned has been checked on the whole group, so a match is always right. Colours that isomorphisms
# preserve rule most pairs out; the search over the rest is exhaustive unless it runs out of time (Undecided).

import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import magma_records as cat
from check_records import Table


class Undecided(Exception):
    pass


def presentation(p, n, data):
    """The PCGroup with the relations of convert_library.py"""
    G = cat.PCGroup([p] * n, {i - 1: tuple(x) for i, x in data["powers"]}, {})
    # g_i^g_j = g_i [g_i, g_j], and the later relations are needed to multiply that out: here g_i is just a digit
    for i, j, x in sorted(data["commutators"], key=lambda r: (-r[1], -r[0])):
        g = tuple(int(k == i - 1) for k in range(n))
        G.conjugates[j - 1, i - 1] = G.mul(g, tuple(x))
        G.cache.clear()
    return G


class Coloured:
    """A p-group with colours on its elements that every isomorphism preserves."""

    def __init__(self, G, p):
        self.G, self.t = G, Table(G, p)
        t, q = self.t, self.t.q
        self.p, everything = p, np.arange(q)
        self.power = everything
        for _ in range(p - 1):
            self.power = self.mul(self.power, everything)
        # x^-1 = x^(p^n - 1), by repeated p-th powers
        res, y = np.zeros(q, dtype=np.int64), everything
        while y.any():
            for _ in range(p - 1):
                res = self.mul(res, y)
            y = self.power[y]
        self.inverse = res
        gens = [t.index(G.gen(j)) for j in range(G.n)]
        self.conj = [self.mul(np.full(q, self.inverse[g]), self.mul(everything, np.full(q, g))) for g in gens]
        # conjugacy classes
        label = everything.copy()
        while True:
            new = label.copy()
            for c in self.conj:
                np.minimum.at(new, c, new)
                new = np.minimum(new, new[c])
            if (new == label).all():
                break
            label = new
        self.classes = label
        size = np.bincount(label, minlength=q)[label]
        full = [cat.Subgroup(G, p, [G.gen(j) for j in range(G.n)])]
        while full[-1].rank:
            top = full[-1].pcgs
            full.append(cat.closure(G, p, [G.pow(x, p) for x in top] + [G.mul(G.inv(x), G.conj(x, G.gen(j)))
                                                                       for x in top for j in range(G.n)],
                                    normal_in=[G.gen(j) for j in range(G.n)]))
        self.series = full
        layer = np.zeros(q, dtype=np.int64)
        subgroups = [t.products([t.index(x) for x in H.pcgs]) for H in full]
        for elements in subgroups[1:]:
            layer[elements] += 1
        self.colour = self._names(np.stack([size, layer], 1))
        small = [s for s in subgroups[1:-1]]
        for _ in range(4):
            c, columns = self.colour, [self.colour, self.colour[self.power]]
            weight = HASH[c]
            roots = np.zeros(q, dtype=np.uint64)
            np.add.at(roots, self.power, weight)
            columns.append(roots)
            for elements in small:                  # the colours in the coset x H
                if len(elements) > 700:
                    continue
                total = np.zeros(q, dtype=np.uint64)
                for h in elements:
                    total += weight[t.times(everything, int(h))]
                columns.append(total)
            new = self._names(np.stack([x.astype(np.uint64) for x in columns], 1))
            if len(np.unique(new)) == len(np.unique(c)):
                break
            self.colour = new

    def _names(self, rows):
        """A hash of each row: the same row has the same name in every group."""
        res = np.zeros(len(rows), dtype=np.uint64)
        for k in range(rows.shape[1]):
            x = rows[:, k].astype(np.uint64)
            res = (res ^ (x + np.uint64(0x9E3779B97F4A7C15) + (res << np.uint64(6)) + (res >> np.uint64(2)))) * np.uint64(0xBF58476D1CE4E5B9)
            res ^= res >> np.uint64(31)
        return (res % np.uint64(len(HASH))).astype(np.int64)

    def mul(self, xs, ys):
        xs = np.array(xs)
        for j, w in enumerate(self.t.weights):
            digits = ys // w % self.p
            for e in range(1, self.p):
                todo = digits >= e
                xs[todo] = self.t.right[j][xs[todo]]
        return xs

    def comm(self, xs, ys):
        return self.mul(self.mul(self.inverse[xs], self.inverse[ys]), self.mul(xs, ys))

    def key(self):
        return tuple(np.unique(self.colour, return_counts=True)[k].tobytes() for k in (0, 1))


HASH = np.random.default_rng(7).integers(1, 2 ** 63, size=2 ** 22, dtype=np.uint64)


def recipes(C, gens):
    """A polycyclic sequence of H = <gens>, each term a generator, or a power or commutator of earlier terms, which
    follows the lower exponent-p central series of H. The generators must be independent modulo the Frattini subgroup."""
    G, p, t = C.G, C.p, C.t
    vec = lambda x: tuple(int(x) // w % p for w in t.weights)
    start = [vec(g) for g in gens]
    series = [cat.closure(G, p, start)]
    while series[-1].rank:
        top = series[-1].pcgs
        series.append(cat.closure(G, p, [G.pow(x, p) for x in top] + [G.mul(G.inv(x), G.conj(x, g)) for x in top for g in start],
                                  normal_in=start))
    terms, how, layer = list(gens), [None] * len(gens), list(range(len(gens)))
    for upper, H in zip(series[1:], series[2:]):
        new = []
        for i in layer:
            options = [(int(C.power[terms[i]]), (i,))]
            options += [(int(C.comm(np.array([terms[i]]), np.array([terms[k]]))[0]), (i, k)) for k in range(len(gens))]
            for x, rule in options:
                if H.rank < upper.rank and vec(x) not in H:
                    H = cat.closure(G, p, H.pcgs + [vec(x)])
                    new.append(len(terms))
                    terms.append(x)
                    how.append(rule)
        layer = new
    return terms, how


def value(C, rule, xs):
    """A power or commutator of the terms xs"""
    return C.power[xs[rule[0]]] if len(rule) == 1 else C.comm(xs[rule[0]], xs[rule[1]])


def relations(C, terms):
    """What every power and commutator of the terms is, as a word in the terms"""
    elements = C.t.products(terms)
    place = {int(x): k for k, x in enumerate(elements)}
    if len(place) < len(elements):
        raise ValueError("not a polycyclic sequence")
    m, xs = len(terms), [np.array([x]) for x in terms]
    word = lambda k: [k // C.p ** (m - 1 - j) % C.p for j in range(m)]
    return [(rule, word(place[int(value(C, rule, xs)[0])])) for rule in [(i,) for i in range(m)] + [(i, k) for i in range(m) for k in range(i)]]


def tests(C, x, ys):
    """Colours of some products of x with each of ys, for comparison between groups."""
    xs = np.full(len(ys), x)
    c = C.comm(xs, ys)
    xy = C.mul(xs, ys)
    return [C.colour[a] for a in (xy, c, C.mul(xy, ys), C.mul(xs, xy), C.comm(c, xs), C.comm(c, ys))]


def squaring(C):
    """For a 2-group whose centre Z is elementary abelian and contains every square: generators modulo Z, a basis of Z,
    and the map G/Z -> Z that squares, both numbered by exponent vectors read as binary. None for other groups."""
    q = C.t.q
    centre = np.nonzero(np.logical_and.reduce([c == np.arange(q) for c in C.conj]))[0]
    if C.p != 2 or C.power[centre].any() or not np.isin(C.power, centre).all():
        return None
    def extend(H, among):
        chosen = []
        for x in among:
            v = tuple(int(x) // w % 2 for w in C.t.weights)
            if v not in H:
                H = cat.closure(C.G, 2, H.pcgs + [v])
                chosen.append(int(x))
        return H, chosen
    Z, basis = extend(C.series[-1], centre)
    _, gens = extend(Z, range(q))
    number = {int(z): k for k, z in enumerate(C.t.products(basis))}
    return gens, basis, [number[int(C.power[x])] for x in C.t.products(gens)]


def by_squaring(A, B):
    """An isomorphism of two groups as in squaring, or None. The squaring maps determine such groups, so an isomorphism is
    a pair of linear maps that takes one to the other, and the search for them is exhaustive."""
    (gens, basis, square), (gens2, basis2, square2) = squaring(A), squaring(B)
    m, k = len(gens), len(basis)
    if (m, k) != (len(gens2), len(basis2)):
        return None

    def linear(images):
        """The values on all vectors of the linear map with these images of the basis, most significant bit first"""
        res = [0]
        for y in images:
            res = [x ^ z for x in res for z in (0, y)]
        return res

    def search(on_centre, images):
        """images: of the last basis vectors, so that they span 0, 1, ..., 2^len - 1"""
        known = linear(images)
        if len(images) == m:
            return images
        bit = 1 << len(images)
        for y in range(1, 1 << m):
            if y not in known and all(square2[y ^ z] == on_centre[square[bit | v]] for v, z in enumerate(known)):
                res = search(on_centre, [y] + images)
                if res:
                    return res
        return None

    def centre_maps(images):
        if len(images) == k:
            yield images
            return
        for z in set(range(1, 1 << k)) - set(linear(images)):
            yield from centre_maps(images + [z])

    whole, centre = B.t.products(gens2), B.t.products(basis2)
    for f in centre_maps([]):
        images = search(linear(f), [])
        if images:
            phi = carry(A, B, gens + basis, [int(whole[y]) for y in images] + [int(centre[z]) for z in f])
            if phi is None:
                raise ValueError("the squaring maps match but the groups do not")
            return phi
    return None


def isomorphism(A, B, automorphisms=(), limit=30, seed=None, steps=None):
    """The isomorphism from A to B as an array, or None. automorphisms: some of B, as arrays. seed: search in a random order.
    Gives up after limit seconds, or after this many steps, which does not depend on the speed of the computer."""
    if A.key() != B.key():
        return None
    if A.p == 2 and A.t.q >= 256 and squaring(A) and squaring(B):
        return by_squaring(A, B)
    deadline, taken = time.time() + limit, 0
    p, q, frattini = A.p, A.t.q, A.series[1]
    counts = dict(zip(*np.unique(B.colour, return_counts=True)))
    vec = lambda x: tuple(int(x) // w % p for w in A.t.weights)
    # minimal generators of A in the rarest colours
    gens, H = [], frattini
    rng = np.random.default_rng(seed)
    order = np.arange(q) if seed is None else rng.permutation(q)
    for x in sorted(range(q), key=lambda x: (counts[A.colour[x]], order[x])):
        if vec(x) not in H:
            H = cat.closure(A.G, p, H.pcgs + [vec(x)])
            gens.append(x)
            if H.rank == A.G.n:
                break
    levels = []
    for k in range(1, len(gens) + 1):
        terms, how = recipes(A, gens[:k])
        levels.append((how, relations(A, terms)))
    wanted = [[[c[0] for c in tests(A, gens[i], np.array([gens[k]]))] for i in range(k)] for k in range(len(gens))]
    pools = [np.nonzero(B.colour == A.colour[g])[0] for g in gens]
    # the first image is only needed up to automorphisms of B
    label = np.arange(q)
    moves = B.conj + list(automorphisms)
    while True:
        new = label.copy()
        for m in moves:
            np.minimum.at(new, m, new)
            new = np.minimum(new, new[m])
        if (new == label).all():
            break
        label = new
    pools[0] = np.unique(label[pools[0]])

    def homomorphic(images, ys):
        """The values y for which gens -> images + [y] extends to a homomorphism on the subgroup generated so far, and the
        images of its terms"""
        how, rules = levels[len(images)]
        full = [np.full(len(ys), x) for x in images] + [ys]
        for rule in how[len(full):]:
            full.append(value(B, rule, full))
        for rule, word in rules:
            res = np.zeros(len(full[0]), dtype=np.int64)
            for x, e in zip(full, word):
                for _ in range(e):
                    res = B.mul(res, x)
            keep = res == value(B, rule, full)
            full = [x[keep] for x in full]
            if not keep.any():
                break
        return full

    def extend(images):
        nonlocal taken
        taken += 1
        if taken > steps if steps else time.time() > deadline:
            raise Undecided
        k = len(images)
        ys = pools[k]
        for i, x in enumerate(images):
            keep = np.logical_and.reduce([have == want for have, want in zip(tests(B, x, ys), wanted[k][i])])
            ys = ys[keep]
            if not len(ys):
                return None
        # the images have to be independent modulo the Frattini subgroup
        dependent = B.t.products(images + [B.t.index(x) for x in B.series[1].pcgs])
        ys = ys[~np.isin(ys, dependent)]
        if not len(ys):
            return None
        if seed is not None:
            ys = rng.permutation(ys)
        full = homomorphic(images, ys)
        for j in range(len(full[0])):
            if k == len(gens) - 1:
                res = carry(A, B, terms, [int(x[j]) for x in full])
            else:
                res = extend(images + [int(full[k][j])])
            if res is not None:
                return res
        return None
    return extend([])


def find_isomorphism(A, B, tries=200):
    """isomorphism(A, B) for groups that are thought to be isomorphic: many short searches in random orders. The result is
    the same on every run."""
    for seed in range(tries):
        try:
            return isomorphism(A, B, seed=seed or None, steps=100 + 20 * seed)
        except Undecided:
            pass
    raise Undecided


def carry(A, B, terms, images):
    """The map from A to B with these images as an array, if it is an isomorphism."""
    elements, values = A.t.products(terms), B.t.products(images)
    if len(np.unique(elements)) < A.t.q or len(np.unique(values)) < A.t.q:
        return None
    phi = np.empty(A.t.q, dtype=np.int64)
    phi[elements] = values
    for x, y in zip(terms, images):
        if (phi[A.t.times(elements, x)] != B.t.times(values, y)).any():
            return None
    return phi
