# How the library left Magma

A record of how the Magma library became this repository, in December 2026. Nothing here is needed to use or build the catalogue.

The original is the library SmallFusionSystems of [fusion-systems](https://github.com/willendeavor/fusion-systems), dataset `v5941_u83002`, with 5,941 records. That repository stays as it was. The move was made without Magma: the records are Magma code, but these scripts read them as text and recompute the rest from the group presentations in them.

1. **Check** (`check_records.py`). Some records contradicted themselves, because automorphisms had been attached to the wrong generators of a subgroup. The result is in `consistency.json`.
2. **Repair** (`repair_records.py`). Three records were restored from an older dataset in the history of `fusion-systems`, and two products were built again. Four damaged copies of other records were removed. That left 5,937, called dataset `v5937_u83011`. It was never loaded in Magma.
3. **Extract** (`export_records.py`). The properties went into `source/magma_library.json`, from which the catalogue is built.
4. **Convert** (`convert_library.py`, `match_groups.py`, `build_library.py`). The automorphisms were written as plain data in `gap-library/`, with one copy of each group S for all the fusion systems on it. Six records that were still damaged or suspect were left out, and three of those fusion systems were later found again by a search. The other three were rebuilt later, by `gap-library/recover.g`.

## Running it again

In a clone of `fusion-systems`, unpack `data_v5941_u83002.tar`. Then, with Python 3 and numpy, and this repository next to it:

    python ../fusion-catalogue/history/repair_records.py data repaired/data
    cd repaired
    python ../../fusion-catalogue/history/check_records.py
    python ../../fusion-catalogue/history/export_records.py magma_library.json
    python ../../fusion-catalogue/history/build_library.py

The last one writes to `gap-library/` here. This was tested when the scripts were moved here: the export and `gap-library/` came out exactly as they are in this repository.

## Also here

- `check_paper.py` and `check_reductions.py` recheck some of the links to papers and the calculated statuses.
- `literature/` has the notes of the literature search. The catalogue has the links that were used, and is newer where they differ.
- `storage-trial/` compares two ways to store the fusion systems of order 3^6: with one copy of S for each fusion system, or one that they share. Sharing was chosen, because fusion systems on the same copy are easier to compare.
