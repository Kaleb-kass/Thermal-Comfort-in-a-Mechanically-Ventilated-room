# -*- coding: utf-8 -*-
from rep_lib import *
from data import *

M = gc["meshes"]; G = gc["gci"]
mH, m2H = nm["x_H"], nm["x_2H"]
rg = nm["regions"]; rx = nm["rmse_excluding_floor"]
hT, hB = nm["horiz_top"], nm["horiz_bottom"]
nr = ex["nielsen_runs"]
stat = gc["fine_stationarity"]["max_abs_change_U_over_u0"]
s1, s2 = ex["transient_stage1"], ex["transient_stage2"]
MESHES = ("coarse", "medium", "fine")


def span(vals, dec=2, pct=False, signed=False):
    lo, hi = min(vals), max(vals); f = (lambda v: sg(v, dec)) if signed else (lambda v: n(v, dec))
    return f"{f(lo)} to {f(hi)}" if (lo < 0 or signed or pct) else f"{f(lo)}–{f(hi)}"


rng = lambda d, k, dec=2: span([d[m][k] for m in MESHES], dec)
rel = lambda d, ref, k: span([100 * (d[m][k] / ref[k] - 1) for m in MESHES], 0, pct=True)

H(1, "vv", "Verification and validation")

# ------------------------------------------------------------------------------------------------ 4.1
H(2, "vv_approach", "Purpose and approach")
P("""Verification asks whether the equations are solved correctly: whether the numerical solution converges, how strongly it depends on the mesh, and whether it conserves mass and energy.
Validation asks whether the equations and models are the right ones for the purpose, which is answered by comparison with measurements. No measurements exist for the office of this report.
The evidence therefore has two parts. First, the solver, the turbulence model and the wall treatment were tested on a published benchmark in which the airflow in a ventilated room was measured with laser-Doppler anemometry ([[sec:vv_bench]] to [[sec:vv_interp]]).
Second, the office model itself was checked for conservation, convergence and wall resolution ([[sec:vv_office]]). The benchmark is two-dimensional and isothermal. It tests the representation of a wall jet and of the recirculating room flow, but not buoyancy or heat transfer,
which are important in the office and for which the energy balance and the building-physics comparison of [[sec:disc]] provide the checks.""")

# ------------------------------------------------------------------------------------------------ 4.2
H(2, "vv_bench", "The benchmark case")
P("""The test case is the two-dimensional ventilated room specified by Nielsen [@nielsen1990] for the International Energy Agency (IEA Annex 20) on the basis of the measurements of Nielsen, Restivo and Whitelaw [@nielsen1978].
A jet of air enters through a slot below the ceiling at the top of one end wall and travels along the ceiling; the air leaves through a slot at the bottom of the opposite wall. The flow is isothermal, the Reynolds number based on the slot height is 5000, and the flow
is two-dimensional in the central plane of the room. Mean and root-mean-square velocities were measured with laser-Doppler anemometry (LDA) along two vertical profiles, at distances of one room height (<i>x</i> = <i>H</i>) and two room heights (<i>x</i> = 2<i>H</i>) from the inlet wall,
and along two horizontal lines 0.084 m (half the slot height) below the ceiling and above the floor ([[tab:bench]]). The case is a standard test for CFD models of room air movement. The simulation of the benchmark used the same solver family, turbulence model
and discretisation as the office (an incompressible steady solver instead of the buoyant solver, because there is no heat), on three meshes in which the cell size is halved in both directions from one mesh to the next.""")
TAB("bench", "Specification and numerical set-up of the benchmark case.",
    ["Item", "Value"],
    [["Room", "Height <i>H</i> = 3.0 m, length <i>L</i> = 9.0 m (3<i>H</i>); two-dimensional (computational domain 0.1 m thick with empty front and back faces)"],
     ["Inlet and outlet", "Inlet slot height <i>h</i> = 0.168 m at the top of the left end wall; outlet slot height 0.48 m at the bottom of the right end wall"],
     ["Flow", "Inlet velocity <i>u</i><sub>0</sub> = 0.455 m/s; kinematic viscosity 15.3×10<sup>−6</sup> m<sup>2</sup>/s; Reynolds number <i>u</i><sub>0</sub><i>h</i>/ν = 5000; isothermal"],
     ["Inlet turbulence", "<i>k</i><sub>0</sub> = 1.5 (0.04 <i>u</i><sub>0</sub>)<sup>2</sup> (4 % intensity); length scale <i>h</i>/10; ω derived from <i>k</i> and the length scale"],
     ["Measurements", "Laser-Doppler anemometry; mean and rms velocity at <i>x</i> = <i>H</i> and <i>x</i> = 2<i>H</i> (25 stations each) and along the lines 0.084 m below the ceiling and above the floor (28 stations each)"],
     ["Meshes", "Coarse 4,400 cells (100 × 44), medium 17,600 cells (200 × 88), fine 70,400 cells (400 × 176); the 0.168 m jet layer is graded towards the ceiling"],
     ["Model", "k–ω SST, wall functions (Spalding), second-order linear-upwind for velocity, first-order upwind for <i>k</i> and ω, SIMPLEC pressure–velocity coupling, under-relaxation 0.9; residual targets 10<sup>−5</sup> for pressure and 10<sup>−6</sup> for velocity, <i>k</i> and ω"],
     ["Convergence", f"Coarse and medium meshes met all targets after {thou(nr['coarse']['iterations'])} and {thou(nr['medium']['iterations'])} iterations; the fine mesh was stopped after {thou(nr['fine']['iterations'])} iterations with all residuals below 1.2×10<sup>−6</sup>, when the profiles had stopped changing (change between iterations 6500 and 7000: at most {n(100 * stat['x_H_k_U.xy'], 2)} % of <i>u</i><sub>0</sub> at <i>x</i> = <i>H</i> and {n(100 * stat['x_2H_k_U.xy'], 2)} % at <i>x</i> = 2<i>H</i>)"]],
    "ll", [1.15, 4.7], size=8.4)

# ------------------------------------------------------------------------------------------------ 4.3
H(2, "vv_bench_res", "Vertical profiles on three meshes")
P(f"""[[fig:nielsen]] compares the simulated and measured mean velocity profiles. The error measures are the root-mean-square error (RMSE) between model and measurement at the measuring stations, the mean error (model minus measurement) and the correlation coefficient,
all with velocities divided by the inlet velocity <i>u</i><sub>0</sub> ([[tab:bench_err]]).""")
FIG("nielsen", "f03_nielsen_meshes.png", "Mean velocity (top) and root-mean-square velocity (bottom) at <i>x</i> = <i>H</i> and <i>x</i> = 2<i>H</i> from the inlet wall for three meshes, compared with laser-Doppler measurements [@nielsen1990]. The vertical axis is the distance below the ceiling divided by the room height. The model value of the rms velocity is estimated from the modelled turbulent kinetic energy as √<i>k</i>/1.1, because the steady calculation contains no resolved fluctuations.", 0.82)
TAB("bench_err", "Error of the simulated mean velocity with respect to the laser-Doppler measurements (velocities divided by the inlet velocity).",
    ["Measure", "Coarse (4,400 cells)", "Medium (17,600 cells)", "Fine (70,400 cells)"],
    [{"span": "Profile at <i>x</i> = <i>H</i>"},
     ["Root-mean-square error"] + [n(M[m]["vert1"]["rmse_U"], 3) for m in ("coarse", "medium", "fine")],
     ["Mean error (model − measurement)"] + [sg(M[m]["vert1"]["bias_U"], 3) for m in ("coarse", "medium", "fine")],
     ["Correlation coefficient"] + [n(M[m]["vert1"]["corr"], 3) for m in ("coarse", "medium", "fine")],
     ["RMSE without the 3 stations nearest the floor"] + [n(rx["x_H"][m]["rmse"], 3) for m in ("coarse", "medium", "fine")],
     {"span": "Profile at <i>x</i> = 2<i>H</i>"},
     ["Root-mean-square error"] + [n(M[m]["vert2"]["rmse_U"], 3) for m in ("coarse", "medium", "fine")],
     ["Mean error (model − measurement)"] + [sg(M[m]["vert2"]["bias_U"], 3) for m in ("coarse", "medium", "fine")],
     ["Correlation coefficient"] + [n(M[m]["vert2"]["corr"], 3) for m in ("coarse", "medium", "fine")],
     ["RMSE without the 2 stations nearest the floor"] + [n(rx["x_2H"][m]["rmse"], 3) for m in ("coarse", "medium", "fine")]],
    "lrrr", [2.9, 1.25, 1.25, 1.25])
lowH = {m: rg["x_H"][m]["lower_0p7_1"] for m in MESHES}
P(f"""At <i>x</i> = 2<i>H</i> the simulation reproduces the measured profile well on all meshes (RMSE {rng(dict((m, M[m]['vert2']) for m in M), 'rmse_U', 2)} <i>u</i><sub>0</sub>, correlation above 0.97).
At <i>x</i> = <i>H</i> the error is larger (RMSE {rng(dict((m, M[m]['vert1']) for m in M), 'rmse_U', 2)} <i>u</i><sub>0</sub>) and, importantly, it is the same on the coarse, medium and fine mesh.
The size of the error does not depend on the mesh, which points to the physical model, not the numerics, as its source.""")
P(f"""The shape of the jet explains the error ([[tab:jet]]). At <i>x</i> = <i>H</i> the simulated jet is thinner and faster than the measured one: the peak velocity is {rng(mH, 'peak', 2)} <i>u</i><sub>0</sub> against {n(mH['measured']['peak'], 2)} measured
({rel(mH, mH['measured'], 'peak')} % higher), the peak lies closer to the ceiling ({rng(mH, 'y_peak', 3)} <i>H</i> against {n(mH['measured']['y_peak'], 3)} <i>H</i>),
and the depth at which the velocity has fallen to half its peak is {rng(mH, 'half_peak_depth', 3)} <i>H</i> against {n(mH['measured']['half_peak_depth'], 3)} <i>H</i>, about 30 % less. Further down, the simulated recirculating flow is displaced:
its strongest reverse flow ({rng(mH, 'return_min', 2)} <i>u</i><sub>0</sub>) occurs at mid-height ({rng(mH, 'y_return_min', 2)} <i>H</i>), whereas the measurements show a nearly uniform reverse flow of about −0.1 <i>u</i><sub>0</sub> over the lower 40 % of the height.
In the lower part of the room (below 0.7 <i>H</i> from the ceiling) the model gives a weak forward flow (mean {span([rg['x_H'][m]['lower_model_mean'] for m in MESHES], 2, signed=True)} <i>u</i><sub>0</sub>)
where the measured mean is {n(rg['x_H']['lower_measured_mean'], 2)} <i>u</i><sub>0</sub>. This region carries the largest part of the error at <i>x</i> = <i>H</i> (RMSE {span([lowH[m]['rmse'] for m in MESHES], 2)} <i>u</i><sub>0</sub>),
and the error there is almost entirely a systematic offset (mean error {span([lowH[m]['mean_error'] for m in MESHES], 2, signed=True)} <i>u</i><sub>0</sub>).
At <i>x</i> = 2<i>H</i> the jet thickness (depth to half peak {rng(m2H, 'half_peak_depth', 2)} <i>H</i> against {n(m2H['measured']['half_peak_depth'], 2)} <i>H</i>) and the position of the maximum return flow are close to the measurements,
the peak velocity is {rel(m2H, m2H['measured'], 'peak')} % too high ({rng(m2H, 'peak', 2)} against {n(m2H['measured']['peak'], 2)} <i>u</i><sub>0</sub>) and the maximum return velocity is {rel(m2H, m2H['measured'], 'return_min')} % too strong.""")
TAB("jet", "Characteristics of the jet and of the return flow in the benchmark at two distances from the inlet.",
    ["Characteristic", "Measured", "Coarse", "Medium", "Fine"],
    [{"span": "Profile at <i>x</i> = <i>H</i>"},
     ["Peak velocity (<i>u</i><sub>0</sub>)"] + [n(mH[k]["peak"], 2) for k in ("measured", "coarse", "medium", "fine")],
     ["Distance of the peak below the ceiling (<i>H</i>)"] + [n(mH[k]["y_peak"], 3) for k in ("measured", "coarse", "medium", "fine")],
     ["Depth to half the peak velocity (<i>H</i>)"] + [n(mH[k]["half_peak_depth"], 3) for k in ("measured", "coarse", "medium", "fine")],
     ["Depth where the velocity changes sign (<i>H</i>)"] + [n(mH[k]["zero_crossing"], 3) for k in ("measured", "coarse", "medium", "fine")],
     ["Strongest reverse flow (<i>u</i><sub>0</sub>)"] + [n(mH[k]["return_min"], 2) for k in ("measured", "coarse", "medium", "fine")],
     ["Depth of the strongest reverse flow (<i>H</i>)"] + [n(mH[k]["y_return_min"], 2) for k in ("measured", "coarse", "medium", "fine")],
     {"span": "Profile at <i>x</i> = 2<i>H</i>"},
     ["Peak velocity (<i>u</i><sub>0</sub>)"] + [n(m2H[k]["peak"], 2) for k in ("measured", "coarse", "medium", "fine")],
     ["Distance of the peak below the ceiling (<i>H</i>)"] + [n(m2H[k]["y_peak"], 3) for k in ("measured", "coarse", "medium", "fine")],
     ["Depth to half the peak velocity (<i>H</i>)"] + [n(m2H[k]["half_peak_depth"], 3) for k in ("measured", "coarse", "medium", "fine")],
     ["Depth where the velocity changes sign (<i>H</i>)"] + [n(m2H[k]["zero_crossing"], 3) for k in ("measured", "coarse", "medium", "fine")],
     ["Strongest reverse flow (<i>u</i><sub>0</sub>)"] + [n(m2H[k]["return_min"], 2) for k in ("measured", "coarse", "medium", "fine")],
     ["Depth of the strongest reverse flow (<i>H</i>)"] + [n(m2H[k]["y_return_min"], 2) for k in ("measured", "coarse", "medium", "fine")]],
    "lrrrr", [2.9, 0.9, 0.9, 0.9, 0.9], note="Depths are distances below the ceiling divided by the room height <i>H</i>; velocities are divided by the inlet velocity <i>u</i><sub>0</sub>. The measured values are interpolated between the measuring stations.")

# ------------------------------------------------------------------------------------------------ 4.4
H(2, "vv_bench_mesh", "Mesh sensitivity of the benchmark")
P(f"""The differences between the solutions on successive meshes (L2 norm of the velocity difference, in units of <i>u</i><sub>0</sub>) are {n(G['vert1']['L2_diff_coarse_medium'], 3)} (coarse to medium) and {n(G['vert1']['L2_diff_medium_fine'], 3)} (medium to fine) at <i>x</i> = <i>H</i>,
and {n(G['vert2']['L2_diff_coarse_medium'], 3)} and {n(G['vert2']['L2_diff_medium_fine'], 3)} at <i>x</i> = 2<i>H</i> ([[tab:bench_mesh]]). These differences do not shrink as the mesh is refined. The apparent order of convergence, which should be close to the order of the numerical scheme (between 1 and 2)
if the solutions approach a mesh-independent limit, is {n(G['vert1']['apparent_order_p'], 2)} at <i>x</i> = <i>H</i> and {n(G['vert2']['apparent_order_p'], 2)} at <i>x</i> = 2<i>H</i>, and only {pc(G['vert1']['frac_stations_monotone'])} % and {pc(G['vert2']['frac_stations_monotone'])} % of the stations converge monotonically.
The grid convergence index of Celik et al. [@celik] is based on Richardson extrapolation and presupposes monotone convergence at a known order. With the present results it would give an uncertainty of {n(G['vert1']['GCI_fine_abs_U_over_u0'], 2)} <i>u</i><sub>0</sub> ({pc(G['vert1']['GCI_fine_rel'])} % of the solution) at <i>x</i> = <i>H</i>
and cannot be computed at <i>x</i> = 2<i>H</i>, so it has no meaning here and no formal discretisation uncertainty is claimed. The sensitivity to the mesh is instead described by the differences between the solutions, {n(min(G['vert1']['L2_diff_medium_fine'], G['vert1']['L2_diff_coarse_medium'], G['vert2']['L2_diff_coarse_medium']), 2)} to {n(G['vert2']['L2_diff_medium_fine'], 2)} <i>u</i><sub>0</sub>.
The fine mesh differs most from the others at <i>x</i> = 2<i>H</i> in the lowest 5 % of the height, where the wall treatment determines the solution: if the two stations nearest the floor are excluded, the RMSE at <i>x</i> = 2<i>H</i> is {n(rx['x_2H']['coarse']['rmse'], 3)}, {n(rx['x_2H']['medium']['rmse'], 3)} and {n(rx['x_2H']['fine']['rmse'], 3)} on the three meshes.""")
TAB("bench_mesh", "Differences between the benchmark solutions on successive meshes.",
    ["Quantity", "<i>x</i> = <i>H</i>", "<i>x</i> = 2<i>H</i>"],
    [["L2 difference, coarse to medium (<i>u</i><sub>0</sub>)", n(G["vert1"]["L2_diff_coarse_medium"], 3), n(G["vert2"]["L2_diff_coarse_medium"], 3)],
     ["L2 difference, medium to fine (<i>u</i><sub>0</sub>)", n(G["vert1"]["L2_diff_medium_fine"], 3), n(G["vert2"]["L2_diff_medium_fine"], 3)],
     ["Apparent order of convergence", n(G["vert1"]["apparent_order_p"], 2), n(G["vert2"]["apparent_order_p"], 2)],
     ["Stations with monotone convergence", pc(G["vert1"]["frac_stations_monotone"]) + " %", pc(G["vert2"]["frac_stations_monotone"]) + " %"],
     ["RMSE with respect to the measurements, original inlet values", n(gc["inputs_effect"]["vert1"]["rmse_original"], 3), n(gc["inputs_effect"]["vert2"]["rmse_original"], 3)],
     ["RMSE with respect to the measurements, specified inlet values", n(gc["inputs_effect"]["vert1"]["rmse_spec"], 3), n(gc["inputs_effect"]["vert2"]["rmse_spec"], 3)]],
    "lrr", [3.8, 1.2, 1.2], note="The last two rows compare two runs on the medium mesh, one with the inlet turbulence quantities that were first estimated and one with those of the specification.")
P(f"""The inlet turbulence has little influence: with the inlet values of the specification instead of the first estimate the RMSE on the medium mesh changes from {n(gc['inputs_effect']['vert1']['rmse_original'], 3)} to {n(gc['inputs_effect']['vert1']['rmse_spec'], 3)} at <i>x</i> = <i>H</i>
and from {n(gc['inputs_effect']['vert2']['rmse_original'], 3)} to {n(gc['inputs_effect']['vert2']['rmse_spec'], 3)} at <i>x</i> = 2<i>H</i>.""")

# ------------------------------------------------------------------------------------------------ 4.5
H(2, "vv_bench_lines", "Flow along the ceiling and the floor")
P(f"""[[fig:nielsen_h]] shows the velocity along the two horizontal lines (medium mesh). Along the ceiling the simulation follows the measured decay of the wall jet over the first 2.3 room heights, from 1.0 <i>u</i><sub>0</sub> near the inlet to about 0.65 <i>u</i><sub>0</sub> at <i>x</i> = 2<i>H</i>.
Near the end wall the simulated jet turns away from the ceiling earlier than the measured one: the velocity falls below 0.3 <i>u</i><sub>0</sub> at <i>x</i> = {n(nm['top_line_drop']['model'], 2)} <i>H</i> in the simulation and at {n(nm['top_line_drop']['measured'], 2)} <i>H</i> in the measurement, a shift of {n(nm['top_line_drop']['measured'] - nm['top_line_drop']['model'], 2)} <i>H</i>.
Since the velocity changes steeply there, this shift is responsible for a maximum error of {n(hT['max_abs_err_U'], 2)} <i>u</i><sub>0</sub> at <i>x</i> = {n(hT['x_at_max_err'], 2)} <i>H</i>, although the overall RMSE along the line is {n(hT['rmse_U'], 2)} <i>u</i><sub>0</sub> and the correlation {n(hT['corr'], 2)}.
Along the floor the simulation gives a weak forward flow in the first 1.8 <i>H</i> (mean {sg(nm['bottom_line']['model_mean_x0_to_1p8'], 2)} <i>u</i><sub>0</sub>, maximum {sg(nm['bottom_line']['model_max_x0_to_1p8'], 2)} <i>u</i><sub>0</sub>), where the measurements show a gradual change from slightly forward to reverse flow (mean {sg(nm['bottom_line']['measured_mean_x0_to_1p8'], 2)} <i>u</i><sub>0</sub>),
and a stronger reverse flow further downstream ({n(nm['bottom_line']['model_min'], 2)} <i>u</i><sub>0</sub> at <i>x</i> = {n(nm['bottom_line']['x_model_min'], 1)} <i>H</i> against {n(nm['bottom_line']['measured_min'], 2)} <i>u</i><sub>0</sub> at {n(nm['bottom_line']['x_measured_min'], 1)} <i>H</i>); the RMSE is {n(hB['rmse_U'], 2)} <i>u</i><sub>0</sub> and the correlation {n(hB['corr'], 2)}.""")
FIG("nielsen_h", "f_nielsen_horizontal.png", "Mean velocity (top) and rms velocity (bottom) along a line 0.084 m below the ceiling (left) and 0.084 m above the floor (right) in the benchmark, medium mesh, compared with laser-Doppler measurements. The horizontal axis is the distance from the inlet wall divided by the room height. The model rms is estimated from the modelled turbulent kinetic energy as √<i>k</i>/1.1.", 0.92)
P(f"""The fluctuations are underestimated by a large factor. The model-derived rms velocity, averaged along the line, is {n(hT['rms_model_mean'], 3)} <i>u</i><sub>0</sub> near the ceiling and {n(hB['rms_model_mean'], 3)} <i>u</i><sub>0</sub> near the floor, which is {pc(hT['rms_ratio'])} % and {pc(hB['rms_ratio'])} % of the measured
{n(hT['rms_measured_mean'], 3)} and {n(hB['rms_measured_mean'], 3)} <i>u</i><sub>0</sub>. A steady calculation represents only the turbulence that the turbulence model carries; the measured fluctuations also contain slow movements of the whole jet and of the recirculation,
which a steady model cannot produce. This explanation is a hypothesis; it was not tested, because no transient calculation of the benchmark was made. The conversion from <i>k</i> to a velocity fluctuation is approximate
(by about ±20 %), which is small against the observed factor of 2.5. The consequence for the office is that the turbulence intensity needed for the draught rating cannot be obtained reliably from the turbulence model and that the standard value is used instead ([[sec:m_post]]).""")

# ------------------------------------------------------------------------------------------------ 4.6
H(2, "vv_interp", "What the benchmark shows")
UL([f"<b>The jet and the room flow are reproduced with a root-mean-square error of {n(min(M[m]['vert2']['rmse_U'] for m in MESHES), 2)} to {n(max(M[m]['vert2']['rmse_U'] for m in MESHES), 2)} <i>u</i><sub>0</sub> at <i>x</i> = 2<i>H</i> and {n(min(M[m]['vert1']['rmse_U'] for m in MESHES), 2)} to {n(max(M[m]['vert1']['rmse_U'] for m in MESHES), 2)} <i>u</i><sub>0</sub> at <i>x</i> = <i>H</i>.</b> Close to the inlet the simulated jet is too thin and too fast.",
    "<b>This error is a model-form error.</b> It does not change when the number of cells is increased by a factor of 16, and it does not change with the inlet turbulence. Reducing it would require a different turbulence model or a different treatment of the inlet, which was outside the scope of this study.",
    "<b>The numerical sensitivity is smaller than the model error but not negligible.</b> Successive meshes differ by 0.03 to 0.09 <i>u</i><sub>0</sub> without a monotone trend, so no formal grid uncertainty can be stated.",
    "<b>The turbulence quantities are not reliable.</b> The modelled fluctuation level is only about 40 % of the measured one.",
    "<b>The benchmark does not test buoyancy or heat transfer.</b> The office results for temperature, stratification and surface heat flux are judged by the energy balance and by building-physics reference values in [[sec:disc]]."])
P(f"""For the office, the consequence is that velocities of the supply jet and of the room flow in general are expected to carry an uncertainty of about 0.1 <i>u</i><sub>0</sub> where <i>u</i><sub>0</sub> is the speed of the jet, that is about 0.04 m/s at the supply speed of 0.4 m/s. This is of the same order as the mean speeds in the occupied zone (0.05 to 0.15 m/s), so velocity differences between neighbouring locations in the occupied zone, or between seats, of a few hundredths of a metre per second should not be interpreted.
The 0.04 m/s is an estimate by analogy, because the geometry, the Reynolds number ({thou(round(sj['Re'], -2))} against 5000), the inlet turbulence and the buoyancy of the office differ from those of the benchmark.""")

# ------------------------------------------------------------------------------------------------ 4.7
H(2, "vv_office", "Conservation, convergence and wall resolution in the office model")
P(f"""<b>Mass.</b> In a steady state the mass flow out must equal the mass flow in. The two steady calculations satisfy this within {n(sc['mass_imbalance_pct'], 2)} % (coarse mesh) and {n(sf['mass_imbalance_pct'], 2)} % (fine mesh).
In the transient calculation the outflow exceeds the inflow by {n(tr['mass_imbalance_pct'], 2)} %. This is not an error: it is the thermal expansion of the warming air described by Eq. [[eq:expansion]], which predicts a surplus of {sci(tr['expansion_outflow_predicted_kg_s'], 2)} kg/s,
in agreement with the {sci(tr['outflow_excess_observed_kg_s'], 2)} kg/s found in the simulation.""")
P(f"""<b>Energy.</b> The heat balance is analysed in [[sec:res_balance]]. In summary, it closes to {n(tr['unaccounted'], 1)} W ({n(tr['unaccounted_pct_of_net'], 2)} % of the net heat flow) in the transient calculation, but the steady calculations leave {n(sc['unaccounted'], 0)} W ({n(sc['unaccounted_pct_of_net'], 0)} %) and {n(sf['unaccounted'], 0)} W ({n(sf['unaccounted_pct_of_net'], 0)} %) unaccounted,
the usual signature of a solution that is not in a steady state.""")
P(f"""<b>Convergence and mesh dependence.</b> The residuals of both steady calculations stagnated far above the criterion ([[sec:m_runs]]). The refinement of the mesh, which included the supply slot, did not remove the unsteadiness: the unaccounted share of the heat balance increased from {n(sc['unaccounted_pct_of_net'], 0)} % to {n(sf['unaccounted_pct_of_net'], 0)} %.
The two steady solutions also differ in the occupied-zone temperature ({n(sc['T_occ_zone_C'], 2)} and {n(sf['T_occ_zone_C'], 2)} °C), the return temperature ({n(sc['T_ret'], 2)} and {n(sf['T_ret'], 2)} °C) and the PMV ({n(sc['comfort_zone_mean']['PMV'], 2)} and {n(sf['comfort_zone_mean']['PMV'], 2)}).
These differences cannot be interpreted as discretisation error, because neither solution is converged; each is a snapshot of a fluctuating flow. As a consequence, no mesh-independence statement is made for the office, and no grid uncertainty is claimed for its results.
The benchmark ([[sec:vv_bench_mesh]]) gives the order of magnitude of the mesh sensitivity of a jet-driven flow.""")
P(f"""<b>Time step.</b> The transient calculation used time steps between {n(s1['dt_min'], 3)} and {n(s2['dt_max'], 3)} s (mean {n(s1['dt_mean'], 3)} s). The largest Courant number was {n(s1['courant_max'], 2)} in the first 120 s and {n(s2['courant_max'], 2)} in the last 15 s, slightly above the target of 1.5 because the step is adjusted from the previous step.
These values are acceptable for an implicit method, but time-accuracy of the fastest-moving fluid is limited, and only the first-order Euler scheme was used.""")
P(f"""<b>Wall resolution.</b> [[tab:yplus]] gives the dimensionless wall distance <i>y</i><sup>+</sup> on the coarse mesh at <i>t</i> = 135 s. The mesh has no boundary layers, so <i>y</i><sup>+</sup> varies widely.
On the room surfaces, the window and the luminaires the patch averages are {n(yp['room']['avg_lo'], 0)} to {n(yp['lights']['avg_lo'], 0)}, close to or within the range for which wall functions are designed (about 30 to 300), although the room shell reaches values as low as {n(yp['room']['ymin'], 1)} where the flow is slow.
On the occupants, desks and equipment the averages are only {n(min(yp[k]['avg_lo'] for k in ('bodies', 'desks', 'monitors', 'laptops', 'cabinet')), 1)} to {n(max(yp[k]['avg_hi'] for k in ('bodies', 'desks', 'monitors', 'laptops', 'cabinet')), 1)}, in the buffer layer between the viscous and logarithmic regions, where wall functions are least accurate.
The convective heat transfer at these surfaces, and therefore their surface temperatures, is consequently uncertain. At the window the cell size (100 mm, first cell centre 50 mm from the glass) is much larger than the thickness of the natural-convection boundary layer along a cold window,
which is typically a few centimetres; this layer is not resolved, and the standard wall function that stands in for it is based on forced-convection boundary layers. The consequence for the downdraught is discussed in [[sec:disc_flow]].""")
TAB("yplus", "Dimensionless wall distance <i>y</i><sup>+</sup> on the coarse mesh at <i>t</i> = 135 s.",
    ["Surface", "Patches", "Minimum", "Maximum", "Patch average"],
    [["Walls, floor, ceiling", "1", n(yp["room"]["ymin"], 1), n(yp["room"]["ymax"], 1), n(yp["room"]["avg_lo"], 1)],
     ["Window", "1", n(yp["window"]["ymin"], 1), n(yp["window"]["ymax"], 1), n(yp["window"]["avg_lo"], 1)],
     ["Luminaires", "1", n(yp["lights"]["ymin"], 1), n(yp["lights"]["ymax"], 1), n(yp["lights"]["avg_lo"], 1)],
     ["Occupants (head, torso, thighs, shins)", str(yp["bodies"]["n"]), n(yp["bodies"]["ymin"], 1), n(yp["bodies"]["ymax"], 1), f"{n(yp['bodies']['avg_lo'], 1)} to {n(yp['bodies']['avg_hi'], 1)}"],
     ["Desks", str(yp["desks"]["n"]), n(yp["desks"]["ymin"], 1), n(yp["desks"]["ymax"], 1), f"{n(yp['desks']['avg_lo'], 1)} to {n(yp['desks']['avg_hi'], 1)}"],
     ["Monitors", str(yp["monitors"]["n"]), n(yp["monitors"]["ymin"], 1), n(yp["monitors"]["ymax"], 1), f"{n(yp['monitors']['avg_lo'], 1)} to {n(yp['monitors']['avg_hi'], 1)}"],
     ["Laptops", str(yp["laptops"]["n"]), n(yp["laptops"]["ymin"], 1), n(yp["laptops"]["ymax"], 1), f"{n(yp['laptops']['avg_lo'], 1)} to {n(yp['laptops']['avg_hi'], 1)}"],
     ["Cabinet", "1", n(yp["cabinet"]["ymin"], 1), n(yp["cabinet"]["ymax"], 1), n(yp["cabinet"]["avg_lo"], 1)]],
    "lrrrr", [2.7, 0.8, 0.9, 0.9, 1.3], note="Where several patches belong to one group, the minimum and maximum are taken over all patches, and the range of the patch averages is given.")
