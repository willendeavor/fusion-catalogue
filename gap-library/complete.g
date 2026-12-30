# Every saturated fusion system on a group of small order, not only the almost reduced ones, compared with the library.
#
#   gap> Read( "gap-library/complete.g" );
#   gap> FusionSystemsOnGroup( "16.3", "candidates/16.3.jsonl" );
#   gap> FactsLine( "16.10" );                # for tools/small_systems.py, once it is in the library
#
# The Magma library has almost no fusion systems on the nonabelian groups S with |S:Z(S)| = p^2 and |S| >= p^4. Until December 2025
# AllFusionSystems of the Magma package skipped those groups, which is right only for almost reduced fusion systems.
#
# The file gets the fusion systems with an essential subgroup that are not in the library, in its format. The numbers of
# fusion systems on the group are printed. Those without essential subgroups are only counted: they are given by the
# classes of p'-subgroups of Out(S), and CountWithoutEssentials counts these without a search.
#
# Needs the packages FusionSystems and FusionConstructions.

Read( Concatenation( INPUT_FILENAME(){ [ 1 .. Length( INPUT_FILENAME() ) - Length( "complete.g" ) ] }, "read.g" ) );
Read( Concatenation( FSL_Dir, "write.g" ) );
if LoadPackage( "FusionConstructions", false ) <> true then Error( "the package FusionConstructions is needed" ); fi;

# The line of groups.jsonl for SmallGroup( id ) on its own generators
SmallGroupLine := function( id )
  local n, G, g, k, exps, pow, com, i, j;
  n := List( SplitString( id, "." ), Int ); G := SmallGroup( n[1], n[2] ); g := Pcgs( G ); k := Length( g );
  exps := x -> ExponentsOfPcElement( g, x ); pow := []; com := [];
  if Set( RelativeOrders( g ) ) <> [ PrimePGroup( G ) ] then Error( "the generators do not have order p" ); fi;
  for i in [ 1 .. k ] do
    if g[i] ^ PrimePGroup( G ) <> One( G ) then Add( pow, [ i, exps( g[i] ^ PrimePGroup( G ) ) ] ); fi;
    for j in [ 1 .. i - 1 ] do if Comm( g[i], g[j] ) <> One( G ) then Add( com, [ i, j, exps( Comm( g[i], g[j] ) ) ] ); fi; od;
  od;
  return Concatenation( "{\"id\":\"", id, "\",\"p\":", String( PrimePGroup( G ) ), ",\"n\":", String( k ), ",\"powers\":", FSL_ToJson( pow ), ",\"commutators\":", FSL_ToJson( com ), "}" );
end;

# A direct factor: its ID, or the group and Out_F(S) if it has no essential subgroups
FactorName := function( R )
  local S, A, h, inner, id;
  S := UnderlyingGroup( R );
  if Length( EssentialSubgroups( R ) ) > 0 then
    id := IdFusionSystem( R );
    if id = fail then return "new"; fi;
    return id;
  fi;
  A := AutF( R, S ); h := NiceMonomorphism( A );
  inner := Image( h, Group( List( GeneratorsOfGroup( S ), s -> ConjugatorAutomorphism( S, s ) ), IdentityMapping( S ) ) );
  A := Image( h ) / inner;
  return [ StructureDescription( S ), IdGroup( S )[1], IdGroup( S )[2], StructureDescription( A ), Size( A ) ];
end;

# The exotic reduced fusion systems in tools/small_systems.py
FCT_Exotic := [ "81.2", "81.16", "81.21", "81.22", "343.8", "343.10", "625.2", "625.3", "625.4", "625.5", "625.6", "625.7", "625.8", "625.9",
                "625.10", "625.27", "2401.1", "2401.4", "3125.1", "3125.2", "3125.3", "3125.4", "3125.5", "3125.6", "3125.7", "3125.8", "3125.9",
                "3125.10", "3125.11", "3125.13", "3125.15", "3125.16", "3125.18", "3125.19", "3125.22", "3125.23", "3125.24", "3125.25", "3125.26",
                "3125.27", "3125.28", "3125.29", "3125.30", "3125.31", "3125.32", "3125.33", "3125.34", "3125.35", "3125.37", "3125.38", "3125.40",
                "3125.41", "3125.42", "3125.43", "3125.45", "3125.46", "3125.48", "3125.49", "3125.50", "3125.51", "3125.54", "3125.55", "3125.57" ];

# What tools/small_systems.py needs to know about a fusion system of the library, as a line of tools/small_systems.jsonl
FactsLine := function( id )
  local F, S, Q, red, reduction, factors, central, json;
  F := AsFusionSystem( SmallFusionSystem( id ) ); S := UnderlyingGroup( F ); Q := OpF( F );
  json := x -> ReplacedString( FSL_ToJson( x ), "\"\"", "\"" );
  if IsSubset( Q, Centralizer( S, Q ) ) then reduction := "constrained";
  else
    red := ReductionOfFusionSystem( F );
    reduction := IdFusionSystem( red );
    if reduction = fail then reduction := Concatenation( "unknown, on ", StructureDescription( UnderlyingGroup( red ) ) ); fi;
  fi;
  factors := List( IndecomposableFactors( F ), FactorName );
  # for an exotic reduction, C_F(Q)/Z(Q) as well
  central := "";
  if reduction in FCT_Exotic then
    red := CentralizerSubsystem( F, Q ); red := QuotientFusionSystem( red, PreImage( EmbeddingOfSubsystem( red ), Center( Q ) ) );
    central := Concatenation( ",\"central\":", json( IdFusionSystem( red ) ) );
  fi;
  return Concatenation( "{\"id\":\"", id, "\",\"group\":", json( StructureDescription( S ) ), ",\"centre\":", String( Size( Center( S ) ) ),
    ",\"derived\":", String( Size( DerivedSubgroup( S ) ) ), ",\"core\":", String( Size( Q ) ), ",\"focal\":", String( Size( FocalSubgroup( F ) ) ),
    ",\"reduction\":", json( reduction ), ",\"saturated\":", String( IsSaturated( F ) ),
    ",\"essentials\":", json( List( EssentialSubgroups( F ), E -> [ Size( E ), StructureDescription( E ), Size( AutF( F, E ) ), Size( E ) / Size( Center( E ) ) ] ) ),
    ",\"factors\":", json( factors ), central, "}" );
end;

FusionSystemsOnGroup := function( group, file )
  local id, S, L, new, known, F, hit, l, d, out, i;
  id := List( SplitString( group, "." ), Int ); S := SmallFusionGroup( group );
  FS_Diagnostics.incomplete := false;
  L := AllFusionSystems( S, rec( OpTriv := false, pPerfect := false ) );
  Print( "SEARCH ", group, ": ", Length( L ), " fusion systems, ", Number( L, F -> Length( EssentialSubgroups( F ) ) = 0 ), " without essential subgroups, incomplete ", FS_Diagnostics.incomplete, "\n" );
  L := Filtered( L, F -> Length( EssentialSubgroups( F ) ) > 0 );
  known := [];
  for l in FSL_OrderLines( id[1] ) do
    d := FSL_Parse( l );
    if not IsBound( d.group ) or d.group <> group then continue; fi;
    Add( known, [ d.id, AsFusionSystem( SmallFusionSystem( d.id ) ) ] );
  od;
  new := []; hit := [];
  for F in L do
    l := Filtered( known, k -> FSL_Orders( k[2] ) = FSL_Orders( F ) and IsIsomorphicFusionSystems( F, k[2] ) );
    if l = [] then Add( new, F ); else Append( hit, List( l, k -> k[1] ) ); fi;
  od;
  SortBy( new, F -> [ Length( EssentialSubgroups( F ) ), FSL_Orders( F ) ] );
  out := OutputTextFile( file, false ); SetPrintFormattingStatus( out, false );
  for i in [ 1 .. Length( new ) ] do
    l := FSL_Line( new[i], Concatenation( group, ".new", String( i ) ), group );
    PrintTo( out, ReplacedString( l, ",\"group\":", ",\"found_by\":\"complete.g\",\"group\":" ), "\n" );
  od;
  CloseStream( out );
  Print( "COMPARE ", group, ": with essential subgroups ", Length( L ), ", in the library ", hit, ", new ", Length( new ), "\n" );
end;

# The number of saturated fusion systems on S without essential subgroups, up to isomorphism. Each is the fusion system of
# S:K with K a p'-subgroup of Aut(S), and only the class of K in Out(S) matters. The automorphisms that act trivially on
# V = S/Phi(S) are a normal p-subgroup of Aut(S) that contains Inn(S), so by the theorem of Schur and Zassenhaus these are
# the classes of p'-subgroups in the image H of Aut(S) in GL(V). They are found from the trivial group by extensions of prime
# index. That gives all the solvable ones, which are all of them here: for p = 2 by the theorem of Feit and Thompson, and
# for the other orders p^n in the catalogue's table because no nonabelian simple group has an order that divides the p'-part of |H|.
# For p = 7 that needs |H| to be prime to 5, which fails for C7^4, SmallGroup(16807,78) and C7^5. For p = 5 and |S| <= 5^6 it holds if |H| is prime
# to 7, which fails only for C5^6: a nonabelian simple section of order prime to 5 would come from a finite group with a faithful representation of
# degree at most 5, by lifting to characteristic 0, and by the lists of Blichfeldt and Brauer all of those have a section of order divisible by 5 or 7.
# The function stops on the exceptions.
# They are returned as subgroups of Out, a permutation group, and lift gives generators of the automorphisms of S for one of them.
ClassesWithoutEssentials := function( S )
  local p, g, V, d, H, G, points, key, layer, next, found, K, N, q, c, x, L, k, same, y, act, gens, aut, lift;
  p := PrimePGroup( S ); V := NaturalHomomorphismByNormalSubgroup( S, FrattiniSubgroup( S ) );
  g := Pcgs( Image( V ) ); d := Length( g );
  if IsElementaryAbelian( S ) then G := GL( d, p ); aut := fail;
  else
    aut := GeneratorsOfGroup( AutomorphismGroup( S ) );
    gens := List( aut, a -> List( g, x -> ExponentsOfPcElement( g, Image( V, Image( a, PreImagesRepresentative( V, x ) ) ) ) * Z( p )^0 ) );
    G := Group( gens, IdentityMat( d, GF( p ) ) );
  fi;
  if ( p = 7 and Size( G ) mod 5 = 0 ) or ( p = 5 and Size( G ) mod 7 = 0 ) then Error( "there could be subgroups that are not solvable, which are not counted here" ); fi;
  points := Filtered( AsList( GF( p ) ^ d ), v -> not IsZero( v ) );
  act := ActionHomomorphism( G, points, OnRight, "surjective" ); H := act;
  y := List( ConjugacyClasses( G ), c -> Image( H, Representative( c ) ) );
  H := Image( H );
  key := K -> [ Size( K ), SortedList( OrbitLengths( K, [ 1 .. Length( points ) ] ) ), Collected( List( ConjugacyClasses( K ), c -> [ Order( Representative( c ) ), Size( c ), NrMovedPoints( Representative( c ) ) ] ) ) ];
  layer := [ TrivialSubgroup( H ) ]; found := [];
  # layer has the classes whose order is a product of k primes
  while layer <> [] do
    Append( found, layer ); next := rec();
    for K in layer do
      if IsTrivial( K ) then x := y;
      else
        N := Normalizer( H, K ); q := NaturalHomomorphismByNormalSubgroup( N, K );
        x := List( ConjugacyClasses( Image( q ) ), c -> PreImagesRepresentative( q, Representative( c ) ) );
      fi;
      for c in x do
        # the order of c modulo K has to be a prime other than p
        k := First( DivisorsInt( Order( c ) ), n -> c ^ n in K );
        if k = p or not IsPrimeInt( k ) then continue; fi;
        L := ClosureGroup( K, c ); k := key( L ); same := String( k[1] );
        if not IsBound( next.( same ) ) then next.( same ) := []; fi;
        if not ForAny( next.( same ), M -> M[1] = k and IsConjugate( H, M[2], L ) ) then Add( next.( same ), [ k, L ] ); fi;
      od;
    od;
    layer := List( Concatenation( List( RecNames( next ), n -> next.( n ) ) ), M -> M[2] );
  od;
  # generators of a subgroup L of H as automorphisms of S, of order prime to p modulo the kernel of the action on V
  lift := function( L )
    local A, m, h, P, pr;
    if IsTrivial( L ) then return []; fi;
    if aut = fail then
      return List( SmallGeneratingSet( L ), function( x )
        m := PreImagesRepresentative( act, x );
        return GroupHomomorphismByImages( S, S, AsList( Pcgs( S ) ), List( m, v -> PcElementByExponents( Pcgs( S ), List( v, IntFFE ) ) ) );
      end );
    fi;
    A := AutomorphismGroup( S ); h := NiceMonomorphism( A );
    m := GroupHomomorphismByImages( Image( h ), H, List( aut, a -> Image( h, a ) ), List( gens, a -> Image( act, a ) ) );
    P := PreImage( m, L ); pr := Difference( PrimeDivisors( Size( P ) ), [ p ] );
    return List( SmallGeneratingSet( HallSubgroup( P, pr ) ), x -> PreImagesRepresentative( h, x ) );
  end;
  return rec( Out := H, classes := found, lift := lift );
end;

CountWithoutEssentials := S -> Length( ClassesWithoutEssentials( S ).classes );
