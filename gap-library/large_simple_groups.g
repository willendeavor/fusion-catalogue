# Builds the fusion systems of six simple groups that are too large for simple_groups.g: 2048.66, 4096.136, 4096.137, 8192.198, 8192.199
# and 8192.201.
#
#   gap> Read( "gap-library/large_simple_groups.g" );
#   gap> LargeSimpleGroupLines( "PSL(5,47)" );        prints a line for groups.jsonl, and one for the fusion system
#
# The names are the components of LargeSimpleGroupData. There are three methods. Each takes the subgroups that can be essential from S alone,
# with CentralSeriesCentralizers, as GroupFusionSystem does, and tests all of them:
#
# - FusionByNormalizers( G ), for PSp(4,31), PSL(4,31), POmega-(8,7) and PSL(4,47). Every automorphism of U that comes from G is given by an
#   element of N_G(U), and N_G(U) <= N_G(V), where V is the group of the elements of Z(U) with square 1. So everything is computed in
#   N_G(V), which is found from centralisers of involutions. PSL(4,47) is replaced by PSU(4,17) = POmega-(6,17), which has the same fusion
#   system by Theorem A of Broto, Moller and Oliver (Equivalences between fusion systems of finite groups of Lie type).
# - FusionByCharacter( S, chi, q ), for PSL(5,47) = SL(5,47). Two maps from a 2-group U to GL(n,q) are conjugate if and only if they have the
#   same character. So Aut_F(U) is the stabiliser of chi|U in Aut(U), where chi is the character of S of degree n. For SL(n,q) in place of
#   GL(n,q) it is enough that the determinant is onto on the centraliser of U. This is tested.
# - FusionG2( G2Data( q ) ), for G2(31), which has the same fusion system as G2(97) by the same Theorem A. For q = 1 mod 4, S consists of 7 x 7
#   matrices with one nonzero entry in each row. G2(q) times the scalars of order 3 is the stabiliser of an alternating form in GL(7,q). An
#   automorphism of U comes from it if and only if some linear equations modulo q - 1 have a solution.
#
# They were tested on smaller groups with an entry. TestLargeSimpleGroups() repeats that: PSp(4,7) gives 256.4, PSL(3,5), PSL(5,5) and PSL(5,7) give
# 32.1, 2048.62 and 2048.63, and G2(5), G2(73) and G2(17), with the fusion systems of G2(3), G2(7)
# and G2(17), give 64.7, 256.3 and 1024.5.
#
# The lines can differ from the stored ones, because GAP can choose other generators of S.
#
# Needs the packages FusionSystems and FusionConstructions, and smallgrp.

Read( Concatenation( INPUT_FILENAME(){ [ 1 .. Length( INPUT_FILENAME() ) - Length( "large_simple_groups.g" ) ] }, "simple_groups.g" ) );

# N_G(V) for V elementary abelian: for i = r, ..., 1, the elements that fix b_1, ..., b_(i-1) and map b_i to v, one v for each orbit
NormalizerOfElementaryAbelian := function( G, V, cen )
  local b, r, C, H, moved, fits, extend, i, todo, v, x;
  b := MinimalGeneratingSet( V ); r := Length( b ); C := [ G ];
  for i in [ 1 .. r ] do C[i + 1] := cen( C[i], b[i] ); od;
  H := C[r + 1]; if r = 1 then return H; fi;
  # an image with another number of moved points than b_1, ..., b_j or one of their products is left out before the search
  moved := List( AsList( V ), NrMovedPoints );
  fits := im -> ForAll( Combinations( [ 1 .. Length( im ) ] ), c -> c = [] or
    moved[ Position( AsList( V ), Product( b{ c } ) ) ] = moved[ Position( AsList( V ), Product( im{ c } ) ) ] );
  extend := function( j, g, im )      # g maps b_1, ..., b_(j-1) to im. Is there one that maps b_j, ..., b_r into V too?
    local t, a, y;
    if j > r then return g; fi;
    for t in Filtered( Difference( AsList( V ), AsList( Subgroup( V, im ) ) ), t -> fits( Concatenation( im, [ t ] ) ) ) do
      a := RepresentativeAction( C[j], b[j], t^( g^-1 ) );
      if a <> fail then y := extend( j + 1, a * g, Concatenation( im, [ t ] ) ); if y <> fail then return y; fi; fi;
    od;
    return fail;
  end;
  for i in Reversed( [ 1 .. r ] ) do
    todo := Difference( AsList( V ), Union( AsList( Subgroup( V, b{ [ 1 .. i - 1 ] } ) ), Orbit( H, b[i] ) ) );
    while todo <> [] do
      v := todo[1]; x := fail;
      if fits( Concatenation( b{ [ 1 .. i - 1 ] }, [ v ] ) ) then x := RepresentativeAction( C[i], b[i], v ); fi;
      if x <> fail then x := extend( i + 1, x, Concatenation( b{ [ 1 .. i - 1 ] }, [ v ] ) ); fi;
      if x <> fail then H := ClosureGroup( H, x ); fi;
      todo := Difference( todo, Orbit( H, v ) );
    od;
  od;
  if ForAny( GeneratorsOfGroup( H ), x -> V^x <> V ) then Error( "not in the normalizer" ); fi;
  return H;
end;

# The fusion system at 2 of a permutation group G that has its size set
FusionByNormalizers := function( G )
  local S0, iso, S, word, H, reps, cands, U, cache, cen, norms, es, auts, autS, V0, p, M, h, U1, N, C, b, b1, A;
  S0 := SylowSubgroup( G, 2 ); iso := IsomorphismPcGroup( S0 ); S := Image( iso );
  # random elements as further generators, because the points are reached in shorter chains then
  word := function() local x, i; x := One( G ); for i in [ 1 .. 60 ] do x := x * Random( GeneratorsOfGroup( G ) ) ^ Random( [ 1 .. 47 ] ); od; return x; end;
  H := Group( Concatenation( List( [ 1 .. 8 ], i -> word() ), GeneratorsOfGroup( G ) ) ); SetSize( H, Size( G ) );
  reps := []; cands := [];
  for U in CentralSeriesCentralizers( S ) do
    if U = S or not FS_IsCentricIn( S, U ) or ForAny( reps, V -> Size( V ) = Size( U ) and IsConjugate( S, U, V ) ) then continue; fi;
    Add( reps, U ); if FS_CheapProtoEssentialTest( S, U ) then Add( cands, U ); fi;
  od;
  cache := []; norms := []; es := []; auts := [];
  cen := function( K, z ) local x, D; for x in cache do if IsIdenticalObj( x[1], K ) and x[2] = z then return x[3]; fi; od; D := Centralizer( K, z ); Add( cache, [ K, z, D ] ); return D; end;
  for U in Concatenation( [ S ], cands ) do
    V0 := PreImage( iso, Omega( Center( U ), 2 ) ); p := PositionProperty( norms, x -> x[1] = V0 );
    if p = fail then
      M := NormalizerOfElementaryAbelian( H, V0, cen ); Add( norms, [ V0, SmallerDegreePermutationRepresentation( M : cheap ) ] ); p := Length( norms );
    fi;
    h := norms[p][2]; M := Image( h ); U1 := Image( h, PreImage( iso, U ) ); N := Normalizer( M, U1 ); C := Centralizer( N, U1 );
    if FS_PPart( Size( C ), 2 ) <> Size( Center( U ) ) then continue; fi;      # not centric in F
    if U <> S and ( FS_PPart( Size( N ), 2 ) <> Size( Normalizer( S, U ) ) or not FS_HasStronglyPEmbeddedSubgroupMod( N, ClosureGroup( U1, C ), 2 ) ) then continue; fi;
    b := AsList( CanonicalPcgs( InducedPcgs( Pcgs( S ), U ) ) ); b1 := List( b, x -> Image( h, PreImagesRepresentative( iso, x ) ) );
    A := List( GeneratorsOfGroup( N ), g -> GroupHomomorphismByImages( U, U, b, List( b1, x -> Image( iso, PreImagesRepresentative( h, x^g ) ) ) ) );
    if U = S then autS := A; else Add( es, U ); Add( auts, A ); fi;
  od;
  return FusionSystem( S, autS, es, auts );
end;

# [ 2-part of |C_G(U)|, whether the determinant is onto on C_GL(U) ] for G = SL_n(q), from chi|U
CentralizerPart := function( ch, q )
  local irr, m, done, res, i, orb, x, d, k, dets;
  irr := Irr( UnderlyingCharacterTable( ch ) ); m := List( irr, x -> ScalarProduct( ch, x ) ); done := []; res := 1; dets := [];
  for i in Filtered( [ 1 .. Length( irr ) ], i -> m[i] > 0 ) do
    if i in done then continue; fi;
    orb := [ i ]; x := Position( irr, GaloisCyc( irr[i], q ) ); while x <> i do Add( orb, x ); x := Position( irr, GaloisCyc( irr[x], q ) ); od;
    Append( done, orb ); d := Length( orb );
    for k in [ 1 .. m[i] ] do res := res * FS_PPart( q^( d * k ) - 1, 2 ); od;
    Add( dets, irr[i][1] );        # the determinant of GL_m( q^d ) acting on m copies of degree f = irr[i][1] is the f-th power of the norm: onto if f is odd
  od;
  return [ res / FS_PPart( q - 1, 2 ), ForAny( dets, IsOddInt ) ];
end;

AutByCharacter := function( U, ch )          # the stabiliser of the class function in Aut(U)
  local A, h, cl, act, parts, g;
  A := AutomorphismGroup( U ); cl := ConjugacyClasses( UnderlyingCharacterTable( ch ) ); g := List( cl, Representative );
  act := a -> PermList( List( g, x -> PositionProperty( cl, c -> Image( a, x ) in c ) ) );
  h := GroupHomomorphismByImagesNC( A, Group( List( GeneratorsOfGroup( A ), act ), () ), GeneratorsOfGroup( A ), List( GeneratorsOfGroup( A ), act ) );
  parts := List( Set( ValuesOfClassFunction( ch ) ), v -> Positions( ValuesOfClassFunction( ch ), v ) );
  return PreImage( h, Stabilizer( Image( h ), parts, OnTuplesSets ) );
end;

FusionByCharacter := function( S, chi, q )
  local reps, U, ch, A, c, nice, N, K, es, auts, autS;
  reps := []; es := []; auts := [];
  for U in Concatenation( [ S ], CentralSeriesCentralizers( S ) ) do
    if U = S and reps <> [] or not FS_IsCentricIn( S, U ) or ForAny( reps, V -> Size( V ) = Size( U ) and IsConjugate( S, U, V ) ) then continue; fi;
    Add( reps, U ); if U <> S and not FS_CheapProtoEssentialTest( S, U ) then continue; fi;
    ch := RestrictedClassFunction( chi, U ); c := CentralizerPart( ch, q ); if not c[2] then Error( "the determinant may not be onto" ); fi;
    if c[1] <> Size( Center( U ) ) then continue; fi;      # not centric in F
    A := AutByCharacter( U, ch ); nice := NiceMonomorphism( A ); N := Image( nice, A );
    K := Subgroup( N, List( GeneratorsOfGroup( U ), u -> Image( nice, ConjugatorAutomorphism( U, u ) ) ) );
    if U = S then autS := GeneratorsOfGroup( A ); continue; fi;
    if FS_PPart( Size( N ), 2 ) = Size( K ) or not FS_HasStronglyPEmbeddedSubgroupMod( N, K, 2 ) then continue; fi;
    # one that is not fully normalized is conjugate to another candidate
    if FS_PPart( Size( N ), 2 ) = Size( Normalizer( S, U ) ) / Size( Center( U ) ) then Add( es, U ); Add( auts, GeneratorsOfGroup( A ) ); fi;
  od;
  return FusionSystem( S, autS, es, auts );
end;

# S = B wr C2 for B the Sylow 2-subgroup of GL2(q), in GL4(q) < SL5(q). Returns S and the character of degree 5
SylowSL5 := function( q )
  local B, W, S, iso, chi2, d, chi, det, two, f, k, z;
  two := FS_PPart( q^2 - 1, 2 );
  if q mod 4 = 3 then f := FreeGroup( 2 ); k := two; B := Image( IsomorphismPermGroup( f / [ f.1^2, f.2^k, f.2^f.1 * f.2^( 1 - k / 2 ) ] ) );      # semidihedral of order 2 * two
  else B := WreathProduct( CyclicGroup( IsPermGroup, FS_PPart( q - 1, 2 ) ), Group( (1,2) ) ); fi;
  # the character of degree 2 of B < GL2(q). Up to an automorphism of B it is any faithful one fixed by q if B is semidihedral, and one with the value 1 + z if B is wreathed
  z := E( FS_PPart( q - 1, 2 ) );
  chi2 := First( Irr( B ), x -> x[1] = 2 and Size( KernelOfCharacter( x ) ) = 1 and GaloisCyc( x, q ) = x and ( q mod 4 = 3 or 1 + z in ValuesOfClassFunction( x ) ) );
  d := LargestMovedPoint( B ); W := WreathProduct( B, Group( (1,2) ) ); iso := IsomorphismPcGroup( W ); S := Image( iso );
  if Size( S ) <> FS_PPart( Product( [ 2 .. 5 ], i -> q^i - 1 ), 2 ) then Error( "this is not a Sylow subgroup" ); fi;
  # 0 on the elements that swap the two blocks of points, and the sum of the two values on the others
  chi := List( ConjugacyClasses( S ), function( c ) local w; w := PreImagesRepresentative( iso, Representative( c ) ); if 1^w > d then return 0; fi;
    return RestrictedPerm( w, [ 1 .. d ] ) ^ chi2 + PermList( List( [ 1 .. d ], j -> ( j + d )^w - d ) ) ^ chi2; end );
  chi := ClassFunction( S, chi ); if not IsCharacter( chi ) then Error( "not a character" ); fi; det := DeterminantOfCharacter( chi );
  return [ S, chi + ComplexConjugate( det ) ];
end;

# S = C wr C2 in GL2(q) < SL3(q) for q = 1 mod 4, with the character of degree 3
SylowSL3 := function( q )
  local two, B, iso, S, chi;
  two := FS_PPart( q - 1, 2 ); B := WreathProduct( CyclicGroup( IsPermGroup, two ), Group( (1,2) ) ); iso := IsomorphismPcGroup( B ); S := Image( iso );
  chi := List( ConjugacyClasses( S ), function( c ) local w; w := PreImagesRepresentative( iso, Representative( c ) ); if 1^w > two then return 0; fi;
    return E( two )^( 1^w - 1 ) + E( two )^( ( two + 1 )^w - two - 1 ); end );
  if 1^CyclicGroup( IsPermGroup, two ).1 <> 2 then Error( "another generator" ); fi;
  chi := ClassFunction( S, chi ); if not IsCharacter( chi ) then Error( "not a character" ); fi; return [ S, chi + ComplexConjugate( DeterminantOfCharacter( chi ) ) ];
end;

# S for G2(q) with q = 1 mod 4: the torus t = diag(a,b,c,1/a,1/b,1/c,1) with abc = 1, the permutations of the indices, with sign -1 if they are odd,
# and the map that swaps the first three basis vectors with the next three generate the normaliser of the torus, and S is in it
G2Data := function( q )
  local w, v, t, mono, a, s, r, n, gens, iso, S, pw, form, i, add, x;
  w := Z( q )^0; v := FS_PPart( q - 1, 2 ); a := Z( q )^( ( q - 1 ) / v );
  mono := function( img, c ) local m, i; m := NullMat( 7, 7, GF( q ) ); for i in [ 1 .. 7 ] do m[i][img[i]] := c[i]; od; return ImmutableMatrix( GF( q ), m ); end;
  t := { a, b } -> mono( [ 1 .. 7 ], [ a, b, ( a * b )^-1, a^-1, b^-1, a * b, w ] );
  s := mono( [ 2, 1, 3, 5, 4, 6, 7 ], [ -w, -w, -w, -w, -w, -w, w ] ); n := mono( [ 4, 5, 6, 1, 2, 3, 7 ], [ w, w, w, w, w, w, -w ] );
  gens := [ t( a, w ), t( w, a ), s, n ];
  # the same group as permutations of the vectors c * (basis vector), and then as a pc group
  x := Concatenation( List( [ 1 .. 7 ], i -> List( [ 0 .. v - 1 ], j -> ( a^j ) * IdentityMat( 7, GF( q ) )[i] ) ) );
  r := Group( List( gens, g -> Permutation( g, x, OnRight ) ) ); iso := IsomorphismPcGroup( r ); S := Image( iso );
  form := List( [ 1 .. 7 ], i -> NullMat( 7, 7, GF( q ) ) );
  for add in [ [ 7, 1, 4 ], [ 7, 2, 5 ], [ 7, 3, 6 ], [ 1, 2, 3 ], [ 4, 5, 6 ] ] do for i in SymmetricGroup( 3 ) do form[add[1^i]][add[2^i]][add[3^i]] := SignPerm( i ) * w; od; od;
  pw := function( y )      # the matrix of an element of S
    local p, m, i; p := PreImagesRepresentative( iso, y ); m := NullMat( 7, 7, GF( q ) ); for i in [ 1 .. 7 ] do m[i] := x[( ( i - 1 ) * v + 1 )^p]; od; return ImmutableMatrix( GF( q ), m ); end;
  return rec( q := q, v := v, S := S, form := form, mat := pw, root := a );
end;

OnForm := function( f, X )        # the form (u,v,w) -> f(uX,vX,wX), for rows u
  local g;
  g := List( f, m -> X * m * TransposedMat( X ) );          # in the last two places
  return List( [ 1 .. 7 ], i -> Sum( [ 1 .. 7 ], k -> X[i][k] * g[k] ) );
end;

FusionG2 := function( D )
  local S, q, chi, toField, reps, es, auts, autS, U, ch, irr, psi, els, mats, gens, gm, e, basis, off, B, blocks, fB, solve, A, nice, N, K, real, a, cen, good, mult;
  S := D.S; q := D.q; reps := []; es := []; auts := []; mult := 0;
  # Brauer lift with the root of unity E(2^k) -> Z(q)^((q-1)/2^k)
  toField := function( x ) local n, co; n := Conductor( x ); if ( q - 1 ) mod n <> 0 then return fail; fi; co := CoeffsCyc( x, n ); return Sum( [ 0 .. n - 1 ], i -> co[i + 1] * Z( q )^( i * ( q - 1 ) / n ) ); end;
  chi := ClassFunction( S, List( ConjugacyClasses( S ), function( cl ) local m; m := D.mat( Representative( cl ) ); return Sum( [ 1 .. 7 ], function( i ) if m[i][i] = Zero( GF( q ) ) then return 0; fi; return E( q - 1 )^LogFFE( m[i][i], Z( q ) ); end ); end ) );
  if not IsCharacter( chi ) then Error( "not a character" ); fi;
  for U in Concatenation( [ S ], CentralSeriesCentralizers( S ) ) do
    if U = S and reps <> [] or not FS_IsCentricIn( S, U ) or ForAny( reps, V -> Size( V ) = Size( U ) and IsConjugate( S, U, V ) ) then continue; fi;
    Add( reps, U ); if U <> S and not FS_CheapProtoEssentialTest( S, U ) then continue; fi;
    ch := RestrictedClassFunction( chi, U ); irr := ConstituentsOfCharacter( ch );
    if ForAny( irr, x -> ScalarProduct( x, ch ) > 1 or fail in List( ValuesOfClassFunction( x ), toField ) ) then
      mult := mult + 1; continue; fi;
    gens := GeneratorsOfGroup( U ); gm := List( gens, D.mat ); els := AsList( U ); mats := List( els, D.mat ); basis := []; blocks := []; off := 0;
    for psi in irr do      # the image of the projection, as rows
      e := Sum( [ 1 .. Length( els ) ], i -> toField( ( els[i]^-1 )^psi ) * mats[i] ); B := BaseMat( e ); if Length( B ) <> psi[1] then Error( "wrong projection" ); fi;
      Append( basis, B ); Add( blocks, [ off + 1 .. off + Length( B ) ] ); off := off + Length( B );
    od;
    basis := ImmutableMatrix( GF( q ), basis ); fB := OnForm( D.form, basis ); gm := List( gm, m -> basis * m * basis^-1 );        # everything in the basis of the blocks
    solve := function( a )      # fail, or the number of solutions X up to their odd part
      local im, eq, i, j, k, X, f, rows, rhs, r, c, M, d, l, s, b, x;
      im := List( gens, u -> basis * D.mat( Image( a, u ) ) * basis^-1 );
      # X with X * im = gm * X, as rows; block to block
      X := NullMat( 7, 7, GF( q ) );
      for i in [ 1 .. Length( blocks ) ] do
        b := First( [ 1 .. Length( blocks ) ], j -> Length( blocks[j] ) = Length( blocks[i] ) and ForAll( [ 1 .. Length( els ) ], l -> els[l]^irr[i] = Image( a, els[l] )^irr[j] ) ); if b = fail then return fail; fi;
        r := Length( blocks[i] ); eq := List( [ 1 .. r^2 ], x -> [] );
        for k in [ 1 .. Length( gens ) ] do
          M := KroneckerProduct( IdentityMat( r, GF( q ) ), im[k]{ blocks[b] }{ blocks[b] } ) - KroneckerProduct( TransposedMat( gm[k]{ blocks[i] }{ blocks[i] } ), IdentityMat( r, GF( q ) ) );
          for l in [ 1 .. r^2 ] do Append( eq[l], M[l] ); od;
        od;
        x := NullspaceMat( eq ); if Length( x ) <> 1 then Error( "Schur's lemma fails: ", Length( x ) ); fi;
        for l in [ 1 .. r ] do X[blocks[i][l]]{ blocks[b] } := x[1]{ [ ( l - 1 ) * r + 1 .. l * r ] }; od;
      od;
      f := OnForm( fB, X ); rows := []; rhs := [];
      for i in [ 1 .. Length( blocks ) ] do for j in [ i .. Length( blocks ) ] do for k in [ j .. Length( blocks ) ] do
        c := fail;
        for r in blocks[i] do for l in blocks[j] do for s in blocks[k] do
          if IsZero( fB[r][l][s] ) <> IsZero( f[r][l][s] ) then return fail; fi;
          if not IsZero( f[r][l][s] ) then d := fB[r][l][s] / f[r][l][s]; if c = fail then c := d; elif c <> d then return fail; fi; fi;
        od; od; od;
        if c <> fail then l := ListWithIdenticalEntries( Length( blocks ), 0 ); l[i] := l[i] + 1; l[j] := l[j] + 1; l[k] := l[k] + 1; Add( rows, l ); Add( rhs, LogFFE( c, Z( q ) ) ); fi;
      od; od; od;
      # rows * x = rhs mod q - 1
      M := Concatenation( TransposedMat( rows ), ( q - 1 ) * IdentityMat( Length( rows ) ) ); if SolutionIntMat( M, rhs ) = fail then return fail; fi;
      # the number of solutions of the equations with 0: ( q - 1 )^blocks / the index of (q-1)Z^rows in the lattice of all M
      r := Filtered( HermiteNormalFormIntegerMat( M ), x -> not IsZero( x ) ); return ( q - 1 )^Length( blocks ) / ( ( q - 1 )^Length( rows ) / AbsInt( DeterminantMat( r ) ) );
    end;
    cen := FS_PPart( solve( IdentityMapping( U ) ), 2 ); if cen <> Size( Center( U ) ) then continue; fi;       # not centric in F
    A := AutByCharacter( U, ch ); nice := NiceMonomorphism( A ); N := Image( nice, A );
    K := Subgroup( N, List( GeneratorsOfGroup( U ), u -> Image( nice, ConjugatorAutomorphism( U, u ) ) ) );
    # the subgroup of those that come from G2(q): add elements of Out until no other coset is realised
    real := ClosureGroup( K, List( GeneratorsOfGroup( Normalizer( S, U ) ), u -> Image( nice, ConjugatorAutomorphism( U, u ) ) ) );
    repeat good := true;
      for a in RightTransversal( N, real ) do if not a in real and solve( PreImagesRepresentative( nice, a ) ) <> fail then real := ClosureGroup( real, a ); good := false; break; fi; od;
    until good;
    if U = S then autS := List( GeneratorsOfGroup( real ), x -> PreImagesRepresentative( nice, x ) ); continue; fi;
    if FS_PPart( Size( real ), 2 ) = Size( K ) or not FS_HasStronglyPEmbeddedSubgroupMod( real, K, 2 ) then continue; fi;
    if FS_PPart( Size( real ), 2 ) = Size( Normalizer( S, U ) ) / Size( Center( U ) ) then
      Add( es, U ); Add( auts, List( GeneratorsOfGroup( real ), x -> PreImagesRepresentative( nice, x ) ) );
    fi;
  od;
  if mult > 0 then Error( mult, " candidates were not tested" ); fi;
  return FusionSystem( S, autS, es, auts );
end;

LargeSimpleGroupData := rec();      # name -> function that returns the fusion system
CallFuncList( function()
  LargeSimpleGroupData.( "PSp(4,31)" ) := function() return FusionByNormalizers( PSp( 4, 31 ) ); end;
  LargeSimpleGroupData.( "PSL(4,31)" ) := function() return FusionByNormalizers( PSL( 4, 31 ) ); end;
  LargeSimpleGroupData.( "POmega-(8,7)" ) := function() return FusionByNormalizers( OnSingularPoints( -1, 8, 7 ) ); end;
  LargeSimpleGroupData.( "PSL(4,47)" ) := function() return FusionByNormalizers( OnSingularPoints( -1, 6, 17 ) ); end;
  LargeSimpleGroupData.( "PSL(5,47)" ) := function() local x; x := SylowSL5( 47 ); return FusionByCharacter( x[1], x[2], 47 ); end;
  LargeSimpleGroupData.( "G2(31)" ) := function() return FusionG2( G2Data( 97 ) ); end;
end, [] );

LargeSimpleGroupLines := function( name )
  local F;
  F := LargeSimpleGroupData.( name )(); Print( SimpleGroupSylowLine( UnderlyingGroup( F ), name ), "\n", SimpleGroupLine( F, name, name ), "\n" );
end;

# The methods on groups with an entry in the library. Returns the names of the tests that fail.
TestLargeSimpleGroups := function()
  local bad, x, F, sl;
  bad := []; sl := function( f, q ) local y; y := f( q ); return FusionByCharacter( y[1], y[2], q ); end;
  for x in [ [ "256.4", function() return FusionByNormalizers( PSp( 4, 7 ) ); end ], [ "32.1", function() return sl( SylowSL3, 5 ); end ],
             [ "2048.62", function() return sl( SylowSL5, 5 ); end ], [ "2048.63", function() return sl( SylowSL5, 7 ); end ],
             [ "64.7", function() return FusionG2( G2Data( 5 ) ); end ], [ "256.3", function() return FusionG2( G2Data( 73 ) ); end ],
             [ "1024.5", function() return FusionG2( G2Data( 17 ) ); end ] ] do
    F := x[2](); if not IsIsomorphicFusionSystems( F, AsFusionSystem( SmallFusionSystem( x[1] ) ) ) then Add( bad, x[1] ); fi;
  od;
  return bad;
end;
