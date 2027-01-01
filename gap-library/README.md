# The library of small fusion systems, for GAP

The fusion systems of the Magma library, as plain data that GAP 4.11 or later can read. No other package is needed.

    gap> Read( "gap-library/read.g" );
    gap> F := SmallFusionSystem( 27, 1 );;
    gap> List( F.essentials, e -> [ Size( e.E ), e.order ] );
    [ [ 9, 48 ], [ 9, 48 ] ]

The IDs are those of the Magma library, so `SmallFusionSystem( 27, 1 )` is the same fusion system there. Fusion systems that were found later have new IDs, and `found_by`:

- **15625.308 to 15625.349** are not in the Magma library. They are in Parker and Semeraro's paper, and were found again with their GAP package.
- **6561.1206 to 6561.1237, 78125.139 to 78125.178 and 117649.247 to 117649.377** were found with the same package, on 17 groups. They are in the lists in [Parker and Semeraro's repository](https://github.com/semeraro3733-glitch/FusionSystems), and `tools/published_lists.txt` says where.
- **6561.1139 to 6561.1205, 78125.122 to 78125.138 and 117649.195 to 117649.246** were built from direct products by `products.g`. They have `inside`, the two factors, and `index`, the index in their product. With `swap`, some automorphisms swap the factors.
- **512.50 to 512.53** are the fusion systems of PSL2(3583), PSL3(127), HS and O'N, built by `named.g`. They complete the list of reduced fusion systems of order 2^9 that are not direct products, in Theorem 6.1 of [arXiv:1606.05059](https://arxiv.org/abs/1606.05059). **512.54**, also built there, is the fusion system of PSL2(7) wr C3, which is almost reduced but not reduced.
- **512.55 to 512.62** are the direct products of order 2^9 of almost reduced fusion systems that were missing. They only have their two `factors`.
- **1024.20 to 1024.23** are the fusion systems of PSL2(5119), PSL3(1279), M24 and He, built by `named.g`. They complete the list of reduced fusion systems of order 2^10 that are not direct products, in Theorem 4.1 of [arXiv:2612.12978](https://arxiv.org/abs/2612.12978).
- **2048.1 to 2048.58, 4096.1 to 4096.114, 8192.1 to 8192.191, 19683.33 to 19683.500, 59049.1 to 59049.1298, 390625.17 to 390625.639, 1953125.1 to 1953125.2038, 823543.1 to 823543.104 and 5764801.1 to 5764801.179** are, with the 32 of order 3^9 and the 16 of order 5^8 that the Magma library has, all the direct products of these orders of almost reduced fusion systems in the library. They only have their two `factors`. The groups of these orders were not searched.
- **4096.115, 19683.501 to 19683.643, 390625.640 to 390625.934, 823543.105 to 823543.130 and 5764801.180 to 5764801.237** were built from direct products by `products.g`. They have `inside`, `index` and `swap`, as above.
- **4096.116 and 4096.117** are the fusion systems of PSL2(17) wr C3 and PSL3(3) wr C3, built by `named.g`.
- **2048.59 to 2048.66, 4096.118 to 4096.137 and 8192.192 to 8192.201** are the fusion systems of 33 finite simple groups, such as PSL5(5), G2(4), 3D4(2) and Suz, and of five extensions of these by an automorphism of order 3. Most were built by `simple_groups.g`, from the group itself. The six with `found_by` `large_simple_groups.g` are of larger groups, and needed other methods. The groups S of these orders were not searched, so the orders are not complete.
- **256.268 to 256.1098** are not almost reduced. They were built by `fibre_products.g` from almost simple groups A, such as PGL2(9) and M10: each is the fusion system of the group of pairs (a, r) in A x R with the same image in a common quotient, for a 2-group R. `tools/fibre_products.jsonl` has A and R for each. Order 2^8 is not complete.
- **1024.24 to 1024.58** are all the direct products of order 2^10 of almost reduced fusion systems in the library. They only have their two `factors`.
- **16.10 to 16.12, 32.39 to 32.48, 64.214 to 64.235, 81.33 to 81.49, 243.199 to 243.310, 625.52 to 625.77, 3125.420 to 3125.801 and 2401.28 to 2401.123** are not almost reduced. They were found by `complete.g` on 23 groups that the original search had skipped. With them, the library has every saturated fusion system with an essential subgroup on the groups of order up to 2^6, 3^5, 5^5 and 7^4, according to that search.
- **19683.644 to 19683.734, 59049.1299 to 59049.1342, 390625.935 to 390625.1030 and 823543.131 to 823543.219** were found by Parker and Semeraro. They are converted from the lists in [their repository](https://github.com/semeraro3733-glitch/FusionSystems), with their agreement. If you use one, please cite [their paper](https://arxiv.org/abs/2003.01600) and the repository. `tools/listed.jsonl` says where each one is in the lists.
- **128.501 to 128.1266** are not almost reduced either. They are on 319 groups, some that the original search had skipped and others that it went through only for almost reduced fusion systems. Most were found by `complete.g`. Two parts rest on arguments that nobody has reviewed: some subgroups were left out of the search because a separate calculation says that they cannot be essential, and 128.1195 to 128.1266, on SmallGroup(128, 1009), (128, 1578), (128, 2163) and (128, 2320), were found by theory because the search was too slow, and built one by one. With these, the library has every saturated fusion system with an essential subgroup on the groups of order 2^7, according to the searches and these arguments.
- **729.1323 to 729.2108** are not almost reduced either. They were found by `complete.g` on 22 groups: some that the original search had skipped, others that it went through only for almost reduced fusion systems, and SmallGroup(729, 479), where it did not finish. With these, the library has every saturated fusion system with an essential subgroup on the groups of order 3^6, according to the search. On SmallGroup(729, 65), (729, 67), (729, 290), (729, 325) and (729, 425) the number rests on arguments that nobody has reviewed.
- **16807.76 to 16807.2096** are not almost reduced either. They are on SmallGroup(16807, 43), where the original search did not finish, and on five of the groups after it, which that search did not come to. Those on SmallGroup(16807, 77), 16807.427 to 16807.2096, were found by theory because the search was too slow, and built one by one. The others were found by a search. With these, the library has every saturated fusion system with an essential subgroup on the groups of order 7^5, according to the search and that argument, which Wilbur Halford has checked and which has not been published.
- **15625.350 to 15625.9546** are not almost reduced either. They are on 33 groups: some that the original search had skipped, SmallGroup(15625, 65), where it did not finish, and groups after it, which it did not come to or only searched for almost reduced fusion systems. Those on SmallGroup(15625, 38), 15625.574 to 15625.4109, were found by theory and built one by one, because the search was too slow. A later search, with another program for one of its steps, gives the same number. The others were found by a search, which used tables for the subgroups C5^4 and C5^5. With these, the library has every saturated fusion system with an essential subgroup on the groups of order 5^6, according to the search and to arguments that nobody has reviewed.
- **256.255 to 256.267, 2187.869 to 2187.898, 78125.179 to 78125.368 and 117649.378 to 117649.403** are the direct products of orders 2^8, 3^7, 5^7 and 7^6 that were missing, are not almost reduced, and have an essential subgroup in each indecomposable factor. They only have their two `factors`.
- **15625.294, .298 and .301** are damaged in the Magma library. These are the same fusion systems, found again.
- **2187.853, 1024.15 and 1024.16** are damaged in the Magma library too. These are the same fusion systems, rebuilt by `recover.g` from the undamaged part of their records.

625.49 is the same fusion system as 625.44, and 1024.16 is the same as 1024.15. Both have `duplicate_of`.

## Direct products that are not listed

For orders up to 2^7, 3^6, 5^6 and 7^5 the library has every direct product with an essential subgroup. For larger orders, a direct product is only added if each of its indecomposable factors has an essential subgroup. All that fit this rule are there for orders 2^8, 3^7, 5^7 and 7^6. For larger orders, only the products of almost reduced fusion systems were added, so many that fit are missing. The Methods page of the site has the numbers. The original database was kept whole, so it also has some that do not fit.

Those that do not fit are F x C, where F is a fusion system in the library and C has no essential subgroups. `factors.jsonl` has 872 such C, with IDs such as `8.w3`: all of those on groups of order up to 2^5, 3^4, 5^3 and 7^2. This builds any product of two fusion systems with an ID:

    gap> F := SmallFusionProduct( "32.39", "8.w3" );;
    gap> Size( F.S );
    256

| Order | With a factor without essential subgroups | Of these, in the library |
|---|---|---|
| 2^8 | 2,029 | 134 |
| 3^7 | 7,700 | 185 |

Take one F for each entry that has an essential subgroup in every indecomposable factor, and one C for each line of `factors.jsonl` of the right order. This gives each of these products exactly once, because the factorisation into indecomposable fusion systems is unique. The numbers are right if the lists for the smaller orders are complete.

`SmallFusionSystem( "8.w3" )` loads one of the factors. They are not entries of the library, so `SmallFusionSystemIds` does not list them, and `IdFusionSystem` returns `fail` for a product that is not listed. `BaseFactors( F )` in `make_factors.g` gives the IDs of its indecomposable factors instead.

## Which fusion system is it?

`IdFusionSystem( F )` looks up a saturated fusion system F in the library. It needs the GAP package [FusionSystems](https://github.com/semeraro3733-glitch/FusionSystems) of Parker and Semeraro, and F is an object of that package. It does not come with GAP.

    gap> LoadPackage( "FusionSystems" );;
    gap> IdFusionSystem( GroupFusionSystem( AlternatingGroup( 12 ), 3 ) );
    "243.21"
    gap> IdFusionSystem( GroupFusionSystem( DihedralGroup( 8 ), 2 ) );
    fail

`FusionSystemName( "243.21" )` gives a finite group with that fusion system, here `"A12"`, or `fail` if the catalogue does not name one. Other groups can have the same fusion system: 8.1 is that of PSL(2,7) and also of Alt(6).

- **An ID is certain:** it is only given after an isomorphism with that fusion system was found.
- **`fail` means that F is not in the library.** It does not mean that F is new, because the library is not a classification.
- **Time:** a few seconds for most fusion systems up to order 3^7, and usually up to two minutes for larger ones. A few took longer, the slowest of those tested nine minutes. It is too slow for the fusion systems of orders 2^11, 2^12, 5^8 and 7^7, and the five on the group 512.u1: those that were tried gave no answer, some of them after nine minutes.
- **Tested** on 452 fusion systems of all orders up to 7^6, each moved to a copy of S on other generators. No answer was wrong.

## Files

| File | Contents |
|---|---|
| `groups.jsonl` | The groups S, one per line. `729.95` is SmallGroup(729, 95) on its own generators. `512.u1` is a group with no SmallGroup ID |
| `systems/N.jsonl` | The fusion systems on groups of order N, one per line |
| `found.jsonl` | The fusion systems that were added or found again later. They are also in `systems/` |
| `withheld.json` | IDs that are left out, because their Magma records are damaged. There are none since December 2026 |
| `read.g` | The reader |
| `identify.g` | `IdFusionSystem`. `read.g` loads it |
| `named.g` | Builds 512.50 to 512.54, 1024.20 to 1024.23, 4096.116 and 4096.117. Needs the packages FusionSystems and FusionConstructions |
| `simple_groups.g` | Builds 2048.59 to 2048.65, 4096.118 to 4096.135, 8192.192 to 8192.197 and 8192.200, and has two tests for them. Needs the packages FusionSystems and FusionConstructions |
| `large_simple_groups.g` | Builds 2048.66, 4096.136, 4096.137, 8192.198, 8192.199 and 8192.201, and tests its methods on smaller groups. Needs the same packages |
| `fibre_products.g` | `FibreProductLines( A, R )` builds the fusion systems of order 2^8 from an almost simple group A and a 2-group R. Needs the same packages |
| `recover.g` | Rebuilds 2187.853, 1024.15 and 1024.16. Needs the packages FusionSystems and FusionConstructions |
| `names.json` | The groups for `FusionSystemName`. `tools/build_catalogue.py` writes it |
| `check.g`, `check_id.g` | Tests: every fusion system loads, and random ones are found again on another copy of S |
| `products.g` | `SystemsInsideProducts( ids1, ids2 )` builds fusion systems from direct products, without a search. Needs the package [FusionConstructions](https://github.com/willendeavor/FusionConstructions), which does the work |
| `complete.g` | `FusionSystemsOnGroup( group, file )` searches a small group for every saturated fusion system, not only the almost reduced ones. `CountWithoutEssentials( S )` counts those without essential subgroups. Needs the packages FusionSystems and FusionConstructions |
| `factors.jsonl`, `factor_groups.jsonl` | 872 fusion systems without essential subgroups on groups of order up to 2^5, 3^4, 5^3 and 7^2, for `SmallFusionProduct`, and the groups that are not in `groups.jsonl` |
| `make_factors.g` | made those two files. `BaseFactors( F )` gives the IDs of the indecomposable direct factors of a fusion system |
| `write.g` | Writes fusion systems of the package FusionSystems in the format of the library, for that script |

## Format

Every line is one JSON object. An element of S is the list of its exponents over the generators g_1, ..., g_n.

- **Groups** list the relations that are not trivial: `powers` has `[i, x]` for g_i^p = x, and `commutators` has `[i, j, x]` for [g_i, g_j] = x.
- **Fusion systems** have the ID of their `group`, `aut_S`, and one of the `essentials` for each F-class. An automorphism is the list of the images of g_1, ..., g_n, or of `basis`. The automorphisms generate Aut_F(E) together with the conjugations by N_S(E), and `order` is |Aut_F(E)|.
- **Direct products** have the IDs of their two `factors` in place of the automorphisms.

`order` could be worked out from the rest. It is stored so that the reader notices if the data is damaged.

Names of groups, references and whether a fusion system is exotic are not here. They are in `catalogue/`, by the same IDs.

## How it is made

The fusion systems of the Magma library were converted once, by `build_library.py` in [history/](../history/README.md). All fusion systems on isomorphic groups were moved to one copy of the group, by isomorphisms that were checked on every element. Those lines do not change any more.

The fusion systems in `found.jsonl` were added afterwards. Those of order 5^6 are described in `tools/paper_systems.py`, the direct products and those from `products.g` in `tools/product_systems.py`, those from `named.g`, `simple_groups.g` and `large_simple_groups.g` in `tools/named_systems.py`, those from `fibre_products.g` in `tools/fibre_products.py`, those from `complete.g` in `tools/small_systems.py`, the direct products that are not almost reduced in `tools/other_products.py`, and the others in `tools/search_systems.py`. `tools/build_catalogue.py` stops if a fusion system there has no description.

## Fusion systems on p^(1+2) x p^(1+2)

`products.g` gives every saturated fusion system F with O_p(F) = 1 on S = S1 x S2, where p is odd and S1 and S2 are extraspecial of order p^3 and exponent p:

1. O^p'(F) is a direct product F1 x F2 of saturated fusion systems on two factors isomorphic to S1 and S2. This is the Main Theorem of M. van Beek, *Fusion Systems and Simple Groups With Class Two Sylow p-subgroups*, [arXiv:2409.18870](https://arxiv.org/abs/2409.18870), for this group. For p >= 5 it is also Proposition 4.3.9 of W. Halford, *Saturated Fusion Systems over a Direct Product of p-groups*, PhD thesis, University of Birmingham, 2026.
2. O_p(F) = 1 gives O_p(F1) = O_p(F2) = 1, so F1 and F2 are in the classification of A. Ruiz and A. Viruel, *The classification of p-local finite groups over the extraspecial group of order p^3 and exponent p*, Math. Z. 248 (2004), 45-65.
3. F is generated by O^p'(F) and Aut_F(S). So it is given by F1, F2 and Out_F(S), which is a p'-group between Out_{F1 x F2}(S) and the stabiliser of F1 x F2 in Out(S).

`products.g` lists these. There are 21 for p = 3, 12 for p = 5 and 142 for p = 7. The fusion systems that were new to the library were tested in GAP. For p = 3 and 5 these are also the numbers in Parker and Semeraro's paper. The number for p = 7 was calculated here and is not published.
