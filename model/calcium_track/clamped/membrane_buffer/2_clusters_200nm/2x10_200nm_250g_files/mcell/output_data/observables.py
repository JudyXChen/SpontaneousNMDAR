# WARNING: This is an automatically generated file and will be overwritten
#          by CellBlender on the next model export.

import os
import shared
import mcell as m

from parameters import *
from subsystem import *
from geometry import *
MODEL_PATH = os.path.dirname(os.path.abspath(__file__))


# ---- observables ----

viz_output = m.VizOutput(
    mode = m.VizMode.ASCII,
    output_files_prefix = './viz_data/seed_' + str(SEED).zfill(5) + '/Scene',
    species_list = [m.Species('Ca2'), m.Species('CaBf'), m.Species('CaBf_A'), m.Species('CaBf_B'), m.Species('CaBm'), m.Species('CaBm_A'), m.Species('CaBm_B'), m.Species('Ca_A'), m.Species('Ca_B'), m.Species('NCX1'), m.Species('NCX1_A'), m.Species('NCX1_B'), m.Species('NMDAR_A'), m.Species('NMDAR_A_0'), m.Species('NMDAR_A_0B'), m.Species('NMDAR_A_1'), m.Species('NMDAR_A_1B'), m.Species('NMDAR_A_2'), m.Species('NMDAR_A_2B'), m.Species('NMDAR_A_B'), m.Species('NMDAR_A_D'), m.Species('NMDAR_A_DB'), m.Species('NMDAR_B'), m.Species('NMDAR_B_0'), m.Species('NMDAR_B_0B'), m.Species('NMDAR_B_1'), m.Species('NMDAR_B_1B'), m.Species('NMDAR_B_2'), m.Species('NMDAR_B_2B'), m.Species('NMDAR_B_B'), m.Species('NMDAR_B_D'), m.Species('NMDAR_B_DB'), m.Species('PLC_Ca'), m.Species('PLC_Ca_A'), m.Species('PLC_Ca_B'), m.Species('PLC_Ca_PIP2'), m.Species('PLC_Ca_PIP2_A'), m.Species('PLC_Ca_PIP2_B'), m.Species('PMCA1'), m.Species('PMCA1_A'), m.Species('PMCA1_B')],
    every_n_timesteps = 100
)

# ---- declaration of rxn rules defined in BNGL and used in counts ----
Ca2Null = subsystem.find_reaction_rule('Ca2Null')
assert Ca2Null, "Reaction rule 'Ca2Null' was not found"

Ca2Null_A = subsystem.find_reaction_rule('Ca2Null_A')
assert Ca2Null_A, "Reaction rule 'Ca2Null_A' was not found"

Ca2Null_B = subsystem.find_reaction_rule('Ca2Null_B')
assert Ca2Null_B, "Reaction rule 'Ca2Null_B' was not found"

rxn_SERCA1f = subsystem.find_reaction_rule('rxn_SERCA1f')
assert rxn_SERCA1f, "Reaction rule 'rxn_SERCA1f' was not found"

rxn_SERCA1f_A = subsystem.find_reaction_rule('rxn_SERCA1f_A')
assert rxn_SERCA1f_A, "Reaction rule 'rxn_SERCA1f_A' was not found"

rxn_SERCA1f_B = subsystem.find_reaction_rule('rxn_SERCA1f_B')
assert rxn_SERCA1f_B, "Reaction rule 'rxn_SERCA1f_B' was not found"

rxn_SERCA2f = subsystem.find_reaction_rule('rxn_SERCA2f')
assert rxn_SERCA2f, "Reaction rule 'rxn_SERCA2f' was not found"

rxn_SERCA2f_A = subsystem.find_reaction_rule('rxn_SERCA2f_A')
assert rxn_SERCA2f_A, "Reaction rule 'rxn_SERCA2f_A' was not found"

rxn_SERCA2f_B = subsystem.find_reaction_rule('rxn_SERCA2f_B')
assert rxn_SERCA2f_B, "Reaction rule 'rxn_SERCA2f_B' was not found"

background_29_f = subsystem.find_reaction_rule('background_29_f')
assert background_29_f, "Reaction rule 'background_29_f' was not found"

background_29_f_A = subsystem.find_reaction_rule('background_29_f_A')
assert background_29_f_A, "Reaction rule 'background_29_f_A' was not found"

background_29_f_B = subsystem.find_reaction_rule('background_29_f_B')
assert background_29_f_B, "Reaction rule 'background_29_f_B' was not found"

background_30_f = subsystem.find_reaction_rule('background_30_f')
assert background_30_f, "Reaction rule 'background_30_f' was not found"

background_30_f_A = subsystem.find_reaction_rule('background_30_f_A')
assert background_30_f_A, "Reaction rule 'background_30_f_A' was not found"

background_30_f_B = subsystem.find_reaction_rule('background_30_f_B')
assert background_30_f_B, "Reaction rule 'background_30_f_B' was not found"

background_31_f = subsystem.find_reaction_rule('background_31_f')
assert background_31_f, "Reaction rule 'background_31_f' was not found"

background_31_f_A = subsystem.find_reaction_rule('background_31_f_A')
assert background_31_f_A, "Reaction rule 'background_31_f_A' was not found"

background_31_f_B = subsystem.find_reaction_rule('background_31_f_B')
assert background_31_f_B, "Reaction rule 'background_31_f_B' was not found"

background_32_f = subsystem.find_reaction_rule('background_32_f')
assert background_32_f, "Reaction rule 'background_32_f' was not found"

background_32_f_A = subsystem.find_reaction_rule('background_32_f_A')
assert background_32_f_A, "Reaction rule 'background_32_f_A' was not found"

background_32_f_B = subsystem.find_reaction_rule('background_32_f_B')
assert background_32_f_B, "Reaction rule 'background_32_f_B' was not found"

background_33_f = subsystem.find_reaction_rule('background_33_f')
assert background_33_f, "Reaction rule 'background_33_f' was not found"

background_33_f_A = subsystem.find_reaction_rule('background_33_f_A')
assert background_33_f_A, "Reaction rule 'background_33_f_A' was not found"

background_33_f_B = subsystem.find_reaction_rule('background_33_f_B')
assert background_33_f_B, "Reaction rule 'background_33_f_B' was not found"

background_34_f = subsystem.find_reaction_rule('background_34_f')
assert background_34_f, "Reaction rule 'background_34_f' was not found"

background_34_f_A = subsystem.find_reaction_rule('background_34_f_A')
assert background_34_f_A, "Reaction rule 'background_34_f_A' was not found"

background_34_f_B = subsystem.find_reaction_rule('background_34_f_B')
assert background_34_f_B, "Reaction rule 'background_34_f_B' was not found"

background_35_f = subsystem.find_reaction_rule('background_35_f')
assert background_35_f, "Reaction rule 'background_35_f' was not found"

background_35_f_A = subsystem.find_reaction_rule('background_35_f_A')
assert background_35_f_A, "Reaction rule 'background_35_f_A' was not found"

background_35_f_B = subsystem.find_reaction_rule('background_35_f_B')
assert background_35_f_B, "Reaction rule 'background_35_f_B' was not found"

background_36_f = subsystem.find_reaction_rule('background_36_f')
assert background_36_f, "Reaction rule 'background_36_f' was not found"

background_36_f_A = subsystem.find_reaction_rule('background_36_f_A')
assert background_36_f_A, "Reaction rule 'background_36_f_A' was not found"

background_36_f_B = subsystem.find_reaction_rule('background_36_f_B')
assert background_36_f_B, "Reaction rule 'background_36_f_B' was not found"

background_37_f = subsystem.find_reaction_rule('background_37_f')
assert background_37_f, "Reaction rule 'background_37_f' was not found"

background_37_f_A = subsystem.find_reaction_rule('background_37_f_A')
assert background_37_f_A, "Reaction rule 'background_37_f_A' was not found"

background_37_f_B = subsystem.find_reaction_rule('background_37_f_B')
assert background_37_f_B, "Reaction rule 'background_37_f_B' was not found"

background_38_f = subsystem.find_reaction_rule('background_38_f')
assert background_38_f, "Reaction rule 'background_38_f' was not found"

background_38_f_A = subsystem.find_reaction_rule('background_38_f_A')
assert background_38_f_A, "Reaction rule 'background_38_f_A' was not found"

background_38_f_B = subsystem.find_reaction_rule('background_38_f_B')
assert background_38_f_B, "Reaction rule 'background_38_f_B' was not found"

background_39_f = subsystem.find_reaction_rule('background_39_f')
assert background_39_f, "Reaction rule 'background_39_f' was not found"

background_39_f_A = subsystem.find_reaction_rule('background_39_f_A')
assert background_39_f_A, "Reaction rule 'background_39_f_A' was not found"

background_39_f_B = subsystem.find_reaction_rule('background_39_f_B')
assert background_39_f_B, "Reaction rule 'background_39_f_B' was not found"

background_40_f = subsystem.find_reaction_rule('background_40_f')
assert background_40_f, "Reaction rule 'background_40_f' was not found"

background_40_f_A = subsystem.find_reaction_rule('background_40_f_A')
assert background_40_f_A, "Reaction rule 'background_40_f_A' was not found"

background_40_f_B = subsystem.find_reaction_rule('background_40_f_B')
assert background_40_f_B, "Reaction rule 'background_40_f_B' was not found"

background_41_f = subsystem.find_reaction_rule('background_41_f')
assert background_41_f, "Reaction rule 'background_41_f' was not found"

background_41_f_A = subsystem.find_reaction_rule('background_41_f_A')
assert background_41_f_A, "Reaction rule 'background_41_f_A' was not found"

background_41_f_B = subsystem.find_reaction_rule('background_41_f_B')
assert background_41_f_B, "Reaction rule 'background_41_f_B' was not found"

background_42_f = subsystem.find_reaction_rule('background_42_f')
assert background_42_f, "Reaction rule 'background_42_f' was not found"

background_42_f_A = subsystem.find_reaction_rule('background_42_f_A')
assert background_42_f_A, "Reaction rule 'background_42_f_A' was not found"

background_42_f_B = subsystem.find_reaction_rule('background_42_f_B')
assert background_42_f_B, "Reaction rule 'background_42_f_B' was not found"

background_43_f = subsystem.find_reaction_rule('background_43_f')
assert background_43_f, "Reaction rule 'background_43_f' was not found"

background_43_f_A = subsystem.find_reaction_rule('background_43_f_A')
assert background_43_f_A, "Reaction rule 'background_43_f_A' was not found"

background_43_f_B = subsystem.find_reaction_rule('background_43_f_B')
assert background_43_f_B, "Reaction rule 'background_43_f_B' was not found"

background_44_f = subsystem.find_reaction_rule('background_44_f')
assert background_44_f, "Reaction rule 'background_44_f' was not found"

background_44_f_A = subsystem.find_reaction_rule('background_44_f_A')
assert background_44_f_A, "Reaction rule 'background_44_f_A' was not found"

background_44_f_B = subsystem.find_reaction_rule('background_44_f_B')
assert background_44_f_B, "Reaction rule 'background_44_f_B' was not found"

background_45_f = subsystem.find_reaction_rule('background_45_f')
assert background_45_f, "Reaction rule 'background_45_f' was not found"

background_45_f_A = subsystem.find_reaction_rule('background_45_f_A')
assert background_45_f_A, "Reaction rule 'background_45_f_A' was not found"

background_45_f_B = subsystem.find_reaction_rule('background_45_f_B')
assert background_45_f_B, "Reaction rule 'background_45_f_B' was not found"

background_46_f = subsystem.find_reaction_rule('background_46_f')
assert background_46_f, "Reaction rule 'background_46_f' was not found"

background_46_f_A = subsystem.find_reaction_rule('background_46_f_A')
assert background_46_f_A, "Reaction rule 'background_46_f_A' was not found"

background_46_f_B = subsystem.find_reaction_rule('background_46_f_B')
assert background_46_f_B, "Reaction rule 'background_46_f_B' was not found"

background_47_f = subsystem.find_reaction_rule('background_47_f')
assert background_47_f, "Reaction rule 'background_47_f' was not found"

background_47_f_A = subsystem.find_reaction_rule('background_47_f_A')
assert background_47_f_A, "Reaction rule 'background_47_f_A' was not found"

background_47_f_B = subsystem.find_reaction_rule('background_47_f_B')
assert background_47_f_B, "Reaction rule 'background_47_f_B' was not found"

background_48_f = subsystem.find_reaction_rule('background_48_f')
assert background_48_f, "Reaction rule 'background_48_f' was not found"

background_48_f_A = subsystem.find_reaction_rule('background_48_f_A')
assert background_48_f_A, "Reaction rule 'background_48_f_A' was not found"

background_48_f_B = subsystem.find_reaction_rule('background_48_f_B')
assert background_48_f_B, "Reaction rule 'background_48_f_B' was not found"

background_49_f = subsystem.find_reaction_rule('background_49_f')
assert background_49_f, "Reaction rule 'background_49_f' was not found"

background_49_f_A = subsystem.find_reaction_rule('background_49_f_A')
assert background_49_f_A, "Reaction rule 'background_49_f_A' was not found"

background_49_f_B = subsystem.find_reaction_rule('background_49_f_B')
assert background_49_f_B, "Reaction rule 'background_49_f_B' was not found"

background_50_f = subsystem.find_reaction_rule('background_50_f')
assert background_50_f, "Reaction rule 'background_50_f' was not found"

background_50_f_A = subsystem.find_reaction_rule('background_50_f_A')
assert background_50_f_A, "Reaction rule 'background_50_f_A' was not found"

background_50_f_B = subsystem.find_reaction_rule('background_50_f_B')
assert background_50_f_B, "Reaction rule 'background_50_f_B' was not found"

background_51_f = subsystem.find_reaction_rule('background_51_f')
assert background_51_f, "Reaction rule 'background_51_f' was not found"

background_51_f_A = subsystem.find_reaction_rule('background_51_f_A')
assert background_51_f_A, "Reaction rule 'background_51_f_A' was not found"

background_51_f_B = subsystem.find_reaction_rule('background_51_f_B')
assert background_51_f_B, "Reaction rule 'background_51_f_B' was not found"

background_52_f = subsystem.find_reaction_rule('background_52_f')
assert background_52_f, "Reaction rule 'background_52_f' was not found"

background_52_f_A = subsystem.find_reaction_rule('background_52_f_A')
assert background_52_f_A, "Reaction rule 'background_52_f_A' was not found"

background_52_f_B = subsystem.find_reaction_rule('background_52_f_B')
assert background_52_f_B, "Reaction rule 'background_52_f_B' was not found"

background_53_f = subsystem.find_reaction_rule('background_53_f')
assert background_53_f, "Reaction rule 'background_53_f' was not found"

background_53_f_A = subsystem.find_reaction_rule('background_53_f_A')
assert background_53_f_A, "Reaction rule 'background_53_f_A' was not found"

background_53_f_B = subsystem.find_reaction_rule('background_53_f_B')
assert background_53_f_B, "Reaction rule 'background_53_f_B' was not found"

background_54_f = subsystem.find_reaction_rule('background_54_f')
assert background_54_f, "Reaction rule 'background_54_f' was not found"

background_54_f_A = subsystem.find_reaction_rule('background_54_f_A')
assert background_54_f_A, "Reaction rule 'background_54_f_A' was not found"

background_54_f_B = subsystem.find_reaction_rule('background_54_f_B')
assert background_54_f_B, "Reaction rule 'background_54_f_B' was not found"

background_55_f = subsystem.find_reaction_rule('background_55_f')
assert background_55_f, "Reaction rule 'background_55_f' was not found"

background_55_f_A = subsystem.find_reaction_rule('background_55_f_A')
assert background_55_f_A, "Reaction rule 'background_55_f_A' was not found"

background_55_f_B = subsystem.find_reaction_rule('background_55_f_B')
assert background_55_f_B, "Reaction rule 'background_55_f_B' was not found"

background_56_f = subsystem.find_reaction_rule('background_56_f')
assert background_56_f, "Reaction rule 'background_56_f' was not found"

background_56_f_A = subsystem.find_reaction_rule('background_56_f_A')
assert background_56_f_A, "Reaction rule 'background_56_f_A' was not found"

background_56_f_B = subsystem.find_reaction_rule('background_56_f_B')
assert background_56_f_B, "Reaction rule 'background_56_f_B' was not found"

background_57_f = subsystem.find_reaction_rule('background_57_f')
assert background_57_f, "Reaction rule 'background_57_f' was not found"

background_57_f_A = subsystem.find_reaction_rule('background_57_f_A')
assert background_57_f_A, "Reaction rule 'background_57_f_A' was not found"

background_57_f_B = subsystem.find_reaction_rule('background_57_f_B')
assert background_57_f_B, "Reaction rule 'background_57_f_B' was not found"

background_58_f = subsystem.find_reaction_rule('background_58_f')
assert background_58_f, "Reaction rule 'background_58_f' was not found"

background_58_f_A = subsystem.find_reaction_rule('background_58_f_A')
assert background_58_f_A, "Reaction rule 'background_58_f_A' was not found"

background_58_f_B = subsystem.find_reaction_rule('background_58_f_B')
assert background_58_f_B, "Reaction rule 'background_58_f_B' was not found"

background_59_f = subsystem.find_reaction_rule('background_59_f')
assert background_59_f, "Reaction rule 'background_59_f' was not found"

background_59_f_A = subsystem.find_reaction_rule('background_59_f_A')
assert background_59_f_A, "Reaction rule 'background_59_f_A' was not found"

background_59_f_B = subsystem.find_reaction_rule('background_59_f_B')
assert background_59_f_B, "Reaction rule 'background_59_f_B' was not found"

background_60_f = subsystem.find_reaction_rule('background_60_f')
assert background_60_f, "Reaction rule 'background_60_f' was not found"

background_60_f_A = subsystem.find_reaction_rule('background_60_f_A')
assert background_60_f_A, "Reaction rule 'background_60_f_A' was not found"

background_60_f_B = subsystem.find_reaction_rule('background_60_f_B')
assert background_60_f_B, "Reaction rule 'background_60_f_B' was not found"

rxn_RyR_flux_f = subsystem.find_reaction_rule('rxn_RyR_flux_f')
assert rxn_RyR_flux_f, "Reaction rule 'rxn_RyR_flux_f' was not found"

rxn_RyR_flux_r = subsystem.find_reaction_rule('rxn_RyR_flux_r')
assert rxn_RyR_flux_r, "Reaction rule 'rxn_RyR_flux_r' was not found"

rxn_RyR_flux_r_A = subsystem.find_reaction_rule('rxn_RyR_flux_r_A')
assert rxn_RyR_flux_r_A, "Reaction rule 'rxn_RyR_flux_r_A' was not found"

rxn_RyR_flux_r_B = subsystem.find_reaction_rule('rxn_RyR_flux_r_B')
assert rxn_RyR_flux_r_B, "Reaction rule 'rxn_RyR_flux_r_B' was not found"

background_80_f = subsystem.find_reaction_rule('background_80_f')
assert background_80_f, "Reaction rule 'background_80_f' was not found"

background_80_f_A = subsystem.find_reaction_rule('background_80_f_A')
assert background_80_f_A, "Reaction rule 'background_80_f_A' was not found"

background_80_f_B = subsystem.find_reaction_rule('background_80_f_B')
assert background_80_f_B, "Reaction rule 'background_80_f_B' was not found"

background_82_f = subsystem.find_reaction_rule('background_82_f')
assert background_82_f, "Reaction rule 'background_82_f' was not found"

background_82_f_A = subsystem.find_reaction_rule('background_82_f_A')
assert background_82_f_A, "Reaction rule 'background_82_f_A' was not found"

background_82_f_B = subsystem.find_reaction_rule('background_82_f_B')
assert background_82_f_B, "Reaction rule 'background_82_f_B' was not found"

background_84_f = subsystem.find_reaction_rule('background_84_f')
assert background_84_f, "Reaction rule 'background_84_f' was not found"

background_84_f_A = subsystem.find_reaction_rule('background_84_f_A')
assert background_84_f_A, "Reaction rule 'background_84_f_A' was not found"

background_84_f_B = subsystem.find_reaction_rule('background_84_f_B')
assert background_84_f_B, "Reaction rule 'background_84_f_B' was not found"

background_86_f = subsystem.find_reaction_rule('background_86_f')
assert background_86_f, "Reaction rule 'background_86_f' was not found"

background_86_f_A = subsystem.find_reaction_rule('background_86_f_A')
assert background_86_f_A, "Reaction rule 'background_86_f_A' was not found"

background_86_f_B = subsystem.find_reaction_rule('background_86_f_B')
assert background_86_f_B, "Reaction rule 'background_86_f_B' was not found"

background_87_f = subsystem.find_reaction_rule('background_87_f')
assert background_87_f, "Reaction rule 'background_87_f' was not found"

background_87_f_A = subsystem.find_reaction_rule('background_87_f_A')
assert background_87_f_A, "Reaction rule 'background_87_f_A' was not found"

background_87_f_B = subsystem.find_reaction_rule('background_87_f_B')
assert background_87_f_B, "Reaction rule 'background_87_f_B' was not found"

background_88_f = subsystem.find_reaction_rule('background_88_f')
assert background_88_f, "Reaction rule 'background_88_f' was not found"

background_88_f_A = subsystem.find_reaction_rule('background_88_f_A')
assert background_88_f_A, "Reaction rule 'background_88_f_A' was not found"

background_88_f_B = subsystem.find_reaction_rule('background_88_f_B')
assert background_88_f_B, "Reaction rule 'background_88_f_B' was not found"

background_89_f = subsystem.find_reaction_rule('background_89_f')
assert background_89_f, "Reaction rule 'background_89_f' was not found"

background_89_f_A = subsystem.find_reaction_rule('background_89_f_A')
assert background_89_f_A, "Reaction rule 'background_89_f_A' was not found"

background_89_f_B = subsystem.find_reaction_rule('background_89_f_B')
assert background_89_f_B, "Reaction rule 'background_89_f_B' was not found"

background_90_f = subsystem.find_reaction_rule('background_90_f')
assert background_90_f, "Reaction rule 'background_90_f' was not found"

background_90_f_A = subsystem.find_reaction_rule('background_90_f_A')
assert background_90_f_A, "Reaction rule 'background_90_f_A' was not found"

background_90_f_B = subsystem.find_reaction_rule('background_90_f_B')
assert background_90_f_B, "Reaction rule 'background_90_f_B' was not found"

background_92_f = subsystem.find_reaction_rule('background_92_f')
assert background_92_f, "Reaction rule 'background_92_f' was not found"

background_92_f_A = subsystem.find_reaction_rule('background_92_f_A')
assert background_92_f_A, "Reaction rule 'background_92_f_A' was not found"

background_92_f_B = subsystem.find_reaction_rule('background_92_f_B')
assert background_92_f_B, "Reaction rule 'background_92_f_B' was not found"

background_94_f = subsystem.find_reaction_rule('background_94_f')
assert background_94_f, "Reaction rule 'background_94_f' was not found"

background_94_f_A = subsystem.find_reaction_rule('background_94_f_A')
assert background_94_f_A, "Reaction rule 'background_94_f_A' was not found"

background_94_f_B = subsystem.find_reaction_rule('background_94_f_B')
assert background_94_f_B, "Reaction rule 'background_94_f_B' was not found"

background_96_f = subsystem.find_reaction_rule('background_96_f')
assert background_96_f, "Reaction rule 'background_96_f' was not found"

background_96_f_A = subsystem.find_reaction_rule('background_96_f_A')
assert background_96_f_A, "Reaction rule 'background_96_f_A' was not found"

background_96_f_B = subsystem.find_reaction_rule('background_96_f_B')
assert background_96_f_B, "Reaction rule 'background_96_f_B' was not found"

background_98_f = subsystem.find_reaction_rule('background_98_f')
assert background_98_f, "Reaction rule 'background_98_f' was not found"

background_98_f_A = subsystem.find_reaction_rule('background_98_f_A')
assert background_98_f_A, "Reaction rule 'background_98_f_A' was not found"

background_98_f_B = subsystem.find_reaction_rule('background_98_f_B')
assert background_98_f_B, "Reaction rule 'background_98_f_B' was not found"

background_99_f = subsystem.find_reaction_rule('background_99_f')
assert background_99_f, "Reaction rule 'background_99_f' was not found"

background_99_f_A = subsystem.find_reaction_rule('background_99_f_A')
assert background_99_f_A, "Reaction rule 'background_99_f_A' was not found"

background_99_f_B = subsystem.find_reaction_rule('background_99_f_B')
assert background_99_f_B, "Reaction rule 'background_99_f_B' was not found"

background_100_f = subsystem.find_reaction_rule('background_100_f')
assert background_100_f, "Reaction rule 'background_100_f' was not found"

background_100_f_A = subsystem.find_reaction_rule('background_100_f_A')
assert background_100_f_A, "Reaction rule 'background_100_f_A' was not found"

background_100_f_B = subsystem.find_reaction_rule('background_100_f_B')
assert background_100_f_B, "Reaction rule 'background_100_f_B' was not found"

background_101_f = subsystem.find_reaction_rule('background_101_f')
assert background_101_f, "Reaction rule 'background_101_f' was not found"

background_101_f_A = subsystem.find_reaction_rule('background_101_f_A')
assert background_101_f_A, "Reaction rule 'background_101_f_A' was not found"

background_101_f_B = subsystem.find_reaction_rule('background_101_f_B')
assert background_101_f_B, "Reaction rule 'background_101_f_B' was not found"

background_102_f = subsystem.find_reaction_rule('background_102_f')
assert background_102_f, "Reaction rule 'background_102_f' was not found"

background_102_f_A = subsystem.find_reaction_rule('background_102_f_A')
assert background_102_f_A, "Reaction rule 'background_102_f_A' was not found"

background_102_f_B = subsystem.find_reaction_rule('background_102_f_B')
assert background_102_f_B, "Reaction rule 'background_102_f_B' was not found"

background_104_f = subsystem.find_reaction_rule('background_104_f')
assert background_104_f, "Reaction rule 'background_104_f' was not found"

background_104_f_A = subsystem.find_reaction_rule('background_104_f_A')
assert background_104_f_A, "Reaction rule 'background_104_f_A' was not found"

background_104_f_B = subsystem.find_reaction_rule('background_104_f_B')
assert background_104_f_B, "Reaction rule 'background_104_f_B' was not found"

background_106_f = subsystem.find_reaction_rule('background_106_f')
assert background_106_f, "Reaction rule 'background_106_f' was not found"

background_106_f_A = subsystem.find_reaction_rule('background_106_f_A')
assert background_106_f_A, "Reaction rule 'background_106_f_A' was not found"

background_106_f_B = subsystem.find_reaction_rule('background_106_f_B')
assert background_106_f_B, "Reaction rule 'background_106_f_B' was not found"

background_108_f = subsystem.find_reaction_rule('background_108_f')
assert background_108_f, "Reaction rule 'background_108_f' was not found"

background_108_f_A = subsystem.find_reaction_rule('background_108_f_A')
assert background_108_f_A, "Reaction rule 'background_108_f_A' was not found"

background_108_f_B = subsystem.find_reaction_rule('background_108_f_B')
assert background_108_f_B, "Reaction rule 'background_108_f_B' was not found"

background_110_f = subsystem.find_reaction_rule('background_110_f')
assert background_110_f, "Reaction rule 'background_110_f' was not found"

background_110_f_A = subsystem.find_reaction_rule('background_110_f_A')
assert background_110_f_A, "Reaction rule 'background_110_f_A' was not found"

background_110_f_B = subsystem.find_reaction_rule('background_110_f_B')
assert background_110_f_B, "Reaction rule 'background_110_f_B' was not found"

background_111_f = subsystem.find_reaction_rule('background_111_f')
assert background_111_f, "Reaction rule 'background_111_f' was not found"

background_111_f_A = subsystem.find_reaction_rule('background_111_f_A')
assert background_111_f_A, "Reaction rule 'background_111_f_A' was not found"

background_111_f_B = subsystem.find_reaction_rule('background_111_f_B')
assert background_111_f_B, "Reaction rule 'background_111_f_B' was not found"

background_112_f = subsystem.find_reaction_rule('background_112_f')
assert background_112_f, "Reaction rule 'background_112_f' was not found"

background_112_f_A = subsystem.find_reaction_rule('background_112_f_A')
assert background_112_f_A, "Reaction rule 'background_112_f_A' was not found"

background_112_f_B = subsystem.find_reaction_rule('background_112_f_B')
assert background_112_f_B, "Reaction rule 'background_112_f_B' was not found"

background_113_f = subsystem.find_reaction_rule('background_113_f')
assert background_113_f, "Reaction rule 'background_113_f' was not found"

background_113_f_A = subsystem.find_reaction_rule('background_113_f_A')
assert background_113_f_A, "Reaction rule 'background_113_f_A' was not found"

background_113_f_B = subsystem.find_reaction_rule('background_113_f_B')
assert background_113_f_B, "Reaction rule 'background_113_f_B' was not found"

background_114_f = subsystem.find_reaction_rule('background_114_f')
assert background_114_f, "Reaction rule 'background_114_f' was not found"

background_114_f_A = subsystem.find_reaction_rule('background_114_f_A')
assert background_114_f_A, "Reaction rule 'background_114_f_A' was not found"

background_114_f_B = subsystem.find_reaction_rule('background_114_f_B')
assert background_114_f_B, "Reaction rule 'background_114_f_B' was not found"

rxn_IP3R_flux = subsystem.find_reaction_rule('rxn_IP3R_flux')
assert rxn_IP3R_flux, "Reaction rule 'rxn_IP3R_flux' was not found"

rxn_NMDAR_A = subsystem.find_reaction_rule('rxn_NMDAR_A')
assert rxn_NMDAR_A, "Reaction rule 'rxn_NMDAR_A' was not found"

rxn_NMDAR_B = subsystem.find_reaction_rule('rxn_NMDAR_B')
assert rxn_NMDAR_B, "Reaction rule 'rxn_NMDAR_B' was not found"

rxn_VGCC = subsystem.find_reaction_rule('rxn_VGCC')
assert rxn_VGCC, "Reaction rule 'rxn_VGCC' was not found"


cterm_count_Ca2_species = m.CountTerm(
    species_pattern = m.Complex('Ca2')
)

count_Ca2_World = m.Count(
    name = 'Ca2_World',
    expression = cterm_count_Ca2_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca2_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_CaBm_species = m.CountTerm(
    species_pattern = m.Complex('CaBm')
)

count_CaBm_World = m.Count(
    name = 'CaBm_World',
    expression = cterm_count_CaBm_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/CaBm_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_CaBf_species = m.CountTerm(
    species_pattern = m.Complex('CaBf', orientation = m.Orientation.UP)
)

count_CaBf_World = m.Count(
    name = 'CaBf_World',
    expression = cterm_count_CaBf_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/CaBf_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_PMCA1_species = m.CountTerm(
    species_pattern = m.Complex('PMCA1', orientation = m.Orientation.UP)
)

count_PMCA1_World = m.Count(
    name = 'PMCA1_World',
    expression = cterm_count_PMCA1_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/PMCA1_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_NCX1_species = m.CountTerm(
    species_pattern = m.Complex('NCX1', orientation = m.Orientation.UP)
)

count_NCX1_World = m.Count(
    name = 'NCX1_World',
    expression = cterm_count_NCX1_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NCX1_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_PLC_Ca_species = m.CountTerm(
    species_pattern = m.Complex('PLC_Ca', orientation = m.Orientation.UP)
)

count_PLC_Ca_World = m.Count(
    name = 'PLC_Ca_World',
    expression = cterm_count_PLC_Ca_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/PLC_Ca_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_PLC_Ca_PIP2_species = m.CountTerm(
    species_pattern = m.Complex('PLC_Ca_PIP2', orientation = m.Orientation.UP)
)

count_PLC_Ca_PIP2_World = m.Count(
    name = 'PLC_Ca_PIP2_World',
    expression = cterm_count_PLC_Ca_PIP2_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/PLC_Ca_PIP2_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_Ca_A_species = m.CountTerm(
    species_pattern = m.Complex('Ca_A')
)

count_Ca_A_World = m.Count(
    name = 'Ca_A_World',
    expression = cterm_count_Ca_A_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca_A_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_CaBm_A_species = m.CountTerm(
    species_pattern = m.Complex('CaBm_A')
)

count_CaBm_A_World = m.Count(
    name = 'CaBm_A_World',
    expression = cterm_count_CaBm_A_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/CaBm_A_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_CaBf_A_species = m.CountTerm(
    species_pattern = m.Complex('CaBf_A', orientation = m.Orientation.UP)
)

count_CaBf_A_World = m.Count(
    name = 'CaBf_A_World',
    expression = cterm_count_CaBf_A_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/CaBf_A_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_PMCA1_A_species = m.CountTerm(
    species_pattern = m.Complex('PMCA1_A', orientation = m.Orientation.UP)
)

count_PMCA1_A_World = m.Count(
    name = 'PMCA1_A_World',
    expression = cterm_count_PMCA1_A_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/PMCA1_A_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_NCX1_A_species = m.CountTerm(
    species_pattern = m.Complex('NCX1_A', orientation = m.Orientation.UP)
)

count_NCX1_A_World = m.Count(
    name = 'NCX1_A_World',
    expression = cterm_count_NCX1_A_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NCX1_A_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_PLC_Ca_A_species = m.CountTerm(
    species_pattern = m.Complex('PLC_Ca_A', orientation = m.Orientation.UP)
)

count_PLC_Ca_A_World = m.Count(
    name = 'PLC_Ca_A_World',
    expression = cterm_count_PLC_Ca_A_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/PLC_Ca_A_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_PLC_Ca_PIP2_A_species = m.CountTerm(
    species_pattern = m.Complex('PLC_Ca_PIP2_A', orientation = m.Orientation.UP)
)

count_PLC_Ca_PIP2_A_World = m.Count(
    name = 'PLC_Ca_PIP2_A_World',
    expression = cterm_count_PLC_Ca_PIP2_A_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/PLC_Ca_PIP2_A_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_Ca_B_species = m.CountTerm(
    species_pattern = m.Complex('Ca_B')
)

count_Ca_B_World = m.Count(
    name = 'Ca_B_World',
    expression = cterm_count_Ca_B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca_B_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_CaBm_B_species = m.CountTerm(
    species_pattern = m.Complex('CaBm_B')
)

count_CaBm_B_World = m.Count(
    name = 'CaBm_B_World',
    expression = cterm_count_CaBm_B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/CaBm_B_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_CaBf_B_species = m.CountTerm(
    species_pattern = m.Complex('CaBf_B', orientation = m.Orientation.UP)
)

count_CaBf_B_World = m.Count(
    name = 'CaBf_B_World',
    expression = cterm_count_CaBf_B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/CaBf_B_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_PMCA1_B_species = m.CountTerm(
    species_pattern = m.Complex('PMCA1_B', orientation = m.Orientation.UP)
)

count_PMCA1_B_World = m.Count(
    name = 'PMCA1_B_World',
    expression = cterm_count_PMCA1_B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/PMCA1_B_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_NCX1_B_species = m.CountTerm(
    species_pattern = m.Complex('NCX1_B', orientation = m.Orientation.UP)
)

count_NCX1_B_World = m.Count(
    name = 'NCX1_B_World',
    expression = cterm_count_NCX1_B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NCX1_B_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_PLC_Ca_B_species = m.CountTerm(
    species_pattern = m.Complex('PLC_Ca_B', orientation = m.Orientation.UP)
)

count_PLC_Ca_B_World = m.Count(
    name = 'PLC_Ca_B_World',
    expression = cterm_count_PLC_Ca_B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/PLC_Ca_B_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_PLC_Ca_PIP2_B_species = m.CountTerm(
    species_pattern = m.Complex('PLC_Ca_PIP2_B', orientation = m.Orientation.UP)
)

count_PLC_Ca_PIP2_B_World = m.Count(
    name = 'PLC_Ca_PIP2_B_World',
    expression = cterm_count_PLC_Ca_PIP2_B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/PLC_Ca_PIP2_B_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_glu_species = m.CountTerm(
    species_pattern = m.Complex('glu')
)

count_glu_World = m.Count(
    name = 'glu_World',
    expression = cterm_count_glu_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/glu_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_Bm_species = m.CountTerm(
    species_pattern = m.Complex('Bm')
)

count_Bm_World = m.Count(
    name = 'Bm_World',
    expression = cterm_count_Bm_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Bm_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_Bf_species = m.CountTerm(
    species_pattern = m.Complex('Bf', orientation = m.Orientation.UP)
)

count_Bf_World = m.Count(
    name = 'Bf_World',
    expression = cterm_count_Bf_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Bf_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_PMCA_species = m.CountTerm(
    species_pattern = m.Complex('PMCA', orientation = m.Orientation.UP)
)

count_PMCA_World = m.Count(
    name = 'PMCA_World',
    expression = cterm_count_PMCA_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/PMCA_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_NCX_species = m.CountTerm(
    species_pattern = m.Complex('NCX', orientation = m.Orientation.UP)
)

count_NCX_World = m.Count(
    name = 'NCX_World',
    expression = cterm_count_NCX_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NCX_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_PLC_species = m.CountTerm(
    species_pattern = m.Complex('PLC', orientation = m.Orientation.UP)
)

count_PLC_World = m.Count(
    name = 'PLC_World',
    expression = cterm_count_PLC_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/PLC_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_Ca_background_inventory_World = m.Count(
    name = 'Ca_background_inventory_World',
    expression = cterm_count_Ca2_species + cterm_count_CaBm_species + cterm_count_CaBf_species + cterm_count_PMCA1_species + cterm_count_NCX1_species + cterm_count_PLC_Ca_species + cterm_count_PLC_Ca_PIP2_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca_background_inventory_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_Ca2_species_Mushroom_transparent = m.CountTerm(
    species_pattern = m.Complex('Ca2'),
    region = Mushroom_transparent
)

count_Ca2_Mushroom_transparent = m.Count(
    name = 'Ca2_Mushroom_transparent',
    expression = cterm_count_Ca2_species_Mushroom_transparent,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca2_Mushroom_transparent.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_Ca2_species_Mushroom_dendrite = m.CountTerm(
    species_pattern = m.Complex('Ca2'),
    region = Mushroom_dendrite
)

count_Ca2_Mushroom_dendrite = m.Count(
    name = 'Ca2_Mushroom_dendrite',
    expression = cterm_count_Ca2_species_Mushroom_dendrite,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca2_Mushroom_dendrite.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_Ca2Null = m.CountTerm(
    reaction_rule = Ca2Null
)

count_Ca2Null_World = m.Count(
    name = 'Ca2Null_World',
    expression = cterm_count_Ca2Null,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca2Null_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_rxn_PMCA = m.CountTerm(
    reaction_rule = rxn_PMCA
)

count_rxn_PMCA_World = m.Count(
    name = 'rxn_PMCA_World',
    expression = cterm_count_rxn_PMCA,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_PMCA_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_rxn_NCX = m.CountTerm(
    reaction_rule = rxn_NCX
)

count_rxn_NCX_World = m.Count(
    name = 'rxn_NCX_World',
    expression = cterm_count_rxn_NCX,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_NCX_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_Ca_A_inventory_World = m.Count(
    name = 'Ca_A_inventory_World',
    expression = cterm_count_Ca_A_species + cterm_count_CaBm_A_species + cterm_count_CaBf_A_species + cterm_count_PMCA1_A_species + cterm_count_NCX1_A_species + cterm_count_PLC_Ca_A_species + cterm_count_PLC_Ca_PIP2_A_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca_A_inventory_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_Ca_A_species_Mushroom_transparent = m.CountTerm(
    species_pattern = m.Complex('Ca_A'),
    region = Mushroom_transparent
)

count_Ca_A_Mushroom_transparent = m.Count(
    name = 'Ca_A_Mushroom_transparent',
    expression = cterm_count_Ca_A_species_Mushroom_transparent,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca_A_Mushroom_transparent.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_Ca_A_species_Mushroom_dendrite = m.CountTerm(
    species_pattern = m.Complex('Ca_A'),
    region = Mushroom_dendrite
)

count_Ca_A_Mushroom_dendrite = m.Count(
    name = 'Ca_A_Mushroom_dendrite',
    expression = cterm_count_Ca_A_species_Mushroom_dendrite,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca_A_Mushroom_dendrite.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_Ca2Null_A = m.CountTerm(
    reaction_rule = Ca2Null_A
)

count_Ca2Null_A_World = m.Count(
    name = 'Ca2Null_A_World',
    expression = cterm_count_Ca2Null_A,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca2Null_A_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_rxn_PMCA_A = m.CountTerm(
    reaction_rule = rxn_PMCA_A
)

count_rxn_PMCA_A_World = m.Count(
    name = 'rxn_PMCA_A_World',
    expression = cterm_count_rxn_PMCA_A,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_PMCA_A_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_rxn_NCX_A = m.CountTerm(
    reaction_rule = rxn_NCX_A
)

count_rxn_NCX_A_World = m.Count(
    name = 'rxn_NCX_A_World',
    expression = cterm_count_rxn_NCX_A,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_NCX_A_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_Ca_B_inventory_World = m.Count(
    name = 'Ca_B_inventory_World',
    expression = cterm_count_Ca_B_species + cterm_count_CaBm_B_species + cterm_count_CaBf_B_species + cterm_count_PMCA1_B_species + cterm_count_NCX1_B_species + cterm_count_PLC_Ca_B_species + cterm_count_PLC_Ca_PIP2_B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca_B_inventory_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_Ca_B_species_Mushroom_transparent = m.CountTerm(
    species_pattern = m.Complex('Ca_B'),
    region = Mushroom_transparent
)

count_Ca_B_Mushroom_transparent = m.Count(
    name = 'Ca_B_Mushroom_transparent',
    expression = cterm_count_Ca_B_species_Mushroom_transparent,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca_B_Mushroom_transparent.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_Ca_B_species_Mushroom_dendrite = m.CountTerm(
    species_pattern = m.Complex('Ca_B'),
    region = Mushroom_dendrite
)

count_Ca_B_Mushroom_dendrite = m.Count(
    name = 'Ca_B_Mushroom_dendrite',
    expression = cterm_count_Ca_B_species_Mushroom_dendrite,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca_B_Mushroom_dendrite.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_Ca2Null_B = m.CountTerm(
    reaction_rule = Ca2Null_B
)

count_Ca2Null_B_World = m.Count(
    name = 'Ca2Null_B_World',
    expression = cterm_count_Ca2Null_B,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca2Null_B_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_rxn_PMCA_B = m.CountTerm(
    reaction_rule = rxn_PMCA_B
)

count_rxn_PMCA_B_World = m.Count(
    name = 'rxn_PMCA_B_World',
    expression = cterm_count_rxn_PMCA_B,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_PMCA_B_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_rxn_NCX_B = m.CountTerm(
    reaction_rule = rxn_NCX_B
)

count_rxn_NCX_B_World = m.Count(
    name = 'rxn_NCX_B_World',
    expression = cterm_count_rxn_NCX_B,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_NCX_B_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_rxn_SERCA1f_A = m.CountTerm(
    reaction_rule = rxn_SERCA1f_A
)

cterm_count_rxn_SERCA2f_A = m.CountTerm(
    reaction_rule = rxn_SERCA2f_A
)

count_Ca_A_to_SERCA_World = m.Count(
    name = 'Ca_A_to_SERCA_World',
    expression = cterm_count_rxn_SERCA1f_A + cterm_count_rxn_SERCA2f_A,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca_A_to_SERCA_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_background_29_f_A = m.CountTerm(
    reaction_rule = background_29_f_A
)

cterm_count_background_30_f_A = m.CountTerm(
    reaction_rule = background_30_f_A
)

cterm_count_background_31_f_A = m.CountTerm(
    reaction_rule = background_31_f_A
)

cterm_count_background_32_f_A = m.CountTerm(
    reaction_rule = background_32_f_A
)

cterm_count_background_33_f_A = m.CountTerm(
    reaction_rule = background_33_f_A
)

cterm_count_background_34_f_A = m.CountTerm(
    reaction_rule = background_34_f_A
)

cterm_count_background_35_f_A = m.CountTerm(
    reaction_rule = background_35_f_A
)

cterm_count_background_36_f_A = m.CountTerm(
    reaction_rule = background_36_f_A
)

cterm_count_background_37_f_A = m.CountTerm(
    reaction_rule = background_37_f_A
)

cterm_count_background_38_f_A = m.CountTerm(
    reaction_rule = background_38_f_A
)

cterm_count_background_39_f_A = m.CountTerm(
    reaction_rule = background_39_f_A
)

cterm_count_background_40_f_A = m.CountTerm(
    reaction_rule = background_40_f_A
)

cterm_count_background_41_f_A = m.CountTerm(
    reaction_rule = background_41_f_A
)

cterm_count_background_42_f_A = m.CountTerm(
    reaction_rule = background_42_f_A
)

cterm_count_background_43_f_A = m.CountTerm(
    reaction_rule = background_43_f_A
)

cterm_count_background_44_f_A = m.CountTerm(
    reaction_rule = background_44_f_A
)

cterm_count_background_45_f_A = m.CountTerm(
    reaction_rule = background_45_f_A
)

cterm_count_background_46_f_A = m.CountTerm(
    reaction_rule = background_46_f_A
)

cterm_count_background_47_f_A = m.CountTerm(
    reaction_rule = background_47_f_A
)

cterm_count_background_48_f_A = m.CountTerm(
    reaction_rule = background_48_f_A
)

cterm_count_background_49_f_A = m.CountTerm(
    reaction_rule = background_49_f_A
)

cterm_count_background_50_f_A = m.CountTerm(
    reaction_rule = background_50_f_A
)

cterm_count_background_51_f_A = m.CountTerm(
    reaction_rule = background_51_f_A
)

cterm_count_background_52_f_A = m.CountTerm(
    reaction_rule = background_52_f_A
)

cterm_count_background_53_f_A = m.CountTerm(
    reaction_rule = background_53_f_A
)

cterm_count_background_54_f_A = m.CountTerm(
    reaction_rule = background_54_f_A
)

cterm_count_background_55_f_A = m.CountTerm(
    reaction_rule = background_55_f_A
)

cterm_count_background_56_f_A = m.CountTerm(
    reaction_rule = background_56_f_A
)

cterm_count_background_57_f_A = m.CountTerm(
    reaction_rule = background_57_f_A
)

cterm_count_background_58_f_A = m.CountTerm(
    reaction_rule = background_58_f_A
)

cterm_count_background_59_f_A = m.CountTerm(
    reaction_rule = background_59_f_A
)

cterm_count_background_60_f_A = m.CountTerm(
    reaction_rule = background_60_f_A
)

cterm_count_rxn_RyR_flux_r_A = m.CountTerm(
    reaction_rule = rxn_RyR_flux_r_A
)

count_Ca_A_to_RyR_World = m.Count(
    name = 'Ca_A_to_RyR_World',
    expression = cterm_count_background_29_f_A + cterm_count_background_30_f_A + cterm_count_background_31_f_A + cterm_count_background_32_f_A + cterm_count_background_33_f_A + cterm_count_background_34_f_A + cterm_count_background_35_f_A + cterm_count_background_36_f_A + cterm_count_background_37_f_A + cterm_count_background_38_f_A + cterm_count_background_39_f_A + cterm_count_background_40_f_A + cterm_count_background_41_f_A + cterm_count_background_42_f_A + cterm_count_background_43_f_A + cterm_count_background_44_f_A + cterm_count_background_45_f_A + cterm_count_background_46_f_A + cterm_count_background_47_f_A + cterm_count_background_48_f_A + cterm_count_background_49_f_A + cterm_count_background_50_f_A + cterm_count_background_51_f_A + cterm_count_background_52_f_A + cterm_count_background_53_f_A + cterm_count_background_54_f_A + cterm_count_background_55_f_A + cterm_count_background_56_f_A + cterm_count_background_57_f_A + cterm_count_background_58_f_A + cterm_count_background_59_f_A + cterm_count_background_60_f_A + cterm_count_rxn_RyR_flux_r_A,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca_A_to_RyR_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_background_80_f_A = m.CountTerm(
    reaction_rule = background_80_f_A
)

cterm_count_background_82_f_A = m.CountTerm(
    reaction_rule = background_82_f_A
)

cterm_count_background_84_f_A = m.CountTerm(
    reaction_rule = background_84_f_A
)

cterm_count_background_86_f_A = m.CountTerm(
    reaction_rule = background_86_f_A
)

cterm_count_background_87_f_A = m.CountTerm(
    reaction_rule = background_87_f_A
)

cterm_count_background_88_f_A = m.CountTerm(
    reaction_rule = background_88_f_A
)

cterm_count_background_89_f_A = m.CountTerm(
    reaction_rule = background_89_f_A
)

cterm_count_background_90_f_A = m.CountTerm(
    reaction_rule = background_90_f_A
)

cterm_count_background_92_f_A = m.CountTerm(
    reaction_rule = background_92_f_A
)

cterm_count_background_94_f_A = m.CountTerm(
    reaction_rule = background_94_f_A
)

cterm_count_background_96_f_A = m.CountTerm(
    reaction_rule = background_96_f_A
)

cterm_count_background_98_f_A = m.CountTerm(
    reaction_rule = background_98_f_A
)

cterm_count_background_99_f_A = m.CountTerm(
    reaction_rule = background_99_f_A
)

cterm_count_background_100_f_A = m.CountTerm(
    reaction_rule = background_100_f_A
)

cterm_count_background_101_f_A = m.CountTerm(
    reaction_rule = background_101_f_A
)

cterm_count_background_102_f_A = m.CountTerm(
    reaction_rule = background_102_f_A
)

cterm_count_background_104_f_A = m.CountTerm(
    reaction_rule = background_104_f_A
)

cterm_count_background_106_f_A = m.CountTerm(
    reaction_rule = background_106_f_A
)

cterm_count_background_108_f_A = m.CountTerm(
    reaction_rule = background_108_f_A
)

cterm_count_background_110_f_A = m.CountTerm(
    reaction_rule = background_110_f_A
)

cterm_count_background_111_f_A = m.CountTerm(
    reaction_rule = background_111_f_A
)

cterm_count_background_112_f_A = m.CountTerm(
    reaction_rule = background_112_f_A
)

cterm_count_background_113_f_A = m.CountTerm(
    reaction_rule = background_113_f_A
)

cterm_count_background_114_f_A = m.CountTerm(
    reaction_rule = background_114_f_A
)

count_Ca_A_to_IP3R_World = m.Count(
    name = 'Ca_A_to_IP3R_World',
    expression = cterm_count_background_80_f_A + cterm_count_background_82_f_A + cterm_count_background_84_f_A + cterm_count_background_86_f_A + cterm_count_background_87_f_A + cterm_count_background_88_f_A + cterm_count_background_89_f_A + cterm_count_background_90_f_A + cterm_count_background_92_f_A + cterm_count_background_94_f_A + cterm_count_background_96_f_A + cterm_count_background_98_f_A + cterm_count_background_99_f_A + cterm_count_background_100_f_A + cterm_count_background_101_f_A + cterm_count_background_102_f_A + cterm_count_background_104_f_A + cterm_count_background_106_f_A + cterm_count_background_108_f_A + cterm_count_background_110_f_A + cterm_count_background_111_f_A + cterm_count_background_112_f_A + cterm_count_background_113_f_A + cterm_count_background_114_f_A,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca_A_to_IP3R_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_rxn_SERCA1f_B = m.CountTerm(
    reaction_rule = rxn_SERCA1f_B
)

cterm_count_rxn_SERCA2f_B = m.CountTerm(
    reaction_rule = rxn_SERCA2f_B
)

count_Ca_B_to_SERCA_World = m.Count(
    name = 'Ca_B_to_SERCA_World',
    expression = cterm_count_rxn_SERCA1f_B + cterm_count_rxn_SERCA2f_B,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca_B_to_SERCA_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_background_29_f_B = m.CountTerm(
    reaction_rule = background_29_f_B
)

cterm_count_background_30_f_B = m.CountTerm(
    reaction_rule = background_30_f_B
)

cterm_count_background_31_f_B = m.CountTerm(
    reaction_rule = background_31_f_B
)

cterm_count_background_32_f_B = m.CountTerm(
    reaction_rule = background_32_f_B
)

cterm_count_background_33_f_B = m.CountTerm(
    reaction_rule = background_33_f_B
)

cterm_count_background_34_f_B = m.CountTerm(
    reaction_rule = background_34_f_B
)

cterm_count_background_35_f_B = m.CountTerm(
    reaction_rule = background_35_f_B
)

cterm_count_background_36_f_B = m.CountTerm(
    reaction_rule = background_36_f_B
)

cterm_count_background_37_f_B = m.CountTerm(
    reaction_rule = background_37_f_B
)

cterm_count_background_38_f_B = m.CountTerm(
    reaction_rule = background_38_f_B
)

cterm_count_background_39_f_B = m.CountTerm(
    reaction_rule = background_39_f_B
)

cterm_count_background_40_f_B = m.CountTerm(
    reaction_rule = background_40_f_B
)

cterm_count_background_41_f_B = m.CountTerm(
    reaction_rule = background_41_f_B
)

cterm_count_background_42_f_B = m.CountTerm(
    reaction_rule = background_42_f_B
)

cterm_count_background_43_f_B = m.CountTerm(
    reaction_rule = background_43_f_B
)

cterm_count_background_44_f_B = m.CountTerm(
    reaction_rule = background_44_f_B
)

cterm_count_background_45_f_B = m.CountTerm(
    reaction_rule = background_45_f_B
)

cterm_count_background_46_f_B = m.CountTerm(
    reaction_rule = background_46_f_B
)

cterm_count_background_47_f_B = m.CountTerm(
    reaction_rule = background_47_f_B
)

cterm_count_background_48_f_B = m.CountTerm(
    reaction_rule = background_48_f_B
)

cterm_count_background_49_f_B = m.CountTerm(
    reaction_rule = background_49_f_B
)

cterm_count_background_50_f_B = m.CountTerm(
    reaction_rule = background_50_f_B
)

cterm_count_background_51_f_B = m.CountTerm(
    reaction_rule = background_51_f_B
)

cterm_count_background_52_f_B = m.CountTerm(
    reaction_rule = background_52_f_B
)

cterm_count_background_53_f_B = m.CountTerm(
    reaction_rule = background_53_f_B
)

cterm_count_background_54_f_B = m.CountTerm(
    reaction_rule = background_54_f_B
)

cterm_count_background_55_f_B = m.CountTerm(
    reaction_rule = background_55_f_B
)

cterm_count_background_56_f_B = m.CountTerm(
    reaction_rule = background_56_f_B
)

cterm_count_background_57_f_B = m.CountTerm(
    reaction_rule = background_57_f_B
)

cterm_count_background_58_f_B = m.CountTerm(
    reaction_rule = background_58_f_B
)

cterm_count_background_59_f_B = m.CountTerm(
    reaction_rule = background_59_f_B
)

cterm_count_background_60_f_B = m.CountTerm(
    reaction_rule = background_60_f_B
)

cterm_count_rxn_RyR_flux_r_B = m.CountTerm(
    reaction_rule = rxn_RyR_flux_r_B
)

count_Ca_B_to_RyR_World = m.Count(
    name = 'Ca_B_to_RyR_World',
    expression = cterm_count_background_29_f_B + cterm_count_background_30_f_B + cterm_count_background_31_f_B + cterm_count_background_32_f_B + cterm_count_background_33_f_B + cterm_count_background_34_f_B + cterm_count_background_35_f_B + cterm_count_background_36_f_B + cterm_count_background_37_f_B + cterm_count_background_38_f_B + cterm_count_background_39_f_B + cterm_count_background_40_f_B + cterm_count_background_41_f_B + cterm_count_background_42_f_B + cterm_count_background_43_f_B + cterm_count_background_44_f_B + cterm_count_background_45_f_B + cterm_count_background_46_f_B + cterm_count_background_47_f_B + cterm_count_background_48_f_B + cterm_count_background_49_f_B + cterm_count_background_50_f_B + cterm_count_background_51_f_B + cterm_count_background_52_f_B + cterm_count_background_53_f_B + cterm_count_background_54_f_B + cterm_count_background_55_f_B + cterm_count_background_56_f_B + cterm_count_background_57_f_B + cterm_count_background_58_f_B + cterm_count_background_59_f_B + cterm_count_background_60_f_B + cterm_count_rxn_RyR_flux_r_B,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca_B_to_RyR_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_background_80_f_B = m.CountTerm(
    reaction_rule = background_80_f_B
)

cterm_count_background_82_f_B = m.CountTerm(
    reaction_rule = background_82_f_B
)

cterm_count_background_84_f_B = m.CountTerm(
    reaction_rule = background_84_f_B
)

cterm_count_background_86_f_B = m.CountTerm(
    reaction_rule = background_86_f_B
)

cterm_count_background_87_f_B = m.CountTerm(
    reaction_rule = background_87_f_B
)

cterm_count_background_88_f_B = m.CountTerm(
    reaction_rule = background_88_f_B
)

cterm_count_background_89_f_B = m.CountTerm(
    reaction_rule = background_89_f_B
)

cterm_count_background_90_f_B = m.CountTerm(
    reaction_rule = background_90_f_B
)

cterm_count_background_92_f_B = m.CountTerm(
    reaction_rule = background_92_f_B
)

cterm_count_background_94_f_B = m.CountTerm(
    reaction_rule = background_94_f_B
)

cterm_count_background_96_f_B = m.CountTerm(
    reaction_rule = background_96_f_B
)

cterm_count_background_98_f_B = m.CountTerm(
    reaction_rule = background_98_f_B
)

cterm_count_background_99_f_B = m.CountTerm(
    reaction_rule = background_99_f_B
)

cterm_count_background_100_f_B = m.CountTerm(
    reaction_rule = background_100_f_B
)

cterm_count_background_101_f_B = m.CountTerm(
    reaction_rule = background_101_f_B
)

cterm_count_background_102_f_B = m.CountTerm(
    reaction_rule = background_102_f_B
)

cterm_count_background_104_f_B = m.CountTerm(
    reaction_rule = background_104_f_B
)

cterm_count_background_106_f_B = m.CountTerm(
    reaction_rule = background_106_f_B
)

cterm_count_background_108_f_B = m.CountTerm(
    reaction_rule = background_108_f_B
)

cterm_count_background_110_f_B = m.CountTerm(
    reaction_rule = background_110_f_B
)

cterm_count_background_111_f_B = m.CountTerm(
    reaction_rule = background_111_f_B
)

cterm_count_background_112_f_B = m.CountTerm(
    reaction_rule = background_112_f_B
)

cterm_count_background_113_f_B = m.CountTerm(
    reaction_rule = background_113_f_B
)

cterm_count_background_114_f_B = m.CountTerm(
    reaction_rule = background_114_f_B
)

count_Ca_B_to_IP3R_World = m.Count(
    name = 'Ca_B_to_IP3R_World',
    expression = cterm_count_background_80_f_B + cterm_count_background_82_f_B + cterm_count_background_84_f_B + cterm_count_background_86_f_B + cterm_count_background_87_f_B + cterm_count_background_88_f_B + cterm_count_background_89_f_B + cterm_count_background_90_f_B + cterm_count_background_92_f_B + cterm_count_background_94_f_B + cterm_count_background_96_f_B + cterm_count_background_98_f_B + cterm_count_background_99_f_B + cterm_count_background_100_f_B + cterm_count_background_101_f_B + cterm_count_background_102_f_B + cterm_count_background_104_f_B + cterm_count_background_106_f_B + cterm_count_background_108_f_B + cterm_count_background_110_f_B + cterm_count_background_111_f_B + cterm_count_background_112_f_B + cterm_count_background_113_f_B + cterm_count_background_114_f_B,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca_B_to_IP3R_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_Ca2_ER_species_SA = m.CountTerm(
    species_pattern = m.Complex('Ca2_ER'),
    region = SA
)

count_Ca2_ER_SA = m.Count(
    name = 'Ca2_ER_SA',
    expression = cterm_count_Ca2_ER_species_SA,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca2_ER_SA.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_RyR_O_species = m.CountTerm(
    species_pattern = m.Complex('RyR_O', orientation = m.Orientation.UP)
)

count_RyR_O_World = m.Count(
    name = 'RyR_O_World',
    expression = cterm_count_RyR_O_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/RyR_O_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_RyR_C_species = m.CountTerm(
    species_pattern = m.Complex('RyR_C', orientation = m.Orientation.UP)
)

cterm_count_RyR_CI_species = m.CountTerm(
    species_pattern = m.Complex('RyR_CI', orientation = m.Orientation.UP)
)

cterm_count_RyR_OI_species = m.CountTerm(
    species_pattern = m.Complex('RyR_OI', orientation = m.Orientation.UP)
)

count_RyR_total_World = m.Count(
    name = 'RyR_total_World',
    expression = cterm_count_RyR_C_species + cterm_count_RyR_O_species + cterm_count_RyR_CI_species + cterm_count_RyR_OI_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/RyR_total_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_IP3R_ps_s1_110_s2_110_s3_110_pe__species = m.CountTerm(
    species_pattern = m.Complex('IP3R(s1~110,s2~110,s3~110)', orientation = m.Orientation.UP)
)

count_IP3R_open_World = m.Count(
    name = 'IP3R_open_World',
    expression = cterm_count_IP3R_ps_s1_110_s2_110_s3_110_pe__species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/IP3R_open_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_IP3R_species = m.CountTerm(
    species_pattern = m.Complex('IP3R', orientation = m.Orientation.UP)
)

count_IP3R_total_World = m.Count(
    name = 'IP3R_total_World',
    expression = cterm_count_IP3R_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/IP3R_total_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_SERCAx_species = m.CountTerm(
    species_pattern = m.Complex('SERCAx', orientation = m.Orientation.UP)
)

cterm_count_SERCAx1_species = m.CountTerm(
    species_pattern = m.Complex('SERCAx1', orientation = m.Orientation.UP)
)

cterm_count_SERCAx2_species = m.CountTerm(
    species_pattern = m.Complex('SERCAx2', orientation = m.Orientation.UP)
)

cterm_count_SERCAy_species = m.CountTerm(
    species_pattern = m.Complex('SERCAy', orientation = m.Orientation.UP)
)

cterm_count_SERCAy1_species = m.CountTerm(
    species_pattern = m.Complex('SERCAy1', orientation = m.Orientation.UP)
)

cterm_count_SERCAy2_species = m.CountTerm(
    species_pattern = m.Complex('SERCAy2', orientation = m.Orientation.UP)
)

count_SERCA_total_World = m.Count(
    name = 'SERCA_total_World',
    expression = cterm_count_SERCAx_species + cterm_count_SERCAx1_species + cterm_count_SERCAx2_species + cterm_count_SERCAy_species + cterm_count_SERCAy1_species + cterm_count_SERCAy2_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/SERCA_total_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_rxn_RyR_flux_f = m.CountTerm(
    reaction_rule = rxn_RyR_flux_f
)

count_rxn_RyR_flux_f_World = m.Count(
    name = 'rxn_RyR_flux_f_World',
    expression = cterm_count_rxn_RyR_flux_f,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_RyR_flux_f_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_rxn_RyR_flux_r = m.CountTerm(
    reaction_rule = rxn_RyR_flux_r
)

count_rxn_RyR_flux_r_World = m.Count(
    name = 'rxn_RyR_flux_r_World',
    expression = cterm_count_rxn_RyR_flux_r,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_RyR_flux_r_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_rxn_IP3R_flux = m.CountTerm(
    reaction_rule = rxn_IP3R_flux
)

count_rxn_IP3R_flux_World = m.Count(
    name = 'rxn_IP3R_flux_World',
    expression = cterm_count_rxn_IP3R_flux,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_IP3R_flux_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_rxn_SERCA_leak = m.CountTerm(
    reaction_rule = rxn_SERCA_leak
)

count_rxn_SERCA_leak_World = m.Count(
    name = 'rxn_SERCA_leak_World',
    expression = cterm_count_rxn_SERCA_leak,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_SERCA_leak_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_Ca_free_total_World = m.Count(
    name = 'Ca_free_total_World',
    expression = cterm_count_Ca2_species + cterm_count_Ca_A_species + cterm_count_Ca_B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca_free_total_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_Bm_total_World = m.Count(
    name = 'Bm_total_World',
    expression = cterm_count_Bm_species + cterm_count_CaBm_species + cterm_count_CaBm_A_species + cterm_count_CaBm_B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Bm_total_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_Bf_total_World = m.Count(
    name = 'Bf_total_World',
    expression = cterm_count_Bf_species + cterm_count_CaBf_species + cterm_count_CaBf_A_species + cterm_count_CaBf_B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Bf_total_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_PMCA_total_World = m.Count(
    name = 'PMCA_total_World',
    expression = cterm_count_PMCA_species + cterm_count_PMCA1_species + cterm_count_PMCA1_A_species + cterm_count_PMCA1_B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/PMCA_total_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_NCX_total_World = m.Count(
    name = 'NCX_total_World',
    expression = cterm_count_NCX_species + cterm_count_NCX1_species + cterm_count_NCX1_A_species + cterm_count_NCX1_B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NCX_total_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_PLC_total_World = m.Count(
    name = 'PLC_total_World',
    expression = cterm_count_PLC_species + cterm_count_PLC_Ca_species + cterm_count_PLC_Ca_PIP2_species + cterm_count_PLC_Ca_A_species + cterm_count_PLC_Ca_PIP2_A_species + cterm_count_PLC_Ca_B_species + cterm_count_PLC_Ca_PIP2_B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/PLC_total_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_NMDAR_A_0_species = m.CountTerm(
    species_pattern = m.Complex('NMDAR_A_0', orientation = m.Orientation.UP)
)

count_NMDAR_A_0_World = m.Count(
    name = 'NMDAR_A_0_World',
    expression = cterm_count_NMDAR_A_0_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_A_0_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_NMDAR_A_1_species = m.CountTerm(
    species_pattern = m.Complex('NMDAR_A_1', orientation = m.Orientation.UP)
)

count_NMDAR_A_1_World = m.Count(
    name = 'NMDAR_A_1_World',
    expression = cterm_count_NMDAR_A_1_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_A_1_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_NMDAR_A_2_species = m.CountTerm(
    species_pattern = m.Complex('NMDAR_A_2', orientation = m.Orientation.UP)
)

count_NMDAR_A_2_World = m.Count(
    name = 'NMDAR_A_2_World',
    expression = cterm_count_NMDAR_A_2_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_A_2_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_NMDAR_A_D_species = m.CountTerm(
    species_pattern = m.Complex('NMDAR_A_D', orientation = m.Orientation.UP)
)

count_NMDAR_A_D_World = m.Count(
    name = 'NMDAR_A_D_World',
    expression = cterm_count_NMDAR_A_D_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_A_D_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_NMDAR_A_0B_species = m.CountTerm(
    species_pattern = m.Complex('NMDAR_A_0B', orientation = m.Orientation.UP)
)

count_NMDAR_A_0B_World = m.Count(
    name = 'NMDAR_A_0B_World',
    expression = cterm_count_NMDAR_A_0B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_A_0B_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_NMDAR_A_1B_species = m.CountTerm(
    species_pattern = m.Complex('NMDAR_A_1B', orientation = m.Orientation.UP)
)

count_NMDAR_A_1B_World = m.Count(
    name = 'NMDAR_A_1B_World',
    expression = cterm_count_NMDAR_A_1B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_A_1B_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_NMDAR_A_2B_species = m.CountTerm(
    species_pattern = m.Complex('NMDAR_A_2B', orientation = m.Orientation.UP)
)

count_NMDAR_A_2B_World = m.Count(
    name = 'NMDAR_A_2B_World',
    expression = cterm_count_NMDAR_A_2B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_A_2B_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_NMDAR_A_DB_species = m.CountTerm(
    species_pattern = m.Complex('NMDAR_A_DB', orientation = m.Orientation.UP)
)

count_NMDAR_A_DB_World = m.Count(
    name = 'NMDAR_A_DB_World',
    expression = cterm_count_NMDAR_A_DB_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_A_DB_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_NMDAR_A_species = m.CountTerm(
    species_pattern = m.Complex('NMDAR_A', orientation = m.Orientation.UP)
)

count_NMDAR_A_World = m.Count(
    name = 'NMDAR_A_World',
    expression = cterm_count_NMDAR_A_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_A_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_NMDAR_A_B_species = m.CountTerm(
    species_pattern = m.Complex('NMDAR_A_B', orientation = m.Orientation.UP)
)

count_NMDAR_A_B_World = m.Count(
    name = 'NMDAR_A_B_World',
    expression = cterm_count_NMDAR_A_B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_A_B_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_NMDAR_A_total_World = m.Count(
    name = 'NMDAR_A_total_World',
    expression = cterm_count_NMDAR_A_0_species + cterm_count_NMDAR_A_1_species + cterm_count_NMDAR_A_2_species + cterm_count_NMDAR_A_D_species + cterm_count_NMDAR_A_0B_species + cterm_count_NMDAR_A_1B_species + cterm_count_NMDAR_A_2B_species + cterm_count_NMDAR_A_DB_species + cterm_count_NMDAR_A_species + cterm_count_NMDAR_A_B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_A_total_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_rxn_NMDAR_A = m.CountTerm(
    reaction_rule = rxn_NMDAR_A
)

count_NMDAR_A_Ca_flux_World = m.Count(
    name = 'NMDAR_A_Ca_flux_World',
    expression = cterm_count_rxn_NMDAR_A,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_A_Ca_flux_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_NMDAR_B_0_species = m.CountTerm(
    species_pattern = m.Complex('NMDAR_B_0', orientation = m.Orientation.UP)
)

count_NMDAR_B_0_World = m.Count(
    name = 'NMDAR_B_0_World',
    expression = cterm_count_NMDAR_B_0_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_B_0_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_NMDAR_B_1_species = m.CountTerm(
    species_pattern = m.Complex('NMDAR_B_1', orientation = m.Orientation.UP)
)

count_NMDAR_B_1_World = m.Count(
    name = 'NMDAR_B_1_World',
    expression = cterm_count_NMDAR_B_1_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_B_1_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_NMDAR_B_2_species = m.CountTerm(
    species_pattern = m.Complex('NMDAR_B_2', orientation = m.Orientation.UP)
)

count_NMDAR_B_2_World = m.Count(
    name = 'NMDAR_B_2_World',
    expression = cterm_count_NMDAR_B_2_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_B_2_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_NMDAR_B_D_species = m.CountTerm(
    species_pattern = m.Complex('NMDAR_B_D', orientation = m.Orientation.UP)
)

count_NMDAR_B_D_World = m.Count(
    name = 'NMDAR_B_D_World',
    expression = cterm_count_NMDAR_B_D_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_B_D_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_NMDAR_B_0B_species = m.CountTerm(
    species_pattern = m.Complex('NMDAR_B_0B', orientation = m.Orientation.UP)
)

count_NMDAR_B_0B_World = m.Count(
    name = 'NMDAR_B_0B_World',
    expression = cterm_count_NMDAR_B_0B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_B_0B_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_NMDAR_B_1B_species = m.CountTerm(
    species_pattern = m.Complex('NMDAR_B_1B', orientation = m.Orientation.UP)
)

count_NMDAR_B_1B_World = m.Count(
    name = 'NMDAR_B_1B_World',
    expression = cterm_count_NMDAR_B_1B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_B_1B_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_NMDAR_B_2B_species = m.CountTerm(
    species_pattern = m.Complex('NMDAR_B_2B', orientation = m.Orientation.UP)
)

count_NMDAR_B_2B_World = m.Count(
    name = 'NMDAR_B_2B_World',
    expression = cterm_count_NMDAR_B_2B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_B_2B_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_NMDAR_B_DB_species = m.CountTerm(
    species_pattern = m.Complex('NMDAR_B_DB', orientation = m.Orientation.UP)
)

count_NMDAR_B_DB_World = m.Count(
    name = 'NMDAR_B_DB_World',
    expression = cterm_count_NMDAR_B_DB_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_B_DB_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_NMDAR_B_species = m.CountTerm(
    species_pattern = m.Complex('NMDAR_B', orientation = m.Orientation.UP)
)

count_NMDAR_B_World = m.Count(
    name = 'NMDAR_B_World',
    expression = cterm_count_NMDAR_B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_B_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_NMDAR_B_B_species = m.CountTerm(
    species_pattern = m.Complex('NMDAR_B_B', orientation = m.Orientation.UP)
)

count_NMDAR_B_B_World = m.Count(
    name = 'NMDAR_B_B_World',
    expression = cterm_count_NMDAR_B_B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_B_B_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_NMDAR_B_total_World = m.Count(
    name = 'NMDAR_B_total_World',
    expression = cterm_count_NMDAR_B_0_species + cterm_count_NMDAR_B_1_species + cterm_count_NMDAR_B_2_species + cterm_count_NMDAR_B_D_species + cterm_count_NMDAR_B_0B_species + cterm_count_NMDAR_B_1B_species + cterm_count_NMDAR_B_2B_species + cterm_count_NMDAR_B_DB_species + cterm_count_NMDAR_B_species + cterm_count_NMDAR_B_B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_B_total_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_rxn_NMDAR_B = m.CountTerm(
    reaction_rule = rxn_NMDAR_B
)

count_NMDAR_B_Ca_flux_World = m.Count(
    name = 'NMDAR_B_Ca_flux_World',
    expression = cterm_count_rxn_NMDAR_B,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_B_Ca_flux_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_NMDAR_World = m.Count(
    name = 'NMDAR_World',
    expression = cterm_count_NMDAR_A_species + cterm_count_NMDAR_B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_NMDAR_total_World = m.Count(
    name = 'NMDAR_total_World',
    expression = cterm_count_NMDAR_A_0_species + cterm_count_NMDAR_A_1_species + cterm_count_NMDAR_A_2_species + cterm_count_NMDAR_A_D_species + cterm_count_NMDAR_A_0B_species + cterm_count_NMDAR_A_1B_species + cterm_count_NMDAR_A_2B_species + cterm_count_NMDAR_A_DB_species + cterm_count_NMDAR_A_species + cterm_count_NMDAR_A_B_species + cterm_count_NMDAR_B_0_species + cterm_count_NMDAR_B_1_species + cterm_count_NMDAR_B_2_species + cterm_count_NMDAR_B_D_species + cterm_count_NMDAR_B_0B_species + cterm_count_NMDAR_B_1B_species + cterm_count_NMDAR_B_2B_species + cterm_count_NMDAR_B_DB_species + cterm_count_NMDAR_B_species + cterm_count_NMDAR_B_B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_total_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_NMDAR_Ca_flux_World = m.Count(
    name = 'NMDAR_Ca_flux_World',
    expression = cterm_count_rxn_NMDAR_A + cterm_count_rxn_NMDAR_B,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_Ca_flux_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_VGCC_species = m.CountTerm(
    species_pattern = m.Complex('VGCC', orientation = m.Orientation.UP)
)

count_VGCC_World = m.Count(
    name = 'VGCC_World',
    expression = cterm_count_VGCC_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/VGCC_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_VGCC_0_species = m.CountTerm(
    species_pattern = m.Complex('VGCC_0', orientation = m.Orientation.UP)
)

count_VGCC_0_World = m.Count(
    name = 'VGCC_0_World',
    expression = cterm_count_VGCC_0_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/VGCC_0_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_VGCC_1_species = m.CountTerm(
    species_pattern = m.Complex('VGCC_1', orientation = m.Orientation.UP)
)

count_VGCC_1_World = m.Count(
    name = 'VGCC_1_World',
    expression = cterm_count_VGCC_1_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/VGCC_1_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_VGCC_2_species = m.CountTerm(
    species_pattern = m.Complex('VGCC_2', orientation = m.Orientation.UP)
)

count_VGCC_2_World = m.Count(
    name = 'VGCC_2_World',
    expression = cterm_count_VGCC_2_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/VGCC_2_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_VGCC_3_species = m.CountTerm(
    species_pattern = m.Complex('VGCC_3', orientation = m.Orientation.UP)
)

count_VGCC_3_World = m.Count(
    name = 'VGCC_3_World',
    expression = cterm_count_VGCC_3_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/VGCC_3_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_VGCC_total_World = m.Count(
    name = 'VGCC_total_World',
    expression = cterm_count_VGCC_species + cterm_count_VGCC_0_species + cterm_count_VGCC_1_species + cterm_count_VGCC_2_species + cterm_count_VGCC_3_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/VGCC_total_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_rxn_VGCC = m.CountTerm(
    reaction_rule = rxn_VGCC
)

count_VGCC_Ca_flux_World = m.Count(
    name = 'VGCC_Ca_flux_World',
    expression = cterm_count_rxn_VGCC,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/VGCC_Ca_flux_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_VSCC_World = m.Count(
    name = 'VSCC_World',
    expression = cterm_count_VGCC_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/VSCC_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_VSCC_Ca_flux_World = m.Count(
    name = 'VSCC_Ca_flux_World',
    expression = cterm_count_rxn_VGCC,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/VSCC_Ca_flux_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

# ---- create observables object and add components ----

observables = m.Observables()
observables.add_viz_output(viz_output)
observables.add_count(count_Ca2_World)
observables.add_count(count_CaBm_World)
observables.add_count(count_CaBf_World)
observables.add_count(count_PMCA1_World)
observables.add_count(count_NCX1_World)
observables.add_count(count_PLC_Ca_World)
observables.add_count(count_PLC_Ca_PIP2_World)
observables.add_count(count_Ca_A_World)
observables.add_count(count_CaBm_A_World)
observables.add_count(count_CaBf_A_World)
observables.add_count(count_PMCA1_A_World)
observables.add_count(count_NCX1_A_World)
observables.add_count(count_PLC_Ca_A_World)
observables.add_count(count_PLC_Ca_PIP2_A_World)
observables.add_count(count_Ca_B_World)
observables.add_count(count_CaBm_B_World)
observables.add_count(count_CaBf_B_World)
observables.add_count(count_PMCA1_B_World)
observables.add_count(count_NCX1_B_World)
observables.add_count(count_PLC_Ca_B_World)
observables.add_count(count_PLC_Ca_PIP2_B_World)
observables.add_count(count_glu_World)
observables.add_count(count_Bm_World)
observables.add_count(count_Bf_World)
observables.add_count(count_PMCA_World)
observables.add_count(count_NCX_World)
observables.add_count(count_PLC_World)
observables.add_count(count_Ca_background_inventory_World)
observables.add_count(count_Ca2_Mushroom_transparent)
observables.add_count(count_Ca2_Mushroom_dendrite)
observables.add_count(count_Ca2Null_World)
observables.add_count(count_rxn_PMCA_World)
observables.add_count(count_rxn_NCX_World)
observables.add_count(count_Ca_A_inventory_World)
observables.add_count(count_Ca_A_Mushroom_transparent)
observables.add_count(count_Ca_A_Mushroom_dendrite)
observables.add_count(count_Ca2Null_A_World)
observables.add_count(count_rxn_PMCA_A_World)
observables.add_count(count_rxn_NCX_A_World)
observables.add_count(count_Ca_B_inventory_World)
observables.add_count(count_Ca_B_Mushroom_transparent)
observables.add_count(count_Ca_B_Mushroom_dendrite)
observables.add_count(count_Ca2Null_B_World)
observables.add_count(count_rxn_PMCA_B_World)
observables.add_count(count_rxn_NCX_B_World)
observables.add_count(count_Ca_A_to_SERCA_World)
observables.add_count(count_Ca_A_to_RyR_World)
observables.add_count(count_Ca_A_to_IP3R_World)
observables.add_count(count_Ca_B_to_SERCA_World)
observables.add_count(count_Ca_B_to_RyR_World)
observables.add_count(count_Ca_B_to_IP3R_World)
observables.add_count(count_Ca2_ER_SA)
observables.add_count(count_RyR_O_World)
observables.add_count(count_RyR_total_World)
observables.add_count(count_IP3R_open_World)
observables.add_count(count_IP3R_total_World)
observables.add_count(count_SERCA_total_World)
observables.add_count(count_rxn_RyR_flux_f_World)
observables.add_count(count_rxn_RyR_flux_r_World)
observables.add_count(count_rxn_IP3R_flux_World)
observables.add_count(count_rxn_SERCA_leak_World)
observables.add_count(count_Ca_free_total_World)
observables.add_count(count_Bm_total_World)
observables.add_count(count_Bf_total_World)
observables.add_count(count_PMCA_total_World)
observables.add_count(count_NCX_total_World)
observables.add_count(count_PLC_total_World)
observables.add_count(count_NMDAR_A_0_World)
observables.add_count(count_NMDAR_A_1_World)
observables.add_count(count_NMDAR_A_2_World)
observables.add_count(count_NMDAR_A_D_World)
observables.add_count(count_NMDAR_A_0B_World)
observables.add_count(count_NMDAR_A_1B_World)
observables.add_count(count_NMDAR_A_2B_World)
observables.add_count(count_NMDAR_A_DB_World)
observables.add_count(count_NMDAR_A_World)
observables.add_count(count_NMDAR_A_B_World)
observables.add_count(count_NMDAR_A_total_World)
observables.add_count(count_NMDAR_A_Ca_flux_World)
observables.add_count(count_NMDAR_B_0_World)
observables.add_count(count_NMDAR_B_1_World)
observables.add_count(count_NMDAR_B_2_World)
observables.add_count(count_NMDAR_B_D_World)
observables.add_count(count_NMDAR_B_0B_World)
observables.add_count(count_NMDAR_B_1B_World)
observables.add_count(count_NMDAR_B_2B_World)
observables.add_count(count_NMDAR_B_DB_World)
observables.add_count(count_NMDAR_B_World)
observables.add_count(count_NMDAR_B_B_World)
observables.add_count(count_NMDAR_B_total_World)
observables.add_count(count_NMDAR_B_Ca_flux_World)
observables.add_count(count_NMDAR_World)
observables.add_count(count_NMDAR_total_World)
observables.add_count(count_NMDAR_Ca_flux_World)
observables.add_count(count_VGCC_World)
observables.add_count(count_VGCC_0_World)
observables.add_count(count_VGCC_1_World)
observables.add_count(count_VGCC_2_World)
observables.add_count(count_VGCC_3_World)
observables.add_count(count_VGCC_total_World)
observables.add_count(count_VGCC_Ca_flux_World)
observables.add_count(count_VSCC_World)
observables.add_count(count_VSCC_Ca_flux_World)
