# Tests IdFusionSystem: moves random systems of the library to a copy of S on other generators, and looks them up again.
#
#   gap -c "ORDERS := [ 27, 81, 729 ];; NUMBER := 10;;" gap-library/check_id.g        10 systems of each order
#
# Needs the package FusionSystems. Up to order 3^7 most systems take a few seconds, and larger ones up to two minutes or more.
# Some direct products of orders 2^8 to 7^5 take up to ten minutes, because many others have the same orders of subgroups.

for name in [ "transgrp", "primgrp", "ctbllib", "smallgrp" ] do LoadPackage( name, false ); od;
if LoadPackage( "FusionSystems", false ) <> true then Error( "the package FusionSystems is needed" ); fi;
Read( Concatenation( INPUT_FILENAME(){ [ 1 .. Length( INPUT_FILENAME() ) - Length( "check_id.g" ) ] }, "read.g" ) );
if not IsBoundGlobal( "ORDERS" ) then ORDERS := [ 8, 16, 27, 32, 64, 81, 125, 243, 343, 625, 729 ]; fi;
if not IsBoundGlobal( "NUMBER" ) then NUMBER := 5; fi;

# S on the generators of a random chain of subgroups, each maximal in the one before
FSL_Moved := function( S )
  local seq, U, V;
  seq := []; U := S;
  while Size( U ) > 1 do
    V := Random( MaximalSubgroups( U ) );
    Add( seq, First( GeneratorsOfGroup( U ), x -> not x in V ) * Random( V ) );
    U := V;
  od;
  U := PcgsByPcSequence( FamilyObj( One( S ) ), seq ); V := PcGroupWithPcgs( U );
  return GroupHomomorphismByImages( S, V, AsList( U ), AsList( FamilyPcgs( V ) ) );
end;

wrong := [];
for order in ORDERS do
  ids := Shuffle( List( FSL_OrderLines( order ), FSL_Id ) );
  for id in ids{ [ 1 .. Minimum( NUMBER, Length( ids ) ) ] } do
    F := SmallFusionSystem( id ); t := Runtime();
    found := IdFusionSystem( ValueGlobal( "FS_TransportFusionSystem" )( AsFusionSystem( F ), FSL_Moved( F.S ) ) );
    if found <> id and not ( IsBound( F.duplicate_of ) and found = F.duplicate_of ) then Add( wrong, [ id, found ] ); fi;
    Print( id, " -> ", found, "  ", Runtime() - t, " ms\n" );
  od;
od;
Print( "WRONG: ", wrong, "\n" );
