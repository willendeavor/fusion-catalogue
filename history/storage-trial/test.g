# DRAFT: compares loaded systems with the automisers in a finite group, computed from the group alone.
Read( Concatenation( DIR, "load.g" ) );
LoadPackage( "primgrp", false );
lines := Filtered( SplitString( StringFile( Concatenation( DIR, "example.jsonl" ) ), "\n" ), l -> l <> "" );
systems := List( lines, FS_Load );
for F in systems do
  Print( F.id, ": loaded, SmallGroup", IdGroup( F.S ), ", |Aut_F(S)| = ", F.aut_S.order, ", essentials ",
         List( F.essentials, e -> [ Size( e.E ), e.order ] ), "\n" );
od;

# Is there an isomorphism from S to a Sylow subgroup of G that turns every automiser of F into that of G?
SameAsGroup := function( F, G )
  local T, iso, parts, order, fits, alpha, phi;
  T := SylowSubgroup( G, F.p );
  iso := IsomorphismGroups( F.S, T );
  if iso = fail then return "S is different"; fi;
  parts := Concatenation( [ F.aut_S ], F.essentials );
  order := H -> Index( Normalizer( G, H ), Centralizer( G, H ) );
  fits := phi -> ForAll( parts, x -> ForAll( x.images, im -> RepresentativeAction( G,
            List( x.basis, b -> Image( phi, b ) ), List( im, b -> Image( phi, b ) ), OnTuples ) <> fail )
          and order( Image( phi, x.E ) ) = x.order );
  for alpha in RightTransversal( AutomorphismGroup( F.S ), F.aut_S.A ) do
    if fits( InverseGeneralMapping( alpha ) * iso ) then return true; fi;
  od;
  return false;
end;
Print( "27.1 = PSL(3,3): ", SameAsGroup( systems[1], PSL(3,3) ), "\n" );
Print( "27.4 = PSL(3,3): ", SameAsGroup( systems[2], PSL(3,3) ), "\n" );
McL := First( AllPrimitiveGroups( NrMovedPoints, 275 ), G -> Size( G ) = 898128000 );
Print( "729.571 = McL: ", SameAsGroup( systems[3], McL ), "\n" );
QUIT;
