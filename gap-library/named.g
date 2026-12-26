# Builds the four systems 1024.20 to 1024.23 from finite groups that have them, and prints their lines for systems/1024.jsonl.
#
#   gap> Read( "gap-library/named.g" );
#   gap> NamedSystemLines();
#
# They are the systems in Theorem 4.1 of D. Burrell, P. Gautam, J. Lynd and M. van Beek, "Fusion systems on groups of
# order 2^10" (arXiv:2612.12978), that are not in the Magma library:
#
#   1024.20   PSL2(q), q = +-1023 mod 2048, on the dihedral group 1024.u15
#   1024.21   PSL3(q), q = 255 mod 512, on the semidihedral group 1024.u16
#   1024.22   M24, and 1024.23   He, on the group 1024.u13 of PSL5(2), which is 1024.17
#
# The first two are given by their essential subgroups, because the groups PSL2(5119) and PSL3(1279) are large: both
# classes of C2^2 in the dihedral group, and the class of C2^2 and that of Q8 in the semidihedral group, with all of Aut(E).
# That is the only reduced system on each group, by Propositions 4.3 and 4.4 of Andersen, Oliver and Ventura (arXiv:1009.0622).
#
# The lines for M24 and He can differ from the stored ones, because GAP can choose another isomorphism between the groups.
# The systems are isomorphic to the stored ones.
#
# Needs the package FusionSystems of C. Parker and J. Semeraro, and the library of primitive groups for He.

Read( Concatenation( INPUT_FILENAME(){ [ 1 .. Length( INPUT_FILENAME() ) - Length( "named.g" ) ] }, "read.g" ) );
for name in [ "transgrp", "primgrp", "ctbllib", "smallgrp" ] do LoadPackage( name, false ); od;
if LoadPackage( "FusionSystems", false ) <> true then Error( "the package FusionSystems is needed" ); fi;

# F as a line of the library. iso is an isomorphism from its group to SmallFusionGroup( group ).
NamedSystemLine := function( id, group, F, iso )
  local S, exps, list, part, json;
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
  list := List( EssentialSubgroups( F ), E -> part( E, AutF( F, E ) ) );
  SortBy( list, x -> [ Length( x[1] ), x[2] ] );
  return Concatenation( "{\"id\":\"", id, "\",\"found_by\":\"named.g\",\"group\":\"", group, "\",\"aut_S\":{", part( UnderlyingGroup( F ), AutomizerOfS( F ) )[2],
    "},\"essentials\":[", JoinStringsWithSeparator( List( list, x -> Concatenation( "{\"basis\":", json( List( x[1], exps ) ), ",", x[2], "}" ) ), "," ), "]}" );
end;

# The system on S with Aut_F(S) = Inn(S) and Aut_F(E) = Aut(E) for these subgroups E
FullAutomisers := function( S, Es )
  return FusionSystem( S, Group( List( GeneratorsOfGroup( S ), g -> InnerAutomorphism( S, g ) ) ), Es, List( Es, AutomorphismGroup ) );
end;

NamedSystems := function()
  local S, g, D, SD, T, He, L, i, F, iso;
  # In both groups g[2] has order 512 and g[1] is an involution outside of <g[2]>
  S := SmallFusionGroup( "1024.u15" ); g := Pcgs( S );
  D := FullAutomisers( S, [ Subgroup( S, [ g[10], g[1] ] ), Subgroup( S, [ g[10], g[1] * g[2] ] ) ] );
  T := SmallFusionGroup( "1024.u16" ); g := Pcgs( T );
  SD := FullAutomisers( T, [ Subgroup( T, [ g[10], g[1] ] ), Subgroup( T, [ g[9], g[1] * g[2] ] ) ] );
  L := [ [ "1024.20", "1024.u15", D, IdentityMapping( S ) ], [ "1024.21", "1024.u16", SD, IdentityMapping( T ) ] ];
  He := First( AllPrimitiveGroups( NrMovedPoints, 2058 ), G -> Size( G ) = 4030387200 );
  for i in [ 1, 2 ] do
    F := GroupFusionSystem( [ MathieuGroup( 24 ), He ][i], 2 );
    iso := IsomorphismGroups( UnderlyingGroup( F ), SmallFusionGroup( "1024.u13" ) );
    Add( L, [ [ "1024.22", "1024.23" ][i], "1024.u13", F, iso ] );
  od;
  return L;
end;

NamedSystemLines := function()
  local x;
  for x in NamedSystems() do Print( NamedSystemLine( x[1], x[2], x[3], x[4] ), "\n" ); od;
end;
