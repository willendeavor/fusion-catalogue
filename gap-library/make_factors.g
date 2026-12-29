# Generates the fusion systems without essential subgroups in factors.jsonl, for SmallFusionProduct.
#
#   gap> Read( "gap-library/make_factors.g" );
#   gap> FactorsOnGroup( 32, 27, "factors.txt" );
#
# This adds lines to the file for SmallGroup( 32, 27 ), one for each class of p'-subgroups of Out(S):
#   G  the group in the format of groups.jsonl, if it is not there or in factor_groups.jsonl yet
#   N  the fusion system in the format of factors.jsonl, with its number on this group
#   F  its properties: name of S, |Z(S)|, |S'|, name and order of Out_F(S), |Aut_F(S)|, |foc(F)|
# factors.jsonl has them for all the groups of order up to 2^5, 3^4, 5^3 and 7^2. The number in an ID such as 8.w3 counts through
# the groups of that order.
#
#   gap> BaseFactors( SmallFusionSystem( "256.17" ) );
#
# gives the IDs of the indecomposable direct factors of a fusion system, also of those without essential subgroups. It does not finish
# for 32.w73, which is the product of five copies of 2.w1.
#
# Needs the packages FusionSystems and FusionConstructions.

Read( Concatenation( INPUT_FILENAME(){ [ 1 .. Length( INPUT_FILENAME() ) - Length( "make_factors.g" ) ] }, "complete.g" ) );

FactorsOnGroup := function( order, number, file )
  local id, name, S, g, r, inner, k, L, a, focal;
  id := Concatenation( String( order ), ".", String( number ) ); name := Concatenation( String( order ), " ", String( number ), " " );
  if not ForAny( Concatenation( FSL_Lines( "groups.jsonl" ), FSL_Lines( "factor_groups.jsonl" ) ), l -> FSL_Id( l ) = id ) then
    r := SmallGroupLine( id ); AppendTo( file, "G ", r, "\n" );
    if FSL_Groups = fail then SmallFusionGroup( "8.3" ); fi;
    FSL_Groups.( id ) := r;
  fi;
  S := SmallFusionGroup( id ); g := AsList( Pcgs( S ) ); r := ClassesWithoutEssentials( S ); inner := Size( S ) / Size( Centre( S ) );
  for k in [ 1 .. Length( r.classes ) ] do
    L := r.classes[k]; a := r.lift( L );
    focal := ClosureGroup( DerivedSubgroup( S ), Concatenation( List( a, x -> List( g, y -> y^-1 * Image( x, y ) ) ) ) );
    AppendTo( file, "N ", name, k, " {\"group\":\"", id, "\",\"aut_S\":{\"order\":", inner * Size( L ), ",\"automorphisms\":",
              FSL_ToJson( List( a, x -> List( g, y -> ExponentsOfPcElement( Pcgs( S ), Image( x, y ) ) ) ) ), "},\"essentials\":[]}\n" );
    AppendTo( file, "F ", name, k, " ", ReplacedString( FSL_ToJson( [ StructureDescription( S ), Size( Centre( S ) ), Size( DerivedSubgroup( S ) ),
              StructureDescription( L ), Size( L ), inner * Size( L ), Size( focal ) ] ), "\"\"", "\"" ), "\n" );
  od;
end;

FSL_BaseFactor := function( R )
  local S, order, c;
  if Length( EssentialSubgroups( R ) ) > 0 then return IdFusionSystem( R ); fi;
  S := UnderlyingGroup( R ); order := Size( AutF( R, S ) );
  c := Filtered( FSL_FactorLines(), l -> StartsWith( FSL_Id( l ), Concatenation( String( Size( S ) ), "." ) ) );
  c := Filtered( List( c, FSL_Parse ), d -> d.aut_S.order = order and IdGroup( SmallFusionGroup( d.group ) ) = IdGroup( S ) );
  if Length( c ) > 1 then c := Filtered( c, d -> IsIsomorphicFusionSystems( R, AsFusionSystem( SmallFusionSystem( d.id ) ) ) ); fi;
  if Length( c ) <> 1 then Error( "this factor is not in factors.jsonl" ); fi;
  return c[1].id;
end;

BaseFactors := F -> SortedList( List( IndecomposableFactors( AsFusionSystem( F ) ), FSL_BaseFactor ) );
