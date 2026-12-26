# Writes everything that the catalogue uses from the MAGMA records to one file. It made source/magma_library.json.
#
#   python -B history/export_records.py magma_library.json

import json
import os
import re
import sys
from concurrent.futures import ProcessPoolExecutor

import magma_records as cat


def main():
    paths = sorted(cat.DATA.glob("p_*/n_*/FS_*.m"))
    with ProcessPoolExecutor(max_workers=max(1, (os.cpu_count() or 2) // 2)) as pool:
        records = list(pool.map(cat.read_record, map(str, paths), chunksize=16))
    records.sort(key=lambda r: (r["p"], r["n"], r["index"]))
    repaired, removed = cat.repairs()
    searched = {}
    for order, i in re.findall(r"Finished adding all fusion systems over SmallGroup\((\d+), (\d+)\)", cat.LOG.read_text(encoding="latin-1")):
        searched.setdefault(order, set()).add(int(i))
    head = {
        "repaired": sorted(repaired, key=lambda i: tuple(map(int, i.split(".")))), "removed": removed,
        "not_ok": json.loads((cat.OUT / "consistency.json").read_text(encoding="utf-8"))["not_ok"],
        "groups_searched": {order: len(ids) for order, ids in searched.items()},
    }
    with open(sys.argv[1], "w", encoding="utf-8", newline="\n") as f:
        f.write("{\n" + ",\n".join(f"{json.dumps(k)}: {json.dumps(v)}" for k, v in head.items()))
        f.write(',\n"records": [\n' + ",\n".join(map(json.dumps, records)) + "\n]}\n")
    print(len(records), "records")


if __name__ == "__main__":
    main()
