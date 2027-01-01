# Checks CENTRALISERS in search_systems.py: for a subgroup X of order p in Z(S) with O_p(C_F(X)) = X, computes C_F(X)/X, tests that it is
# saturated, and looks for an isomorphism to the entry named there. Needs the package FusionConstructions, and smallgrp. It takes a few minutes.
#
#   gap tools/centralisers.g

LoadPackage( "smallgrp", false );
if LoadPackage( "FusionConstructions", false ) <> true then Error( "FusionConstructions is needed" ); fi;
CEN_Dir := INPUT_FILENAME(){ [ 1 .. Length( INPUT_FILENAME() ) - Length( "centralisers.g" ) ] };;
Read( Concatenation( CEN_Dir, "../gap-library/read.g" ) );

CEN_Check := function( id, smaller )
  local F, S, p, U, C, W, Q;
  F := AsFusionSystem( SmallFusionSystem( id ) );  S := UnderlyingGroup( F );  p := Factors( Size( S ) )[1];
  for U in Filtered( AllSubgroups( Centre( S ) ), U -> Size( U ) = p ) do
    C := CentralizerSubsystem( F, U );
    W := PreImage( EmbeddingOfSubsystem( C ), U );
    if OpF( C ) = W then
      Q := QuotientFusionSystem( C, W );
      return IsSaturated( Q ) and IsomorphismFusionSystems( AsFusionSystem( SmallFusionSystem( smaller ) ), Q ) <> fail;
    fi;
  od;
  return false;
end;;

for pair in [ [ "78125.172", "15625.16" ], [ "78125.177", "15625.26" ], [ "117649.340", "16807.2" ] ] do
  Print( pair[1], " comes down to ", pair[2], ": ", CEN_Check( pair[1], pair[2] ), "\n" );
od;
