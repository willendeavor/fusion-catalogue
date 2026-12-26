# Loads every system of the orders in ORDERS, or of all orders. The reader stops at a system that contradicts itself.
#
#   gap -c "ORDERS := [ 27, 81 ];;" gap-library/check.g        the whole library can take half an hour

Read( Concatenation( INPUT_FILENAME(){ [ 1 .. Length( INPUT_FILENAME() ) - Length( "check.g" ) ] }, "read.g" ) );
if not IsBoundGlobal( "ORDERS" ) then
  ORDERS := Filtered( DirectoryContents( Concatenation( FSL_Dir, "systems" ) ), f -> EndsWith( f, ".jsonl" ) );
  ORDERS := Set( ORDERS, f -> Int( SplitString( f, "." )[1] ) );
fi;
for order in ORDERS do
  ids := List( FSL_OrderLines( order ), FSL_Id );
  Perform( ids, SmallFusionSystem );
  Print( order, ": ", Length( ids ), " fusion systems loaded\n" );
od;
