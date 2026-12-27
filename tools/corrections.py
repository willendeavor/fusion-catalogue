# Two entries where Table 21 of PS21 cannot be right about the finite group.
#
# The paper names PSU6(4).2 in row 15, which is 15625.15, and calls row 22, which is 15625.22, exotic. The example was
# probably printed in the wrong row:
#
#   15625.22  The paper names PSU6(4).4 in row 35, which is 15625.35, and PSU6(4) in row 8, which is 15625.8. In GAP,
#             O^p'(15625.35) is isomorphic to 15625.8 and has index 4, with a cyclic quotient. So 15625.35 has exactly one
#             saturated subsystem of index 2, by Theorem 5.4 of BCGLO07, and it is that of PSU6(4).2, which is normal of
#             index 2 in PSU6(4).4 and of index 2 over PSU6(4). It is isomorphic to 15625.22.
#   15625.15  O^p(F) = O^p'(F) = F and O_p(F) = 1, so F is reduced, but the fusion system of PSU6(4).2 is not. S has one abelian
#             subgroup A of index p, which is essential, so F is exotic by Theorem 2.8 of COS17 unless its Table 2.2 lists it.
#             There, A has rank 5 and exponent p only for A25, PSL6(q) and POmega10+(q), and |Aut_F(A)| is 61440, 720 and
#             1920. Here it is 1440.
#
# Both use calculations that no paper states, so the statuses are the ones for a theorem and a calculation. corrections.g
# repeats the calculations.

CORRECTED = {"15625.15": "exotic_by_theorem", "15625.22": "realised_by_theorem"}
GROUP = {"15625.22": "2A(5,4).C2"}

# What the papers say about them: (paper, place, claim)
CLAIMS = {
    "15625.15": [("PS21", "Table 21, row 15", "names PSU6(4).2, which is written 2A(5,4).C2 here, for this row. That appears to be a misprint, and the group fits row 22, which is 15625.22"),
                 ("COS17", "Theorem 2.8 and Table 2.2", "a reduced fusion system with an essential abelian subgroup of index p is exotic, unless it is in the table. This one is not in the table. That it is reduced was calculated here")],
    "15625.22": [("PS21", "Table 21, row 22", "lists this fusion system without a finite group. The group PSU6(4).2, which is written 2A(5,4).C2 here, is printed in row 15. That appears to be a misprint"),
                 ("BCGLO07", "Theorem 5.4", "the subsystems of index prime to p correspond to the subgroups of a finite group, which is cyclic of order 4 for 15625.35, so that one has a single subsystem of index 2")],
}
