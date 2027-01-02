# Small Fusion Systems

A library of saturated fusion systems on finite p-groups, with what is known about each: its essential subgroups, whether it comes from a finite group, and the papers that describe it.

It has 26,854 fusion systems:

- **5,937** make up the original database, the library SmallFusionSystems of the Magma package [fusion-systems](https://github.com/willendeavor/fusion-systems).
- **20,917** were added later: 42 of order 5^6 that are in the paper of Parker and Semeraro, 5,775 that are direct products or were built from them, 11 of order 2^9, 2^10 and 2^12 that were built or found one by one, 8 of them because they are in papers of Andersen, Oliver and Ventura or of Burrell, Gautam, Lynd and van Beek, 38 of order 2^11 to 2^13 that are those of finite simple groups or of extensions of these, 203 of order 3^8, 5^7 and 7^6 that were found by a search with Parker and Semeraro's GAP package and are in the lists in [their repository](https://github.com/semeraro3733-glitch/FusionSystems), and 320 of order 3^9, 3^10, 5^8 and 7^7 that Parker and Semeraro found and that are taken from those lists, with their agreement. The others are not almost reduced: 13,438 complete the lists for the smallest orders, 259 are direct products of orders 2^8, 3^7, 5^7 and 7^6, and 831 of order 2^8 were built from almost simple groups.

Every fusion system has an ID such as `27.1`: the order of the group S, then a number. IDs do not change.

The lists for the smallest orders include every direct product with an essential subgroup. For larger orders, a direct product is only added if each of its indecomposable factors has an essential subgroup. All that fit this rule are there for orders 2^8, 3^7, 5^7 and 7^6, and many are still missing for larger ones. The products that do not fit are easy to build, so there is [a list of factors and a function for that](gap-library/README.md#direct-products-that-are-not-listed) instead. The original database has 759 of those, and it was kept whole.

**This is not a classification.** For most orders, only some of the groups S were searched. For the orders up to 2^7, 3^6, 5^6 and 7^5, there is every saturated fusion system with an essential subgroup, according to a computer search and some arguments that nobody has reviewed, and the site has a table of the numbers for each group. The About page of the site has a table of what each order is complete for, and the Methods page says how each kind of result was reached.

## Using it

**In GAP** (4.11 or later, no packages needed):

    gap> Read( "gap-library/read.g" );
    gap> F := SmallFusionSystem( 27, 1 );;
    gap> List( F.essentials, e -> [ Size( e.E ), e.order ] );
    [ [ 9, 48 ], [ 9, 48 ] ]

**To find out which fusion system you have**, `IdFusionSystem( F )` gives the ID of a fusion system, or `fail` if it is not in the library. It needs the GAP package [FusionSystems](https://github.com/semeraro3733-glitch/FusionSystems) of Parker and Semeraro, which does not come with GAP:

    gap> LoadPackage( "FusionSystems" );;
    gap> IdFusionSystem( GroupFusionSystem( PSL( 3, 3 ), 3 ) );
    "27.1"

`AsFusionSystem( F )` turns a fusion system of the library into an object of that package. [FusionConstructions](https://github.com/willendeavor/FusionConstructions), an add-on to it for direct products, O^p(F) and O^p'(F), was written alongside this catalogue.

**As data:** `catalogue/fusion_systems.json` and `catalogue/fusion_systems.sqlite` have the properties, sources and references. `families` in the JSON, and the tables `family` and `family_member`, list the published families of exotic fusion systems with the name each paper uses. `gap-library/` has the automorphisms, as one JSON object per line. `punctured` in both says whether an exotic fusion system has a punctured group: `yes`, `no`, `open` (not known) or `todo` (not worked out). If it has no source, it was calculated by `tools/punctured.g`, and nobody has reviewed it.

**As a website:** `python tools/build_site.py` writes `site/`, which can be opened from disk or copied to any web host. If the host lets you choose a page for addresses that do not exist, use `404.html`.

The public copy is at https://willendeavor.github.io/fusion-catalogue/, and `.github/workflows/publish.yml` updates it on every push to `main`. It is a tab of that website, so each page starts with the website's menu, `SITE_MENU` in `tools/site_text.py`.

## Proved, or only probable

- `exotic` and `realised` are only used if a paper says so, or if it follows from general theorems and such a paper.
- `exotic_by_splitting` and `realised_by_splitting` were calculated with FusionConstructions, which found that the fusion system is a direct product. The factors are in `computed_factors`, apart from the `factors` that Magma recorded. `tools/splittings.g` repeats the calculation. It has not been published or reviewed. `computed_indecomposable` marks those that it found not to be direct products, apart from the `indecomposable` that Magma recorded.
- `exotic_by_theorem` and `realised_by_theorem` follow from published theorems, once a smaller fusion system has been identified. That was done here by computer, with an isomorphism. The smaller ones are in `tools/identifications.txt`, and `tools/identifications.g` repeats the calculation. It has not been published or reviewed. Two more, 15625.15 and 15625.22, are there because a table in a paper appears to have a misprint: see `tools/corrections.py`.
- `exotic_by_list` and `realised_by_list` are what the lists in Parker and Semeraro's repository say about the 320 that are from there. Their paper with the proofs is still being written. If you use one of these, please cite [their paper](https://arxiv.org/abs/2003.01600) and [their repository](https://github.com/semeraro3733-glitch/FusionSystems). `listed_url` is the file.
- `probably_exotic` and `probably_realised` are conjectures of ours, for some fusion systems that were found by a search. They were worked out from published theorems, and have not been reviewed. Parker and Semeraro's lists agree with all of them.
- `unknown` says nothing either way.

`reduced` and `simple` were calculated with FusionConstructions too, for every almost reduced fusion system. `residual_index` is the index of O^p'(F). The results are in `tools/simplicity.txt`, and `tools/simplicity.g` repeats the calculation. It has not been published or reviewed.

The same goes for the damage in some of the Magma records, which was found by calculation: `status` says which records are affected.

## Files

| Folder | Contents |
|---|---|
| `gap-library/` | The fusion systems themselves and the GAP code, with its own [README](gap-library/README.md) |
| `catalogue/` | What is known about them. Generated: do not edit |
| `source/` | What was extracted from the Magma records. It does not change |
| `tools/` | The scripts that build the catalogue (`build_catalogue.py`) and the site (`build_site.py`), with the links to the papers. They need Python 3.12 or later, and no packages |
| `history/` | How the library was moved here from Magma. Not needed for anything else |

After a change to the papers or the library, run these two. Together they take less than a minute. They check the data against the papers, and stop with an error if something does not agree.

    python tools/build_catalogue.py
    python tools/build_site.py

## Where it came from

The library was made in Magma, as SmallFusionSystems in the package [fusion-systems](https://github.com/willendeavor/fusion-systems). That repository is kept as it was, with the original records. In December 2026 the library was moved here without Magma: scripts read the records as text, checked each one for contradictions, repaired five, removed four damaged copies, and wrote the rest as plain data. Six more had damaged records and were found again or rebuilt with GAP. [history/](history/README.md) has those scripts and explains the steps.

## Versions and citing it

What is known about a fusion system can change, so say which version you used and give the IDs. The version is in `CITATION.cff`, at the start of `catalogue/fusion_systems.json` and at the foot of every page of the site. If the catalogue takes a result from a paper, please cite that paper too.

## Credits

The Magma library was made with a refactored version of the package that Chris Parker and Jason Semeraro wrote for [Algorithms for fusion systems with applications to p-groups of small order](https://arxiv.org/abs/2003.01600). Many of the fusion systems that were added later were found with the GAP package in [their repository](https://github.com/semeraro3733-glitch/FusionSystems), which also said which groups to search for the 203 of order 3^8, 5^7 and 7^6. If you use those, please cite the paper and the repository. The References page of the site lists all the papers.

MIT licence, see `LICENSE`.
