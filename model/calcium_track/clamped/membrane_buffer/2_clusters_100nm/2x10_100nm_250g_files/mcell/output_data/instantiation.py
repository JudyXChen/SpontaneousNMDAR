# WARNING: This is an automatically generated file and will be overwritten
#          by CellBlender on the next model export.

import os
import shared
import mcell as m

from parameters import *
from subsystem import *
from geometry import *
MODEL_PATH = os.path.dirname(os.path.abspath(__file__))


# ---- instantiation ----

# ---- release sites ----

# ---- surface classes assignment ----

Cube.surface_class = Surface_cube
cylinder_side1.surface_class = Cylinder_side
cylinder_side2.surface_class = Cylinder_side
head_neck.surface_class = Ions_mushroom
Spine_base.surface_class = Ions_mushroom
Mushroom_dendrite_cylinder_reflect.surface_class = Cylinder_reflective
Mushroom_dendrite_PSD.surface_class = PSD
Mushroom_transparent.surface_class = Ions_mushroom
SA.surface_class = SA_membrane
# ---- compartments assignment ----

NMDAR_cluster_1 = m.ReleaseSite(
    name = 'NMDAR_cluster_1',
    complex = m.Complex('NMDAR_A_0', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_NMDAR_cluster_1,
    number_to_release = n_NMDAR_cluster_1
)

NMDAR_cluster_2 = m.ReleaseSite(
    name = 'NMDAR_cluster_2',
    complex = m.Complex('NMDAR_B_0', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_NMDAR_cluster_2,
    number_to_release = n_NMDAR_cluster_2
)

Release_Site_1 = m.ReleaseSite(
    name = 'Release_Site_1',
    complex = m.Complex('Ca2'),
    region = (Mushroom_transparent - SA),
    concentration = Ca_cyto_IC
)

Release_Site_2 = m.ReleaseSite(
    name = 'Release_Site_2',
    complex = m.Complex('PMCA', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_head,
    density = PMCA_IC_HEAD
)

Release_Site_3 = m.ReleaseSite(
    name = 'Release_Site_3',
    complex = m.Complex('PMCA', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_neck,
    density = PMCA_IC_NECK
)

Release_Site_4 = m.ReleaseSite(
    name = 'Release_Site_4',
    complex = m.Complex('NCX', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_head,
    density = NCX_IC_HEAD
)

Release_Site_5 = m.ReleaseSite(
    name = 'Release_Site_5',
    complex = m.Complex('NCX', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_neck,
    density = NCX_IC_NECK
)

Release_Site_6 = m.ReleaseSite(
    name = 'Release_Site_6',
    complex = m.Complex('Bm'),
    region = (Mushroom_transparent - SA),
    concentration = Bm_IC
)

Release_Site_7 = m.ReleaseSite(
    name = 'Release_Site_7',
    complex = m.Complex('Bf', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_spine,
    density = Bf_IC
)

VGCC_release = m.ReleaseSite(
    name = 'VGCC_release',
    complex = m.Complex('VGCC_0', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_spine,
    density = VSCC_IC
)

Release_Site_10 = m.ReleaseSite(
    name = 'Release_Site_10',
    complex = m.Complex('AMPAR_0', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PSD,
    number_to_release = n_AMPAR
)

glutamate_cluster_1 = m.ReleaseSite(
    name = 'glutamate_cluster_1',
    complex = m.Complex('glu'),
    shape = m.Shape.SPHERICAL,
    location = (0.017757051934798547, 0.047766488252414592, 1.6549830000000001),
    site_diameter = 0,
    number_to_release = n_glu_cluster_1
)

glutamate_cluster_2 = m.ReleaseSite(
    name = 'glutamate_cluster_2',
    complex = m.Complex('glu'),
    shape = m.Shape.SPHERICAL,
    location = (-6.38186569429105652e-03, -0.05084041133522986, 1.6551),
    site_diameter = 0,
    number_to_release = n_glu_cluster_2
)

Release_Site_17 = m.ReleaseSite(
    name = 'Release_Site_17',
    complex = m.Complex('PMCA', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_cylinder_receptors,
    density = PMCA_IC_HEAD
)

Release_Site_18 = m.ReleaseSite(
    name = 'Release_Site_18',
    complex = m.Complex('NCX', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_cylinder_receptors,
    density = NCX_IC_HEAD
)

Release_Site_19 = m.ReleaseSite(
    name = 'Release_Site_19',
    complex = m.Complex('IP3'),
    region = (Mushroom_dendrite - SA),
    concentration = IP3_IC
)

Release_Site_20 = m.ReleaseSite(
    name = 'Release_Site_20',
    complex = m.Complex('mGlur', orientation = m.Orientation.UP),
    region = (Mushroom_dendrite - Mushroom_dendrite_PSD),
    density = mGluR_IC
)

Release_Site_21 = m.ReleaseSite(
    name = 'Release_Site_21',
    complex = m.Complex('PLC', orientation = m.Orientation.UP),
    region = (Mushroom_dendrite - Mushroom_dendrite_PSD),
    density = PLC_IC
)

Release_Site_12 = m.ReleaseSite(
    name = 'Release_Site_12',
    complex = m.Complex('Ca2_ER'),
    region = SA,
    concentration = Ca_ER_IC
)

Release_Site_13 = m.ReleaseSite(
    name = 'Release_Site_13',
    complex = m.Complex('SERCAx', orientation = m.Orientation.UP),
    region = SA,
    density = SERCA_IC
)

Release_Site_14 = m.ReleaseSite(
    name = 'Release_Site_14',
    complex = m.Complex('RyR_C(a~0,i~0)', orientation = m.Orientation.UP),
    region = SA,
    number_to_release = n_RyR
)

Release_Site_22 = m.ReleaseSite(
    name = 'Release_Site_22',
    complex = m.Complex('IP3R(s1~0,s2~0,s3~0)', orientation = m.Orientation.UP),
    region = SA,
    density = IP3R_IC
)

# ---- create instantiation object and add components ----

instantiation = m.Instantiation()
instantiation.add_geometry_object(presynapse)
instantiation.add_geometry_object(Cube)
instantiation.add_geometry_object(cylinder_side1)
instantiation.add_geometry_object(cylinder_side2)
instantiation.add_geometry_object(head_neck)
instantiation.add_geometry_object(Spine_base)
instantiation.add_geometry_object(Mushroom_dendrite)
instantiation.add_geometry_object(Mushroom_transparent)
instantiation.add_geometry_object(SA)
instantiation.add_release_site(NMDAR_cluster_1)
instantiation.add_release_site(NMDAR_cluster_2)
instantiation.add_release_site(Release_Site_1)
instantiation.add_release_site(Release_Site_2)
instantiation.add_release_site(Release_Site_3)
instantiation.add_release_site(Release_Site_4)
instantiation.add_release_site(Release_Site_5)
instantiation.add_release_site(Release_Site_6)
instantiation.add_release_site(Release_Site_7)
instantiation.add_release_site(VGCC_release)
instantiation.add_release_site(Release_Site_10)
instantiation.add_release_site(glutamate_cluster_1)
instantiation.add_release_site(glutamate_cluster_2)
instantiation.add_release_site(Release_Site_17)
instantiation.add_release_site(Release_Site_18)
instantiation.add_release_site(Release_Site_19)
instantiation.add_release_site(Release_Site_20)
instantiation.add_release_site(Release_Site_21)
instantiation.add_release_site(Release_Site_12)
instantiation.add_release_site(Release_Site_13)
instantiation.add_release_site(Release_Site_14)
instantiation.add_release_site(Release_Site_22)

# load seed species information from bngl file
instantiation.load_bngl_compartments_and_seed_species(os.path.join(MODEL_PATH, 'model.bngl'), None, shared.parameter_overrides)

