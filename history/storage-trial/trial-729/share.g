# rewrite chunk PARTK of PARTM of INFILE onto SmallGroup copies; writes OUTFILE.PARTK
Read( "history/storage-trial/load.g" ); Read( "history/storage-trial/compare.g" );
LoadPackage( "smallgrp", false );
lines := Filtered( SplitString( StringFile( Concatenation( DIR, INFILE ) ), "\n" ), l -> l <> "" );
out := Concatenation( DIR, OUTFILE, ".", String( PARTK ) ); PrintTo( out, "" );
tl := 0; ti := 0; tm := 0; n := 0;
for j in [1..Length(lines)] do if j mod PARTM = PARTK then
  t := Runtime(); F := FS_Load( lines[j] ); tl := tl + Runtime() - t;
  t := Runtime(); id := IdGroup( F.S ); T := SmallGroup( id ); iso := IsomorphismGroups( F.S, T ); ti := ti + Runtime() - t;
  t := Runtime(); r := FS_Move( F, T, iso ); r.group := id; tm := tm + Runtime() - t;
  AppendTo( out, Filtered( GapToJsonString( r ), c -> not c in " \n" ), "\n" ); n := n + 1;
fi; od;
Print( "RESULT ", PARTK, " n ", n, " load ", tl, " iso ", ti, " move ", tm, " ms\n" );
QUIT;
