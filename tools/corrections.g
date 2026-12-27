# The calculations behind corrections.py. Needs the GAP packages FusionSystems and FusionConstructions. Run it from the main folder:
#   gap tools/corrections.g

LoadPackage( "FusionSystems", false );; LoadPackage( "FusionConstructions", false );;
Read( "gap-library/read.g" );

Entry := i -> AsFusionSystem( SmallFusionSystem( 15625, i ) );;

# 15625.15 is reduced, so it is not the fusion system of a group with a normal subgroup of index 2 that contains S
F := Entry( 15 );;
A := First( F!.ess, P -> Size( P ) = 5^5 );;
Print( "15625.15: reduced ", IsReducedFusionSystem( F ), ", A abelian ", IsAbelian( A ), ", |Aut_F(A)| = ", Size( AutF( F, A ) ), "\n" );

# The only subsystem of index 2 in the fusion system of PSU6(4).4
F := Entry( 35 );;
O := PPrimeResidualOfFusionSystem( F );;
q := NaturalHomomorphismByNormalSubgroup( AutomizerOfS( F ), AutomizerOfS( O ) );;
Print( "O^p'(15625.35) is ", IdFusionSystem( O ), ", with quotient ", StructureDescription( ImagesSource( q ) ), "\n" );
T := FCN_PPrimeSubsystem( F, PreImage( q, First( AllSubgroups( ImagesSource( q ) ), U -> Size( U ) = 2 ) ) );;
Print( "The subsystem of index 2 is ", IdFusionSystem( T ), ", saturated ", IsSaturated( T ), "\n" );
QUIT;
