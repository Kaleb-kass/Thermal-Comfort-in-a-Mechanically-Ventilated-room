#!/usr/bin/env python3
"""Balance bookkeeping and hand calculations used in the report (energy balance, building physics, comfort sensitivity).

Run from this folder:  python3 -I building_physics.py        (writes building_physics.json and prints a summary)

Nothing here needs OpenFOAM: all case results are read from files that were already written
(raw function-object output and solver logs).  Everything else is closed-form arithmetic.
"""
import json
import re
import numpy as np

ROOT = ".."
CP, G, SIGMA = 1005.0, 9.81, 5.670374e-8          # c_p of the air in the model, gravity, Stefan-Boltzmann
R_AIR = 8314.462618 / 28.96                       # specific gas constant of the model air [J/(kg K)]
P_REF = 1.0e5                                     # reference pressure of the model [Pa]
out = {}


def dat(path):
    return np.loadtxt(path, comments="#")


# =====================================================================================================
# 1. Heat and mass balances, computed from raw output
# =====================================================================================================
def group_sums(log_text):
    """Patch integrals of the wall heat flux printed by the wallHeatFlux function (W, positive into the air)."""
    integ = {m.group(1): float(m.group(4)) for m in
             re.finditer(r"min/max/integ\((\w+)\) = ([-0-9.e+]+), ([-0-9.e+]+), ([-0-9.e+]+)", log_text)}
    return dict(occupants=sum(v for k, v in integ.items() if re.match(r"(head|torso|thigh|shin)\d", k)),
                equipment=sum(v for k, v in integ.items() if re.match(r"(monitor|laptop)\d", k)),
                lights=integ["lights"], window=integ["window"], shell=integ["room"])


def finish(b):
    b["gains"] = b["occupants"] + b["equipment"] + b["lights"]
    b["net"] = b["gains"] + b["window"] + b["shell"]
    b["vent"] = b["m_in"] * CP * (b["T_ret"] - b["T_sup"])
    b["unaccounted"] = b["net"] - b["vent"] - b.get("storage", 0.0)
    b["unaccounted_pct_of_net"] = 100.0 * b["unaccounted"] / b["net"]
    b["mass_imbalance_pct"] = 100.0 * (b["m_out"] - b["m_in"]) / b["m_in"]
    return b


bal = {}
# ---- coarse steady run, iteration 3000
S = f"{ROOT}/office_3d"
g = group_sums(open(f"{S}/log.whf3000").read())
ms = dat(f"{S}/postProcessing/m_supply/0/surfaceFieldValue.dat"); mr = dat(f"{S}/postProcessing/m_return/0/surfaceFieldValue.dat")
m_in = float(-ms[ms[:, 0] == 3000][0, 1]); m_out = float(mr[mr[:, 0] == 3000][0, 1])
blk = [b for b in open(f"{S}/log.mw").read().split("\nTime = ") if b.startswith("3000")][0]
T_ret = float(re.search(r"weightedAverage\(return\) of T = ([0-9.eE+-]+)", blk).group(1)) - 273.15
bal["steady_coarse"] = finish(dict(g, m_in=m_in, m_out=m_out, T_ret=T_ret, T_sup=18.0, iteration=3000))
# surface temperatures of the steady run (area-weighted over the patches, iteration 3000)
# the body and equipment patches carry a uniform imposed flux (44 and 130 W/m2), so each patch area is its integral divided by that flux
integ = {m.group(1): float(m.group(4)) for m in re.finditer(r"min/max/integ\((\w+)\) = ([-0-9.e+]+), ([-0-9.e+]+), ([-0-9.e+]+)", open(f"{S}/log.whf3000").read())}
chk = [b for b in open(f"{S}/log.check").read().split("\nTime = ") if b.startswith("3000")][0]
tavg = {m.group(1): float(m.group(2)) - 273.15 for m in re.finditer(r"areaAverage\((\w+)\) of T = ([0-9.eE+-]+)", chk)}
surf = {}
for name, pat, q in (("occupants", r"(head|torso|thigh|shin)\d", 44.0), ("equipment", r"(monitor|laptop)\d", 130.0)):
    ks = [k for k in integ if re.match(pat, k)]
    surf[name + "_T_C"] = sum(integ[k] / q * tavg[k] for k in ks) / sum(integ[k] / q for k in ks); surf[name + "_area_m2"] = sum(integ[k] / q for k in ks)
surf["lights_T_C"], surf["window_T_C"], surf["shell_T_C"] = tavg["lights"], tavg["window"], tavg["room"]
surf["return_area_average_T_C"] = tavg["return"]
# area of the "room" patch: all inner surfaces minus window, supply slot, return grille, lights and the cabinet footprint (floor 0.5 x 2.0 and end wall 2.0 x 1.8)
surf["shell_area_m2"] = 2 * (6 * 4 + 6 * 2.8 + 4 * 2.8) - 4.5 - 0.3 - 0.3 - 1.44 - (0.5 * 2.0 + 2.0 * 1.8)
bal["steady_coarse"]["surface"] = surf
bal["steady_coarse"]["T_occ_zone_C"] = 293.58296 - 273.15            # volAverage(T) over the occupied zone, iteration 3000 (log.stats)
bal["steady_coarse"]["comfort_zone_mean"] = dict(PMV=-0.25895433, PPD=6.500625, DR_builtin=3.5735468, Top_C=293.77877 - 273.15, T_C=293.58296 - 273.15)

# ---- fine steady run, iteration 1500
F = f"{ROOT}/office_3d_fine/postProcessing"
last = lambda name: float(dat(f"{F}/{name}/0/surfaceFieldValue.dat")[-1, 1])
gf = dict(occupants=last("Q_occupants"), equipment=last("Q_equipment"), lights=last("Q_lights"), window=last("Q_window"), shell=last("Q_room"))
bal["steady_fine"] = finish(dict(gf, m_in=-last("m_supply"), m_out=last("m_return"), T_ret=last("Tret_mw") - 273.15, T_sup=last("Tsup_mw") - 273.15, iteration=1500))
bal["steady_fine"]["T_occ_zone_C"] = 293.07456 - 273.15
bal["steady_fine"]["comfort_zone_mean"] = dict(PMV=-0.37958329, PPD=8.119207, DR_builtin=2.6010137, Top_C=293.19193 - 273.15, T_C=293.07456 - 273.15)

# ---- coarse transient run, 120-135 s (raw output of the surface and volume function objects)
T0 = f"{ROOT}/office_3d_transient/postProcessing"
tmean = lambda name, fn="surfaceFieldValue.dat": float(dat(f"{T0}/{name}/0/{fn}")[:, 1].mean())
gt = dict(occupants=tmean("Q_occupants"), equipment=tmean("Q_equipment"), lights=tmean("Q_lights"), window=tmean("Q_window"), shell=tmean("Q_room"))
t_v, Tv = dat(f"{T0}/Tvol/0/volFieldValue.dat")[:, 0], dat(f"{T0}/Tvol/0/volFieldValue.dat")[:, 1]
V_air = float(re.search(r"# Volume\s*:\s*([0-9.eE+-]+)", open(f"{T0}/Tvol/0/volFieldValue.dat").read()).group(1))
slope = float(np.polyfit(t_v, Tv, 1)[0])                                   # dT/dt of the volume-average air temperature [K/s]
T_vol_mean = float(Tv.mean())
rho = P_REF / (R_AIR * T_vol_mean); m_air = rho * V_air
m_in_t, m_out_t = -tmean("m_supply"), tmean("m_return")
T_ret_t, T_sup_t = tmean("T_return") - 273.15, tmean("T_supply") - 273.15
bt = dict(gt, m_in=m_in_t, m_out=m_out_t, T_ret=T_ret_t, T_sup=T_sup_t, storage=m_air * CP * slope, window_s=[float(t_v[0]), float(t_v[-1])],
          air_volume_m3=V_air, T_vol_C=T_vol_mean - 273.15, dTdt_K_per_h=slope * 3600, air_density=rho, air_mass_kg=m_air)
bal["transient"] = finish(bt)
# the same warming seen as mass leaving by thermal expansion (ideal gas, constant pressure)
bal["transient"]["expansion_outflow_predicted_kg_s"] = m_air * slope / T_vol_mean
bal["transient"]["outflow_excess_observed_kg_s"] = m_out_t - m_in_t
bal["transient"]["extra_enthalpy_out_W"] = (m_out_t - m_in_t) * CP * (T_ret_t + 273.15)
bal["transient"]["absolute_enthalpy_balance_residual_W"] = bt["net"] - (m_out_t * CP * (T_ret_t + 273.15) - m_in_t * CP * (T_sup_t + 273.15))
bal["transient"]["T_occ_zone_C"] = 20.6195                                  # zone mean over 120-135 s (results_report.json)
out["balance"] = bal

# =====================================================================================================
# 2. Room metrics, time scales, ventilation
# =====================================================================================================
V_gross, A_floor, n_occ = 6 * 4 * 2.8, 24.0, 4
Vdot = 0.084                                                              # supply volume flow [m3/s]
mdot = bal["transient"]["m_in"]
Cvent = mdot * CP                                                         # ventilation heat-capacity flow [W/K]
tau_air = m_air / mdot
out["room"] = dict(volume_m3=V_gross, air_volume_m3=V_air, floor_m2=A_floor, gains_W=bal["transient"]["gains"], gains_W_design=700.0,
                   gains_W_per_m2_design=700.0 / A_floor, ach=Vdot * 3600 / V_gross, L_s_per_person=Vdot * 1000 / n_occ, L_s_per_m2=Vdot * 1000 / A_floor,
                   tau_nominal_min=V_gross / Vdot / 60, tau_air_mass_min=tau_air / 60, ventilation_conductance_W_K=Cvent,
                   temperature_effectiveness_transient=(T_ret_t - T_sup_t) / (bal["transient"]["T_occ_zone_C"] - T_sup_t),
                   temperature_effectiveness_steady=(bal["steady_coarse"]["T_ret"] - 18.0) / (bal["steady_coarse"]["T_occ_zone_C"] - 18.0),
                   delta_return_minus_zone_transient_K=T_ret_t - bal["transient"]["T_occ_zone_C"],
                   delta_return_minus_zone_steady_K=bal["steady_coarse"]["T_ret"] - bal["steady_coarse"]["T_occ_zone_C"])
out["storage"] = dict(rise_if_removed_by_vent_K=bal["transient"]["storage"] / Cvent,
                      Treturn_upper_bound_C=T_ret_t + bal["transient"]["storage"] / Cvent)
out["fresh_air_heating_W"] = dict(as_modelled_84_L_s_0C_to_18C=mdot * CP * 18.0)

q_cat2 = n_occ * 7 + 0.7 * A_floor                                       # EN 16798-1 category II, low-polluting building [L/s]
out["en16798"] = dict(cat2_L_s=q_cat2, design_over_cat2=Vdot * 1000 / q_cat2, cat2_ach=q_cat2 / 1000 * 3600 / V_gross,
                      health_floor_L_s=n_occ * 4.0, design_over_health_floor=Vdot * 1000 / (n_occ * 4.0))

# =====================================================================================================
# 3. Envelope: surface films, expected window and wall behaviour
# =====================================================================================================
Rsi, Rse_w, Rse_s = 0.13, 1 / 4.4, 1 / 1.5                              # standard inside film; the model's own outside coefficients
A_WIN = 4.5                                                              # glazing area [m2] (3.0 x 1.5)
A_SHELL = bal["steady_coarse"]["surface"]["shell_area_m2"]               # "room" patch area from the mesh (cabinet footprint excluded)
Ta = bal["transient"]["T_occ_zone_C"]
h_r = 4 * 0.9 * SIGMA * (293.15) ** 3                                     # linearised radiative coefficient, emissivity 0.9
U_win = 1 / (Rsi + Rse_w); U_shell = 1 / (Rsi + Rse_s)
Tsi_win = Ta - U_win * Rsi * (Ta - 0.0)
Tsi_shell = Ta - U_shell * Rsi * (Ta - 18.0)
sc = bal["steady_coarse"]
out["films"] = dict(
    Rsi=Rsi, h_inside_total=1 / Rsi, h_r=h_r, h_c_equivalent=1 / Rsi - h_r, radiative_share=h_r / (1 / Rsi),
    window=dict(area_m2=A_WIN, U_overall=U_win, Tsi_expected_C=Tsi_win, Q_expected_W=U_win * A_WIN * (Ta - 0.0),
                Tsi_cfd_C=sc["surface"]["window_T_C"], Q_cfd_steady_W=-sc["window"], Q_cfd_transient_W=-bal["transient"]["window"],
                h_effective_cfd=-sc["window"] / (A_WIN * (sc["T_occ_zone_C"] - sc["surface"]["window_T_C"]))),
    shell=dict(area_m2=A_SHELL, U_overall=U_shell, Tsi_expected_C=Tsi_shell, Q_expected_W=U_shell * A_SHELL * (Ta - 18.0),
               Tsi_cfd_C=sc["surface"]["shell_T_C"], Q_cfd_steady_W=-sc["shell"], Q_cfd_transient_W=-bal["transient"]["shell"],
               h_effective_cfd=-sc["shell"] / (A_SHELL * (sc["T_occ_zone_C"] - sc["surface"]["shell_T_C"]))),
)
# conductances (W/K): standard films vs. what the convection-only model delivers
UAw_std, UAs_std = A_WIN / (Rsi + Rse_w), A_SHELL / (Rsi + Rse_s)
UAw_cfd = -bal["transient"]["window"] / (Ta - 0.0); UAs_cfd = -bal["transient"]["shell"] / (Ta - 18.0)
out["conductance_W_per_K"] = dict(window_standard=UAw_std, shell_standard=UAs_std, total_standard=UAw_std + UAs_std,
                                  window_model=UAw_cfd, shell_model=UAs_cfd, total_model=UAw_cfd + UAs_cfd, ratio_standard_over_model=(UAw_std + UAs_std) / (UAw_cfd + UAs_cfd))

# =====================================================================================================
# 4. Buoyancy and jet numbers
# =====================================================================================================
u0 = float(np.hypot(0.28, 0.28)); hs = 0.1; nu = 1.8e-5 / (P_REF / (R_AIR * 291.15))
dT_jet = T_ret_t - 18.0
out["supply_jet"] = dict(speed_m_s=u0, normal_speed_m_s=0.28, Re=u0 * hs / nu, Archimedes=G / 294.0 * dT_jet * hs / u0 ** 2, dT_K=dT_jet,
                         Tu_inlet_pct=100 * np.sqrt(2 / 3 * 6e-4) / u0)

# =====================================================================================================
# 5. ISO 7730 PMV / PPD (Fanger) - own implementation, checked against the standard's worked values
# =====================================================================================================
def pmv(ta, tr, vel, rh, met, clo, wme=0.0):
    pa = rh * 10 * np.exp(16.6536 - 4030.183 / (ta + 235)); icl = 0.155 * clo; m = met * 58.15; w = wme * 58.15; mw = m - w
    fcl = 1 + 1.29 * icl if icl <= 0.078 else 1.05 + 0.645 * icl
    hcf = 12.1 * np.sqrt(vel); taa = ta + 273; tra = tr + 273; tcla = taa + (35.5 - ta) / (3.5 * icl + 0.1)
    p1 = icl * fcl; p2 = p1 * 3.96; p3 = p1 * 100; p4 = p1 * taa; p5 = 308.7 - 0.028 * mw + p2 * (tra / 100) ** 4
    xn = tcla / 100; xf = tcla / 50
    for _ in range(300):
        xf = (xf + xn) / 2; hcn = 2.38 * abs(100 * xf - taa) ** 0.25; hc = max(hcf, hcn)
        xn_new = (p5 + p4 * hc - p2 * xf ** 4) / (100 + p3 * hc)
        if abs(xn_new - xf) < 0.00015: xn = xn_new; break
        xn = xn_new
    tcl = 100 * xn - 273
    hl1 = 3.05e-3 * (5733 - 6.99 * mw - pa); hl2 = 0.42 * (mw - 58.15) if mw > 58.15 else 0.0
    hl3 = 1.7e-5 * m * (5867 - pa); hl4 = 0.0014 * m * (34 - ta); hl5 = 3.96 * fcl * (xn ** 4 - (tra / 100) ** 4); hl6 = fcl * hc * (tcl - ta)
    ts = 0.303 * np.exp(-0.036 * m) + 0.028
    return ts * (mw - hl1 - hl2 - hl3 - hl4 - hl5 - hl6)


ppd = lambda p: 100 - 95 * np.exp(-0.03353 * p ** 4 - 0.2179 * p ** 2)
base = dict(vel=0.08, rh=40, met=1.2, clo=1.0)
Tr_cf = 20.99                                                             # radiant temperature used by the OpenFOAM comfort function (zone mean)
P0 = float(pmv(Ta, Tr_cf, **base))
pm = dict(selftest=[round(float(pmv(*a)), 2) for a in ((22, 22, .1, 60, 1.2, .5), (27, 27, .1, 60, 1.2, .5), (27, 27, .3, 60, 1.2, .5))],
          as_simulated_mean_inputs=P0, ppd_as_simulated=float(ppd(P0)),
          per_K_uniform=float(pmv(Ta + 1, Tr_cf + 1, **base) - P0), per_K_Ta_only=float(pmv(Ta + 1, Tr_cf, **base) - P0), per_K_Tr_only=float(pmv(Ta, Tr_cf + 1, **base) - P0))
lo, hi = 18.0, 26.0
for _ in range(60):
    mid = (lo + hi) / 2
    if pmv(mid, mid, **base) < 0: lo = mid
    else: hi = mid
pm["neutral_T_C_uniform"] = mid
pm["clo"] = {str(c): float(pmv(Ta, Tr_cf, vel=0.08, rh=40, met=1.2, clo=c)) for c in (0.5, 0.7, 0.85, 1.0, 1.15, 1.2)}
pm["met"] = {str(m): float(pmv(Ta, Tr_cf, vel=0.08, rh=40, met=m, clo=1.0)) for m in (1.0, 1.1, 1.2, 1.3, 1.4)}
pm["speed"] = {str(v): float(pmv(Ta, Tr_cf, vel=v, rh=40, met=1.2, clo=1.0)) for v in (0.05, 0.08, 0.13, 0.2)}
pm["rh"] = {str(r): float(pmv(Ta, Tr_cf, vel=0.08, rh=r, met=1.2, clo=1.0)) for r in (30, 40, 60)}
out["pmv"] = pm

# =====================================================================================================
# 6. Radiant asymmetry and mean-radiant-temperature shift caused by the window
# =====================================================================================================
def view_factors(p, nx=300, nz=150):
    xs = np.linspace(1.5, 4.5, nx, endpoint=False) + 1.5 / nx; zs = np.linspace(0.9, 2.4, nz, endpoint=False) + 0.75 / nz
    X, Z = np.meshgrid(xs, zs); dA = (3.0 / nx) * (1.5 / nz)
    d = 4.0 - p[1]; r2 = (X - p[0]) ** 2 + d ** 2 + (Z - p[2]) ** 2; r = np.sqrt(r2)
    F_plane = (1 / np.pi) * np.sum(d * d / r2 ** 2) * dA                   # element facing the window (plane radiant temperature)
    F_sphere = (1 / (4 * np.pi)) * np.sum(d / r ** 3) * dA                 # small sphere (mean radiant temperature)
    return F_plane, F_sphere


rows = {}
for name, (px, py) in {"seat1": (1.7, 1.0), "seat2": (4.2, 1.0), "seat3": (1.7, 2.6), "seat4": (4.2, 2.6)}.items():
    Fp, Fs = view_factors((px, py + 0.2, 1.1)); r = dict(F_plane=Fp, F_sphere=Fs)
    for lab, Tw in (("cfd_surface", sc["surface"]["window_T_C"]), ("standard_films", Tsi_win)):
        Tother = 19.5
        Tpr_w = (Fp * (Tw + 273.15) ** 4 + (1 - Fp) * (Tother + 273.15) ** 4) ** 0.25 - 273.15
        dtpr = Tpr_w - Tother
        pd = 100 / (1 + np.exp(6.61 - 0.345 * abs(dtpr)))
        dmrt = ((Fs * (Tw + 273.15) ** 4 + (1 - Fs) * (Tother + 273.15) ** 4) ** 0.25 - 273.15) - Tother
        r[lab] = dict(window_T_C=Tw, delta_tpr_K=dtpr, PD_cool_wall_pct=pd, delta_MRT_K=dmrt, dPMV=float(pmv(Ta, Tr_cf + dmrt, **base) - P0))
    rows[name] = r
out["window_radiation"] = rows

# =====================================================================================================
# 7. Lumped steady balance of the whole room with standard films (single air node, no thermal mass)
# =====================================================================================================
delta = out["room"]["delta_return_minus_zone_transient_K"]               # return air is warmer than the occupied-zone mean


def lumped(Tn=18.0, Rsi_=Rsi, mdot_=mdot, Ts_=18.0, Qg=700.0, Tout=0.0, delta_=delta, UAw=None, UAs=None):
    UAw = A_WIN / (Rsi_ + Rse_w) if UAw is None else UAw
    UAs = A_SHELL / (Rsi_ + Rse_s) if UAs is None else UAs
    C = mdot_ * CP
    T = (Qg + C * (Ts_ - delta_) + UAw * Tout + UAs * Tn) / (C + UAw + UAs)
    return dict(T_room=T, T_return=T + delta_, Q_window=UAw * (T - Tout), Q_shell=UAs * (T - Tn), Q_vent=C * (T + delta_ - Ts_), UA_total=UAw + UAs,
                PMV_uniform=float(pmv(T, T, **base)), PPD_uniform=float(ppd(pmv(T, T, **base))))


lum = dict(standard=lumped(), model_equivalent=lumped(UAw=UAw_cfd, UAs=UAs_cfd))
lum["neighbours_16C"] = lumped(Tn=16.0); lum["neighbours_20C"] = lumped(Tn=20.0)
lum["Rsi_0p10"] = lumped(Rsi_=0.10); lum["Rsi_0p17"] = lumped(Rsi_=0.17)
lum["delta_0p3"] = lumped(delta_=0.3); lum["delta_1p1"] = lumped(delta_=1.1)
lum["gains_650"] = lumped(Qg=650.0); lum["gains_750"] = lumped(Qg=750.0)
lum["fabric_loss_at_21C_W"] = UAw_std * 21.0 + UAs_std * 3.0
lum["fabric_loss_model_W"] = -bal["transient"]["window"] - bal["transient"]["shell"]
lum["fabric_loss_ratio_standard_over_model_at_model_T"] = (UAw_std * Ta + UAs_std * (Ta - 18.0)) / lum["fabric_loss_model_W"]
lum["gains_over_fabric_loss_at_21C"] = 700.0 / lum["fabric_loss_at_21C_W"]
lum["time_constant_air_only_min_standard"] = m_air * CP / (Cvent + UAw_std + UAs_std) / 60
lum["time_constant_air_only_min_model"] = m_air * CP / (Cvent + UAw_cfd + UAs_cfd) / 60
out["lumped"] = lum

# =====================================================================================================
# 8. Ventilation options at a 21 C occupied-zone target (outdoor 0 C, 100 % outdoor air, no heat recovery)
# =====================================================================================================
Tt = 21.0
Qreq = 700.0 - (UAw_std * Tt + UAs_std * (Tt - 18.0))                    # heat that the ventilation must still carry away
opts = dict(target_T_C=Tt, fabric_loss_W=UAw_std * Tt + UAs_std * (Tt - 18.0), required_vent_removal_W=Qreq)
for name, Ls in (("design_84", 84.0), ("EN16798_cat2_44.8", 44.8), ("health_floor_16", 16.0)):
    C = Ls / 1000 * 1.2 * CP; Tsup = Tt + delta - Qreq / C
    # balance point: outdoor temperature below which heating is needed with supply at the outdoor temperature
    Tout_bal = (700.0 - UAs_std * (Tt - 18.0) - UAw_std * Tt - C * (Tt + delta)) / (-(UAw_std + C))
    opts[name] = dict(flow_L_s=Ls, ach=Ls / 1000 * 3600 / V_gross, supply_T_C=Tsup, fresh_air_heating_W=C * (Tsup - 0.0), conductance_W_K=C, balance_point_outdoor_C=Tout_bal)
opts["as_modelled_84_at_18C"] = dict(room_T_C=lum["standard"]["T_room"], fresh_air_heating_W=mdot * CP * 18.0)
for eff in (0.5, 0.7):
    opts[f"heat_recovery_{int(eff * 100)}pct_design_84"] = dict(heating_W=opts["design_84"]["fresh_air_heating_W"] * (1 - eff))
out["vent_options"] = opts
out["draught_pd_vertical"] = {str(dt): float(100 / (1 + np.exp(5.76 - 0.856 * dt))) for dt in (0.5, 0.9, 2.0, 3.0, 4.0)}

# =====================================================================================================
# 9. Window downdraught: simulated floor-level speed against a published correlation (Heiselberg 1993)
# =====================================================================================================
AN = f"{ROOT}/office_3d_analysis/postProcessing/lines"
import os
tdirs = sorted([d for d in os.listdir(AN) if 120 <= float(d) <= 135], key=float)
LL = np.array([np.loadtxt(f"{AN}/{d}/win_h015_T_U.xy") for d in tdirs])          # line at z = 0.15 m from y = 3.0 m (s = 0) to y = 3.99 m (s = 0.99)
dist = 4.0 - (3.0 + LL[0, :, 0])                                                 # distance from the glass plane [m]
spd = np.linalg.norm(LL[:, :, 2:5], axis=2).mean(0); Tl = LL[:, :, 1].mean(0) - 273.15
i = int(np.argmax(spd)); near = dist <= 0.4
dd = dict(floor_peak_speed=float(spd[i]), at_distance_m=float(dist[i]), T_min_within_0p4m_C=float(Tl[near].min()), T_ref_C=Ta,
          T_deficit_K=float(Ta - Tl[near].min()))
for lab, Ts_ in (("cfd_surface", sc["surface"]["window_T_C"]), ("standard_films", Tsi_win)):
    for h_ in (1.5, 2.4):
        dd[f"u_max_k0p055_{lab}_h{h_}"] = 0.055 * np.sqrt(h_ * (Ta - Ts_))
    dd[f"dT_{lab}"] = Ta - Ts_
    dd[f"T_deficit_correlation_{lab}_K"] = 0.33 * (Ta - Ts_)
out["downdraught_check"] = dd

json.dump(out, open("building_physics.json", "w"), indent=1, default=float)


def show(o, ind=0):
    for k, v in o.items():
        if isinstance(v, dict): print(" " * ind + k + ":"); show(v, ind + 2)
        elif isinstance(v, (int, float, np.floating)): print(" " * ind + f"{k}: {v:.5g}")
        else: print(" " * ind + f"{k}: {v}")


show(out)
