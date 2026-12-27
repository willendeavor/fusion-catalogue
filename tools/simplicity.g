# Checks simplicity.txt: computes the index of O^p'(F) again for every system in it, and whether the reduced ones are simple.
# Needs the package FusionConstructions, and smallgrp.
#
#   gap -c "PART := 0;; PARTS := 11;;" tools/simplicity.g        every 11th line, to run 11 of these at once
#
# All of them take a few hours on one processor. For a direct product only the index is computed: a product of two systems is not
# simple, and splittings.g checks the products that were calculated.

LoadPackage( "smallgrp", false );
if LoadPackage( "FusionConstructions", false ) <> true then Error( "FusionConstructions is needed" ); fi;
if not IsBoundGlobal( "PARTS" ) then PART := 0;; PARTS := 1;; fi;
SIM_Dir := INPUT_FILENAME(){ [ 1 .. Length( INPUT_FILENAME() ) - Length( "simplicity.g" ) ] };;
Read( Concatenation( SIM_Dir, "../gap-library/read.g" ) );

SIM_Lines := Filtered( SplitString( StringFile( Concatenation( SIM_Dir, "simplicity.txt" ) ), "\n" ), l -> l <> "" and l[1] <> '#' );;
good := 0;; bad := [];;
for k in Filtered( [ 1 .. Length( SIM_Lines ) ], k -> k mod PARTS = PART ) do
  words := SplitString( SIM_Lines[k], " " );
  F := AsFusionSystem( SmallFusionSystem( words[1] ) );
  index := Size( AutomizerOfS( F ) ) / Size( AutomizerOfS( PPrimeResidualOfFusionSystem( F ) ) );
  ok := IsOpFTrivial( F ) and HyperfocalSubgroup( F ) = UnderlyingGroup( F ) and String( index ) = words[2] and IsReducedFusionSystem( F ) = ( index = 1 );
  if ok and Length( words ) = 3 and words[3] = "simple" then ok := IsSimpleFusionSystem( F ); fi;
  if ok then good := good + 1; else Add( bad, words[1] ); fi;
od;
Print( good, " systems confirmed, ", Length( bad ), " not: ", bad, "\n" );
