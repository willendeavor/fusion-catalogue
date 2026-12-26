# Builds gap-library/ from the MAGMA records: every system written on one shared copy of its group S.
#
#   python -B history/build_library.py [CONVERTED.jsonl]      the output of convert_library.py, to skip converting again
#
# Reads   gap-library/groups.jsonl      the groups. IDs like 729.95 are SmallGroup(729, 95) on its own generators, and
#                                       512.u1 is a group with no SmallGroup ID, on the generators of its first system
#         history/system_groups.json      the group of each system that has no SmallGroup ID in the MAGMA library
#         gap-library/found.jsonl       the systems found later, by a search or by products.g
# Writes  gap-library/systems/N.jsonl   the systems on groups of order N, in the order of their IDs
#         gap-library/withheld.json     the MAGMA records that are left out because they are damaged or suspect

import collections
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import magma_records as cat
import match_groups as match
from convert_library import canonical_basis, convert

ROOT = Path(__file__).resolve().parent.parent
LIBRARY = ROOT / "gap-library"
compact = lambda d: json.dumps(d, separators=(",", ":"))


def move(d, A, B, phi, group):
    """The system d on the group A, carried to B by the isomorphism phi."""
    p, back = d["p"], np.argsort(phi)
    a, b = A.t, B.t
    vector = lambda x: [int(x) // w % p for w in b.weights]

    def part(basis, e):
        """The same automiser on the canonical basis of the image of <basis>"""
        old = [a.index(x) for x in basis]
        E = cat.closure(B.G, p, [tuple(vector(phi[x])) for x in old])
        new = canonical_basis(B.G, p, E)
        maps = [a.homomorphism(old, [a.index(x) for x in f]) for f in e["automorphisms"]]
        if any(f is None for f in maps):
            raise ValueError(f"{d['id']}: a stored map is not an automorphism")
        images = [[vector(phi[f[back[b.index(x)]]]) for x in new] for f in maps]
        return {"basis": [list(x) for x in new], "order": e["order"], "automorphisms": images}

    n = d["n"]
    aut_S = part([[int(i == j) for j in range(n)] for i in range(n)], d["aut_S"])
    if aut_S["basis"] != [[int(i == j) for j in range(n)] for i in range(n)]:
        raise ValueError(f"{d['id']}: the isomorphism is not onto")
    del aut_S["basis"]
    return {"id": d["id"], "group": group, "aut_S": aut_S, "essentials": [part(e["basis"], e) for e in d["essentials"]]}


def share(job):
    """Move the systems with one presentation of S to the shared copy."""
    systems, group, target = job
    p, n = systems[0]["p"], systems[0]["n"]
    A, B = (match.Coloured(match.presentation(p, n, x), p) for x in (systems[0]["S"], target))
    try:
        phi = np.arange(p ** n) if all(systems[0]["S"][k] == target[k] for k in ("powers", "commutators")) else match.find_isomorphism(A, B)
    except match.Undecided:
        return [d["id"] for d in systems], f"no isomorphism to {group} found in time"
    if phi is None:
        return [d["id"] for d in systems], f"not isomorphic to {group}"
    return [move(d, A, B, phi, group) for d in systems], None


def main():
    records = json.loads((ROOT / "catalogue/fusion_systems.json").read_text(encoding="utf-8"))["fusion_systems"]
    groups = {g["id"]: g for g in map(json.loads, (LIBRARY / "groups.jsonl").read_text(encoding="utf-8").splitlines())}
    named = json.loads((ROOT / "history/system_groups.json").read_text(encoding="utf-8"))
    ok = [r for r in records if r["status"] == "ok"]
    found = [json.loads(line) for line in (LIBRARY / "found.jsonl").read_text(encoding="utf-8").splitlines()]
    status = {r["id"]: r["status"] for r in records}
    if any(status.get(d["id"], "restored") != "restored" for d in found) or not {d["group"] for d in found} <= set(groups):
        sys.exit("found.jsonl does not fit the catalogue: run tools/build_catalogue.py first")
    group = {r["id"]: "{}.{}".format(*r["group"]["small_group_id"]) if r["group"]["small_group_id"] else named.get(r["id"]) for r in ok}
    with ProcessPoolExecutor(8) as pool:
        if len(sys.argv) > 1:
            converted = [json.loads(line) for line in open(sys.argv[1], encoding="utf-8")]
        else:
            converted = list(pool.map(convert, [r["id"] for r in ok if not r["factors"]], chunksize=8))
        jobs = collections.defaultdict(list)
        for d in converted:
            jobs[group[d["id"]], compact(d["S"])].append(d)
        done, failed = {}, []
        for systems, problem in pool.map(share, [(v, g, groups[g]) for (g, _), v in jobs.items()]):
            if problem:
                failed.append((systems, problem))
            else:
                done.update({d["id"]: d for d in systems})
    print(f"{len(converted)} systems with {len(jobs)} presentations moved to {len({g for g, _ in jobs})} groups")
    for ids, problem in failed:
        print("FAILED", problem, ids)
    if failed or set(done) != {r["id"] for r in ok if not r["factors"]}:
        sys.exit("Nothing written")

    (LIBRARY / "systems").mkdir(exist_ok=True)
    orders = collections.defaultdict(dict)
    for d in found:
        orders[int(d["id"].split(".")[0])][d["id"]] = d
    for r in ok:
        d = done[r["id"]] if not r["factors"] else {"id": r["id"], **({"group": group[r["id"]]} if group[r["id"]] else {}), "factors": r["factors"]}
        if r["duplicate_of"]:
            d = {"id": r["id"], "duplicate_of": r["duplicate_of"], **d}
        orders[r["order"]][r["id"]] = d
    for order, systems in orders.items():
        with open(LIBRARY / f"systems/{order}.jsonl", "w", encoding="utf-8", newline="\n") as f:
            f.writelines(compact(systems[i]) + "\n" for i in sorted(systems, key=lambda i: int(i.split(".")[1])))
    with open(LIBRARY / "withheld.json", "w", encoding="utf-8", newline="\n") as f:
        json.dump({r["id"]: r["status"] for r in records if r["status"] not in ("ok", "restored")}, f, indent=1)
    print(f"{sum(map(len, orders.values()))} systems written, {len(found)} of them found later")


if __name__ == "__main__":
    main()
