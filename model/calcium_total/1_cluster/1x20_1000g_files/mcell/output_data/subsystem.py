# WARNING: This is an automatically generated file and will be overwritten
#          by CellBlender on the next model export.

import os
import shared
import mcell as m

from parameters import *

# ---- subsystem ----

MODEL_PATH = os.path.dirname(os.path.abspath(__file__))

# Reactive PSD surface
PSD = m.SurfaceClass(
    name = 'PSD',
    type = m.SurfacePropertyType.REACTIVE
)

Surface_base = m.SurfaceClass(
    name = 'Surface_base',
    type = m.SurfacePropertyType.TRANSPARENT,
    affected_complex_pattern = m.Complex('Ca2', orientation = m.Orientation.DOWN)
)

Surface_cube = m.SurfaceClass(
    name = 'Surface_cube',
    type = m.SurfacePropertyType.ABSORPTIVE,
    affected_complex_pattern = m.AllMolecules
)

Ions_mushroom = m.SurfaceClass(
    name = 'Ions_mushroom',
    type = m.SurfacePropertyType.TRANSPARENT,
    affected_complex_pattern = m.AllMolecules
)

Cylinder_reflective = m.SurfaceClass(
    name = 'Cylinder_reflective',
    type = m.SurfacePropertyType.REFLECTIVE,
    affected_complex_pattern = m.AllMolecules
)

Cylinder_side = m.SurfaceClass(
    name = 'Cylinder_side',
    type = m.SurfacePropertyType.TRANSPARENT,
    affected_complex_pattern = m.AllMolecules
)

SA_membrane = m.SurfaceClass(
    name = 'SA_membrane',
    type = m.SurfacePropertyType.REFLECTIVE,
    affected_complex_pattern = m.AllMolecules
)

rxn_SERCA_leak = m.ReactionRule(
    name = 'rxn_SERCA_leak',
    reactants = [ m.Complex('Ca2_ER@IN', compartment_name = 'IN'), m.Complex('SA_membrane', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Ca2@OUT', compartment_name = 'OUT') ],
    fwd_rate = k_SERCA_leak
)

rxn_PMCA = m.ReactionRule(
    name = 'rxn_PMCA',
    reactants = [ m.Complex('PMCA1', orientation = m.Orientation.UP) ],
    products = [ m.Complex('PMCA', orientation = m.Orientation.UP) ],
    fwd_rate = k_PMCA_3
)

rxn_NCX = m.ReactionRule(
    name = 'rxn_NCX',
    reactants = [ m.Complex('NCX1', orientation = m.Orientation.UP) ],
    products = [ m.Complex('NCX', orientation = m.Orientation.UP) ],
    fwd_rate = k_NCX_3
)

rxn_SERCA_x2y2f = m.ReactionRule(
    name = 'rxn_SERCA_x2y2f',
    reactants = [ m.Complex('SERCAx2', orientation = m.Orientation.UP) ],
    products = [ m.Complex('SERCAy2', orientation = m.Orientation.UP) ],
    fwd_rate = k_SERCA_x2y2
)

rxn_SERCA_x2y2r = m.ReactionRule(
    name = 'rxn_SERCA_x2y2r',
    reactants = [ m.Complex('SERCAy2', orientation = m.Orientation.UP) ],
    products = [ m.Complex('SERCAx2', orientation = m.Orientation.UP) ],
    fwd_rate = k_SERCA_y2x2
)

background_20_f = m.ReactionRule(
    name = 'background_20_f',
    reactants = [ m.Complex('SERCAy', orientation = m.Orientation.UP) ],
    products = [ m.Complex('SERCAx', orientation = m.Orientation.UP) ],
    fwd_rate = k_SERCA_y0x0
)

background_20_r = m.ReactionRule(
    name = 'background_20_r',
    reactants = [ m.Complex('SERCAx', orientation = m.Orientation.UP) ],
    products = [ m.Complex('SERCAy', orientation = m.Orientation.UP) ],
    fwd_rate = k_SERCA_x0y0
)

background_23_f = m.ReactionRule(
    name = 'background_23_f',
    reactants = [ m.Complex('AMPAR_2', orientation = m.Orientation.UP) ],
    products = [ m.Complex('AMPAR', orientation = m.Orientation.UP) ],
    fwd_rate = k_AMPAR_C20
)

background_23_r = m.ReactionRule(
    name = 'background_23_r',
    reactants = [ m.Complex('AMPAR', orientation = m.Orientation.UP) ],
    products = [ m.Complex('AMPAR_2', orientation = m.Orientation.UP) ],
    fwd_rate = k_AMPAR_0C2
)

background_24_f = m.ReactionRule(
    name = 'background_24_f',
    reactants = [ m.Complex('AMPAR_1', orientation = m.Orientation.UP) ],
    products = [ m.Complex('AMPAR_3', orientation = m.Orientation.UP) ],
    fwd_rate = k_AMPAR_C1C3
)

background_24_r = m.ReactionRule(
    name = 'background_24_r',
    reactants = [ m.Complex('AMPAR_3', orientation = m.Orientation.UP) ],
    products = [ m.Complex('AMPAR_1', orientation = m.Orientation.UP) ],
    fwd_rate = k_AMPAR_C3C1
)

background_26_f = m.ReactionRule(
    name = 'background_26_f',
    reactants = [ m.Complex('AMPAR_2', orientation = m.Orientation.UP) ],
    products = [ m.Complex('AMPAR_4', orientation = m.Orientation.UP) ],
    fwd_rate = k_AMPAR_C2C4
)

background_26_r = m.ReactionRule(
    name = 'background_26_r',
    reactants = [ m.Complex('AMPAR_4', orientation = m.Orientation.UP) ],
    products = [ m.Complex('AMPAR_2', orientation = m.Orientation.UP) ],
    fwd_rate = k_AMPAR_C4C2
)

background_27_f = m.ReactionRule(
    name = 'background_27_f',
    reactants = [ m.Complex('AMPAR_4', orientation = m.Orientation.UP) ],
    products = [ m.Complex('AMPAR_5', orientation = m.Orientation.UP) ],
    fwd_rate = k_AMPAR_C4C5
)

background_27_r = m.ReactionRule(
    name = 'background_27_r',
    reactants = [ m.Complex('AMPAR_5', orientation = m.Orientation.UP) ],
    products = [ m.Complex('AMPAR_4', orientation = m.Orientation.UP) ],
    fwd_rate = k_AMPAR_C5C4
)

background_28_f = m.ReactionRule(
    name = 'background_28_f',
    reactants = [ m.Complex('AMPAR_5', orientation = m.Orientation.UP) ],
    products = [ m.Complex('AMPAR', orientation = m.Orientation.UP) ],
    fwd_rate = k_AMPAR_C50
)

background_28_r = m.ReactionRule(
    name = 'background_28_r',
    reactants = [ m.Complex('AMPAR', orientation = m.Orientation.UP) ],
    products = [ m.Complex('AMPAR_5', orientation = m.Orientation.UP) ],
    fwd_rate = k_AMPAR_0C5
)

background_61 = m.ReactionRule(
    name = 'background_61',
    reactants = [ m.Complex('RyR_O(a~0)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_C(a~0)', orientation = m.Orientation.UP) ],
    fwd_rate = beta
)

background_62 = m.ReactionRule(
    name = 'background_62',
    reactants = [ m.Complex('RyR_O(a~1)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_C(a~1)', orientation = m.Orientation.UP) ],
    fwd_rate = beta
)

background_63 = m.ReactionRule(
    name = 'background_63',
    reactants = [ m.Complex('RyR_O(a~2)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_C(a~2)', orientation = m.Orientation.UP) ],
    fwd_rate = beta
)

background_64 = m.ReactionRule(
    name = 'background_64',
    reactants = [ m.Complex('RyR_O(a~3)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_C(a~3)', orientation = m.Orientation.UP) ],
    fwd_rate = beta
)

background_65_f = m.ReactionRule(
    name = 'background_65_f',
    reactants = [ m.Complex('RyR_C(a~4)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_O(a~4)', orientation = m.Orientation.UP) ],
    fwd_rate = alpha
)

background_65_r = m.ReactionRule(
    name = 'background_65_r',
    reactants = [ m.Complex('RyR_O(a~4)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_C(a~4)', orientation = m.Orientation.UP) ],
    fwd_rate = beta
)

background_66_f = m.ReactionRule(
    name = 'background_66_f',
    reactants = [ m.Complex('RyR_CI', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_OI', orientation = m.Orientation.UP) ],
    fwd_rate = alpha
)

background_66_r = m.ReactionRule(
    name = 'background_66_r',
    reactants = [ m.Complex('RyR_OI', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_CI', orientation = m.Orientation.UP) ],
    fwd_rate = beta
)

background_67 = m.ReactionRule(
    name = 'background_67',
    reactants = [ m.Complex('RyR_CI(i~0)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_C(i~0)', orientation = m.Orientation.UP) ],
    fwd_rate = gamma
)

background_68_f = m.ReactionRule(
    name = 'background_68_f',
    reactants = [ m.Complex('RyR_C(i~1)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_CI(i~1)', orientation = m.Orientation.UP) ],
    fwd_rate = delta1
)

background_68_r = m.ReactionRule(
    name = 'background_68_r',
    reactants = [ m.Complex('RyR_CI(i~1)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_C(i~1)', orientation = m.Orientation.UP) ],
    fwd_rate = gamma
)

background_69_f = m.ReactionRule(
    name = 'background_69_f',
    reactants = [ m.Complex('RyR_C(i~2)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_CI(i~2)', orientation = m.Orientation.UP) ],
    fwd_rate = delta1
)

background_69_r = m.ReactionRule(
    name = 'background_69_r',
    reactants = [ m.Complex('RyR_CI(i~2)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_C(i~2)', orientation = m.Orientation.UP) ],
    fwd_rate = gamma
)

background_70_f = m.ReactionRule(
    name = 'background_70_f',
    reactants = [ m.Complex('RyR_C(i~3)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_CI(i~3)', orientation = m.Orientation.UP) ],
    fwd_rate = delta1
)

background_70_r = m.ReactionRule(
    name = 'background_70_r',
    reactants = [ m.Complex('RyR_CI(i~3)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_C(i~3)', orientation = m.Orientation.UP) ],
    fwd_rate = gamma
)

background_71_f = m.ReactionRule(
    name = 'background_71_f',
    reactants = [ m.Complex('RyR_C(i~4)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_CI(i~4)', orientation = m.Orientation.UP) ],
    fwd_rate = delta1
)

background_71_r = m.ReactionRule(
    name = 'background_71_r',
    reactants = [ m.Complex('RyR_CI(i~4)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_C(i~4)', orientation = m.Orientation.UP) ],
    fwd_rate = gamma
)

background_72 = m.ReactionRule(
    name = 'background_72',
    reactants = [ m.Complex('RyR_OI(i~0)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_O(i~0)', orientation = m.Orientation.UP) ],
    fwd_rate = gamma
)

background_73_f = m.ReactionRule(
    name = 'background_73_f',
    reactants = [ m.Complex('RyR_O(i~1)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_OI(i~1)', orientation = m.Orientation.UP) ],
    fwd_rate = delta
)

background_73_r = m.ReactionRule(
    name = 'background_73_r',
    reactants = [ m.Complex('RyR_OI(i~1)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_O(i~1)', orientation = m.Orientation.UP) ],
    fwd_rate = gamma
)

background_74_f = m.ReactionRule(
    name = 'background_74_f',
    reactants = [ m.Complex('RyR_O(i~2)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_OI(i~2)', orientation = m.Orientation.UP) ],
    fwd_rate = delta
)

background_74_r = m.ReactionRule(
    name = 'background_74_r',
    reactants = [ m.Complex('RyR_OI(i~2)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_O(i~2)', orientation = m.Orientation.UP) ],
    fwd_rate = gamma
)

background_75_f = m.ReactionRule(
    name = 'background_75_f',
    reactants = [ m.Complex('RyR_O(i~3)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_OI(i~3)', orientation = m.Orientation.UP) ],
    fwd_rate = delta
)

background_75_r = m.ReactionRule(
    name = 'background_75_r',
    reactants = [ m.Complex('RyR_OI(i~3)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_O(i~3)', orientation = m.Orientation.UP) ],
    fwd_rate = gamma
)

background_76_f = m.ReactionRule(
    name = 'background_76_f',
    reactants = [ m.Complex('RyR_O(i~4)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_OI(i~4)', orientation = m.Orientation.UP) ],
    fwd_rate = delta
)

background_76_r = m.ReactionRule(
    name = 'background_76_r',
    reactants = [ m.Complex('RyR_OI(i~4)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_O(i~4)', orientation = m.Orientation.UP) ],
    fwd_rate = gamma
)

background_120_f = m.ReactionRule(
    name = 'background_120_f',
    reactants = [ m.Complex('PLC_Ca', orientation = m.Orientation.UP) ],
    products = [ m.Complex('PLC_Ca_PIP2', orientation = m.Orientation.UP) ],
    fwd_rate = k_PLC_Ca_fPIP2
)

background_120_r = m.ReactionRule(
    name = 'background_120_r',
    reactants = [ m.Complex('PLC_Ca_PIP2', orientation = m.Orientation.UP) ],
    products = [ m.Complex('PLC_Ca', orientation = m.Orientation.UP) ],
    fwd_rate = k_PLC_Ca_bPIP2
)

sNMDAR_gating_3_f = m.ReactionRule(
    name = 'sNMDAR_gating_3_f',
    reactants = [ m.Complex('sNMDAR_2', orientation = m.Orientation.UP) ],
    products = [ m.Complex('sNMDAR', orientation = m.Orientation.UP) ],
    fwd_rate = k_C20
)

sNMDAR_gating_3_r = m.ReactionRule(
    name = 'sNMDAR_gating_3_r',
    reactants = [ m.Complex('sNMDAR', orientation = m.Orientation.UP) ],
    products = [ m.Complex('sNMDAR_2', orientation = m.Orientation.UP) ],
    fwd_rate = k_0C2
)

sNMDAR_gating_4_f = m.ReactionRule(
    name = 'sNMDAR_gating_4_f',
    reactants = [ m.Complex('sNMDAR_2', orientation = m.Orientation.UP) ],
    products = [ m.Complex('sNMDAR_D', orientation = m.Orientation.UP) ],
    fwd_rate = k_C2D
)

sNMDAR_gating_4_r = m.ReactionRule(
    name = 'sNMDAR_gating_4_r',
    reactants = [ m.Complex('sNMDAR_D', orientation = m.Orientation.UP) ],
    products = [ m.Complex('sNMDAR_2', orientation = m.Orientation.UP) ],
    fwd_rate = k_DC2
)

sNMDAR_gating_7_f = m.ReactionRule(
    name = 'sNMDAR_gating_7_f',
    reactants = [ m.Complex('sNMDAR_2B', orientation = m.Orientation.UP) ],
    products = [ m.Complex('sNMDAR_B', orientation = m.Orientation.UP) ],
    fwd_rate = k_C20b
)

sNMDAR_gating_7_r = m.ReactionRule(
    name = 'sNMDAR_gating_7_r',
    reactants = [ m.Complex('sNMDAR_B', orientation = m.Orientation.UP) ],
    products = [ m.Complex('sNMDAR_2B', orientation = m.Orientation.UP) ],
    fwd_rate = k_0C2b
)

sNMDAR_gating_8_f = m.ReactionRule(
    name = 'sNMDAR_gating_8_f',
    reactants = [ m.Complex('sNMDAR_2B', orientation = m.Orientation.UP) ],
    products = [ m.Complex('sNMDAR_DB', orientation = m.Orientation.UP) ],
    fwd_rate = k_C2D
)

sNMDAR_gating_8_r = m.ReactionRule(
    name = 'sNMDAR_gating_8_r',
    reactants = [ m.Complex('sNMDAR_DB', orientation = m.Orientation.UP) ],
    products = [ m.Complex('sNMDAR_2B', orientation = m.Orientation.UP) ],
    fwd_rate = k_DC2
)

rxn_sNMDAR_block = m.ReactionRule(
    name = 'rxn_sNMDAR_block',
    reactants = [ m.Complex('sNMDAR', orientation = m.Orientation.UP) ],
    products = [ m.Complex('sNMDAR_B', orientation = m.Orientation.UP) ],
    fwd_rate = k_NMDAR_block
)

rxn_sNMDAR_unblock = m.ReactionRule(
    name = 'rxn_sNMDAR_unblock',
    reactants = [ m.Complex('sNMDAR_B', orientation = m.Orientation.UP) ],
    products = [ m.Complex('sNMDAR', orientation = m.Orientation.UP) ],
    fwd_rate = k_NMDAR_unblock
)

rxn_sVGCC_1_forward = m.ReactionRule(
    name = 'rxn_sVGCC_1_forward',
    reactants = [ m.Complex('sVGCC_0', orientation = m.Orientation.UP) ],
    products = [ m.Complex('sVGCC_1', orientation = m.Orientation.UP) ],
    fwd_rate = k_VSCC_1_forward
)

rxn_sVGCC_1_reverse = m.ReactionRule(
    name = 'rxn_sVGCC_1_reverse',
    reactants = [ m.Complex('sVGCC_1', orientation = m.Orientation.UP) ],
    products = [ m.Complex('sVGCC_0', orientation = m.Orientation.UP) ],
    fwd_rate = k_VSCC_1_reverse
)

rxn_sVGCC_2_forward = m.ReactionRule(
    name = 'rxn_sVGCC_2_forward',
    reactants = [ m.Complex('sVGCC_1', orientation = m.Orientation.UP) ],
    products = [ m.Complex('sVGCC_2', orientation = m.Orientation.UP) ],
    fwd_rate = k_VSCC_2_forward
)

rxn_sVGCC_2_reverse = m.ReactionRule(
    name = 'rxn_sVGCC_2_reverse',
    reactants = [ m.Complex('sVGCC_2', orientation = m.Orientation.UP) ],
    products = [ m.Complex('sVGCC_1', orientation = m.Orientation.UP) ],
    fwd_rate = k_VSCC_2_reverse
)

rxn_sVGCC_3_forward = m.ReactionRule(
    name = 'rxn_sVGCC_3_forward',
    reactants = [ m.Complex('sVGCC_2', orientation = m.Orientation.UP) ],
    products = [ m.Complex('sVGCC_3', orientation = m.Orientation.UP) ],
    fwd_rate = k_VSCC_3_forward
)

rxn_sVGCC_3_reverse = m.ReactionRule(
    name = 'rxn_sVGCC_3_reverse',
    reactants = [ m.Complex('sVGCC_3', orientation = m.Orientation.UP) ],
    products = [ m.Complex('sVGCC_2', orientation = m.Orientation.UP) ],
    fwd_rate = k_VSCC_3_reverse
)

rxn_sVGCC_4_forward = m.ReactionRule(
    name = 'rxn_sVGCC_4_forward',
    reactants = [ m.Complex('sVGCC_3', orientation = m.Orientation.UP) ],
    products = [ m.Complex('sVGCC', orientation = m.Orientation.UP) ],
    fwd_rate = k_VSCC_4_forward
)

rxn_sVGCC_4_reverse = m.ReactionRule(
    name = 'rxn_sVGCC_4_reverse',
    reactants = [ m.Complex('sVGCC', orientation = m.Orientation.UP) ],
    products = [ m.Complex('sVGCC_3', orientation = m.Orientation.UP) ],
    fwd_rate = k_VSCC_4_reverse
)

# ---- create subsystem object and add components ----

subsystem = m.Subsystem()
subsystem.add_surface_class(PSD)
subsystem.add_surface_class(Surface_base)
subsystem.add_surface_class(Surface_cube)
subsystem.add_surface_class(Ions_mushroom)
subsystem.add_surface_class(Cylinder_reflective)
subsystem.add_surface_class(Cylinder_side)
subsystem.add_surface_class(SA_membrane)
subsystem.add_reaction_rule(rxn_SERCA_leak)
subsystem.add_reaction_rule(rxn_PMCA)
subsystem.add_reaction_rule(rxn_NCX)
subsystem.add_reaction_rule(rxn_SERCA_x2y2f)
subsystem.add_reaction_rule(rxn_SERCA_x2y2r)
subsystem.add_reaction_rule(background_20_f)
subsystem.add_reaction_rule(background_20_r)
subsystem.add_reaction_rule(background_23_f)
subsystem.add_reaction_rule(background_23_r)
subsystem.add_reaction_rule(background_24_f)
subsystem.add_reaction_rule(background_24_r)
subsystem.add_reaction_rule(background_26_f)
subsystem.add_reaction_rule(background_26_r)
subsystem.add_reaction_rule(background_27_f)
subsystem.add_reaction_rule(background_27_r)
subsystem.add_reaction_rule(background_28_f)
subsystem.add_reaction_rule(background_28_r)
subsystem.add_reaction_rule(background_61)
subsystem.add_reaction_rule(background_62)
subsystem.add_reaction_rule(background_63)
subsystem.add_reaction_rule(background_64)
subsystem.add_reaction_rule(background_65_f)
subsystem.add_reaction_rule(background_65_r)
subsystem.add_reaction_rule(background_66_f)
subsystem.add_reaction_rule(background_66_r)
subsystem.add_reaction_rule(background_67)
subsystem.add_reaction_rule(background_68_f)
subsystem.add_reaction_rule(background_68_r)
subsystem.add_reaction_rule(background_69_f)
subsystem.add_reaction_rule(background_69_r)
subsystem.add_reaction_rule(background_70_f)
subsystem.add_reaction_rule(background_70_r)
subsystem.add_reaction_rule(background_71_f)
subsystem.add_reaction_rule(background_71_r)
subsystem.add_reaction_rule(background_72)
subsystem.add_reaction_rule(background_73_f)
subsystem.add_reaction_rule(background_73_r)
subsystem.add_reaction_rule(background_74_f)
subsystem.add_reaction_rule(background_74_r)
subsystem.add_reaction_rule(background_75_f)
subsystem.add_reaction_rule(background_75_r)
subsystem.add_reaction_rule(background_76_f)
subsystem.add_reaction_rule(background_76_r)
subsystem.add_reaction_rule(background_120_f)
subsystem.add_reaction_rule(background_120_r)
subsystem.add_reaction_rule(sNMDAR_gating_3_f)
subsystem.add_reaction_rule(sNMDAR_gating_3_r)
subsystem.add_reaction_rule(sNMDAR_gating_4_f)
subsystem.add_reaction_rule(sNMDAR_gating_4_r)
subsystem.add_reaction_rule(sNMDAR_gating_7_f)
subsystem.add_reaction_rule(sNMDAR_gating_7_r)
subsystem.add_reaction_rule(sNMDAR_gating_8_f)
subsystem.add_reaction_rule(sNMDAR_gating_8_r)
subsystem.add_reaction_rule(rxn_sNMDAR_block)
subsystem.add_reaction_rule(rxn_sNMDAR_unblock)
subsystem.add_reaction_rule(rxn_sVGCC_1_forward)
subsystem.add_reaction_rule(rxn_sVGCC_1_reverse)
subsystem.add_reaction_rule(rxn_sVGCC_2_forward)
subsystem.add_reaction_rule(rxn_sVGCC_2_reverse)
subsystem.add_reaction_rule(rxn_sVGCC_3_forward)
subsystem.add_reaction_rule(rxn_sVGCC_3_reverse)
subsystem.add_reaction_rule(rxn_sVGCC_4_forward)
subsystem.add_reaction_rule(rxn_sVGCC_4_reverse)

# load subsystem information from bngl file
subsystem.load_bngl_molecule_types_and_reaction_rules(os.path.join(MODEL_PATH, 'model.bngl'), shared.parameter_overrides)

# set additional information about species and molecule types that cannot be stored in BNGL,
# elementary molecule types are already in the subsystem after they were loaded from BNGL
def set_bngl_molecule_types_info(subsystem):
    AMPAR = subsystem.find_elementary_molecule_type('AMPAR')
    assert AMPAR, "Elementary molecule type 'AMPAR' was not found"
    AMPAR.diffusion_constant_2d = 0

    AMPAR_0 = subsystem.find_elementary_molecule_type('AMPAR_0')
    assert AMPAR_0, "Elementary molecule type 'AMPAR_0' was not found"
    AMPAR_0.diffusion_constant_2d = 0

    AMPAR_1 = subsystem.find_elementary_molecule_type('AMPAR_1')
    assert AMPAR_1, "Elementary molecule type 'AMPAR_1' was not found"
    AMPAR_1.diffusion_constant_2d = 0

    AMPAR_2 = subsystem.find_elementary_molecule_type('AMPAR_2')
    assert AMPAR_2, "Elementary molecule type 'AMPAR_2' was not found"
    AMPAR_2.diffusion_constant_2d = 0

    AMPAR_3 = subsystem.find_elementary_molecule_type('AMPAR_3')
    assert AMPAR_3, "Elementary molecule type 'AMPAR_3' was not found"
    AMPAR_3.diffusion_constant_2d = 0

    AMPAR_4 = subsystem.find_elementary_molecule_type('AMPAR_4')
    assert AMPAR_4, "Elementary molecule type 'AMPAR_4' was not found"
    AMPAR_4.diffusion_constant_2d = 0

    AMPAR_5 = subsystem.find_elementary_molecule_type('AMPAR_5')
    assert AMPAR_5, "Elementary molecule type 'AMPAR_5' was not found"
    AMPAR_5.diffusion_constant_2d = 0

    Bf = subsystem.find_elementary_molecule_type('Bf')
    assert Bf, "Elementary molecule type 'Bf' was not found"
    Bf.diffusion_constant_3d = 0

    Bm = subsystem.find_elementary_molecule_type('Bm')
    assert Bm, "Elementary molecule type 'Bm' was not found"
    Bm.diffusion_constant_3d = D_Bm

    Ca2 = subsystem.find_elementary_molecule_type('Ca2')
    assert Ca2, "Elementary molecule type 'Ca2' was not found"
    Ca2.diffusion_constant_3d = D_Ca2

    Ca2_ER = subsystem.find_elementary_molecule_type('Ca2_ER')
    assert Ca2_ER, "Elementary molecule type 'Ca2_ER' was not found"
    Ca2_ER.diffusion_constant_3d = D_Ca2_ER

    CaBf = subsystem.find_elementary_molecule_type('CaBf')
    assert CaBf, "Elementary molecule type 'CaBf' was not found"
    CaBf.diffusion_constant_3d = 0

    CaBm = subsystem.find_elementary_molecule_type('CaBm')
    assert CaBm, "Elementary molecule type 'CaBm' was not found"
    CaBm.diffusion_constant_3d = D_CaBm

    IP3 = subsystem.find_elementary_molecule_type('IP3')
    assert IP3, "Elementary molecule type 'IP3' was not found"
    IP3.diffusion_constant_3d = D_IP3

    IP3R = subsystem.find_elementary_molecule_type('IP3R')
    assert IP3R, "Elementary molecule type 'IP3R' was not found"
    IP3R.diffusion_constant_2d = 0

    NCX = subsystem.find_elementary_molecule_type('NCX')
    assert NCX, "Elementary molecule type 'NCX' was not found"
    NCX.diffusion_constant_2d = 0

    NCX1 = subsystem.find_elementary_molecule_type('NCX1')
    assert NCX1, "Elementary molecule type 'NCX1' was not found"
    NCX1.diffusion_constant_2d = 0

    PLC = subsystem.find_elementary_molecule_type('PLC')
    assert PLC, "Elementary molecule type 'PLC' was not found"
    PLC.diffusion_constant_2d = 0

    PLC_Ca = subsystem.find_elementary_molecule_type('PLC_Ca')
    assert PLC_Ca, "Elementary molecule type 'PLC_Ca' was not found"
    PLC_Ca.diffusion_constant_2d = 0

    PLC_Ca_PIP2 = subsystem.find_elementary_molecule_type('PLC_Ca_PIP2')
    assert PLC_Ca_PIP2, "Elementary molecule type 'PLC_Ca_PIP2' was not found"
    PLC_Ca_PIP2.diffusion_constant_2d = 0

    PMCA = subsystem.find_elementary_molecule_type('PMCA')
    assert PMCA, "Elementary molecule type 'PMCA' was not found"
    PMCA.diffusion_constant_2d = 0

    PMCA1 = subsystem.find_elementary_molecule_type('PMCA1')
    assert PMCA1, "Elementary molecule type 'PMCA1' was not found"
    PMCA1.diffusion_constant_2d = 0

    RyR_C = subsystem.find_elementary_molecule_type('RyR_C')
    assert RyR_C, "Elementary molecule type 'RyR_C' was not found"
    RyR_C.diffusion_constant_2d = 0

    RyR_CI = subsystem.find_elementary_molecule_type('RyR_CI')
    assert RyR_CI, "Elementary molecule type 'RyR_CI' was not found"
    RyR_CI.diffusion_constant_2d = 0

    RyR_O = subsystem.find_elementary_molecule_type('RyR_O')
    assert RyR_O, "Elementary molecule type 'RyR_O' was not found"
    RyR_O.diffusion_constant_2d = 0

    RyR_OI = subsystem.find_elementary_molecule_type('RyR_OI')
    assert RyR_OI, "Elementary molecule type 'RyR_OI' was not found"
    RyR_OI.diffusion_constant_2d = 0

    SERCAx = subsystem.find_elementary_molecule_type('SERCAx')
    assert SERCAx, "Elementary molecule type 'SERCAx' was not found"
    SERCAx.diffusion_constant_2d = 0

    SERCAx1 = subsystem.find_elementary_molecule_type('SERCAx1')
    assert SERCAx1, "Elementary molecule type 'SERCAx1' was not found"
    SERCAx1.diffusion_constant_2d = 0

    SERCAx2 = subsystem.find_elementary_molecule_type('SERCAx2')
    assert SERCAx2, "Elementary molecule type 'SERCAx2' was not found"
    SERCAx2.diffusion_constant_2d = 0

    SERCAy = subsystem.find_elementary_molecule_type('SERCAy')
    assert SERCAy, "Elementary molecule type 'SERCAy' was not found"
    SERCAy.diffusion_constant_2d = 0

    SERCAy1 = subsystem.find_elementary_molecule_type('SERCAy1')
    assert SERCAy1, "Elementary molecule type 'SERCAy1' was not found"
    SERCAy1.diffusion_constant_2d = 0

    SERCAy2 = subsystem.find_elementary_molecule_type('SERCAy2')
    assert SERCAy2, "Elementary molecule type 'SERCAy2' was not found"
    SERCAy2.diffusion_constant_2d = 0

    glu = subsystem.find_elementary_molecule_type('glu')
    assert glu, "Elementary molecule type 'glu' was not found"
    glu.diffusion_constant_3d = D_glu

    mGlur = subsystem.find_elementary_molecule_type('mGlur')
    assert mGlur, "Elementary molecule type 'mGlur' was not found"
    mGlur.diffusion_constant_2d = 0

    mGlur_Glu = subsystem.find_elementary_molecule_type('mGlur_Glu')
    assert mGlur_Glu, "Elementary molecule type 'mGlur_Glu' was not found"
    mGlur_Glu.diffusion_constant_2d = 0

    mGlur_Glu_Glu = subsystem.find_elementary_molecule_type('mGlur_Glu_Glu')
    assert mGlur_Glu_Glu, "Elementary molecule type 'mGlur_Glu_Glu' was not found"
    mGlur_Glu_Glu.diffusion_constant_2d = 0

    sNMDAR = subsystem.find_elementary_molecule_type('sNMDAR')
    assert sNMDAR, "Elementary molecule type 'sNMDAR' was not found"
    sNMDAR.diffusion_constant_2d = 0

    sNMDAR_0 = subsystem.find_elementary_molecule_type('sNMDAR_0')
    assert sNMDAR_0, "Elementary molecule type 'sNMDAR_0' was not found"
    sNMDAR_0.diffusion_constant_2d = 0

    sNMDAR_0B = subsystem.find_elementary_molecule_type('sNMDAR_0B')
    assert sNMDAR_0B, "Elementary molecule type 'sNMDAR_0B' was not found"
    sNMDAR_0B.diffusion_constant_2d = 0

    sNMDAR_1 = subsystem.find_elementary_molecule_type('sNMDAR_1')
    assert sNMDAR_1, "Elementary molecule type 'sNMDAR_1' was not found"
    sNMDAR_1.diffusion_constant_2d = 0

    sNMDAR_1B = subsystem.find_elementary_molecule_type('sNMDAR_1B')
    assert sNMDAR_1B, "Elementary molecule type 'sNMDAR_1B' was not found"
    sNMDAR_1B.diffusion_constant_2d = 0

    sNMDAR_2 = subsystem.find_elementary_molecule_type('sNMDAR_2')
    assert sNMDAR_2, "Elementary molecule type 'sNMDAR_2' was not found"
    sNMDAR_2.diffusion_constant_2d = 0

    sNMDAR_2B = subsystem.find_elementary_molecule_type('sNMDAR_2B')
    assert sNMDAR_2B, "Elementary molecule type 'sNMDAR_2B' was not found"
    sNMDAR_2B.diffusion_constant_2d = 0

    sNMDAR_B = subsystem.find_elementary_molecule_type('sNMDAR_B')
    assert sNMDAR_B, "Elementary molecule type 'sNMDAR_B' was not found"
    sNMDAR_B.diffusion_constant_2d = 0

    sNMDAR_D = subsystem.find_elementary_molecule_type('sNMDAR_D')
    assert sNMDAR_D, "Elementary molecule type 'sNMDAR_D' was not found"
    sNMDAR_D.diffusion_constant_2d = 0

    sNMDAR_DB = subsystem.find_elementary_molecule_type('sNMDAR_DB')
    assert sNMDAR_DB, "Elementary molecule type 'sNMDAR_DB' was not found"
    sNMDAR_DB.diffusion_constant_2d = 0

    sVGCC = subsystem.find_elementary_molecule_type('sVGCC')
    assert sVGCC, "Elementary molecule type 'sVGCC' was not found"
    sVGCC.diffusion_constant_2d = 0

    sVGCC_0 = subsystem.find_elementary_molecule_type('sVGCC_0')
    assert sVGCC_0, "Elementary molecule type 'sVGCC_0' was not found"
    sVGCC_0.diffusion_constant_2d = 0

    sVGCC_1 = subsystem.find_elementary_molecule_type('sVGCC_1')
    assert sVGCC_1, "Elementary molecule type 'sVGCC_1' was not found"
    sVGCC_1.diffusion_constant_2d = 0

    sVGCC_2 = subsystem.find_elementary_molecule_type('sVGCC_2')
    assert sVGCC_2, "Elementary molecule type 'sVGCC_2' was not found"
    sVGCC_2.diffusion_constant_2d = 0

    sVGCC_3 = subsystem.find_elementary_molecule_type('sVGCC_3')
    assert sVGCC_3, "Elementary molecule type 'sVGCC_3' was not found"
    sVGCC_3.diffusion_constant_2d = 0

set_bngl_molecule_types_info(subsystem)
