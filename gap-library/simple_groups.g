# Builds the fusion systems of 27 simple groups, and of 5 extensions of them by an automorphism of order 3, on 2-groups of order
# 2^11 to 2^13: 2048.59 to 2048.65, 4096.118 to 4096.135, 8192.192 to 8192.197 and 8192.200. Six more are in large_simple_groups.g.
#
#   gap> Read( "gap-library/simple_groups.g" );
#   gap> SimpleGroupLines( "PSL(5,5)" );                     prints a line for groups.jsonl, and one for each fusion system
#   gap> SimpleGroupLines( "POmega+(8,3)" );                 about 18 minutes, because it looks for an automorphism: see below
#
# "PSp(6,7)", "POmega(7,7)" and "PSL(3,193)" take 13 to 30 minutes.
#
# The names are the components of SimpleGroupData, and "D11" to "D13" and "SD11" to "SD13":
#
# - D_n and SD_n: PSL2(q) and PSL3(q) on the dihedral and the semidihedral group of order 2^n. They are given by their essential
#   subgroups, as in named.g. Each is the only reduced fusion system on its group, by Propositions 4.3 and 4.4 of Andersen, Oliver
#   and Ventura (arXiv:1009.0622).
# - The others are computed from the finite group. Groups of index 3 over the simple group are done on the same S.
# - POmega+(8,3).3, which is 4096.133, is made from the fusion system F of POmega+(8,3) instead, by adding an automorphism a of S of
#   order 3 that maps F to itself. |Aut(S)| = 2^20 * 3, so all subgroups of order 3 in the group of outer automorphisms of S that
#   preserve F are conjugate, and up to isomorphism there is one extension of this kind. The one of the finite group is like this, so
#   it is the same. G. Stroth uses the same argument in Proposition 6.3 of arXiv:2604.20315, a preprint that finds all four fusion
#   systems with O_2(F) = 1 on this S: 4096.130 to 4096.133.
#
# PGL3(97) has the same fusion system as PSL3(97), so it gives no line of its own.
#
# The lines can differ from the stored ones, because GAP can choose other generators of S. POmega+(8,2) has the same S as
# POmega+(8,3), and was moved to the generators of that one.
#
# Two checks, which were run for the groups that are computed from the finite group:
#   FusedElementClasses( F )     the classes of elements of S under F, from the automisers alone. There have to be as many as classes of
#                                elements of 2-power order in the finite group.
#   MissedEssentials( G, F )     GroupFusionSystem leaves out candidates for essential subgroups that are not fully normalized. This
#                                tests all of them in G, and returns those that are essential and not conjugate to a listed one.
#
# Needs the packages FusionSystems and FusionConstructions, and the libraries of primitive groups.

Read( Concatenation( INPUT_FILENAME(){ [ 1 .. Length( INPUT_FILENAME() ) - Length( "simple_groups.g" ) ] }, "read.g" ) );
Read( Concatenation( FSL_Dir, "write.g" ) );
if LoadPackage( "FusionConstructions", false ) <> true then Error( "the package FusionConstructions is needed" ); fi;

# G on the 1-spaces of the singular vectors, for G = Omega(e,d,q) without -1
OnSingularPoints := function( e, d, q )
  local G, Q, v, orb, H;
  G := Omega( e, d, q ); Q := InvariantQuadraticForm( G ).matrix;
  repeat v := Random( GF( q )^d ); until not IsZero( v ) and IsZero( v * Q * v );
  orb := Orbit( G, NormedRowVector( v ), OnLines ); H := Group( List( GeneratorsOfGroup( G ), g -> Permutation( g, orb, OnLines ) ) );
  SetSize( H, Size( G ) ); return H;
end;

SimpleGroupData := rec();      # name -> function that returns G, or [ G, an extension of G of index 3 ]
CallFuncList( function()
  local primitive, extended, name;
  primitive := function( degree, size ) return First( AllPrimitiveGroups( NrMovedPoints, degree ), G -> Size( G ) = size ); end;
  extended := A -> [ DerivedSubgroup( A ), A ];
  for name in [ [ 5, 5 ], [ 5, 7 ], [ 6, 3 ], [ 4, 4 ], [ 4, 17 ], [ 6, 5 ], [ 7, 3 ] ] do
    CallFuncList( function( n, q ) SimpleGroupData.( Concatenation( "PSL(", String( n ), ",", String( q ), ")" ) ) := function() return [ PSL( n, q ) ]; end; end, name );
  od;
  SimpleGroupData.( "PSL(3,97)" ) := function() return extended( PGL( 3, 97 ) ); end;
  SimpleGroupData.( "PSL(3,193)" ) := function() return [ PSL( 3, 193 ) ]; end;
  SimpleGroupData.( "PSp(6,7)" ) := function() return [ PSp( 6, 7 ) ]; end;
  SimpleGroupData.( "POmega(7,7)" ) := function() return [ OnSingularPoints( 0, 7, 7 ) ]; end;
  SimpleGroupData.( "PSL(3,16)" ) := function() return extended( PGL( 3, 16 ) ); end;
  SimpleGroupData.( "PSU(4,4)" ) := function() return [ PSU( 4, 4 ) ]; end;
  SimpleGroupData.( "2F4(2)'" ) := function() return [ primitive( 1600, 17971200 ) ]; end;
  SimpleGroupData.( "PSp(4,8)" ) := function() return extended( primitive( 585, 3 * 1056706560 ) ); end;
  SimpleGroupData.( "G2(4)" ) := function() return [ primitive( 416, 251596800 ) ]; end;
  SimpleGroupData.( "3D4(2)" ) := function() return extended( primitive( 819, 3 * 211341312 ) ); end;
  SimpleGroupData.( "POmega-(8,2)" ) := function() return [ primitive( 119, 197406720 ) ]; end;
  SimpleGroupData.( "POmega+(8,2)" ) := function() return extended( primitive( 1575, 3 * 174182400 ) ); end;
  SimpleGroupData.( "POmega+(8,3)" ) := function() return [ primitive( 1120, 4952179814400 ) ]; end;
  SimpleGroupData.( "Suz" ) := function() return [ primitive( 1782, 448345497600 ) ]; end;
end, [] );

# S as a line of groups.jsonl
SimpleGroupSylowLine := function( S, id )
  local g, n, exps, i, j, powers, commutators;
  g := Pcgs( S ); n := Length( g ); exps := x -> ExponentsOfPcElement( g, x ); powers := []; commutators := [];
  for i in [ 1 .. n ] do
    if g[i]^2 <> One( S ) then Add( powers, [ i, exps( g[i]^2 ) ] ); fi;
    for j in [ 1 .. i - 1 ] do if Comm( g[i], g[j] ) <> One( S ) then Add( commutators, [ i, j, exps( Comm( g[i], g[j] ) ) ] ); fi; od;
  od;
  return Concatenation( "{\"id\":\"", id, "\",\"p\":2,\"n\":", String( n ), ",\"powers\":", FSL_ToJson( powers ), ",\"commutators\":", FSL_ToJson( commutators ), "}" );
end;

# F as a line of the library. FSL_Line would write more generators than needed, and every S-class of essential subgroups.
SimpleGroupLine := function( F, id, group )
  local S, exps, fewer, part, images, Es, E, e, b;
  S := UnderlyingGroup( F ); exps := x -> ExponentsOfPcElement( Pcgs( S ), x );
  fewer := function( E, A )      # automorphisms that generate A with N_S(E), none of them superfluous
    local h, inner, B, res, a, m, k;
    h := NiceMonomorphism( A ); inner := List( GeneratorsOfGroup( Normalizer( S, E ) ), s -> Image( h, ConjugatorAutomorphism( E, s ) ) );
    B := Subgroup( Image( h ), inner ); res := [];
    for a in Concatenation( List( [ 1 .. 30 ], i -> PseudoRandom( Image( h ) ) ), GeneratorsOfGroup( Image( h ) ) ) do
      if Size( B ) = Size( A ) then break; fi;
      m := Order( a ); k := m; while IsEvenInt( k ) do k := k / 2; od;      # the part of odd order is enough if there is one
      if k > 1 then a := a ^ ( m / k ); fi;
      if not a in B then B := ClosureSubgroup( B, a ); Add( res, a ); fi;
    od;
    if Size( B ) <> Size( A ) then Error( "generators are missing" ); fi;
    for a in ShallowCopy( res ) do
      if Size( Subgroup( Image( h ), Concatenation( Filtered( res, x -> x <> a ), inner ) ) ) = Size( A ) then Remove( res, Position( res, a ) ); fi;
    od;
    return List( res, a -> PreImagesRepresentative( h, a ) );
  end;
  part := function( E, b, A ) return Concatenation( "\"order\":", String( Size( A ) ), ",\"automorphisms\":", FSL_ToJson( List( fewer( E, A ), a -> List( b, x -> exps( Image( a, x ) ) ) ) ) ); end;
  images := function( D )        # the images of D under Aut_F(S), up to S
    local L, H, a, K;
    L := [ D ];
    for H in L do for a in GeneratorsOfGroup( AutomizerOfS( F ) ) do K := Image( a, H ); if not ForAny( L, M -> IsConjugate( S, M, K ) ) then Add( L, K ); fi; od; od;
    return L;
  end;
  Es := [];
  for E in EssentialSubgroups( F ) do if not ForAny( Es, D -> Size( D ) = Size( E ) and ForAny( images( D ), H -> IsConjugate( S, H, E ) ) ) then Add( Es, E ); fi; od;
  SortBy( Es, Size ); e := [];
  for E in Es do b := AsList( CanonicalPcgs( InducedPcgs( Pcgs( S ), E ) ) ); Add( e, Concatenation( "{\"basis\":", FSL_ToJson( List( b, exps ) ), ",", part( E, b, AutF( F, E ) ), "}" ) ); od;
  return Concatenation( "{\"id\":\"", id, "\",\"found_by\":\"simple_groups.g\",\"group\":\"", group, "\",\"aut_S\":{", part( S, AsList( Pcgs( S ) ), AutomizerOfS( F ) ),
    "},\"essentials\":[", JoinStringsWithSeparator( e, "," ), "]}" );
end;

# The fusion system of PSL2(q) on the dihedral group of order 2^n, or of PSL3(q) on the semidihedral one
TwoEssentialClasses := function( n, semi )
  local f, a, b, S, g, k, E, A;
  f := FreeGroup( 2 ); a := f.1; b := f.2; k := 2^( n - 1 );
  if semi then S := f / [ a^2, b^k, b^a * b^( 1 - k / 2 ) ]; else S := f / [ a^2, b^k, b^a * b ]; fi;
  S := Image( IsomorphismPcGroup( S ) ); g := Filtered( AsList( S ), x -> Order( x ) = k )[1]; a := First( AsList( S ), x -> Order( x ) = 2 and not x in Group( g ) );
  if semi then E := Subgroup( S, [ g^( k / 4 ), a * g ] ); else E := Subgroup( S, [ g^( k / 2 ), a * g ] ); fi;
  E := [ Subgroup( S, [ g^( k / 2 ), a ] ), E ];
  A := Group( List( GeneratorsOfGroup( S ), x -> InnerAutomorphism( S, x ) ) );
  return FusionSystem( S, A, E, List( E, AutomorphismGroup ) );
end;

# The extension of F by an automorphism of S of order 3 that maps F to itself. The essential subgroups have to be normal in S.
ExtensionByTriality := function( F )
  local S, A, h, P, s, preserves, r, a, Es, x, map, maps;
  S := UnderlyingGroup( F ); A := AutomorphismGroup( S ); h := NiceMonomorphism( A ); P := Image( h ); s := SylowSubgroup( P, 3 );
  if Size( s ) <> 3 or not ForAll( EssentialSubgroups( F ), E -> IsNormal( S, E ) ) then Error( "this is only for the group of POmega+(8,3)" ); fi;
  preserves := a -> ForAll( GeneratorsOfGroup( AutomizerOfS( F ) ), b -> b ^ a in AutomizerOfS( F ) ) and
    ForAll( EssentialSubgroups( F ), E -> Image( a, E ) in EssentialSubgroups( F ) ) and
    ForAll( EssentialSubgroups( F ), E -> Size( AutF( F, Image( a, E ) ) ) = Size( AutF( F, E ) ) and ForAll( GeneratorsOfGroup( AutF( F, E ) ),
      b -> InverseGeneralMapping( RestrictedMapping( a, E ) ) * b * RestrictedMapping( a, E ) in AutF( F, Image( a, E ) ) ) );
  a := fail;
  for r in RightTransversal( P, Normalizer( P, s ) ) do      # there are 4096, and the search took 296 when it was first run
    a := PreImagesRepresentative( h, GeneratorsOfGroup( s ^ r )[1] ); if preserves( a ) then break; fi; a := fail;
  od;
  if a = fail then return fail; fi;
  Es := []; for x in EssentialSubgroups( F ) do if not Image( a, x ) in Es and not Image( a, Image( a, x ) ) in Es then Add( Es, x ); fi; od;
  map := function( E, m ) local b; b := AsList( CanonicalPcgs( InducedPcgs( Pcgs( S ), E ) ) ); return GroupHomomorphismByImagesNC( E, E, b, List( b, x -> Image( m, x ) ) ); end;
  maps := E -> List( Concatenation( GeneratorsOfGroup( AutF( F, E ) ), Filtered( [ a ], b -> Image( b, E ) = E ) ), m -> map( E, m ) );
  return FusionSystem( S, List( Concatenation( GeneratorsOfGroup( AutomizerOfS( F ) ), [ a ] ), m -> map( S, m ) ), Es, List( Es, maps ) );
end;

# The fusion systems of this name, on one S. Those of finite groups have F!.iso, from a Sylow subgroup of G to S.
SimpleGroupSystems := function( name )
  local L, G, S, F, H;
  if name in [ "D11", "D12", "D13" ] then return [ TwoEssentialClasses( Int( name{ [ 2, 3 ] } ), false ) ]; fi;
  if name in [ "SD11", "SD12", "SD13" ] then return [ TwoEssentialClasses( Int( name{ [ 3, 4 ] } ), true ) ]; fi;
  L := SimpleGroupData.( name )(); G := L[1]; S := SylowSubgroup( G, 2 ); F := GroupFusionSystem( G, S );
  if name = "POmega+(8,3)" then return [ F, ExtensionByTriality( F ) ]; fi;
  if Length( L ) = 1 then return [ F ]; fi;
  H := GroupFusionSystem( L[2], S, rec( pcgroup := F!.iso ) );      # the index is odd, so S is a Sylow subgroup of the extension too
  if Size( AutomizerOfS( H ) ) = Size( AutomizerOfS( F ) ) and ForAll( EssentialSubgroups( H ), E -> Size( AutF( F, E ) ) = Size( AutF( H, E ) ) ) then return [ F ]; fi;      # F is contained in H
  return [ F, H ];
end;

SimpleGroupLines := function( name )
  local L, k;
  L := SimpleGroupSystems( name ); Print( SimpleGroupSylowLine( UnderlyingGroup( L[1] ), name ), "\n" );
  for k in [ 1 .. Length( L ) ] do Print( SimpleGroupLine( L[k], Concatenation( name, " ", String( k ) ), name ), "\n" ); od;
end;

FusedElementClasses := function( F )
  local S, classes, number, parent, root, E, a, x, i, j;
  S := UnderlyingGroup( F ); classes := ConjugacyClasses( S ); parent := [ 1 .. Length( classes ) ]; number := NewDictionary( One( S ), true, S );
  for i in [ 1 .. Length( classes ) ] do for x in classes[i] do AddDictionary( number, x, i ); od; od;
  root := function( i ) while parent[i] <> i do i := parent[i]; od; return i; end;
  for E in Concatenation( [ S ], EssentialSubgroups( F ) ) do for a in GeneratorsOfGroup( AutF( F, E ) ) do for x in E do
    i := root( LookupDictionary( number, x ) ); j := root( LookupDictionary( number, Image( a, x ) ) );
    if i <> j then parent[ Maximum( i, j ) ] := Minimum( i, j ); fi;
  od; od; od;
  return List( Filtered( [ 1 .. Length( classes ) ], i -> parent[i] = i ), i -> Representative( classes[i] ) );
end;

# By a theorem of Gautam (arXiv:2607.24674), every essential subgroup is F-conjugate to one of CentralSeriesCentralizers( S )
MissedEssentials := function( G, F )
  local T, listed, U, V, N, K, missed;
  T := UnderlyingGroup( F ); listed := List( EssentialSubgroups( F ), E -> PreImage( F!.iso, E ) ); missed := [];
  for U in CentralSeriesCentralizers( T ) do
    if U = T or not FS_IsCentricIn( T, U ) then continue; fi;
    V := PreImage( F!.iso, U ); N := Normalizer( G, V ); K := Centralizer( G, V );
    if FS_PPart( Size( K ), 2 ) <> Size( Center( V ) ) or FS_PPart( Size( N ), 2 ) = Size( V ) then continue; fi;
    if FS_HasStronglyPEmbeddedSubgroupMod( N, ClosureGroup( V, K ), 2 ) and not ForAny( listed, E -> Size( E ) = Size( V ) and IsConjugate( G, E, V ) ) then Add( missed, U ); fi;
  od;
  return missed;
end;
