# -*- coding: utf-8 -*-
from rep_lib import *
from data import *

META.update(
    title="Airflow, Energy Balance and Thermal Comfort in a Mechanically Ventilated Four-Person Office: A CFD Study with Benchmark Verification",
    short_title="Airflow, energy balance and thermal comfort in a ventilated office",
    date="22 December 2026",
    subject="Computational fluid dynamics of a ventilated office, interpreted with building-physics principles",
    keywords=["computational fluid dynamics", "indoor airflow", "thermal comfort", "energy balance", "mechanical ventilation", "building physics", "OpenFOAM", "verification"])

# ------------------------------------------------------------------------------------------------ references (only sources that were checked)
REF("iso7730", "ISO 7730:2005. <i>Ergonomics of the thermal environment – Analytical determination and interpretation of thermal comfort using calculation of the PMV and PPD indices and local thermal comfort criteria.</i> International Organization for Standardization, Geneva, 2005.")
REF("en16798", "EN 16798-1:2019. <i>Energy performance of buildings – Ventilation for buildings – Part 1: Indoor environmental input parameters for design and assessment of energy performance of buildings addressing indoor air quality, thermal environment, lighting and acoustics – Module M1-6.</i> European Committee for Standardization, Brussels, 2019.")
REF("iso6946", "ISO 6946:2017. <i>Building components and building elements – Thermal resistance and thermal transmittance – Calculation methods.</i> International Organization for Standardization, Geneva, 2017.")
REF("fanger", "Fanger, P. O. (1970). <i>Thermal Comfort: Analysis and Applications in Environmental Engineering.</i> Danish Technical Press, Copenhagen.")
REF("menter", "Menter, F. R. (1994). Two-equation eddy-viscosity turbulence models for engineering applications. <i>AIAA Journal</i>, 32(8), 1598–1605. https://doi.org/10.2514/3.12149")
REF("zhai", "Zhai, Z. J., Zhang, Z., Zhang, W. and Chen, Q. Y. (2007). Evaluation of various turbulence models in predicting airflow and turbulence in enclosed environments by CFD: Part 1 – Summary of prevalent turbulence models. <i>HVAC&R Research</i>, 13(6), 853–870.")
REF("nielsen1978", "Nielsen, P. V., Restivo, A. and Whitelaw, J. H. (1978). The velocity characteristics of ventilated rooms. <i>Journal of Fluids Engineering</i>, 100(3), 291–298. https://doi.org/10.1115/1.3448669")
REF("nielsen1990", "Nielsen, P. V. (1990). <i>Specification of a two-dimensional test case.</i> Department of Building Technology and Structural Engineering, Aalborg University, Denmark. ISSN 0902-7513 R9040 (International Energy Agency, Annex 20).")
REF("celik", "Celik, I. B., Ghia, U., Roache, P. J., Freitas, C. J., Coleman, H. and Raad, P. E. (2008). Procedure for estimation and reporting of uncertainty due to discretization in CFD applications. <i>Journal of Fluids Engineering</i>, 130(7), 078001. https://doi.org/10.1115/1.2960953")
REF("heiselberg", "Heiselberg, P. (1993). Draught risk from cold vertical surfaces. <i>Proceedings of Indoor Air '93, 6th International Conference on Indoor Air Quality and Climate</i>, Helsinki, July 1993. Aalborg University, Indoor Environmental Technology Paper No. 35, ISSN 0902-7513 R9338.")
REF("openfoam", "OpenCFD Ltd (ESI Group). <i>OpenFOAM v2406.</i> https://www.openfoam.com")

# ------------------------------------------------------------------------------------------------ abstract
m1, m2 = nm["x_H"], nm["x_2H"]
rmse_H = [gc["meshes"][m]["vert1"]["rmse_U"] for m in ("coarse", "medium", "fine")]
rmse_2H = [gc["meshes"][m]["vert2"]["rmse_U"] for m in ("coarse", "medium", "fine")]
ABSTRACT(f"""Ventilation must dilute pollutants, remove heat and keep people comfortable, and it consumes energy to do so. This report examines what a three-dimensional
computational fluid dynamics (CFD) model of a ventilated office can and cannot say about these tasks, and it tests the results against the basic principles of building physics.
The office measures 6 m × 4 m × 2.8 m and has four occupants, {rm['gains_W_design']:.0f} W of internal heat gains, a window facing outdoor air at 0 °C and 84 L/s of air supplied at 18 °C through a ceiling slot.
It was simulated with OpenFOAM v2406 and the k–ω SST turbulence model on meshes of 0.68 and 1.66 million cells, as steady-state calculations and as a 135-second transient calculation.
The numerical method was first verified on the two-dimensional ventilated-room benchmark of Nielsen: the root-mean-square error of the mean velocity is {n(min(rmse_2H), 2)}–{n(max(rmse_2H), 2)} of the inlet velocity two room heights from the inlet
and {n(min(rmse_H), 2)}–{n(max(rmse_H), 2)} at one room height, where the simulated jet is thinner and faster than the measured one, whatever the mesh.
In the office, the transient heat balance closes to within {n(tr['unaccounted'], 1)} W ({n(tr['unaccounted_pct_of_net'], 2)} % of the net heat flow) once the {n(tr['storage'], 0)} W needed to warm the room air ({n(tr['dTdt_K_per_h'], 1)} K per hour) is counted,
whereas the steady-state solutions leave {n(sc['unaccounted_pct_of_net'], 0)} % and {n(sf['unaccounted_pct_of_net'], 0)} % of the net heat flow unaccounted for, because the flow is unsteady.
In the occupied zone the mean predicted mean vote (PMV) is {n(zv('occupied', 'PMV'), 2)}, which corresponds to {n(zv('occupied', 'PPD'), 1)} % of people dissatisfied; draught ratings at the neck beside the four occupants are
{n(min(h['DR_1p1'] for h in ha.values()), 0)}–{n(max(h['DR_1p1'] for h in ha.values()), 0)} %, and the temperature difference between head and ankles is {n(min(h['dT'] for h in ha.values()), 1)}–{n(max(h['dT'] for h in ha.values()), 1)} K.
The critical analysis shows that the model exchanges heat at surfaces by convection only. As a result, the window surface is at {n(fl['window']['Tsi_cfd_C'], 1)} °C instead of about {n(fl['window']['Tsi_expected_C'], 0)} °C,
the heat loss through the envelope is about half of the value obtained with standard surface resistances, and a whole-room balance with the conductances delivered by the model settles at {n(lp['model_equivalent']['T_room'], 1)} °C,
whereas the same balance with standard surface resistances settles at {n(lp['standard']['T_room'], 1)} °C. With standard surface resistances the PMV is {n(lp['standard']['PMV_uniform'], 2)}, which is Category B but not Category A of ISO 7730.
The supplied air flow is {n(en['design_over_cat2'], 1)} times the requirement of EN 16798-1 for Category II, and heating it from 0 °C would take {n(bp['fresh_air_heating_W']['as_modelled_84_L_s_0C_to_18C'] / 1000, 1)} to {n(vo['design_84']['fresh_air_heating_W'] / 1000, 1)} kW,
compared with {n(rm['gains_W_design'] / 1000, 1)} kW of internal gains. The CFD model gives a reliable picture of the flow pattern and of local variations in the room;
absolute temperatures, heat transfer at surfaces and energy demand require radiation to be included in the model.""")
KEYWORDS(META["keywords"])
CONTENTS()

# ------------------------------------------------------------------------------------------------ nomenclature
NOMEN(
    symbols=[
        ["<i>A</i>", "area", "m<sup>2</sup>"], ["<i>A</i><sub>f</sub>", "floor area", "m<sup>2</sup>"], ["Ar", "Archimedes number", "–"], ["<i>b</i>", "height of the supply slot", "m"],
        ["<i>C</i>", "ventilation heat-capacity flow, <i>ṁ c</i><sub>p</sub>", "W/K"], ["<i>c</i><sub>p</sub>", "specific heat capacity of air at constant pressure", "J/(kg K)"],
        ["DR", "draught rating", "%"], ["<i>F</i>", "view factor", "–"], ["<i>g</i>", "gravitational acceleration", "m/s<sup>2</sup>"],
        ["<i>h</i>", "height of the inlet slot in the benchmark", "m"], ["<i>H</i>", "room height in the benchmark", "m"], ["<i>H</i><sub>s</sub>", "height of a cold surface", "m"],
        ["<i>h</i><sub>c</sub>, <i>h</i><sub>r</sub>, <i>h</i><sub>i</sub>", "convective, radiative and total heat transfer coefficient at an inner surface", "W/(m<sup>2</sup> K)"],
        ["<i>h</i><sub>s</sub>", "specific sensible enthalpy", "J/kg"], ["<i>k</i>", "turbulent kinetic energy", "m<sup>2</sup>/s<sup>2</sup>"], ["<i>L</i>", "thermal load on the human body", "W/m<sup>2</sup>"],
        ["<i>M</i>", "metabolic rate per unit body surface", "W/m<sup>2</sup>"], ["<i>m</i><sub>air</sub>", "mass of air in the room", "kg"], ["<i>ṁ</i>", "mass flow rate", "kg/s"],
        ["<i>n</i><sub>p</sub>", "number of people", "–"], ["PD", "percentage of people dissatisfied (local discomfort)", "%"], ["<i>q</i>", "volume flow rate of supply air", "L/s"],
        ["<i>q</i><sub>p</sub>, <i>q</i><sub>B</sub>", "ventilation rate per person, per square metre of floor", "L/s, L/(s m<sup>2</sup>)"], ["<i>R</i><sub>si</sub>", "thermal resistance of the inner surface film", "m<sup>2</sup> K/W"],
        ["<i>R</i><sub>b</sub>", "thermal resistance between the inner surface and the outdoors or the neighbouring room", "m<sup>2</sup> K/W"], ["Re", "Reynolds number", "–"],
        ["<i>T</i><sub>a</sub>, <i>T</i><sub>r</sub>, <i>T</i><sub>op</sub>", "air, mean radiant and operative temperature", "°C"], ["<i>T</i><sub>sup</sub>, <i>T</i><sub>ret</sub>, <i>T</i><sub>out</sub>", "supply, return and outdoor air temperature", "°C"],
        ["<i>T</i><sub>vol</sub>", "volume-mean air temperature of the room", "K or °C"], ["Tu", "turbulence intensity", "%"], ["<i>U</i>", "thermal transmittance (U-value)", "W/(m<sup>2</sup> K)"],
        ["<i>u</i>, <i>ū</i>, <i>u</i>′", "velocity; time-mean streamwise velocity in the benchmark; root-mean-square fluctuation", "m/s"], ["<i>u</i><sub>0</sub>", "inlet velocity", "m/s"],
        ["<i>v</i>", "air speed", "m/s"], ["<i>V</i>", "room volume", "m<sup>3</sup>"], ["<i>y</i><sup>+</sup>", "dimensionless wall distance", "–"],
        ["Δ<i>t</i><sub>v</sub>", "vertical air temperature difference between head and ankles", "K"], ["Δ<i>t</i><sub>pr</sub>", "radiant temperature asymmetry", "K"],
        ["α", "thermal diffusivity (<i>α</i><sub>t</sub>: turbulent part)", "m<sup>2</sup>/s"], ["β", "thermal expansion coefficient of air, 1/<i>T</i>", "1/K"],
        ["δ", "return-air temperature minus mean temperature of the occupied zone", "K"], ["ε", "emissivity of a surface", "–"], ["ε<sub>T</sub>", "temperature effectiveness of the ventilation", "–"],
        ["μ", "dynamic viscosity (<i>μ</i><sub>t</sub>: turbulent part)", "Pa s"], ["ν", "kinematic viscosity", "m<sup>2</sup>/s"], ["ρ", "density", "kg/m<sup>3</sup>"],
        ["σ", "Stefan–Boltzmann constant, 5.67 × 10<sup>−8</sup>", "W/(m<sup>2</sup> K<sup>4</sup>)"], ["τ", "time constant", "s or min"],
        ["Φ", "heat flow rate; subscripts g: internal gains, w: window, f: fabric (walls, floor, ceiling), v: ventilation, s: storage in the air, h: heating", "W"],
        ["ω", "specific dissipation rate of turbulence", "1/s"]],
    abbreviations=[
        ["ACH", "air changes per hour"], ["CFD", "computational fluid dynamics"], ["clo", "unit of clothing insulation, 1 clo = 0.155 m<sup>2</sup> K/W"],
        ["EN", "European Standard"], ["GCI", "grid convergence index"], ["IEA", "International Energy Agency"], ["ISO", "International Organization for Standardization"],
        ["LDA", "laser-Doppler anemometry"], ["met", "unit of metabolic rate, 1 met = 58.2 W/m<sup>2</sup> of body surface"], ["PMV", "predicted mean vote"],
        ["PPD", "predicted percentage of dissatisfied"], ["RANS", "Reynolds-averaged Navier–Stokes (time-averaged flow equations)"], ["RMSE", "root-mean-square error"],
        ["SST", "shear-stress transport"]])
