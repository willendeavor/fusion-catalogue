# DRAFT: rewriting systems onto one copy of S, and testing two systems for isomorphism.

# F, moved to T along the isomorphism iso, as data in the format of convert.py
FS_Move := function( F, T, iso )
  local pcgs, exps, part, d;
  pcgs := Pcgs( T ); exps := x -> ExponentsOfPcElement( pcgs, x );
  part := function( e )
    local E, basis, src, f;
    E := Image( iso, e.E );
    basis := AsList( CanonicalPcgs( InducedPcgs( pcgs, E ) ) );
    src := List( basis, b -> PreImagesRepresentative( iso, b ) );
    f := List( e.images, im -> GroupHomomorphismByImages( e.E, e.E, e.basis, im ) );
    return rec( basis := List( basis, exps ), order := e.order,
                automorphisms := List( f, a -> List( src, x -> exps( Image( iso, Image( a, x ) ) ) ) ) );
  end;
  d := part( F.aut_S ); Unbind( d.basis );
  return rec( id := F.id, p := F.p, n := Length( pcgs ), aut_S := d, essentials := List( F.essentials, part ) );
end;

# The relations of T, as in convert.py
FS_GroupData := function( T, p )
  local g, n, exps, pairs, i, j;
  g := AsList( Pcgs( T ) ); n := Length( g ); exps := x -> ExponentsOfPcElement( Pcgs( T ), x );
  pairs := []; for i in [1..n] do for j in [1..i-1] do Add( pairs, [ i, j, exps( Comm( g[i], g[j] ) ) ] ); od; od;
  return rec( powers := Filtered( List( [1..n], i -> [ i, exps( g[i]^p ) ] ), x -> not IsZero( x[2] ) ),
              commutators := Filtered( pairs, x -> not IsZero( x[3] ) ) );
end;

# Everything about S that the isomorphism test needs: Aut(S) acting on the elements of S
FS_Frame := function( T )
  local A, els, perm, gens;
  A := AutomorphismGroup( T ); els := AsSSortedList( T );
  perm := a -> PermList( List( els, x -> PositionSorted( els, x^a ) ) );
  gens := List( GeneratorsOfGroup( A ), perm );
  gens := Group( gens, () ); SetSize( gens, Size( A ) );
  return rec( T := T, A := gens, els := els );
end;

# A system on that S, as permutations of its elements
FS_OnFrame := function( frame, F )
  local els, part, r, l;
  els := frame.els;
  part := function( e )
    local set, act, gens, G, x, l;
    set := Set( List( AsSSortedList( e.E ), x -> PositionSorted( els, x ) ) );
    act := function( f ) l := [1..Length( els )]; for x in set do l[x] := PositionSorted( els, Image( f, els[x] ) ); od; return PermList( l ); end;
    gens := List( e.images, im -> act( GroupHomomorphismByImages( e.E, e.E, e.basis, im ) ) );
    Append( gens, List( GeneratorsOfGroup( Normalizer( frame.T, e.E ) ), g -> act( ConjugatorAutomorphism( e.E, g ) ) ) );
    G := Group( gens, () );
    if Size( G ) <> e.order then Error( F.id, ": wrong order" ); fi;
    return rec( set := set, G := G );
  end;
  r := rec( id := F.id, S := part( F.aut_S ).G, essentials := List( F.essentials, part ) );
  # Isomorphic systems have equal keys. Orbits are cheap, and spare most of the searches below.
  l := e -> Collected( List( Orbits( e.G, e.set ), Length ) );
  r.key := [ Size( r.S ), Collected( List( Orbits( r.S, [1..Length( els )] ), Length ) ),
             SortedList( List( r.essentials, e -> [ Length( e.set ), Size( e.G ), l( e ),
                                                   Length( Orbit( r.S, e.set, OnSets ) ) ] ) ) ];
  return r;
end;

# Is there an automorphism of S that takes F1 to F2?
FS_Isomorphic := function( frame, F1, F2 )
  local c, N, t, m, fits;
  if F1.key <> F2.key then return false; fi;
  c := RepresentativeAction( frame.A, F1.S, F2.S );
  if c = fail then return false; fi;
  fits := e1 -> ForAny( F2.essentials, function( e2 )
    local b, x;
    if Length( e1.set ) <> Length( e2.set ) or Size( e1.G ) <> Size( e2.G ) then return false; fi;
    b := RepresentativeAction( F2.S, OnSets( e1.set, m ), e2.set, OnSets );
    if b = fail then return false; fi;
    x := m * b;
    return ForAll( GeneratorsOfGroup( e1.G ), g -> g^x in e2.G );
  end );
  N := Normalizer( frame.A, F2.S );
  for t in RightTransversal( N, F2.S ) do
    m := c * t;
    if ForAll( F1.essentials, fits ) then return true; fi;
  od;
  return false;
end;
