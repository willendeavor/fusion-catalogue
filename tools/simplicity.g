# Checks simplicity.txt: computes the index of O^p'(F) again for the systems in it, except those that are left out below, and whether the reduced ones are simple.
# Needs the package FusionConstructions, and smallgrp.
#
#   gap -c "PART := 0;; PARTS := 11;;" tools/simplicity.g        every 11th line, to run 11 of these at once
#
# All of them take about 14 hours on one processor. For a direct product only the index is computed: a product of two systems is not
# simple, and splittings.g checks the products that were calculated.

LoadPackage( "smallgrp", false );
if LoadPackage( "FusionConstructions", false ) <> true then Error( "FusionConstructions is needed" ); fi;
if not IsBoundGlobal( "PARTS" ) then PART := 0;; PARTS := 1;; fi;
SIM_Dir := INPUT_FILENAME(){ [ 1 .. Length( INPUT_FILENAME() ) - Length( "simplicity.g" ) ] };;
Read( Concatenation( SIM_Dir, "../gap-library/read.g" ) );

SIM_Lines := Filtered( SplitString( StringFile( Concatenation( SIM_Dir, "simplicity.txt" ) ), "\n" ), l -> l <> "" and l[1] <> '#' );;
# These need more than 11 GB each, and follow from two papers instead: see simplicity.py
SIM_FromPapers := List( [ 247 .. 256 ], k -> Concatenation( "117649.", String( k ) ) );;
# O^p'(F) was not found in 25 minutes. These follow from 4096.127, 4096.130 and 4096.132, which are computed: see simplicity.py
SIM_FromSubgroup := [ "4096.128", "4096.131", "4096.133" ];;
# Too slow for the ones of these orders that were built from smaller ones. simplicity.py compares those with their factors.
# Those of simple_groups.g are not from smaller ones, and are computed. Most take less than three minutes, and 4096.124 and 4096.125 about 15.
SIM_FromFactors := id -> ( id[1] = 2048 and id[2] < 59 ) or ( id[1] = 4096 and id[2] < 118 ) or ( id[1] = 8192 and id[2] < 192 )
                         or ( id[1] = 390625 and id[2] > 16 ) or ( id[1] = 19683 and id[2] > 32 ) or id[1] in [ 823543, 59049, 1953125, 5764801 ];;
good := 0;; bad := [];;
for k in Filtered( [ 1 .. Length( SIM_Lines ) ], k -> k mod PARTS = PART ) do
  words := SplitString( SIM_Lines[k], " " );
  if words[1] in SIM_FromPapers or words[1] in SIM_FromSubgroup or SIM_FromFactors( List( SplitString( words[1], "." ), Int ) ) then continue; fi;
  F := AsFusionSystem( SmallFusionSystem( words[1] ) );
  index := Size( AutomizerOfS( F ) ) / Size( AutomizerOfS( PPrimeResidualOfFusionSystem( F ) ) );
  ok := IsOpFTrivial( F ) and HyperfocalSubgroup( F ) = UnderlyingGroup( F ) and String( index ) = words[2] and IsReducedFusionSystem( F ) = ( index = 1 );
  if ok and Length( words ) = 3 and words[3] = "simple" then ok := IsSimpleFusionSystem( F ); fi;
  if ok then good := good + 1; else Add( bad, words[1] ); fi;
od;
Print( good, " systems confirmed, ", Length( bad ), " not: ", bad, "\n" );
