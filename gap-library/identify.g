# IdFusionSystem( F ): the ID of F in the library, such as "27.1", or fail if F is not there. read.g loads this file.
#
#   gap> LoadPackage( "FusionSystems" );;  Read( "gap-library/read.g" );
#   gap> IdFusionSystem( GroupFusionSystem( PSL( 3, 3 ), 3 ) );
#
# F is an object of the package FusionSystems, or a record of this library, and has to be saturated. An ID is only given if an
# isomorphism with that system was found, so it does not matter on which copy of S the system F is. The library is not a
# classification, so fail does not mean that F is new.

FSL_Keys := rec();          # order -> a list of [ key, ID, ID of the same system or fail ] for its systems

FSL_Index := rec();         # order, or "w" for factors.jsonl -> a record with the line of each ID

FSL_ParsedLine := function( id )
  local name, lines, l;
  if 'w' in id then name := "w"; else name := SplitString( id, "." )[1]; fi;
  if not IsBound( FSL_Index.( name ) ) then
    if name = "w" then lines := FSL_FactorLines(); else lines := FSL_OrderLines( Int( name ) ); fi;
    FSL_Index.( name ) := rec();
    for l in lines do FSL_Index.( name ).( FSL_Id( l ) ) := l; od;
  fi;
  return FSL_Parse( FSL_Index.( name ).( id ) );
end;

# Orders that isomorphic systems have in common, from the line of a system: [ |Aut_F(S)|, the [ |E|, |Aut_F(E)| ] ]
FSL_FactorKeys := rec();    # the ID of a direct factor -> its key
FSL_Key := fail;
FSL_Key := function( d )
  local p, a, b, n, id;
  if IsBound( d.factors ) then
    for id in d.factors do if not IsBound( FSL_FactorKeys.( id ) ) then FSL_FactorKeys.( id ) := FSL_Key( FSL_ParsedLine( id ) ); fi; od;
    a := FSL_FactorKeys.( d.factors[1] ); b := FSL_FactorKeys.( d.factors[2] );
    n := List( d.factors, id -> Int( SplitString( id, "." )[1] ) );
    return [ a[1] * b[1], SortedList( Concatenation( List( a[2], e -> [ e[1] * n[2], e[2] * b[1] ] ), List( b[2], e -> [ e[1] * n[1], e[2] * a[1] ] ) ) ) ];
  fi;
  p := SmallestRootInt( Int( SplitString( d.id, "." )[1] ) );
  return [ d.aut_S.order, SortedList( List( d.essentials, e -> [ p ^ Length( e.basis ), e.order ] ) ) ];
end;

FSL_OrderKeys := function( order )
  local name, same;
  name := String( order );
  same := function( d ) if IsBound( d.duplicate_of ) then return d.duplicate_of; fi; return fail; end;
  if not IsBound( FSL_Keys.( name ) ) then
    FSL_Keys.( name ) := List( List( FSL_OrderLines( order ), FSL_Parse ), d -> [ FSL_Key( d ), d.id, same( d ) ] );
  fi;
  return FSL_Keys.( name );
end;

# The same for an object of the package. AutF would give the same groups, but it takes much longer to find their orders.
FSL_KeyOfSystem := function( F )
  local call, order;
  call := function( name, args ) return CallFuncList( ValueGlobal( name ), args ); end;
  order := function( i )
    local P;
    P := F!.nodes[i].rep;
    return Size( call( "FS_AutSubgroup", [ call( "FS_AutHandle", [ P ] ), Concatenation( call( "FS_AutSGenerators", [ F, P ] ), call( "FS_AutFGeneratorsOfNode", [ F, i ] ) ) ] ) );
  end;
  return [ Size( call( "AutomizerOfS", [ F ] ) ),
           SortedList( List( call( "FS_GenuineEssentialClasses", [ F ] ), c -> [ Size( F!.nodes[ c[1] ].rep ), order( c[1] ) ] ) ) ];
end;

# Isomorphic groups have the same
FSL_Look := S -> [ AbelianInvariants( S ), AbelianInvariants( Center( S ) ), AbelianInvariants( DerivedSubgroup( S ) ), Exponent( S ),
                   List( LowerCentralSeriesOfGroup( S ), Size ), List( UpperCentralSeriesOfGroup( S ), Size ) ];

# An isomorphism of p-groups. IsomorphismGroups of GAP can take minutes for order 5^6 if the package anupq is missing.
#
# Let T = P_0 > P_1 > ... > P_c = 1 be the lower exponent-p central series of T. FSL_Layers gives a polycyclic sequence that follows it:
# the first d elements generate T, and each later one is a power or a commutator of earlier ones. So a map from T to S is given
# by the images of the first d, and it is a homomorphism if the images fulfil the relations of T. Suppose that they do modulo
# P_k(S), with k >= 2. If the images are changed by elements of P_(k-1), then the errors in P_k / P_(k+1) change by a linear map.
# So the changes that remove the errors are the solutions of a linear system. For k = 1 no such change has an effect, and
# the images modulo P_1 are found by a search.

# first: elements that are a basis of S modulo P_1, or fail
FSL_Layers := function( S, first )
  local p, series, terms, rule, layer, k, H, x, r, top, P;
  p := PrimePGroup( S ); series := PCentralSeries( S, p );
  if first = fail then first := AsList( ModuloPcgs( S, series[2] ) ); fi;
  terms := ShallowCopy( first ); rule := List( first, x -> fail ); layer := List( first, x -> 1 );
  for k in [ 2 .. Length( series ) - 1 ] do
    H := series[ k + 1 ];
    top := Filtered( [ 1 .. Length( terms ) ], i -> layer[i] = k - 1 );
    for r in Concatenation( List( top, i -> [ i ] ), Cartesian( top, [ 1 .. Length( first ) ] ) ) do
      if Size( H ) = Size( series[k] ) then break; fi;
      if Length( r ) = 1 then x := terms[ r[1] ]^p; else x := Comm( terms[ r[1] ], terms[ r[2] ] ); fi;
      if not x in H then H := ClosureSubgroup( H, x ); Add( terms, x ); Add( rule, r ); Add( layer, k ); fi;
    od;
  od;
  # P is S on these generators, which makes exponents fast
  P := PcGroupWithPcgs( PcgsByPcSequence( FamilyObj( One( S ) ), terms ) );
  return rec( p := p, d := Length( first ), n := Length( terms ), c := Length( series ) - 1, terms := terms, rule := rule, layer := layer,
              P := P, x := AsList( FamilyPcgs( P ) ), one := One( GF( p ) ) );
end;

FSL_Exps := { L, y } -> ExponentsOfPcElement( FamilyPcgs( L.P ), y );
FSL_Block := { L, k } -> Filtered( [ 1 .. L.n ], i -> L.layer[i] = k );
FSL_Word := { x, v } -> Product( [ 1 .. Length( v ) ], i -> x[i]^v[i] );
FSL_Rule := function( L, y, r )
  if Length( r ) = 1 then return y[ r[1] ]^L.p; fi;
  return Comm( y[ r[1] ], y[ r[2] ] );
end;

# The powers and commutators of the elements y in P_1 / P_2, in an order that starts with those of the first few of them
FSL_Squares := function( L, y )
  local rules, i;
  rules := Concatenation( List( [ 1 .. Length( y ) ], i -> Concatenation( [ [ i ] ], List( [ 1 .. i - 1 ], j -> [ i, j ] ) ) ) );
  return List( rules, r -> FSL_Exps( L, FSL_Rule( L, y, r ) ){ FSL_Block( L, 2 ) } * L.one );
end;

# The vectors of S/P_1 by colours that isomorphisms preserve, and multiples of a vector have the same colour
FSL_Colours := function( L )
  local res, v, y, comm, colour, U, a;
  res := [];
  for v in Tuples( [ 0 .. L.p - 1 ], L.d ) do
    if First( v, x -> x <> 0 ) <> 1 then continue; fi;
    y := FSL_Word( L.x, v );
    comm := List( [ 1 .. L.d ], i -> FSL_Exps( L, Comm( y, L.x[i] ) ){ FSL_Block( L, 2 ) } * L.one );
    colour := [ 0, IsZero( FSL_Exps( L, y^L.p ){ FSL_Block( L, 2 ) } ) ];
    if L.c > 1 then colour[1] := RankMat( comm ); fi;
    if ( L.p^L.d - 1 ) / ( L.p - 1 ) <= 60 then
      U := ClosureSubgroup( FrattiniSubgroup( L.P ), y );
      Append( colour, [ AbelianInvariants( U ), AbelianInvariants( Center( U ) ), Size( DerivedSubgroup( U ) ), Exponent( U ), Size( Centralizer( L.P, U ) ) ] );
    fi;
    for a in [ 1 .. L.p - 1 ] do Add( res, [ colour, a * v mod L.p ] ); od;
  od;
  return res;
end;

# The isomorphism from S to T, or fail if there is none, or "unknown" after <tries> attempts
FSL_SearchIsomorphism := function( S, T, tries )
  local A, B, colA, colB, size, vecs, basis, v, rels, words, pools, wanted, images, errors, lift, search, count, steps, limit, res, one;
  B := FSL_Layers( S, fail ); A := FSL_Layers( T, fail );
  if A.layer <> B.layer then return fail; fi;
  one := A.one; colA := FSL_Colours( A ); colB := FSL_Colours( B );
  if Collected( List( colA, x -> x[1] ) ) <> Collected( List( colB, x -> x[1] ) ) then return fail; fi;
  # generators of T with the rarest colours
  size := Collected( List( colA, x -> x[1] ) );
  vecs := ShallowCopy( colA ); SortBy( vecs, x -> First( size, c -> c[1] = x[1] )[2] );
  basis := [];
  for v in vecs do if RankMat( Concatenation( List( basis, x -> x[2] ), [ v[2] ] ) * one ) > Length( basis ) then Add( basis, v ); fi; od;
  A := FSL_Layers( T, List( basis, x -> FSL_Word( A.terms, x[2] ) ) );
  pools := List( basis, x -> List( Filtered( colB, y -> y[1] = x[1] ), y -> y[2] ) );
  wanted := List( [ 1 .. A.d ], i -> NullspaceMat( FSL_Squares( A, A.x{ [ 1 .. i ] } ) ) );
  rels := Concatenation( List( [ 1 .. A.n ], i -> [ i ] ), Combinations( [ 1 .. A.n ], 2 ) );
  words := List( rels, r -> FSL_Exps( A, FSL_Rule( A, A.x, r ) ) );
  images := function( y )
    local i;
    y := ShallowCopy( y );
    for i in [ A.d + 1 .. A.n ] do y[i] := FSL_Rule( B, y, A.rule[i] ); od;
    return y;
  end;
  # the errors of all relations in the k-th layer P_(k-1) / P_k, as one vector
  errors := function( y, k )
    y := images( y );
    return Concatenation( List( [ 1 .. Length( rels ) ], j -> FSL_Exps( B, FSL_Word( y, words[j] )^-1 * FSL_Rule( B, y, rels[j] ) ){ FSL_Block( B, k ) } ) ) * one;
  end;
  count := 0;
  # y fulfils the relations modulo P_k, and k >= 2. The solutions are tried in a random order, and not all of them
  lift := function( y, k )
    local c, e, M, sol, null, z, new, t, i;
    if k = B.c then return y; fi;
    count := count + 1;
    e := errors( y, k + 1 );
    c := Cartesian( [ 1 .. A.d ], B.x{ FSL_Block( B, k ) } );
    M := List( c, function( x ) local z; z := ShallowCopy( y ); z[ x[1] ] := z[ x[1] ] * x[2]; return errors( z, k + 1 ) - e; end );
    sol := SolutionMat( M, -e );
    if sol = fail then return fail; fi;
    null := NullspaceMat( M );
    for t in [ 1 .. 4 ] do
      z := sol; if Length( null ) > 0 then z := sol + List( null, x -> Random( GF( B.p ) ) ) * null; fi;
      new := ShallowCopy( y );
      for i in [ 1 .. Length( c ) ] do new[ c[i][1] ] := new[ c[i][1] ] * c[i][2]^IntFFE( z[i] ); od;
      new := lift( new, k + 1 );
      if new <> fail or Length( null ) = 0 or count > tries then return new; fi;
    od;
    return fail;
  end;
  # images of the first d elements that fulfil the relations modulo P_2, in a random order. The result is fail if all have been tried,
  # and "stopped" if that takes too many steps
  search := function( vs )
    local i, v, new, m, res;
    i := Length( vs ) + 1;
    if i > A.d then return List( vs, v -> FSL_Word( B.x, v ) ); fi;
    for v in Shuffle( ShallowCopy( pools[i] ) ) do
      steps := steps + 1;
      if steps > limit then return "stopped"; fi;
      new := Concatenation( vs, [ v ] );
      if RankMat( new * one ) < i then continue; fi;
      m := FSL_Squares( B, List( new, v -> FSL_Word( B.x, v ) ) );
      if Length( m[1] ) > 0 and ( RankMat( m ) <> Length( m ) - Length( wanted[i] ) or Length( wanted[i] ) > 0 and not IsZero( wanted[i] * m ) ) then continue; fi;
      res := search( new );
      if res <> fail then return res; fi;
    od;
    return fail;
  end;
  limit := 1000;
  repeat
    steps := 0; res := search( [] );
    if res = fail then return fail; fi;
    if res = "stopped" then limit := 2 * limit; count := count + 1 + tries / 10; res := fail; else res := lift( res, 2 ); fi;
  until res <> fail or count > tries;
  if res = fail then return "unknown"; fi;
  return GroupHomomorphismByImages( S, T, List( images( res ), y -> FSL_Word( B.terms, FSL_Exps( B, y ) ) ), A.terms );
end;

# The same for all groups. With tries = infinity it is IsomorphismGroups, which always decides.
FSL_Isomorphism := function( S, T, tries )
  if IsAbelian( S ) or IsAbelian( T ) or tries = infinity then return IsomorphismGroups( S, T ); fi;
  return FSL_SearchIsomorphism( S, T, tries );
end;

# The group of a system up to isomorphism: its ID, or those of its factors
FSL_GroupName := function( id )
  local d;
  d := FSL_ParsedLine( id );
  if IsBound( d.group ) then return [ d.group ]; fi;
  return SortedList( Concatenation( List( d.factors, FSL_GroupName ) ) );
end;

IdFusionSystem := function( F )
  local S, L, key, cand, groups, look, isos, iso, tries, x, G, gens;
  if not IsBoundGlobal( "IsFusionSystem" ) then Error( "the package FusionSystems is needed: LoadPackage( \"FusionSystems\" )" ); fi;
  if IsRecord( F ) then F := AsFusionSystem( F ); fi;
  if not ValueGlobal( "IsFusionSystem" )( F ) then Error( "usage: IdFusionSystem( F ), where F is a fusion system of the package or from SmallFusionSystem" ); fi;
  S := ValueGlobal( "UnderlyingGroup" )( F );
  if SmallFusionSystemIds( Size( S ) ) = [] then return fail; fi;
  # F on generators that follow the central series. Classes of subgroups can take ten times as long on others
  L := FSL_Layers( S, fail );
  F := ValueGlobal( "FS_TransportFusionSystem" )( F, GroupHomomorphismByImages( S, L.P, L.terms, L.x ) ); S := L.P;
  key := FSL_KeyOfSystem( F );
  cand := List( Filtered( FSL_OrderKeys( Size( S ) ), x -> x[1] = key and x[3] = fail ), x -> x[2] );
  if IsEmpty( cand ) then return fail; fi;
  cand := List( cand, id -> [ id, FSL_GroupName( id ) ] );
  # isomorphisms from S to the groups of the library that are in question. The search is first a short one for all of them: if
  # one is isomorphic to S then the others are not
  look := FSL_Look( S ); isos := [];
  groups := Filtered( Set( cand, x -> x[2] ), name -> Length( name ) = 1 );
  groups := Filtered( List( groups, name -> [ name, SmallFusionGroup( name[1] ) ] ), x -> FSL_Look( x[2] ) = look );
  for tries in [ 100, 10000, infinity ] do
    if Length( isos ) > 0 then break; fi;
    for x in ShallowCopy( groups ) do
      iso := FSL_Isomorphism( S, x[2], tries );
      if iso = fail then groups := Filtered( groups, y -> y[1] <> x[1] );
      elif iso <> "unknown" then isos := [ [ x[1], iso ] ]; break; fi;
    od;
  od;
  for x in cand do
    iso := First( isos, y -> y[1] = x[2] );
    if iso = fail and Length( x[2] ) = 1 then continue; fi;
    G := SmallFusionSystem( x[1] );
    if iso <> fail and IsIdenticalObj( G.S, SmallFusionGroup( x[2][1] ) ) then iso := iso[2];
    else
      # a direct product, which SmallFusionSystem makes on a new group each time
      if FSL_Look( G.S ) <> look then continue; fi;
      for tries in [ 1000, 10000, infinity ] do
        iso := FSL_Isomorphism( S, G.S, tries );
        if iso <> "unknown" then break; fi;
      od;
      if iso = fail then continue; fi;
    fi;
    # G is moved to S, and not F to the group of G, because F then keeps the classes of subgroups that have been computed
    gens := AsList( Pcgs( G.S ) );
    iso := GroupHomomorphismByImages( G.S, S, gens, List( gens, y -> PreImagesRepresentative( iso, y ) ) );
    G := ValueGlobal( "FS_TransportFusionSystem" )( AsFusionSystem( G ), iso );
    if ValueGlobal( "IsIsomorphicFusionSystems" )( F, G ) then return x[1]; fi;
  od;
  return fail;
end;
