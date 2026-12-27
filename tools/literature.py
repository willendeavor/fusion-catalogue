# More papers on the systems in the catalogue, and what they say about them. Imported by tools/references.py.
#
# The papers come from a literature search in December 2026. Publication details were checked against Crossref and arXiv.
# The claims that give a system a group or call it exotic were checked again in the papers, and matched by S and the
# orders of the automisers. For the 2-groups, the number of F-classes of elements of each order also agrees with the
# group named. "cited" marks claims that were only seen in other papers.

import corrections
import re

# key: (authors, title, publication, DOI, arXiv number), as in references.py
PAPERS = {
    "AC10": ("M. Aschbacher, A. Chermak", "A group-theoretic approach to a family of 2-local finite groups constructed by Levi and Oliver", "Ann. of Math. 171 (2010), 881–978", "10.4007/annals.2010.171.881", None),
    "AKO11": ("M. Aschbacher, R. Kessar, B. Oliver", "Fusion Systems in Algebra and Topology", "Cambridge Univ. Press (2011)", "10.1017/cbo9781139003841", None),
    "AO16": ("M. Aschbacher, B. Oliver", "Fusion systems", "Bull. Amer. Math. Soc. 53 (2016), 555–615", "10.1090/bull/1538", None),
    "AOV12": ("K. K. S. Andersen, B. Oliver, J. Ventura", "Reduced, tame and exotic fusion systems", "Proc. Lond. Math. Soc. 105 (2012), 87–152", "10.1112/plms/pdr065", "1009.0622"),
    "AOV17": ("K. K. S. Andersen, B. Oliver, J. Ventura", "Reduced fusion systems over 2-groups of small order", "J. Algebra 489 (2017), 310–372", "10.1016/j.jalgebra.2017.06.016", "1606.05059"),
    "BCGLO07": ("C. Broto, N. Castellana, J. Grodal, R. Levi, B. Oliver", "Extensions of p-local finite groups", "Trans. Amer. Math. Soc. 359 (2007), 3791–3858", "10.1090/s0002-9947-07-04225-0", "math/0502359"),
    "Ben98": ("D. J. Benson", "Cohomology of Sporadic Groups, Finite Loop Spaces, and the Dickson Invariants", "Geometry and Cohomology in Group Theory, Cambridge Univ. Press (1998), 10–23", "10.1017/cbo9780511666131.003", None),
    "BGLvB26": ("D. Burrell, P. Gautam, J. Lynd, M. van Beek", "Fusion systems on groups of order 2^10", "Preprint (2026)", None, "2612.12978"),
    "BLO24": ("C. Broto, R. Levi, B. Oliver", "Realizability of fusion systems by discrete groups", "Trans. Amer. Math. Soc. 379 (2026), 5261–5317", "10.1090/tran/9671", "2409.09703"),
    "BLO25": ("C. Broto, R. Levi, B. Oliver", "Realizability of fusion systems by discrete groups: II", "J. Algebra 715 (2027), 655–708", "10.1016/j.jalgebra.2026.11.005", "2505.16375"),
    "BMOR21": ("C. Broto, J. Møller, B. Oliver, A. Ruiz", "Realizability and tameness of fusion systems", "Proc. Lond. Math. Soc. 127 (2023), 1816–1864", "10.1112/plms.12571", "2102.08278"),
    "Bov22": ("M. Praderio Bova", "Green correspondence on centric Mackey functor over fusion systems", "J. Algebra 638 (2024), 279–357", "10.1016/j.jalgebra.2023.09.041", "2208.07125"),
    "Bov24": ("M. Praderio Bova", "Higher limits over the fusion orbit category via centralizers of amalgams", "Preprint (2024)", None, "2411.01352"),
    "Bov26": ("M. Praderio Bova", "An inductive approach to the Diaz-Park sharpness conjecture", "Preprint (2026)", None, "2604.21161"),
    "Bov26a": ("M. Praderio Bova", "Computing higher limits over the fusion orbit category via amalgams", "Preprint (2026)", None, "2601.14983"),
    "CC23": ("J. Cantarero, G. Combariza", "Uniqueness of factorization for fusion-invariant representations", "Comm. Algebra 51 (2023), 5187–5208", "10.1080/00927872.2023.2226726", "2303.10341"),
    "CCM18": ("N. Bárcenas, J. Cantarero", "A completion theorem for fusion systems", "Israel J. Math. 236 (2020), 501–531", "10.1007/s11856-020-1981-4", "1807.04832"),
    "CFS16": ("G. Carrión, N. Castellana, A. Gavira-Romero", "Cellular approximations of fusion systems", "Trends Math. (2016), 75–80", "10.1007/978-3-319-45441-2_13", "1603.05050"),
    "CG10": ("D. A. Craven, A. Glesser", "Fusion systems on small p-groups", "Trans. Amer. Math. Soc. 364 (2012), 5945–5967", "10.1090/s0002-9947-2012-05580-2", "1007.1639"),
    "COS08": ("A. Chermak, B. Oliver, S. Shpectorov", "The linking systems of the Solomon 2-local finite groups are simply connected", "Proc. Lond. Math. Soc. 97 (2008), 209–238", "10.1112/plms/pdn011", None),
    "Cra11": ("D. A. Craven", "The Theory of Fusion Systems", "Cambridge Univ. Press (2011)", "10.1017/cbo9780511794506", None),
    "Cra11n": ("D. A. Craven", "Normal subsystems of fusion systems", "J. Lond. Math. Soc. 84 (2011), 137–158", "10.1112/jlms/jdr004", "1006.2728"),
    "Gau26a": ("P. Gautam", "Fusion systems on Sylow 3-subgroups of Fischer and Monster sporadic groups – II", "Preprint (2026)", None, "2607.24674"),
    "Gau26b": ("P. Gautam", "Fusion systems on Sylow 3-subgroups of Fischer and Monster sporadic groups – I", "J. Algebra 710 (2027), 810–859", "10.1016/j.jalgebra.2026.08.025", "2604.24676"),
    "GM22": ("V. Grazian, E. Marmo", "Sharpness of saturated fusion systems on a Sylow p-subgroup of G2(p)", "Homology Homotopy Appl. 25 (2023), 329–342", "10.4310/hha.2023.v25.n2.a14", "2209.07388"),
    "GP25": ("V. Grazian, C. Parker", "Saturated fusion systems on p-groups of maximal class", "Mem. Amer. Math. Soc. 307 (2025)", "10.1090/memo/1549", "2011.05011"),
    "GPSvB25": ("V. Grazian, C. Parker, J. Semeraro, M. van Beek", "Fusion systems related to polynomial representations of SL2(q)", "J. Lond. Math. Soc. 113 (2026), e70481", "10.1112/jlms.70481", "2502.20873"),
    "Grb06": ("J. Grbić", "The cohomology of exotic 2-local finite groups", "Manuscripta Math. 120 (2006), 307–318", "10.1007/s00229-006-0014-x", "math/0601356"),
    "GY19": ("M. S. Gündoğan, E. Yalçın", "Cohomology of infinite groups realizing fusion systems", "J. Homotopy Relat. Struct. 14 (2019), 1103–1130", "10.1007/s40062-019-00240-5", "1901.00487"),
    "HL17": ("E. Henke, J. Lynd", "Extensions of the Benson-Solomon fusion systems", "Geometric and Topological Aspects of the Representation Theory of Finite Groups, Springer (2018), 251–268", "10.1007/978-3-319-94033-5_10", "1701.06949"),
    "HL18": ("E. Henke, J. Lynd", "Fusion systems with Benson-Solomon components", "Duke Math. J. 171 (2022), 673–737", "10.1215/00127094-2021-0031", "1806.01938"),
    "HL25": ("E. Henke, J. Lynd", "Components and realizability of fusion systems", "Bull. Lond. Math. Soc. 58 (2026), e70318", "10.1112/blms.70318", "2504.19826"),
    "HLL22": ("E. Henke, A. Libman, J. Lynd", "Punctured groups for exotic fusion systems", "Trans. London Math. Soc. 10 (2023), 21–99", "10.1112/tlm3.12054", "2201.07160"),
    "Jab22": ("A. Jaber", "Block fusion systems over maximal nilpotency class 3-groups", "Preprint (2022)", None, "2207.06454"),
    "Jac12": ("M. W. Jacobsen", "Block fusion systems of the alternating groups", "Preprint (2012)", None, "1204.2702"),
    "Kes06": ("R. Kessar", "The Solomon system F_Sol(3) does not occur as fusion system of a 2-block", "J. Algebra 296 (2006), 409–425", "10.1016/j.jalgebra.2005.09.026", None),
    "KKNS14": ("L. Héthelyi, R. Kessar, B. Külshammer, B. Sambale", "Blocks with transitive fusion systems", "J. Algebra 424 (2015), 190–207", "10.1016/j.jalgebra.2014.10.042", "1410.5705"),
    "KLLS25": ("R. Kessar, M. Linckelmann, J. Lynd, J. Semeraro", "Weight conjectures for fusion systems on an extraspecial group", "J. Aust. Math. Soc. 120 (2026), 373–393", "10.1017/s1446788725101390", "2505.04840"),
    "KMS20": ("R. Kessar, G. Malle, J. Semeraro", "Weight conjectures for ℓ-compact groups and spetses", "Ann. Sci. Éc. Norm. Supér. (2024)", "10.24033/asens.2583", "2008.07213"),
    "KS08": ("R. Kessar, R. Stancu", "A reduction theorem for fusion systems of blocks", "J. Algebra 319 (2008), 806–823", "10.1016/j.jalgebra.2006.05.039", None),
    "KSST24": ("R. Kessar, J. Semeraro, P. Serwene, I. Tuvay", "Weight conjectures for Parker–Semeraro fusion systems", "J. Pure Appl. Algebra 229 (2025), 108140", "10.1016/j.jpaa.2025.108140", "2407.07211"),
    "Law24": ("T. Lawrence", "Representation Rings of Fusion Systems and Brauer Characters", "Preprint (2024)", None, "2409.03007"),
    "LawS25": ("T. Lawrence, J. Semeraro", "On character tables for fusion systems", "Preprint (2025)", None, "2510.09277"),
    "LL26": ("J. Liao, Y. Liu", "Block-exoticity of reduction simple fusion systems on S(n, p)", "Preprint (2026)", None, "2607.10264"),
    "LO02": ("R. Levi, B. Oliver", "Construction of 2-local finite groups of a type studied by Solomon and Benson", "Geom. Topol. 6 (2002), 917–990", "10.2140/gt.2002.6.917", "math/0301084"),
    "LO05": ("R. Levi, B. Oliver", "Correction to: Construction of 2–local finite groups of a type studied by Solomon and Benson", "Geom. Topol. 9 (2005), 2395–2415", "10.2140/gt.2005.9.2395", None),
    "LO23c": ("B. Oliver", "Construction of 2-local finite groups of a type studied by Solomon and Benson: correction", "Preprint (2023)", None, "2303.12844"),
    "LR16": ("J. Lynd, J. Rainbolt", "Fusion systems with some sporadic J-components", "J. Algebra 489 (2017), 165–178", "10.1016/j.jalgebra.2017.06.022", "1605.04615"),
    "LS07": ("I. J. Leary, R. Stancu", "Realising fusion systems", "Algebra Number Theory 1 (2007), 17–34", "10.2140/ant.2007.1.17", "math/0701892"),
    "LSe23": ("J. Lynd, J. Semeraro", "Weights in a Benson-Solomon block", "Forum Math. Sigma 11 (2023), e60", "10.1017/fms.2023.53", "1712.02826"),
    "LXZ17": ("H. Liu, X. Xu, J. Zhang", "Fusion systems of blocks with nontrivial strongly closed subgroups", "Preprint (2017)", None, "1701.01817"),
    "Mon20": ("R. Moragues Moncho", "Fusion systems on a Sylow p-subgroup of SU4(p)", "J. Algebra 589 (2022), 188–214", "10.1016/j.jalgebra.2021.09.019", "2003.04842"),
    "Oli13": ("B. Oliver", "Splitting fusion systems over 2-groups", "Proc. Edinb. Math. Soc. 56 (2013), 263–301", "10.1017/s0013091512000120", None),
    "Oli16": ("B. Oliver", "Reduced fusion systems over 2-groups of sectional rank at most 4", "Mem. Amer. Math. Soc. 239 (2015)", "10.1090/memo/1131", None),
    "Oli16s": ("B. Oliver", "Automorphisms of fusion systems of sporadic simple groups", "Mem. Amer. Math. Soc. 1267 (2019), 119–163", "10.1090/memo/1267", "1604.05681"),
    "Oli21": ("B. Oliver", "A Krull-Remak-Schmidt theorem for fusion systems", "Fund. Math. 259 (2022), 287–312", "10.4064/fm160-5-2022", "2103.11158"),
    "Oli22": ("B. Oliver", "Fusion systems realizing certain Todd modules", "J. Group Theory (2022)", "10.1515/jgth-2022-0074", "2204.07750"),
    "Oli22n": ("B. Oliver", "Nonrealizability of certain representations in fusion systems", "J. Aust. Math. Soc. 116 (2024), 257–288", "10.1017/s1446788723000022", "2209.15375"),
    "OR17": ("B. Oliver, A. Ruiz", "Simplicity of fusion systems of finite simple groups", "Trans. Amer. Math. Soc. 374 (2021), 7743–7777", "10.1090/tran/8424", "2007.07578"),
    "OV09": ("B. Oliver, J. Ventura", "Saturated fusion systems over 2-groups", "Trans. Amer. Math. Soc. 361 (2009), 6661–6728", "10.1090/s0002-9947-09-04881-8", None),
    "PSt15": ("C. Parker, G. Stroth", "A family of fusion systems related to the groups Sp4(p^a) and G2(p^a)", "Arch. Math. 104 (2015), 311–323", "10.1007/s00013-015-0751-8", "1409.5102"),
    "Rob07": ("G. R. Robinson", "Amalgams, blocks, weights, fusion systems and finite simple groups", "J. Algebra 314 (2007), 912–923", "10.1016/j.jalgebra.2007.05.010", None),
    "Sam10": ("B. Sambale", "Fusion systems on metacyclic 2-groups", "Osaka J. Math. 49 (2012), 325–329", None, "0908.0783"),
    "Sam12": ("B. Sambale", "Fusion systems on bicyclic 2-groups", "Proc. Edinb. Math. Soc. 59 (2016), 989–1018", "10.1017/s0013091515000334", "1206.2962"),
    "Sam23": ("B. Sambale", "Fusion systems in representation theory", "Preprint (2023)", None, "2302.09016"),
    "See11": ("N. Seeliger", "Group models for fusion systems", "Topology Appl. 159 (2012), 2845–2853", "10.1016/j.topol.2012.05.002", "1104.2290"),
    "Sem19": ("J. Semeraro", "A 2-compact group as a spets", "Exp. Math. 32 (2023), 140–155", "10.1080/10586458.2021.1926004", "1906.00898"),
    "Ser19": ("P. Serwene", "Block-Exoticity of a Family of Exotic Fusion Systems", "J. Group Theory 23 (2020), 415–433", "10.1515/jgth-2019-0035", "1902.05091"),
    "Ser23": ("P. Serwene", "Proving a conjecture for fusion systems on a class of groups", "J. Algebra 638 (2024), 617–624", "10.1016/j.jalgebra.2023.09.043", "2302.05203"),
    "Ser24": ("P. Serwene", "Exotic Fusion System on a Subgroup of the Monster", "J. Pure Appl. Algebra 229 (2025), 107792", "10.1016/j.jpaa.2024.107792", "2403.14265"),
    "Sol74": ("R. Solomon", "Finite groups with Sylow 2-subgroups of type .3", "J. Algebra 28 (1974), 182–198", "10.1016/0021-8693(74)90031-3", None),
    "Str26": ("G. Stroth", "The saturated fusion systems on a Sylow 2-subgroup of Ω8+(2)", "Preprint (2026)", None, "2604.20315"),
    "vB21": ("M. van Beek", "Fusion systems on a Sylow p-subgroup of G2(p^n) or PSU4(p^n)", "J. Algebra 614 (2023), 20–70", "10.1016/j.jalgebra.2022.09.011", "2108.11691"),
    "vB22a": ("M. van Beek", "Rank 2 Amalgams and Fusion Systems", "Lecture Notes in Math., Springer (2024)", "10.1007/978-3-031-54461-3", "2210.01013"),
    "vB23r": ("M. van Beek", "Fusion systems and rank 2 simple groups of Lie type", "Forum Math. Sigma 12 (2024), e102", "10.1017/fms.2024.94", "2302.02222"),
    "Hal26": ("W. Halford", "Saturated Fusion Systems over a Direct Product of p-groups", "PhD thesis, University of Birmingham, 2026", None, None),
    "vB24": ("M. van Beek", "Fusion Systems and Simple Groups With Class Two Sylow p-subgroups", "Preprint (2024)", None, "2409.18870"),
    "vB25": ("M. van Beek", "Exotic fusion systems related to sporadic simple groups", "Math. Proc. Cambridge Philos. Soc. 178 (2025), 331–384", "10.1017/s030500412500009x", "2201.01790"),
    "Yag07": ("N. Yagita", "Stable splitting and cohomology of p-local finite groups over the extraspecial p-group of order p³ and exponent p", "Geom. Topol. Monogr. 11 (2007), 399–434", "10.2140/gtm.2007.11.399", "0903.5006"),
    "ZZ26": ("B. Zhang, S. Zhang", "A proof of the sharpness conjectures for all saturated fusion systems", "Preprint (2026)", None, "2611.02043"),
}

# What a paper settles: (systems, signature, finite group or None if exotic, source). The signature is |Out_F(S)| and the
# essential classes as in references.signature, so the build stops if a record no longer fits the paper.
SETTLED = [
    ("128.6", (1, [[32, 6], [64, 6], [64, 6]]), "M22", "OV09, Theorem 5.11 and Table 5.2"),
    ("128.7", (1, [[32, 6], [64, 6], [64, 18]]), "M23", "OV09, Theorem 5.11 and Table 5.2"),
    ("128.9", (1, [[64, 6], [64, 6], [64, 18]]), "McL", "OV09, Theorem 5.11 and Table 5.2"),
    ("128.10", (3, [[16, 180], [32, 60], [64, 18]]), "J3", "OV09, Theorem 4.8"),
    ("128.11", (3, [[32, 60], [64, 18]]), "J2", "OV09, Theorem 4.8"),
    ("256.5", (1, [[64, 6], [64, 6], [64, 6], [128, 6], [128, 6]]), "Ly", "AOV17, Theorem 5.1(e)"),
    # Types 3 and 4 in the proof of Theorem 7.8, which are Co3 and Sol(3), differ in |Out_F(R2)|: 6 and 18
    ("1024.1", (1, [[512, 6]] * 4), "Co3", "OV09, Theorem 7.8"),
    ("1024.2", (1, [[512, 6]] * 3 + [[512, 18]]), None, "LO02, Proposition 3.4"),
    ("6561.1", (64, [[81, 5760], [729, 161280]]), None, "GPSvB25, Proposition 7.2"),
    # Table 4 of GP25. Each S was identified by Blackburn's relations. q has v_3(q - 1) = 4, or v_3(q^2 - 1) = 3 for 3D4(q)
    ("6561.2", (2, [[9, 24]] * 3), "PSL(3,163)", "GP25, Theorem B.4 and Table 4"),
    ("6561.3", (2, [[9, 24]] * 2), None, "GP25, Theorem B.4 and Table 4"),
    ("6561.4", (2, [[9, 24]]), None, "GP25, Theorem B.4 and Table 4"),
    ("6561.5", (4, [[9, 24], [27, 48]]), "3D(4,53)", "GP25, Theorem B.4 and Table 4"),
    ("6561.6", (4, [[9, 24], [9, 48]]), "PSL(3,163).C2", "GP25, Theorem B.4 and Table 4"),
    ("6561.7", (4, [[9, 24]]), None, "GP25, Theorem B.4 and Table 4"),
    ("6561.8 6561.10 6561.12", (4, [[9, 48]]), None, "GP25, Theorem B.4 and Table 4"),
    ("6561.9 6561.11 6561.13 6561.15 6561.16", (2, [[9, 24]]), None, "GP25, Theorem B.4 and Table 4"),
    ("6561.14", (2, [[9, 24]] * 2), None, "GP25, Theorem B.4 and Table 4"),
    # The same table for systems that are not almost reduced. q is an example with the right order of S. The last row, for
    # 2187.452, has q^3, and prints v_3(q - 1) = 3: a Sylow subgroup of order 3^7 needs v_3(q - 1) = 2, and 6859 = 19^3
    ("243.10", (2, [[27, 24]] * 3), "SL(3,19)", "GP25, Theorem B.4 and Table 4"),
    ("243.11 2187.445", (2, [[27, 24]] * 2), None, "GP25, Theorem B.4 and Table 4"),
    ("243.12 2187.446", (2, [[27, 24]]), None, "GP25, Theorem B.4 and Table 4"),
    ("243.15 2187.449", (4, [[27, 24]]), None, "GP25, Theorem B.4 and Table 4"),
    ("243.16 2187.450", (4, [[27, 48]]), None, "GP25, Theorem B.4 and Table 4"),
    ("729.99 729.101 729.103", (2, [[27, 24]]), "C3.PGL(3,19)", "GP25, Theorem B.4 and Table 4"),
    ("729.100 729.102 729.104", (4, [[27, 48]]), "C3.PGL(3,19).C2", "GP25, Theorem B.4 and Table 4"),
    ("2187.442", (2, [[9, 24]]), "PGL(3,109)", "GP25, Theorem B.4 and Table 4"),
    ("2187.444", (2, [[27, 24]] * 3), "SL(3,109)", "GP25, Theorem B.4 and Table 4"),
    ("2187.447", (4, [[27, 24], [27, 48]]), "SL(3,109).C2", "GP25, Theorem B.4 and Table 4"),
    ("2187.452", (2, [[9, 24]]), "PSL(3,6859).C3", "GP25, Theorem B.4 and Table 4"),
]
# Theorems on every system on a 2-group: largest order, source
TWO_GROUPS = [(2 ** 9, "AOV17, Theorem B"), (2 ** 10, "BGLvB26, Theorem 1.1")]

RUIZ_VIRUEL = "343.8 343.10 343.13"
SOL = "1024.2"
MAXIMAL_CLASS = "81.16 81.17 729.8 729.9 729.10 729.11 6561.9 6561.10 6561.11 6561.12"       # B(n; 0, 1, 0) and B(n; 0, 2, 0)
AMALGAM = "Main Theorem"
SMALL_2 = ("8.1 8.2 8.5 16.1 16.2 16.3 16.4 16.5 16.6 16.7 32.4 32.5 32.6 32.7 32.8 32.12 32.13 64.1 64.2 64.3 64.4 64.5 "
           "64.53 64.54 128.2 128.52 128.3 128.53 128.54 128.55 128.56 256.1 256.2")

# (paper, targets, place, claim). Targets are IDs, or SmallGroup(a,b) for the almost reduced systems on that group.
LINKS = [
    # 2-groups
    ("OV09", "128.6", "Theorem 5.11 and Table 5.2", "the fusion system of M22"),
    ("OV09", "128.7", "Theorem 5.11 and Table 5.2", "the fusion system of M23"),
    ("OV09", "128.8", "Theorem 5.11 and Table 5.2", "the fusion system of PSL4(5), which is also that of PSU4(3)"),
    ("OV09", "128.9", "Theorem 5.11 and Table 5.2", "the fusion system of McL"),
    ("OV09", "128.10", "Theorem 4.8", "the fusion system of J3"),
    ("OV09", "128.11", "Theorem 4.8", "the fusion system of J2"),
    ("OV09", "1024.1", "Theorem 7.8", "the fusion system of Co3"),
    ("OV09", "1024.2", "Theorem 7.8", "the fusion system Sol(3)"),
    ("OV09", "1024.17", "Theorem 6.10", "the fusion systems of PSL5(2), M24 and He are the only nonconstrained centre-free ones on this group; the last two are 1024.22 and 1024.23, which were added later"),
    ("AOV17", "256.5", "Theorem 5.1(e)", "the fusion system of Ly, the only reduced one on this group"),
    ("Oli16", "256.5", "Proposition 6.6", "classifies the reduced fusion systems on this group", "cited"),
    ("BGLvB26", "1024.1", "Theorem 4.1(i)", "the fusion system of Co3"),
    ("BGLvB26", "1024.2", "Theorems 1.1 and 4.1(i)", "the fusion system Sol(3), the only exotic fusion system on a 2-group of order at most 2^10"),
    ("BGLvB26", "1024.4", "Theorem 4.1(c)", "the fusion system of PSp4(17)"),
    ("BGLvB26", "1024.5", "Theorem 4.1(d)", "the fusion system of G2(17)"),
    ("BGLvB26", "1024.6", "Theorem 4.1(f)", "the fusion system of Alt(14)"),
    ("BGLvB26", "1024.7", "Theorem 4.1(e)", "the fusion system of PSL4(9), which is also that of PSU4(7)"),
    ("BGLvB26", "1024.8", "Theorem 4.1(h)", "the fusion system of PSU5(2)"),
    ("BGLvB26", "1024.9", "Theorem 4.1(f)", "the fusion system of Ω8-(3)"),
    ("BGLvB26", "1024.17", "Theorem 4.1(g)", "the fusion system of PSL5(2)"),
    ("AOV12", "8.1 16.1 32.4 64.1 128.2 256.1", "Proposition 4.3", "the only reduced fusion system on this dihedral group, and it is tame"),
    ("AOV12", "16.3 32.6 64.3 128.3 256.2", "Proposition 4.4", "the only reduced fusion system on this semidihedral group, and it is tame"),
    ("AOV12", "128.6 128.7 128.8 128.9 128.10 128.11", "Proposition 4.5", "this fusion system is reduced and tame"),
    ("AOV12", "64.14 81.1 81.5 125.11 125.13 128.5 243.21 512.24 625.50 729.67 729.70 1024.6 6561.17 15625.13", "Proposition 4.8", "fusion systems of alternating groups are tame"),
    ("Oli16s", "128.6 128.7 128.9 128.10 128.11 256.5 1024.1", "Theorem A", "this fusion system is tamely realised by the sporadic group"),
    ("LR16", "128.7 128.9 128.10 256.5", "Theorem 1.1", "recognises this fusion system as a component from the centraliser of an involution"),
    ("vB25", "128.10", "Introduction", "the fusion systems of J2, PSL3(4):2 and PGL3(4):2 arise as subsystems of this one"),
    ("GY19", "1024.17", "Theorem 1.2", "the infinite group that Robinson’s model gives for this fusion system does not have the same mod 2 cohomology as PSL5(2)"),
    ("CC23", "8.1", "Introduction and Section 4", "the monoid of fusion-invariant representations is not even half-factorial"),
    ("CC23", "8.2", "Section 3", "the monoid of fusion-invariant representations is factorial"),
    ("CC23", "16.3", "Introduction", "the monoid of fusion-invariant representations is not factorial"),
    ("vB22a", "64.6", AMALGAM + " (ii)", "the fusion system of M12, in a classification by rank 2 amalgams"),
    ("vB22a", "64.7", AMALGAM + " (ii)", "the fusion system of G2(3), in a classification by rank 2 amalgams"),
    ("vB22a", "128.11", AMALGAM + " (ii)", "the fusion system of J2, in a classification by rank 2 amalgams"),
    ("vB22a", "512.5", AMALGAM + " (ii)", "the fusion system of PSp6(3), in a classification by rank 2 amalgams"),
    ("vB24", "64.30 64.31 512.19 512.20 729.62 729.63 729.64 729.65 729.66 15625.61 15625.305 15625.306 15625.307", AMALGAM + " (i)", "classifies core-free fusion systems on p-groups of class two, which include Sylow subgroups of PSL3(q)"),
    ("vB24", "256.6", AMALGAM + " (ii)", "the fusion system of PSp4(4), in a classification for p-groups of class two"),
    ("vB23r", "1024.8", "Theorem A", "every core-free fusion system on this group comes from an almost simple group with socle PSU5(2)"),
    ("CG10", SMALL_2, "Theorem 1.1", "counts the saturated fusion systems on dihedral, semidihedral and quaternion 2-groups, which all come from finite groups"),
    ("Sam10", SMALL_2, "Theorem 1", "of the metacyclic 2-groups, only those of maximal class and the homocyclic ones have nontrivial fusion systems"),
    ("Sam12", SMALL_2 + " 32.1 32.2 32.3", "Theorem 3.19", "classifies the fusion systems on bicyclic 2-groups, with a finite group for each"),
    # Sol(3)
    ("LO02", SOL, "Theorem 2.1 and Proposition 3.4", "constructs the fusion systems Sol(q) and shows that they are exotic"),
    ("LO05", SOL, None, "corrects the construction of Sol(q)", "cited"),
    ("LO23c", SOL, None, "corrects a lemma on Sol(q): its elementary abelian subgroups of rank 3 form two classes, not one"),
    ("AC10", SOL, None, "constructs Sol(q) from an amalgam of groups", "cited"),
    ("Sol74", SOL, None, "shows that no finite group has this pattern of fusion, before fusion systems were defined", "cited"),
    ("Ben98", SOL, None, "predicts these fusion systems from the space BDI(4)", "cited"),
    ("Kes06", SOL, None, "Sol(3) is not the fusion system of a 2-block of a finite group", "cited"),
    ("Cra11", SOL, "Theorem 9.34", "no Sol(q) is the fusion system of a 2-block", "cited"),
    ("LSe23", SOL, "Theorem 1.3", "a block with this fusion system would have 12 weights"),
    ("Sem19", SOL, "Theorem 2.2", "counts the ordinary weights of Sol(q) by defect"),
    ("HLL22", SOL, "Theorem 4.1", "Sol(3) has a punctured group"),
    ("HL17", SOL, "Theorem 1", "determines the almost simple extensions of Sol(q); Sol(3) has none but itself"),
    ("HL18", SOL, "Introduction", "studies fusion systems in which the centraliser of an involution has a component Sol(q)"),
    ("Grb06", SOL, "Theorem 1.1", "computes the mod 2 cohomology of the classifying space of Sol(q)"),
    ("COS08", SOL, "Theorem B", "the linking systems of the Sol(q) are simply connected", "cited"),
    ("Sam23", SOL, "Example 2.11(i)", "discusses the Solomon fusion systems in a survey"),
    # 3-groups
    ("GPSvB25", "6561.1", "Theorem 1.1(2) and Proposition 7.2", "one of the two exotic fusion systems found by Henke and Shpectorov"),
    ("Bov26", "6561.1", "Theorem D(4)", "this fusion system is cohomologically sharp"),
    ("Bov26", "6561.2 6561.3 6561.4 6561.5 6561.6 6561.7 6561.8 6561.9 6561.10 6561.11 6561.12 6561.13 6561.14 6561.15 6561.16", "Theorem D(2)", "fusion systems on p-groups of maximal class are cohomologically sharp"),
    ("GP25", "6561.2", "Theorem B.4 and Table 4", "the fusion system of PSL3(q) on B(8; 0, 0, 0), where 81 is the highest power of 3 dividing q − 1"),
    ("GP25", "6561.3 6561.4 6561.7 6561.8", "Theorem B.4 and Table 4", "exotic, on the maximal class group B(8; 0, 0, 0)"),
    ("GP25", "6561.5", "Theorem B.4 and Table 4", "the fusion system of 3D4(q) on B(8; 0, 0, 0), where 27 is the highest power of 3 dividing q^2 − 1"),
    ("GP25", "6561.6", "Theorem B.4 and Table 4", "the fusion system of PSL3(q).2 on B(8; 0, 0, 0), where 81 is the highest power of 3 dividing q − 1"),
    ("GP25", "6561.9 6561.10", "Theorem B.4 and Table 4", "exotic, on the maximal class group B(8; 0, 1, 0)"),
    ("GP25", "6561.11 6561.12", "Theorem B.4 and Table 4", "exotic, on the maximal class group B(8; 0, 2, 0)"),
    ("GP25", "6561.13", "Theorem B.4 and Table 4", "exotic, the only fusion system on the maximal class group B(8; 1, 0, 0)"),
    ("GP25", "6561.14 6561.15 6561.16", "Theorem B.4 and Table 4", "exotic, one of three on the maximal class group B(8; 1, 0, 2)"),
    ("PS19", "6561.13", "Theorem 1.1(i)", "where this fusion system was found"),
    ("PS19", "6561.14 6561.15 6561.16", "Theorem 1.1(ii)", "where this fusion system was found"),
    ("Ser23", MAXIMAL_CLASS, "Theorem 1.3", "this fusion system is not the fusion system of a block"),
    ("Jab22", MAXIMAL_CLASS, "Theorem 1.1", "reduces the question of whether it comes from a block to quasisimple groups"),
    ("CFS16", MAXIMAL_CLASS, "Theorem 5.1(ii)", "says for which l the classifying space is cellular with respect to BZ/3^l: l at least 2"),
    ("CFS16", "81.21 81.22 81.25 81.26 243.2 243.3 243.6 729.2 729.3 729.6 729.7 2187.4 2187.6 2187.8 6561.3 6561.4 6561.7 6561.8", "Theorem 5.1(i)", "the classifying space is cellular with respect to BZ/3^l for every l"),
    ("LawS25", "81.21", "Section 9 and Table 1", "works out this fusion system in full as an example, with its character table"),
    ("CC23", "81.5", "Example 4.3", "the monoid of fusion-invariant representations is not factorial"),
    ("Yag07", "SmallGroup(27,3)", "Section 6", "studies the cohomology and stable splitting of the classifying spaces"),
    ("HLL22", "27.2", "Theorem 6.4(b)", "has a punctured group in which the centre has normaliser 3.Sym(6)"),
    ("HLL22", "27.4", "Theorem 6.4(c)", "has further punctured groups, one of them from Ru"),
    ("KKNS14", "27.4 125.3", "Theorem 1.2", "a block that fuses all nontrivial elements has elementary abelian defect group, or one of order 27 or 125 as here"),
    ("KLLS25", "SmallGroup(27,3) SmallGroup(125,3) SmallGroup(343,3)", "Theorem 4.4", "these fusion systems have only the trivial compatible family of cohomology classes"),
    ("KSST24", "729.16 729.149 15625.1 15625.2 15625.3 15625.4 15625.5", "Theorem 1.2", "the local form of the ordinary weight conjecture holds"),
    ("Oli22", "729.28 729.30 729.39 729.571", "Theorem A(iii)", "characterises this fusion system by the action of Alt(6) on a subgroup 3^4"),
    ("Oli22", "2187.10 2187.11 2187.88", "Theorem A(ii)", "characterises this fusion system by the action of M11 on a subgroup 3^5"),
    ("vB22a", "243.17", AMALGAM + " (iv)", "the fusion system of Ω8+(2), in a classification by rank 2 amalgams"),
    ("vB22a", "243.18", AMALGAM + " (iv)", "the fusion system of PSU5(2), in a classification by rank 2 amalgams"),
    ("vB22a", "243.23", AMALGAM + " (iv)", "the fusion system of Aut(PSU5(2)), in a classification by rank 2 amalgams"),
    ("vB22a", "729.30", AMALGAM + " (iv)", "the fusion system of PSU6(2), in a classification by rank 2 amalgams"),
    ("vB22a", "729.34", AMALGAM + " (iv)", "the fusion system of PSU6(2).2, in a classification by rank 2 amalgams"),
    ("vB22a", "729.36", AMALGAM + " (iii)", "the fusion system of Aut(McL), in a classification by rank 2 amalgams"),
    ("vB22a", "729.39", AMALGAM + " (iii)", "the fusion system of Co2, in a classification by rank 2 amalgams"),
    ("vB22a", "729.68", AMALGAM + " (iv)", "the fusion system of Ω10-(2), in a classification by rank 2 amalgams"),
    ("vB22a", "729.69", AMALGAM + " (iv)", "the fusion system of Sp10(2), in a classification by rank 2 amalgams"),
    ("vB22a", "729.571", AMALGAM + " (iii)", "the fusion system of McL, in a classification by rank 2 amalgams"),
    ("vB22a", "2187.10", AMALGAM + " (iii)", "the fusion system of Suz, in a classification by rank 2 amalgams"),
    ("vB22a", "2187.11", AMALGAM + " (iii)", "the fusion system of Ly, in a classification by rank 2 amalgams"),
    ("vB22a", "2187.12", AMALGAM + " (iii)", "the fusion system of Aut(Suz), in a classification by rank 2 amalgams"),
    ("vB22a", "2187.88", AMALGAM + " (iii)", "the fusion system of Co3, in a classification by rank 2 amalgams"),
    ("Mon20", "SmallGroup(729,321)", "Theorem 1.1", "every fusion system on this group comes from a finite group"),
    ("vB21", "SmallGroup(729,149) SmallGroup(729,321) SmallGroup(15625,616) SmallGroup(15625,643)", AMALGAM, "every core-free fusion system on this group comes from an almost simple group"),
    ("vB23r", "SmallGroup(81,7) SmallGroup(625,7) SmallGroup(2401,7) 6561.1 6561.18 6561.19 6561.20 6561.21 6561.22", AMALGAM, "Sylow subgroups of PSp4(q), as here, are one of three kinds with exotic fusion systems among the rank 2 groups of Lie type"),
    ("Gau26a", "SmallGroup(27,3)", "Table 1", "lists 4 fusion systems on this group, as in the database"),
    ("Gau26a", "SmallGroup(729,307)", "Table 1", "lists 10 fusion systems on this group, as in the database"),
    ("Gau26a", "SmallGroup(729,321)", "Table 1", "lists 13 fusion systems on this group, as in the database"),
    ("Gau26a", "SmallGroup(2187,2007)", "Table 1", "lists 3 fusion systems on this group, as in the database"),
    ("Gau26a", "SmallGroup(2187,9035)", "Table 1", "lists 1 fusion system on this group, as in the database"),
    ("Gau26a", "SmallGroup(125,3)", "Table 1", "lists 3 fusion systems on this group, as in the database"),
    ("Gau26a", "SmallGroup(625,7)", "Table 1", "lists 30 fusion systems on this group, 24 of them exotic, as in the database"),
    ("Gau26a", "SmallGroup(15625,643)", "Table 1", "lists 5 fusion systems on this group, as in the database"),
    ("Gau26a", "SmallGroup(343,3)", "Table 1", "lists 13 fusion systems on this group, 3 of them exotic, as in the database"),
    # 5-groups
    ("CC23", "125.3", "Section 3, case 6", "all nontrivial elements are conjugate, and the monoid of fusion-invariant representations is factorial"),
    ("HLL22", "125.3", "Section 6", "describes the punctured group of this fusion system"),
    ("PSt15", "625.27", "Proposition 3.5", "the smallest of the exotic Parker–Stroth fusion systems"),
    ("HLL22", "625.27", "Theorem 5.2(d)", "Parker–Stroth fusion systems have punctured groups"),
    ("Bov26a", "625.27", "Abstract", "the sharpness conjecture holds for Parker–Stroth fusion systems"),
    ("Ser24", "625.2 625.3 625.4 625.5 625.6 625.7 625.8 625.9 625.10 625.12 625.13 625.14 625.15 625.16 625.17 625.18 625.19 625.20 625.24 625.25 625.27 625.28 625.29 625.30 "
              "2401.1 2401.2 2401.4 2401.5 2401.7 2401.8", "Theorem 1.2", "exotic fusion systems like this one, core-free with S of sectional rank 3 and p at least 5, do not come from blocks"),
    ("GM22", "15625.1 15625.2 15625.3 15625.4 15625.5", "Theorem A", "the sharpness conjecture holds for this fusion system"),
    ("GP25", "243.10 2187.444", "Theorem B.4 and Table 4", "the fusion system of SL3(q) on this group"),
    ("GP25", "2187.447", "Theorem B.4 and Table 4", "the fusion system of SL3(q).2 on this group"),
    ("GP25", "243.11 243.12 243.15 243.16 2187.445 2187.446 2187.449 2187.450", "Theorem B.4 and Table 4", "exotic, a central extension by a group of order 3"),
    ("GP25", "729.99 729.101 729.103", "Theorem B.4 and Table 4", "the fusion system of 3.PGL3(q) on this group, a central extension"),
    ("GP25", "729.100 729.102 729.104", "Theorem B.4 and Table 4", "the fusion system of 3.PGL3(q).2 on this group, a central extension"),
    ("GP25", "2187.442", "Theorem B.4 and Table 4", "the fusion system of PGL3(q) on this group"),
    ("GP25", "2187.452", "Theorem B.4 and Table 4", "the fusion system of PSL3(q^3).3 on this group"),
    ("GP25", "SmallGroup(15625,643)", "Theorem B(i)(a)", "lists the fusion systems on this maximal class group"),
    ("vB22a", "15625.1", AMALGAM + " (vi)", "the fusion system of HN, in a classification by rank 2 amalgams"),
    ("vB22a", "15625.3", AMALGAM + " (vi)", "the fusion system of B, in a classification by rank 2 amalgams"),
    ("vB22a", "15625.4", AMALGAM + " (vi)", "the fusion system of Aut(HN), in a classification by rank 2 amalgams"),
    ("vB22a", "15625.5", AMALGAM + " (vi)", "the fusion system of Ly, in a classification by rank 2 amalgams"),
    ("Mon20", "SmallGroup(15625,616)", "Theorems 1.1 and 1.2", "every core-free fusion system on this group comes from a group between PSU4(5) and Aut(PSU4(5))"),
    # 7-groups
    ("KS08", RUIZ_VIRUEL, "Theorem 6.4", "this fusion system is not the fusion system of a block", "cited"),
    ("CCM18", RUIZ_VIRUEL, "Example 6.3", "computes the representation ring and the K-theory of the classifying space"),
    ("HLL22", RUIZ_VIRUEL, "Theorem 5.2(a)", "the Ruiz–Viruel fusion systems have punctured groups"),
    ("Yag07", "SmallGroup(343,3)", "Sections 7 to 9", "studies the cohomology and stable splitting of the classifying spaces"),
    ("CC23", RUIZ_VIRUEL, "Section 3, cases 14 and 16", "the monoid of fusion-invariant representations is factorial"),
    ("KLLS25", "343.8", "Introduction", "called RV2; a block with this fusion system would have 33 ordinary characters"),
    ("KLLS25", "343.10", "Introduction", "called RV1; a block with this fusion system would have 41 ordinary characters"),
    ("KLLS25", "343.13", "Section 5", "called RV3; checks several counting conjectures for it"),
    ("Bov22", "343.10", "Example 4.38", "an example for Green correspondence"),
    ("KKNS14", "343.13", "Theorem 1.2", "all nontrivial elements are conjugate, so this is not the fusion system of a block"),
    ("Ser24", "16807.1", "Theorem 1.2 and Section 2", "Grazian’s exotic fusion system is not the fusion system of a block"),
    ("LXZ17", "117649.159 117649.160 117649.161 117649.162 117649.163 117649.164", "Theorem 3.4", "a product with a fusion system on an abelian group comes from a block only if the first factor does, and RV1 does not"),
]

# F: O^p(F), for systems whose hyperfocal subgroup T is smaller than S. O^p(F) is a system on T. F comes from a finite group
# exactly when O^p(F) does: see realisation_status in build_catalogue.py.
# T and O^p(F) were computed from the stored automorphisms.
HYPERFOCAL = {
    "243.178": "81.2", "243.180": "81.6", "243.182": "81.16", "243.184": "81.17", "243.187": "81.21", "243.188": "81.22",
    "243.190": "81.23", "243.191": "81.26", "243.193": "81.25", "729.699": "243.1", "729.700": "243.2", "729.701": "243.4",
    "729.702": "243.5", "729.703": "243.6", "729.705": "243.3", "3125.66": "625.1", "3125.67": "625.3",
}

# Papers that are not about particular entries
GENERAL = {
    "Hal26": "Conditions for O^p'(F) to split over a direct product of p-groups. For two extraspecial groups of order p³ and exponent p, with p ≥ 5, it always does, up to an automorphism of S (Proposition 4.3.9).",
    "AKO11": "A book on the theory of fusion systems.",
    "AO16": "A survey.",
    "Cra11n": "Shows that a normal subsystem is determined by its group T and its automorphisms of T (Corollary 8.2). The test for simple fusion systems uses this.",
    "BLO24": "Exotic fusion systems on finite p-groups stay exotic when certain infinite groups are allowed (Theorem A).",
    "BLO25": "The sequel to the paper on realizability by discrete groups.",
    "Bov24": "Proves the sharpness conjecture for a family of Benson–Solomon fusion systems. It was not checked whether this includes Sol(3).",
    "Gau26b": "Classifies core-free fusion systems on Sylow 3-subgroups of Fi22, Fi23 and B, which are not in the database.",
    "Jac12": "Describes the fusion systems of blocks of alternating groups.",
    "KMS20": "States weight conjectures for ℓ-compact groups.",
    "Law24": "Studies representation rings of fusion systems.",
    "LL26": "Shows for p at least 13 that some exotic fusion systems do not come from blocks.",
    "LS07": "Every fusion system on a finite p-group comes from some infinite group.",
    "Oli13": "Shows that fusion systems on some products of 2-groups are products of fusion systems.",
    "Oli21": "Gives conditions for a fusion system to factorise uniquely into indecomposable fusion systems.",
    "Oli22n": "Shows that certain modules cannot occur in a fusion system that comes from a finite group.",
    "OR17": "Determines which fusion systems of finite simple groups are simple.",
    "Rob07": "Builds infinite groups, as amalgams, for saturated fusion systems.",
    "See11": "Builds other infinite groups for fusion systems.",
    "Ser19": "Shows that exotic fusion systems on a Sylow 7-subgroup of G2(7) do not come from blocks. That group is not in the database.",
    "Str26": "Classifies the fusion systems on a Sylow 2-subgroup of Ω8+(2), of order 2^12. That group is not in the database.",
    "ZZ26": "A preprint that claims the sharpness conjectures for every saturated fusion system.",
}
UNREAD = {"AKO11", "AO16", "Oli13", "Rob07"}      # not opened: the description comes from other papers


def targets(text, records):
    """The systems that a link is about, and whether it names them one by one or by their group."""
    by_id = {r["id"]: r for r in records}
    for word in text.split():
        if m := re.fullmatch(r"SmallGroup\((\d+),(\d+)\)", word):
            found = [r for r in records if r["almost_reduced"] and r["group"]["small_group_id"] == [int(m[1]), int(m[2])]]
            if not found:
                raise ValueError(f"no almost reduced fusion system on {word}")
            yield from ((r, "group") for r in found)
        else:
            yield by_id[word], "system"


def add_links(records):
    for paper, text, place, claim, *evidence in LINKS:
        found = list(targets(text, records))
        if (m := re.match(r"lists (\d+) fusion systems? on this group", claim)) and int(m[1]) != len(found):
            raise ValueError(f"{paper} {claim}, but {len(found)} are here")
        if len({r["id"] for r, _ in found}) != len(found):
            raise ValueError(f"{paper}, {place} names a fusion system twice")
        for r, about in found:
            r["references"].append({"paper": paper, "place": place, "about": about, "claim": claim,
                                    "evidence": evidence[0] if evidence else "read"})


def add_consequences(records):
    """References for the theorems that settle many systems at once. Needs the statuses."""
    for r in records:
        found, source = [], r["realised_source"] or ""
        if r["id"] in corrections.CORRECTED:
            for x in corrections.CLAIMS[r["id"]]:
                r["references"] = [y for y in r["references"] if (y["paper"], y["place"]) not in ((x[0], x[1]), (x[0], None))]
                r["references"].append({"paper": x[0], "place": x[1], "about": "system", "claim": x[2], "evidence": "read"})
            continue
        if r["realisation"] == "realised" and source in {s for _, s in TWO_GROUPS}:
            found.append((source, f"every saturated fusion system on a 2-group of order at most 2^{9 if source.startswith('AOV17') else 10} comes from a finite group" + (
                "" if source.startswith("AOV17") else ", except Sol(3)")))
        if (r["realisation"] == "exotic" and not r["exotic_source"]) or r["realisation"] == "exotic_by_splitting":
            found.append(("HL25, Theorem 1", "decides from its components whether a fusion system is exotic, so a product with an exotic factor is exotic" + (
                "" if r["realisation"] == "exotic" else ". The paper does not discuss this fusion system, and the splitting was calculated with FusionConstructions")))
        if r["realisation"] == "exotic_by_theorem" and r["factors"]:
            found.append(("HL25, Theorem 1", "decides from its components whether a fusion system is exotic, so a product with an exotic factor is exotic. The paper does not discuss this fusion system, and the status of the factor depends on a calculation"))
        elif r["realisation"] == "realised_by_theorem" and not r["factors"]:
            found.append(("BMOR21, " + ("Theorem A" if r["hyperfocal_system"] else "Corollary D"),
                          ("shows that this fusion system comes from a finite group, because the smaller one named above does" if r["hyperfocal_system"] else
                           "shows that this fusion system comes from a finite group, because its reduction, which is that of the smaller one named above, comes from a finite simple group") +
                          ". The paper does not discuss this fusion system, and the smaller one was identified here by computer"))
        elif r["realisation"] == "exotic_by_theorem":
            found.append(("BMOR21, " + ("Lemma 1.15" if r["hyperfocal_system"] else "Lemmas 1.6 and 1.15"),
                          "shows, with the next paper, that if this fusion system came from a finite group then so would the smaller one named above, which is exotic. The paper does not discuss this fusion system, and the smaller one was identified here by computer"))
            found.append(("BCGLO07, Theorem 4.3", "there is only one subsystem of {p}-power index on each subgroup that contains the hyperfocal subgroup".replace("{p}", "p")))
        elif r["hyperfocal_system"] or r["reduces_to"]:
            found.append(("BMOR21, Lemma 1.15 and Theorem A" if r["hyperfocal_system"] else "BMOR21, Lemmas 1.6 and 1.15 and Theorems A and C",
                          "relates this fusion system to one on a smaller group. The paper does not discuss this fusion system, and the smaller one was computed here"))
        for source, claim in found:
            paper, _, place = source.partition(", ")
            r["references"].append({"paper": paper, "place": place, "about": "system", "claim": claim, "evidence": "read"})
