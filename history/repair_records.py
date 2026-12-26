# Repairs the damaged records of dataset v5941_u83002 that can be repaired without MAGMA.
#
#   python history/repair_records.py DATA NEW     (needs numpy)
#
# Copies the unpacked data folder DATA to NEW, which must not exist, and changes only the copy:
#   dropped    729.17, 729.32, 729.33, 729.45, damaged copies of 729.149, 729.570, 729.571, 729.968
#   restored   729.580, 729.587, 729.595, using the automisers in the January 2026 dataset
#   rebuilt    19683.17, 19683.32, as the products of 27.1 with 729.149 and 729.570
# Every step is verified and the script stops if one fails. Check the result with check_records.py.
#
# MAGMA numbers the generators of a subgroup itself: by layer of the lower exponent-p central series,
# then by depth. In the library this holds for all 16,156 lists of generators of an essential subgroup
# in S, and for all 983 of S in B that are fully reduced (distinct depths, leading exponents 1, zeros
# elsewhere at those depths). New lists have distinct depths and leading exponents 1, and those of S
# are fully reduced.

import io
import re
import shutil
import subprocess
import sys
import tarfile
import textwrap
import time
from datetime import datetime
from pathlib import Path

import magma_records as cat
from check_records import Automisers, Table, restricts

JANUARY = "6fe98ee:data_v3196_u51117.tar"      # the last dataset in git before the records were damaged

# Isomorphisms from S in the January record to S in the current one, as the images of S.1, ..., S.6
RESTORE = {
    580: ["S.1 * S.3^2 * S.4^2 * S.6^2", "S.2 * S.3^2 * S.4^2 * S.6^2", "S.2 * S.3 * S.4^2 * S.6^2",
          "S.4^2 * S.5 * S.6^2", "S.4 * S.5 * S.6", "S.6^2"],
    587: ["S.1", "S.2 * S.4^2", "S.3", "S.5", "S.4^2", "S.6"],
    595: ["S.1", "S.2 * S.4 * S.5^2", "S.3 * S.4^2 * S.5", "S.4^2", "S.4^2 * S.5^2", "S.6^2"],
}
# Leaving out the damaged automiser, each pair is isomorphic, found by a search for an isomorphism
DROP = {"729.17": "729.149", "729.32": "729.570", "729.33": "729.571", "729.45": "729.968"}
REBUILD = {17: ("729.17", "729.149"), 32: ("729.32", "729.570")}     # index in 3^9: factor, replacement


def path(root, name):
    order, index = map(int, name.split("."))
    n = {27: 3, 729: 6, 19683: 9}[order]
    return Path(root) / f"SmallFusionSystems/p_3/n_{n}/FS_p3_n{n}_{index:05}.m"


def essentials_part(text):
    return text[text.index("EssentialData := [];"):text.rindex("R := rec< FusionRecord")]


class Record:
    """A record with S on its own generators and, if it is stored, the Borel group containing it."""

    def __init__(self, text):
        self.text = text
        letter, code = re.search(r"\b([BS]) :=\s*PCGroup\(\\\[(.*?)\]\)", text, re.S).groups()
        ambient = cat.decode_compact([int(x) for x in code.split(",")])
        self.B = self.S_in_B = None
        if letter == "S":
            self.G = ambient
        else:
            self.B = ambient
            gens = cat.parse_generators(ambient, re.search(r"S := sub<B \| \{(.*?)\}>", text, re.S)[1], "B")
            for self.S_in_B in cat.MagmaGenerators(ambient, 3, gens).reorderings():
                self.G = self.S_in_B.presentation()
                try:
                    cat.read_essentials(self.G, 3, essentials_part(text))
                    break
                except ValueError:
                    continue
        self.essentials = cat.read_essentials(self.G, 3, essentials_part(text))
        self.blocks = [b for b in essentials_part(text).split("E := sub<S | ")[1:]]

    def consistent(self):
        table, systems = Table(self.G, 3), []
        for E, fields, maps in self.essentials:
            base = [table.index(x) for x in E.pcgs]
            systems.append((base, [table.homomorphism(base, [table.index(f(x)) for x in E.pcgs]) for f in maps],
                            fields["aut_order"]))
        return all(restricts(table, systems[0][1], *e, time.time() + 300) for e in systems[1:])


################################ Writing ################################

def word(exps, letter):
    return " * ".join(f"{letter}.{j + 1}" + (f"^{e}" if e > 1 else "") for j, e in enumerate(exps) if e)


def compact(G):
    """MAGMA's integer sequence for a presentation, the inverse of decode_compact."""
    code = [G.n, *G.orders]
    for j in range(G.n):
        for i in range(j + 1):
            exps = G.powers.get(j) if i == j else G.conjugates.get((i, j))
            if exps is None or exps == (G.one if i == j else G.gen(j)):
                continue
            value = 0
            for k in reversed(range(i, G.n)):
                value = value * G.orders[k] + exps[k]
            code.append((value * (j + 1) + i) * G.n + j)
    return code


def reduced(E):
    """Generators of a subgroup of S in the simplest form that respects its layers, numbered as MAGMA will."""
    G, p = E.G, E.p
    series = [E]        # the lower exponent-p central series of E
    while series[-1].rank:
        top = series[-1].pcgs
        series.append(cat.closure(G, p, [G.pow(x, p) for x in top] +
                                  [G.mul(G.inv(x), G.conj(x, y)) for x in top for y in E.pcgs], normal_in=E.pcgs))
    gens = []
    for upper, lower in reversed(list(zip(series, series[1:]))):
        layer = [g for g in upper.pcgs if cat.depth(g) not in lower.at]
        for g in reversed(layer):
            g = G.pow(g, pow(g[cat.depth(g)], -1, p))
            for h in sorted(gens, key=cat.depth):       # shallowest first, as later steps only change deeper exponents
                if cat.depth(h) > cat.depth(g):
                    g = G.mul(g, G.pow(h, -g[cat.depth(h)] % p))
            gens.append(g)
    assert len({cat.depth(g) for g in gens}) == len(gens) and all(g[cat.depth(g)] == 1 for g in gens)
    return cat.MagmaGenerators(G, p, gens)


def essential_block(E, maps, aut_order, name, aut_name):
    E = reduced(E)
    listing = "sub<S | { " + ", ".join(word(x, "S") for x in E.gens) + " }>"
    rows = []
    for phi in maps:
        images = [E.coordinates(phi(x)) for x in E.gens]
        rows.append("[ " + ", ".join(f"<E.{i}, {word(x, 'E')}>" for i, x in enumerate(images, 1)) + " ]")
    return (f"E := {listing}; \nER := rec< EssentialRecord |\nE := {listing}, \nE_order := {3 ** len(E.gens)}, \n"
            f'E_name := "{name}", \nAutFE_order := {aut_order}, \nAutFE_gens := [\n' + ",\n".join(rows) +
            f'\n], \nAutFE_name := "{aut_name}" \n\t>; \nAppend(~EssentialData, ER); \n')


def read(file):
    return file.read_bytes().decode("latin-1")          # keeps the line endings


def write(file, text):
    file.write_bytes(text.encode("latin-1"))
    file.with_suffix(".sig").unlink(missing_ok=True)        # MAGMA makes a new one when it attaches the file


################################ Repairs ################################

def restore(new, january, index, images_text):
    """Replace the automiser of the one proper essential by the January one, carried across an isomorphism."""
    file = path(new, f"729.{index}")
    now, old = Record(read(file)), Record(january)
    assert old.consistent() and not now.consistent()
    G, H = old.G, now.G
    images = [H.word(cat.parse_word(w, "S")) for w in images_text]
    f = lambda x: cat.evaluate(H, images, x)

    # f is an isomorphism of S
    assert all(H.pow(images[j], 3) == f(G.powers.get(j, G.one)) for j in range(6))
    assert all(H.conj(images[j], images[i]) == f(G.conjugates.get((i, j)) or G.gen(j)) for j in range(6) for i in range(j))
    back = cat.MagmaGenerators.__new__(cat.MagmaGenerators)
    table = Table(H, 3)
    assert len(set(table.products([table.index(x) for x in images]).tolist())) == 729
    inverse = dict(zip(table.products([table.index(x) for x in images]).tolist(), Table(G, 3).products(Table(G, 3).weights).tolist()))
    vector = lambda k: tuple(k // 3 ** (5 - j) % 3 for j in range(6))
    f_inverse = lambda x: vector(inverse[table.index(x)])

    # f carries Aut_F(S) to Aut_F(S), and the essential to the essential
    (S_old, S_fields, S_maps), (E_old, E_fields, E_maps) = old.essentials
    (S_now, now_fields, now_maps), (E_now, damaged, _) = now.essentials
    base = [table.index(x) for x in S_now.pcgs]
    group = Automisers(table, base, [table.homomorphism(base, [table.index(m(x)) for x in S_now.pcgs]) for m in now_maps],
                       now_fields["aut_order"])
    assert S_fields["aut_order"] == now_fields["aut_order"] == group.size()
    assert all(tuple(table.index(f(m(f_inverse(x)))) for x in S_now.pcgs) in group for m in S_maps)
    assert E_old.rank == E_now.rank and all(f(x) in E_now for x in E_old.pcgs)
    assert all(damaged[k] == E_fields[k] for k in ("order", "aut_order"))

    maps = [lambda x, m=m: f(m(f_inverse(x))) for m in E_maps]
    maps = [m for m in maps if any(m(x) != x for x in E_now.pcgs)]
    block = essential_block(E_now, maps, E_fields["aut_order"], E_fields["name"], E_fields["aut_name"])
    start = now.text.rindex("E := sub<S | ", 0, now.text.rindex("ER := rec< EssentialRecord |"))
    write(file, now.text[:start] + block + now.text[now.text.rindex("R := rec< FusionRecord"):])


def on_layers(R):
    """The Borel group of a record on new generators: those outside S, then S.1, S.2, ..."""
    B, S = R.B, R.S_in_B
    k = B.n - R.G.n
    assert all(q != 3 for q in B.orders[:k]) and all(q == 3 for q in B.orders[k:])
    gens = [B.gen(j) for j in range(k)] + list(S.gens)

    def coordinates(x):
        head = x[:k] + (0,) * R.G.n
        return x[:k] + S.coordinates(B.mul(B.inv(head), x))
    return k, B, gens, coordinates


def product_text(first, second, template, factors):
    """The direct product of two records. Names of groups come from template, a record of the same shape."""
    parts = [on_layers(first), on_layers(second)]
    layers = [[len(layer) for layer, _ in R.S_in_B.layers] for R in (first, second)]
    # Generators outside S, then S layer by layer, each tagged (factor, position)
    order = [(f, j) for f in (0, 1) for j in range(parts[f][0])]
    at = [parts[0][0], parts[1][0]]
    for d in range(max(map(len, layers))):
        for f in (0, 1):
            size = layers[f][d] if d < len(layers[f]) else 0
            order += [(f, at[f] + j) for j in range(size)]
            at[f] += size
    place = {tag: j for j, tag in enumerate(order)}
    outside = parts[0][0] + parts[1][0]

    def embed(f, exps):
        res = [0] * len(order)
        for j, e in enumerate(exps):
            res[place[f, j]] = e
        return tuple(res)

    powers, conjugates, orders = {}, {}, []
    for j, (f, a) in enumerate(order):
        _, B, gens, coordinates = parts[f]
        q = B.orders[a] if a < parts[f][0] else 3
        orders.append(q)
        powers[j] = embed(f, coordinates(B.pow(gens[a], q)))
        for i, (g, c) in enumerate(order[:j]):
            if f == g:
                conjugates[i, j] = embed(f, coordinates(B.conj(gens[a], gens[c])))
    B = cat.PCGroup(orders, {j: x for j, x in powers.items() if any(x)},
                    {ij: x for ij, x in conjugates.items() if x != tuple(int(k == ij[1]) for k in range(len(order)))})
    S = cat.MagmaGenerators(B, 3, [B.gen(j) for j in range(outside, B.n)])
    assert S.gens == [B.gen(j) for j in range(outside, B.n)]        # so S.i is B.(outside + i)
    G = S.presentation()

    lift = lambda f, x: embed(f, (0,) * parts[f][0] + tuple(x))[outside:]
    def part(f, x):
        return tuple(x[place[f, parts[f][0] + j] - outside] for j in range(R_n[f]))
    R_n = [first.G.n, second.G.n]

    def times(E1, E2):
        """E1 x E2 with the product of the two automisers"""
        (H1, a, maps1), (H2, b, maps2) = E1, E2
        E = cat.Subgroup(G, 3, [lift(0, x) for x in H1.pcgs] + [lift(1, x) for x in H2.pcgs])
        maps = [lambda x, m=m: G.mul(lift(0, m(part(0, x))), lift(1, part(1, x))) for m in maps1]
        maps += [lambda x, m=m: G.mul(lift(0, part(0, x)), lift(1, m(part(1, x)))) for m in maps2]
        maps = [m for m in maps if any(m(x) != x for x in E.pcgs)]
        return E, maps, a["aut_order"] * b["aut_order"]

    S1, S2 = first.essentials[0], second.essentials[0]
    new = [times(S1, S2)] + [times(E, S2) for E in first.essentials[1:]] + [times(S1, E) for E in second.essentials[1:]]
    names = [fields for _, fields, _ in template.essentials]
    blocks = []
    for E, maps, aut_order in new:
        match = next(x for x in names if (x["order"], x["aut_order"]) == (3 ** E.rank, aut_order))
        names.remove(match)
        blocks.append(essential_block(E, maps, aut_order, match["name"], match["aut_name"]))
    assert not names

    text = template.text
    code = "\n".join(textwrap.wrap(", ".join(map(str, compact(B))), 78))
    listing = ", ".join(f"B.{j + 1}" for j in range(outside, B.n))
    footer = text[text.rindex("R := rec< FusionRecord"):]
    footer, count = re.subn(r"factors := \[.*?\]", "factors := [ " + ", ".join("<{}, {}>".format(*x.split(".")) for x in factors) + " ]", footer)
    assert count == 1 and "core :=" not in footer
    return (text[:text.index("B :=PCGroup")] + f"B :=PCGroup(\\[ {code} ])\n; \nS := sub<B | {{ {listing} }}>; \nEssentialData := [];\n\n"
            + "\n".join(blocks) + footer)


def write_summary(data, new, changes):
    """The two .info files that tools/changelog_creator.py makes for a dataset."""
    def describe(root):
        counts = {}
        for file in root.glob("SmallFusionSystems/p_*/n_*/FS_*.m"):
            pn = tuple(map(int, re.match(r"FS_p(\d+)_n(\d+)", file.name).groups()))
            counts[pn] = counts.get(pn, 0) + 1
        return counts, f"v{sum(counts.values())}_u{len(read(root / 'update.log').splitlines())}"

    (before, old_id), (after, new_id) = describe(data), describe(new)
    old_total, new_total = sum(before.values()), sum(after.values())
    lines = [f"dataset_id : {new_id}", f"previous_dataset_id : {old_id}", f"date_created : {datetime.now()}",
             f"update log new entries : {len(changes)}", "Totals: ", f"  old : {old_total}", f"  new : {new_total}",
             f"  diff : {new_total - old_total}", "(p,n) totals: "]
    lines += [f"  {pn} : {before[pn]} -> {after[pn]} ({after[pn] - before[pn]:+})" for pn in sorted(after)]
    for file in new.glob("*.info"):
        if old_id in file.name:
            file.unlink()
    (new / f"data_summary_{new_id}.info").write_text("\n".join(lines) + "\n", encoding="latin-1")
    (new / f"changes_{new_id}.info").write_text("\n".join(changes) + "\n", encoding="latin-1")


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__ or "usage: python history/repair_records.py DATA NEW")
    data, new = map(Path, sys.argv[1:])
    if new.exists():
        sys.exit(f"{new} already exists")
    load = lambda name: Record(read(path(data, name)))
    old_total = len(list(data.glob("SmallFusionSystems/p_*/n_*/FS_*.m")))
    if old_total != 5941:
        sys.exit(f"{data} has {old_total} records, not the 5941 of dataset v5941_u83002")

    # Control: a product that MAGMA stored correctly has to come out the same
    stored = load("19683.16")
    control = Record(product_text(load("27.1"), load("729.16"), stored, ["27.1", "729.16"]))
    assert control.consistent() and [f for _, f, _ in control.essentials] == sorted(
        [f for _, f, _ in stored.essentials], key=lambda f: [g for _, g, _ in control.essentials].index(f))

    shutil.copytree(data, new)
    log = []
    archive = subprocess.run(["git", "show", JANUARY], capture_output=True, check=True).stdout
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        for index, images in RESTORE.items():
            january = tar.extractfile(f"data_new/SmallFusionSystems/p_3/n_6/FS_p3_n6_{index:05}.m").read().decode("latin-1")
            restore(new, january, index, images)
            log.append(f"Repaired SmallFusionSystem(3^6, {index}) using dataset v3196_u51117")
    for index, (bad, good) in REBUILD.items():
        name = f"19683.{index}"
        assert f"<729, {bad[4:]}>" in load(name).text
        write(path(new, name), product_text(load("27.1"), load(good), load(name), ["27.1", good]))
        log.append(f"Rebuilt SmallFusionSystem(3^9, {index}) as the product of (27, 1) and (729, {good[4:]})")
    for bad, good in DROP.items():
        path(new, bad).unlink()
        path(new, bad).with_suffix(".sig").unlink(missing_ok=True)
        log.append(f"Removed SmallFusionSystem(3^6, {bad[4:]}), a damaged copy of SmallFusionSystem(3^6, {good[4:]})")
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(new / "update.log", "a", encoding="latin-1", newline="") as f:
        f.write("".join(f"\n {stamp}: {line}" for line in log))
    write_summary(data, new, [f" {stamp}: {line}" for line in log])
    print("\n".join(log))


if __name__ == "__main__":
    main()
