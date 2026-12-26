# Papers linked to systems in the SmallFusionSystems catalogue

A literature search for papers on saturated fusion systems that say something about a particular system, or a particular p-group S, in the catalogue. The data is in `literature.json`; this file is the readable version.

System IDs such as `128.6` are the catalogue's. "Core-free" means O_p(F) = 1. A claim marked *read* was read in the paper itself, *abstract* only in the abstract, *cited* in another paper that quotes it.

There are 77 papers and 395 links. When this search began, the catalogue marked 1455 systems "unknown".

- **Settled by papers: 429.** 22 are exotic and 407 are realised by a finite group. In `literature.json` these have `settles_unknown`.
- **Conjectural: 1026.** 589 are probably exotic and 437 are probably realised. This comes from a calculation made here, and no paper found states it. In `literature.json` these have `conjectural_status`. They should not be counted as proved. The catalogue has 1006 of them (573 and 433): it also settles 20 direct products that have one of the 19 systems of GP25, Table 4 as a factor, 16 as exotic and 4 as realised.

## 1. Systems marked "unknown" that the literature settles

### Exotic

| System | What it is | Source |
|---|---|---|
| 1024.2 | Sol(3), the smallest Benson-Solomon system, and the only exotic system on a 2-group of order at most 2^10 | BGLvB26, Theorems 1.1 and 4.1(i); OV09, Theorem 7.8 |
| 6561.1 | A Henke-Shpectorov system on a Sylow 3-subgroup of PSp4(9) | GPSvB25, Theorem 1.1(2), Propositions 6.3 and 7.2 |
| 6561.3, .4, .7, .8 | Diaz-Ruiz-Viruel systems on the maximal class group B(8;0,0,0) | GP25, Theorem B.4 and Table 4 |
| 6561.9, .10, .11, .12 | Diaz-Ruiz-Viruel systems on B(8;0,1,0) and B(8;0,2,0) | GP25, Theorem B.4 and Table 4 |
| 6561.13 | The Parker-Semeraro system on B(8;1,0,0) | GP25, Theorem B.4 and Table 4 |
| 6561.14, .15, .16 | Parker-Semeraro systems on B(8;1,0,2) | GP25, Theorem B.4 and Table 4 |
| 243.11, .12, .15, .16 | Central extensions 3.F of Diaz-Ruiz-Viruel systems, on B(5;0,0,0) | GP25, Theorem B.4 and Table 4 |
| 2187.445, .446, .449, .450 | Central extensions 3.F of Diaz-Ruiz-Viruel systems, on B(7;0,0,0) | GP25, Theorem B.4 and Table 4 |

### Realised by a named group

| System | Group | Source |
|---|---|---|
| 128.6 | M22 | OV09, Theorem 5.11 and Table 5.2 |
| 128.7 | M23 | OV09, Theorem 5.11 and Table 5.2 |
| 128.9 | McL | OV09, Theorem 5.11 and Table 5.2 |
| 128.10 | J3 | OV09, Theorem 4.8 |
| 128.11 | J2 | OV09, Theorem 4.8 |
| 256.5 | Ly | AOV17, case (e), SmallGroup(256,6665) |
| 1024.1 | Co3 | BGLvB26, Theorem 4.1(i); OV09, Theorem 7.8 |
| 6561.2 | PSL3(q) with v_3(q-1) = 4, for example q = 163 | GP25, Theorem B.4 and Table 4 |
| 6561.5 | 3D4(q) with v_3(q^2-1) = 3, for example q = 53 | GP25, Theorem B.4 and Table 4 |
| 6561.6 | PSL3(q) with its graph automorphism, v_3(q-1) = 4 | GP25, Theorem B.4 and Table 4 |
| 243.10 | SL3(q) with v_3(q-1) = 2, for example q = 19 | GP25, Theorem B.4 and Table 4 |
| 2187.444, .447 | SL3(q) and SL3(q).2 with v_3(q-1) = 3, for example q = 109 | GP25, Theorem B.4 and Table 4 |
| 729.99, .101, .103 | 3.PGL3(q) with v_3(q-1) = 2 | GP25, Theorem B.4 and Table 4 |
| 729.100, .102, .104 | 3.PGL3(q).2 with v_3(q-1) = 2 | GP25, Theorem B.4 and Table 4 |
| 2187.442 | PGL3(q) with v_3(q-1) = 3, for example q = 109 | GP25, Theorem B.4 and Table 4 |
| 2187.452 | PSL3(q^3).3 for suitable q | GP25, Theorem B.4 and Table 4 |

The example values of q were worked out here and are not in the paper.

### Realised, group not named

Every "unknown" system on a 2-group, except 1024.2, comes from a finite group. AOV17 (Theorem B) proves this for order up to 2^9, and BGLvB26 (Theorem 1.1) extends it to 2^10 with Sol(3) as the only exception. This covers 393 entries, including the seven named above. The theorems do not say which group realises each one.

### How the matches were made

- **1024.1 and 1024.2.** They are the only two core-free entries on their group. The number of F-classes of involutions, computed from the stored automorphisms, is two for 1024.1 (as in Co3) and one for 1024.2 (as in Sol(3)). The same computation on 1024.17, already named PSL5(2), gave the expected counts.
- **128.6 to 128.11 and 256.5.** Matched by S, the list of essentials with their outer automisers, and the number of F-classes of elements of order 2, 4 and 8. The two systems on SmallGroup(128,934) are told apart by involution classes: one for J3, two for J2.
- **6561.1.** Matched by the automiser of the elementary abelian subgroup of order 3^6, which involves PSL3(4), and by the 3^4 essential with outer automiser of order 5760.
- **6561.2 to 6561.16.** Table 4 of GP25 has as many rows for these groups as the catalogue has entries, and the essentials agree row by row. One point stays open: which of the pairs 6561.9/.10 and 6561.11/.12 lies on B(8;0,1,0) and which on B(8;0,2,0). All four are exotic either way.
- **The maximal class systems on groups of order 3^5, 3^6 and 3^7.** Table 4 of GP25 lists every saturated system on these groups except N_F(S), including those with a normal p-subgroup. The rows were matched by |Out_F(S)| and by the number, type and outer automisers of the essentials.

### Conjectural, but close to a theorem

For 161 of the conjectural systems (51 probably exotic, 110 probably realised) the status follows from published theorems and a few facts about S. No subsystem has to be identified by computer. In `literature.json` these links have `by_theorem`. Write Q = O_p(F) and X = C_S(Q)/Z(Q). Then C_F(Q)/Z(Q) is a core-free system on X (AOV12, Lemma 2.3).

- **106 probably realised: X = 3^(1+2), of exponent 3.** Every core-free system on this group is realised (RV04, Theorem 1.1; also GP25, Theorem B.1), so F is realised (BMOR21, Corollary D).
- **18 probably exotic: X = SmallGroup(81,8).** Every core-free system on this group is exotic (GP25, Theorem B.4 and Table 4). A group realising F would realise C_F(Q)/Z(Q) as well (BMOR21, Lemma 1.6).
- **37 direct products** with a factor that is settled above or in one of these two lists.

Q and X were computed with two separate programs, one of them in GAP, and they agree. The papers do not name these systems, so the step to each one is made here.

### Conjectural: from the subsystem of index p

Seventeen core-free systems at odd primes are not covered by the published tables, because those tables assume O^p(F) = F. Here O^p(F) lies on a subgroup T of index p. It was computed from the stored automorphisms and matched to a catalogue entry. The theorems below then suggest the status of F:

- If O^p(F) is realised, F is realised (BMOR21, Theorem A).
- If O^p(F) is exotic, F is exotic. If a group G realised F, then O^p(G) would realise O^p(F) (BMOR21, Lemma 1.15).

| System | O^p(F) | Conjectured status |
|---|---|---|
| 243.190 | 81.23 = 3D4(4) | probably realised, perhaps by 3D4(4).3 |
| 729.699 | 243.1 = 2F4(8) | probably realised, perhaps by 2F4(8).3 |
| 3125.66 | 625.1 = PSU5(4) | probably realised, perhaps by PGU5(4) |
| 243.178, .180 | 81.2, 81.6 | probably exotic |
| 243.182, .184 | 81.16, 81.17 | probably exotic |
| 243.187, .188, .191, .193 | 81.21, 81.22, 81.26, 81.25 | probably exotic |
| 729.700, .701, .702, .703, .705 | 243.2, 243.4, 243.5, 243.6, 243.3 | probably exotic |
| 3125.67 | 625.3 | probably exotic |

These are conjectures: they rest on a computer calculation with the stored data that has not been peer reviewed. The group names are weaker still, because the theorem only says that some group exists. The method was tested on four entries with known groups (243.186, 243.189, 729.692 and 729.709), and it gave the expected subsystem each time.

No paper was found that states any of these seventeen results. Products with one of these systems as a factor get a conjectural status too: 32 probably exotic and 4 probably realised. The exotic ones use a deduction from HL25, Theorem 1.

### Conjectural: from the reduction, for systems with a normal p-subgroup

The other 973 systems all have Q = O_p(F) not trivial. For each one the subsystem E = O^p(C_F(Q)/Z(Q)) suggests the status. E is always core-free with O^p(E) = E, so it appears in the published tables.

- If E is exotic, F is exotic. Centralisers, central quotients and O^p of a realised system are all realised (BMOR21, Lemmas 1.6 and 1.15).
- If E is realised, F is realised. This uses BMOR21, Theorems A and C, and AOV12, Proposition 2.18.

E was computed for 910 systems, and it matched a catalogue entry every time. The other 63 are large products, judged by their factors. Together, 543 are probably exotic and 430 are probably realised.

| p | Order | Probably exotic | Probably realised |
|---|---|---|---|
| 3 | 243 | 20 | 17 |
| 3 | 729 | 85 | 170 |
| 3 | 2187 | 90 | 106 |
| 3 | 6561 | 101 | 82 |
| 5 | 3125 | 133 | 29 |
| 5 | 15625 | 110 | 26 |
| 7 | 16807 | 4 | 0 |

The entry each system reduces to is given in `literature.json`, in the links whose target starts with "systems that reduce to".

Checks:

- The same computation on 226 systems whose status was known independently gave the right answer each time.
- The 19 systems on maximal class 3-groups, which GP25 settles, were computed before their row in Table 4 was found. All 19 agree with it.
- For 120 products, the reduction and the factors give the same answer.
- The underlying group of E was matched by an explicit isomorphism in every case.

These are conjectures too, and the probably realised systems have no group name. The results depend on the stored automorphisms, and on the exotic entries in the published tables being right. They were computed here and are not stated in any paper found.

### Still unknown

No paper found settles the 1026 systems with a conjectural status, so they are still unproved. No system is without at least a conjectural status.



## 2. Other findings worth showing on the site

- **343.8, 343.10 and 343.13** are the Ruiz-Viruel systems RV2, RV1 and RV3. None is the fusion system of a block (KS08). Papers also give their K-theory (CCM18), cohomology (Yag07), punctured groups (HLL22) and conjectural character counts (KLLS25: 41 for RV1 and 33 for RV2).
- **625.27** is the smallest Parker-Stroth system (PSt15, Proposition 3.5).
- **16807.1**, Grazian's system on a subgroup of the Monster's 7-local structure, is not the fusion system of a block (Ser24).
- **81.21** is worked out in full as an example, with its character table (LawS25, Section 9).
- **81.16, 81.17, 729.8 to 729.11 and 6561.9 to 6561.12** are not fusion systems of 3-blocks (Ser23, Theorem 1.3).
- **117649.159 to 117649.164**, products of RV1 with an abelian factor, are not fusion systems of blocks (LXZ17, Theorem 3.4, with KS08).
- **1024.2 = Sol(3)** has the largest literature of any entry: {len([1 for l in K if l['target']=='1024.2'])} links.
- **Counts that agree.** For nine Sylow groups of sporadic groups, the catalogue has exactly as many core-free entries as Table 1 of Gau26a, and as many exotic ones. The counts in Mon20 for SU4(3) and SU4(5) agree too.

## 3. Possible gaps in the catalogue

These come from comparing the papers with the catalogue. Nothing in the catalogue was changed.

- **Order 2^10.** BGLvB26 (Theorem 4.1) also lists reduced systems for M24, He, the dihedral group and the semidihedral group of order 1024. The catalogue has none of these.
- **SmallGroup(15625,661).** GP25 (Theorem B(ii)) finds a unique system on this group with one essential subgroup and Out_F(S) cyclic of order 4. The catalogue has no entry on this group. The system is not core-free.
- **PSp4(9) at 3.** GPSvB25 has two Henke-Shpectorov systems on this group. Only 6561.1 is in the catalogue.

## 4. All links

One row per claim; targets sharing a claim are grouped. The full matching notes are in `literature.json`.

### 2-groups

| Target | Paper | Claim | Where | Evidence | Confidence |
|---|---|---|---|---|---|
| 8.1 | CC23 | The monoid of representations invariant under the 2-fusion of A6 is not even half-factorial. | Introduction and Section 4 | read | high |
| 8.1, 16.1, 32.4, 64.1, 128.2, 256.1 | AOV12 | The unique reduced system on this dihedral group; it is realised by PSL2(q) and is tame. | Proposition 4.3 | read | high |
| 8.2 | CC23 | The monoid of fusion-invariant representations is factorial for the fusion system of S4 on D8. | Example 2.14 and Section 3 | read | high |
| 16.3 | CC23 | The monoid of representations invariant under the 2-fusion of PSL3(3) is not factorial. | Introduction | read | high |
| 16.3, 32.6, 64.3, 128.3, 256.2 | AOV12 | The unique reduced system on this semidihedral group; it is realised by PSU3(q) for suitable q and is tame. | Proposition 4.4 | read | high |
| 64.6 | vB22a | Appears in the classification of systems generated by the normalisers of two essential subgroups in a rank 2 amalgam, as the system of M12. | Main Theorem (ii) | read | high |
| 64.7 | vB22a | Appears in the classification of systems generated by the normalisers of two essential subgroups in a rank 2 amalgam, as the system of G2(3). | Main Theorem (ii) | read | high |
| 64.14, 81.1, 81.5, 125.11, 125.13, 128.5, 243.21, 512.24, 625.50, 729.67, 729.70, 1024.6, 6561.17, 15625.13 | AOV12 | Fusion systems of alternating groups are tame at every prime. | Proposition 4.8 | read | high |
| core-free systems on a Sylow p-subgroup of PSL3(4) (64.30, 64.31) | vB24 | A core-free system on a p-group of class two is, up to index prime to p, a product of systems on Sylow p-subgroups of PSL3(q), of PSp4(2^a) systems, and of systems built from Alt(6). This group is one of those listed. | Main Theorem (i) | read | high |
| 128.6 | OV09 | This is the 2-fusion system of M22; the paper lists all core-free systems on this 2-group. | Theorem 5.11 and Table 5.2 | read | high |
| 128.6, 128.7, 128.8, 128.9, 128.10, 128.11 | AOV12 | The 2-fusion systems of PSL4(5), M22, M23, McL, J2 and J3 are all reduced and tame, so no exotic system reduces to them. | Proposition 4.5 | read | high |
| 2-fusion systems of sporadic groups (128.6, 128.7, 128.9, 128.10, 128.11, 256.5, 1024.1) | Oli16s | The 2-fusion system of this sporadic group is simple and is tamely realised by the group itself. | Introduction and Theorem A | read | high |
| 128.7 | OV09 | This is the 2-fusion system of M23; the paper lists all core-free systems on this 2-group. | Theorem 5.11 and Table 5.2 | read | high |
| 128.7, 128.9, 128.10, 256.5 | LR16 | If an involution centraliser in a 2-fusion system has this system (M23, J3, McL or Ly) as K, with generalised Fitting subsystem a cyclic group times K and with the same 2-rank as S, then K is a component of the whole system. | Theorem 1.1 | read | high |
| 128.8 | OV09 | This is the 2-fusion system of PSL4(5) (the catalogue names the same system U4(3)). | Theorem 5.11 and Table 5.2 | read | high |
| 128.9 | OV09 | This is the 2-fusion system of McL; the paper lists all core-free systems on this 2-group. | Theorem 5.11 and Table 5.2 | read | high |
| 128.10 | OV09 | This is the 2-fusion system of J3; J2 and J3 give the only core-free indecomposable systems on their common Sylow 2-subgroup. | Theorem 4.8 | read | high |
| 128.10 | vB25 | The 2-fusion system of J3 has three proper saturated core-free subsystems, those of J2, PSL3(4):2 and PGL3(4):2. | Introduction, after Theorem C (citing OV09, Theorem 4.8) | read | high |
| 128.11 | OV09 | This is the 2-fusion system of J2; J2 and J3 give the only core-free indecomposable systems on their common Sylow 2-subgroup. | Theorem 4.8 | read | high |
| 128.11 | vB22a | Appears in the classification of systems generated by the normalisers of two essential subgroups in a rank 2 amalgam, as the system of J2. | Main Theorem (ii) | read | high |
| 256.5 | AOV17 | This is the 2-fusion system of the Lyons group Ly, the only indecomposable reduced system on this 2-group. | Theorem listing reduced systems of order at most 2^9, case (e), SmallGroup(256,6665) | read | high |
| 256.5 | Oli16 | The reduced system of Ly appears in the classification of reduced systems on 2-groups of sectional rank at most 4. | Proposition 6.6 (as cited by AOV17) | cited | medium |
| 256.6 | vB24 | PSp4(4) is one of the cases in the classification of core-free systems on p-groups of class two. | Main Theorem (ii) | read | high |
| 512.5 | vB22a | Appears in the classification of systems generated by the normalisers of two essential subgroups in a rank 2 amalgam, as the system of PSp6(3). | Main Theorem (ii) | read | high |
| 1024.1 | BGLvB26 | This is the 2-fusion system of the sporadic group Co3; Sol(3) and Co3 are the only reduced systems on this 2-group. | Theorem 4.1(i) | read | high |
| 1024.1, 1024.2 | OV09 | Classifies the core-free, centre-free systems on a Sylow 2-subgroup of Co3 (equivalently of Spin7(3)): they come from Co3, from Sol(3), and one further case from Aut(PSp6(3)). | Theorem 7.8 | read | high |
| 1024.2 | BGLvB26 | This is the Benson-Solomon system Sol(3), and it is the only exotic saturated fusion system on any 2-group of order at most 2^10. | Theorem 1.1; Theorem 4.1(i) | read | high |
| 1024.2 | LO02 | Constructs the systems Sol(q) as 2-local finite groups and shows they are exotic; Sol(3) is the smallest. | Introduction; Section 2 and Theorem 3.4 | read | high |
| 1024.2 | LO05 | Corrects the construction of the systems Sol(q) in the 2002 paper. | whole paper | cited | high |
| 1024.2 | LO23c | Corrects a claim about the systems Sol(q): elementary abelian subgroups of rank 3 form two conjugacy classes, not one. | Introduction | read | high |
| 1024.2 | AC10 | Gives a second construction of the systems Sol(q) from an amalgam of groups. | whole paper | cited | high |
| 1024.2 | Sol74 | Shows that no finite group has this pattern of 2-fusion, in which all involutions are conjugate and their centralisers involve Spin7(q); the origin of the Solomon systems. | whole paper | cited | high |
| 1024.2 | Ben98 | Predicts classifying spaces for these systems from the Dwyer-Wilkerson space BDI(4). | whole chapter | cited | high |
| 1024.2 | Kes06 | Sol(3) is not the fusion system of any 2-block of a finite group. | main theorem | cited | high |
| 1024.2 | Cra11 | Extends Kessar's result: no Sol(q) is the fusion system of a 2-block. | Theorem 9.34 | cited | high |
| 1024.2 | LSe23 | A hypothetical block with fusion system Sol(q) would have 12 weights; also lists all centric radical subgroups, treating Sol(3) separately. | Theorems 1.1-1.3; Section 3.1 | read | high |
| 1024.2 | Sem19 | Counts ordinary weights by defect for Sol(q) and verifies an analogue of the ordinary weight conjecture. | Theorem 2.2 and Section 6 | read | high |
| 1024.2 | HLL22 | Sol(3) has a punctured group, and no larger inequivalent Sol(q) does. | Theorem 1.4 and Theorem 4.1 | read | high |
| 1024.2 | HL17 | Outer automorphism groups of the Sol(q) are cyclic, generated by field automorphisms; for q = 3 the group is trivial, so Sol(3) has no proper almost simple extension. | Theorem 1 (with l = 0) | read | high |
| 1024.2 | Grb06 | Computes the mod 2 cohomology of the classifying space of Sol(q) over the Steenrod algebra. | Theorem 1.1 | read | high |
| 1024.2 | COS08 | The classifying spaces of the linking systems of the Sol(q) are simply connected, and the systems Sol(q) are sorted up to isomorphism. | Theorem B (as cited by HL18) | cited | high |
| 1024.2 | HL18 | Studies 2-fusion systems in which an involution centraliser has a component Sol(q). | Introduction and Lemma 2.42 | read | medium |
| 1024.2 | Sam23 | A survey that names the Solomon systems as the only known simple exotic systems at the prime 2, and gives 2^10 as the order for q = 3. | Example 2.11(i) | read | high |
| every system on a 2-group of order at most 2^10 except 1024.2 (393 entries) | BGLvB26 | Every saturated fusion system on a 2-group of order at most 2^10 is realised by a finite group, except Sol(3). | Theorem 1.1 | read | high |
| 1024.4 | BGLvB26 | Listed among the reduced fusion systems on 2-groups of order 2^10, realised by PSp4(17). | Theorem 4.1, case (c) | read | high |
| 1024.5 | BGLvB26 | Listed among the reduced fusion systems on 2-groups of order 2^10, realised by G2(17). | Theorem 4.1, case (d) | read | high |
| 1024.6 | BGLvB26 | Listed among the reduced fusion systems on 2-groups of order 2^10, realised by Alt(14). | Theorem 4.1, case (f) | read | high |
| 1024.7 | BGLvB26 | Listed among the reduced fusion systems on 2-groups of order 2^10, realised by PSL4(9). | Theorem 4.1, case (e) | read | medium |
| 1024.8 | BGLvB26 | Listed among the reduced fusion systems on 2-groups of order 2^10, realised by PSU5(2). | Theorem 4.1, case (h) | read | high |
| core-free systems on a Sylow 2-subgroup of PSU5(2) (1024.8) | vB23r | Every core-free system on this group is realised by an almost simple group with socle PSU5(2). | Theorem A | read | high |
| 1024.9 | BGLvB26 | Listed among the reduced fusion systems on 2-groups of order 2^10, realised by Omega8^-(3). | Theorem 4.1, case (f) | read | high |
| 1024.17 | BGLvB26 | Listed among the reduced fusion systems on 2-groups of order 2^10, realised by PSL5(2). | Theorem 4.1, case (g) | read | high |
| 1024.17 | OV09 | PSL5(2), M24 and He share a Sylow 2-subgroup, and these three groups give all core-free indecomposable systems on it. The catalogue holds only the PSL5(2) system. | Theorem 6.10 | read | high |
| 1024.17 | GY19 | The infinite group that Robinson's model attaches to the 2-fusion system of GL5(2) has mod 2 cohomology different from that of the group. | Theorem 1.2 (case n = 5) | read | high |
| every system on a 2-group of order at most 2^9 (392 entries) | AOV17 | Every saturated fusion system on a 2-group of order at most 2^9 is realised by a finite group. | Theorem B | read | high |
| systems on bicyclic 2-groups, including dihedral, semidihedral, quaternion and wreathed groups (36 entries) | Sam12 | Classifies all fusion systems on bicyclic 2-groups, names a realising group for each, and finds no exotic one. | Theorem 3.19 | read | high |
| systems on dihedral, semidihedral and generalised quaternion 2-groups (33 entries) | CG10 | Counts all saturated systems, including the trivial one: three on a dihedral group, three on a generalised quaternion group of order at least 16, four on a semidihedral group. All come from finite groups. | Theorem 1.1 and Section 5 | read | high |
| systems on dihedral, semidihedral and generalised quaternion 2-groups (33 entries) | Sam10 | Among metacyclic 2-groups only these and the homocyclic groups of rank 2 carry non-nilpotent fusion systems. | Theorem 1 | read | high |

### 3-groups

| Target | Paper | Claim | Where | Evidence | Confidence |
|---|---|---|---|---|---|
| SmallGroup(27,3) (27.1, 27.2, 27.3, 27.4) | Yag07 | Studies the cohomology and stable splittings of classifying spaces of all systems of finite groups on 3^{1+2}. | Section 6 | read | high |
| SmallGroup(27,3) (27.1, 27.2, 27.3, 27.4) | KLLS25 | Systems on this group have only the trivial compatible family of cohomology classes, and many counting conjectures hold for them. | Theorem 4.4 and introduction | read | high |
| SmallGroup(27,3) (27.1, 27.2, 27.3, 27.4) | Gau26a | Lists 4 core-free systems (2 simple, 0 exotic) on this group, a Sylow subgroup of J4, Ru, He, M24 and others. | Table 1 | read | high |
| systems that reduce to 27.1 (37 entries) | BMOR21 | Conjectural: probably realised by some finite group, because E = 27.1 (PSL(3,3)) is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| 27.2 | HLL22 | Besides the standard one, this system has a second punctured group extending the centric linking system, with the normaliser of the centre equal to 3.S6. | Theorem 6.4(b) | read | high |
| systems that reduce to 27.2 (37 entries) | BMOR21 | Conjectural: probably realised by some finite group, because E = 27.2 (2F(4,2)') is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| systems that reduce to 27.3 (16 entries) | BMOR21 | Conjectural: probably realised by some finite group, because E = 27.3 (PSL(3,3).C2) is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| 27.4 | HLL22 | Has extra punctured groups extending the centric linking system, one of which comes from the Rudvalis group Ru. | Theorem 6.4(c) | read | high |
| 27.4, 125.3 | KKNS14 | One of the two orders (27 and 125) at which a non-abelian defect group can carry a fusion system fusing all non-trivial elements. | Theorem 1.2 | read | high |
| systems that reduce to 27.4 (16 entries) | BMOR21 | Conjectural: probably realised by some finite group, because E = 27.4 (J4) is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| systems that reduce to 81.1 (30 entries) | BMOR21 | Conjectural: probably realised by some finite group, because E = 81.1 (A9) is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| systems that reduce to 81.2 (33 entries) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 81.2. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 81.3 (28 entries) | BMOR21 | Conjectural: probably realised by some finite group, because E = 81.3 (C(2,3)) is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| systems that reduce to 81.4 (15 entries) | BMOR21 | Conjectural: probably realised by some finite group, because E = 81.4 (C(3,2)) is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| 81.5 | CC23 | The monoid of representations invariant under the 3-fusion of S9 is not factorial, though it is half-factorial. | Examples 2.5, 2.10 and 4.3 | read | high |
| systems that reduce to 81.5 (14 entries) | BMOR21 | Conjectural: probably realised by some finite group, because E = 81.5 (A11) is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| systems that reduce to 81.6 (14 entries) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 81.6. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| 81.16, 81.17, 729.8, 729.9, 729.10, 729.11, 6561.9, 6561.10, 6561.11, 6561.12 | Ser23 | This exotic system is not the fusion system of any 3-block of a finite group. | Theorem 1.3 | read | high |
| 81.16, 81.17, 729.8, 729.9, 729.10, 729.11, 6561.9, 6561.10, 6561.11, 6561.12 | Jab22 | Reduces the question whether this exotic system comes from a 3-block to blocks of quasisimple groups. | Theorems 1.1-1.3 | read | high |
| 81.16, 81.17, 729.8, 729.9, 729.10, 729.11, 6561.9, 6561.10, 6561.11, 6561.12 | CFS16 | The classifying space of this exotic system is cellular with respect to BZ/3^l exactly when l is at least 2; the case l = 1 is described explicitly. | Theorem 5.1(ii) | read | high |
| systems that reduce to 81.16 (13 entries) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 81.16. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 81.17 (9 entries) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 81.17. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 81.20 (68 entries) | BMOR21 | Conjectural: probably realised by some finite group, because E = 81.20 (2A(2,8)) is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| 81.21 | LawS25 | Works through one system in full: its classes, a character-table matrix and a basis of fusion-stable characters. It has 8 classes and is described as an exotic simple system. | Section 9, Example 6.2 and Table 1 | read | high |
| 81.21, 81.22, 81.25, 81.26, 243.2, 243.3, 243.6, 729.2, 729.3, 729.6, 729.7, 2187.4, 2187.6, 2187.8, 6561.3, 6561.4, 6561.7, 6561.8 | CFS16 | The classifying space of this exotic system is cellular with respect to BZ/3^l for every l. | Theorem 5.1(i) | read | high |
| systems that reduce to 81.21 (49 entries) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 81.21. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 81.22 (47 entries) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 81.22. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 81.23 (19 entries) | BMOR21 | Conjectural: probably realised by some finite group, because E = 81.23 (3D(4,4)) is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| systems that reduce to 81.24 (18 entries) | BMOR21 | Conjectural: probably realised by some finite group, because E = 81.24 (2A(2,8).C2) is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| systems that reduce to 81.25 (21 entries) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 81.25. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 81.26 (20 entries) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 81.26. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 243.1 (729.656, 729.674) | BMOR21 | Conjectural: probably realised by some finite group, because E = 243.1 (2F(4,8)) is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| systems that reduce to 243.2 (729.655, 729.673) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 243.2. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 243.3 (729.658, 729.676) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 243.3. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 243.4 (729.660, 729.678) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 243.4. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 243.5 (729.661, 729.679) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 243.5. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 243.6 (729.657, 729.675) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 243.6. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 243.7 (729.665, 729.683) | BMOR21 | Conjectural: probably realised by some finite group, because E = 243.7 (2A(2,8).S3) is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| 243.10 | GP25 | Realised by SL3(q) with v_3(q-1) = 2, for example SL3(19). | Theorem B.4 and Table 4 | read | high |
| 243.11 | GP25 | Exotic: the paper lists it as 3.F(3^4,2), where F(-,-) is the notation of Diaz, Ruiz and Viruel. | Theorem B.4 and Table 4 | read | high |
| 243.12 | GP25 | Exotic: the paper lists it as 3.F(3^4,1), where F(-,-) is the notation of Diaz, Ruiz and Viruel. | Theorem B.4 and Table 4 | read | high |
| 243.15 | GP25 | Exotic: the paper lists it as 3.F(3^4,2).2, where F(-,-) is the notation of Diaz, Ruiz and Viruel. | Theorem B.4 and Table 4 | read | high |
| 243.16 | GP25 | Exotic: the paper lists it as 3.F(3^4,1).2, where F(-,-) is the notation of Diaz, Ruiz and Viruel. | Theorem B.4 and Table 4 | read | high |
| 243.17 | vB22a | Appears in the classification of systems generated by the normalisers of two essential subgroups in a rank 2 amalgam, as the system of Omega8^+(2). | Main Theorem (iv) | read | high |
| systems that reduce to 243.17 (729.1108, 729.1182, 729.1237) | BMOR21 | Conjectural: probably realised by some finite group, because E = 243.17 (D(4,2)) is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| 243.18 | vB22a | Appears in the classification of systems generated by the normalisers of two essential subgroups in a rank 2 amalgam, as the system of PSU5(2). | Main Theorem (iv) | read | high |
| systems that reduce to 243.18 (729.1102, 729.1187, 729.1236) | BMOR21 | Conjectural: probably realised by some finite group, because E = 243.18 (2A(4,2)) is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| systems that reduce to 243.19 (729.1131, 729.1212) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 243.19. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 243.20 (729.1133, 729.1204, 729.1214) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 243.20. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 243.21 (729.1132, 729.1203, 729.1213) | BMOR21 | Conjectural: probably realised by some finite group, because E = 243.21 (A12) is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| systems that reduce to 243.22 (729.1222, 729.1313) | BMOR21 | Conjectural: probably realised by some finite group, because E = 243.22 (C(4,2)) is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| 243.23 | vB22a | Appears in the classification of systems generated by the normalisers of two essential subgroups in a rank 2 amalgam, as the system of Aut(PSU5(2)). | Main Theorem (iv) | read | high |
| systems that reduce to 243.23 (729.1221, 729.1314) | BMOR21 | Conjectural: probably realised by some finite group, because E = 243.23 (2A(4,2).C2) is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| systems that reduce to 243.24 (729.1225, 729.1316) | BMOR21 | Conjectural: probably realised by some finite group, because E = 243.24 (S14) is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| systems that reduce to 243.25 (729.1224, 729.1317) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 243.25. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| 243.178 | BMOR21 | Conjectural: probably exotic, because O^p(F) is the exotic system 81.2. If a group G realised F, then O^p(G) would realise O^p(F). The application is made here. | Lemma 1.15 (hyperfocal subgroup theorem) | read | high |
| 243.180 | BMOR21 | Conjectural: probably exotic, because O^p(F) is the exotic system 81.6. If a group G realised F, then O^p(G) would realise O^p(F). The application is made here. | Lemma 1.15 (hyperfocal subgroup theorem) | read | high |
| 243.182 | BMOR21 | Conjectural: probably exotic, because O^p(F) is the exotic system 81.16. If a group G realised F, then O^p(G) would realise O^p(F). The application is made here. | Lemma 1.15 (hyperfocal subgroup theorem) | read | high |
| 243.184 | BMOR21 | Conjectural: probably exotic, because O^p(F) is the exotic system 81.17. If a group G realised F, then O^p(G) would realise O^p(F). The application is made here. | Lemma 1.15 (hyperfocal subgroup theorem) | read | high |
| 243.187 | BMOR21 | Conjectural: probably exotic, because O^p(F) is the exotic system 81.21. If a group G realised F, then O^p(G) would realise O^p(F). The application is made here. | Lemma 1.15 (hyperfocal subgroup theorem) | read | high |
| 243.188 | BMOR21 | Conjectural: probably exotic, because O^p(F) is the exotic system 81.22. If a group G realised F, then O^p(G) would realise O^p(F). The application is made here. | Lemma 1.15 (hyperfocal subgroup theorem) | read | high |
| 243.190 | BMOR21 | Conjectural: probably realised by a finite group, because its normal subsystem O^p(F) is the system of 3D4(4) (81.23), and a system is realised if a normal subsystem containing all its components is. The paper states the general theorem; the application is made here. | Theorem A and Lemma 1.15 | read | high |
| products of 243.190 with a realised system (6561.301, 6561.601, 6561.824, 6561.1022) | BMOR21 | Conjectural: probably realised, because both direct factors are; the direct product of the two groups realises the product. | no theorem needed; the status of 243.190 comes from Theorem A | read | high |
| 243.191 | BMOR21 | Conjectural: probably exotic, because O^p(F) is the exotic system 81.26. If a group G realised F, then O^p(G) would realise O^p(F). The application is made here. | Lemma 1.15 (hyperfocal subgroup theorem) | read | high |
| 243.193 | BMOR21 | Conjectural: probably exotic, because O^p(F) is the exotic system 81.25. If a group G realised F, then O^p(G) would realise O^p(F). The application is made here. | Lemma 1.15 (hyperfocal subgroup theorem) | read | high |
| 729.16, 729.149 | KSST24 | The ordinary weight conjecture in its local form holds for the systems of G2(3) and Aut(G2(3)). | Theorems 1.2 and 1.3 | read | high |
| SmallGroup(729,149) (729.16, 729.149) | vB21 | Every core-free system on a Sylow p-subgroup of G2(3) is that of an almost simple group; the only exotic ones in the whole family occur for G2(7). | Main Theorem | read | high |
| 729.28 | Oli22 | Characterises the 3-fusion system of U4(3) by the automiser of an elementary abelian subgroup, which contains A6 on 3^4. | Theorem A(iii) | read | high |
| 729.30 | Oli22 | Characterises the 3-fusion system of U6(2) by the automiser of an elementary abelian subgroup, which contains A6 on 3^4. | Theorem A(iii) | read | high |
| 729.30 | vB22a | Appears in the classification of systems generated by the normalisers of two essential subgroups in a rank 2 amalgam, as the system of PSU6(2). | Main Theorem (iv) | read | high |
| 729.34 | vB22a | Appears in the classification of systems generated by the normalisers of two essential subgroups in a rank 2 amalgam, as the system of PSU6(2).2. | Main Theorem (iv) | read | high |
| 729.36 | vB22a | Appears in the classification of systems generated by the normalisers of two essential subgroups in a rank 2 amalgam, as the system of Aut(McL). | Main Theorem (iii) | read | high |
| 729.39 | Oli22 | Characterises the 3-fusion system of Co2 by the automiser of an elementary abelian subgroup, which contains A6 on 3^4. | Theorem A(iii) | read | high |
| 729.39 | vB22a | Appears in the classification of systems generated by the normalisers of two essential subgroups in a rank 2 amalgam, as the system of Co2. | Main Theorem (iii) | read | high |
| 729.68 | vB22a | Appears in the classification of systems generated by the normalisers of two essential subgroups in a rank 2 amalgam, as the system of Omega10^-(2). | Main Theorem (iv) | read | high |
| 729.69 | vB22a | Appears in the classification of systems generated by the normalisers of two essential subgroups in a rank 2 amalgam, as the system of Sp10(2). | Main Theorem (iv) | read | high |
| 729.99, 729.101, 729.103 | GP25 | Realised by 3.PGL3(q) with v_3(q-1) = 2, a central extension. | Theorem B.4 and Table 4 | read | high |
| 729.100, 729.102, 729.104 | GP25 | Realised by 3.PGL3(q) with v_3(q-1) = 2, a central extension, extended by 2. | Theorem B.4 and Table 4 | read | high |
| 729.571 | Oli22 | Characterises the 3-fusion system of McL by the automiser of an elementary abelian subgroup, which contains A6 on 3^4. | Theorem A(iii) | read | high |
| 729.571 | vB22a | Appears in the classification of systems generated by the normalisers of two essential subgroups in a rank 2 amalgam, as the system of McL. | Main Theorem (iii) | read | high |
| 729.699 | BMOR21 | Conjectural: probably realised by a finite group, because its normal subsystem O^p(F) is the system of 2F4(8) (243.1), and a system is realised if a normal subsystem containing all its components is. The paper states the general theorem; the application is made here. | Theorem A and Lemma 1.15 | read | high |
| 729.700 | BMOR21 | Conjectural: probably exotic, because O^p(F) is the exotic system 243.2. If a group G realised F, then O^p(G) would realise O^p(F). The application is made here. | Lemma 1.15 (hyperfocal subgroup theorem) | read | high |
| 729.701 | BMOR21 | Conjectural: probably exotic, because O^p(F) is the exotic system 243.4. If a group G realised F, then O^p(G) would realise O^p(F). The application is made here. | Lemma 1.15 (hyperfocal subgroup theorem) | read | high |
| 729.702 | BMOR21 | Conjectural: probably exotic, because O^p(F) is the exotic system 243.5. If a group G realised F, then O^p(G) would realise O^p(F). The application is made here. | Lemma 1.15 (hyperfocal subgroup theorem) | read | high |
| 729.703 | BMOR21 | Conjectural: probably exotic, because O^p(F) is the exotic system 243.6. If a group G realised F, then O^p(G) would realise O^p(F). The application is made here. | Lemma 1.15 (hyperfocal subgroup theorem) | read | high |
| 729.705 | BMOR21 | Conjectural: probably exotic, because O^p(F) is the exotic system 243.3. If a group G realised F, then O^p(G) would realise O^p(F). The application is made here. | Lemma 1.15 (hyperfocal subgroup theorem) | read | high |
| 2187.10 | Oli22 | Characterises the 3-fusion system of Suz by the automiser of an elementary abelian subgroup, which contains M11 on 3^5. | Theorem A(ii) | read | high |
| 2187.10 | vB22a | Appears in the classification of systems generated by the normalisers of two essential subgroups in a rank 2 amalgam, as the system of Suz. | Main Theorem (iii) | read | high |
| SmallGroup(2187,2007) (2187.10, 2187.11, 2187.12) | Gau26a | Lists 3 core-free systems (2 simple, 0 exotic) on this group, a Sylow subgroup of Suz and Ly. | Table 1 | read | high |
| 2187.11 | Oli22 | Characterises the 3-fusion system of Ly by the automiser of an elementary abelian subgroup, which contains M11 on 3^5. | Theorem A(ii) | read | high |
| 2187.11 | vB22a | Appears in the classification of systems generated by the normalisers of two essential subgroups in a rank 2 amalgam, as the system of Ly. | Main Theorem (iii) | read | high |
| 2187.12 | vB22a | Appears in the classification of systems generated by the normalisers of two essential subgroups in a rank 2 amalgam, as the system of Aut(Suz). | Main Theorem (iii) | read | high |
| systems that reduce to 2187.13 (6561.140, 6561.167, 6561.171) | BMOR21 | Conjectural: probably realised by some finite group, because E = 2187.13 is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| systems that reduce to 2187.14 (6561.145, 6561.156, 6561.180) | BMOR21 | Conjectural: probably realised by some finite group, because E = 2187.14 is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| systems that reduce to 2187.15 (6561.147, 6561.161, 6561.182) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 2187.15. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 2187.23 (6561.162, 6561.183) | BMOR21 | Conjectural: probably realised by some finite group, because E = 2187.23 is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| systems that reduce to 2187.24 (6561.163, 6561.184) | BMOR21 | Conjectural: probably realised by some finite group, because E = 2187.24 is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| systems that reduce to 2187.25 (6561.166, 6561.189) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 2187.25. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 2187.28 or 2187.37 (6561.438, 6561.465, 6561.469) | BMOR21 | Conjectural: probably realised by some finite group, because E = 2187.28 or 2187.37 is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| systems that reduce to 2187.29 or 2187.38 (6561.443, 6561.454, 6561.478) | BMOR21 | Conjectural: probably realised by some finite group, because E = 2187.29 or 2187.38 is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| systems that reduce to 2187.30 or 2187.39 (6561.445, 6561.459, 6561.480) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 2187.30 or 2187.39. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 2187.40 (6561.461) | BMOR21 | Conjectural: probably realised by some finite group, because E = 2187.40 is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| systems that reduce to 2187.42 (6561.464, 6561.487) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 2187.42. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 2187.43 (6561.255, 6561.256, 6561.261) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 2187.43. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 2187.46 (6561.258, 6561.263) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 2187.46. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 2187.48 or 2187.51 (6561.555, 6561.556, 6561.561) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 2187.48 or 2187.51. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 2187.52 (6561.558, 6561.563) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 2187.52. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 2187.53 (6561.121, 6561.265, 6561.268, 6561.278) | BMOR21 | Conjectural: probably realised by some finite group, because E = 2187.53 is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| systems that reduce to 2187.54 (6561.122, 6561.126, 6561.266, 6561.270, 6561.279) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 2187.54. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 2187.55 (6561.123, 6561.127, 6561.267, 6561.269, 6561.280) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 2187.55. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 2187.62 (6561.271, 6561.281) | BMOR21 | Conjectural: probably realised by some finite group, because E = 2187.62 is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| systems that reduce to 2187.63 (6561.272, 6561.282) | BMOR21 | Conjectural: probably realised by some finite group, because E = 2187.63 is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| systems that reduce to 2187.64 (6561.273, 6561.283) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 2187.64. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 2187.65 (6561.275, 6561.285) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 2187.65. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 2187.69 (6561.568, 6561.578) | BMOR21 | Conjectural: probably realised by some finite group, because E = 2187.69 is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| systems that reduce to 2187.70 (6561.570, 6561.579) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 2187.70. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 2187.71 or 2187.82 (6561.567, 6561.569, 6561.580) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 2187.71 or 2187.82. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 2187.83 (6561.571, 6561.581) | BMOR21 | Conjectural: probably realised by some finite group, because E = 2187.83 is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| 2187.88 | Oli22 | Characterises the 3-fusion system of Co3 by the automiser of an elementary abelian subgroup, which contains M11 on 3^5. | Theorem A(ii) | read | high |
| 2187.88 | vB22a | Appears in the classification of systems generated by the normalisers of two essential subgroups in a rank 2 amalgam, as the system of Co3. | Main Theorem (iii) | read | high |
| SmallGroup(2187,9035) (2187.88) | Gau26a | Lists 1 core-free systems (1 simple, 0 exotic) on this group, a Sylow subgroup of Co3. | Table 1 | read | high |
| 2187.442 | GP25 | Realised by PGL3(q) with v_3(q-1) = 3, for example PGL3(109). | Theorem B.4 and Table 4 | read | high |
| 2187.444 | GP25 | Realised by SL3(q) with v_3(q-1) = 3, for example SL3(109). | Theorem B.4 and Table 4 | read | high |
| 2187.445 | GP25 | Exotic: the paper lists it as 3.F(3^6,2), where F(-,-) is the notation of Diaz, Ruiz and Viruel. | Theorem B.4 and Table 4 | read | high |
| 2187.446 | GP25 | Exotic: the paper lists it as 3.F(3^6,1), where F(-,-) is the notation of Diaz, Ruiz and Viruel. | Theorem B.4 and Table 4 | read | high |
| 2187.447 | GP25 | Realised by SL3(q) with v_3(q-1) = 3, extended by 2. | Theorem B.4 and Table 4 | read | high |
| 2187.449 | GP25 | Exotic: the paper lists it as 3.F(3^6,2).2, where F(-,-) is the notation of Diaz, Ruiz and Viruel. | Theorem B.4 and Table 4 | read | high |
| 2187.450 | GP25 | Exotic: the paper lists it as 3.F(3^6,1).2, where F(-,-) is the notation of Diaz, Ruiz and Viruel. | Theorem B.4 and Table 4 | read | high |
| 2187.452 | GP25 | Realised by an extension PSL3(q^3).3 for suitable q. | Theorem B.4 and Table 4 | read | high |
| 6561.1 | GPSvB25 | This is one of two simple exotic systems first found by Henke and Shpectorov (unpublished) on a Sylow 3-subgroup of PSp4(9). Here the automiser of the elementary abelian subgroup of order 3^6 has O^{3'} = 2.PSL3(4). | Theorem 1.1(2); Propositions 6.3(2)(b) and 7.2 | read | high |
| 6561.1 | Bov26 | Cohomological sharpness holds for the Henke-Shpectorov systems. | Theorem D(4) | read | high |
| 6561.2 | GP25 | Realised by PSL3(q) for v_3(q-1) = 4 (for example q = 163; that value is worked out here, not stated in the paper). | Theorem B.4 and Table 4, group B(8;0,0,0) | read | high |
| 6561.3, 6561.4, 6561.7, 6561.8 | GP25 | Exotic; one of the systems on B(8;0,0,0) found by Diaz, Ruiz and Viruel. | Theorem B.4 and Table 4, group B(8;0,0,0) | read | high |
| 6561.5 | GP25 | Realised by 3D4(q) for v_3(q^2-1) = 3 (for example q = 53; worked out here). | Theorem B.4 and Table 4, group B(8;0,0,0) | read | high |
| 6561.6 | GP25 | Realised by PSL3(q) extended by its graph automorphism, v_3(q-1) = 4. | Theorem B.4 and Table 4, group B(8;0,0,0) | read | high |
| 6561.9, 6561.10, 6561.11, 6561.12 | GP25 | Exotic; systems on B(8;0,1,0) or B(8;0,2,0) found by Diaz, Ruiz and Viruel. | Theorem B.4 and Table 4 | read | high |
| 6561.13 | GP25 | Exotic; the only system on B(8;1,0,0), found by Parker and Semeraro. | Theorem B.4 and Table 4 | read | high |
| 6561.14, 6561.15, 6561.16 | GP25 | Exotic; one of three systems on B(8;1,0,2), found by Parker and Semeraro. | Theorem B.4 and Table 4 | read | high |
| products with a factor that is realised by a theorem (6561.121, 6561.619, 6561.842, 6561.1040) | BMOR21 | Conjectural: probably realised, because both direct factors are. The application is made here. | no theorem needed for the product step | read | high |
| SmallGroup(729,307) (10 entries) | Gau26a | Lists 10 core-free systems (3 simple, 0 exotic) on this group, a Sylow subgroup of HN. | Table 1 | read | high |
| SmallGroup(729,321) (13 entries) | Mon20 | All 13 core-free systems on this group are realised, by groups with socle McL, U4(3), Co2 or U6(2). | Theorem 1.1 | read | high |
| SmallGroup(729,321) (13 entries) | vB21 | Every core-free system on a Sylow p-subgroup of PSU4(3) is that of an almost simple group; the only exotic ones in the whole family occur for G2(7). | Main Theorem | read | high |
| SmallGroup(729,321) (13 entries) | Gau26a | Lists 13 core-free systems (4 simple, 0 exotic) on this group, a Sylow subgroup of McL and Co2. | Table 1 | read | high |
| other products of realised systems (29 entries) | BMOR21 | Conjectural: probably realised, because all direct factors are; the direct product of the groups realises the product. | no theorem needed for the product step | read | high |
| products with a factor that is exotic by a theorem (33 entries) | BMOR21 | Conjectural: probably exotic, because one direct factor is exotic: the centraliser of the other factor, modulo its centre, is that factor. The application is made here. | Lemma 1.6 | read | high |
| products with a factor whose O^p(F) is exotic (32 entries) | HL25 | Conjectural: probably exotic, because one direct factor is exotic. The statement about products is a deduction made here. | Theorem 1 | read | medium |
| systems on 3-groups of maximal class of order 3^8 (15 entries) | Bov26 | Cohomological sharpness holds for every saturated system on a p-group of maximal class. | Theorem D(2) | read | high |
| systems whose centraliser quotient is 3^(1+2) (106 entries) | BMOR21 | Conjectural: probably realised by some finite group, because C_F(Q)/Z(Q), with Q = O_p(F), is a core-free system on the extraspecial group 3^(1+2) of exponent 3, and all of those are realised. The application is made here. | Corollary D, with RV04, Theorem 1.1 (= GP25, Theorem B.1) and AOV12, Lemma 2.3 | read | high |
| systems whose centraliser quotient is SmallGroup(81,8) (18 entries) | GP25 | Conjectural: probably exotic, because a group realising F would give one realising C_F(Q)/Z(Q), with Q = O_p(F), which is a core-free system on SmallGroup(81,8), and all of those are exotic. The application is made here. | Theorem B.4 and Table 4, with BMOR21, Lemma 1.6 and AOV12, Lemma 2.3 | read | high |

### 5-groups

| Target | Paper | Claim | Where | Evidence | Confidence |
|---|---|---|---|---|---|
| SmallGroup(125,3) (125.1, 125.2, 125.3) | Gau26a | Lists 3 core-free systems (2 simple, 0 exotic) on this group, a Sylow subgroup of Co2, Co3, Th, HS, McL and Ru. | Table 1 | read | high |
| 125.3 | CC23 | The system of Th at 5 has a single class of non-trivial elements, and its representation monoid is factorial. | Section 3, case 6 | read | high |
| 125.3 | HLL22 | The only system on 5^{1+2} in which all subgroups of order 5 are conjugate; its punctured group is the subcentric linking locality. | Section 6 | read | high |
| systems that reduce to 625.1 (17 entries) | BMOR21 | Conjectural: probably realised by some finite group, because E = 625.1 (2A(4,4)) is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| systems that reduce to 625.2 (17 entries) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 625.2. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 625.3 (17 entries) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 625.3. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 625.4 (12 entries) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 625.4. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 625.5 (17 entries) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 625.5. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 625.6 (12 entries) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 625.6. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 625.7 (12 entries) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 625.7. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 625.8 (12 entries) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 625.8. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 625.9 (17 entries) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 625.9. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 625.10 (17 entries) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 625.10. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 625.11 (10 entries) | BMOR21 | Conjectural: probably realised by some finite group, because E = 625.11 (2A(4,4).C2) is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| systems that reduce to 625.12 (10 entries) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 625.12. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 625.13 (3125.254, 3125.281, 3125.388, 15625.128, 15625.163, 15625.241) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 625.13. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 625.14 (10 entries) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 625.14. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 625.15 (3125.258, 3125.285, 3125.392, 15625.132, 15625.167, 15625.245) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 625.15. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 625.16 (10 entries) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 625.16. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 625.17 (3125.256, 3125.283, 3125.390, 15625.130, 15625.165, 15625.243) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 625.17. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 625.18 (10 entries) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 625.18. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 625.19 (3125.260, 3125.287, 3125.394, 15625.134, 15625.169, 15625.247) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 625.19. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 625.20 (10 entries) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 625.20. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 625.21 (10 entries) | BMOR21 | Conjectural: probably realised by some finite group, because E = 625.21 (C(2,5)) is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| systems that reduce to 625.22 (3125.297, 3125.368, 3125.399, 15625.200, 15625.261, 15625.276) | BMOR21 | Conjectural: probably realised by some finite group, because E = 625.22 (Co1) is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| systems that reduce to 625.23 (3125.296, 3125.367, 3125.398, 15625.199, 15625.260, 15625.275) | BMOR21 | Conjectural: probably realised by some finite group, because E = 625.23 (2A(4,4).C4) is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| systems that reduce to 625.24 (3125.300, 3125.371, 3125.402, 15625.203, 15625.264, 15625.279) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 625.24. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 625.25 (3125.301, 3125.372, 3125.403, 15625.204, 15625.265, 15625.280) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 625.25. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 625.26 (3125.298, 3125.369, 3125.400, 15625.201, 15625.262, 15625.277) | BMOR21 | Conjectural: probably realised by some finite group, because E = 625.26 (C(2,5).C2) is realised and this lifts to the whole system. The paper gives the general theorems; the application is made here. | Theorems A and C, with AOV12, Proposition 2.18 | read | high |
| 625.27 | PSt15 | The smallest member of the Parker-Stroth family: an exotic system on a Sylow 5-subgroup of PSp4(5), built from GL2(5) acting on 5^{1+2}. It is contained in, but differs from, the system of Co1. | Proposition 3.5 and introduction (case p = 5) | read | high |
| 625.27 | HLL22 | Parker-Stroth systems are of characteristic p-type and so have a punctured group. | Theorem 5.2(d) | read | high |
| 625.27 | Bov26a | Proves the sharpness conjecture for Parker-Stroth systems. | Abstract | abstract | medium |
| systems that reduce to 625.27 or 625.28 (12 entries) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 625.27 or 625.28. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 625.29 (3125.306, 3125.377, 3125.408, 15625.209, 15625.270, 15625.285) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 625.29. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| systems that reduce to 625.30 (3125.304, 3125.375, 3125.406, 15625.207, 15625.268, 15625.283) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 625.30. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| 3125.66 | BMOR21 | Conjectural: probably realised by a finite group, because its normal subsystem O^p(F) is the system of PSU5(4) (625.1), and a system is realised if a normal subsystem containing all its components is. The paper states the general theorem; the application is made here. | Theorem A and Lemma 1.15 | read | high |
| 3125.67 | BMOR21 | Conjectural: probably exotic, because O^p(F) is the exotic system 625.3. If a group G realised F, then O^p(G) would realise O^p(F). The application is made here. | Lemma 1.15 (hyperfocal subgroup theorem) | read | high |
| 15625.1 | KSST24 | The ordinary weight conjecture in its local form holds for this system, that of HN. | Theorems 1.2 and 1.3; Table 1 | read | high |
| 15625.1 | vB22a | Appears in the classification of systems generated by the normalisers of two essential subgroups in a rank 2 amalgam, as the system of HN. | Main Theorem (vi) | read | high |
| 15625.1, 15625.2, 15625.3, 15625.4, 15625.5 | GM22 | The sharpness conjecture holds for this system, in a stronger form for all Mackey functors. | Theorem A | read | high |
| SmallGroup(15625,643) (15625.1, 15625.2, 15625.3, 15625.4, 15625.5) | GP25 | All systems on this maximal class group in which a subgroup is properly fused are listed: G2(5), Ly, HN, Aut(HN), B and constrained ones. | Theorem B(i)(a) | read | high |
| SmallGroup(15625,643) (15625.1, 15625.2, 15625.3, 15625.4, 15625.5) | vB21 | Every core-free system on a Sylow p-subgroup of G2(5) is that of an almost simple group; the only exotic ones in the whole family occur for G2(7). | Main Theorem | read | high |
| SmallGroup(15625,643) (15625.1, 15625.2, 15625.3, 15625.4, 15625.5) | Gau26a | Lists 5 core-free systems (4 simple, 0 exotic) on this group, a Sylow subgroup of HN, Ly and B. | Table 1 | read | high |
| 15625.2 | KSST24 | The ordinary weight conjecture in its local form holds for this system, that of G2(5). | Theorems 1.2 and 1.3; Table 1 | read | high |
| 15625.3 | KSST24 | The ordinary weight conjecture in its local form holds for this system, that of the Baby Monster. | Theorems 1.2 and 1.3; Table 1 | read | high |
| 15625.3 | vB22a | Appears in the classification of systems generated by the normalisers of two essential subgroups in a rank 2 amalgam, as the system of B. | Main Theorem (vi) | read | high |
| 15625.4 | KSST24 | The ordinary weight conjecture in its local form holds for this system, that of Aut(HN). | Theorems 1.2 and 1.3; Table 1 | read | high |
| 15625.4 | vB22a | Appears in the classification of systems generated by the normalisers of two essential subgroups in a rank 2 amalgam, as the system of Aut(HN). | Main Theorem (vi) | read | high |
| 15625.5 | KSST24 | The ordinary weight conjecture in its local form holds for this system, that of Ly. | Theorems 1.2 and 1.3; Table 1 | read | high |
| 15625.5 | vB22a | Appears in the classification of systems generated by the normalisers of two essential subgroups in a rank 2 amalgam, as the system of Ly. | Main Theorem (vi) | read | high |
| SmallGroup(15625,616) (15625.60, 15625.301, 15625.302, 15625.303, 15625.304) | Mon20 | All five core-free systems on this group are realised by almost simple groups with socle U4(5). | Theorems 1.1 and 1.2 | read | high |
| SmallGroup(15625,616) (15625.60, 15625.301, 15625.302, 15625.303, 15625.304) | vB21 | Every core-free system on a Sylow p-subgroup of PSU4(5) is that of an almost simple group; the only exotic ones in the whole family occur for G2(7). | Main Theorem | read | high |
| SmallGroup(625,7) (30 entries) | Gau26a | Lists 30 core-free systems (13 simple, 24 exotic) on this group, a Sylow subgroup of Co1. | Table 1 | read | high |

### 7-groups

| Target | Paper | Claim | Where | Evidence | Confidence |
|---|---|---|---|---|---|
| 343.8 | KLLS25 | Verifies local forms of several counting conjectures; a block with this fusion would have 33 ordinary characters. | Introduction and Section 5 | read | high |
| 343.8, 343.10, 343.13 | KS08 | This exotic system is not the fusion system of any 7-block of a finite group. | Theorem 6.4 (as cited by LXZ17) | cited | high |
| 343.8, 343.10, 343.13 | CCM18 | Computes the representation ring and the K-theory of the classifying space; the answer is the same for all three Ruiz-Viruel systems. | Example 6.3 | read | high |
| 343.8, 343.10, 343.13 | HLL22 | Is of characteristic 7-type, so it has a punctured group; the one extending the centric linking system is unique. | Theorem 5.2(a), Section 5.1 and Theorem 6.4 | read | high |
| 343.8, 343.10, 343.13 | Yag07 | Computes the cohomology and the stable splitting of the classifying space. | Introduction and Sections 7-9 | read | high |
| 343.8, 343.10, 343.13 | CC23 | The monoid of fusion-invariant representations is factorial. | Section 3, cases 14 and 16, and Theorem 3.2 | read | high |
| 343.10 | KLLS25 | Verifies local forms of several counting conjectures; a block with this fusion would have 41 ordinary characters. | Introduction and Section 5 | read | high |
| 343.10 | Bov22 | Used as a worked example for Green correspondence on centric Mackey functors: the system on 7^{1+2} whose rank-2 essentials form orbits of lengths 6 and 2. | Example 4.38 | read | high |
| 343.13 | KLLS25 | Verifies local forms of several counting conjectures for this system. | Introduction and Section 5 | read | high |
| 343.13 | KKNS14 | A block whose fusion system fuses all non-trivial elements has an abelian defect group, or one of order p^3 with p = 3 or 5. So this system is not the fusion system of a block. | Theorem 1.2 | read | high |
| systems that reduce to 2401.1 (16807.14, 16807.15, 16807.20, 16807.23) | BMOR21 | Conjectural: probably exotic, because a group realising one of these systems would also realise E, which is the exotic system 2401.1. The paper gives the general theorems; the application is made here. | Lemmas 1.6 and 1.15 | read | high |
| 16807.1 | Ser24 | Shows that Grazian's exotic system, on a subgroup of index 7 in a Sylow 7-subgroup of G2(7), is not the fusion system of a 7-block. | Theorem 1.2 and Section 2 | read | high |
| 117649.159, 117649.160, 117649.161, 117649.162, 117649.163, 117649.164 | LXZ17 | The product of a system on 7^{1+2} with a system on an abelian group comes from a block only if the first factor does; since RV1 does not, neither does this product. | Theorem 3.4 (with KS08 for the first factor) | read | high |
| SmallGroup(343,3) (13 entries) | Yag07 | Studies the cohomology and stable splittings of classifying spaces of all systems of finite groups on 7^{1+2}. | Sections 7-9 | read | high |
| SmallGroup(343,3) (13 entries) | Gau26a | Lists 13 core-free systems (6 simple, 3 exotic) on this group, a Sylow subgroup of He, O'N and Fi24'. | Table 1 | read | high |

### General

| Target | Paper | Claim | Where | Evidence | Confidence |
|---|---|---|---|---|---|
| all exotic systems on finite p-groups | BLO24 | An exotic system on a finite p-group stays exotic when realisation by suitable locally finite groups, or by unions of finite fusion systems, is allowed. | Theorem A (Theorem 2.3) | read | high |
| all systems | LS07 | Every fusion system on a finite p-group is realised by an infinite discrete group built as an iterated HNN extension. | Introduction | read | high |
| all systems | Rob07 | Gives infinite groups, built as amalgams, that realise saturated fusion systems. | as cited by GY19 and Sam23 | cited | medium |
| core-free exotic systems on a Sylow p-subgroup of PSp4(p), p = 5 or 7 (30 entries) | Ser24 | For p at least 5 and S of sectional rank 3, a core-free exotic system is never the fusion system of a block. | Theorem 1.2 | read | high |
| core-free systems on a Sylow p-subgroup of PSp4(p^n), p = 3, 5, 7 and PSp4(9) (50 entries) | vB23r | Among Sylow p-subgroups of rank 2 groups of Lie type, exotic systems occur only on 7^{1+2}, on those of G2(7), and on those of PSp4(p^n) for p odd. | Main Theorem | read | high |
| products with an exotic factor (365 entries) | HL25 | Realisability can be read off from the components of a system. It follows that a direct product with an exotic factor is itself exotic. | Theorem 1 | read | medium |

## 5. Papers

### With links

- **AC10**. Michael Aschbacher, Andrew Chermak. *A group-theoretic approach to a family of 2-local finite groups constructed by Levi and Oliver*. Annals of Mathematics 171, 881-978 (2010). [doi:10.4007/annals.2010.171.881](https://doi.org/10.4007/annals.2010.171.881)
- **AOV12**. Kasper K. S. Andersen, Bob Oliver, Joana Ventura. *Reduced, tame and exotic fusion systems*. Proceedings of the London Mathematical Society 105, 87-152 (2012). [doi:10.1112/plms/pdr065](https://doi.org/10.1112/plms/pdr065) [arXiv:1009.0622](https://arxiv.org/abs/1009.0622)
- **AOV17**. Kasper K. S. Andersen, Bob Oliver, Joana Ventura. *Reduced fusion systems over 2-groups of small order*. Journal of Algebra 489, 310-372 (2017). [doi:10.1016/j.jalgebra.2017.06.016](https://doi.org/10.1016/j.jalgebra.2017.06.016) [arXiv:1606.05059](https://arxiv.org/abs/1606.05059)
- **Ben98**. D. J. Benson. *Cohomology of Sporadic Groups, Finite Loop Spaces, and the Dickson Invariants*. Geometry and Cohomology in Group Theory, 10-23 (1998). [doi:10.1017/cbo9780511666131.003](https://doi.org/10.1017/cbo9780511666131.003)
- **BGLvB26**. David Burrell, Pete Gautam, Justin Lynd, Martin van Beek. *Fusion systems on groups of order 2^10*. Preprint (2026). [arXiv:2612.12978](https://arxiv.org/abs/2612.12978)
- **BLO24**. Carles Broto, Ran Levi, Bob Oliver. *Realizability of fusion systems by discrete groups*. Transactions of the American Mathematical Society 379, 5261-5317 (2026). [doi:10.1090/tran/9671](https://doi.org/10.1090/tran/9671) [arXiv:2409.09703](https://arxiv.org/abs/2409.09703)
- **BMOR21**. Carles Broto, Jesper Møller, Bob Oliver, Albert Ruiz. *Realizability and tameness of fusion systems*. Proceedings of the London Mathematical Society 127, 1816-1864 (2023). [doi:10.1112/plms.12571](https://doi.org/10.1112/plms.12571) [arXiv:2102.08278](https://arxiv.org/abs/2102.08278)
- **Bov22**. Marco Praderio Bova. *Green correspondence on centric Mackey functor over fusion systems*. Journal of Algebra 638, 279-357 (2024). [doi:10.1016/j.jalgebra.2023.09.041](https://doi.org/10.1016/j.jalgebra.2023.09.041) [arXiv:2208.07125](https://arxiv.org/abs/2208.07125)
- **Bov26**. Marco Praderio Bova. *An inductive approach to the Diaz-Park sharpness conjecture*. Preprint (2026). [arXiv:2604.21161](https://arxiv.org/abs/2604.21161)
- **Bov26a**. Marco Praderio Bova. *Computing higher limits over the fusion orbit category via amalgams*. Preprint (2026). [arXiv:2601.14983](https://arxiv.org/abs/2601.14983)
- **CC23**. José Cantarero, Germán Combariza. *Uniqueness of factorization for fusion-invariant representations*. Communications in Algebra 51, 5187-5208 (2023). [doi:10.1080/00927872.2023.2226726](https://doi.org/10.1080/00927872.2023.2226726) [arXiv:2303.10341](https://arxiv.org/abs/2303.10341)
- **CCM18**. Noe Barcenas, Jose Cantarero. *A completion theorem for fusion systems*. Israel Journal of Mathematics 236, 501-531 (2020). [doi:10.1007/s11856-020-1981-4](https://doi.org/10.1007/s11856-020-1981-4) [arXiv:1807.04832](https://arxiv.org/abs/1807.04832)
- **CFS16**. Guille Carrión, Natàlia Castellana, Alberto Gavira-Romero. *Cellular approximations of fusion systems*. Trends in Mathematics, 75-80 (2016). [doi:10.1007/978-3-319-45441-2_13](https://doi.org/10.1007/978-3-319-45441-2_13) [arXiv:1603.05050](https://arxiv.org/abs/1603.05050)
- **CG10**. David A. Craven, Adam Glesser. *Fusion systems on small p-groups*. Transactions of the American Mathematical Society 364, 5945-5967 (2012). [doi:10.1090/s0002-9947-2012-05580-2](https://doi.org/10.1090/s0002-9947-2012-05580-2) [arXiv:1007.1639](https://arxiv.org/abs/1007.1639)
- **COS08**. Andrew Chermak, Bob Oliver, Sergey Shpectorov. *The linking systems of the Solomon 2-local finite groups are simply connected*. Proceedings of the London Mathematical Society 97, 209-238 (2008). [doi:10.1112/plms/pdn011](https://doi.org/10.1112/plms/pdn011)
- **Cra11**. David A. Craven. *The Theory of Fusion Systems*. Cambridge University Press (2011). [doi:10.1017/cbo9780511794506](https://doi.org/10.1017/cbo9780511794506) Book. Not opened; Theorem 9.34 is quoted from papers that cite it.
- **Gau26a**. Pete Gautam. *Fusion Systems on Sylow 3-subgroups of Fischer and Monster sporadic groups -- II*. Preprint (2026). [arXiv:2607.24674](https://arxiv.org/abs/2607.24674)
- **GM22**. Valentina Grazian, Ettore Marmo. *Sharpness of saturated fusion systems on a Sylow p-subgroup of  G_2(p)*. Homology, Homotopy and Applications 25, 329-342 (2023). [doi:10.4310/hha.2023.v25.n2.a14](https://doi.org/10.4310/hha.2023.v25.n2.a14) [arXiv:2209.07388](https://arxiv.org/abs/2209.07388)
- **GP25**. Valentina Grazian, Christopher Parker. *Saturated fusion systems on p-groups of maximal class*. Memoirs of the American Mathematical Society 307 (2025). [doi:10.1090/memo/1549](https://doi.org/10.1090/memo/1549) [arXiv:2011.05011](https://arxiv.org/abs/2011.05011)
- **GPSvB25**. Valentina Grazian, Chris Parker, Jason Semeraro, Martin van Beek. *Fusion systems related to polynomial representations of SL_2(q)*. Journal of the London Mathematical Society 113, e70481 (2026). [doi:10.1112/jlms.70481](https://doi.org/10.1112/jlms.70481) [arXiv:2502.20873](https://arxiv.org/abs/2502.20873)
- **Grb06**. Jelena Grbic. *The cohomology of exotic 2-local finite groups*. Manuscripta Mathematica 120, 307-318 (2006). [doi:10.1007/s00229-006-0014-x](https://doi.org/10.1007/s00229-006-0014-x) [arXiv:math/0601356](https://arxiv.org/abs/math/0601356)
- **GY19**. Muhammed Said Gündoğan, Ergun Yalcin. *Cohomology of infinite groups realizing fusion systems*. Journal of Homotopy and Related Structures 14, 1103-1130 (2019). [doi:10.1007/s40062-019-00240-5](https://doi.org/10.1007/s40062-019-00240-5) [arXiv:1901.00487](https://arxiv.org/abs/1901.00487)
- **HL17**. Ellen Henke, Justin Lynd. *Extensions of the Benson-Solomon fusion systems*. Geometric and Topological Aspects of the Representation Theory of Finite Groups (Springer Proceedings in Mathematics & Statistics), 251-268 (2018). [doi:10.1007/978-3-319-94033-5_10](https://doi.org/10.1007/978-3-319-94033-5_10) [arXiv:1701.06949](https://arxiv.org/abs/1701.06949)
- **HL18**. Ellen Henke, Justin Lynd. *Fusion systems with Benson-Solomon components*. Duke Mathematical Journal 171, 673-737 (2022). [doi:10.1215/00127094-2021-0031](https://doi.org/10.1215/00127094-2021-0031) [arXiv:1806.01938](https://arxiv.org/abs/1806.01938)
- **HL25**. Ellen Henke, Justin Lynd. *Components and realizability of fusion systems*. Bulletin of the London Mathematical Society 58, e70318 (2026). [doi:10.1112/blms.70318](https://doi.org/10.1112/blms.70318) [arXiv:2504.19826](https://arxiv.org/abs/2504.19826)
- **HLL22**. Ellen Henke, Assaf Libman, Justin Lynd. *Punctured groups for exotic fusion systems*. Transactions of the London Mathematical Society 10, 21-99 (2023). [doi:10.1112/tlm3.12054](https://doi.org/10.1112/tlm3.12054) [arXiv:2201.07160](https://arxiv.org/abs/2201.07160)
- **Jab22**. Afaf Jaber. *Block fusion systems over maximal nilpotency class 3-groups*. Preprint (2022). [arXiv:2207.06454](https://arxiv.org/abs/2207.06454)
- **Kes06**. Radha Kessar. *The Solomon system FSol(3) does not occur as fusion system of a 2-block*. Journal of Algebra 296, 409-425 (2006). [doi:10.1016/j.jalgebra.2005.09.026](https://doi.org/10.1016/j.jalgebra.2005.09.026)
- **KKNS14**. Lázló Héthelyi, Radha Kessar, Burkhard Külshammer, Benjamin Sambale. *Blocks with transitive fusion systems*. Journal of Algebra 424, 190-207 (2015). [doi:10.1016/j.jalgebra.2014.10.042](https://doi.org/10.1016/j.jalgebra.2014.10.042) [arXiv:1410.5705](https://arxiv.org/abs/1410.5705)
- **KLLS25**. Radha Kessar, Markus Linckelmann, Justin Lynd, Jason Semeraro. *Weight conjectures for fusion systems on an extraspecial group*. Journal of the Australian Mathematical Society 120, 373-393 (2026). [doi:10.1017/s1446788725101390](https://doi.org/10.1017/s1446788725101390) [arXiv:2505.04840](https://arxiv.org/abs/2505.04840)
- **KS08**. Radha Kessar, Radu Stancu. *A reduction theorem for fusion systems of blocks*. Journal of Algebra 319, 806-823 (2008). [doi:10.1016/j.jalgebra.2006.05.039](https://doi.org/10.1016/j.jalgebra.2006.05.039)
- **KSST24**. Radha Kessar, Jason Semeraro, Patrick Serwene, İpek Tuvay. *Weight conjectures for Parker--Semeraro fusion systems*. Journal of Pure and Applied Algebra 229, 108140 (2025). [doi:10.1016/j.jpaa.2025.108140](https://doi.org/10.1016/j.jpaa.2025.108140) [arXiv:2407.07211](https://arxiv.org/abs/2407.07211)
- **LawS25**. Thomas Lawrence, Jason Semeraro. *On character tables for fusion systems*. Preprint (2025). [arXiv:2510.09277](https://arxiv.org/abs/2510.09277)
- **LO02**. Ran Levi, Bob Oliver. *Construction of 2-local finite groups of a type studied by Solomon and Benson*. Geometry & Topology 6, 917-990 (2002). [doi:10.2140/gt.2002.6.917](https://doi.org/10.2140/gt.2002.6.917) [arXiv:math/0301084](https://arxiv.org/abs/math/0301084)
- **LO05**. Ran Levi, Bob Oliver. *Correction to: Construction of 2–local finite groups of a type studied by Solomon and Benson*. Geometry & Topology 9, 2395-2415 (2005). [doi:10.2140/gt.2005.9.2395](https://doi.org/10.2140/gt.2005.9.2395)
- **LO23c**. Bob Oliver. *Construction of 2-local finite groups of a type studied by Solomon and Benson: Correction*. Preprint (2023). [arXiv:2303.12844](https://arxiv.org/abs/2303.12844)
- **LR16**. Justin Lynd, Julianne Rainbolt. *Fusion systems with some sporadic J-components*. Journal of Algebra 489, 165-178 (2017). [doi:10.1016/j.jalgebra.2017.06.022](https://doi.org/10.1016/j.jalgebra.2017.06.022) [arXiv:1605.04615](https://arxiv.org/abs/1605.04615)
- **LS07**. Ian J Leary, Radu Stancu. *Realising fusion systems*. Algebra & Number Theory 1, 17-34 (2007). [doi:10.2140/ant.2007.1.17](https://doi.org/10.2140/ant.2007.1.17) [arXiv:math/0701892](https://arxiv.org/abs/math/0701892)
- **LSe23**. Justin Lynd, Jason Semeraro. *Weights in a Benson-Solomon block*. Forum of Mathematics, Sigma 11, e60 (2023). [doi:10.1017/fms.2023.53](https://doi.org/10.1017/fms.2023.53) [arXiv:1712.02826](https://arxiv.org/abs/1712.02826)
- **LXZ17**. Heguo Liu, Xingzhong Xu, Jiping Zhang. *Fusion systems of blocks with nontrivial strongly closed subgroups*. Preprint (2017). [arXiv:1701.01817](https://arxiv.org/abs/1701.01817)
- **Mon20**. Raul Moragues Moncho. *Fusion systems on a Sylow p-subgroup of SU_4(p)*. Journal of Algebra 589, 188-214 (2022). [doi:10.1016/j.jalgebra.2021.09.019](https://doi.org/10.1016/j.jalgebra.2021.09.019) [arXiv:2003.04842](https://arxiv.org/abs/2003.04842)
- **Oli16**. Bob Oliver. *Reduced fusion systems over 2-groups of sectional rank at most 4*. Memoirs of the American Mathematical Society 239 (2015). [doi:10.1090/memo/1131](https://doi.org/10.1090/memo/1131)
- **Oli16s**. Bob Oliver. *Automorphisms of fusion systems of sporadic simple groups*. Memoirs of the American Mathematical Society 262, no. 1267 (2019). [doi:10.1090/memo/1267](https://doi.org/10.1090/memo/1267) [arXiv:1604.05681](https://arxiv.org/abs/1604.05681) Second part of a Memoir shared with a paper by Broto, Moller and Oliver.
- **Oli22**. Bob Oliver. *Fusion systems realizing certain Todd modules*. Journal of Group Theory (2022). [doi:10.1515/jgth-2022-0074](https://doi.org/10.1515/jgth-2022-0074) [arXiv:2204.07750](https://arxiv.org/abs/2204.07750) Crossref gives only the online-first record (2022), without volume or pages.
- **OV09**. Bob Oliver, Joana Ventura. *Saturated fusion systems over 2-groups*. Transactions of the American Mathematical Society 361, 6661-6728 (2009). [doi:10.1090/s0002-9947-09-04881-8](https://doi.org/10.1090/s0002-9947-09-04881-8)
- **PSt15**. Christopher Parker, Gernot Stroth. *A Family of fusion systems related to the groups Sp_4(p^a) and G_2(p^a)*. Archiv der Mathematik 104, 311-323 (2015). [doi:10.1007/s00013-015-0751-8](https://doi.org/10.1007/s00013-015-0751-8) [arXiv:1409.5102](https://arxiv.org/abs/1409.5102)
- **Rob07**. Geoffrey R. Robinson. *Amalgams, blocks, weights, fusion systems and finite simple groups*. Journal of Algebra 314, 912-923 (2007). [doi:10.1016/j.jalgebra.2007.05.010](https://doi.org/10.1016/j.jalgebra.2007.05.010)
- **Sam10**. Benjamin Sambale. *Fusion systems on metacyclic 2-groups*. Osaka Journal of Mathematics 49, 325-329 (2012). [arXiv:0908.0783](https://arxiv.org/abs/0908.0783) No DOI found on Crossref; journal details from the Project Euclid record.
- **Sam12**. Benjamin Sambale. *Fusion systems on bicyclic 2-groups*. Proceedings of the Edinburgh Mathematical Society 59, 989-1018 (2016). [doi:10.1017/s0013091515000334](https://doi.org/10.1017/s0013091515000334) [arXiv:1206.2962](https://arxiv.org/abs/1206.2962)
- **Sam23**. Benjamin Sambale. *Fusion systems in representation theory*. Preprint (2023). [arXiv:2302.09016](https://arxiv.org/abs/2302.09016)
- **Sem19**. Jason Semeraro. *A 2-compact group as a spets*. Experimental Mathematics 32, 140-155 (2023). [doi:10.1080/10586458.2021.1926004](https://doi.org/10.1080/10586458.2021.1926004) [arXiv:1906.00898](https://arxiv.org/abs/1906.00898)
- **Ser23**. Patrick Serwene. *Proving a conjecture for fusion systems on a class of groups*. Journal of Algebra 638, 617-624 (2024). [doi:10.1016/j.jalgebra.2023.09.043](https://doi.org/10.1016/j.jalgebra.2023.09.043) [arXiv:2302.05203](https://arxiv.org/abs/2302.05203)
- **Ser24**. Patrick Serwene. *Exotic Fusion System on a Subgroup of the Monster*. Journal of Pure and Applied Algebra 229, 107792 (2025). [doi:10.1016/j.jpaa.2024.107792](https://doi.org/10.1016/j.jpaa.2024.107792) [arXiv:2403.14265](https://arxiv.org/abs/2403.14265)
- **Sol74**. Ronald Solomon. *Finite groups with Sylow 2-subgroups of type .3*. Journal of Algebra 28, 182-198 (1974). [doi:10.1016/0021-8693(74)90031-3](https://doi.org/10.1016/0021-8693(74)90031-3)
- **vB21**. Martin van Beek. *Fusion Systems on a Sylow p-subgroup of G_2(p^n) or PSU_4(p^n)*. Journal of Algebra 614, 20-70 (2023). [doi:10.1016/j.jalgebra.2022.09.011](https://doi.org/10.1016/j.jalgebra.2022.09.011) [arXiv:2108.11691](https://arxiv.org/abs/2108.11691)
- **vB22a**. Martin van Beek. *Rank 2 Amalgams and Fusion Systems*. Lecture Notes in Mathematics (2024). [doi:10.1007/978-3-031-54461-3](https://doi.org/10.1007/978-3-031-54461-3) [arXiv:2210.01013](https://arxiv.org/abs/2210.01013)
- **vB23r**. Martin van Beek. *Saturated Fusion Systems on Sylow p-subgroups of Rank 2 Simple Groups of Lie Type*. Forum of Mathematics, Sigma 12, e102 (2024). [doi:10.1017/fms.2024.94](https://doi.org/10.1017/fms.2024.94) [arXiv:2302.02222](https://arxiv.org/abs/2302.02222) Published as "Fusion Systems and Rank 2 Simple Groups of Lie Type"; same author and abstract as the arXiv version. Theorem numbers are those of the arXiv version.
- **vB24**. Martin van Beek. *Fusion Systems and Simple Groups With Class Two Sylow p-subgroups*. Preprint (2024). [arXiv:2409.18870](https://arxiv.org/abs/2409.18870)
- **vB25**. Martin van Beek. *Exotic Fusion Systems Related to Sporadic Simple Groups (Version With Code)*. Mathematical Proceedings of the Cambridge Philosophical Society 178, 331-384 (2025). [doi:10.1017/s030500412500009x](https://doi.org/10.1017/s030500412500009x) [arXiv:2201.01790](https://arxiv.org/abs/2201.01790)
- **Yag07**. Nobuaki Yagita. *Stable splitting and cohomology of p-local finite groups over the extraspecial p-group of order p^3 and exponent p*. Geometry and Topology Monographs, 399-434 (2007). [doi:10.2140/gtm.2007.11.399](https://doi.org/10.2140/gtm.2007.11.399) [arXiv:0903.5006](https://arxiv.org/abs/0903.5006)

### General references, no link made

- **AKO11**. Michael Aschbacher, Radha Kessar, Bob Oliver. *Fusion Systems in Algebra and Topology*. Cambridge University Press (2011). [doi:10.1017/cbo9781139003841](https://doi.org/10.1017/cbo9781139003841) Book. Not opened; general reference for definitions and theory.
- **AO16**. Michael Aschbacher, Bob Oliver. *Fusion systems*. Bulletin of the American Mathematical Society 53, 555-615 (2016). [doi:10.1090/bull/1538](https://doi.org/10.1090/bull/1538) Survey article. Not opened.
- **BLO25**. Carles Broto, Ran Levi, Bob Oliver. *Realizability of fusion systems by discrete groups: II*. Journal of Algebra 715, 655-708 (2027). [doi:10.1016/j.jalgebra.2026.11.005](https://doi.org/10.1016/j.jalgebra.2026.11.005) [arXiv:2505.16375](https://arxiv.org/abs/2505.16375) Continues BLO24. General theorem, no particular system.
- **Bov24**. Marco Praderio Bova. *Higher limits over the fusion orbit category via centralizers of amalgams*. Preprint (2024). [arXiv:2411.01352](https://arxiv.org/abs/2411.01352) Sharpness for Benson-Solomon systems. The statement is for a range of q that was not checked to include q = 3, so no link was made.
- **Gau26b**. Pete Gautam. *Fusion Systems on Sylow 3-subgroups of Fischer and Monster sporadic groups -- I*. Journal of Algebra 710, 810-859 (2027). [doi:10.1016/j.jalgebra.2026.08.025](https://doi.org/10.1016/j.jalgebra.2026.08.025) [arXiv:2604.24676](https://arxiv.org/abs/2604.24676) Core-free systems on Sylow 3-subgroups of Fi22, Fi23 and B. These orders (3^9 and 3^13) are above the catalogue.
- **Jac12**. Martin Wedel Jacobsen. *Block fusion systems of the alternating groups*. Preprint (2012). [arXiv:1204.2702](https://arxiv.org/abs/1204.2702) Block fusion systems of alternating groups. General family.
- **KMS20**. Radha Kessar, Gunter Malle, Jason Semeraro. *Weight conjectures for l-compact groups and spetses*. Annales Scientifiques de l'École Normale Supérieure (2024). [doi:10.24033/asens.2583](https://doi.org/10.24033/asens.2583) [arXiv:2008.07213](https://arxiv.org/abs/2008.07213) Weight conjectures for l-compact groups and spetses. No particular system.
- **Law24**. Thomas Lawrence. *Representation Rings of Fusion Systems and Brauer Characters*. Preprint (2024). [arXiv:2409.03007](https://arxiv.org/abs/2409.03007) Representation rings and Brauer characters of systems. No particular system.
- **LL26**. Jun Liao, Yikun Liu. *Block-exoticity of reduction simple fusion systems on S(n,p)*. Preprint (2026). [arXiv:2607.10264](https://arxiv.org/abs/2607.10264) Block-exoticity for p at least 13, beyond the primes in the catalogue.
- **Oli13**. Bob Oliver. *Splitting fusion systems over 2-groups*. Proceedings of the Edinburgh Mathematical Society 56, 263-301 (2013). [doi:10.1017/s0013091512000120](https://doi.org/10.1017/s0013091512000120) Not opened. General splitting results for systems over 2-groups.
- **Oli21**. Bob Oliver. *A Krull-Remak-Schmidt theorem for fusion systems*. Fundamenta Mathematicae 259, 287-312 (2022). [doi:10.4064/fm160-5-2022](https://doi.org/10.4064/fm160-5-2022) [arXiv:2103.11158](https://arxiv.org/abs/2103.11158) Unique factorisation of a system into indecomposable factors, under conditions on the centre or the focal subgroup. Useful for the product entries; no particular system.
- **Oli22n**. Bob Oliver. *Nonrealizability of certain representations in fusion systems*. Journal of the Australian Mathematical Society 116, 257-288 (2024). [doi:10.1017/s1446788723000022](https://doi.org/10.1017/s1446788723000022) [arXiv:2209.15375](https://arxiv.org/abs/2209.15375) Shows that certain modules cannot occur in a realisable system. No target in the catalogue found.
- **OR17**. Bob Oliver, Albert Ruiz. *Simplicity of fusion systems of finite simple groups*. Transactions of the American Mathematical Society 374, 7743-7777 (2021). [doi:10.1090/tran/8424](https://doi.org/10.1090/tran/8424) [arXiv:2007.07578](https://arxiv.org/abs/2007.07578) Which fusion systems of finite simple groups are simple. General.
- **See11**. Nora Seeliger. *Group models for fusion systems*. Topology and its Applications 159, 2845-2853 (2012). [doi:10.1016/j.topol.2012.05.002](https://doi.org/10.1016/j.topol.2012.05.002) [arXiv:1104.2290](https://arxiv.org/abs/1104.2290) Infinite group models for fusion systems. General.
- **Ser19**. Patrick Serwene. *Block-Exoticity of a Family of Exotic Fusion Systems*. Journal of Group Theory 23, 415-433 (2020). [doi:10.1515/jgth-2019-0035](https://doi.org/10.1515/jgth-2019-0035) [arXiv:1902.05091](https://arxiv.org/abs/1902.05091) Block-exoticity of systems on a Sylow 7-subgroup of G2(7). That group is not in the catalogue.
- **Str26**. Gernot Stroth. *The saturated fusion systems on a Sylow 2-subgroup of Omega^+_8 (2)*. Preprint (2026). [arXiv:2604.20315](https://arxiv.org/abs/2604.20315) Systems on a Sylow 2-subgroup of Omega8^+(2), of order 2^12, above the catalogue.
- **ZZ26**. Baoyu Zhang, Shengmin Zhang. *A proof of the sharpness conjectures for all saturated fusion systems*. Preprint (2026). [arXiv:2611.02043](https://arxiv.org/abs/2611.02043) Preprint claiming the sharpness conjectures for all saturated systems. Only the introduction was read; treat as unconfirmed.

## 6. What could not be verified or opened

- **Not opened.** Claims from these papers rest on other papers that cite them: AC10, Ben98, COS08, Cra11, Kes06, KS08, LO05, Oli16, Rob07, Sol74. The books AKO11 and Cra11, the survey AO16 and Oli13 were not opened either.
- **Partly read.** For most papers the introduction, the main theorems and the passages about small groups were read, not every proof. Papers were read as text extracted from PDF, where symbols are sometimes lost.
- **Downloads that failed.** arXiv:2412.01294 and arXiv:2312.11106 returned "not found" and were left out.
- **Unpublished source.** The original work of Henke and Shpectorov does not seem to be published. The identification of 6561.1 rests on GPSvB25.
- **Recent preprints.** BGLvB26, which settles 1024.1 and 1024.2, dates from December 2026 and has no journal version yet. OV09 (Theorem 7.8) supports the same two identifications independently. ZZ26 claims a proof of the sharpness conjectures and was not checked.
- **No journal version found on Crossref** for: BGLvB26, Bov24, Bov26, Bov26a, Gau26a, Jab22, Jac12, Law24, LawS25, LL26, LO23c, LXZ17, Sam23, Str26, vB24, ZZ26. They are recorded as preprints; a published version under another title could have been missed.
- **Oli22** has only an online-first record on Crossref, without volume or pages.
- **Inferences made here.** Some links apply a general theorem to an entry, which the paper itself does not name. The matching note in `literature.json` says so each time. The link of 1024.7 to PSL4(9) is the least certain.
- **Computed evidence.** The F-class counts and the subsystems O^p(F) use the automorphisms stored in the catalogue, so they depend on that data being right.

DOIs were checked against Crossref and arXiv numbers against the arXiv API.
