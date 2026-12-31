# The calculations behind families.py. Run from the repo root, with the SmallGroups library for orders 5^6 to 7^7:
#
#   gap -q tools/families.g
#
# FamilyData( id ) gives what is in abelian_index_p.json. AutomiserData( id ) tells apart Clelland-Parker fusion systems whose
# automiser orders are the same: in F(r, n, q, X), Aut_F(R) lies in GL_2(q), so the elements that commute with O^p'(Aut_F(R)) are central.
# Constant3( S ) gives c for S = B(3, 2k; 0, c, 0), in the notation of Diaz, Ruiz and Viruel.

Read( "gap-library/read.g" );

FAM_Matrices := function( x, p )
  local pc;
  pc := Pcgs( x.E );
  return Group( List( GeneratorsOfGroup( x.A ), g -> List( pc, b -> ExponentsOfPcElement( pc, Image( g, b ) ) ) ) * One( GF( p ) ) );
end;

# rec( abelian := number of abelian subgroups of index p ), and with exactly one, A, its rank and exponent, |Z(S)|, |Aut_F(A)| if A is
# essential, the dimensions of the composition factors of A under O^p'(Aut_F(A)), and |Aut_F(E)| for the other essential subgroups
FamilyData := function( id )
  local F, S, p, abelian, A, d, x, G, M;
  F := SmallFusionSystem( id ); S := F.S; p := F.p;
  abelian := Filtered( MaximalSubgroups( S ), IsAbelian );
  d := rec( id := id, abelian := Length( abelian ) );
  if Length( abelian ) <> 1 then return d; fi;
  A := abelian[1];
  d.rank := Length( AbelianInvariants( A ) ); d.exponent := Exponent( A ); d.centre := Size( Centre( S ) );
  d.aut_A := fail; d.H := []; d.B := [];
  for x in F.essentials do
    if x.E = A then
      d.aut_A := x.order;
      if IsElementaryAbelian( A ) then
        G := FAM_Matrices( x, p );
        M := GModuleByMats( GeneratorsOfGroup( NormalClosure( G, SylowSubgroup( G, p ) ) ), GF( p ) );
        d.factors := List( MTX.CompositionFactors( M ), m -> m.dimension );
      fi;
    elif IsAbelian( x.E ) then Add( d.H, x.order );
    else Add( d.B, x.order ); fi;
  od;
  return d;
end;

# For each essential subgroup, which has to be elementary abelian: its order, |Aut_F(E)|, |O^p'(Aut_F(E))|, and the orders of its centraliser and of the centre
AutomiserData := function( id )
  local F, p;
  F := SmallFusionSystem( id ); p := F.p;
  return List( F.essentials, function( x )
    local G, O;
    G := FAM_Matrices( x, p ); O := NormalClosure( G, SylowSubgroup( G, p ) );
    return [ Size( x.E ), Size( G ), Size( O ), Size( Centralizer( G, O ) ), Size( Centre( G ) ) ];
  end );
end;

# The c with s1^3 s2^3 s3 = z^c, for 60 random choices of s and s1: it does not depend on them
Constant3 := function( S )
  local L, n, A, found, tries, s, s1, c, i;
  L := LowerCentralSeries( S ); n := LogInt( Size( S ), 3 ); A := First( MaximalSubgroups( S ), IsAbelian ); found := []; tries := 0;
  while tries < 60 do
    s := Random( S ); s1 := Random( A );
    if not s in A and not s1 in L[2] and Order( s ) = 3 then
      tries := tries + 1; c := [ s1 ];
      for i in [ 2 .. n - 1 ] do Add( c, Comm( c[i-1], s ) ); od;
      AddSet( found, First( [ 0 .. 2 ], k -> c[n-1]^k = c[1]^3 * c[2]^3 * c[3] ) );
    fi;
  od;
  return found;
end;

Print( List( [ "6561.u2", "6561.u3", "6561.u4" ], x -> Constant3( SmallFusionGroup( x ) ) ), "\n" );          # [ [ 0 ], [ 1 ], [ 2 ] ]
for id in [ "3125.35", "3125.36", "3125.37", "3125.51", "3125.54" ] do Print( FamilyData( id ), "\n" ); od;     # irreducible for .35 and .51 only
for id in [ "6561.1208", "6561.1210", "6561.1212", "6561.1215", "6561.1217", "6561.1219", "6561.1221", "390625.942", "390625.948", "390625.951", "390625.953",
            "390625.956", "390625.959", "390625.963" ] do Print( id, " ", AutomiserData( id ), "\n" ); od;      # the centre is largest for 6561.1210, .1219, 390625.953, .963
