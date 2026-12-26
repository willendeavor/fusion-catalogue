# Writes fusion systems of the package FusionSystems in the format of the library. The scripts that look for new ones read this file.

for name in [ "transgrp", "primgrp", "ctbllib", "smallgrp" ] do LoadPackage( name, false ); od;
if LoadPackage( "FusionSystems", false ) <> true then Error( "the package FusionSystems is needed" ); fi;

FSL_ToJson := function( x )
  if IsString( x ) and not IsEmpty( x ) then return Concatenation( "\"", x, "\"" ); fi;
  if IsList( x ) then return Concatenation( "[", JoinStringsWithSeparator( List( x, FSL_ToJson ), "," ), "]" ); fi;
  return String( x );
end;

# A system of the package as a line of the library. Its group has to have the generators of SmallFusionGroup( group ).
# The package can list a subgroup E with only a part of Aut_F(E), when the rest comes from larger essential subgroups. Then
# E may not be essential, and is left out. If it is, all of Aut_F(E) is written.
FSL_Line := function( G, id, group )
  local S, exps, part, aut, e, res, i, A, E, full, gens;
  S := UnderlyingGroup( G ); exps := x -> ExponentsOfPcElement( Pcgs( S ), x );
  part := function( basis, gens, order )
    return Concatenation( "\"order\":", String( order ), ",\"automorphisms\":",
                          FSL_ToJson( List( Filtered( gens, a -> not IsOne( a ) ), a -> List( basis, b -> exps( Image( a, b ) ) ) ) ) );
  end;
  aut := AutomizerOfS( G );
  res := Concatenation( "{\"id\":\"", id, "\",\"group\":\"", group, "\",\"aut_S\":{", part( AsList( Pcgs( S ) ), G!.autSgens, Size( aut ) ), "},\"essentials\":[" );
  e := [];
  for i in [ 1 .. Length( EssentialSubgroups( G ) ) ] do
    E := EssentialSubgroups( G )[i]; full := AutF( G, E ); gens := G!.essauts[i];
    if Size( FS_AutGroupByGenerators( Concatenation( gens, FS_AutSGenerators( G, E ) ), E ) ) < Size( full ) then
      if not FS_IsGenuineEssentialNode( G, FS_NodeOf( G, E )[1] ) then continue; fi;
      gens := GeneratorsOfGroup( full );
    fi;
    A := AsList( CanonicalPcgs( InducedPcgs( Pcgs( S ), E ) ) );
    Add( e, Concatenation( "{\"basis\":", FSL_ToJson( List( A, exps ) ), ",", part( A, gens, Size( full ) ), "}" ) );
  od;
  return Concatenation( res, JoinStringsWithSeparator( e, "," ), "]}" );
end;

# Orders that isomorphic systems have in common
FSL_Orders := G -> [ Size( AutomizerOfS( G ) ), SortedList( List( EssentialSubgroups( G ), E -> [ Size( E ), Size( AutF( G, E ) ) ] ) ) ];
