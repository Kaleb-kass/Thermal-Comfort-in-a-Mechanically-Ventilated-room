# -*- coding: utf-8 -*-
from rep_lib import *
from data import *

s1, s2 = ex["transient_stage1"], ex["transient_stage2"]
wall_tr = s1["wall_s"] + s2["wall_s"]
rsc, rsf = ex["residuals_steady_coarse_it3000"], ex["residuals_steady_fine_it1500"]
Tr_room = rr["planes"]["z11"]["Trad_C"]

H(1, "methods", "Model and methods")

# ------------------------------------------------------------------------------------------------ 3.1
H(2, "m_office", "The office and its loads")
P(f"""The model office is a rectangular room of 6.0 m × 4.0 m × 2.8 m ([[fig:layout]]). The coordinate <i>x</i> runs along the long side, <i>y</i> along the short side towards the window, and <i>z</i> upwards.
Four workstations stand in two rows of two. At each, a seated occupant faces the window; a desk, a monitor and a laptop are in front of the occupant. Seats 1 and 2 are in the row far from the window (<i>y</i> = 1.0 m),
seats 3 and 4 in the row near the window (<i>y</i> = 2.6 m). A cabinet stands against the end wall at <i>x</i> = 6 m. Supply air enters through a slot in the ceiling at mid-depth of the room and is directed at 45° towards the window.
The air leaves through an opening in the ceiling near the cabinet. Four luminaires are mounted in the ceiling. The full specification is given in [[tab:geometry]].""")
FIG("layout", "f01_layout.png", "Layout of the office. Plan view (left) and section at <i>x</i> = 1.7 m through seats 1 and 3 (right), with the supply slot, return opening, window, workstations, ceiling luminaires and cabinet. The occupants face the window.", 0.96)
TAB("geometry", "Geometry, heat loads and ventilation of the modelled office.",
    ["Item", "Specification"],
    [["Room", f"6.0 m × 4.0 m × 2.8 m; floor area {n(rm['floor_m2'], 1)} m<sup>2</sup>; gross volume {n(rm['volume_m3'], 1)} m<sup>3</sup>; air volume {n(rm['air_volume_m3'], 2)} m<sup>3</sup> (furniture and bodies excluded)"],
     ["Window", "3.0 m × 1.5 m (4.5 m<sup>2</sup>) in the wall at <i>y</i> = 4 m, between <i>x</i> = 1.5 and 4.5 m and <i>z</i> = 0.9 and 2.4 m; modelled as an opaque cold surface (no solar gain, no radiation)"],
     ["Supply", f"Slot 3.0 m × 0.1 m (0.3 m<sup>2</sup>) in the ceiling, <i>x</i> = 1.5 to 4.5 m, centred at <i>y</i> = 2.0 m; air at 18 °C; 0.084 m<sup>3</sup>/s = 84 L/s (mass flow {n(tr['m_in'], 4)} kg/s); velocity components 0.28 m/s downwards and 0.28 m/s towards the window (speed {n(sj['speed_m_s'], 3)} m/s)"],
     ["Return", "Opening 0.5 m × 0.6 m (0.3 m<sup>2</sup>) in the ceiling, <i>x</i> = 5.0 to 5.5 m, <i>y</i> = 2.8 to 3.4 m"],
     ["Ventilation indices", f"{n(rm['ach'], 1)} air changes per hour; {n(rm['L_s_per_person'], 0)} L/s per person; {n(rm['L_s_per_m2'], 1)} L/(s m<sup>2</sup>); nominal time constant {n(rm['tau_nominal_min'], 1)} min"],
     ["Occupants (4)", f"Seated, facing the window, at (<i>x</i>, <i>y</i>) = (1.7, 1.0), (4.2, 1.0), (1.7, 2.6) and (4.2, 2.6) m. Each is a sphere (head, radius 0.11 m), a vertical cylinder (torso, radius 0.17 m), two horizontal cylinders (thighs) and two vertical cylinders (shins); total surface {n(sc['surface']['occupants_area_m2'], 2)} m<sup>2</sup>. Heat output 75 W each, 300 W in total"],
     ["Equipment (4)", "A monitor (0.5 m × 0.04 m × 0.3 m) and a laptop (0.34 m × 0.23 m × 0.02 m) on each desk; 60 W per workstation, 240 W in total"],
     ["Lighting (4)", "Four luminaires of 0.6 m × 0.6 m in the ceiling, 40 W each, 160 W in total"],
     ["Furniture", "Four desks (1.4 m × 0.7 m, top at <i>z</i> = 0.72 to 0.76 m) and a cabinet (0.5 m × 2.0 m × 1.8 m at <i>x</i> = 5.5 to 6.0 m, <i>y</i> = 0.3 to 2.3 m); both adiabatic (no heat exchange)"],
     ["Internal gains", f"700 W ({n(rm['gains_W_per_m2_design'], 1)} W/m<sup>2</sup> of floor), all released as convective heat to the air"],
     ["Outdoor and neighbouring rooms", "Outdoor air 0 °C at the window; neighbouring rooms 18 °C at all other surfaces"]],
    "ll", [1.25, 4.6], note="Origin of the coordinates: the corner formed by the end wall opposite the cabinet (x = 0), the wall opposite the window (y = 0) and the floor (z = 0).", size=8.4)
P(f"""The heat output of the equipment is the load of a modern workstation in use, the output of the occupants that of seated light office work (1.2 met, about 70 W/m<sup>2</sup> of body surface),
and the lighting power corresponds to {n(160 / rm['floor_m2'], 1)} W/m<sup>2</sup> of floor. The resulting total of {n(rm['gains_W_per_m2_design'], 1)} W/m<sup>2</sup> of floor is of the order of the internal gains commonly assumed for offices.
Because radiation is not modelled, all heat is given to the air by convection. In reality a considerable part of the heat from occupants (about half of their sensible heat), luminaires and equipment is first radiated to the room surfaces.
The consequences are discussed in [[sec:disc_rad]].""")

# ------------------------------------------------------------------------------------------------ 3.2
H(2, "m_bc", "Boundary conditions")
P(f"""[[tab:bc]] lists the boundary conditions. The temperatures of the inner surfaces of the envelope are not prescribed. At the window and at the other room surfaces, the heat flux into the room follows from a balance between
the heat that the air brings to the surface and the heat that the construction conducts away, represented by a heat transfer coefficient <i>h</i> to the outdoor air (window) or to the neighbouring rooms (other surfaces).
These coefficients, 4.4 and 1.5 W/(m<sup>2</sup> K), stand for everything between the inner surface and the outside, that is the resistance <i>R</i><sub>b</sub> of Eq. [[eq:U]].
The inner surface film, <i>R</i><sub>si</sub>, is deliberately not included, because it is the CFD model that has to provide the convective heat exchange at the inner surface. With these coefficients, and with the standard inner film of
{n(fl['Rsi'], 2)} m<sup>2</sup> K/W added, the window would have a U-value of {n(fl['window']['U_overall'], 2)} W/(m<sup>2</sup> K), which is typical of double glazing, and the other surfaces {n(fl['shell']['U_overall'], 2)} W/(m<sup>2</sup> K), which is typical of a moderately insulated wall to a heated neighbour.
The bodies, equipment and luminaires emit a fixed convective heat flux (W/m<sup>2</sup> of surface), and desks and cabinet are adiabatic.""")
TAB("bc", "Boundary conditions of the transient calculation.",
    ["Surface", "Velocity and pressure", "Temperature", "Turbulence"],
    [["Supply slot", "Velocity fixed: 0.28 m/s downwards and 0.28 m/s towards the window", "Fixed, 18 °C", "<i>k</i> = 6×10<sup>−4</sup> m<sup>2</sup>/s<sup>2</sup> (turbulence intensity 5 %), ω = 3.2 s<sup>−1</sup>"],
     ["Return opening", "Pressure fixed at 10<sup>5</sup> Pa; velocity zero gradient (outflow)", "Zero gradient for outflow; 20 °C for any backflow", "Zero gradient"],
     ["Window", "No slip (velocity zero)", f"Heat transfer coefficient 4.4 W/(m<sup>2</sup> K) to 0 °C", "Wall functions (see note)"],
     ["Walls, floor, ceiling", "No slip (velocity zero)", f"Heat transfer coefficient 1.5 W/(m<sup>2</sup> K) to 18 °C", "Wall functions (see note)"],
     ["Occupants", "No slip (velocity zero)", "Fixed convective heat flux, 42.57 W/m<sup>2</sup> (300 W in total)", "Wall functions (see note)"],
     ["Monitors and laptops", "No slip (velocity zero)", "Fixed convective heat flux, 137.72 W/m<sup>2</sup> (240 W in total)", "Wall functions (see note)"],
     ["Luminaires", "No slip (velocity zero)", "Fixed convective heat flux, 111.28 W/m<sup>2</sup> (160 W in total)", "Wall functions (see note)"],
     ["Desks, cabinet", "No slip (velocity zero)", "Adiabatic", "Wall functions (see note)"]],
    "llll", [1.15, 1.6, 1.85, 1.85],
    note="Wall functions: nutkWallFunction (eddy viscosity), omegaWallFunction (binomial blending of the viscous and logarithmic values of ω), kqRWallFunction (turbulent kinetic energy) and compressible::alphatWallFunction (turbulent heat diffusivity). The coarse steady calculation used the same boundary conditions with heat fluxes of 44, 130 and 110 W/m² on occupants, equipment and luminaires (695 W in total); the fine steady calculation used fluxes adjusted so that the totals on its mesh are 300, 240 and 160 W.", size=8.3)

# ------------------------------------------------------------------------------------------------ 3.3
H(2, "m_mesh", "Computational meshes")
P(f"""The room was meshed with the snappyHexMesh utility of OpenFOAM. A regular background mesh of 100 mm cells (60 × 40 × 28 cells) was refined in steps, each step halving the cell size, towards the occupants, desks and equipment,
and in a box around the occupied zone, and was then fitted to the surfaces of the bodies. No prism layers were added at the walls. Two meshes were made ([[tab:mesh]]).
The coarse mesh has {thou(675182)} cells. Cells of 12.5 mm cover the bodies, desks and equipment, and cells of 50 mm the rest of the occupied zone ([[fig:mesh]]).
The fine mesh has {thou(1656338)} cells. It halves the cell size on the bodies (6.25 mm) and resolves the supply slot with eight cells across its width instead of one,
which tests whether the coarse resolution of the jet origin is responsible for the unsteadiness described in [[sec:vv_office]].""")
TAB("mesh", "Properties of the two computational meshes.",
    ["Property", "Coarse mesh", "Fine mesh"],
    [["Number of cells", thou(675182), thou(1656338)],
     ["Cell size: background / occupied zone", "100 mm / 50 mm", "100 mm / 50 mm"],
     ["Cell size: bodies / desks and equipment", "12.5 mm / 12.5 mm", "6.25 mm / 12.5 mm"],
     ["Cell size: supply slot", "100 mm (one cell across the slot, 30 faces)", "12.5 mm (eight cells across, 1920 faces)"],
     ["Cell size: return opening and luminaires", "100 mm", "12.5 mm"],
     ["Cell size: window, jet region, plumes", "100 mm at the window; no refinement of the jet above the occupied zone", "25 mm in a band along the window, in a cone below the supply slot and in plumes above the bodies"],
     ["Maximum / average non-orthogonality", "39.2° / 8.8°", "39.2° / 7.6°"],
     ["Maximum skewness / aspect ratio", "1.10 / 3.48", "1.10 / 3.66"],
     ["Mesh checks (checkMesh)", "passed", "passed"]],
    "lrr", [2.4, 2.1, 2.1], note=f"Non-orthogonality is the angle between the line that joins two cell centres and the normal of the face between them; large angles reduce the accuracy of gradients. Both meshes consist mostly of hexahedral cells ({pc(600197 / 675182)} % and {pc(1523592 / 1656338)} %).")
FIG("mesh", "f_mesh.png", "Coarse mesh in the section <i>x</i> = 1.7 m through seat 1 and seat 3, with a close-up of a head and torso. The cells are refined from 100 mm in the background to 12.5 mm at the bodies.", 0.96)

# ------------------------------------------------------------------------------------------------ 3.4
H(2, "m_num", "Numerical method")
P(f"""Air is modelled as an ideal gas with constant specific heat capacity (1005 J/(kg K)), constant dynamic viscosity (1.8×10<sup>−5</sup> Pa s) and a Prandtl number of 0.71. The reference pressure is 10<sup>5</sup> Pa and gravity acts in the negative <i>z</i> direction.
The density depends on temperature and pressure, so that buoyancy is included without the Boussinesq approximation (which assumes that density varies only in the buoyancy term).
The solvers are buoyantSimpleFoam for steady and buoyantPimpleFoam for transient calculations. Both solve Eqs. [[eq:cont]] to [[eq:energy]] with the finite-volume method and use the pressure variable
<i>p</i><sub>rgh</sub>, the pressure minus the hydrostatic part, to treat buoyancy robustly. [[tab:num]] gives the main settings.""")
TAB("num", "Numerical settings of the steady and transient calculations.",
    ["Setting", "Steady (buoyantSimpleFoam)", "Transient (buoyantPimpleFoam)"],
    [["Time discretisation", "Steady state", "Implicit Euler (first order)"],
     ["Convection of velocity", "Second order, linear-upwind", "Second order, linear-upwind"],
     ["Convection of enthalpy, <i>k</i>, ω", "First order, upwind", "First order, upwind"],
     ["Gradients, diffusion", "Linear, with non-orthogonal correction", "Linear, with non-orthogonal correction"],
     ["Pressure–velocity coupling", "SIMPLE algorithm; under-relaxation: <i>p</i><sub>rgh</sub> 0.7, velocity 0.3, enthalpy 0.3, <i>k</i> and ω 0.5", "PIMPLE algorithm; 2 outer iterations and 2 pressure corrections per time step"],
     ["Time step", "–", f"Adjusted to a maximum Courant number of 1.5 (largest step 0.1 s); actual {n(s1['dt_min'], 3)}–{n(s2['dt_max'], 3)} s, mean {n(s1['dt_mean'], 3)} s"],
     ["Convergence criterion", "Residuals below 10<sup>−4</sup> (not reached, see [[sec:vv_office]])", "Not applicable"]],
    "lll", [1.7, 2.35, 2.35], note="The Courant number measures how many cells a fluid particle crosses in one time step; implicit methods tolerate values above 1 but with reduced accuracy in time.")
P("""First-order upwind convection of enthalpy and turbulence quantities is robust but adds numerical diffusion, which smears sharp temperature and turbulence gradients. This is an accepted compromise here, and its effect
is assessed through the benchmark ([[sec:vv]]) and the mesh comparison ([[sec:vv_office]]).""")

# ------------------------------------------------------------------------------------------------ 3.5
H(2, "m_runs", "Simulation strategy and computing cost")
P(f"""Three office calculations were made on 6 processor cores of one workstation ([[tab:runs]]). A steady calculation on the coarse mesh ran for 3000 iterations. It did not converge to a steady state: the final initial residuals were
{sci(min(rsc['Ux'], rsc['Uy'], rsc['Uz']), 1)} to {sci(max(rsc['Ux'], rsc['Uy'], rsc['Uz']), 1)} for velocity, {sci(rsc['h'], 1)} for enthalpy and {sci(rsc['p_rgh'], 1)} for <i>p</i><sub>rgh</sub>, against a criterion of 10<sup>−4</sup>, and they had stopped decreasing.
The fine mesh gave the same behaviour: after 1500 iterations the residuals were {sci(min(rsf['Ux'], rsf['Uy'], rsf['Uz']), 1)} to {sci(max(rsf['Ux'], rsf['Uy'], rsf['Uz']), 1)} for velocity and {sci(rsf['p_rgh'], 1)} for <i>p</i><sub>rgh</sub>, and they had stayed within the same band for 500 iterations.
Residuals that persist at this level indicate that the flow is physically unsteady, as the transient calculation confirms ([[sec:res_unsteady]]), and that the model has no steady-state solution. The steady results are therefore used only
to initialise the transient calculation and for the comparison of meshes in [[sec:vv_office]].""")
P(f"""The transient calculation was initialised with the field of the coarse steady run at iteration 3000 (cell-by-cell identical; the difference in temperature is below 10<sup>−5</sup> K). This field has an occupied-zone temperature of {n(sc['T_occ_zone_C'], 1)} °C and corresponds to a heat load of {n(sc['gains'], 0)} W ({n(sc['occupants'], 0)}, {n(sc['equipment'], 0)} and {n(sc['lights'], 0)} W from occupants, equipment and luminaires),
whereas the transient calculation uses the calibrated loads of 300, 240 and 160 W. The flow was then computed for 135 s of physical time, with fields written every 2 s up to 120 s and every 0.2 s from 120 to 135 s (76 frames).
The first 120 s allow the flow field to adapt to the unsteady regime. All office results in [[sec:results]] are averages over the last 15 s unless stated otherwise.
The run is short compared with the nominal time constant of the room ({n(rm['tau_nominal_min'], 1)} min), so the room is not in thermal equilibrium; its air is still warming at {n(tr['dTdt_K_per_h'], 1)} K per hour.
This is a limitation of the study. It also has a useful side: the storage of heat in the air, which is absent from a steady state, can be quantified and used to test the energy balance.""")
TAB("runs", "Calculations used in this report.",
    ["Calculation", "Mesh (cells)", "Extent", "Wall-clock time", "Purpose"],
    [["Steady, coarse", thou(675182), "3000 iterations", f"{n(ex['wall_steady_coarse_s'] / 3600, 1)} h", "Initial field; comparison of meshes"],
     ["Steady, fine", thou(1656338), "1500 iterations", f"{n(ex['wall_steady_fine_s'] / 3600, 1)} h", "Test of the influence of mesh resolution"],
     ["Transient, coarse", thou(675182), f"0–120 s ({thou(s1['steps'])} steps) and 120–135 s ({thou(s2['steps'])} steps)", f"{n(wall_tr / 3600, 1)} h", "Main results"],
     ["Benchmark (2-D), 3 meshes", "4,400; 17,600; 70,400", "1108, 3596 and 7215 iterations", f"{n(ex['nielsen_runs']['coarse']['wall_s'], 0)} s, {n(ex['nielsen_runs']['medium']['wall_s'], 0)} s, {n(ex['nielsen_runs']['fine']['wall_s'] / 60, 0)} min (1 core)", "Verification and validation"]],
    "lrlrl", [1.5, 1.05, 1.85, 1.2, 1.7], note="The transient run was computed on 6 cores. A transient calculation on the fine mesh was prepared but not run.")

# ------------------------------------------------------------------------------------------------ 3.6
H(2, "m_post", "Post-processing and comfort evaluation")
P(f"""<b>Averaging.</b> Time averages are taken over the 76 frames of 120 to 135 s. Statistics on sampled planes are area-weighted: each triangle of the sampled surface contributes in proportion to its area. Unless stated otherwise,
the occupied region of a plane is the rectangle <i>x</i> = 0.5 to 5.5 m, <i>y</i> = 0.5 to 3.5 m, at least 0.5 m from the walls.""")
P(f"""<b>Zones, planes, lines and points.</b> The occupied zone is the box 0.5 m to 5.5 m in <i>x</i>, 0.5 m to 3.5 m in <i>y</i> and 0.1 m to 1.7 m in <i>z</i> (volume-averaged values). Around each seat a box of 1.2 m × 1.5 m × 1.6 m is used for per-occupant averages
(seat 1: <i>x</i> = 1.1 to 2.3 m, <i>y</i> = 0.5 to 2.0 m; seat 2: <i>x</i> = 3.6 to 4.8 m, <i>y</i> = 0.5 to 2.0 m; seats 3 and 4 the same in <i>x</i> and <i>y</i> = 2.1 to 3.6 m).
Horizontal planes were sampled at <i>z</i> = 1.1 m (head and torso of a seated person) and <i>z</i> = 0.1 m (ankles), and vertical planes at <i>x</i> = 1.7 m, <i>x</i> = 3.0 m and <i>y</i> = 1.0 m.
Four vertical lines, 0.45 m to the side of each occupant (<i>x</i> = 2.15 m for seats 1 and 3 and 4.65 m for seats 2 and 4, at the <i>y</i> position of the seat), give the vertical profile between <i>z</i> = 0.05 m and 2.7 m.
Four points 0.25 m in front of each face (<i>z</i> = 1.25 m) represent the breathing zone, and four lines near the window give the conditions at the glass: one vertical line 0.1 m from it and three horizontal lines at heights of 0.15, 0.5 and 0.88 m that run from <i>y</i> = 3.0 m to the glass.""")
P(f"""<b>Comfort quantities.</b> PMV, PPD and the operative temperature were evaluated with the comfort function of OpenFOAM. It applies the method of ISO 7730 with a clothing insulation of 1.0 clo (a typical indoor winter outfit),
a metabolic rate of 1.2 met, no external work and a relative humidity of 40 %. The relative humidity is an assumption, because humidity is not simulated. The function uses one mean radiant temperature for the whole room, the area-weighted mean of the temperatures
of the wall patches ({n(Tr_room, 2)} °C in the transient run). It therefore cannot represent local differences in radiant temperature, such as the cooling effect of the window on a nearby seat. This effect is estimated separately in [[sec:disc_rad]].
The function also returns a draught rating, but it does not contain the turbulence term of Eq. [[eq:dr]]: its source code evaluates the turbulence intensity with an integer division (2/3 is zero in the programming language), and the stored values agree with the equation without the turbulence term to within 5 % at {pc(ex['builtin_dr_without_turbulence_term']['z11']['share_within_5pct'])} % (head height) and {pc(ex['builtin_dr_without_turbulence_term']['z01']['share_within_5pct'])} % (ankle height) of the sampled points where the speed exceeds 0.1 m/s.
Its ratings are therefore lower than those of the equation of ISO 7730 by the factor 1 + 4.7 <i>v</i> for Tu = 40 % (<i>v</i> in m/s), that is 1.5 at 0.1 m/s and 1.9 at 0.2 m/s.
The draught ratings in this report are recalculated with Eq. [[eq:dr]] from the time-mean speed and temperature with Tu = 40 %, the standard value for an unknown turbulence intensity
(the resolved fluctuations alone give {pc(min(ps[f"seat{i}_breathing"]["rel_intensity"] for i in (1, 2, 3, 4)))} to {pc(max(ps[f"seat{i}_breathing"]["rel_intensity"] for i in (1, 2, 3, 4)))} % of the mean speed at the breathing points, and the modelled turbulence is not included). Values from the built-in function are labelled as such.""")
P(f"""<b>Independent check of PMV.</b> The PMV algorithm of ISO 7730 was programmed independently in Python and compared with the output of the OpenFOAM function point by point on the plane <i>z</i> = 1.1 m at <i>t</i> = 135 s (1381 points):
the mean difference is 0.002, the mean absolute difference 0.003, the 95th percentile 0.011 and the largest difference 0.035 PMV units, with a correlation coefficient of 0.9993.
The independent code is used in [[sec:disc]] for sensitivity studies.""")
P("""<b>Head and ankle.</b> The vertical air temperature difference is taken between 1.1 m (head of a seated person) and 0.1 m (ankles), and draught is rated at the neck (1.1 m) and the ankles (0.1 m).""")

# ------------------------------------------------------------------------------------------------ 3.7
H(2, "m_ref", "Reference calculations from building physics")
P(f"""The CFD results are compared with calculations that rest only on the principles of [[sec:theory]] and on the model’s own coefficients.
(i) The expected inner surface temperatures and heat flows of the window and the other surfaces are calculated with Eq. [[eq:U]] with the standard film <i>R</i><sub>si</sub> = {n(fl['Rsi'], 2)} m<sup>2</sup> K/W and the model’s values of <i>R</i><sub>b</sub> (1/4.4 and 1/1.5 m<sup>2</sup> K/W),
using the occupied-zone temperature as the room temperature. (ii) The conductance of the envelope (<i>U</i> times area) is evaluated for the standard film and as delivered by the CFD model (heat flow divided by temperature difference).
(iii) Eq. [[eq:lumped]] gives the room temperature for each of these conductances, with the temperature difference δ between return air and room taken from the CFD result and with 700 W of gains.
(iv) The ventilation rate, the heating of fresh air and the outdoor temperature at which the supply air alone can no longer hold 21 °C are calculated for 84 L/s, for the requirement of EN 16798-1 and for the minimum of 4 L/s per person,
with an air density of 1.2 kg/m<sup>3</sup>, neighbouring rooms at 18 °C and no heat recovery. (v) The radiant temperature asymmetry and the shift of the mean radiant temperature caused by the window are calculated for each seat
by numerical integration of the view factor between a point at head height (1.1 m, 0.2 m in front of the occupant’s centre) and the window rectangle, with the other surfaces taken at 19.5 °C.
(vi) The downdraught at the window is compared with Eq. [[eq:heis]], using the occupied-zone temperature of the CFD as reference temperature and either the CFD surface temperature of the window or the temperature calculated with the standard film.""")
