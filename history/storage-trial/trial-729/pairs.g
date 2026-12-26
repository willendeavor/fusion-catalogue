# SEP and SHA: file names of the two versions; does the groups with position mod PARTM = PARTK
Read( "history/storage-trial/load.g" ); Read( "history/storage-trial/compare.g" );
LoadPackage( "smallgrp", false );
rd := f -> List( Filtered( SplitString( StringFile( Concatenation( DIR, f ) ), "\n" ), l -> l <> "" ), JsonStringToGap );
sha := rd( SHA ); sep := rd( SEP ); sepids := List( sep, d -> d.id );
groups := Set( List( sha, d -> d.group ) );
# largest first, so that the parts are balanced
SortBy( groups, g -> -Number( sha, d -> d.group = g ) );
for gi in [1..Length( groups )] do if gi mod PARTM = PARTK then
  g := groups[gi]; ds := Filtered( sha, d -> d.group = g ); T := SmallGroup( g );
  t := Runtime(); Fs := List( ds, d -> FS_LoadOn( d, T ) ); tload := Runtime() - t;
  t := Runtime(); fr := FS_Frame( T ); on := List( Fs, F -> FS_OnFrame( fr, F ) ); tframe := Runtime() - t;
  t := Runtime(); np := 0; dup := [];
  prs := Filtered( Combinations( [1..Length(ds)], 2 ), c -> on[c[1]].key = on[c[2]].key );
  for c in prs do if FS_Isomorphic( fr, on[c[1]], on[c[2]] ) then Add( dup, [ ds[c[1]].id, ds[c[2]].id ] ); fi; od;
  tpairs := Runtime() - t;
  # planted: each system moved by a random automorphism of S
  t := Runtime(); planted := List( Fs, F -> FS_OnFrame( fr, FS_LoadOn( FS_Move( F, T, Random( AutomorphismGroup( T ) ) ), T ) ) );
  found := Number( [1..Length(ds)], i -> FS_Isomorphic( fr, on[i], planted[i] ) ); tplant := Runtime() - t;
  moved := Number( [1..Length(ds)], i -> on[i].S <> planted[i].S or Set( List( on[i].essentials, e -> e.set ) ) <> Set( List( planted[i].essentials, e -> e.set ) ) );
  Print( "SHARED ", g[2], " n ", Length(ds), " load ", tload, " frame ", tframe, " pairs ", Length(prs), " ", tpairs, " dup ", Length(dup), " planted ", found, " changed ", moved, "\n" );
  if dup <> [] then Print( "DUP ", dup, "\n" ); fi;
  # separate copies: at most CAP pairs, each needing its own isomorphism of S
  if CAP > 0 then
    prs := prs{ Filtered( [1..Length(prs)], i -> i mod ( QuoInt( Length(prs) - 1, CAP ) + 1 ) = 0 ) };
    t := Runtime(); dup2 := 0; agree := 0; own := rec();
    for c in prs do
      F := List( c, i -> FS_LoadOn( sep[ Position( sepids, ds[i].id ) ], FS_Group( 3, 6, sep[ Position( sepids, ds[i].id ) ].S ) ) );
      iso := IsomorphismGroups( F[1].S, F[2].S );
      f2 := FS_Frame( F[2].S );
      same := FS_Isomorphic( f2, FS_OnFrame( f2, FS_LoadOn( FS_Move( F[1], F[2].S, iso ), F[2].S ) ), FS_OnFrame( f2, F[2] ) );
      if same = ( [ ds[c[1]].id, ds[c[2]].id ] in dup ) then agree := agree + 1; fi;
    od;
    Print( "SEPARATE ", g[2], " pairs ", Length(prs), " ", Runtime() - t, " agree ", agree, "\n" );
    # a separate copy against the moved system, which lives on another presentation: must be found
    t := Runtime(); pos := 0; ks := [1..Minimum( CAP, Length(ds) )];
    for i in ks do
      d := sep[ Position( sepids, ds[i].id ) ]; s := FS_Group( 3, 6, d.S ); iso := IsomorphismGroups( T, s ); f2 := FS_Frame( s );
      p := FS_LoadOn( FS_Move( Fs[i], T, Random( AutomorphismGroup( T ) ) ), T );
      if FS_Isomorphic( f2, FS_OnFrame( f2, FS_LoadOn( FS_Move( p, s, iso ), s ) ), FS_OnFrame( f2, FS_LoadOn( d, s ) ) ) then pos := pos + 1; fi;
    od;
    Print( "POSITIVE ", g[2], " tried ", Length(ks), " found ", pos, "\n" );
  fi;
fi; od;
Print( "FINISHED ", PARTK, "\n" );
QUIT;
