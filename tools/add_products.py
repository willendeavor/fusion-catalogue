# Writes every direct product of almost reduced fusion systems in the catalogue that the library does not have, for some orders:
#
#   python -B tools/add_products.py 8192 19683
#
# It needs an up-to-date catalogue/fusion_systems.json. The new fusion systems get the next free IDs. They go to
# gap-library/found.jsonl and gap-library/systems/, and the index of O^p'(F), from Lemma 2.6 of OR17, to tools/simplicity.txt.
# Then add the orders to COMPLETE in product_systems.py and run build_catalogue.py, which checks that no product is missing.

import json
import math
import sys
from pathlib import Path

from product_systems import all_direct_products, base_factors

ROOT = Path(__file__).resolve().parent.parent


def main(orders):
    data = json.loads((ROOT / "catalogue" / "fusion_systems.json").read_text(encoding="utf-8"))
    systems = [r for k, v in data.items() if k.endswith("_systems") for r in v]
    by_id = {r["id"]: r for r in systems}
    number = lambda i: tuple(map(int, i.split(".")))
    products = {tuple(sorted(x["id"] for x in base_factors(r, by_id))): r["id"] for r in systems if r["almost_reduced"] and r.get("factors")}
    for order in orders:
        new, index = [], max((r["index"] for r in systems if r["order"] == order), default=0)
        todo = [sorted(t, key=number) for t in all_direct_products(systems, order) if t not in products]
        for t in sorted(todo, key=lambda t: list(map(number, t))):
            rest = t[1] if len(t) == 2 else products[tuple(sorted(t[1:]))]
            index += 1
            new.append((f"{order}.{index}", [t[0], rest], math.prod(by_id[i]["residual_index"] for i in t)))
        lines = "".join(json.dumps({"id": i, "found_by": "direct product", "factors": f}, separators=(",", ":")) + "\n" for i, f, _ in new)
        for name in ("found.jsonl", f"systems/{order}.jsonl"):
            with open(ROOT / "gap-library" / name, "a", encoding="utf-8", newline="\n") as f:
                f.write(lines)
        with open(ROOT / "tools" / "simplicity.txt", "a", encoding="utf-8", newline="\n") as f:
            f.write("".join(f"{i} {k}{' product' if k == 1 else ''}\n" for i, _, k in new))
        print(f"{len(new)} of order {order}" + (f": {new[0][0]} to {new[-1][0]}" if new else ""))


main([int(a) for a in sys.argv[1:]])
