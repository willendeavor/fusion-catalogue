# Rebuilds 2187.853, 1024.15 and 1024.16, whose Magma records contradict themselves, from what is sound in those records.
#
#   gap> Read( "gap-library/recover.g" );
#   gap> RecoveredSystemLines();              # their lines for systems/2187.jsonl and systems/1024.jsonl
#
# In these records the automorphisms are attached to the wrong generators of S. The Borel group S:Out_F(S) has a presentation
# of its own, so it is not affected, and neither is the finite group that the two records of order 2^10 contain.
#
#   2187.853   S is SmallGroup(2187, 956). A search of all saturated fusion systems on S finds five with an essential
#              subgroup: 2187.851, .852, .854 and .855, and this one. Its Aut_F(S) is conjugate in Aut(S) to the one that the
#              Borel group of the record gives. |Aut_F(E)|, its isomorphism type C2 x ASL(2,3), O_p(F) and the order of
#              foc(F) are those of the record too. For 2187.852 and .854 the type of Aut_F(E) and the class of Aut_F(S) differ.
#   1024.15    The group in the record is PSU3(8).2: its derived subgroup D is PSU3(8), and has trivial centraliser. The Sylow
#              2-subgroups of D intersect trivially, so F is the fusion system of N_G(E), with E a Sylow 2-subgroup of D.
#              N_G(S) is isomorphic to the Borel group of the record.
#   1024.16    The same for its record. N_G(E) is isomorphic for the two groups, so 1024.16 is the same fusion system as 1024.15.
#
# The lines can differ from the stored ones, because GAP can choose other generators. The fusion systems are isomorphic.
#
# Needs the packages FusionSystems and FusionConstructions, and the library of primitive groups.

Read( Concatenation( INPUT_FILENAME(){ [ 1 .. Length( INPUT_FILENAME() ) - Length( "recover.g" ) ] }, "complete.g" ) );
Read( Concatenation( FSL_Dir, "named.g" ) );

RecoveredSystemLines := function()
  local L, known, G, F, line;
  known := List( [ "2187.851", "2187.852", "2187.854", "2187.855" ], i -> AsFusionSystem( SmallFusionSystem( i ) ) );
  L := AllFusionSystems( SmallFusionGroup( "2187.956" ), rec( OpTriv := false, pPerfect := false ) );
  L := Filtered( L, F -> EssentialSubgroups( F ) <> [] and not ForAny( known, K -> FSL_Orders( K ) = FSL_Orders( F ) and IsIsomorphicFusionSystems( F, K ) ) );
  if Length( L ) <> 1 then Error( "there should be one other fusion system on SmallGroup(2187, 956)" ); fi;
  Print( FSL_Line( L[1], "2187.853", "2187.956" ), "\n" );
  G := AllPrimitiveGroups( NrMovedPoints, 513, Size, 2 * Size( PSU( 3, 8 ) ) )[1];
  F := GroupFusionSystem( Image( IsomorphismPcGroup( Normalizer( G, SylowSubgroup( DerivedSubgroup( G ), 2 ) ) ) ), 2 );
  line := NamedSystemLine( "1024.15", "1024.u17", F, IsomorphismGroups( UnderlyingGroup( F ), SmallFusionGroup( "1024.u17" ) ) );
  line := ReplacedString( line, "\"found_by\":\"named.g\",", "" );
  Print( line, "\n", ReplacedString( line, "\"1024.15\"", "\"1024.16\",\"duplicate_of\":\"1024.15\"" ), "\n" );
end;
