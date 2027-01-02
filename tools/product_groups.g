# The SmallGroup numbers in tools/product_groups.txt that IdGroup does not give. Each group is the direct product of subgroups with
# the numbers on the right. Needs the packages smallgrp and sglppow. Prints true for every line, and takes about a minute.
#   gap -q tools/product_groups.g

LoadPackage( "smallgrp" );;
LoadPackage( "sglppow" );;
for x in [
    [ 2187, 8705, [ [ 27, 3 ], [ 81, 7 ] ] ], [ 2187, 8707, [ [ 27, 3 ], [ 81, 8 ] ] ], [ 2187, 8709, [ [ 27, 3 ], [ 81, 9 ] ] ],
    [ 15625, 240, [ [ 125, 3 ], [ 125, 3 ] ] ],
    [ 78125, 22334, [ [ 125, 3 ], [ 625, 1 ] ] ], [ 78125, 23490, [ [ 25, 1 ], [ 25, 1 ], [ 125, 3 ] ] ],
    [ 78125, 32953, [ [ 125, 3 ], [ 625, 7 ] ] ], [ 78125, 32954, [ [ 125, 3 ], [ 625, 8 ] ] ],
    [ 78125, 34047, [ [ 5, 1 ], [ 125, 3 ], [ 125, 3 ] ] ], [ 78125, 34289, [ [ 5, 1 ], [ 5, 1 ], [ 5, 1 ], [ 5, 1 ], [ 125, 3 ] ] ],
    [ 117649, 18, [ [ 343, 1 ], [ 343, 3 ] ] ], [ 117649, 38, [ [ 7, 1 ], [ 7, 1 ], [ 7, 1 ], [ 343, 3 ] ] ],
    [ 117649, 262, [ [ 343, 3 ], [ 343, 3 ] ] ] ] do
    G := SmallGroup( x[1], x[2] );
    f := DirectFactorsOfGroup( G );
    Print( x[1], " ", x[2], " ", SortedList( List( f, IdGroup ) ) = x[3] and ForAll( f, H -> IsNormal( G, H ) )
        and Product( List( f, Size ) ) = x[1] and Size( Subgroup( G, Concatenation( List( f, GeneratorsOfGroup ) ) ) ) = x[1], "\n" );
od;
QUIT;
