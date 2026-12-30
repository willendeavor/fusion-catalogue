# Checks indecomposable.txt: that no system in it is a direct product. And checks splittings.txt: splits every system in it again, and looks for an isomorphism from each part to the factor named
# there. Needs the packages FusionConstructions (https://github.com/willendeavor/FusionConstructions) and smallgrp.
#
#   gap -c "PART := 0;; PARTS := 12;;" tools/splittings.g        every 12th line, to run 12 of these at once

LoadPackage( "smallgrp", false );
if LoadPackage( "FusionConstructions", false ) <> true then Error( "FusionConstructions is needed" ); fi;
if not IsBoundGlobal( "PARTS" ) then PART := 0;; PARTS := 1;; fi;
SPL_Dir := INPUT_FILENAME(){ [ 1 .. Length( INPUT_FILENAME() ) - Length( "splittings.g" ) ] };;
Read( Concatenation( SPL_Dir, "../gap-library/read.g" ) );

# The names in the list that are not GAP's own
SPL_Names := rec( ("C2^2") := "C2 x C2", ("C3^2") := "C3 x C3", D4 := "D8", SD16 := "QD16", He3 := "(C3 x C3) : C3",
                  ("C9:C3") := "C9 : C3", ("He3:C3") := "(C9 x C3) : C3" );;
SPL_Name := function( name ) if IsBound( SPL_Names.(name) ) then return SPL_Names.(name); fi; return name; end;;

SPL_Known := NewDictionary( "", true );;
SPL_System := function( id )
  if LookupDictionary( SPL_Known, id ) = fail then AddDictionary( SPL_Known, id, AsFusionSystem( SmallFusionSystem( id ) ) ); fi;
  return LookupDictionary( SPL_Known, id );
end;;

# Whether the system R is the factor called name
SPL_Is := function( R, name )
  local S, h, A, inner, words, F;
  S := UnderlyingGroup( R );
  if not '/' in name then
    F := SPL_System( name );
    return Size( UnderlyingGroup( F ) ) = Size( S ) and OutFSOrder( F ) = OutFSOrder( R ) and
           Length( EssentialSubgroups( F ) ) = Length( EssentialSubgroups( R ) ) and IsIsomorphicFusionSystems( R, F );
  fi;
  words := SplitString( name, "/" );
  if Length( EssentialSubgroups( R ) ) > 0 or StructureDescription( S ) <> SPL_Name( words[1] ) then return false; fi;
  A := AutF( R, S ); h := NiceMonomorphism( A );
  inner := Image( h, Group( List( GeneratorsOfGroup( S ), s -> ConjugatorAutomorphism( S, s ) ), IdentityMapping( S ) ) );
  return StructureDescription( Image( h ) / inner ) = SPL_Name( words[2] );
end;;

SPL_Lines := Filtered( SplitString( StringFile( Concatenation( SPL_Dir, "splittings.txt" ) ), "\n" ), l -> l <> "" and l[1] <> '#' );;
good := 0;; bad := [];;
for k in Filtered( [ 1 .. Length( SPL_Lines ) ], k -> k mod PARTS = PART ) do
  words := SplitString( SPL_Lines[k], " " );       # the first is the ID and a colon. Names like He3:C3 have one too
  id := words[1]{ [ 1 .. Length( words[1] ) - 1 ] };
  left := words{ [ 2 .. Length( words ) ] };
  for R in IndecomposableFactors( SPL_System( id ) ) do
    i := PositionProperty( left, name -> SPL_Is( R, name ) );
    if i = fail then left := fail; break; fi;
    Remove( left, i );
  od;
  if left = [] then good := good + 1; else Add( bad, id ); fi;
od;
Print( good, " splittings confirmed, ", Length( bad ), " not: ", bad, "\n" );

SPL_IDs := [];;
for line in Filtered( SplitString( StringFile( Concatenation( SPL_Dir, "indecomposable.txt" ) ), "\n" ), l -> l <> "" and l[1] <> '#' ) do
  words := SplitString( line, " " );
  Append( SPL_IDs, List( words{ [ 2 .. Length( words ) ] }, i -> Concatenation( words[1]{ [ 1 .. Length( words[1] ) - 1 ] }, ".", i ) ) );
od;
SPL_IDs := SPL_IDs{ Filtered( [ 1 .. Length( SPL_IDs ) ], k -> k mod PARTS = PART ) };;
bad := Filtered( SPL_IDs, id -> SplittingOfFusionSystem( SPL_System( id ) ).type = "product" );;
Print( Length( SPL_IDs ) - Length( bad ), " confirmed to be indecomposable, ", Length( bad ), " not: ", bad, "\n" );
