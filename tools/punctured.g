# Whether C_F(X) is constrained, for every fully centralised subgroup X of order p of a fusion system F, and what C_F(X)/O_p(C_F(X)) is if not.
# See punctured.py. Run it from the folder of the catalogue, with IDS a list of IDs:
#   gap -A -q -c 'IDS := [ "3125.35" ];' gap-library/read.g tools/punctured.g
# An essential subgroup P of C_F(X) contains X and is F-centric. If P is in no essential subgroup of F, then every map of P extends to S, and P
# is not radical in C_F(X). So P <= E for an essential E of F, and P = E if E is abelian. If E is extraspecial of order p^3 and P < E, then
# |P| = p^2 and the maps of P that fix X have a normal Sylow p-subgroup, so P = E there too. Other E are not covered, and give skip := true.
# In the answer, char is true if every C_F(X) is constrained, and bad describes the ones that are not: T is the order of C_S(X), core that of
# K = O_p(C_F(X)), id the SmallGroup ID of C_S(X)/K, classes the [ order, |Out| ] of its essential subgroups, outS its |Out(C_S(X)/K)|,
# and focal the order of its focal subgroup.
PG_Strong := function( G, p )  # does G have a strongly p-embedded subgroup?
  local P, U, N;
  if Size( G ) mod p <> 0 then return false; fi;
  P := SylowSubgroup( G, p );
  if IsNormal( G, P ) then return false; fi;
  if Size( P ) = p then return true; fi;
  if Size( PCore( G, p ) ) > 1 then return false; fi;
  N := Normalizer( G, P );
  for U in List( ConjugacyClassesSubgroups( P ), Representative ) do
    if Size( U ) = p then N := ClosureGroup( N, Normalizer( G, U ) ); fi;
  od;
  return Size( N ) < Size( G );
end;
PG_Act := function( g, a ) return Image( a, g ); end;
PG_All := function( F )    # the essential subgroups of F up to conjugation in S, with their automisers: the record has them up to F-conjugacy
  local S, out, orb, e, f, a, P, b;
  S := F.S; out := [];
  for e in F.essentials do
    orb := [ rec( E := e.E, A := e.A ) ];
    for f in orb do for a in GeneratorsOfGroup( F.aut_S.A ) do
      P := Image( a, f.E );
      if not ForAny( orb, r -> IsConjugate( S, r.E, P ) ) then
        b := GroupHomomorphismByImagesNC( f.E, P, GeneratorsOfGroup( f.E ), List( GeneratorsOfGroup( f.E ), t -> Image( a, t ) ) );
        Add( orb, rec( E := P, A := Group( List( GeneratorsOfGroup( f.A ), t -> InverseGeneralMapping( b ) * t * b ) ) ) );
      fi;
    od; od;
    Append( out, orb );
  od;
  return out;
end;
PG_StabS := function( F, x )    # generators of the stabiliser of x in Aut_F(S), by Schreier's lemma, and the order of its image in Out_F(S)
  local S, gens, pts, reps, i, a, y, k, out, hom, V, pc, mats, p;
  S := F.S; p := F.p; gens := GeneratorsOfGroup( F.aut_S.A ); pts := [ x ]; reps := [ IdentityMapping( S ) ]; out := []; i := 1;
  while i <= Length( pts ) do
    for a in gens do
      y := Image( a, pts[i] ); k := Position( pts, y );
      if k = fail then Add( pts, y ); Add( reps, reps[i] * a ); else Add( out, reps[i] * a * InverseGeneralMapping( reps[k] ) ); fi;
    od;
    i := i + 1;
  od;
  # Out_F(S) has order prime to p, so it acts faithfully on S/Phi(S)
  hom := NaturalHomomorphismByNormalSubgroup( S, FrattiniSubgroup( S ) ); V := Image( hom ); pc := Pcgs( V );
  mats := List( out, a -> List( pc, v -> ExponentsOfPcElement( pc, Image( hom, Image( a, PreImagesRepresentative( hom, v ) ) ) ) * One( GF( p ) ) ) );
  return rec( gens := out, out := Size( Group( mats, IdentityMat( Length( pc ), GF( p ) ) ) ) );
end;
PG_Test := function( id )
  local F, S, p, Zs, xs, res, A, x, X, T, all, E, e, Y, H, hom, pts, G, inn, orb, C, K, L, a, h, autT, gens, cand, g, t, out, d, big, seen, i, y, new, ncl, c, known, Q, reps, pc, n, els, pw, num, at, cls, q, root, join, k, gE, gG, pos, maps, st;
  F := SmallFusionSystem( id ); S := F.S; p := F.p; Zs := Centre( S );
  if ForAny( F.essentials, e -> not IsAbelian( e.E ) and Size( e.E ) > p^3 ) then return rec( id := id, skip := true ); fi;
  # the F-classes of elements of order p: numbers for the elements, orbits under S, then joined by the maps of F
  xs := [];
  if ForAny( MaximalSubgroups( S ), IsAbelian ) then       # then only the X in Z(S) have centralisers that are not abelian
    for x in Zs do if Order( x ) = p and not ForAny( xs, X -> x in X ) then Add( xs, Subgroup( S, [ x ] ) ); fi; od;
  else
  pc := Pcgs( S ); n := Length( pc ); els := Filtered( AsList( S ), x -> Order( x ) = p );
  pw := List( [ 1 .. n ], i -> p^(n-i) ); num := x -> ExponentsOfPcElement( pc, x ) * pw + 1;
  at := 0 * [ 1 .. Size( S ) ]; cls := []; q := [];
  for x in els do
    if at[ num( x ) ] <> 0 then continue; fi;
    q := [ x ]; Add( cls, 0 ); at[ num( x ) ] := Length( cls ); i := 1;
    while i <= Length( q ) do
      for g in pc do y := q[i]^g; t := num( y ); if at[t] = 0 then at[t] := Length( cls ); Add( q, y ); fi; od; i := i + 1;
    od;
    cls[ Length( cls ) ] := rec( x := x, len := Length( q ), up := Length( cls ) );
  od;
  root := function( k ) while cls[k].up <> k do k := cls[k].up; od; return k; end;
  join := function( a, b ) a := root( a ); b := root( b ); if a <> b then if cls[a].len <= cls[b].len then cls[b].up := a; else cls[a].up := b; fi; fi; end;
  for k in [ 1 .. Length( cls ) ] do
    x := cls[k].x; join( k, at[ num( x^PrimitiveRootMod( p ) ) ] );
    for a in GeneratorsOfGroup( F.aut_S.A ) do join( k, at[ num( Image( a, x ) ) ] ); od;
  od;
  for e in F.essentials do for x in e.E do if Order( x ) = p then
    for a in GeneratorsOfGroup( e.A ) do join( at[ num( x ) ], at[ num( Image( a, x ) ) ] ); od;
  fi; od; od;
  for k in [ 1 .. Length( cls ) ] do if cls[k].up = k then
    T := Centralizer( S, cls[k].x );
    if T = S or not IsAbelian( T ) then Add( xs, Subgroup( S, [ cls[k].x ] ) ); fi;
  fi; od;
  fi;
  all := PG_All( F ); res := []; ncl := 0;
  for X in xs do
    T := Centralizer( S, X ); x := X.1;
    ncl := ncl + 1;
    # the essential subgroups of C_F(X): pairs [ P, generators of Aut_C(P) ]
    C := [];
    for e in all do
      known := [];
      for g in RightTransversal( S, Normalizer( S, e.E ) ) do
        Y := x^(g^-1);
        if T = S and known <> [] then           # the same for every conjugate, and the core below is made normal in S
          if known[1] <> fail then Add( C, rec( P := e.E^g, out := known[1], maps := [] ) ); fi;
          continue;
        fi;
        if not Y in e.E or not ForAll( GeneratorsOfGroup( e.E ), t -> Comm( t, Y ) = One( S ) ) then if T = S then break; fi; continue; fi;
        Add( known, fail );
        # Aut_F(E) as permutations of the elements in the orbits of a generating set and Y, then the stabiliser of Y
        gE := AsList( Pcgs( e.E ) ); pts := Set( Concatenation( Orbits( e.A, Concatenation( [ Y ], gE ), PG_Act ) ) );
        G := Stabilizer( Group( List( GeneratorsOfGroup( e.A ), a -> Permutation( a, pts, PG_Act ) ), () ), PositionSorted( pts, Y ) );
        if Size( G ) mod p <> 0 then continue; fi;
        gG := GeneratorsOfGroup( G ); pos := List( gE, t -> PositionSorted( pts, t ) );
        maps := List( gG, h -> List( pos, i -> pts[i^h] ) );
        inn := Subgroup( G, List( GeneratorsOfGroup( e.E ), t -> Permutation( ConjugatorAutomorphism( e.E, t ), pts, PG_Act ) ) );
        if Size( inn ) > 1 then
          G := G / inn;
        fi;
        if PG_Strong( G, p ) then
          known[1] := Size( G );
          Add( C, rec( P := e.E^g, out := Size( G ), maps := List( maps, im -> GroupHomomorphismByImagesNC( e.E^g, e.E^g, List( gE, t -> t^g ), List( im, t -> t^g ) ) ) ) );
        fi;
      od;
    od;
    if C = [] then continue; fi;
    if T = S then st := PG_StabS( F, x ); autT := Concatenation( st.gens, List( GeneratorsOfGroup( S ), t -> ConjugatorAutomorphism( S, t ) ) );
    else autT := List( GeneratorsOfGroup( T ), t -> ConjugatorAutomorphism( S, t ) ); fi;       # enough for the core to be an upper bound
    K := Intersection( List( C, c -> c.P ) );
    repeat
      L := K;
      for c in C do for a in c.maps do K := Intersection( K, Image( a, K ) ); od; od;
      for a in autT do K := Intersection( K, Image( a, K ) ); od;
    until K = L;
    d := rec( T := Size( T ), core := Size( K ), constrained := IsSubset( K, Centralizer( T, K ) ),
              ess := Collected( List( C, c -> [ Size( c.P ), IsAbelian( c.P ), c.out ] ) ) );
    d.exact := T = S;
    if not d.constrained then
      d.central := IsCentral( T, K ) and ForAll( C, c -> ForAll( c.maps, a -> ForAll( GeneratorsOfGroup( K ), k -> Image( a, k ) = k ) ) ) and ( T < S or ForAll( autT, a -> ForAll( GeneratorsOfGroup( K ), k -> Image( a, k ) = k ) ) );
      Q := T / K; d.quotient := Size( Q );
      if Size( Q ) in [ 3^4, 3^5, 3^6, 5^3, 5^4, 5^5, 7^3, 7^4 ] then d.id := IdGroup( Q ); fi;
      # up to conjugation in T and by Aut_C(T), which is known if T = S
      reps := []; for c in C do if not ForAny( reps, r -> ForAny( r.orb, P -> Size( P ) = Size( c.P ) and IsConjugate( T, P, c.P ) ) ) then
        c.orb := [ c.P ]; if T = S then for y in c.orb do for a in st.gens do g := Image( a, y ); if not ForAny( c.orb, P -> IsConjugate( T, P, g ) ) then Add( c.orb, g ); fi; od; od; fi;
        Add( reps, c ); fi; od;
      d.classes := Collected( List( reps, c -> [ Size( c.P ) / Size( K ), c.out ] ) );
      L := DerivedSubgroup( T );
      for c in C do L := ClosureGroup( L, Concatenation( List( c.maps, a -> List( GeneratorsOfGroup( c.P ), y -> y^-1 * Image( a, y ) ) ) ) ); od;
      if T = S then for a in autT do L := ClosureGroup( L, List( GeneratorsOfGroup( T ), y -> y^-1 * Image( a, y ) ) ); od; fi;
      d.focal := Size( ClosureGroup( L, K ) ) / Size( K ); d.exponent := Exponent( Q ); d.abelianmax := Number( MaximalSubgroups( Q ), IsAbelian ); d.class := NilpotencyClassOfGroup( Q );
    fi;
    if T = S then d.outS := st.out; fi;
    Add( res, d );
  od;
  return rec( id := id, classes := ncl, char := ForAll( res, d -> d.constrained ), bad := Filtered( res, d -> not d.constrained ), soft := Number( res, d -> d.constrained ) );
end;
for id in IDS do Print( PG_Test( id ), "\n" ); od;
