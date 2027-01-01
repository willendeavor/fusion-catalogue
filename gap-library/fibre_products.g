# Builds fusion systems of order 2^8 that are not almost reduced from almost simple groups: 256.268 to 256.1098.
#
#   gap> Read( "gap-library/fibre_products.g" );
#   gap> FibreProductLines( "M10", [ 32, 4 ] );
#
# Let L be a simple group, A a group between L and Aut(L) such that Q = A/L is a 2-group, R a 2-group, and th a map from R onto Q. Then
#
#   G = A x_Q R = { (a, r) in A x R : a L = th(r) }
#
# has the normal subgroup L with G/L = R. Every finite group G with a normal subgroup L such that G/L = R is a 2-group and Z(L) = 1 is like
# this, with A = G/C_G(L). If Q = 1, then G = L x R, which is a direct product and left out here.
#
# FibreProducts( A, R )        one group G for each map th, up to automorphisms of R. R is a SmallGroup ID
# FibreProductLines( A, R )    prints the fusion system of each at p = 2 as a line of the library, on the SmallGroup S. Different G can have the
#                              same fusion system, and it can be one that the library has already: see IdFusionSystem
#
# The names of the groups A are the components of AlmostSimpleGroupData. tools/fibre_products.jsonl has A and R for each fusion system. All R of the right
# order were used for each A there, but the calculation did not finish for six of the groups G.
#
# Needs the packages FusionSystems and FusionConstructions, and smallgrp.

Read( Concatenation( INPUT_FILENAME(){ [ 1 .. Length( INPUT_FILENAME() ) - Length( "fibre_products.g" ) ] }, "simple_groups.g" ) );

AlmostSimpleGroupData := rec();      # name -> function that returns [ A, L ]
CallFuncList( function()
  local two, three, x;
  # L = PSL(2,q) with some of the maps d^i f^j, where d is given by diag(z,1) and f maps every coordinate to its p0-th power, q = p0^k
  two := function( name, q, maps )
    AlmostSimpleGroupData.( name ) := function()
      local p0, pts, act, d, f, L;
      p0 := Factors( q )[1]; pts := Set( Orbit( SL( 2, q ), [ Z( q )^0, 0 * Z( q ) ], OnLines ) );
      act := m -> Permutation( m, pts, OnLines ); d := act( [ [ Z( q ), 0 * Z( q ) ], [ 0 * Z( q ), Z( q )^0 ] ] );
      f := PermList( List( pts, v -> PositionSorted( pts, List( v, x -> x^p0 ) ) ) );
      L := Group( List( GeneratorsOfGroup( SL( 2, q ) ), act ) );
      return [ ClosureGroup( L, List( maps, m -> d^m[1] * f^m[2] ) ), L ];
    end;
  end;
  two( "PGL2(31)", 31, [ [ 1, 0 ] ] ); two( "PGL2(127)", 127, [ [ 1, 0 ] ] );
  two( "S6", 9, [ [ 0, 1 ] ] ); two( "PGL2(9)", 9, [ [ 1, 0 ] ] ); two( "M10", 9, [ [ 1, 1 ] ] ); two( "Aut(A6)", 9, [ [ 1, 0 ], [ 0, 1 ] ] );
  two( "PGL2(81)", 81, [ [ 1, 0 ] ] ); two( "PSL2(81).2, field", 81, [ [ 0, 2 ] ] ); two( "PSL2(81).2, mixed", 81, [ [ 1, 2 ] ] );
  two( "PGL2(81).2", 81, [ [ 1, 0 ], [ 0, 2 ] ] ); two( "PSL2(81).4, field", 81, [ [ 0, 1 ] ] ); two( "PSL2(81).4, mixed", 81, [ [ 1, 1 ] ] );
  two( "Aut(PSL2(81))", 81, [ [ 1, 0 ], [ 0, 1 ] ] );
  two( "PGL2(961)", 961, [ [ 1, 0 ] ] ); two( "PSL2(961).2, field", 961, [ [ 0, 1 ] ] ); two( "PSL2(961).2, mixed", 961, [ [ 1, 1 ] ] );
  two( "Aut(PSL2(961))", 961, [ [ 1, 0 ], [ 0, 1 ] ] );
  # PSL(3,3) on the 13 points and the 13 lines, with the map that swaps the two
  AlmostSimpleGroupData.( "Aut(PSL3(3))" ) := function()
    local pts, act, L, swap;
    pts := Set( Orbit( SL( 3, 3 ), [ Z( 3 )^0, 0 * Z( 3 ), 0 * Z( 3 ) ], OnLines ) );
    act := g -> PermList( Concatenation( List( pts, v -> Position( pts, OnLines( v, g ) ) ), List( pts, v -> 13 + Position( pts, OnLines( v, TransposedMat( g^-1 ) ) ) ) ) );
    L := Group( List( GeneratorsOfGroup( SL( 3, 3 ) ), act ) ); swap := PermList( Concatenation( [ 14 .. 26 ], [ 1 .. 13 ] ) );
    return [ ClosureGroup( L, swap ), L ];
  end;
end, [] );

# All maps from a 2-group R onto Q, up to automorphisms of R
MapsOnto := function( R, Q )
  local iso, T, A, kernels, orbit, h, f, AQ, B, res;
  iso := IsomorphismPcGroup( R ); T := Image( iso ); A := AutomorphismGroup( T ); AQ := AutomorphismGroup( Q ); res := [];
  kernels := Filtered( NormalSubgroups( T ), K -> Size( K ) * Size( Q ) = Size( T ) and IdGroup( T / K ) = IdGroup( Q ) );
  if kernels = [] then return []; fi;
  for orbit in Orbits( A, kernels, function( K, a ) return Image( a, K ); end ) do
    h := NaturalHomomorphismByNormalSubgroup( T, orbit[1] ); f := IsomorphismGroups( Image( h ), Q );
    # the automorphisms of Q that come from R
    B := Subgroup( AQ, List( GeneratorsOfGroup( Stabilizer( A, orbit[1], function( K, a ) return Image( a, K ); end ) ), a -> GroupHomomorphismByImages( Q, Q,
      GeneratorsOfGroup( Q ), List( GeneratorsOfGroup( Q ), y -> Image( f, Image( h, Image( a, PreImagesRepresentative( h, PreImagesRepresentative( f, y ) ) ) ) ) ) ) ) );
    Append( res, List( RightTransversal( AQ, B ), a -> iso * h * f * a ) );
  od;
  return res;
end;

FibreProducts := function( name, r )
  local x, A, L, h, R, D, i1, i2;
  x := AlmostSimpleGroupData.( name )(); A := x[1]; L := x[2]; h := NaturalHomomorphismByNormalSubgroup( A, L );
  R := Image( IsomorphismPermGroup( SmallGroup( r ) ) ); D := DirectProduct( A, R ); i1 := Embedding( D, 1 ); i2 := Embedding( D, 2 );
  return List( MapsOnto( R, Image( h ) ), th -> Group( Concatenation( List( GeneratorsOfGroup( L ), y -> Image( i1, y ) ),
    List( GeneratorsOfGroup( R ), y -> Image( i1, PreImagesRepresentative( h, Image( th, y ) ) ) * Image( i2, y ) ), List( GeneratorsOfGroup( Kernel( th ) ), y -> Image( i2, y ) ) ) ) );
end;

FibreProductLines := function( name, r )
  local G, F, S, H, id;
  for G in FibreProducts( name, r ) do
    F := GroupFusionSystem( G, 2 ); S := UnderlyingGroup( F ); H := SmallGroup( IdGroup( S ) ); id := JoinStringsWithSeparator( IdGroup( S ), "." );
    F := FS_TransportFusionSystem( F, IsomorphismGroups( S, H ) ); Print( ReplacedString( SimpleGroupLine( F, name, id ), "simple_groups.g", "fibre_products.g" ), "\n" );
  od;
end;
