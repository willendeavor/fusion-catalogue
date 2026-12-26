# The smaller fusion systems that an entry comes down to, for the statuses exotic_by_theorem and realised_by_theorem.
#
# They are in identifications.txt, one entry per line. identifications.g checks them in GAP: it computes each smaller fusion
# system again and finds an isomorphism with the entry named here. A published theorem then says whether F comes from a
# finite group. The theorems are in papers, but the isomorphisms are not, and nobody has reviewed them, so such a status has
# its own name. See realisation_status in build_catalogue.py for the theorems.

from pathlib import Path

LIST = Path(__file__).with_name("identifications.txt")


def identifications():
    """{id: [the smaller fusion systems]}: O^p(C_F(Q)/Z(Q)) with Q = O_p(F), or the two images of a system inside a product."""
    found = {}
    for line in LIST.read_text(encoding="utf-8").splitlines():
        if line.startswith("#"):
            continue
        i, smaller = line.split(": ")
        if i in found:
            raise ValueError(f"{i} is identified twice")
        found[i] = smaller.split()
    return found


def check_all_used(systems):
    """Every entry in the list needs it for its status, and the smaller fusion systems are those that the entry names."""
    by_id = {r["id"]: r for r in systems}
    for i, smaller in identifications().items():
        r = by_id[i]
        if not r["realisation"].endswith("_by_theorem") or smaller != (r.get("inside") or [r["hyperfocal_system"] or r["reduces_to"]]):
            raise ValueError(f"{i} does not come down to {smaller}")
