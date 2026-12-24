# -*- coding: utf-8 -*-
from rep_lib import *
from data import *

occ11, occ01 = pz["z11"]["occupied"], pz["z01"]["occupied"]
e11, e01 = ex["z11"], ex["z01"]
jet = ex["jet_arrival_z11"]
vl = ex["vertical_lines"]
wl = ex["window_line"]
pmv_ = ex["probe_mean_velocity"]
SEATN = ("seat1", "seat2", "seat3", "seat4")
rng2 = lambda vals, d=1: f"{n(min(vals), d)} to {n(max(vals), d)}"
rngd = lambda vals, d=1: f"{n(min(vals), d)}–{n(max(vals), d)}"
spread = lambda key: max(b[key] for b in (sc, sf, tr)) - min(b[key] for b in (sc, sf, tr))
dev = [ps[f"seat{i}_breathing"]["mean_speed"] / pw[f"seat{i}"]["speed_mean"] - 1 for i in (1, 2, 3, 4)]

H(1, "results", "Results")
P("""All results in this section are for the coarse-mesh transient calculation, averaged over the last 15 s (120 to 135 s), unless stated otherwise. The only exception is the heat balance, which is shown for all three calculations.
The results are presented without interpretation; the critical discussion follows in [[sec:disc]].""")

# ------------------------------------------------------------------------------------------------ 5.1
H(2, "res_balance", "Energy balance")
P(f"""[[fig:balance]] and [[tab:balance]] show the heat balance of the transient calculation. The internal gains are {n(tr['gains'], 1)} W: {n(tr['occupants'], 1)} W from the occupants, {n(tr['equipment'], 1)} W from the equipment and {n(tr['lights'], 1)} W from the luminaires.
Of this, {n(-tr['window'], 1)} W ({pc(share['window'], 1)} %) leaves through the window and {n(-tr['shell'], 1)} W ({pc(share['fabric'], 1)} %) through the walls, floor and ceiling. The remaining {n(tr['net'], 1)} W must be taken up by the air.
The extracted air carries {n(tr['vent'], 1)} W ({pc(share['vent'], 1)} % of the gains) at a return temperature of {n(tr['T_ret'], 2)} °C, and the air in the room stores {n(tr['storage'], 1)} W ({pc(share['store'], 1)} %), because its volume-mean temperature of {n(tr['T_vol_C'], 2)} °C is rising by {n(tr['dTdt_K_per_h'], 2)} K per hour.
The four paths add up to {n(tr['gains'] - tr['unaccounted'], 1)} W, which is {n(tr['unaccounted'], 1)} W less than the gains: {n(tr['unaccounted_pct_of_net'], 2)} % of the net heat flow and {n(100 * tr['unaccounted'] / tr['gains'], 2)} % of the gains.""")
FIG("balance", "f02_balance.png", "Heat balance of the office in the transient calculation, 120 to 135 s. Heat flowing into the room is shown in red, heat leaving in blue. The mass flow out is larger than the mass flow in because the warming air expands.", 0.96)
P(f"""The independent check with absolute enthalpies (Eq. [[eq:absolute]]), which does not use the storage term, closes to {n(tr['absolute_enthalpy_balance_residual_W'], 2)} W ({n(100 * tr['absolute_enthalpy_balance_residual_W'] / tr['net'], 2)} % of the net heat flow).
The mass flow out exceeds the mass flow in by {n(tr['mass_imbalance_pct'], 2)} %. This is the thermal expansion of the warming air: Eq. [[eq:expansion]] predicts a surplus of {sci(tr['expansion_outflow_predicted_kg_s'], 2)} kg/s and the calculation gives {sci(tr['outflow_excess_observed_kg_s'], 2)} kg/s.
The enthalpy carried by this surplus air, {n(tr['extra_enthalpy_out_W'], 1)} W, equals the storage term of {n(tr['storage'], 1)} W within {n(abs(100 * (tr['extra_enthalpy_out_W'] / tr['storage'] - 1)), 1)} % (Eq. [[eq:enthalpy]]).""")
TAB("balance", "Heat balance of the three office calculations. All losses are given as positive numbers.",
    ["Quantity", "Steady, coarse mesh (iteration 3000)", "Steady, fine mesh (iteration 1500)", "Transient, coarse mesh (120–135 s)"],
    [{"span": "Heat gains (W)"},
     ["Occupants"] + [n(b["occupants"], 1) for b in (sc, sf, tr)],
     ["Equipment"] + [n(b["equipment"], 1) for b in (sc, sf, tr)],
     ["Luminaires"] + [n(b["lights"], 1) for b in (sc, sf, tr)],
     ["Total gains Φ<sub>g</sub>"] + [n(b["gains"], 1) for b in (sc, sf, tr)],
     {"span": "Heat leaving the room (W)"},
     ["Through the window Φ<sub>w</sub>"] + [n(-b["window"], 1) for b in (sc, sf, tr)],
     ["Through walls, floor and ceiling Φ<sub>f</sub>"] + [n(-b["shell"], 1) for b in (sc, sf, tr)],
     ["Net heat to be taken up by the air, Φ<sub>g</sub> − Φ<sub>w</sub> − Φ<sub>f</sub>"] + [n(b["net"], 1) for b in (sc, sf, tr)],
     ["Carried away by the ventilation air Φ<sub>v</sub> (Eq. [[eq:vent]])"] + [n(b["vent"], 1) for b in (sc, sf, tr)],
     ["Stored in the room air Φ<sub>s</sub> (Eq. [[eq:storage]])", "0 (steady)", "0 (steady)", n(tr["storage"], 1)],
     ["Not accounted for, net − Φ<sub>v</sub> − Φ<sub>s</sub>"] + [f"{n(b['unaccounted'], 1)} ({n(b['unaccounted_pct_of_net'], 1 if b is not tr else 2)} %)" for b in (sc, sf, tr)],
     {"span": "Air"},
     ["Mass flow in / out (kg/s)"] + [f"{n(b['m_in'], 5)} / {n(b['m_out'], 5)}" for b in (sc, sf, tr)],
     ["Return air temperature (°C)"] + [n(b["T_ret"], 2) for b in (sc, sf, tr)],
     ["Air temperature in the occupied zone (°C)"] + [n(b["T_occ_zone_C"], 2) for b in (sc, sf, tr)]],
    "lrrr", [2.85, 1.2, 1.2, 1.2],
    note="The percentage in brackets is the share of the net heat flow. The gains of the steady coarse calculation differ slightly from the design values because the heat fluxes were specified per unit area ([[sec:m_bc]]).", size=8.4)
P(f"""The two steady calculations do not close. {n(sc['unaccounted'], 0)} W ({n(sc['unaccounted_pct_of_net'], 0)} % of the net heat flow) on the coarse mesh and {n(sf['unaccounted'], 0)} W ({n(sf['unaccounted_pct_of_net'], 0)} %) on the fine mesh are not explained by the ventilation term,
although the mass flow balances to within 0.1 % in both. The heat loss through the window and through the other surfaces also differs between the three calculations: {n(-sc['window'], 0)}, {n(-sf['window'], 0)} and {n(-tr['window'], 0)} W for the window (a spread of {n(spread('window'), 0)} W) and
{n(-sc['shell'], 0)}, {n(-sf['shell'], 0)} and {n(-tr['shell'], 0)} W for the walls, floor and ceiling (a spread of {n(spread('shell'), 0)} W). The calculations differ in mesh and in their state of convergence, so this spread cannot be assigned to a single cause.""")

# ------------------------------------------------------------------------------------------------ 5.2
H(2, "res_flow", "Mean flow and temperature field")
P(f"""[[fig:flow_mean]] shows the time-averaged flow. Streamlines are lines that follow the direction of the time-averaged velocity, and a recirculation cell is a region in which the air moves round in a closed loop.
In the plan view at head height most of the air moves at 0.05 to 0.15 m/s. A stream with speeds of 0.2 to 0.3 m/s runs from the region in front of the supply slot towards the window through the aisle between the two window-side desks (around <i>x</i> = 3 m, <i>y</i> = 3.0 to 3.6 m).
It divides along the window and the air returns along the side walls, so that the plan shows two large recirculation cells, one in each half of the room. At <i>x</i> = {n(jet['x'], 2)} m, <i>y</i> = {n(jet['y'], 2)} m in this aisle the time-mean speed is {n(jet['speed'], 2)} m/s at an air temperature of {n(jet['T'], 1)} °C;
the highest time-mean speed in the occupied region of the plane is {n(e11['speed_max'], 2)} m/s.""")
FIG("flow_mean", "f_flow_mean.png", "Time-averaged (120 to 135 s) air speed with streamlines (left) and air temperature (right) in a horizontal plan at head height of a seated person, <i>z</i> = 1.1 m (top), and in a vertical section at <i>x</i> = 1.7 m through seats 1 and 3 (bottom). The green line is the supply slot, the green rectangle the return opening, the blue line the window, the dashed rectangles the desks and the circles or white shapes the occupants.", 0.96)
P(f"""In the section through seats 1 and 3 ([[fig:flow_mean]], bottom) the supply jet is visible as a band with a time-mean speed of 0.15 to 0.3 m/s that runs from the slot towards the window and down to about <i>y</i> = 2.9 m, <i>z</i> = 1.6 m, where the flow turns into a recirculation.
The air supplied at 18 °C can be distinguished from the room air only within roughly half a metre of the slot.
The temperature maps show warm strips above the monitors and warm layers around the bodies. In the section through seats 1 and 2 ([[fig:flow_y10]]) the warm plumes above the occupants, rising streams of warm air above a heat source, reach time-mean speeds of 0.2 to 0.27 m/s and lean towards the middle of the room.
The air temperature is layered: in both sections the air below the ceiling is 21.5 to 22 °C and the air near the floor 19.5 to 20.5 °C. On the four vertical lines beside the occupants the temperature rises from {rngd([v['T_floor'] for v in vl.values()], 1)} °C at 0.05 m to {rngd([v['T_top'] for v in vl.values()], 1)} °C at 2.7 m.""")
FIG("flow_y10", "f_flow_y10.png", "Time-averaged (120 to 135 s) air speed with streamlines (top) and air temperature (bottom) in the vertical section <i>y</i> = 1.0 m through the two occupants in the row far from the window. The grey rectangle at the right is the cabinet.", 0.9)
TAB("speed", "Air speed and temperature in the occupied region of the two horizontal planes (area-weighted, time-averaged over 120 to 135 s).",
    ["Quantity", "<i>z</i> = 1.1 m (head)", "<i>z</i> = 0.1 m (ankles)"],
    [["Area of the occupied region (m<sup>2</sup>)", n(occ11["area_m2"], 1), n(occ01["area_m2"], 1)],
     ["Mean air speed (m/s)", n(e11["speed_mean"], 3), n(e01["speed_mean"], 3)],
     ["Median air speed (m/s)", n(e11["speed_p50"], 3), n(e01["speed_p50"], 3)],
     ["95th percentile of air speed (m/s)", n(e11["speed_p95"], 3), n(e01["speed_p95"], 3)],
     ["Maximum air speed (m/s)", n(e11["speed_max"], 3), n(e01["speed_max"], 3)],
     ["Share of the area with speed below 0.10 m/s", n(100 * e11["frac_lt_0p10"], 0) + " %", n(100 * e01["frac_lt_0p10"], 0) + " %"],
     ["Share of the area with speed above 0.15 m/s", n(100 * e11["frac_gt_0p15"], 1) + " %", n(100 * e01["frac_gt_0p15"], 1) + " %"],
     ["Share of the area with speed above 0.20 m/s", n(100 * e11["frac_gt_0p20"], 1) + " %", n(100 * e01["frac_gt_0p20"], 2) + " %"],
     ["Mean air temperature (°C)", n(occ11["T_mean"], 2), n(occ01["T_mean"], 2)],
     ["Share of the area below 20 °C", n(100 * occ11["frac_area_T_lt_20"], 1) + " %", n(100 * occ01["frac_area_T_lt_20"], 1) + " %"],
     ["Share of the area above 26 °C", n(100 * occ11["frac_area_T_gt_26"], 1) + " %", n(100 * occ01["frac_area_T_gt_26"], 1) + " %"]],
    "lrr", [3.6, 1.35, 1.35], note="The occupied region is the rectangle from 0.5 m to 5.5 m in x and from 0.5 m to 3.5 m in y. Speeds are time averages of the magnitude of the velocity. At head height the area above 26 °C lies over the monitors.")
P(f"""Most of the occupied region has a low air speed ([[tab:speed]]): the area-weighted mean is {n(e11['speed_mean'], 2)} m/s at head height and {n(e01['speed_mean'], 2)} m/s at ankle height, and {n(100 * e11['frac_lt_0p10'], 0)} % and {n(100 * e01['frac_lt_0p10'], 0)} % of the area have a speed below 0.1 m/s.
Speeds above 0.2 m/s occur on {n(100 * e11['frac_gt_0p20'], 1)} % of the area at head height, mainly in the stream that crosses the aisle between the window-side desks. At ankle height the highest speeds are found in the strip next to the window ([[sec:res_draught]]).""")

# ------------------------------------------------------------------------------------------------ 5.3
H(2, "res_unsteady", "Unsteadiness")
P(f"""The flow does not settle to a steady state. [[fig:snapshots]] shows the instantaneous air speed in the section through seats 1 and 3 at three times within the averaging window. The jet descends from the slot as a narrow band of air moving at 0.2 to 0.35 m/s, but its path changes:
at 120.0 s the band is nearly straight and reaches a height of about 1.7 m, at 127.6 s it ends in a patch of fast air at about 2 m, and at 135.0 s it bends towards the window at about 2.2 m. The time-averaged jet of [[fig:flow_mean]] is the mean of such varying states.""")
FIG("snapshots", "f_snapshots.png", "Instantaneous air speed in the section <i>x</i> = 1.7 m at three times within the averaging window. The supply slot is at the top (green), the window at the right, and the white shapes are the occupants.", 0.98)
P(f"""[[fig:breathing]] follows the air speed and temperature at the four breathing points during the whole run. The signals vary irregularly with periods of tens of seconds and do not settle to constant values.
Over the whole run the air temperature at a breathing point varies by {rng2([v['T_peak_to_peak'] for v in pw.values()], 1)} K from its lowest to its highest value, and the speed ranges from {n(min(v['speed_min'] for v in pw.values()), 2)} to {n(max(v['speed_max'] for v in pw.values()), 2)} m/s ([[tab:probes]]).
The point at seat 2 is persistently the warmest and fastest: in the last 15 s its mean temperature is {n(ps['seat2_breathing']['T_mean'], 1)} °C, which is {n(ps['seat2_breathing']['T_mean'] - zv('occupied', 'T'), 1)} K above the mean of the occupied zone, and its mean velocity vector, ({n(pmv_['seat2']['ux'], 2)}, {n(pmv_['seat2']['uy'], 2)}, {n(pmv_['seat2']['uz'], 2)}) m/s, is almost purely upward.
This point lies in a rising stream of warm air from the body of the occupant. At the other three points the vertical component of the mean velocity is only {rngd([pmv_[s]['uz'] for s in ('seat1', 'seat3', 'seat4')], 2)} m/s and the air is {n(min(ps[f'seat{i}_breathing']['T_mean'] for i in (1, 3, 4)) - zv('occupied', 'T'), 1)} to {n(max(ps[f'seat{i}_breathing']['T_mean'] for i in (1, 3, 4)) - zv('occupied', 'T'), 1)} K warmer than the occupied-zone mean.""")
FIG("breathing", "f07_breathing_zone.png", "Air speed (top) and air temperature (bottom) at the four breathing points, 0.25 m in front of the face of each occupant, during the whole calculation. The grey band is the averaging window.", 0.95)
TAB("probes", "Air speed and temperature at the breathing points (0.25 m in front of the face, <i>z</i> = 1.25 m).",
    ["Quantity", "Seat 1", "Seat 2", "Seat 3", "Seat 4"],
    [{"span": "Averaging window, 120 to 135 s"},
     ["Mean air speed (m/s)"] + [n(ps[f"seat{i}_breathing"]["mean_speed"], 3) for i in (1, 2, 3, 4)],
     ["Mean vertical velocity, positive upwards (m/s)"] + [n(pmv_[f"seat{i}"]["uz"], 3) for i in (1, 2, 3, 4)],
     ["Mean horizontal speed (m/s)"] + [n((pmv_[f"seat{i}"]["ux"] ** 2 + pmv_[f"seat{i}"]["uy"] ** 2) ** 0.5, 3) for i in (1, 2, 3, 4)],
     ["Resolved fluctuation <i>u</i>′ (m/s)"] + [n(ps[f"seat{i}_breathing"]["fluct_u"], 3) for i in (1, 2, 3, 4)],
     ["Fluctuation relative to the mean speed"] + [pc(ps[f"seat{i}_breathing"]["rel_intensity"]) + " %" for i in (1, 2, 3, 4)],
     ["Mean air temperature (°C)"] + [n(ps[f"seat{i}_breathing"]["T_mean"], 2) for i in (1, 2, 3, 4)],
     {"span": "Whole run, 0 to 135 s"},
     ["Range of air speed (m/s)"] + [f"{n(pw[f'seat{i}']['speed_min'], 2)}–{n(pw[f'seat{i}']['speed_max'], 2)}" for i in (1, 2, 3, 4)],
     ["Mean air speed (m/s)"] + [n(pw[f"seat{i}"]["speed_mean"], 3) for i in (1, 2, 3, 4)],
     ["Air temperature, highest minus lowest (K)"] + [n(pw[f"seat{i}"]["T_peak_to_peak"], 2) for i in (1, 2, 3, 4)]],
    "lrrrr", [2.9, 0.95, 0.95, 0.95, 0.95],
    note="The resolved fluctuation is the root-mean-square deviation of the three velocity components from their 15-s means, taken over the 76 stored samples (0.2 s apart). It is the unsteady motion that the calculation computes directly; the turbulence represented by the model is not included.")
P(f"""Because the signals have not settled, the 15-s means depend on the chosen window. The mean speed in the window differs from the mean over the whole 135 s by {', '.join(sg(100 * d, 0) for d in dev[:-1])} and {sg(100 * dev[-1], 0)} % at the four points.
A stable estimate would need a longer record than the 135 s available.
[[fig:fluct]] maps the resolved fluctuation. It is small in most of the room (area mean {n(fu['z11']['mean'], 3)} m/s and 95th percentile {n(fu['z11']['p95'], 3)} m/s at head height). The largest values occur around <i>x</i> = 2 to 3 m, <i>y</i> = 2.5 to 3.5 m in the plan and at <i>y</i> = 2.6 to 2.9 m, <i>z</i> = 1.5 to 2.2 m in the section, below the end of the jet,
with a maximum of {n(fu['x17']['max'], 2)} m/s in the section. In the front half of the room the fluctuation is mostly below 0.01 m/s.""")
FIG("fluct", "f08_fluctuation.png", "Resolved velocity fluctuation (root-mean-square deviation of the velocity from its mean over 120 to 135 s) in the plan at <i>z</i> = 1.1 m (left) and in the section <i>x</i> = 1.7 m (right). The turbulence represented by the model is not included.", 0.96)

# ------------------------------------------------------------------------------------------------ 5.4
H(2, "res_comfort", "Thermal comfort in the occupied zone")
P(f"""The volume-averaged comfort indicators ([[tab:comfort]]) are close to neutral and slightly cool. In the whole occupied zone the PMV is {n(zv('occupied', 'PMV'), 2)} and the PPD {n(zv('occupied', 'PPD'), 1)} %, at an operative temperature of {n(zv('occupied', 'Top'), 1)} °C
and an air temperature of {n(zv('occupied', 'T'), 1)} °C. The four seat zones differ little: the PMV lies between {n(min(zv(s, 'PMV') for s in SEATN), 2)} and {n(max(zv(s, 'PMV') for s in SEATN), 2)}, and the PPD between {n(min(zv(s, 'PPD') for s in SEATN), 1)} and {n(max(zv(s, 'PPD') for s in SEATN), 1)} %.
These values satisfy the limits of Category B (PPD below 10 %, |PMV| ≤ 0.5) at every seat. They are just outside Category A (PPD below 6 %, |PMV| ≤ 0.2).""")
TAB("comfort", "Comfort indicators in the occupied zone and in the zone around each seat (volume averages, 120 to 135 s).",
    ["Zone", "Air temperature (°C)", "Operative temperature (°C)", "Air speed (m/s)", "PMV", "PPD (%)"],
    [["Occupied zone"] + [n(zv("occupied", k), d) for k, d in (("T", 2), ("Top", 2), ("U", 3), ("PMV", 2), ("PPD", 1))]]
    + [[f"Seat {i}"] + [n(zv(f"seat{i}", k), d) for k, d in (("T", 2), ("Top", 2), ("U", 3), ("PMV", 2), ("PPD", 1))] for i in (1, 2, 3, 4)],
    "lrrrrr", [1.4, 1.0, 1.15, 0.95, 0.75, 0.75], note="Clothing 1.0 clo, metabolic rate 1.2 met, relative humidity 40 %. The operative temperature is calculated by the OpenFOAM comfort function with one mean radiant temperature for the whole room.")
P(f"""On the horizontal planes the picture is the same ([[tab:planes]] and [[fig:comfort_maps]]). The mean PMV of the occupied region is {n(occ11['PMV_mean'], 2)} at head height and {n(occ01['PMV_mean'], 2)} at ankle height, where the air is {n(occ11['T_mean'] - occ01['T_mean'], 1)} K cooler and the radiant temperature is the same.
The PMV is within the limits of Category B on {pc(occ11['frac_area_PMV_cat_B'], 1)} % of the area at head height and on {pc(occ01['frac_area_PMV_cat_B'], 1)} % at the ankles, but within the limits of Category A on only {pc(occ11['frac_area_PMV_cat_A'], 0)} % and {pc(occ01['frac_area_PMV_cat_A'], 1)} %.
The lowest PMV, {n(occ11['PMV_min'], 2)}, is found in the aisle between the window-side desks, at <i>x</i> = {n(occ11['PMV_min_xy'][0], 2)} m and <i>y</i> = {n(occ11['PMV_min_xy'][1], 2)} m, where the stream described in [[sec:res_flow]] arrives; no one sits at this location.
It is slightly outside the limit of Category B, and {pc(occ11['frac_area_PPD_gt10'], 1)} % of the area at head height has a PPD above 10 %.""")
TAB("planes", "Comfort statistics on the two horizontal planes (area-weighted over the occupied region, 120 to 135 s).",
    ["Quantity", "<i>z</i> = 1.1 m (head)", "<i>z</i> = 0.1 m (ankles)"],
    [["Mean PMV", n(occ11["PMV_mean"], 2), n(occ01["PMV_mean"], 2)],
     ["Lowest PMV", f"{n(occ11['PMV_min'], 2)} at ({n(occ11['PMV_min_xy'][0], 1)}, {n(occ11['PMV_min_xy'][1], 1)}) m", f"{n(occ01['PMV_min'], 2)} at ({n(occ01['PMV_min_xy'][0], 1)}, {n(occ01['PMV_min_xy'][1], 1)}) m"],
     ["Mean PPD (%)", n(occ11["PPD_mean"], 1), n(occ01["PPD_mean"], 1)],
     ["Area with |PMV| ≤ 0.2 (Category A)", pc(occ11["frac_area_PMV_cat_A"], 1) + " %", pc(occ01["frac_area_PMV_cat_A"], 1) + " %"],
     ["Area with |PMV| ≤ 0.5 (Category B)", pc(occ11["frac_area_PMV_cat_B"], 1) + " %", pc(occ01["frac_area_PMV_cat_B"], 1) + " %"],
     ["Area with |PMV| ≤ 0.7 (Category C)", pc(occ11["frac_area_PMV_cat_C"], 1) + " %", pc(occ01["frac_area_PMV_cat_C"], 1) + " %"],
     ["Area with PPD above 10 %", pc(occ11["frac_area_PPD_gt10"], 1) + " %", pc(occ01["frac_area_PPD_gt10"], 1) + " %"],
     ["Mean draught rating, ISO equation (%)", n(occ11["DR_iso_mean"], 1), n(occ01["DR_iso_mean"], 1)],
     ["Mean draught rating, built-in function (%)", n(occ11["DR_of_mean"], 1), n(occ01["DR_of_mean"], 1)],
     ["Area with draught rating above 10 %", pc(occ11["frac_area_DR_iso_gt10"], 1) + " %", pc(occ01["frac_area_DR_iso_gt10"], 1) + " %"],
     ["Area with draught rating above 20 %", pc(occ11["frac_area_DR_iso_gt20"], 1) + " %", pc(occ01["frac_area_DR_iso_gt20"], 1) + " %"],
     ["Highest draught rating, ISO equation", f"{n(occ11['DR_iso_max'], 0)} % at ({n(occ11['DR_iso_max_xy'][0], 1)}, {n(occ11['DR_iso_max_xy'][1], 1)}) m", f"{n(occ01['DR_iso_max'], 0)} % at ({n(occ01['DR_iso_max_xy'][0], 1)}, {n(occ01['DR_iso_max_xy'][1], 1)}) m"]],
    "lrr", [3.1, 1.6, 1.6],
    note="The draught rating is calculated from the time-mean speed and temperature with a turbulence intensity of 40 %. At ankle level 66 % of the area is below 20 °C, outside the range of validity of the equation (20 to 26 °C), so the ankle values are indicative. The PMV is a whole-body index; the values at 0.1 m show the local conditions only.")
P(f"""The draught rating at neck height is {n(occ11['DR_iso_mean'], 1)} % on average, with values above 10 % on {pc(occ11['frac_area_DR_iso_gt10'], 0)} % of the occupied area and above 20 % on {pc(occ11['frac_area_DR_iso_gt20'], 1)} % ([[tab:planes]]).
The high values lie beside the bodies and the monitors and in the aisle where the stream arrives ([[fig:comfort_maps]], bottom right); the highest, {n(occ11['DR_iso_max'], 0)} %, is at the location of the lowest PMV.
The draught rating calculated by the built-in OpenFOAM function is lower, {n(occ11['DR_of_mean'], 1)} % on average.""")
FIG("comfort_maps", "f09_comfort_maps.png", "Time-averaged (120 to 135 s) maps at head height (<i>z</i> = 1.1 m): air temperature, predicted mean vote (PMV), predicted percentage dissatisfied (PPD) and draught rating at neck level. The hot strips are the monitors; the high draught ratings beside bodies and monitors are the effect of their own warm plumes.", 0.98)
FIG("comfort_seats", "f10_comfort_seats.png", "Comfort around each seat. Left and centre: PMV and PPD as volume averages of the seat zones, with the standard deviation over the averaging window as error bars; the dashed line is the occupied zone as a whole and the dotted red lines are the limits of Category B. Right: draught rating on the vertical line 0.45 m beside each occupant at neck level (circles) and ankle level (squares); the dotted lines are the limits of Categories A (10 %) and B (20 %).", 0.98)

# ------------------------------------------------------------------------------------------------ 5.5
H(2, "res_draught", "Vertical temperature difference and draught")
P(f"""The air temperature difference between head (1.1 m) and ankles (0.1 m) is small at all four seats ([[tab:headankle]] and [[fig:vertical]]): {rng2([ha[s]['dT'] for s in SEATN], 1)} K, which according to Eq. [[eq:pdv]] corresponds to {rng2([pd_vertical(ha[s]['dT']) for s in SEATN], 1)} % dissatisfied,
well below the 3 % of Category A. Over the full height from 0.05 m to 2.7 m the temperature on the same lines rises by {rng2([v['T_top'] - v['T_floor'] for v in vl.values()], 1)} K; the smallest rise is on the line of seat 4, where the temperature falls again above 2.3 m.
The draught rating at the neck, evaluated on the lines beside the occupants, is {rngd([ha[s]['DR_1p1'] for s in SEATN], 0)} % and at the ankles {rngd([ha[s]['DR_0p1'] for s in SEATN], 0)} %; both are below the 10 % of Category A.""")
TAB("headankle", "Vertical air temperature difference and draught rating beside each occupant (vertical lines 0.45 m to the side, 120 to 135 s).",
    ["Quantity", "Seat 1", "Seat 2", "Seat 3", "Seat 4"],
    [["Air temperature at 1.1 m (°C)"] + [n(ha[s]["T_1p1"], 2) for s in SEATN],
     ["Air temperature at 0.1 m (°C)"] + [n(ha[s]["T_0p1"], 2) for s in SEATN],
     ["Difference head minus ankle (K)"] + [n(ha[s]["dT"], 2) for s in SEATN],
     ["Percentage dissatisfied caused by the difference (%)"] + [n(pd_vertical(ha[s]["dT"]), 2) for s in SEATN],
     ["Air speed at 1.1 m / 0.1 m (m/s)"] + [f"{n(ha[s]['speed_1p1'], 3)} / {n(ha[s]['speed_0p1'], 3)}" for s in SEATN],
     ["Draught rating at the neck, ISO equation (%)"] + [n(ha[s]["DR_1p1"], 1) for s in SEATN],
     ["Draught rating at the ankles, ISO equation (%)"] + [n(ha[s]["DR_0p1"], 1) for s in SEATN]],
    "lrrrr", [3.2, 0.9, 0.9, 0.9, 0.9], note="The lines are 0.45 m to the +x side of each occupant, at the y position of the seat. The lines at seats 3 and 4 do not pass through the shins of the occupants, which are under the desks at y = 3.05 m.")
FIG("vertical", "f11_vertical.png", "Time-averaged air temperature (left) and air speed (right) on vertical lines 0.45 m beside each occupant. The horizontal dotted lines mark the head level (1.1 m) and ankle level (0.1 m) of a seated person.", 0.96)
P(f"""On all four lines the air speed is below 0.11 m/s from the floor up to 1.0 m ([[fig:vertical]], right). The two lines in the left half of the room, at seats 1 and 3, show speeds of about 0.2 m/s between 1.5 and 2.1 m, whereas the lines in the right half stay below 0.17 m/s over the full height.
These lines, however, do not capture the conditions at the feet of the two window-side occupants, whose shins are under the desks. The ankle-level plane ([[fig:ankle]]) shows that the highest speeds at floor level occur next to the window:
in the strip <i>y</i> = 3.0 to 3.5 m, which includes the shins of the window-side occupants, the mean speed is {n(e01['band_y3p0_3p5']['speed_mean'], 2)} m/s at an air temperature of {n(e01['band_y3p0_3p5']['T_mean'], 1)} °C, compared with {n(e01['band_y0p5_1p5']['speed_mean'], 2)} m/s at {n(e01['band_y0p5_1p5']['T_mean'], 1)} °C in the strip <i>y</i> = 0.5 to 1.5 m
and {n(e01['speed_mean'], 2)} m/s at {n(occ01['T_mean'], 1)} °C in the occupied region as a whole. The air in the window-side strip is therefore faster and not cooler than the air in the rest of the plane.""")
FIG("ankle", "f12_ankle.png", "Time-averaged draught rating (left), air speed (centre) and air temperature (right) at ankle level (<i>z</i> = 0.1 m). The dark spots at the desks are the shins of the occupants; the dashed rectangles are the seat zones.", 0.98)
P(f"""In the footprints of the seats of the window-side occupants the ankle-level draught rating averages {n(st['z01']['seat3']['DR_iso'], 1)} % (seat 3) and {n(st['z01']['seat4']['DR_iso'], 1)} % (seat 4) ([[tab:seatdr]]),
with {pc(st['z01']['seat3']['frac_area_DR_iso_gt10'], 0)} % and {pc(st['z01']['seat4']['frac_area_DR_iso_gt10'], 0)} % of the footprint above 10 % and local values up to {n(st['z01']['seat3']['DR_iso_max'], 0)} % and {n(st['z01']['seat4']['DR_iso_max'], 0)} %. At the two seats farther from the window the means are {n(st['z01']['seat1']['DR_iso'], 1)} % (seat 1) and {n(st['z01']['seat2']['DR_iso'], 1)} % (seat 2).
At neck height the means in the footprints are {n(st['z11']['seat1']['DR_iso'], 1)}, {n(st['z11']['seat2']['DR_iso'], 1)}, {n(st['z11']['seat3']['DR_iso'], 1)} and {n(st['z11']['seat4']['DR_iso'], 1)} % for seats 1 to 4. The footprints include the warm plumes of the monitors, which the draught equation treats like any other air movement.""")
TAB("seatdr", "Draught rating inside the footprint of each seat (area-weighted over the seat zone, ISO equation with a turbulence intensity of 40 %, 120 to 135 s).",
    ["Quantity", "Seat 1", "Seat 2", "Seat 3", "Seat 4"],
    [{"span": "Neck level, <i>z</i> = 1.1 m"},
     ["Mean draught rating (%)"] + [n(st["z11"][s]["DR_iso"], 1) for s in SEATN],
     ["Share of the footprint above 10 %"] + [pc(st["z11"][s]["frac_area_DR_iso_gt10"], 0) + " %" for s in SEATN],
     {"span": "Ankle level, <i>z</i> = 0.1 m"},
     ["Mean draught rating (%)"] + [n(st["z01"][s]["DR_iso"], 1) for s in SEATN],
     ["Share of the footprint above 10 %"] + [pc(st["z01"][s]["frac_area_DR_iso_gt10"], 0) + " %" for s in SEATN],
     ["Highest draught rating (%)"] + [n(st["z01"][s]["DR_iso_max"], 0) for s in SEATN]],
    "lrrrr", [2.9, 0.95, 0.95, 0.95, 0.95], note="The footprint of a seat is the area of its seat zone (1.2 m × 1.5 m). Seats 1 and 2 are in the row far from the window and seats 3 and 4 in the row near the window.")

# ------------------------------------------------------------------------------------------------ 5.6
H(2, "res_window", "Conditions at the window")
P(f"""Along the glass, 0.1 m from it, the time-mean vertical velocity is directed downwards over the whole height ([[fig:window]], left) but is weak: between {n(wl['down_min_in_glass'], 3)} and {n(wl['down_max_in_glass'], 3)} m/s at the height of the glass (mean {n(wl['down_mean_in_glass'], 3)} m/s),
with a maximum of {n(sw['max_down_speed_vertical_line'], 3)} m/s at a height of {n(sw['height_of_max'], 2)} m, below the lower edge of the glass. The air temperature on this line lies between {n(sw['T_at_line_min'], 1)} and {n(sw['T_at_line_max'], 1)} °C.
At floor level (0.15 m above the floor) the speed away from the window reaches {n(sw['floor_jet']['win_h015']['peak'], 3)} m/s at {n(sw['floor_jet']['win_h015']['at_distance'], 2)} m from the glass ([[fig:window]], right), and the lowest air temperature within 0.4 m of the glass at this height is {n(dd['T_min_within_0p4m_C'], 1)} °C,
{n(dd['T_deficit_K'], 1)} K below the mean of the occupied zone ({n(dd['T_ref_C'], 1)} °C).
At the heights of 0.5 m and 0.88 m the highest speeds are {n(sw['floor_jet']['win_h050']['peak'], 2)} and {n(sw['floor_jet']['win_h090']['peak'], 2)} m/s and occur {n(sw['floor_jet']['win_h050']['at_distance'], 2)} and {n(sw['floor_jet']['win_h090']['at_distance'], 2)} m from the glass.
The latter peak lies in the aisle where the stream described in [[sec:res_flow]] arrives, so it belongs to the circulation of the room and not to a current from the glass.""")
FIG("window", "f13_window.png", "Conditions near the window (120 to 135 s). Left: vertical air velocity on the line 0.1 m from the glass (negative is downwards); the shaded band is the height of the glass. Right: air speed along three horizontal lines at heights of 0.15, 0.5 and 0.88 m, from the room towards the window.", 0.96)
P(f"""The inner surface temperature of the window in the steady coarse calculation is {n(sc['surface']['window_T_C'], 1)} °C, and the heat loss through the window is {n(-sc['window'], 0)} W in the steady and {n(-tr['window'], 0)} W in the transient calculation ([[tab:balance]]).
These values are examined in [[sec:disc_rad]] and [[sec:disc_flow]].""")
