# -*- coding: utf-8 -*-
from rep_lib import *
from data import *

# ============================================================================================ 1 INTRODUCTION
H(1, "intro", "Introduction")
H(2, "background", "Background and motivation")
P("""A ventilated office has three tasks at the same time. It must supply enough outdoor air to dilute the pollutants released by people, furnishings and equipment.
It must carry away the heat released by people, computers and lighting. And it must create a thermal environment in which the occupants feel comfortable.
Each task costs energy, because the supplied air usually has to be heated or cooled before it enters the room and has to be moved by fans.
Building physics, the engineering science of heat, air and moisture transport in buildings, describes these tasks with simple models in which the room air is assumed to be at one uniform temperature (a “well-mixed” room).
Such models are indispensable for design and for energy calculations, but they cannot describe what an occupant actually experiences: a cool current of air along the floor, a warm layer below the ceiling,
or a jet of supply air that falls onto a desk.""")
P("""Computational fluid dynamics (CFD) solves the equations of fluid motion and heat transfer numerically on a mesh of small cells that fills the room, and can therefore resolve these local conditions.
CFD results are, however, only as reliable as the physical model, the numerical method and the boundary conditions behind them. A simulation can produce convincing maps of air speed and temperature
and still violate the heat balance of the room, or deliver surface temperatures that differ from those that standard building-physics values would give.
Testing a CFD result against the principles of energy conservation and heat transfer is therefore as important as producing it.""")
P("""This report treats a three-dimensional CFD model of a mechanically ventilated four-person office as a case study in using the two disciplines together.
The model was built with the open-source software OpenFOAM [@openfoam]. It contains the main features of a real office: a supply slot and a return opening in the ceiling,
four workstations with seated occupants, desks, computers and luminaires, a cabinet, and a window facing cold outdoor air. It was run to steady state and as a time-dependent (transient) calculation.""")

H(2, "aim", "Aim and objectives")
P("""The aim of this report is to establish what a CFD simulation of a mechanically ventilated office can reliably say about airflow, energy and thermal comfort,
by testing it against a published benchmark and against the principles of building physics. The objectives are:""")
OL(["to build and document a realistic three-dimensional CFD model of a mechanically ventilated office with internal heat gains and a cold window;",
    "to verify the numerical method on a published benchmark with laser-Doppler measurements, and to separate the error caused by the mesh from the error caused by the physical model;",
    "to check whether the simulated heat balance of the room closes, and to explain any residual;",
    "to evaluate airflow, temperature distribution, draught and thermal comfort in the occupied zone with the criteria of ISO 7730 [@iso7730];",
    "to compare the heat transfer at the room surfaces, the ventilation rate and the energy demand with the values that building-physics principles and standards give, and to assess how any differences change the conclusions;",
    "to state which conclusions the evidence supports and which further work is required."],
   labels=["O1", "O2", "O3", "O4", "O5", "O6"])

H(2, "scope", "Scope and approach")
P("""The study concerns one room with a fixed ventilation rate, fixed internal heat gains and a fixed outdoor temperature of 0 °C. No measurements in this office were available.
The office results are therefore assessed by three kinds of evidence: comparison with laser-Doppler measurements in a published two-dimensional test case (the numerical method only, [[sec:vv]]);
internal consistency, that is conservation of mass and energy, mesh sensitivity and convergence; and comparison with theory, standards and simple engineering models ([[sec:disc]]).
Moisture, carbon dioxide and other pollutants, daylight and solar radiation, and thermal radiation between surfaces are not modelled. The absence of thermal radiation turns out to be the most important limitation and is analysed in detail.""")

H(2, "structure", "Structure of the report")
P("""[[sec:theory]] summarises the principles that are used to analyse the results: the energy balance of a ventilated room, heat transfer at the envelope, thermal comfort, ventilation requirements and the equations solved by the CFD model.
[[sec:methods]] describes the office model, the meshes, the numerical method and the post-processing. [[sec:vv]] presents the verification and validation work.
[[sec:results]] reports the results for the office. [[sec:disc]] discusses them critically with the principles of [[sec:theory]]. [[sec:limits]], [[sec:conclusions]] and [[sec:future]] give the limitations, the conclusions and the recommendations for further work.
[[sec:repro]] lists the files, software and computing cost needed to reproduce the results.""")

# ============================================================================================ 2 THEORY
H(1, "theory", "Theory and principles used in the analysis")
P("""This section collects the physical principles that are used later to judge the CFD results. Every symbol is explained where it first appears and again in the nomenclature at the beginning of the report.""")

H(2, "th_balance", "Energy balance of a ventilated room")
P("""The room is treated as a control volume with one supply opening and one return opening. In steady operation, the heat released inside it (the internal gains Φ<sub>g</sub>, in watts)
leaves by three paths: through the window (Φ<sub>w</sub>), through the opaque envelope, that is walls, floor and ceiling, called the fabric (Φ<sub>f</sub>), and with the extracted air (Φ<sub>v</sub>).
When the room is not yet in equilibrium, the room air also stores heat (Φ<sub>s</sub>). With heat losses counted as positive, the balance is""")
EQ("balance", r"\Phi_{\mathrm{g}} = \Phi_{\mathrm{w}} + \Phi_{\mathrm{f}} + \Phi_{\mathrm{v}} + \Phi_{\mathrm{s}}")
P("""The ventilation term is the sensible heat (heat that changes the temperature) carried away by the air as it is warmed from the supply temperature <i>T</i><sub>sup</sub> to the return temperature <i>T</i><sub>ret</sub>,
and the storage term is the heat needed to raise the temperature of the air in the room:""")
EQ("vent", r"\Phi_{\mathrm{v}} = \dot{m}_{\mathrm{in}}\,c_{p}\,\left(T_{\mathrm{ret}} - T_{\mathrm{sup}}\right)")
EQ("storage", r"\Phi_{\mathrm{s}} = m_{\mathrm{air}}\,c_{p}\,\frac{\mathrm{d}T_{\mathrm{vol}}}{\mathrm{d}t}")
P("""Here <i>ṁ</i><sub>in</sub> is the mass flow rate of supply air, <i>c</i><sub>p</sub> = 1005 J/(kg K) the specific heat capacity of air, <i>m</i><sub>air</sub> the mass of air in the room and <i>T</i><sub>vol</sub> its volume-mean temperature.""")
P("""For air that is free to leave the room, the balance contains one more effect that is easily overlooked. The return opening is held at a constant pressure, so when the room air warms it expands and part of it must leave.
For an ideal gas at constant pressure, the mass in a fixed volume is inversely proportional to the absolute temperature, so the outflow exceeds the inflow by""")
EQ("expansion", r"\dot{m}_{\mathrm{out}} - \dot{m}_{\mathrm{in}} = \frac{m_{\mathrm{air}}}{T_{\mathrm{vol}}}\,\frac{\mathrm{d}T_{\mathrm{vol}}}{\mathrm{d}t}")
P("""The enthalpy carried by this surplus mass is equal to the storage term of Eq. [[eq:storage]]:""")
EQ("enthalpy", r"\left(\dot{m}_{\mathrm{out}} - \dot{m}_{\mathrm{in}}\right) c_{p}\,T_{\mathrm{vol}} = m_{\mathrm{air}}\,c_{p}\,\frac{\mathrm{d}T_{\mathrm{vol}}}{\mathrm{d}t} = \Phi_{\mathrm{s}}")
P("""In other words, “heat stored in the room air” appears in a complete energy balance as extra air leaving the room. The balance can therefore also be written with the absolute enthalpies at the two openings, without a storage term:""")
EQ("absolute", r"\dot{m}_{\mathrm{out}}\,c_{p}\,T_{\mathrm{ret}} - \dot{m}_{\mathrm{in}}\,c_{p}\,T_{\mathrm{sup}} = \Phi_{\mathrm{g}} - \Phi_{\mathrm{w}} - \Phi_{\mathrm{f}}")
P("""Equations [[eq:balance]] to [[eq:storage]] are used in this report to present the balance, because they correspond to the way building-physics calculations are organised, and Eq. [[eq:absolute]] is used as an independent check.""")
P("""Two time scales describe how quickly a ventilated room responds. The air change rate (ACH) is the supply volume flow divided by the room volume, expressed per hour, and its inverse, the nominal time constant τ = <i>V</i>/<i>q</i>,
is the time in which a volume of air equal to the room volume passes through the room. A well-mixed room approaches a new equilibrium after a change in load or supply temperature with a time scale of this order,
so a simulation much shorter than τ cannot have reached equilibrium.""")

H(2, "th_envelope", "Heat transfer at the envelope: surface films and thermal transmittance")
P("""Heat moves between room air and a surface by convection (air flowing along the surface) and by thermal radiation (exchange with all other surfaces that can be seen from the surface).
Building-physics practice combines both in one surface film resistance <i>R</i><sub>si</sub> on the inner side, the inverse of an inner heat transfer coefficient <i>h</i><sub>i</sub>,
and expresses the heat flow through a building component as""")
EQ("U", r"\Phi = U\,A\,\left(T_{\mathrm{i}} - T_{\mathrm{o}}\right), \qquad U = \frac{1}{R_{\mathrm{si}} + R_{\mathrm{b}}}")
P(f"""where <i>A</i> is the area, <i>T</i><sub>i</sub> the room temperature, <i>T</i><sub>o</sub> the outdoor (or neighbouring-room) temperature, <i>U</i> the thermal transmittance (U-value) and <i>R</i><sub>b</sub> the sum of all resistances
between the inner surface and the outdoor air, including the outer film. ISO 6946 [@iso6946] gives <i>R</i><sub>si</sub> = {n(fl['Rsi'], 2)} m<sup>2</sup> K/W for horizontal heat flow (0.10 for upward and 0.17 for downward flow),
which corresponds to <i>h</i><sub>i</sub> = {n(fl['h_inside_total'], 1)} W/(m<sup>2</sup> K). This coefficient is the sum of a convective and a radiative part:""")
EQ("films", r"\frac{1}{R_{\mathrm{si}}} = h_{\mathrm{i}} = h_{\mathrm{c}} + h_{\mathrm{r}}, \qquad h_{\mathrm{r}} = 4\,\varepsilon\,\sigma\,T_{\mathrm{m}}^{3}")
P(f"""where ε is the emissivity of the surface, σ the Stefan–Boltzmann constant and <i>T</i><sub>m</sub> the mean absolute temperature of the surface and its surroundings.
For ε = 0.9 and <i>T</i><sub>m</sub> = 20 °C the radiative part is <i>h</i><sub>r</sub> = {n(fl['h_r'], 1)} W/(m<sup>2</sup> K), so that the convective part of the standard coefficient is {n(fl['h_c_equivalent'], 1)} W/(m<sup>2</sup> K).
About {pc(fl['radiative_share'])} % of the heat exchange at an inner surface at room temperature is therefore radiative. A CFD model without a radiation model, as used here, can represent only the convective part.""")

H(2, "th_radiation", "Mean radiant temperature and operative temperature")
P("""A person exchanges heat with the room by convection to the air and by radiation to the surrounding surfaces. The mean radiant temperature <i>T</i><sub>r</sub> is the uniform surface temperature of an imaginary enclosure
that would give the same radiant heat exchange as the real surroundings. It is calculated from the absolute surface temperatures <i>T</i><sub>i</sub> and the view factors <i>F</i><sub>i</sub>,
the fractions of the person’s field of view that each surface fills. The operative temperature <i>T</i><sub>op</sub> is the single temperature of a uniform enclosure in which the person would lose the same heat by convection and radiation as in the real environment:""")
EQ("op", r"T_{\mathrm{op}} = \frac{h_{\mathrm{c}}\,T_{\mathrm{a}} + h_{\mathrm{r}}\,T_{\mathrm{r}}}{h_{\mathrm{c}} + h_{\mathrm{r}}} \approx \frac{T_{\mathrm{a}} + T_{\mathrm{r}}}{2}, \qquad T_{\mathrm{r}}^{4} = \sum_{i} F_{i}\,T_{i}^{4}")
P("""The approximation by the simple average is usual for air speeds below about 0.2 m/s, where the convective and radiative coefficients at the body are of similar size.
The operative temperature expresses the combined effect of air and surfaces on a person and is the temperature in which requirements for the thermal environment of rooms are stated.""")

H(2, "th_jets", "Supply jets, buoyant plumes and cold downdraught")
P("""Air that enters through the supply slot forms a jet that entrains room air and slows down as it travels. If the supply air is colder than the room air, buoyancy bends the jet downwards. The relative importance of buoyancy and momentum is expressed by the Archimedes number""")
EQ("Ar", r"\mathrm{Ar} = \frac{g\,\beta\,\Delta T\,b}{u_{0}^{2}}")
P("""where <i>g</i> is the gravitational acceleration, β = 1/<i>T</i> the thermal expansion coefficient of air, Δ<i>T</i> the temperature difference between room and supply air, <i>b</i> the height of the supply slot and <i>u</i><sub>0</sub> the supply velocity.
A small value (Ar well below 1) means that the jet is dominated by its momentum, and a large value that it is dominated by buoyancy.""")
P("""Warm surfaces, such as the human body or a computer, heat the adjacent air, which rises as a buoyant plume. Cold surfaces, such as a window, cool the adjacent air, which sinks along the surface and then spreads over the floor as a cold current.
This downdraught is a frequent cause of discomfort near windows in winter. Heiselberg [@heiselberg] measured it in a full-scale test room (7 m × 6 m × 3 m) in which cooled panels covered one end wall (18 m<sup>2</sup>), without ventilation and without internal heat sources, so that the flow was two-dimensional.
He found that the maximum air speed at the foot of a cold vertical surface of height <i>H</i><sub>s</sub> follows""")
EQ("heis", r"u_{\mathrm{max}} = k\,\sqrt{H_{\mathrm{s}}\,\Delta t}")
P("""where Δ<i>t</i> is the temperature difference between the cold surface and the room air at the reference position in the occupied zone, and <i>k</i> = 0.055 m<sup>1/2</sup> K<sup>−1/2</sup> s<sup>−1</sup> fitted his measurements of the maximum speed in the occupied zone,
close to the surface and within 0.03 m of the floor (earlier studies gave values between 0.052 and 0.10). He also found that the air in the floor current is at most 33 % of Δ<i>t</i> colder than the room air.
The correlation describes a cooled wall that reaches the floor and spans the full width of the room, so it is used below as an order-of-magnitude reference, not as a prediction for a window of a different shape.""")

H(2, "th_comfort", "Thermal comfort and local discomfort")
P("""ISO 7730 [@iso7730] is based on the work of Fanger [@fanger]. It predicts thermal sensation from a heat balance of the human body. The predicted mean vote (PMV) is the mean vote of a large group of people on a seven-point sensation scale
from −3 (cold) through 0 (neutral) to +3 (hot):""")
EQ("pmv", r"\mathrm{PMV} = \left(0.303\,e^{-0.036\,M} + 0.028\right) L")
P("""where <i>M</i> is the metabolic rate per unit body surface and <i>L</i> the thermal load on the body, that is the difference between the heat the body produces and the heat it loses to the environment when it is held at the skin temperature
and sweat rate that correspond to comfort. The load depends on six quantities: metabolic rate, clothing insulation, air temperature, mean radiant temperature, air speed and humidity.
The predicted percentage of dissatisfied (PPD) is the share of people who would vote “too warm” or “too cool” (−3, −2, +2 or +3):""")
EQ("ppd", r"\mathrm{PPD} = 100 - 95\,\exp\left(-0.03353\,\mathrm{PMV}^{4} - 0.2179\,\mathrm{PMV}^{2}\right)")
P("""Even at a PMV of zero, 5 % of people are predicted to be dissatisfied, because individuals differ. ISO 7730 defines three categories of thermal environment. Category A requires PPD below 6 % (|PMV| ≤ 0.2),
Category B PPD below 10 % (|PMV| ≤ 0.5) and Category C PPD below 15 % (|PMV| ≤ 0.7).""")
P("""Overall sensation does not capture local discomfort. The standard therefore limits four local effects. Draught is expressed by the draught rating (DR), the percentage of people expected to be bothered by air movement at the neck or ankles:""")
EQ("dr", r"\mathrm{DR} = \left(34 - T_{\mathrm{a}}\right)\left(v - 0.05\right)^{0.62}\left(0.37\,v\,\mathrm{Tu} + 3.14\right)")
P("""with the air temperature <i>T</i><sub>a</sub> in °C, the mean air speed <i>v</i> in m/s (speeds below 0.05 m/s are set to 0.05 m/s) and the turbulence intensity Tu in per cent (the standard value of 40 % is used when it is unknown).
The equation is valid for air temperatures between 20 and 26 °C and speeds below 0.5 m/s. The category limits are DR < 10 % (A), < 20 % (B) and < 30 % (C).
A large vertical air temperature difference between head and ankles Δ<i>t</i><sub>v</sub> (warm air at the head, cold air at the feet) causes discomfort in a share of people given by""")
EQ("pdv", r"\mathrm{PD}_{\mathrm{v}} = \frac{100}{1 + \exp\left(5.76 - 0.856\,\Delta t_{\mathrm{v}}\right)}")
P(f"""where PD is the percentage of dissatisfied. For Δ<i>t</i><sub>v</sub> of 0.5, 0.9, 2, 3 and 4 K the equation gives {n(bp['draught_pd_vertical']['0.5'], 1)}, {n(bp['draught_pd_vertical']['0.9'], 1)}, {n(bp['draught_pd_vertical']['2.0'], 1)}, {n(bp['draught_pd_vertical']['3.0'], 1)} and {n(bp['draught_pd_vertical']['4.0'], 1)} %,
and the category limits are 3 % (A), 5 % (B) and 10 % (C). Warm or cold floors and radiant temperature asymmetry, the difference in radiant temperature between opposite sides of a person, are the other two local effects.
For a cool vertical surface such as a window, the percentage of dissatisfied due to the asymmetry Δ<i>t</i><sub>pr</sub> is""")
EQ("pdr", r"\mathrm{PD}_{\mathrm{r}} = \frac{100}{1 + \exp\left(6.61 - 0.345\,\Delta t_{\mathrm{pr}}\right)}")

H(2, "th_vent", "Ventilation requirements, effectiveness and the whole-room balance")
P("""EN 16798-1 [@en16798] gives design ventilation rates for non-residential rooms as the sum of a part for the occupants and a part for the emissions of the building and its furnishings:""")
EQ("qreq", r"q = n_{\mathrm{p}}\,q_{\mathrm{p}} + A_{\mathrm{f}}\,q_{\mathrm{B}}")
P(f"""where <i>n</i><sub>p</sub> is the number of people, <i>A</i><sub>f</sub> the floor area, <i>q</i><sub>p</sub> the rate per person and <i>q</i><sub>B</sub> the rate per square metre of floor.
For Category II, the normal level of expectation for new and renovated buildings, in a low-polluting building the default values are <i>q</i><sub>p</sub> = 7 L/s per person and <i>q</i><sub>B</sub> = 0.7 L/(s m<sup>2</sup>).
For four people in a room of {n(rm['floor_m2'], 0)} m<sup>2</sup> this gives {n(en['cat2_L_s'], 1)} L/s ({n(en['cat2_ach'], 1)} air changes per hour). The standard also requires that the total rate does not fall below 4 L/s per person, which is {n(en['health_floor_L_s'], 0)} L/s for this room.""")
P("""Heating the supplied outdoor air from the outdoor temperature <i>T</i><sub>out</sub> to the supply temperature requires""")
EQ("heat", r"\Phi_{\mathrm{h}} = \dot{m}\,c_{p}\,\left(T_{\mathrm{sup}} - T_{\mathrm{out}}\right)")
P("""which for a given supply temperature grows in proportion to the airflow. Heat recovery from the extracted air reduces this demand by the effectiveness of the heat exchanger.""")
P("""How well the ventilation removes heat from the occupied zone is expressed by the temperature effectiveness""")
EQ("eps", r"\varepsilon_{\mathrm{T}} = \frac{T_{\mathrm{ret}} - T_{\mathrm{sup}}}{T_{\mathrm{oz}} - T_{\mathrm{sup}}}")
P("""where <i>T</i><sub>oz</sub> is the mean temperature of the occupied zone. A value of 1 corresponds to perfect mixing. A value above 1 means that the extracted air is warmer than the air in the occupied zone,
so that the ventilation removes heat more effectively than a perfectly mixed system would. A value below 1 indicates that part of the supply air leaves before it has taken up heat (short-circuiting).""")
P("""The simplest building-physics model of the whole room, the lumped model, treats the room air as one node at one temperature and balances the heat flows of Eq. [[eq:balance]] in steady state. Writing <i>C</i> = <i>ṁ c</i><sub>p</sub> for the ventilation heat-capacity flow,
the room temperature is""")
EQ("lumped", r"T_{\mathrm{room}} = \frac{\Phi_{\mathrm{g}} + C\,\left(T_{\mathrm{sup}} - \delta\right) + U_{\mathrm{w}}A_{\mathrm{w}}\,T_{\mathrm{out}} + U_{\mathrm{f}}A_{\mathrm{f}}\,T_{\mathrm{nb}}}{C + U_{\mathrm{w}}A_{\mathrm{w}} + U_{\mathrm{f}}A_{\mathrm{f}}}")
P("""where <i>U</i><sub>w</sub><i>A</i><sub>w</sub> and <i>U</i><sub>f</sub><i>A</i><sub>f</sub> are the conductances (U-value times area) of the window and of the other room surfaces, <i>T</i><sub>nb</sub> is the temperature of the neighbouring rooms,
and δ = <i>T</i><sub>ret</sub> − <i>T</i><sub>room</sub> is the amount by which the extracted air is warmer than the room temperature. The lumped model contains no flow detail, but it forces the energy balance to close.
It therefore provides an independent estimate of the room temperature to which a CFD result can be compared.""")

H(2, "th_cfd", "Equations solved by the CFD model")
P("""In turbulent flow the velocity and temperature fluctuate rapidly in space and time. A room is far too large to resolve all these fluctuations, so the Reynolds-averaged Navier–Stokes (RANS) equations are solved. They describe the time-averaged flow,
and the effect of the fluctuations is represented by a turbulence model. For air with variable density ρ, the conservation of mass, momentum and sensible enthalpy <i>h</i><sub>s</sub> are""")
EQ("cont", r"\frac{\partial \rho}{\partial t} + \nabla\cdot\left(\rho\,\mathbf{u}\right) = 0")
EQ("mom", r"\frac{\partial\left(\rho\,\mathbf{u}\right)}{\partial t} + \nabla\cdot\left(\rho\,\mathbf{u}\,\mathbf{u}\right) = -\nabla p + \rho\,\mathbf{g} + \nabla\cdot\tau_{\mathrm{eff}}")
EQ("energy", r"\frac{\partial\left(\rho\,h_{\mathrm{s}}\right)}{\partial t} + \nabla\cdot\left(\rho\,\mathbf{u}\,h_{\mathrm{s}}\right) = \nabla\cdot\left[\left(\frac{\mu}{\mathrm{Pr}} + \frac{\mu_{\mathrm{t}}}{\mathrm{Pr}_{\mathrm{t}}}\right)\nabla h_{\mathrm{s}}\right] + S_{h}")
P("""where <b>u</b> is the velocity vector, <i>p</i> the pressure, <b>g</b> the gravitational acceleration, τ<sub>eff</sub> the sum of the viscous and turbulent stresses, μ the dynamic viscosity, μ<sub>t</sub> the turbulent (eddy) viscosity
supplied by the turbulence model, Pr = 0.71 the Prandtl number of air, Pr<sub>t</sub> the turbulent Prandtl number and <i>S</i><sub>h</sub> the heat sources. Buoyancy enters through the term ρ<b>g</b>.
In the steady calculations the time derivatives are dropped.""")
P("""The k–ω shear-stress transport (SST) model of Menter [@menter] solves one transport equation for the turbulent kinetic energy <i>k</i> and one for the specific dissipation rate ω.
It uses a k–ω formulation close to walls, a k–ε formulation away from walls, and limits the eddy viscosity in regions of strong shear, which makes it suitable for flows that contain both wall boundary layers and free jets.
Reviews of turbulence models for indoor airflow are given by Zhai et al. [@zhai]. In the version used here, buoyancy acts on the mean flow only and no buoyancy source term is added to the turbulence equations.""")
P("""Near a wall, velocity and temperature change over a very thin layer. Resolving this layer needs cells whose centre is at a dimensionless wall distance <i>y</i><sup>+</sup> ≈ 1, where <i>y</i><sup>+</sup> is the distance from the wall measured in viscous length units.
Wall functions avoid this cost: they replace the layer by an algebraic law and require the first cell centre to lie in the logarithmic part of the boundary layer (<i>y</i><sup>+</sup> of roughly 30 to 300). The wall functions in OpenFOAM switch to a viscous treatment at <i>y</i><sup>+</sup> of about 11.
How the resulting wall distances compare with this requirement is reported in [[sec:vv_office]].""")
