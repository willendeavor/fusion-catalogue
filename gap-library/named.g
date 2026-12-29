# Builds the systems 512.50 to 512.54, 1024.20 to 1024.23, 4096.116 and 4096.117 from finite groups that have them, or from
# their essential subgroups, and prints their lines for systems/*.jsonl.
#
#   gap> Read( "gap-library/named.g" );
#   gap> NamedSystemLines();
#
# Those of order 2^9 are the systems in Theorem 6.1 of K. Andersen, B. Oliver and J. Ventura, "Reduced fusion systems over
# 2-groups of small order" (arXiv:1606.05059), that are not in the Magma library, and one more:
#
#   512.50    PSL2(q), q = +-511 mod 1024, on the dihedral group 512.u17
#   512.51    PSL3(q), q = 127 mod 256, on the semidihedral group 512.u18
#   512.52    HS, on 512.u19, which is SmallGroup(512, 60329)
#   512.53    O'N, on 512.u20, which is SmallGroup(512, 58362)
#   512.54    PSL2(7) wr C3, on 512.u21, which is D8 x D8 x D8. It is almost reduced but not reduced, so it is not in the theorem
#
# Those of order 2^10 are the ones in Theorem 4.1 of D. Burrell, P. Gautam, J. Lynd and M. van Beek, "Fusion systems on
# groups of order 2^10" (arXiv:2612.12978), that are not in the Magma library:
#
#   1024.20   PSL2(q), q = +-1023 mod 2048, on the dihedral group 1024.u15
#   1024.21   PSL3(q), q = 255 mod 512, on the semidihedral group 1024.u16
#   1024.22   M24, and 1024.23   He, on the group 1024.u13 of PSL5(2), which is 1024.17
#
# Two of order 2^12 are like 512.54:
#
#   4096.116  PSL2(17) wr C3, on 4096.u2, which is D16 x D16 x D16
#   4096.117  PSL3(3) wr C3, on 4096.u3, which is SD16 x SD16 x SD16
#
# They are built from 16.1 and 16.3, the fusion systems of PSL2(17) and PSL3(3), because the groups are large.
#
# Those of PSL2(q) and PSL3(q) are given by their essential subgroups, because the smallest groups are large: both classes
# of C2^2 in the dihedral group, and the class of C2^2 and that of Q8 in the semidihedral group, with all of Aut(E). That is
# the only reduced system on each group, by Propositions 4.3 and 4.4 of Andersen, Oliver and Ventura (arXiv:1009.0622).
# The one of O'N is the only almost reduced system that a complete search finds on its group. By the theorem it is that of O'N.
#
# The lines can differ from the stored ones, because GAP can choose another isomorphism between the groups. The systems are
# isomorphic to the stored ones.
#
# Needs the package FusionSystems of C. Parker and J. Semeraro, and the library of primitive groups for HS and He.

Read( Concatenation( INPUT_FILENAME(){ [ 1 .. Length( INPUT_FILENAME() ) - Length( "named.g" ) ] }, "read.g" ) );
Read( Concatenation( FSL_Dir, "write.g" ) );
for name in [ "transgrp", "primgrp", "ctbllib", "smallgrp" ] do LoadPackage( name, false ); od;
if LoadPackage( "FusionSystems", false ) <> true then Error( "the package FusionSystems is needed" ); fi;

# F as a line of the library. iso is an isomorphism from its group to SmallFusionGroup( group ).
NamedSystemLine := function( id, group, F, iso )
  local S, exps, list, part, json, Es, E;
  S := SmallFusionGroup( group );
  json := function( x )
    if IsList( x ) then return Concatenation( "[", JoinStringsWithSeparator( List( x, json ), "," ), "]" ); fi;
    return String( x );
  end;
  exps := x -> ExponentsOfPcElement( Pcgs( S ), x );
  part := function( E, A )      # A acts on E, a subgroup of the group of F
    local basis, maps, inner, a, B;
    basis := AsList( CanonicalPcgs( InducedPcgs( Pcgs( S ), Image( iso, E ) ) ) );
    # generators of A that are not already given by N_S(E) and the ones before them
    maps := []; inner := List( GeneratorsOfGroup( Normalizer( UnderlyingGroup( F ), E ) ), g -> ConjugatorAutomorphism( E, g ) );
    B := Group( inner, IdentityMapping( E ) );
    for a in GeneratorsOfGroup( A ) do
      if not a in B then Add( maps, a ); B := Group( Concatenation( inner, maps ), IdentityMapping( E ) ); fi;
    od;
    return [ basis, Concatenation( "\"order\":", String( Size( A ) ), ",\"automorphisms\":", json( List( maps,
             a -> List( basis, x -> exps( Image( iso, Image( a, PreImagesRepresentative( iso, x ) ) ) ) ) ) ) ) ];
  end;
  # One essential subgroup for each class. Aut_F(S) can fuse some that are not conjugate in S.
  Es := [];
  for E in EssentialSubgroups( F ) do
    if not ForAny( Es, D -> ForAny( AutomizerOfS( F ), a -> Image( a, D ) = E ) ) then Add( Es, E ); fi;
  od;
  list := List( Es, E -> part( E, AutF( F, E ) ) );
  SortBy( list, x -> [ Length( x[1] ), x[2] ] );
  return Concatenation( "{\"id\":\"", id, "\",\"found_by\":\"named.g\",\"group\":\"", group, "\",\"aut_S\":{", part( UnderlyingGroup( F ), AutomizerOfS( F ) )[2],
    "},\"essentials\":[", JoinStringsWithSeparator( List( list, x -> Concatenation( "{\"basis\":", json( List( x[1], exps ) ), ",", x[2], "}" ) ), "," ), "]}" );
end;

# The system on S with Aut_F(S) = Inn(S) and Aut_F(E) = Aut(E) for these subgroups E
FullAutomisers := function( S, Es )
  return FusionSystem( S, Group( List( GeneratorsOfGroup( S ), g -> InnerAutomorphism( S, g ) ) ), Es, List( Es, AutomorphismGroup ) );
end;

NamedSystems := function()
  local cyclic, group, primitive, S, L;
  # For a dihedral or semidihedral group: g[2] has index 2, and g[1] is an involution outside of <g[2]>
  cyclic := function( id, name, semi )
    local S, g, n, E;
    S := SmallFusionGroup( name ); g := Pcgs( S ); n := Length( g );
    if semi then E := Subgroup( S, [ g[n-1], g[1] * g[2] ] ); else E := Subgroup( S, [ g[n], g[1] * g[2] ] ); fi;
    return [ id, name, FullAutomisers( S, [ Subgroup( S, [ g[n], g[1] ] ), E ] ), IdentityMapping( S ) ];
  end;
  group := function( id, name, G )
    local F;
    F := GroupFusionSystem( G, 2 );
    return [ id, name, F, IsomorphismGroups( UnderlyingGroup( F ), SmallFusionGroup( name ) ) ];
  end;
  primitive := function( degree, size ) return First( AllPrimitiveGroups( NrMovedPoints, degree ), G -> Size( G ) = size ); end;
  S := SmallFusionGroup( "512.u20" ); L := AllFusionSystems( S );
  if Length( L ) <> 1 then Error( "there should be one fusion system on the group of O'N" ); fi;
  return [ cyclic( "512.50", "512.u17", false ), cyclic( "512.51", "512.u18", true ),
    group( "512.52", "512.u19", primitive( 100, 44352000 ) ), [ "512.53", "512.u20", L[1], IdentityMapping( S ) ],
    group( "512.54", "512.u21", WreathProduct( PSL( 2, 7 ), Group( (1,2,3) ) ) ),
    cyclic( "1024.20", "1024.u15", false ), cyclic( "1024.21", "1024.u16", true ),
    group( "1024.22", "1024.u13", MathieuGroup( 24 ) ), group( "1024.23", "1024.u13", primitive( 2058, 4030387200 ) ) ];
end;

# The fusion system of G wr C3 from that of G, on the group name, whose generators are those of three copies of S
WreathC3 := function( id, name )
  local F, W, S, g, k, copy, move, classes, auts, e, T, E, gens, a;
  F := SmallFusionSystem( id ); S := F.S; W := SmallFusionGroup( name ); g := AsList( Pcgs( W ) ); k := Length( Pcgs( S ) );
  if F.aut_S.order <> Size( S ) / Size( Center( S ) ) then Error( "Out_F(S) has to be trivial" ); fi;
  copy := GroupHomomorphismByImages( S, W, AsList( Pcgs( S ) ), g{ [ 1 .. k ] } );
  move := GroupHomomorphismByImages( W, W, g, Concatenation( g{ [ k + 1 .. 3 * k ] }, g{ [ 1 .. k ] } ) );
  T := g{ [ k + 1 .. 3 * k ] }; classes := []; auts := [];
  for e in F.essentials do
    gens := GeneratorsOfGroup( e.E ); E := Subgroup( W, Concatenation( List( gens, x -> Image( copy, x ) ), T ) );
    Add( classes, E );
    # the automorphisms of the subgroup in the first copy, and conjugation by the normaliser in W
    a := List( GeneratorsOfGroup( AutF( AsFusionSystem( F ), e.E ) ), b -> GroupHomomorphismByImages( E, E, Concatenation( List( gens, x -> Image( copy, x ) ), T ),
      Concatenation( List( gens, x -> Image( copy, Image( b, x ) ) ), T ) ) );
    Add( auts, Concatenation( a, List( GeneratorsOfGroup( Normalizer( W, E ) ), x -> ConjugatorAutomorphism( E, x ) ) ) );
  od;
  return FusionSystem( W, Concatenation( [ move ], List( GeneratorsOfGroup( W ), x -> ConjugatorAutomorphism( W, x ) ) ), classes, auts );
end;

NamedSystemLines := function()
  local x;
  for x in NamedSystems() do Print( NamedSystemLine( x[1], x[2], x[3], x[4] ), "\n" ); od;
  for x in [ [ "4096.116", "16.1", "4096.u2" ], [ "4096.117", "16.3", "4096.u3" ] ] do
    Print( ReplacedString( FSL_Line( WreathC3( x[2], x[3] ), x[1], x[3] ), ",\"group\":", ",\"found_by\":\"named.g\",\"group\":" ), "\n" );
  od;
end;
