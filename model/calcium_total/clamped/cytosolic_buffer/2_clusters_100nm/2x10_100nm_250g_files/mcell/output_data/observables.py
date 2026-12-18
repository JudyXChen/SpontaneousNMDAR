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
    species_list = [m.Species('Ca2'), m.Species('sNMDAR_0')],
    every_n_timesteps = 10000
)

# ---- declaration of rxn rules defined in BNGL and used in counts ----
rxn_SERCA_y2y1f = subsystem.find_reaction_rule('rxn_SERCA_y2y1f')
assert rxn_SERCA_y2y1f, "Reaction rule 'rxn_SERCA_y2y1f' was not found"

rxn_SERCA_y2y1r = subsystem.find_reaction_rule('rxn_SERCA_y2y1r')
assert rxn_SERCA_y2y1r, "Reaction rule 'rxn_SERCA_y2y1r' was not found"

rxn_SERCA_y1y0f = subsystem.find_reaction_rule('rxn_SERCA_y1y0f')
assert rxn_SERCA_y1y0f, "Reaction rule 'rxn_SERCA_y1y0f' was not found"

rxn_SERCA_y1y0r = subsystem.find_reaction_rule('rxn_SERCA_y1y0r')
assert rxn_SERCA_y1y0r, "Reaction rule 'rxn_SERCA_y1y0r' was not found"

rxn_RyR_flux_f = subsystem.find_reaction_rule('rxn_RyR_flux_f')
assert rxn_RyR_flux_f, "Reaction rule 'rxn_RyR_flux_f' was not found"

rxn_RyR_flux_r = subsystem.find_reaction_rule('rxn_RyR_flux_r')
assert rxn_RyR_flux_r, "Reaction rule 'rxn_RyR_flux_r' was not found"

rxn_IP3R_flux = subsystem.find_reaction_rule('rxn_IP3R_flux')
assert rxn_IP3R_flux, "Reaction rule 'rxn_IP3R_flux' was not found"

rxn_sNMDAR = subsystem.find_reaction_rule('rxn_sNMDAR')
assert rxn_sNMDAR, "Reaction rule 'rxn_sNMDAR' was not found"

rxn_sVGCC = subsystem.find_reaction_rule('rxn_sVGCC')
assert rxn_sVGCC, "Reaction rule 'rxn_sVGCC' was not found"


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

cterm_count_Ca2_species = m.CountTerm(
    species_pattern = m.Complex('Ca2')
)

count_Ca2_World = m.Count(
    name = 'Ca2_World',
    expression = cterm_count_Ca2_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca2_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_CaBm_species_Mushroom_transparent = m.CountTerm(
    species_pattern = m.Complex('CaBm'),
    region = Mushroom_transparent
)

count_CaBm_Mushroom_transparent = m.Count(
    name = 'CaBm_Mushroom_transparent',
    expression = cterm_count_CaBm_species_Mushroom_transparent,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/CaBm_Mushroom_transparent.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_CaBf_species = m.CountTerm(
    species_pattern = m.Complex('CaBf')
)

count_CaBf_World = m.Count(
    name = 'CaBf_World',
    expression = cterm_count_CaBf_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/CaBf_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_Bf_species_Mushroom_transparent = m.CountTerm(
    species_pattern = m.Complex('Bf'),
    region = Mushroom_transparent
)

count_Bf_Mushroom_transparent = m.Count(
    name = 'Bf_Mushroom_transparent',
    expression = cterm_count_Bf_species_Mushroom_transparent,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Bf_Mushroom_transparent.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_Bm_species_Mushroom_transparent = m.CountTerm(
    species_pattern = m.Complex('Bm'),
    region = Mushroom_transparent
)

count_Bm_Mushroom_transparent = m.Count(
    name = 'Bm_Mushroom_transparent',
    expression = cterm_count_Bm_species_Mushroom_transparent,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Bm_Mushroom_transparent.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_sVGCC_species = m.CountTerm(
    species_pattern = m.Complex('sVGCC', orientation = m.Orientation.UP)
)

count_VSCC_World = m.Count(
    name = 'VSCC_World',
    expression = cterm_count_sVGCC_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/VSCC_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_sNMDAR_species = m.CountTerm(
    species_pattern = m.Complex('sNMDAR', orientation = m.Orientation.UP)
)

count_NMDAR_World = m.Count(
    name = 'NMDAR_World',
    expression = cterm_count_sNMDAR_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_rxn_sNMDAR = m.CountTerm(
    reaction_rule = rxn_sNMDAR
)

count_NMDAR_Ca_flux_World = m.Count(
    name = 'NMDAR_Ca_flux_World',
    expression = cterm_count_rxn_sNMDAR,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_Ca_flux_World.dat',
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

cterm_count_Ca2_species_Spine_base = m.CountTerm(
    species_pattern = m.Complex('Ca2'),
    region = Spine_base
)

count_Ca2_Spine_base = m.Count(
    name = 'Ca2_Spine_base',
    expression = cterm_count_Ca2_species_Spine_base,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca2_Spine_base.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_Ca2_species_cylinder_side1 = m.CountTerm(
    species_pattern = m.Complex('Ca2'),
    region = cylinder_side1
)

count_Ca2_cylinder_side1 = m.Count(
    name = 'Ca2_cylinder_side1',
    expression = cterm_count_Ca2_species_cylinder_side1,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca2_cylinder_side1.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_Ca2_species_cylinder_side2 = m.CountTerm(
    species_pattern = m.Complex('Ca2'),
    region = cylinder_side2
)

count_Ca2_cylinder_side2 = m.Count(
    name = 'Ca2_cylinder_side2',
    expression = cterm_count_Ca2_species_cylinder_side2,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca2_cylinder_side2.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_Ca2_species_head_neck = m.CountTerm(
    species_pattern = m.Complex('Ca2'),
    region = head_neck
)

count_Ca2_head_neck = m.Count(
    name = 'Ca2_head_neck',
    expression = cterm_count_Ca2_species_head_neck,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca2_head_neck.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_Ca2_species_SA = m.CountTerm(
    species_pattern = m.Complex('Ca2'),
    region = SA
)

count_Ca2_SA = m.Count(
    name = 'Ca2_SA',
    expression = cterm_count_Ca2_species_SA,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca2_SA.dat',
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

cterm_count_IP3R_ps_s1_110_pe__species = m.CountTerm(
    species_pattern = m.Complex('IP3R(s1~110)', orientation = m.Orientation.UP)
)

count_IP3R_s1_110_World = m.Count(
    name = 'IP3R_s1_110_World',
    expression = cterm_count_IP3R_ps_s1_110_pe__species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/IP3R_s1_110_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_IP3R_ps_s2_110_pe__species = m.CountTerm(
    species_pattern = m.Complex('IP3R(s2~110)', orientation = m.Orientation.UP)
)

count_IP3R_s2_110_World = m.Count(
    name = 'IP3R_s2_110_World',
    expression = cterm_count_IP3R_ps_s2_110_pe__species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/IP3R_s2_110_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_IP3R_ps_s3_110_pe__species = m.CountTerm(
    species_pattern = m.Complex('IP3R(s3~110)', orientation = m.Orientation.UP)
)

count_IP3R_s3_110_World = m.Count(
    name = 'IP3R_s3_110_World',
    expression = cterm_count_IP3R_ps_s3_110_pe__species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/IP3R_s3_110_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_rxn_IP3R_flux = m.CountTerm(
    reaction_rule = rxn_IP3R_flux
)

count_IP3R_flux_World = m.Count(
    name = 'IP3R_flux_World',
    expression = cterm_count_rxn_IP3R_flux,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/IP3R_flux_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_rxn_RyR_flux_f = m.CountTerm(
    reaction_rule = rxn_RyR_flux_f
)

count_RyR_flux_f_World = m.Count(
    name = 'RyR_flux_f_World',
    expression = cterm_count_rxn_RyR_flux_f,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/RyR_flux_f_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_rxn_RyR_flux_r = m.CountTerm(
    reaction_rule = rxn_RyR_flux_r
)

count_RyR_flux_r_World = m.Count(
    name = 'RyR_flux_r_World',
    expression = cterm_count_rxn_RyR_flux_r,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/RyR_flux_r_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_RyR_flux_net_World = m.Count(
    name = 'RyR_flux_net_World',
    expression = cterm_count_rxn_RyR_flux_f - cterm_count_rxn_RyR_flux_r,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/RyR_flux_net_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_rxn_SERCA_leak = m.CountTerm(
    reaction_rule = rxn_SERCA_leak
)

count_SERCA_leak_World = m.Count(
    name = 'SERCA_leak_World',
    expression = cterm_count_rxn_SERCA_leak,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/SERCA_leak_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_rxn_SERCA_y2y1f = m.CountTerm(
    reaction_rule = rxn_SERCA_y2y1f
)

count_rxn_SERCA_y2y1f_World = m.Count(
    name = 'rxn_SERCA_y2y1f_World',
    expression = cterm_count_rxn_SERCA_y2y1f,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_SERCA_y2y1f_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_rxn_SERCA_y2y1r = m.CountTerm(
    reaction_rule = rxn_SERCA_y2y1r
)

count_rxn_SERCA_y2y1r_World = m.Count(
    name = 'rxn_SERCA_y2y1r_World',
    expression = cterm_count_rxn_SERCA_y2y1r,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_SERCA_y2y1r_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_rxn_SERCA_y1y0f = m.CountTerm(
    reaction_rule = rxn_SERCA_y1y0f
)

count_rxn_SERCA_y1y0f_World = m.Count(
    name = 'rxn_SERCA_y1y0f_World',
    expression = cterm_count_rxn_SERCA_y1y0f,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_SERCA_y1y0f_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_rxn_SERCA_y1y0r = m.CountTerm(
    reaction_rule = rxn_SERCA_y1y0r
)

count_rxn_SERCA_y1y0r_World = m.Count(
    name = 'rxn_SERCA_y1y0r_World',
    expression = cterm_count_rxn_SERCA_y1y0r,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_SERCA_y1y0r_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_rxn_SERCA_x2y2f = m.CountTerm(
    reaction_rule = rxn_SERCA_x2y2f
)

count_rxn_SERCA_x2y2f_World = m.Count(
    name = 'rxn_SERCA_x2y2f_World',
    expression = cterm_count_rxn_SERCA_x2y2f,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_SERCA_x2y2f_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_rxn_SERCA_x2y2r = m.CountTerm(
    reaction_rule = rxn_SERCA_x2y2r
)

count_rxn_SERCA_x2y2r_World = m.Count(
    name = 'rxn_SERCA_x2y2r_World',
    expression = cterm_count_rxn_SERCA_x2y2r,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_SERCA_x2y2r_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_SERCA_flux_World = m.Count(
    name = 'SERCA_flux_World',
    expression = cterm_count_rxn_SERCA_y2y1f + cterm_count_rxn_SERCA_y1y0f - cterm_count_rxn_SERCA_y2y1r - cterm_count_rxn_SERCA_y1y0r,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/SERCA_flux_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_sNMDAR_0_species = m.CountTerm(
    species_pattern = m.Complex('sNMDAR_0', orientation = m.Orientation.UP)
)

count_sNMDAR_0_World = m.Count(
    name = 'sNMDAR_0_World',
    expression = cterm_count_sNMDAR_0_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/sNMDAR_0_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_sNMDAR_1_species = m.CountTerm(
    species_pattern = m.Complex('sNMDAR_1', orientation = m.Orientation.UP)
)

count_sNMDAR_1_World = m.Count(
    name = 'sNMDAR_1_World',
    expression = cterm_count_sNMDAR_1_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/sNMDAR_1_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_sNMDAR_2_species = m.CountTerm(
    species_pattern = m.Complex('sNMDAR_2', orientation = m.Orientation.UP)
)

count_sNMDAR_2_World = m.Count(
    name = 'sNMDAR_2_World',
    expression = cterm_count_sNMDAR_2_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/sNMDAR_2_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_sNMDAR_D_species = m.CountTerm(
    species_pattern = m.Complex('sNMDAR_D', orientation = m.Orientation.UP)
)

count_sNMDAR_D_World = m.Count(
    name = 'sNMDAR_D_World',
    expression = cterm_count_sNMDAR_D_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/sNMDAR_D_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_sNMDAR_0B_species = m.CountTerm(
    species_pattern = m.Complex('sNMDAR_0B', orientation = m.Orientation.UP)
)

count_sNMDAR_0B_World = m.Count(
    name = 'sNMDAR_0B_World',
    expression = cterm_count_sNMDAR_0B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/sNMDAR_0B_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_sNMDAR_1B_species = m.CountTerm(
    species_pattern = m.Complex('sNMDAR_1B', orientation = m.Orientation.UP)
)

count_sNMDAR_1B_World = m.Count(
    name = 'sNMDAR_1B_World',
    expression = cterm_count_sNMDAR_1B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/sNMDAR_1B_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_sNMDAR_2B_species = m.CountTerm(
    species_pattern = m.Complex('sNMDAR_2B', orientation = m.Orientation.UP)
)

count_sNMDAR_2B_World = m.Count(
    name = 'sNMDAR_2B_World',
    expression = cterm_count_sNMDAR_2B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/sNMDAR_2B_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_sNMDAR_DB_species = m.CountTerm(
    species_pattern = m.Complex('sNMDAR_DB', orientation = m.Orientation.UP)
)

count_sNMDAR_DB_World = m.Count(
    name = 'sNMDAR_DB_World',
    expression = cterm_count_sNMDAR_DB_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/sNMDAR_DB_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_sNMDAR_World = m.Count(
    name = 'sNMDAR_World',
    expression = cterm_count_sNMDAR_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/sNMDAR_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_sNMDAR_B_species = m.CountTerm(
    species_pattern = m.Complex('sNMDAR_B', orientation = m.Orientation.UP)
)

count_sNMDAR_B_World = m.Count(
    name = 'sNMDAR_B_World',
    expression = cterm_count_sNMDAR_B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/sNMDAR_B_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_sNMDAR_total_World = m.Count(
    name = 'sNMDAR_total_World',
    expression = cterm_count_sNMDAR_0_species + cterm_count_sNMDAR_1_species + cterm_count_sNMDAR_2_species + cterm_count_sNMDAR_D_species + cterm_count_sNMDAR_0B_species + cterm_count_sNMDAR_1B_species + cterm_count_sNMDAR_2B_species + cterm_count_sNMDAR_DB_species + cterm_count_sNMDAR_species + cterm_count_sNMDAR_B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/sNMDAR_total_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_sNMDAR_Ca_flux_World = m.Count(
    name = 'sNMDAR_Ca_flux_World',
    expression = cterm_count_rxn_sNMDAR,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/sNMDAR_Ca_flux_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_NMDAR_total_World = m.Count(
    name = 'NMDAR_total_World',
    expression = cterm_count_sNMDAR_0_species + cterm_count_sNMDAR_1_species + cterm_count_sNMDAR_2_species + cterm_count_sNMDAR_D_species + cterm_count_sNMDAR_0B_species + cterm_count_sNMDAR_1B_species + cterm_count_sNMDAR_2B_species + cterm_count_sNMDAR_DB_species + cterm_count_sNMDAR_species + cterm_count_sNMDAR_B_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_total_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_sVGCC_World = m.Count(
    name = 'sVGCC_World',
    expression = cterm_count_sVGCC_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/sVGCC_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_sVGCC_0_species = m.CountTerm(
    species_pattern = m.Complex('sVGCC_0', orientation = m.Orientation.UP)
)

count_sVGCC_0_World = m.Count(
    name = 'sVGCC_0_World',
    expression = cterm_count_sVGCC_0_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/sVGCC_0_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_sVGCC_1_species = m.CountTerm(
    species_pattern = m.Complex('sVGCC_1', orientation = m.Orientation.UP)
)

count_sVGCC_1_World = m.Count(
    name = 'sVGCC_1_World',
    expression = cterm_count_sVGCC_1_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/sVGCC_1_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_sVGCC_2_species = m.CountTerm(
    species_pattern = m.Complex('sVGCC_2', orientation = m.Orientation.UP)
)

count_sVGCC_2_World = m.Count(
    name = 'sVGCC_2_World',
    expression = cterm_count_sVGCC_2_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/sVGCC_2_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_sVGCC_3_species = m.CountTerm(
    species_pattern = m.Complex('sVGCC_3', orientation = m.Orientation.UP)
)

count_sVGCC_3_World = m.Count(
    name = 'sVGCC_3_World',
    expression = cterm_count_sVGCC_3_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/sVGCC_3_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_sVGCC_total_World = m.Count(
    name = 'sVGCC_total_World',
    expression = cterm_count_sVGCC_species + cterm_count_sVGCC_0_species + cterm_count_sVGCC_1_species + cterm_count_sVGCC_2_species + cterm_count_sVGCC_3_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/sVGCC_total_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

cterm_count_rxn_sVGCC = m.CountTerm(
    reaction_rule = rxn_sVGCC
)

count_sVGCC_Ca_flux_World = m.Count(
    name = 'sVGCC_Ca_flux_World',
    expression = cterm_count_rxn_sVGCC,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/sVGCC_Ca_flux_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_VGCC_World = m.Count(
    name = 'VGCC_World',
    expression = cterm_count_sVGCC_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/VGCC_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_VGCC_total_World = m.Count(
    name = 'VGCC_total_World',
    expression = cterm_count_sVGCC_species + cterm_count_sVGCC_0_species + cterm_count_sVGCC_1_species + cterm_count_sVGCC_2_species + cterm_count_sVGCC_3_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/VGCC_total_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_VGCC_Ca_flux_World = m.Count(
    name = 'VGCC_Ca_flux_World',
    expression = cterm_count_rxn_sVGCC,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/VGCC_Ca_flux_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

count_VSCC_Ca_flux_World = m.Count(
    name = 'VSCC_Ca_flux_World',
    expression = cterm_count_rxn_sVGCC,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/VSCC_Ca_flux_World.dat',
    every_n_timesteps = 9.99999999999999912e-06/1e-07
)

# ---- create observables object and add components ----

observables = m.Observables()
observables.add_viz_output(viz_output)
observables.add_count(count_Ca2_Mushroom_transparent)
observables.add_count(count_Ca2_World)
observables.add_count(count_CaBm_Mushroom_transparent)
observables.add_count(count_CaBf_World)
observables.add_count(count_Bf_Mushroom_transparent)
observables.add_count(count_Bm_Mushroom_transparent)
observables.add_count(count_VSCC_World)
observables.add_count(count_NMDAR_World)
observables.add_count(count_NMDAR_Ca_flux_World)
observables.add_count(count_PMCA1_World)
observables.add_count(count_NCX1_World)
observables.add_count(count_Ca2_Spine_base)
observables.add_count(count_Ca2_cylinder_side1)
observables.add_count(count_Ca2_cylinder_side2)
observables.add_count(count_Ca2_head_neck)
observables.add_count(count_Ca2_SA)
observables.add_count(count_Ca2_ER_SA)
observables.add_count(count_RyR_O_World)
observables.add_count(count_Ca2_Mushroom_dendrite)
observables.add_count(count_IP3R_open_World)
observables.add_count(count_IP3R_total_World)
observables.add_count(count_IP3R_s1_110_World)
observables.add_count(count_IP3R_s2_110_World)
observables.add_count(count_IP3R_s3_110_World)
observables.add_count(count_IP3R_flux_World)
observables.add_count(count_RyR_flux_f_World)
observables.add_count(count_RyR_flux_r_World)
observables.add_count(count_RyR_flux_net_World)
observables.add_count(count_SERCA_leak_World)
observables.add_count(count_rxn_SERCA_y2y1f_World)
observables.add_count(count_rxn_SERCA_y2y1r_World)
observables.add_count(count_rxn_SERCA_y1y0f_World)
observables.add_count(count_rxn_SERCA_y1y0r_World)
observables.add_count(count_rxn_SERCA_x2y2f_World)
observables.add_count(count_rxn_SERCA_x2y2r_World)
observables.add_count(count_SERCA_flux_World)
observables.add_count(count_sNMDAR_0_World)
observables.add_count(count_sNMDAR_1_World)
observables.add_count(count_sNMDAR_2_World)
observables.add_count(count_sNMDAR_D_World)
observables.add_count(count_sNMDAR_0B_World)
observables.add_count(count_sNMDAR_1B_World)
observables.add_count(count_sNMDAR_2B_World)
observables.add_count(count_sNMDAR_DB_World)
observables.add_count(count_sNMDAR_World)
observables.add_count(count_sNMDAR_B_World)
observables.add_count(count_sNMDAR_total_World)
observables.add_count(count_sNMDAR_Ca_flux_World)
observables.add_count(count_NMDAR_total_World)
observables.add_count(count_sVGCC_World)
observables.add_count(count_sVGCC_0_World)
observables.add_count(count_sVGCC_1_World)
observables.add_count(count_sVGCC_2_World)
observables.add_count(count_sVGCC_3_World)
observables.add_count(count_sVGCC_total_World)
observables.add_count(count_sVGCC_Ca_flux_World)
observables.add_count(count_VGCC_World)
observables.add_count(count_VGCC_total_World)
observables.add_count(count_VGCC_Ca_flux_World)
observables.add_count(count_VSCC_Ca_flux_World)
