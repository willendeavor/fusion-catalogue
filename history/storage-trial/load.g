# DRAFT: reads the plain data format of convert.py into GAP 4.11 or later, and checks each system as it is loaded.

for name in [ "json", "autpgrp" ] do LoadPackage( name, false ); od;

# S on the generators g_1, ..., g_n of the file
FS_Group := function( p, n, data )
  local F, x, word, rels, i, j, C, r;
  F := FreeGroup( IsSyllableWordsFamily, n, "g" );
  x := GeneratorsOfGroup( F );
  C := SingleCollector( F, List( [1..n], i -> p ) );
  word := v -> Product( [1..n], i -> x[i]^v[i], One( F ) );
  for r in data.powers do SetPower( C, r[1], word( r[2] ) ); od;
  # g_i^g_j = g_i * [g_i, g_j]
  for r in data.commutators do SetConjugate( C, r[1], r[2], x[r[1]] * word( r[3] ) ); od;
  return GroupByRws( C );
end;

# The automorphisms with these images of basis, together with the action of N_S(E). Fails if the data is inconsistent.
FS_Automiser := function( id, S, basis, images, order )
  local E, gens, A;
  E := Subgroup( S, basis );
  gens := List( images, im -> GroupHomomorphismByImages( E, E, basis, im ) );
  if fail in gens or not ForAll( gens, IsBijective ) then
    Error( id, ": a stored map is not an automorphism" );
  fi;
  Append( gens, List( GeneratorsOfGroup( Normalizer( S, E ) ), g -> ConjugatorAutomorphism( E, g ) ) );
  A := Group( gens );
  SetIsGroupOfAutomorphismsFiniteGroup( A, true );
  if Size( A ) <> order then
    Error( id, ": the automiser of order ", Size( A ), " should have order ", order );
  fi;
  return rec( E := E, basis := basis, images := images, order := order, A := A );
end;

# The system described by d on the group S, whose generators are those that d refers to
FS_LoadOn := function( d, S )
  local el, F, e, a;
  el := v -> PcElementByExponents( Pcgs( S ), v );
  F := rec( id := d.id, p := d.p, S := S, essentials := [] );
  F.aut_S := FS_Automiser( d.id, S, AsList( Pcgs( S ) ), List( d.aut_S.automorphisms, a -> List( a, el ) ), d.aut_S.order );
  for e in d.essentials do
    e := FS_Automiser( d.id, S, List( e.basis, el ), List( e.automorphisms, a -> List( a, el ) ), e.order );
    # Automorphisms of S that map E to itself must restrict into Aut_F(E): this is what exposed the damaged records
    for a in GeneratorsOfGroup( Stabilizer( F.aut_S.A, e.E, { H, a } -> Image( a, H ) ) ) do
      if not GroupHomomorphismByImages( e.E, e.E, e.basis, List( e.basis, b -> Image( a, b ) ) ) in e.A then Error( d.id, ": Aut_F(S) and Aut_F(E) do not agree" ); fi;
    od;
    Add( F.essentials, e );
  od;
  return F;
end;

# A record with its own copy of S
FS_Load := function( line )
  local d, S;
  d := JsonStringToGap( line );
  S := FS_Group( d.p, d.n, d.S );
  if Size( S ) <> d.p^d.n then Error( d.id, ": the relations are not consistent" ); fi;
  return FS_LoadOn( d, S );
end;
