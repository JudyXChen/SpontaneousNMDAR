# WARNING: This is an automatically generated file and will be overwritten
#          by CellBlender on the next model export.

import sys
import os
import math
import shared
import mcell as m

MODEL_PATH = os.path.dirname(os.path.abspath(__file__))

# ---- model parameters ----

# declare all items from parameter_overrides as variables
for parameter_name, value in shared.parameter_overrides.items():
    setattr(sys.modules[__name__], parameter_name, value)

# auxiliary function used to determine whether a parameter was defined
def not_defined(parameter_name):
    return parameter_name not in globals()

# load parameters from BNGL
bngl_params = m.bngl_utils.load_bngl_parameters(os.path.join(MODEL_PATH, 'model.bngl'), shared.parameter_overrides)

Ca_cyto_IC = bngl_params['Ca_cyto_IC']
Ca_ER_IC = bngl_params['Ca_ER_IC']
Ca_ECS_IC = bngl_params['Ca_ECS_IC']
Bf_IC = bngl_params['Bf_IC']
Bm_IC = bngl_params['Bm_IC']
NMDAR_IC = bngl_params['NMDAR_IC']
VSCC_IC = bngl_params['VSCC_IC']
PMCA_IC_HEAD = bngl_params['PMCA_IC_HEAD']
PMCA_IC_NECK = bngl_params['PMCA_IC_NECK']
NCX_IC_HEAD = bngl_params['NCX_IC_HEAD']
NCX_IC_NECK = bngl_params['NCX_IC_NECK']
SERCA_IC = bngl_params['SERCA_IC']
k_CaBm_f = bngl_params['k_CaBm_f']
k_CaBm_r = bngl_params['k_CaBm_r']
k_Ca_N = bngl_params['k_Ca_N']
k_Ca_Bf_f = bngl_params['k_Ca_Bf_f']
k_Ca_Bf_r = bngl_params['k_Ca_Bf_r']
k_SA_leak = bngl_params['k_SA_leak']
k_PMCA_1 = bngl_params['k_PMCA_1']
k_PMCA_2 = bngl_params['k_PMCA_2']
k_PMCA_3 = bngl_params['k_PMCA_3']
k_PMCA_leak = bngl_params['k_PMCA_leak']
k_NCX_1 = bngl_params['k_NCX_1']
k_NCX_2 = bngl_params['k_NCX_2']
k_NCX_3 = bngl_params['k_NCX_3']
k_NCX_leak = bngl_params['k_NCX_leak']
k_SERCA_x0x1 = bngl_params['k_SERCA_x0x1']
k_SERCA_x1x0 = bngl_params['k_SERCA_x1x0']
k_SERCA_x1x2 = bngl_params['k_SERCA_x1x2']
k_SERCA_x2x1 = bngl_params['k_SERCA_x2x1']
k_SERCA_x2y2 = bngl_params['k_SERCA_x2y2']
k_SERCA_y2x2 = bngl_params['k_SERCA_y2x2']
k_SERCA_x0y0 = bngl_params['k_SERCA_x0y0']
k_SERCA_y0x0 = bngl_params['k_SERCA_y0x0']
k_SERCA_y0y1 = bngl_params['k_SERCA_y0y1']
k_SERCA_y1y0 = bngl_params['k_SERCA_y1y0']
k_SERCA_y1y2 = bngl_params['k_SERCA_y1y2']
k_SERCA_y2y1 = bngl_params['k_SERCA_y2y1']
k_SERCA_leak = bngl_params['k_SERCA_leak']
k_C0C1 = bngl_params['k_C0C1']
k_C1C0 = bngl_params['k_C1C0']
k_C1C2 = bngl_params['k_C1C2']
k_C2C1 = bngl_params['k_C2C1']
k_C20 = bngl_params['k_C20']
k_0C2 = bngl_params['k_0C2']
k_C20b = bngl_params['k_C20b']
k_0C2b = bngl_params['k_0C2b']
k_C2D = bngl_params['k_C2D']
k_DC2 = bngl_params['k_DC2']
k_AMPAR_C0C1 = bngl_params['k_AMPAR_C0C1']
k_AMPAR_C1C0 = bngl_params['k_AMPAR_C1C0']
k_AMPAR_C1C2 = bngl_params['k_AMPAR_C1C2']
k_AMPAR_C2C1 = bngl_params['k_AMPAR_C2C1']
k_AMPAR_C20 = bngl_params['k_AMPAR_C20']
k_AMPAR_0C2 = bngl_params['k_AMPAR_0C2']
k_AMPAR_C3C4 = bngl_params['k_AMPAR_C3C4']
k_AMPAR_C4C3 = bngl_params['k_AMPAR_C4C3']
k_AMPAR_C1C3 = bngl_params['k_AMPAR_C1C3']
k_AMPAR_C3C1 = bngl_params['k_AMPAR_C3C1']
k_AMPAR_C2C4 = bngl_params['k_AMPAR_C2C4']
k_AMPAR_C4C2 = bngl_params['k_AMPAR_C4C2']
k_AMPAR_0C5 = bngl_params['k_AMPAR_0C5']
k_AMPAR_C50 = bngl_params['k_AMPAR_C50']
k_AMPAR_C4C5 = bngl_params['k_AMPAR_C4C5']
k_AMPAR_C5C4 = bngl_params['k_AMPAR_C5C4']
AMPAR_IC = bngl_params['AMPAR_IC']
n_AMPAR = bngl_params['n_AMPAR']
alpha = bngl_params['alpha']
beta = bngl_params['beta']
gamma = bngl_params['gamma']
delta = bngl_params['delta']
delta1 = bngl_params['delta1']
k_AB = bngl_params['k_AB']
k_AU = bngl_params['k_AU']
k_IO = bngl_params['k_IO']
k_IC = bngl_params['k_IC']
k_IU = bngl_params['k_IU']
k_FluxRyR = bngl_params['k_FluxRyR']
a1_IP3R = bngl_params['a1_IP3R']
a2_IP3R = bngl_params['a2_IP3R']
a3_IP3R = bngl_params['a3_IP3R']
a4_IP3R = bngl_params['a4_IP3R']
a5_IP3R = bngl_params['a5_IP3R']
b1_IP3R = bngl_params['b1_IP3R']
b2_IP3R = bngl_params['b2_IP3R']
b3_IP3R = bngl_params['b3_IP3R']
b4_IP3R = bngl_params['b4_IP3R']
b5_IP3R = bngl_params['b5_IP3R']
k_IP3R_Ca_flux = bngl_params['k_IP3R_Ca_flux']
k_mGluR_fGlu = bngl_params['k_mGluR_fGlu']
k_mGluR_bGlu = bngl_params['k_mGluR_bGlu']
k_mGluR_Glu_IP3 = bngl_params['k_mGluR_Glu_IP3']
k_mGluR_Glu_fGlu = bngl_params['k_mGluR_Glu_fGlu']
k_mGluR_Glu_bGlu = bngl_params['k_mGluR_Glu_bGlu']
k_mGluR_Glu_Glu_IP3 = bngl_params['k_mGluR_Glu_Glu_IP3']
k_PLC_fCa = bngl_params['k_PLC_fCa']
k_PLC_bCa = bngl_params['k_PLC_bCa']
k_PLC_Ca_fPIP2 = bngl_params['k_PLC_Ca_fPIP2']
k_PLC_Ca_bPIP2 = bngl_params['k_PLC_Ca_bPIP2']
k_PLC_Ca_PIP2_IP3 = bngl_params['k_PLC_Ca_PIP2_IP3']
k_IP3_degrade = bngl_params['k_IP3_degrade']
k_VSCC_1_forward = bngl_params['k_VSCC_1_forward']
k_VSCC_2_forward = bngl_params['k_VSCC_2_forward']
k_VSCC_3_forward = bngl_params['k_VSCC_3_forward']
k_VSCC_4_forward = bngl_params['k_VSCC_4_forward']
k_VSCC_1_reverse = bngl_params['k_VSCC_1_reverse']
k_VSCC_2_reverse = bngl_params['k_VSCC_2_reverse']
k_VSCC_3_reverse = bngl_params['k_VSCC_3_reverse']
k_VSCC_4_reverse = bngl_params['k_VSCC_4_reverse']
k_VSCC_Ca = bngl_params['k_VSCC_Ca']
k_NMDAR_block = bngl_params['k_NMDAR_block']
k_NMDAR_unblock = bngl_params['k_NMDAR_unblock']
k_NMDAR_Ca = bngl_params['k_NMDAR_Ca']
n_NMDAR_cluster_1 = bngl_params['n_NMDAR_cluster_1']
n_glu_cluster_1 = bngl_params['n_glu_cluster_1']
n_NMDAR_cluster_2 = bngl_params['n_NMDAR_cluster_2']
n_glu_cluster_2 = bngl_params['n_glu_cluster_2']
IP3_IC = bngl_params['IP3_IC']
mGluR_IC = bngl_params['mGluR_IC']
PLC_IC = bngl_params['PLC_IC']
n_RyR = bngl_params['n_RyR']
IP3R_IC = bngl_params['IP3R_IC']
D_Bm = bngl_params['D_Bm']
D_Ca2 = bngl_params['D_Ca2']
D_Ca2_ER = bngl_params['D_Ca2_ER']
D_CaBm = bngl_params['D_CaBm']
D_IP3 = bngl_params['D_IP3']
D_glu = bngl_params['D_glu']

# ---- simulation setup ----

if not_defined('ITERATIONS'):
    ITERATIONS = 1000000

if not_defined('TIME_STEP'):
    TIME_STEP = 1e-07

if not_defined('DUMP'):
    DUMP = False

if not_defined('EXPORT_DATA_MODEL'):
    EXPORT_DATA_MODEL = True

if not_defined('SEED'):
    SEED = 1


