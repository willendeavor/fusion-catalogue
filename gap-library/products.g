# Builds the systems that are extensions of direct products, without a search.
#
#   gap> Read( "gap-library/products.g" );
#   gap> L := SystemsInsideProducts( [ "27.1", "27.2" ], [ "81.1" ] );;       # the IDs of systems on S1 and on S2
#   gap> L := SystemsInsideProducts( [ "343.1", "343.2" ] );;                 # S1 = S2: also those that swap the factors
#
# The package FusionProducts does the work: its function FusionSystemsInsideProduct describes which systems these are.
#
# For S = p^(1+2) x p^(1+2) with p odd these are all the systems with O_p(F) = 1: see the README.
#
# Each result is a record with factors, index = |F1 x F2 : F| (without the swap), swap, and system, which is a function
# without arguments that builds it for the package FusionSystems.
#
# Needs the package FusionProducts (https://github.com/willendeavor/FusionProducts).

Read( Concatenation( INPUT_FILENAME(){ [ 1 .. Length( INPUT_FILENAME() ) - Length( "products.g" ) ] }, "read.g" ) );
for name in [ "transgrp", "primgrp", "ctbllib", "smallgrp" ] do LoadPackage( name, false ); od;
if LoadPackage( "FusionProducts", false ) <> true then Error( "the package FusionProducts is needed" ); fi;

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
