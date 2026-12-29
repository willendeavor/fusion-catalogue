# Builds the systems that are extensions of direct products, without a search.
#
#   gap> Read( "gap-library/products.g" );
#   gap> L := SystemsInsideProducts( [ "27.1", "27.2" ], [ "81.1" ] );;       # the IDs of systems on S1 and on S2
#   gap> L := SystemsInsideProducts( [ "343.1", "343.2" ] );;                 # S1 = S2: also those that swap the factors
#
# The package FusionConstructions does the work: its function FusionSystemsInsideProduct describes which systems these are.
#
# For S = p^(1+2) x p^(1+2) with p odd these are all the systems with O_p(F) = 1: see the README.
#
# Each result is a record with factors, index = |F1 x F2 : F| (without the swap), swap, and system, which is a function
# without arguments that builds it for the package FusionSystems.
#
# Needs the package FusionConstructions, https://github.com/willendeavor/FusionConstructions.

Read( Concatenation( INPUT_FILENAME(){ [ 1 .. Length( INPUT_FILENAME() ) - Length( "products.g" ) ] }, "read.g" ) );
for name in [ "transgrp", "primgrp", "ctbllib", "smallgrp" ] do LoadPackage( name, false ); od;
if LoadPackage( "FusionConstructions", false ) <> true then Error( "the package FusionConstructions is needed" ); fi;

# iso: maps from S1 and from S2 into one group S that make it their direct product. The default is DirectProduct( S1, S2 ).
SystemsInsideProducts := function( arg )
  local load, L, M, same, iso, D, res, i, j, r;
  load := ids -> List( ids, id -> AsFusionSystem( SmallFusionSystem( id ) ) );
  L := load( arg[1] ); same := Length( arg ) = 1 or arg[2] = fail;
  if same then M := L; else M := load( arg[2] ); fi;
  if Length( arg ) = 3 then iso := arg[3];
  else D := DirectProduct( UnderlyingGroup( L[1] ), UnderlyingGroup( M[1] ) ); iso := [ Embedding( D, 1 ), Embedding( D, 2 ) ]; fi;
  res := [];
  for i in [ 1 .. Length( L ) ] do for j in [ 1 .. Length( M ) ] do
    if same and j < i then continue; fi;
    for r in FusionSystemsInsideProduct( L[i], M[j], iso ) do
      if same then r.factors := arg[1]{ [ i, j ] }; else r.factors := [ arg[1][i], arg[2][j] ]; fi;
      Add( res, r );
    od;
  od; od;
  return res;
end;

# The lines for systems/*.jsonl of those that are not direct products. group is one of the library whose generators are those of S1,
# followed by those of S2. ids2 is fail if S1 = S2, to have those that swap the factors too. first is the number for the first ID.
#
#   gap> ProductLines( [ "343.4" ], [ "2401.2", "2401.4" ], "823543.u1", 105 );
ProductLines := function( ids1, ids2, group, first )
  local S, S1, S2, g, k, iso, new, r, F, l;
  S := SmallFusionGroup( group ); g := AsList( Pcgs( S ) ); S1 := SmallFusionSystem( ids1[1] ).S; S2 := S1;
  if ids2 <> fail then S2 := SmallFusionSystem( ids2[1] ).S; fi;
  k := Length( Pcgs( S1 ) );
  iso := [ GroupHomomorphismByImages( S1, S, AsList( Pcgs( S1 ) ), g{ [ 1 .. k ] } ), GroupHomomorphismByImages( S2, S, AsList( Pcgs( S2 ) ), g{ [ k + 1 .. Length( g ) ] } ) ];
  new := [];
  for r in SystemsInsideProducts( ids1, ids2, iso ) do
    if r.index = 1 and not r.swap then continue; fi;
    F := r.system();
    # two of them can still be isomorphic, by an automorphism of S that is not in F1 x F2
    if ForAny( new, x -> x[1] = [ r.factors, r.index, r.swap, FSL_Orders( F ) ] and IsIsomorphicFusionSystems( x[2], F ) ) then continue; fi;
    Add( new, [ [ r.factors, r.index, r.swap, FSL_Orders( F ) ], F ] );
    l := FSL_Line( F, Concatenation( SplitString( group, "." )[1], ".", String( first ) ), group ); first := first + 1;
    l := ReplacedString( l, ",\"group\":", ",\"found_by\":\"products.g\",\"group\":" );
    Remove( l ); Append( l, Concatenation( ",\"inside\":[\"", r.factors[1], "\",\"", r.factors[2], "\"],\"index\":", String( r.index ) ) );
    if r.swap then Append( l, ",\"swap\":1" ); fi;
    Print( l, "}\n" );
  od;
end;
