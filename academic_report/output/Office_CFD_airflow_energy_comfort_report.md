# Airflow, Energy Balance and Thermal Comfort in a Mechanically Ventilated Four-Person Office: A CFD Study with Benchmark Verification

*Technical report · 22 December 2026*

## Abstract

Ventilation must dilute pollutants, remove heat and keep people comfortable, and it consumes energy to do so. This report examines what a three-dimensional computational fluid dynamics (CFD) model of a ventilated office can and cannot say about these tasks, and it tests the results against the basic principles of building physics. The office measures 6 m × 4 m × 2.8 m and has four occupants, 700 W of internal heat gains, a window facing outdoor air at 0 °C and 84 L/s of air supplied at 18 °C through a ceiling slot. It was simulated with OpenFOAM v2406 and the k–ω SST turbulence model on meshes of 0.68 and 1.66 million cells, as steady-state calculations and as a 135-second transient calculation. The numerical method was first verified on the two-dimensional ventilated-room benchmark of Nielsen: the root-mean-square error of the mean velocity is 0.05–0.09 of the inlet velocity two room heights from the inlet and 0.13–0.16 at one room height, where the simulated jet is thinner and faster than the measured one, whatever the mesh. In the office, the transient heat balance closes to within 1.5 W (0.35 % of the net heat flow) once the 90 W needed to warm the room air (4.2 K per hour) is counted, whereas the steady-state solutions leave 26 % and 44 % of the net heat flow unaccounted for, because the flow is unsteady. In the occupied zone the mean predicted mean vote (PMV) is −0.23, which corresponds to 6.2 % of people dissatisfied; draught ratings at the neck beside the four occupants are 1–7 %, and the temperature difference between head and ankles is 0.5–0.9 K. The critical analysis shows that the model exchanges heat at surfaces by convection only. As a result, the window surface is at 5.8 °C instead of about 13 °C, the heat loss through the envelope is about half of the value obtained with standard surface resistances, and a whole-room balance with the conductances delivered by the model settles at 21.2 °C, whereas the same balance with standard surface resistances settles at 19.8 °C. With standard surface resistances the PMV is −0.42, which is Category B but not Category A of ISO 7730. The supplied air flow is 1.9 times the requirement of EN 16798-1 for Category II, and heating it from 0 °C would take 1.8 to 2.1 kW, compared with 0.7 kW of internal gains. The CFD model gives a reliable picture of the flow pattern and of local variations in the room; absolute temperatures, heat transfer at surfaces and energy demand require radiation to be included in the model.

**Keywords:** computational fluid dynamics; indoor airflow; thermal comfort; energy balance; mechanical ventilation; building physics; OpenFOAM; verification

## Contents

- 1 Introduction
  - 1.1 Background and motivation
  - 1.2 Aim and objectives
  - 1.3 Scope and approach
  - 1.4 Structure of the report
- 2 Theory and principles used in the analysis
  - 2.1 Energy balance of a ventilated room
  - 2.2 Heat transfer at the envelope: surface films and thermal transmittance
  - 2.3 Mean radiant temperature and operative temperature
  - 2.4 Supply jets, buoyant plumes and cold downdraught
  - 2.5 Thermal comfort and local discomfort
  - 2.6 Ventilation requirements, effectiveness and the whole-room balance
  - 2.7 Equations solved by the CFD model
- 3 Model and methods
  - 3.1 The office and its loads
  - 3.2 Boundary conditions
  - 3.3 Computational meshes
  - 3.4 Numerical method
  - 3.5 Simulation strategy and computing cost
  - 3.6 Post-processing and comfort evaluation
  - 3.7 Reference calculations from building physics
- 4 Verification and validation
  - 4.1 Purpose and approach
  - 4.2 The benchmark case
  - 4.3 Vertical profiles on three meshes
  - 4.4 Mesh sensitivity of the benchmark
  - 4.5 Flow along the ceiling and the floor
  - 4.6 What the benchmark shows
  - 4.7 Conservation, convergence and wall resolution in the office model
- 5 Results
  - 5.1 Energy balance
  - 5.2 Mean flow and temperature field
  - 5.3 Unsteadiness
  - 5.4 Thermal comfort in the occupied zone
  - 5.5 Vertical temperature difference and draught
  - 5.6 Conditions at the window
- 6 Critical discussion
  - 6.1 Conservation of energy and state of the room
  - 6.2 Surface heat transfer and thermal radiation
  - 6.3 Ventilation rate and energy demand
  - 6.4 Airflow, stratification and draught
  - 6.5 Thermal comfort assessment
  - 6.6 Strength of the evidence
- 7 Limitations
- 8 Conclusions
- 9 Recommendations for further work
- Appendix A Reproducibility: files, software and computing resources

## Nomenclature

### Symbols

|  |  |  |
|---|---|---|
| *A* | area | m<sup>2</sup> |
| *A*<sub>f</sub> | floor area | m<sup>2</sup> |
| Ar | Archimedes number | – |
| *b* | height of the supply slot | m |
| *C* | ventilation heat-capacity flow, *ṁ c*<sub>p</sub> | W/K |
| *c*<sub>p</sub> | specific heat capacity of air at constant pressure | J/(kg K) |
| DR | draught rating | % |
| *F* | view factor | – |
| *g* | gravitational acceleration | m/s<sup>2</sup> |
| *h* | height of the inlet slot in the benchmark | m |
| *H* | room height in the benchmark | m |
| *H*<sub>s</sub> | height of a cold surface | m |
| *h*<sub>c</sub>, *h*<sub>r</sub>, *h*<sub>i</sub> | convective, radiative and total heat transfer coefficient at an inner surface | W/(m<sup>2</sup> K) |
| *h*<sub>s</sub> | specific sensible enthalpy | J/kg |
| *k* | turbulent kinetic energy | m<sup>2</sup>/s<sup>2</sup> |
| *L* | thermal load on the human body | W/m<sup>2</sup> |
| *M* | metabolic rate per unit body surface | W/m<sup>2</sup> |
| *m*<sub>air</sub> | mass of air in the room | kg |
| *ṁ* | mass flow rate | kg/s |
| *n*<sub>p</sub> | number of people | – |
| PD | percentage of people dissatisfied (local discomfort) | % |
| *q* | volume flow rate of supply air | L/s |
| *q*<sub>p</sub>, *q*<sub>B</sub> | ventilation rate per person, per square metre of floor | L/s, L/(s m<sup>2</sup>) |
| *R*<sub>si</sub> | thermal resistance of the inner surface film | m<sup>2</sup> K/W |
| *R*<sub>b</sub> | thermal resistance between the inner surface and the outdoors or the neighbouring room | m<sup>2</sup> K/W |
| Re | Reynolds number | – |
| *T*<sub>a</sub>, *T*<sub>r</sub>, *T*<sub>op</sub> | air, mean radiant and operative temperature | °C |
| *T*<sub>sup</sub>, *T*<sub>ret</sub>, *T*<sub>out</sub> | supply, return and outdoor air temperature | °C |
| *T*<sub>vol</sub> | volume-mean air temperature of the room | K or °C |
| Tu | turbulence intensity | % |
| *U* | thermal transmittance (U-value) | W/(m<sup>2</sup> K) |
| *u*, *ū*, *u*′ | velocity; time-mean streamwise velocity in the benchmark; root-mean-square fluctuation | m/s |
| *u*<sub>0</sub> | inlet velocity | m/s |
| *v* | air speed | m/s |
| *V* | room volume | m<sup>3</sup> |
| *y*<sup>+</sup> | dimensionless wall distance | – |
| Δ*t*<sub>v</sub> | vertical air temperature difference between head and ankles | K |
| Δ*t*<sub>pr</sub> | radiant temperature asymmetry | K |
| α | thermal diffusivity (*α*<sub>t</sub>: turbulent part) | m<sup>2</sup>/s |
| β | thermal expansion coefficient of air, 1/*T* | 1/K |
| δ | return-air temperature minus mean temperature of the occupied zone | K |
| ε | emissivity of a surface | – |
| ε<sub>T</sub> | temperature effectiveness of the ventilation | – |
| μ | dynamic viscosity (*μ*<sub>t</sub>: turbulent part) | Pa s |
| ν | kinematic viscosity | m<sup>2</sup>/s |
| ρ | density | kg/m<sup>3</sup> |
| σ | Stefan–Boltzmann constant, 5.67 × 10<sup>−8</sup> | W/(m<sup>2</sup> K<sup>4</sup>) |
| τ | time constant | s or min |
| Φ | heat flow rate; subscripts g: internal gains, w: window, f: fabric (walls, floor, ceiling), v: ventilation, s: storage in the air, h: heating | W |
| ω | specific dissipation rate of turbulence | 1/s |

### Abbreviations

|  |  |
|---|---|
| ACH | air changes per hour |
| CFD | computational fluid dynamics |
| clo | unit of clothing insulation, 1 clo = 0.155 m<sup>2</sup> K/W |
| EN | European Standard |
| GCI | grid convergence index |
| IEA | International Energy Agency |
| ISO | International Organization for Standardization |
| LDA | laser-Doppler anemometry |
| met | unit of metabolic rate, 1 met = 58.2 W/m<sup>2</sup> of body surface |
| PMV | predicted mean vote |
| PPD | predicted percentage of dissatisfied |
| RANS | Reynolds-averaged Navier–Stokes (time-averaged flow equations) |
| RMSE | root-mean-square error |
| SST | shear-stress transport |

## 1 Introduction

### 1.1 Background and motivation

A ventilated office has three tasks at the same time. It must supply enough outdoor air to dilute the pollutants released by people, furnishings and equipment. It must carry away the heat released by people, computers and lighting. And it must create a thermal environment in which the occupants feel comfortable. Each task costs energy, because the supplied air usually has to be heated or cooled before it enters the room and has to be moved by fans. Building physics, the engineering science of heat, air and moisture transport in buildings, describes these tasks with simple models in which the room air is assumed to be at one uniform temperature (a “well-mixed” room). Such models are indispensable for design and for energy calculations, but they cannot describe what an occupant actually experiences: a cool current of air along the floor, a warm layer below the ceiling, or a jet of supply air that falls onto a desk.

Computational fluid dynamics (CFD) solves the equations of fluid motion and heat transfer numerically on a mesh of small cells that fills the room, and can therefore resolve these local conditions. CFD results are, however, only as reliable as the physical model, the numerical method and the boundary conditions behind them. A simulation can produce convincing maps of air speed and temperature and still violate the heat balance of the room, or deliver surface temperatures that differ from those that standard building-physics values would give. Testing a CFD result against the principles of energy conservation and heat transfer is therefore as important as producing it.

This report treats a three-dimensional CFD model of a mechanically ventilated four-person office as a case study in using the two disciplines together. The model was built with the open-source software OpenFOAM [1]. It contains the main features of a real office: a supply slot and a return opening in the ceiling, four workstations with seated occupants, desks, computers and luminaires, a cabinet, and a window facing cold outdoor air. It was run to steady state and as a time-dependent (transient) calculation.

### 1.2 Aim and objectives

The aim of this report is to establish what a CFD simulation of a mechanically ventilated office can reliably say about airflow, energy and thermal comfort, by testing it against a published benchmark and against the principles of building physics. The objectives are:

- **O1** to build and document a realistic three-dimensional CFD model of a mechanically ventilated office with internal heat gains and a cold window;
- **O2** to verify the numerical method on a published benchmark with laser-Doppler measurements, and to separate the error caused by the mesh from the error caused by the physical model;
- **O3** to check whether the simulated heat balance of the room closes, and to explain any residual;
- **O4** to evaluate airflow, temperature distribution, draught and thermal comfort in the occupied zone with the criteria of ISO 7730 [2];
- **O5** to compare the heat transfer at the room surfaces, the ventilation rate and the energy demand with the values that building-physics principles and standards give, and to assess how any differences change the conclusions;
- **O6** to state which conclusions the evidence supports and which further work is required.

### 1.3 Scope and approach

The study concerns one room with a fixed ventilation rate, fixed internal heat gains and a fixed outdoor temperature of 0 °C. No measurements in this office were available. The office results are therefore assessed by three kinds of evidence: comparison with laser-Doppler measurements in a published two-dimensional test case (the numerical method only, Section 4); internal consistency, that is conservation of mass and energy, mesh sensitivity and convergence; and comparison with theory, standards and simple engineering models (Section 6). Moisture, carbon dioxide and other pollutants, daylight and solar radiation, and thermal radiation between surfaces are not modelled. The absence of thermal radiation turns out to be the most important limitation and is analysed in detail.

### 1.4 Structure of the report

Section 2 summarises the principles that are used to analyse the results: the energy balance of a ventilated room, heat transfer at the envelope, thermal comfort, ventilation requirements and the equations solved by the CFD model. Section 3 describes the office model, the meshes, the numerical method and the post-processing. Section 4 presents the verification and validation work. Section 5 reports the results for the office. Section 6 discusses them critically with the principles of Section 2. Section 7, Section 8 and Section 9 give the limitations, the conclusions and the recommendations for further work. Appendix A lists the files, software and computing cost needed to reproduce the results.

## 2 Theory and principles used in the analysis

This section collects the physical principles that are used later to judge the CFD results. Every symbol is explained where it first appears and again in the nomenclature at the beginning of the report.

### 2.1 Energy balance of a ventilated room

The room is treated as a control volume with one supply opening and one return opening. In steady operation, the heat released inside it (the internal gains Φ<sub>g</sub>, in watts) leaves by three paths: through the window (Φ<sub>w</sub>), through the opaque envelope, that is walls, floor and ceiling, called the fabric (Φ<sub>f</sub>), and with the extracted air (Φ<sub>v</sub>). When the room is not yet in equilibrium, the room air also stores heat (Φ<sub>s</sub>). With heat losses counted as positive, the balance is

$$
\Phi_{\mathrm{g}} = \Phi_{\mathrm{w}} + \Phi_{\mathrm{f}} + \Phi_{\mathrm{v}} + \Phi_{\mathrm{s}} \qquad (1)
$$

The ventilation term is the sensible heat (heat that changes the temperature) carried away by the air as it is warmed from the supply temperature *T*<sub>sup</sub> to the return temperature *T*<sub>ret</sub>, and the storage term is the heat needed to raise the temperature of the air in the room:

$$
\Phi_{\mathrm{v}} = \dot{m}_{\mathrm{in}}\,c_{p}\,\left(T_{\mathrm{ret}} - T_{\mathrm{sup}}\right) \qquad (2)
$$

$$
\Phi_{\mathrm{s}} = m_{\mathrm{air}}\,c_{p}\,\frac{\mathrm{d}T_{\mathrm{vol}}}{\mathrm{d}t} \qquad (3)
$$

Here *ṁ*<sub>in</sub> is the mass flow rate of supply air, *c*<sub>p</sub> = 1005 J/(kg K) the specific heat capacity of air, *m*<sub>air</sub> the mass of air in the room and *T*<sub>vol</sub> its volume-mean temperature.

For air that is free to leave the room, the balance contains one more effect that is easily overlooked. The return opening is held at a constant pressure, so when the room air warms it expands and part of it must leave. For an ideal gas at constant pressure, the mass in a fixed volume is inversely proportional to the absolute temperature, so the outflow exceeds the inflow by

$$
\dot{m}_{\mathrm{out}} - \dot{m}_{\mathrm{in}} = \frac{m_{\mathrm{air}}}{T_{\mathrm{vol}}}\,\frac{\mathrm{d}T_{\mathrm{vol}}}{\mathrm{d}t} \qquad (4)
$$

The enthalpy carried by this surplus mass is equal to the storage term of Eq. (3):

$$
\left(\dot{m}_{\mathrm{out}} - \dot{m}_{\mathrm{in}}\right) c_{p}\,T_{\mathrm{vol}} = m_{\mathrm{air}}\,c_{p}\,\frac{\mathrm{d}T_{\mathrm{vol}}}{\mathrm{d}t} = \Phi_{\mathrm{s}} \qquad (5)
$$

In other words, “heat stored in the room air” appears in a complete energy balance as extra air leaving the room. The balance can therefore also be written with the absolute enthalpies at the two openings, without a storage term:

$$
\dot{m}_{\mathrm{out}}\,c_{p}\,T_{\mathrm{ret}} - \dot{m}_{\mathrm{in}}\,c_{p}\,T_{\mathrm{sup}} = \Phi_{\mathrm{g}} - \Phi_{\mathrm{w}} - \Phi_{\mathrm{f}} \qquad (6)
$$

Equations (1) to (3) are used in this report to present the balance, because they correspond to the way building-physics calculations are organised, and Eq. (6) is used as an independent check.

Two time scales describe how quickly a ventilated room responds. The air change rate (ACH) is the supply volume flow divided by the room volume, expressed per hour, and its inverse, the nominal time constant τ = *V*/*q*, is the time in which a volume of air equal to the room volume passes through the room. A well-mixed room approaches a new equilibrium after a change in load or supply temperature with a time scale of this order, so a simulation much shorter than τ cannot have reached equilibrium.

### 2.2 Heat transfer at the envelope: surface films and thermal transmittance

Heat moves between room air and a surface by convection (air flowing along the surface) and by thermal radiation (exchange with all other surfaces that can be seen from the surface). Building-physics practice combines both in one surface film resistance *R*<sub>si</sub> on the inner side, the inverse of an inner heat transfer coefficient *h*<sub>i</sub>, and expresses the heat flow through a building component as

$$
\Phi = U\,A\,\left(T_{\mathrm{i}} - T_{\mathrm{o}}\right), \qquad U = \frac{1}{R_{\mathrm{si}} + R_{\mathrm{b}}} \qquad (7)
$$

where *A* is the area, *T*<sub>i</sub> the room temperature, *T*<sub>o</sub> the outdoor (or neighbouring-room) temperature, *U* the thermal transmittance (U-value) and *R*<sub>b</sub> the sum of all resistances between the inner surface and the outdoor air, including the outer film. ISO 6946 [3] gives *R*<sub>si</sub> = 0.13 m<sup>2</sup> K/W for horizontal heat flow (0.10 for upward and 0.17 for downward flow), which corresponds to *h*<sub>i</sub> = 7.7 W/(m<sup>2</sup> K). This coefficient is the sum of a convective and a radiative part:

$$
\frac{1}{R_{\mathrm{si}}} = h_{\mathrm{i}} = h_{\mathrm{c}} + h_{\mathrm{r}}, \qquad h_{\mathrm{r}} = 4\,\varepsilon\,\sigma\,T_{\mathrm{m}}^{3} \qquad (8)
$$

where ε is the emissivity of the surface, σ the Stefan–Boltzmann constant and *T*<sub>m</sub> the mean absolute temperature of the surface and its surroundings. For ε = 0.9 and *T*<sub>m</sub> = 20 °C the radiative part is *h*<sub>r</sub> = 5.1 W/(m<sup>2</sup> K), so that the convective part of the standard coefficient is 2.5 W/(m<sup>2</sup> K). About 67 % of the heat exchange at an inner surface at room temperature is therefore radiative. A CFD model without a radiation model, as used here, can represent only the convective part.

### 2.3 Mean radiant temperature and operative temperature

A person exchanges heat with the room by convection to the air and by radiation to the surrounding surfaces. The mean radiant temperature *T*<sub>r</sub> is the uniform surface temperature of an imaginary enclosure that would give the same radiant heat exchange as the real surroundings. It is calculated from the absolute surface temperatures *T*<sub>i</sub> and the view factors *F*<sub>i</sub>, the fractions of the person’s field of view that each surface fills. The operative temperature *T*<sub>op</sub> is the single temperature of a uniform enclosure in which the person would lose the same heat by convection and radiation as in the real environment:

$$
T_{\mathrm{op}} = \frac{h_{\mathrm{c}}\,T_{\mathrm{a}} + h_{\mathrm{r}}\,T_{\mathrm{r}}}{h_{\mathrm{c}} + h_{\mathrm{r}}} \approx \frac{T_{\mathrm{a}} + T_{\mathrm{r}}}{2}, \qquad T_{\mathrm{r}}^{4} = \sum_{i} F_{i}\,T_{i}^{4} \qquad (9)
$$

The approximation by the simple average is usual for air speeds below about 0.2 m/s, where the convective and radiative coefficients at the body are of similar size. The operative temperature expresses the combined effect of air and surfaces on a person and is the temperature in which requirements for the thermal environment of rooms are stated.

### 2.4 Supply jets, buoyant plumes and cold downdraught

Air that enters through the supply slot forms a jet that entrains room air and slows down as it travels. If the supply air is colder than the room air, buoyancy bends the jet downwards. The relative importance of buoyancy and momentum is expressed by the Archimedes number

$$
\mathrm{Ar} = \frac{g\,\beta\,\Delta T\,b}{u_{0}^{2}} \qquad (10)
$$

where *g* is the gravitational acceleration, β = 1/*T* the thermal expansion coefficient of air, Δ*T* the temperature difference between room and supply air, *b* the height of the supply slot and *u*<sub>0</sub> the supply velocity. A small value (Ar well below 1) means that the jet is dominated by its momentum, and a large value that it is dominated by buoyancy.

Warm surfaces, such as the human body or a computer, heat the adjacent air, which rises as a buoyant plume. Cold surfaces, such as a window, cool the adjacent air, which sinks along the surface and then spreads over the floor as a cold current. This downdraught is a frequent cause of discomfort near windows in winter. Heiselberg [4] measured it in a full-scale test room (7 m × 6 m × 3 m) in which cooled panels covered one end wall (18 m<sup>2</sup>), without ventilation and without internal heat sources, so that the flow was two-dimensional. He found that the maximum air speed at the foot of a cold vertical surface of height *H*<sub>s</sub> follows

$$
u_{\mathrm{max}} = k\,\sqrt{H_{\mathrm{s}}\,\Delta t} \qquad (11)
$$

where Δ*t* is the temperature difference between the cold surface and the room air at the reference position in the occupied zone, and *k* = 0.055 m<sup>1/2</sup> K<sup>−1/2</sup> s<sup>−1</sup> fitted his measurements of the maximum speed in the occupied zone, close to the surface and within 0.03 m of the floor (earlier studies gave values between 0.052 and 0.10). He also found that the air in the floor current is at most 33 % of Δ*t* colder than the room air. The correlation describes a cooled wall that reaches the floor and spans the full width of the room, so it is used below as an order-of-magnitude reference, not as a prediction for a window of a different shape.

### 2.5 Thermal comfort and local discomfort

ISO 7730 [2] is based on the work of Fanger [5]. It predicts thermal sensation from a heat balance of the human body. The predicted mean vote (PMV) is the mean vote of a large group of people on a seven-point sensation scale from −3 (cold) through 0 (neutral) to +3 (hot):

$$
\mathrm{PMV} = \left(0.303\,e^{-0.036\,M} + 0.028\right) L \qquad (12)
$$

where *M* is the metabolic rate per unit body surface and *L* the thermal load on the body, that is the difference between the heat the body produces and the heat it loses to the environment when it is held at the skin temperature and sweat rate that correspond to comfort. The load depends on six quantities: metabolic rate, clothing insulation, air temperature, mean radiant temperature, air speed and humidity. The predicted percentage of dissatisfied (PPD) is the share of people who would vote “too warm” or “too cool” (−3, −2, +2 or +3):

$$
\mathrm{PPD} = 100 - 95\,\exp\left(-0.03353\,\mathrm{PMV}^{4} - 0.2179\,\mathrm{PMV}^{2}\right) \qquad (13)
$$

Even at a PMV of zero, 5 % of people are predicted to be dissatisfied, because individuals differ. ISO 7730 defines three categories of thermal environment. Category A requires PPD below 6 % (\|PMV\| ≤ 0.2), Category B PPD below 10 % (\|PMV\| ≤ 0.5) and Category C PPD below 15 % (\|PMV\| ≤ 0.7).

Overall sensation does not capture local discomfort. The standard therefore limits four local effects. Draught is expressed by the draught rating (DR), the percentage of people expected to be bothered by air movement at the neck or ankles:

$$
\mathrm{DR} = \left(34 - T_{\mathrm{a}}\right)\left(v - 0.05\right)^{0.62}\left(0.37\,v\,\mathrm{Tu} + 3.14\right) \qquad (14)
$$

with the air temperature *T*<sub>a</sub> in °C, the mean air speed *v* in m/s (speeds below 0.05 m/s are set to 0.05 m/s) and the turbulence intensity Tu in per cent (the standard value of 40 % is used when it is unknown). The equation is valid for air temperatures between 20 and 26 °C and speeds below 0.5 m/s. The category limits are DR < 10 % (A), < 20 % (B) and < 30 % (C). A large vertical air temperature difference between head and ankles Δ*t*<sub>v</sub> (warm air at the head, cold air at the feet) causes discomfort in a share of people given by

$$
\mathrm{PD}_{\mathrm{v}} = \frac{100}{1 + \exp\left(5.76 - 0.856\,\Delta t_{\mathrm{v}}\right)} \qquad (15)
$$

where PD is the percentage of dissatisfied. For Δ*t*<sub>v</sub> of 0.5, 0.9, 2, 3 and 4 K the equation gives 0.5, 0.7, 1.7, 3.9 and 8.8 %, and the category limits are 3 % (A), 5 % (B) and 10 % (C). Warm or cold floors and radiant temperature asymmetry, the difference in radiant temperature between opposite sides of a person, are the other two local effects. For a cool vertical surface such as a window, the percentage of dissatisfied due to the asymmetry Δ*t*<sub>pr</sub> is

$$
\mathrm{PD}_{\mathrm{r}} = \frac{100}{1 + \exp\left(6.61 - 0.345\,\Delta t_{\mathrm{pr}}\right)} \qquad (16)
$$

### 2.6 Ventilation requirements, effectiveness and the whole-room balance

EN 16798-1 [6] gives design ventilation rates for non-residential rooms as the sum of a part for the occupants and a part for the emissions of the building and its furnishings:

$$
q = n_{\mathrm{p}}\,q_{\mathrm{p}} + A_{\mathrm{f}}\,q_{\mathrm{B}} \qquad (17)
$$

where *n*<sub>p</sub> is the number of people, *A*<sub>f</sub> the floor area, *q*<sub>p</sub> the rate per person and *q*<sub>B</sub> the rate per square metre of floor. For Category II, the normal level of expectation for new and renovated buildings, in a low-polluting building the default values are *q*<sub>p</sub> = 7 L/s per person and *q*<sub>B</sub> = 0.7 L/(s m<sup>2</sup>). For four people in a room of 24 m<sup>2</sup> this gives 44.8 L/s (2.4 air changes per hour). The standard also requires that the total rate does not fall below 4 L/s per person, which is 16 L/s for this room.

Heating the supplied outdoor air from the outdoor temperature *T*<sub>out</sub> to the supply temperature requires

$$
\Phi_{\mathrm{h}} = \dot{m}\,c_{p}\,\left(T_{\mathrm{sup}} - T_{\mathrm{out}}\right) \qquad (18)
$$

which for a given supply temperature grows in proportion to the airflow. Heat recovery from the extracted air reduces this demand by the effectiveness of the heat exchanger.

How well the ventilation removes heat from the occupied zone is expressed by the temperature effectiveness

$$
\varepsilon_{\mathrm{T}} = \frac{T_{\mathrm{ret}} - T_{\mathrm{sup}}}{T_{\mathrm{oz}} - T_{\mathrm{sup}}} \qquad (19)
$$

where *T*<sub>oz</sub> is the mean temperature of the occupied zone. A value of 1 corresponds to perfect mixing. A value above 1 means that the extracted air is warmer than the air in the occupied zone, so that the ventilation removes heat more effectively than a perfectly mixed system would. A value below 1 indicates that part of the supply air leaves before it has taken up heat (short-circuiting).

The simplest building-physics model of the whole room, the lumped model, treats the room air as one node at one temperature and balances the heat flows of Eq. (1) in steady state. Writing *C* = *ṁ c*<sub>p</sub> for the ventilation heat-capacity flow, the room temperature is

$$
T_{\mathrm{room}} = \frac{\Phi_{\mathrm{g}} + C\,\left(T_{\mathrm{sup}} - \delta\right) + U_{\mathrm{w}}A_{\mathrm{w}}\,T_{\mathrm{out}} + U_{\mathrm{f}}A_{\mathrm{f}}\,T_{\mathrm{nb}}}{C + U_{\mathrm{w}}A_{\mathrm{w}} + U_{\mathrm{f}}A_{\mathrm{f}}} \qquad (20)
$$

where *U*<sub>w</sub>*A*<sub>w</sub> and *U*<sub>f</sub>*A*<sub>f</sub> are the conductances (U-value times area) of the window and of the other room surfaces, *T*<sub>nb</sub> is the temperature of the neighbouring rooms, and δ = *T*<sub>ret</sub> − *T*<sub>room</sub> is the amount by which the extracted air is warmer than the room temperature. The lumped model contains no flow detail, but it forces the energy balance to close. It therefore provides an independent estimate of the room temperature to which a CFD result can be compared.

### 2.7 Equations solved by the CFD model

In turbulent flow the velocity and temperature fluctuate rapidly in space and time. A room is far too large to resolve all these fluctuations, so the Reynolds-averaged Navier–Stokes (RANS) equations are solved. They describe the time-averaged flow, and the effect of the fluctuations is represented by a turbulence model. For air with variable density ρ, the conservation of mass, momentum and sensible enthalpy *h*<sub>s</sub> are

$$
\frac{\partial \rho}{\partial t} + \nabla\cdot\left(\rho\,\mathbf{u}\right) = 0 \qquad (21)
$$

$$
\frac{\partial\left(\rho\,\mathbf{u}\right)}{\partial t} + \nabla\cdot\left(\rho\,\mathbf{u}\,\mathbf{u}\right) = -\nabla p + \rho\,\mathbf{g} + \nabla\cdot\tau_{\mathrm{eff}} \qquad (22)
$$

$$
\frac{\partial\left(\rho\,h_{\mathrm{s}}\right)}{\partial t} + \nabla\cdot\left(\rho\,\mathbf{u}\,h_{\mathrm{s}}\right) = \nabla\cdot\left[\left(\frac{\mu}{\mathrm{Pr}} + \frac{\mu_{\mathrm{t}}}{\mathrm{Pr}_{\mathrm{t}}}\right)\nabla h_{\mathrm{s}}\right] + S_{h} \qquad (23)
$$

where **u** is the velocity vector, *p* the pressure, **g** the gravitational acceleration, τ<sub>eff</sub> the sum of the viscous and turbulent stresses, μ the dynamic viscosity, μ<sub>t</sub> the turbulent (eddy) viscosity supplied by the turbulence model, Pr = 0.71 the Prandtl number of air, Pr<sub>t</sub> the turbulent Prandtl number and *S*<sub>h</sub> the heat sources. Buoyancy enters through the term ρ**g**. In the steady calculations the time derivatives are dropped.

The k–ω shear-stress transport (SST) model of Menter [7] solves one transport equation for the turbulent kinetic energy *k* and one for the specific dissipation rate ω. It uses a k–ω formulation close to walls, a k–ε formulation away from walls, and limits the eddy viscosity in regions of strong shear, which makes it suitable for flows that contain both wall boundary layers and free jets. Reviews of turbulence models for indoor airflow are given by Zhai et al. [8]. In the version used here, buoyancy acts on the mean flow only and no buoyancy source term is added to the turbulence equations.

Near a wall, velocity and temperature change over a very thin layer. Resolving this layer needs cells whose centre is at a dimensionless wall distance *y*<sup>+</sup> ≈ 1, where *y*<sup>+</sup> is the distance from the wall measured in viscous length units. Wall functions avoid this cost: they replace the layer by an algebraic law and require the first cell centre to lie in the logarithmic part of the boundary layer (*y*<sup>+</sup> of roughly 30 to 300). The wall functions in OpenFOAM switch to a viscous treatment at *y*<sup>+</sup> of about 11. How the resulting wall distances compare with this requirement is reported in Section 4.7.

## 3 Model and methods

### 3.1 The office and its loads

The model office is a rectangular room of 6.0 m × 4.0 m × 2.8 m (Figure 1). The coordinate *x* runs along the long side, *y* along the short side towards the window, and *z* upwards. Four workstations stand in two rows of two. At each, a seated occupant faces the window; a desk, a monitor and a laptop are in front of the occupant. Seats 1 and 2 are in the row far from the window (*y* = 1.0 m), seats 3 and 4 in the row near the window (*y* = 2.6 m). A cabinet stands against the end wall at *x* = 6 m. Supply air enters through a slot in the ceiling at mid-depth of the room and is directed at 45° towards the window. The air leaves through an opening in the ceiling near the cabinet. Four luminaires are mounted in the ceiling. The full specification is given in Table 1.

![Figure 1](figures/f01_layout.png)

**Figure 1.** Layout of the office. Plan view (left) and section at *x* = 1.7 m through seats 1 and 3 (right), with the supply slot, return opening, window, workstations, ceiling luminaires and cabinet. The occupants face the window.

**Table 1.** Geometry, heat loads and ventilation of the modelled office.

| Item | Specification |
|:---|:---|
| Room | 6.0 m × 4.0 m × 2.8 m; floor area 24.0 m<sup>2</sup>; gross volume 67.2 m<sup>3</sup>; air volume 64.86 m<sup>3</sup> (furniture and bodies excluded) |
| Window | 3.0 m × 1.5 m (4.5 m<sup>2</sup>) in the wall at *y* = 4 m, between *x* = 1.5 and 4.5 m and *z* = 0.9 and 2.4 m; modelled as an opaque cold surface (no solar gain, no radiation) |
| Supply | Slot 3.0 m × 0.1 m (0.3 m<sup>2</sup>) in the ceiling, *x* = 1.5 to 4.5 m, centred at *y* = 2.0 m; air at 18 °C; 0.084 m<sup>3</sup>/s = 84 L/s (mass flow 0.1005 kg/s); velocity components 0.28 m/s downwards and 0.28 m/s towards the window (speed 0.396 m/s) |
| Return | Opening 0.5 m × 0.6 m (0.3 m<sup>2</sup>) in the ceiling, *x* = 5.0 to 5.5 m, *y* = 2.8 to 3.4 m |
| Ventilation indices | 4.5 air changes per hour; 21 L/s per person; 3.5 L/(s m<sup>2</sup>); nominal time constant 13.3 min |
| Occupants (4) | Seated, facing the window, at (*x*, *y*) = (1.7, 1.0), (4.2, 1.0), (1.7, 2.6) and (4.2, 2.6) m. Each is a sphere (head, radius 0.11 m), a vertical cylinder (torso, radius 0.17 m), two horizontal cylinders (thighs) and two vertical cylinders (shins); total surface 7.05 m<sup>2</sup>. Heat output 75 W each, 300 W in total |
| Equipment (4) | A monitor (0.5 m × 0.04 m × 0.3 m) and a laptop (0.34 m × 0.23 m × 0.02 m) on each desk; 60 W per workstation, 240 W in total |
| Lighting (4) | Four luminaires of 0.6 m × 0.6 m in the ceiling, 40 W each, 160 W in total |
| Furniture | Four desks (1.4 m × 0.7 m, top at *z* = 0.72 to 0.76 m) and a cabinet (0.5 m × 2.0 m × 1.8 m at *x* = 5.5 to 6.0 m, *y* = 0.3 to 2.3 m); both adiabatic (no heat exchange) |
| Internal gains | 700 W (29.2 W/m<sup>2</sup> of floor), all released as convective heat to the air |
| Outdoor and neighbouring rooms | Outdoor air 0 °C at the window; neighbouring rooms 18 °C at all other surfaces |

*Origin of the coordinates: the corner formed by the end wall opposite the cabinet (x = 0), the wall opposite the window (y = 0) and the floor (z = 0).*

The heat output of the equipment is the load of a modern workstation in use, the output of the occupants that of seated light office work (1.2 met, about 70 W/m<sup>2</sup> of body surface), and the lighting power corresponds to 6.7 W/m<sup>2</sup> of floor. The resulting total of 29.2 W/m<sup>2</sup> of floor is of the order of the internal gains commonly assumed for offices. Because radiation is not modelled, all heat is given to the air by convection. In reality a considerable part of the heat from occupants (about half of their sensible heat), luminaires and equipment is first radiated to the room surfaces. The consequences are discussed in Section 6.2.

### 3.2 Boundary conditions

Table 2 lists the boundary conditions. The temperatures of the inner surfaces of the envelope are not prescribed. At the window and at the other room surfaces, the heat flux into the room follows from a balance between the heat that the air brings to the surface and the heat that the construction conducts away, represented by a heat transfer coefficient *h* to the outdoor air (window) or to the neighbouring rooms (other surfaces). These coefficients, 4.4 and 1.5 W/(m<sup>2</sup> K), stand for everything between the inner surface and the outside, that is the resistance *R*<sub>b</sub> of Eq. (7). The inner surface film, *R*<sub>si</sub>, is deliberately not included, because it is the CFD model that has to provide the convective heat exchange at the inner surface. With these coefficients, and with the standard inner film of 0.13 m<sup>2</sup> K/W added, the window would have a U-value of 2.80 W/(m<sup>2</sup> K), which is typical of double glazing, and the other surfaces 1.26 W/(m<sup>2</sup> K), which is typical of a moderately insulated wall to a heated neighbour. The bodies, equipment and luminaires emit a fixed convective heat flux (W/m<sup>2</sup> of surface), and desks and cabinet are adiabatic.

**Table 2.** Boundary conditions of the transient calculation.

| Surface | Velocity and pressure | Temperature | Turbulence |
|:---|:---|:---|:---|
| Supply slot | Velocity fixed: 0.28 m/s downwards and 0.28 m/s towards the window | Fixed, 18 °C | *k* = 6×10<sup>−4</sup> m<sup>2</sup>/s<sup>2</sup> (turbulence intensity 5 %), ω = 3.2 s<sup>−1</sup> |
| Return opening | Pressure fixed at 10<sup>5</sup> Pa; velocity zero gradient (outflow) | Zero gradient for outflow; 20 °C for any backflow | Zero gradient |
| Window | No slip (velocity zero) | Heat transfer coefficient 4.4 W/(m<sup>2</sup> K) to 0 °C | Wall functions (see note) |
| Walls, floor, ceiling | No slip (velocity zero) | Heat transfer coefficient 1.5 W/(m<sup>2</sup> K) to 18 °C | Wall functions (see note) |
| Occupants | No slip (velocity zero) | Fixed convective heat flux, 42.57 W/m<sup>2</sup> (300 W in total) | Wall functions (see note) |
| Monitors and laptops | No slip (velocity zero) | Fixed convective heat flux, 137.72 W/m<sup>2</sup> (240 W in total) | Wall functions (see note) |
| Luminaires | No slip (velocity zero) | Fixed convective heat flux, 111.28 W/m<sup>2</sup> (160 W in total) | Wall functions (see note) |
| Desks, cabinet | No slip (velocity zero) | Adiabatic | Wall functions (see note) |

*Wall functions: nutkWallFunction (eddy viscosity), omegaWallFunction (binomial blending of the viscous and logarithmic values of ω), kqRWallFunction (turbulent kinetic energy) and compressible::alphatWallFunction (turbulent heat diffusivity). The coarse steady calculation used the same boundary conditions with heat fluxes of 44, 130 and 110 W/m² on occupants, equipment and luminaires (695 W in total); the fine steady calculation used fluxes adjusted so that the totals on its mesh are 300, 240 and 160 W.*

### 3.3 Computational meshes

The room was meshed with the snappyHexMesh utility of OpenFOAM. A regular background mesh of 100 mm cells (60 × 40 × 28 cells) was refined in steps, each step halving the cell size, towards the occupants, desks and equipment, and in a box around the occupied zone, and was then fitted to the surfaces of the bodies. No prism layers were added at the walls. Two meshes were made (Table 3). The coarse mesh has 675,182 cells. Cells of 12.5 mm cover the bodies, desks and equipment, and cells of 50 mm the rest of the occupied zone (Figure 2). The fine mesh has 1,656,338 cells. It halves the cell size on the bodies (6.25 mm) and resolves the supply slot with eight cells across its width instead of one, which tests whether the coarse resolution of the jet origin is responsible for the unsteadiness described in Section 4.7.

**Table 3.** Properties of the two computational meshes.

| Property | Coarse mesh | Fine mesh |
|:---|---:|---:|
| Number of cells | 675,182 | 1,656,338 |
| Cell size: background / occupied zone | 100 mm / 50 mm | 100 mm / 50 mm |
| Cell size: bodies / desks and equipment | 12.5 mm / 12.5 mm | 6.25 mm / 12.5 mm |
| Cell size: supply slot | 100 mm (one cell across the slot, 30 faces) | 12.5 mm (eight cells across, 1920 faces) |
| Cell size: return opening and luminaires | 100 mm | 12.5 mm |
| Cell size: window, jet region, plumes | 100 mm at the window; no refinement of the jet above the occupied zone | 25 mm in a band along the window, in a cone below the supply slot and in plumes above the bodies |
| Maximum / average non-orthogonality | 39.2° / 8.8° | 39.2° / 7.6° |
| Maximum skewness / aspect ratio | 1.10 / 3.48 | 1.10 / 3.66 |
| Mesh checks (checkMesh) | passed | passed |

*Non-orthogonality is the angle between the line that joins two cell centres and the normal of the face between them; large angles reduce the accuracy of gradients. Both meshes consist mostly of hexahedral cells (89 % and 92 %).*

![Figure 2](figures/f_mesh.png)

**Figure 2.** Coarse mesh in the section *x* = 1.7 m through seat 1 and seat 3, with a close-up of a head and torso. The cells are refined from 100 mm in the background to 12.5 mm at the bodies.

### 3.4 Numerical method

Air is modelled as an ideal gas with constant specific heat capacity (1005 J/(kg K)), constant dynamic viscosity (1.8×10<sup>−5</sup> Pa s) and a Prandtl number of 0.71. The reference pressure is 10<sup>5</sup> Pa and gravity acts in the negative *z* direction. The density depends on temperature and pressure, so that buoyancy is included without the Boussinesq approximation (which assumes that density varies only in the buoyancy term). The solvers are buoyantSimpleFoam for steady and buoyantPimpleFoam for transient calculations. Both solve Eqs. (21) to (23) with the finite-volume method and use the pressure variable *p*<sub>rgh</sub>, the pressure minus the hydrostatic part, to treat buoyancy robustly. Table 4 gives the main settings.

**Table 4.** Numerical settings of the steady and transient calculations.

| Setting | Steady (buoyantSimpleFoam) | Transient (buoyantPimpleFoam) |
|:---|:---|:---|
| Time discretisation | Steady state | Implicit Euler (first order) |
| Convection of velocity | Second order, linear-upwind | Second order, linear-upwind |
| Convection of enthalpy, *k*, ω | First order, upwind | First order, upwind |
| Gradients, diffusion | Linear, with non-orthogonal correction | Linear, with non-orthogonal correction |
| Pressure–velocity coupling | SIMPLE algorithm; under-relaxation: *p*<sub>rgh</sub> 0.7, velocity 0.3, enthalpy 0.3, *k* and ω 0.5 | PIMPLE algorithm; 2 outer iterations and 2 pressure corrections per time step |
| Time step | – | Adjusted to a maximum Courant number of 1.5 (largest step 0.1 s); actual 0.027–0.040 s, mean 0.034 s |
| Convergence criterion | Residuals below 10<sup>−4</sup> (not reached, see Section 4.7) | Not applicable |

*The Courant number measures how many cells a fluid particle crosses in one time step; implicit methods tolerate values above 1 but with reduced accuracy in time.*

First-order upwind convection of enthalpy and turbulence quantities is robust but adds numerical diffusion, which smears sharp temperature and turbulence gradients. This is an accepted compromise here, and its effect is assessed through the benchmark (Section 4) and the mesh comparison (Section 4.7).

### 3.5 Simulation strategy and computing cost

Three office calculations were made on 6 processor cores of one workstation (Table 5). A steady calculation on the coarse mesh ran for 3000 iterations. It did not converge to a steady state: the final initial residuals were 4.4×10<sup>−3</sup> to 5.2×10<sup>−3</sup> for velocity, 1.9×10<sup>−3</sup> for enthalpy and 2.4×10<sup>−2</sup> for *p*<sub>rgh</sub>, against a criterion of 10<sup>−4</sup>, and they had stopped decreasing. The fine mesh gave the same behaviour: after 1500 iterations the residuals were 2.8×10<sup>−3</sup> to 4.0×10<sup>−3</sup> for velocity and 1.5×10<sup>−2</sup> for *p*<sub>rgh</sub>, and they had stayed within the same band for 500 iterations. Residuals that persist at this level indicate that the flow is physically unsteady, as the transient calculation confirms (Section 5.3), and that the model has no steady-state solution. The steady results are therefore used only to initialise the transient calculation and for the comparison of meshes in Section 4.7.

The transient calculation was initialised with the field of the coarse steady run at iteration 3000 (cell-by-cell identical; the difference in temperature is below 10<sup>−5</sup> K). This field has an occupied-zone temperature of 20.4 °C and corresponds to a heat load of 695 W (310, 227 and 158 W from occupants, equipment and luminaires), whereas the transient calculation uses the calibrated loads of 300, 240 and 160 W. The flow was then computed for 135 s of physical time, with fields written every 2 s up to 120 s and every 0.2 s from 120 to 135 s (76 frames). The first 120 s allow the flow field to adapt to the unsteady regime. All office results in Section 5 are averages over the last 15 s unless stated otherwise. The run is short compared with the nominal time constant of the room (13.3 min), so the room is not in thermal equilibrium; its air is still warming at 4.2 K per hour. This is a limitation of the study. It also has a useful side: the storage of heat in the air, which is absent from a steady state, can be quantified and used to test the energy balance.

**Table 5.** Calculations used in this report.

| Calculation | Mesh (cells) | Extent | Wall-clock time | Purpose |
|:---|---:|:---|---:|:---|
| Steady, coarse | 675,182 | 3000 iterations | 1.1 h | Initial field; comparison of meshes |
| Steady, fine | 1,656,338 | 1500 iterations | 1.4 h | Test of the influence of mesh resolution |
| Transient, coarse | 675,182 | 0–120 s (3,544 steps) and 120–135 s (446 steps) | 3.8 h | Main results |
| Benchmark (2-D), 3 meshes | 4,400; 17,600; 70,400 | 1108, 3596 and 7215 iterations | 8 s, 107 s, 14 min (1 core) | Verification and validation |

*The transient run was computed on 6 cores. A transient calculation on the fine mesh was prepared but not run.*

### 3.6 Post-processing and comfort evaluation

**Averaging.** Time averages are taken over the 76 frames of 120 to 135 s. Statistics on sampled planes are area-weighted: each triangle of the sampled surface contributes in proportion to its area. Unless stated otherwise, the occupied region of a plane is the rectangle *x* = 0.5 to 5.5 m, *y* = 0.5 to 3.5 m, at least 0.5 m from the walls.

**Zones, planes, lines and points.** The occupied zone is the box 0.5 m to 5.5 m in *x*, 0.5 m to 3.5 m in *y* and 0.1 m to 1.7 m in *z* (volume-averaged values). Around each seat a box of 1.2 m × 1.5 m × 1.6 m is used for per-occupant averages (seat 1: *x* = 1.1 to 2.3 m, *y* = 0.5 to 2.0 m; seat 2: *x* = 3.6 to 4.8 m, *y* = 0.5 to 2.0 m; seats 3 and 4 the same in *x* and *y* = 2.1 to 3.6 m). Horizontal planes were sampled at *z* = 1.1 m (head and torso of a seated person) and *z* = 0.1 m (ankles), and vertical planes at *x* = 1.7 m, *x* = 3.0 m and *y* = 1.0 m. Four vertical lines, 0.45 m to the side of each occupant (*x* = 2.15 m for seats 1 and 3 and 4.65 m for seats 2 and 4, at the *y* position of the seat), give the vertical profile between *z* = 0.05 m and 2.7 m. Four points 0.25 m in front of each face (*z* = 1.25 m) represent the breathing zone, and four lines near the window give the conditions at the glass: one vertical line 0.1 m from it and three horizontal lines at heights of 0.15, 0.5 and 0.88 m that run from *y* = 3.0 m to the glass.

**Comfort quantities.** PMV, PPD and the operative temperature were evaluated with the comfort function of OpenFOAM. It applies the method of ISO 7730 with a clothing insulation of 1.0 clo (a typical indoor winter outfit), a metabolic rate of 1.2 met, no external work and a relative humidity of 40 %. The relative humidity is an assumption, because humidity is not simulated. The function uses one mean radiant temperature for the whole room, the area-weighted mean of the temperatures of the wall patches (20.99 °C in the transient run). It therefore cannot represent local differences in radiant temperature, such as the cooling effect of the window on a nearby seat. This effect is estimated separately in Section 6.2. The function also returns a draught rating, but it does not contain the turbulence term of Eq. (14): its source code evaluates the turbulence intensity with an integer division (2/3 is zero in the programming language), and the stored values agree with the equation without the turbulence term to within 5 % at 96 % (head height) and 99 % (ankle height) of the sampled points where the speed exceeds 0.1 m/s. Its ratings are therefore lower than those of the equation of ISO 7730 by the factor 1 + 4.7 *v* for Tu = 40 % (*v* in m/s), that is 1.5 at 0.1 m/s and 1.9 at 0.2 m/s. The draught ratings in this report are recalculated with Eq. (14) from the time-mean speed and temperature with Tu = 40 %, the standard value for an unknown turbulence intensity (the resolved fluctuations alone give 6 to 29 % of the mean speed at the breathing points, and the modelled turbulence is not included). Values from the built-in function are labelled as such.

**Independent check of PMV.** The PMV algorithm of ISO 7730 was programmed independently in Python and compared with the output of the OpenFOAM function point by point on the plane *z* = 1.1 m at *t* = 135 s (1381 points): the mean difference is 0.002, the mean absolute difference 0.003, the 95th percentile 0.011 and the largest difference 0.035 PMV units, with a correlation coefficient of 0.9993. The independent code is used in Section 6 for sensitivity studies.

**Head and ankle.** The vertical air temperature difference is taken between 1.1 m (head of a seated person) and 0.1 m (ankles), and draught is rated at the neck (1.1 m) and the ankles (0.1 m).

### 3.7 Reference calculations from building physics

The CFD results are compared with calculations that rest only on the principles of Section 2 and on the model’s own coefficients. (i) The expected inner surface temperatures and heat flows of the window and the other surfaces are calculated with Eq. (7) with the standard film *R*<sub>si</sub> = 0.13 m<sup>2</sup> K/W and the model’s values of *R*<sub>b</sub> (1/4.4 and 1/1.5 m<sup>2</sup> K/W), using the occupied-zone temperature as the room temperature. (ii) The conductance of the envelope (*U* times area) is evaluated for the standard film and as delivered by the CFD model (heat flow divided by temperature difference). (iii) Eq. (20) gives the room temperature for each of these conductances, with the temperature difference δ between return air and room taken from the CFD result and with 700 W of gains. (iv) The ventilation rate, the heating of fresh air and the outdoor temperature at which the supply air alone can no longer hold 21 °C are calculated for 84 L/s, for the requirement of EN 16798-1 and for the minimum of 4 L/s per person, with an air density of 1.2 kg/m<sup>3</sup>, neighbouring rooms at 18 °C and no heat recovery. (v) The radiant temperature asymmetry and the shift of the mean radiant temperature caused by the window are calculated for each seat by numerical integration of the view factor between a point at head height (1.1 m, 0.2 m in front of the occupant’s centre) and the window rectangle, with the other surfaces taken at 19.5 °C. (vi) The downdraught at the window is compared with Eq. (11), using the occupied-zone temperature of the CFD as reference temperature and either the CFD surface temperature of the window or the temperature calculated with the standard film.

## 4 Verification and validation

### 4.1 Purpose and approach

Verification asks whether the equations are solved correctly: whether the numerical solution converges, how strongly it depends on the mesh, and whether it conserves mass and energy. Validation asks whether the equations and models are the right ones for the purpose, which is answered by comparison with measurements. No measurements exist for the office of this report. The evidence therefore has two parts. First, the solver, the turbulence model and the wall treatment were tested on a published benchmark in which the airflow in a ventilated room was measured with laser-Doppler anemometry (Section 4.2 to Section 4.6). Second, the office model itself was checked for conservation, convergence and wall resolution (Section 4.7). The benchmark is two-dimensional and isothermal. It tests the representation of a wall jet and of the recirculating room flow, but not buoyancy or heat transfer, which are important in the office and for which the energy balance and the building-physics comparison of Section 6 provide the checks.

### 4.2 The benchmark case

The test case is the two-dimensional ventilated room specified by Nielsen [9] for the International Energy Agency (IEA Annex 20) on the basis of the measurements of Nielsen, Restivo and Whitelaw [10]. A jet of air enters through a slot below the ceiling at the top of one end wall and travels along the ceiling; the air leaves through a slot at the bottom of the opposite wall. The flow is isothermal, the Reynolds number based on the slot height is 5000, and the flow is two-dimensional in the central plane of the room. Mean and root-mean-square velocities were measured with laser-Doppler anemometry (LDA) along two vertical profiles, at distances of one room height (*x* = *H*) and two room heights (*x* = 2*H*) from the inlet wall, and along two horizontal lines 0.084 m (half the slot height) below the ceiling and above the floor (Table 6). The case is a standard test for CFD models of room air movement. The simulation of the benchmark used the same solver family, turbulence model and discretisation as the office (an incompressible steady solver instead of the buoyant solver, because there is no heat), on three meshes in which the cell size is halved in both directions from one mesh to the next.

**Table 6.** Specification and numerical set-up of the benchmark case.

| Item | Value |
|:---|:---|
| Room | Height *H* = 3.0 m, length *L* = 9.0 m (3*H*); two-dimensional (computational domain 0.1 m thick with empty front and back faces) |
| Inlet and outlet | Inlet slot height *h* = 0.168 m at the top of the left end wall; outlet slot height 0.48 m at the bottom of the right end wall |
| Flow | Inlet velocity *u*<sub>0</sub> = 0.455 m/s; kinematic viscosity 15.3×10<sup>−6</sup> m<sup>2</sup>/s; Reynolds number *u*<sub>0</sub>*h*/ν = 5000; isothermal |
| Inlet turbulence | *k*<sub>0</sub> = 1.5 (0.04 *u*<sub>0</sub>)<sup>2</sup> (4 % intensity); length scale *h*/10; ω derived from *k* and the length scale |
| Measurements | Laser-Doppler anemometry; mean and rms velocity at *x* = *H* and *x* = 2*H* (25 stations each) and along the lines 0.084 m below the ceiling and above the floor (28 stations each) |
| Meshes | Coarse 4,400 cells (100 × 44), medium 17,600 cells (200 × 88), fine 70,400 cells (400 × 176); the 0.168 m jet layer is graded towards the ceiling |
| Model | k–ω SST, wall functions (Spalding), second-order linear-upwind for velocity, first-order upwind for *k* and ω, SIMPLEC pressure–velocity coupling, under-relaxation 0.9; residual targets 10<sup>−5</sup> for pressure and 10<sup>−6</sup> for velocity, *k* and ω |
| Convergence | Coarse and medium meshes met all targets after 1,108 and 3,596 iterations; the fine mesh was stopped after 7,215 iterations with all residuals below 1.2×10<sup>−6</sup>, when the profiles had stopped changing (change between iterations 6500 and 7000: at most 0.03 % of *u*<sub>0</sub> at *x* = *H* and 0.09 % at *x* = 2*H*) |

### 4.3 Vertical profiles on three meshes

Figure 3 compares the simulated and measured mean velocity profiles. The error measures are the root-mean-square error (RMSE) between model and measurement at the measuring stations, the mean error (model minus measurement) and the correlation coefficient, all with velocities divided by the inlet velocity *u*<sub>0</sub> (Table 7).

![Figure 3](figures/f03_nielsen_meshes.png)

**Figure 3.** Mean velocity (top) and root-mean-square velocity (bottom) at *x* = *H* and *x* = 2*H* from the inlet wall for three meshes, compared with laser-Doppler measurements [9]. The vertical axis is the distance below the ceiling divided by the room height. The model value of the rms velocity is estimated from the modelled turbulent kinetic energy as √*k*/1.1, because the steady calculation contains no resolved fluctuations.

**Table 7.** Error of the simulated mean velocity with respect to the laser-Doppler measurements (velocities divided by the inlet velocity).

| Measure | Coarse (4,400 cells) | Medium (17,600 cells) | Fine (70,400 cells) |
|:---|---:|---:|---:|
| ***Profile at *x* = *H**** | | | |
| Root-mean-square error | 0.135 | 0.155 | 0.137 |
| Mean error (model − measurement) | +0.014 | +0.019 | +0.016 |
| Correlation coefficient | 0.914 | 0.884 | 0.912 |
| RMSE without the 3 stations nearest the floor | 0.125 | 0.145 | 0.126 |
| ***Profile at *x* = 2*H**** | | | |
| Root-mean-square error | 0.072 | 0.048 | 0.090 |
| Mean error (model − measurement) | +0.009 | +0.005 | +0.028 |
| Correlation coefficient | 0.991 | 0.994 | 0.975 |
| RMSE without the 2 stations nearest the floor | 0.072 | 0.049 | 0.051 |

At *x* = 2*H* the simulation reproduces the measured profile well on all meshes (RMSE 0.05–0.09 *u*<sub>0</sub>, correlation above 0.97). At *x* = *H* the error is larger (RMSE 0.13–0.16 *u*<sub>0</sub>) and, importantly, it is the same on the coarse, medium and fine mesh. The size of the error does not depend on the mesh, which points to the physical model, not the numerics, as its source.

The shape of the jet explains the error (Table 8). At *x* = *H* the simulated jet is thinner and faster than the measured one: the peak velocity is 0.90–0.93 *u*<sub>0</sub> against 0.78 measured (15 to 19 % higher), the peak lies closer to the ceiling (0.020–0.020 *H* against 0.043 *H*), and the depth at which the velocity has fallen to half its peak is 0.091–0.095 *H* against 0.135 *H*, about 30 % less. Further down, the simulated recirculating flow is displaced: its strongest reverse flow (−0.18 to −0.15 *u*<sub>0</sub>) occurs at mid-height (0.44–0.52 *H*), whereas the measurements show a nearly uniform reverse flow of about −0.1 *u*<sub>0</sub> over the lower 40 % of the height. In the lower part of the room (below 0.7 *H* from the ceiling) the model gives a weak forward flow (mean +0.04 to +0.07 *u*<sub>0</sub>) where the measured mean is −0.11 *u*<sub>0</sub>. This region carries the largest part of the error at *x* = *H* (RMSE 0.16–0.19 *u*<sub>0</sub>), and the error there is almost entirely a systematic offset (mean error +0.16 to +0.19 *u*<sub>0</sub>). At *x* = 2*H* the jet thickness (depth to half peak 0.18–0.21 *H* against 0.20 *H*) and the position of the maximum return flow are close to the measurements, the peak velocity is 10 to 16 % too high (0.70–0.74 against 0.64 *u*<sub>0</sub>) and the maximum return velocity is 18 to 37 % too strong.

**Table 8.** Characteristics of the jet and of the return flow in the benchmark at two distances from the inlet.

| Characteristic | Measured | Coarse | Medium | Fine |
|:---|---:|---:|---:|---:|
| ***Profile at *x* = *H**** | | | | |
| Peak velocity (*u*<sub>0</sub>) | 0.78 | 0.93 | 0.90 | 0.93 |
| Distance of the peak below the ceiling (*H*) | 0.043 | 0.020 | 0.020 | 0.020 |
| Depth to half the peak velocity (*H*) | 0.135 | 0.091 | 0.095 | 0.092 |
| Depth where the velocity changes sign (*H*) | 0.413 | 0.278 | 0.240 | 0.271 |
| Strongest reverse flow (*u*<sub>0</sub>) | −0.12 | −0.15 | −0.18 | −0.15 |
| Depth of the strongest reverse flow (*H*) | 0.89 | 0.52 | 0.44 | 0.52 |
| ***Profile at *x* = 2*H**** | | | | |
| Peak velocity (*u*<sub>0</sub>) | 0.64 | 0.74 | 0.70 | 0.72 |
| Distance of the peak below the ceiling (*H*) | 0.036 | 0.020 | 0.020 | 0.020 |
| Depth to half the peak velocity (*H*) | 0.205 | 0.209 | 0.199 | 0.182 |
| Depth where the velocity changes sign (*H*) | 0.465 | 0.512 | 0.517 | 0.497 |
| Strongest reverse flow (*u*<sub>0</sub>) | −0.32 | −0.44 | −0.40 | −0.38 |
| Depth of the strongest reverse flow (*H*) | 0.96 | 0.93 | 0.95 | 0.92 |

*Depths are distances below the ceiling divided by the room height *H*; velocities are divided by the inlet velocity *u*<sub>0</sub>. The measured values are interpolated between the measuring stations.*

### 4.4 Mesh sensitivity of the benchmark

The differences between the solutions on successive meshes (L2 norm of the velocity difference, in units of *u*<sub>0</sub>) are 0.034 (coarse to medium) and 0.030 (medium to fine) at *x* = *H*, and 0.035 and 0.088 at *x* = 2*H* (Table 9). These differences do not shrink as the mesh is refined. The apparent order of convergence, which should be close to the order of the numerical scheme (between 1 and 2) if the solutions approach a mesh-independent limit, is 0.17 at *x* = *H* and −1.32 at *x* = 2*H*, and only 16 % and 36 % of the stations converge monotonically. The grid convergence index of Celik et al. [11] is based on Richardson extrapolation and presupposes monotone convergence at a known order. With the present results it would give an uncertainty of 0.30 *u*<sub>0</sub> (89 % of the solution) at *x* = *H* and cannot be computed at *x* = 2*H*, so it has no meaning here and no formal discretisation uncertainty is claimed. The sensitivity to the mesh is instead described by the differences between the solutions, 0.03 to 0.09 *u*<sub>0</sub>. The fine mesh differs most from the others at *x* = 2*H* in the lowest 5 % of the height, where the wall treatment determines the solution: if the two stations nearest the floor are excluded, the RMSE at *x* = 2*H* is 0.072, 0.049 and 0.051 on the three meshes.

**Table 9.** Differences between the benchmark solutions on successive meshes.

| Quantity | *x* = *H* | *x* = 2*H* |
|:---|---:|---:|
| L2 difference, coarse to medium (*u*<sub>0</sub>) | 0.034 | 0.035 |
| L2 difference, medium to fine (*u*<sub>0</sub>) | 0.030 | 0.088 |
| Apparent order of convergence | 0.17 | −1.32 |
| Stations with monotone convergence | 16 % | 36 % |
| RMSE with respect to the measurements, original inlet values | 0.155 | 0.044 |
| RMSE with respect to the measurements, specified inlet values | 0.155 | 0.048 |

*The last two rows compare two runs on the medium mesh, one with the inlet turbulence quantities that were first estimated and one with those of the specification.*

The inlet turbulence has little influence: with the inlet values of the specification instead of the first estimate the RMSE on the medium mesh changes from 0.155 to 0.155 at *x* = *H* and from 0.044 to 0.048 at *x* = 2*H*.

### 4.5 Flow along the ceiling and the floor

Figure 4 shows the velocity along the two horizontal lines (medium mesh). Along the ceiling the simulation follows the measured decay of the wall jet over the first 2.3 room heights, from 1.0 *u*<sub>0</sub> near the inlet to about 0.65 *u*<sub>0</sub> at *x* = 2*H*. Near the end wall the simulated jet turns away from the ceiling earlier than the measured one: the velocity falls below 0.3 *u*<sub>0</sub> at *x* = 2.44 *H* in the simulation and at 2.71 *H* in the measurement, a shift of 0.27 *H*. Since the velocity changes steeply there, this shift is responsible for a maximum error of 0.50 *u*<sub>0</sub> at *x* = 2.63 *H*, although the overall RMSE along the line is 0.19 *u*<sub>0</sub> and the correlation 0.93. Along the floor the simulation gives a weak forward flow in the first 1.8 *H* (mean +0.05 *u*<sub>0</sub>, maximum +0.10 *u*<sub>0</sub>), where the measurements show a gradual change from slightly forward to reverse flow (mean −0.05 *u*<sub>0</sub>), and a stronger reverse flow further downstream (−0.46 *u*<sub>0</sub> at *x* = 2.3 *H* against −0.32 *u*<sub>0</sub> at 2.2 *H*); the RMSE is 0.14 *u*<sub>0</sub> and the correlation 0.73.

![Figure 4](figures/f_nielsen_horizontal.png)

**Figure 4.** Mean velocity (top) and rms velocity (bottom) along a line 0.084 m below the ceiling (left) and 0.084 m above the floor (right) in the benchmark, medium mesh, compared with laser-Doppler measurements. The horizontal axis is the distance from the inlet wall divided by the room height. The model rms is estimated from the modelled turbulent kinetic energy as √*k*/1.1.

The fluctuations are underestimated by a large factor. The model-derived rms velocity, averaged along the line, is 0.059 *u*<sub>0</sub> near the ceiling and 0.039 *u*<sub>0</sub> near the floor, which is 40 % and 37 % of the measured 0.148 and 0.104 *u*<sub>0</sub>. A steady calculation represents only the turbulence that the turbulence model carries; the measured fluctuations also contain slow movements of the whole jet and of the recirculation, which a steady model cannot produce. This explanation is a hypothesis; it was not tested, because no transient calculation of the benchmark was made. The conversion from *k* to a velocity fluctuation is approximate (by about ±20 %), which is small against the observed factor of 2.5. The consequence for the office is that the turbulence intensity needed for the draught rating cannot be obtained reliably from the turbulence model and that the standard value is used instead (Section 3.6).

### 4.6 What the benchmark shows

- **The jet and the room flow are reproduced with a root-mean-square error of 0.05 to 0.09 *u*<sub>0</sub> at *x* = 2*H* and 0.13 to 0.16 *u*<sub>0</sub> at *x* = *H*.** Close to the inlet the simulated jet is too thin and too fast.
- **This error is a model-form error.** It does not change when the number of cells is increased by a factor of 16, and it does not change with the inlet turbulence. Reducing it would require a different turbulence model or a different treatment of the inlet, which was outside the scope of this study.
- **The numerical sensitivity is smaller than the model error but not negligible.** Successive meshes differ by 0.03 to 0.09 *u*<sub>0</sub> without a monotone trend, so no formal grid uncertainty can be stated.
- **The turbulence quantities are not reliable.** The modelled fluctuation level is only about 40 % of the measured one.
- **The benchmark does not test buoyancy or heat transfer.** The office results for temperature, stratification and surface heat flux are judged by the energy balance and by building-physics reference values in Section 6.

For the office, the consequence is that velocities of the supply jet and of the room flow in general are expected to carry an uncertainty of about 0.1 *u*<sub>0</sub> where *u*<sub>0</sub> is the speed of the jet, that is about 0.04 m/s at the supply speed of 0.4 m/s. This is of the same order as the mean speeds in the occupied zone (0.05 to 0.15 m/s), so velocity differences between neighbouring locations in the occupied zone, or between seats, of a few hundredths of a metre per second should not be interpreted. The 0.04 m/s is an estimate by analogy, because the geometry, the Reynolds number (2,600 against 5000), the inlet turbulence and the buoyancy of the office differ from those of the benchmark.

### 4.7 Conservation, convergence and wall resolution in the office model

**Mass.** In a steady state the mass flow out must equal the mass flow in. The two steady calculations satisfy this within 0.09 % (coarse mesh) and 0.05 % (fine mesh). In the transient calculation the outflow exceeds the inflow by 0.31 %. This is not an error: it is the thermal expansion of the warming air described by Eq. (4), which predicts a surplus of 3.06×10<sup>−4</sup> kg/s, in agreement with the 3.08×10<sup>−4</sup> kg/s found in the simulation.

**Energy.** The heat balance is analysed in Section 5.1. In summary, it closes to 1.5 W (0.35 % of the net heat flow) in the transient calculation, but the steady calculations leave 111 W (26 %) and 191 W (44 %) unaccounted, the usual signature of a solution that is not in a steady state.

**Convergence and mesh dependence.** The residuals of both steady calculations stagnated far above the criterion (Section 3.5). The refinement of the mesh, which included the supply slot, did not remove the unsteadiness: the unaccounted share of the heat balance increased from 26 % to 44 %. The two steady solutions also differ in the occupied-zone temperature (20.43 and 19.92 °C), the return temperature (21.09 and 20.45 °C) and the PMV (−0.26 and −0.38). These differences cannot be interpreted as discretisation error, because neither solution is converged; each is a snapshot of a fluctuating flow. As a consequence, no mesh-independence statement is made for the office, and no grid uncertainty is claimed for its results. The benchmark (Section 4.4) gives the order of magnitude of the mesh sensitivity of a jet-driven flow.

**Time step.** The transient calculation used time steps between 0.027 and 0.040 s (mean 0.034 s). The largest Courant number was 1.59 in the first 120 s and 1.65 in the last 15 s, slightly above the target of 1.5 because the step is adjusted from the previous step. These values are acceptable for an implicit method, but time-accuracy of the fastest-moving fluid is limited, and only the first-order Euler scheme was used.

**Wall resolution.** Table 10 gives the dimensionless wall distance *y*<sup>+</sup> on the coarse mesh at *t* = 135 s. The mesh has no boundary layers, so *y*<sup>+</sup> varies widely. On the room surfaces, the window and the luminaires the patch averages are 26 to 65, close to or within the range for which wall functions are designed (about 30 to 300), although the room shell reaches values as low as 1.0 where the flow is slow. On the occupants, desks and equipment the averages are only 3.6 to 7.4, in the buffer layer between the viscous and logarithmic regions, where wall functions are least accurate. The convective heat transfer at these surfaces, and therefore their surface temperatures, is consequently uncertain. At the window the cell size (100 mm, first cell centre 50 mm from the glass) is much larger than the thickness of the natural-convection boundary layer along a cold window, which is typically a few centimetres; this layer is not resolved, and the standard wall function that stands in for it is based on forced-convection boundary layers. The consequence for the downdraught is discussed in Section 6.4.

**Table 10.** Dimensionless wall distance *y*<sup>+</sup> on the coarse mesh at *t* = 135 s.

| Surface | Patches | Minimum | Maximum | Patch average |
|:---|---:|---:|---:|---:|
| Walls, floor, ceiling | 1 | 1.0 | 101.2 | 25.8 |
| Window | 1 | 24.3 | 94.6 | 56.8 |
| Luminaires | 1 | 45.3 | 84.6 | 64.8 |
| Occupants (head, torso, thighs, shins) | 24 | 0.6 | 21.2 | 4.5 to 6.9 |
| Desks | 4 | 0.4 | 17.4 | 3.6 to 5.0 |
| Monitors | 4 | 2.2 | 14.2 | 7.1 to 7.4 |
| Laptops | 4 | 2.2 | 7.7 | 4.5 to 6.0 |
| Cabinet | 1 | 0.3 | 18.7 | 4.7 |

*Where several patches belong to one group, the minimum and maximum are taken over all patches, and the range of the patch averages is given.*

## 5 Results

All results in this section are for the coarse-mesh transient calculation, averaged over the last 15 s (120 to 135 s), unless stated otherwise. The only exception is the heat balance, which is shown for all three calculations. The results are presented without interpretation; the critical discussion follows in Section 6.

### 5.1 Energy balance

Figure 5 and Table 11 show the heat balance of the transient calculation. The internal gains are 700.2 W: 300.0 W from the occupants, 240.0 W from the equipment and 160.2 W from the luminaires. Of this, 107.7 W (15.4 %) leaves through the window and 169.6 W (24.2 %) through the walls, floor and ceiling. The remaining 422.9 W must be taken up by the air. The extracted air carries 331.0 W (47.3 % of the gains) at a return temperature of 21.28 °C, and the air in the room stores 90.4 W (12.9 %), because its volume-mean temperature of 20.83 °C is rising by 4.21 K per hour. The four paths add up to 698.7 W, which is 1.5 W less than the gains: 0.35 % of the net heat flow and 0.21 % of the gains.

![Figure 5](figures/f02_balance.png)

**Figure 5.** Heat balance of the office in the transient calculation, 120 to 135 s. Heat flowing into the room is shown in red, heat leaving in blue. The mass flow out is larger than the mass flow in because the warming air expands.

The independent check with absolute enthalpies (Eq. (6)), which does not use the storage term, closes to 0.74 W (0.18 % of the net heat flow). The mass flow out exceeds the mass flow in by 0.31 %. This is the thermal expansion of the warming air: Eq. (4) predicts a surplus of 3.06×10<sup>−4</sup> kg/s and the calculation gives 3.08×10<sup>−4</sup> kg/s. The enthalpy carried by this surplus air, 91.1 W, equals the storage term of 90.4 W within 0.8 % (Eq. (5)).

**Table 11.** Heat balance of the three office calculations. All losses are given as positive numbers.

| Quantity | Steady, coarse mesh (iteration 3000) | Steady, fine mesh (iteration 1500) | Transient, coarse mesh (120–135 s) |
|:---|---:|---:|---:|
| ***Heat gains (W)*** | | | |
| Occupants | 310.1 | 300.0 | 300.0 |
| Equipment | 226.5 | 240.0 | 240.0 |
| Luminaires | 158.2 | 160.0 | 160.2 |
| Total gains Φ<sub>g</sub> | 694.8 | 700.0 | 700.2 |
| ***Heat leaving the room (W)*** | | | |
| Through the window Φ<sub>w</sub> | 114.3 | 133.7 | 107.7 |
| Through walls, floor and ceiling Φ<sub>f</sub> | 157.6 | 128.7 | 169.6 |
| Net heat to be taken up by the air, Φ<sub>g</sub> − Φ<sub>w</sub> − Φ<sub>f</sub> | 422.9 | 437.6 | 422.9 |
| Carried away by the ventilation air Φ<sub>v</sub> (Eq. (2)) | 311.7 | 247.0 | 331.0 |
| Stored in the room air Φ<sub>s</sub> (Eq. (3)) | 0 (steady) | 0 (steady) | 90.4 |
| Not accounted for, net − Φ<sub>v</sub> − Φ<sub>s</sub> | 111.2 (26.3 %) | 190.7 (43.6 %) | 1.5 (0.35 %) |
| ***Air*** | | | |
| Mass flow in / out (kg/s) | 0.10046 / 0.10055 | 0.10046 / 0.10051 | 0.10046 / 0.10077 |
| Return air temperature (°C) | 21.09 | 20.45 | 21.28 |
| Air temperature in the occupied zone (°C) | 20.43 | 19.92 | 20.62 |

*The percentage in brackets is the share of the net heat flow. The gains of the steady coarse calculation differ slightly from the design values because the heat fluxes were specified per unit area (Section 3.2).*

The two steady calculations do not close. 111 W (26 % of the net heat flow) on the coarse mesh and 191 W (44 %) on the fine mesh are not explained by the ventilation term, although the mass flow balances to within 0.1 % in both. The heat loss through the window and through the other surfaces also differs between the three calculations: 114, 134 and 108 W for the window (a spread of 26 W) and 158, 129 and 170 W for the walls, floor and ceiling (a spread of 41 W). The calculations differ in mesh and in their state of convergence, so this spread cannot be assigned to a single cause.

### 5.2 Mean flow and temperature field

Figure 6 shows the time-averaged flow. Streamlines are lines that follow the direction of the time-averaged velocity, and a recirculation cell is a region in which the air moves round in a closed loop. In the plan view at head height most of the air moves at 0.05 to 0.15 m/s. A stream with speeds of 0.2 to 0.3 m/s runs from the region in front of the supply slot towards the window through the aisle between the two window-side desks (around *x* = 3 m, *y* = 3.0 to 3.6 m). It divides along the window and the air returns along the side walls, so that the plan shows two large recirculation cells, one in each half of the room. At *x* = 3.15 m, *y* = 3.20 m in this aisle the time-mean speed is 0.29 m/s at an air temperature of 20.6 °C; the highest time-mean speed in the occupied region of the plane is 0.33 m/s.

![Figure 6](figures/f_flow_mean.png)

**Figure 6.** Time-averaged (120 to 135 s) air speed with streamlines (left) and air temperature (right) in a horizontal plan at head height of a seated person, *z* = 1.1 m (top), and in a vertical section at *x* = 1.7 m through seats 1 and 3 (bottom). The green line is the supply slot, the green rectangle the return opening, the blue line the window, the dashed rectangles the desks and the circles or white shapes the occupants.

In the section through seats 1 and 3 (Figure 6, bottom) the supply jet is visible as a band with a time-mean speed of 0.15 to 0.3 m/s that runs from the slot towards the window and down to about *y* = 2.9 m, *z* = 1.6 m, where the flow turns into a recirculation. The air supplied at 18 °C can be distinguished from the room air only within roughly half a metre of the slot. The temperature maps show warm strips above the monitors and warm layers around the bodies. In the section through seats 1 and 2 (Figure 7) the warm plumes above the occupants, rising streams of warm air above a heat source, reach time-mean speeds of 0.2 to 0.27 m/s and lean towards the middle of the room. The air temperature is layered: in both sections the air below the ceiling is 21.5 to 22 °C and the air near the floor 19.5 to 20.5 °C. On the four vertical lines beside the occupants the temperature rises from 19.6–20.1 °C at 0.05 m to 20.5–22.2 °C at 2.7 m.

![Figure 7](figures/f_flow_y10.png)

**Figure 7.** Time-averaged (120 to 135 s) air speed with streamlines (top) and air temperature (bottom) in the vertical section *y* = 1.0 m through the two occupants in the row far from the window. The grey rectangle at the right is the cabinet.

**Table 12.** Air speed and temperature in the occupied region of the two horizontal planes (area-weighted, time-averaged over 120 to 135 s).

| Quantity | *z* = 1.1 m (head) | *z* = 0.1 m (ankles) |
|:---|---:|---:|
| Area of the occupied region (m<sup>2</sup>) | 14.7 | 15.0 |
| Mean air speed (m/s) | 0.088 | 0.069 |
| Median air speed (m/s) | 0.082 | 0.063 |
| 95th percentile of air speed (m/s) | 0.171 | 0.164 |
| Maximum air speed (m/s) | 0.334 | 0.206 |
| Share of the area with speed below 0.10 m/s | 69 % | 82 % |
| Share of the area with speed above 0.15 m/s | 8.3 % | 6.6 % |
| Share of the area with speed above 0.20 m/s | 2.9 % | 0.02 % |
| Mean air temperature (°C) | 20.82 | 20.13 |
| Share of the area below 20 °C | 0.0 % | 66.2 % |
| Share of the area above 26 °C | 0.7 % | 0.8 % |

*The occupied region is the rectangle from 0.5 m to 5.5 m in x and from 0.5 m to 3.5 m in y. Speeds are time averages of the magnitude of the velocity. At head height the area above 26 °C lies over the monitors.*

Most of the occupied region has a low air speed (Table 12): the area-weighted mean is 0.09 m/s at head height and 0.07 m/s at ankle height, and 69 % and 82 % of the area have a speed below 0.1 m/s. Speeds above 0.2 m/s occur on 2.9 % of the area at head height, mainly in the stream that crosses the aisle between the window-side desks. At ankle height the highest speeds are found in the strip next to the window (Section 5.5).

### 5.3 Unsteadiness

The flow does not settle to a steady state. Figure 8 shows the instantaneous air speed in the section through seats 1 and 3 at three times within the averaging window. The jet descends from the slot as a narrow band of air moving at 0.2 to 0.35 m/s, but its path changes: at 120.0 s the band is nearly straight and reaches a height of about 1.7 m, at 127.6 s it ends in a patch of fast air at about 2 m, and at 135.0 s it bends towards the window at about 2.2 m. The time-averaged jet of Figure 6 is the mean of such varying states.

![Figure 8](figures/f_snapshots.png)

**Figure 8.** Instantaneous air speed in the section *x* = 1.7 m at three times within the averaging window. The supply slot is at the top (green), the window at the right, and the white shapes are the occupants.

Figure 9 follows the air speed and temperature at the four breathing points during the whole run. The signals vary irregularly with periods of tens of seconds and do not settle to constant values. Over the whole run the air temperature at a breathing point varies by 1.5 to 2.1 K from its lowest to its highest value, and the speed ranges from 0.01 to 0.37 m/s (Table 13). The point at seat 2 is persistently the warmest and fastest: in the last 15 s its mean temperature is 22.4 °C, which is 1.8 K above the mean of the occupied zone, and its mean velocity vector, (−0.00, 0.01, 0.29) m/s, is almost purely upward. This point lies in a rising stream of warm air from the body of the occupant. At the other three points the vertical component of the mean velocity is only 0.02–0.08 m/s and the air is 0.2 to 1.1 K warmer than the occupied-zone mean.

![Figure 9](figures/f07_breathing_zone.png)

**Figure 9.** Air speed (top) and air temperature (bottom) at the four breathing points, 0.25 m in front of the face of each occupant, during the whole calculation. The grey band is the averaging window.

**Table 13.** Air speed and temperature at the breathing points (0.25 m in front of the face, *z* = 1.25 m).

| Quantity | Seat 1 | Seat 2 | Seat 3 | Seat 4 |
|:---|---:|---:|---:|---:|
| ***Averaging window, 120 to 135 s*** | | | | |
| Mean air speed (m/s) | 0.099 | 0.289 | 0.159 | 0.104 |
| Mean vertical velocity, positive upwards (m/s) | 0.017 | 0.287 | 0.077 | 0.074 |
| Mean horizontal speed (m/s) | 0.097 | 0.010 | 0.123 | 0.070 |
| Resolved fluctuation *u*′ (m/s) | 0.008 | 0.019 | 0.046 | 0.017 |
| Fluctuation relative to the mean speed | 8 % | 6 % | 29 % | 16 % |
| Mean air temperature (°C) | 20.80 | 22.39 | 21.75 | 20.94 |
| ***Whole run, 0 to 135 s*** | | | | |
| Range of air speed (m/s) | 0.05–0.28 | 0.04–0.33 | 0.01–0.28 | 0.06–0.37 |
| Mean air speed (m/s) | 0.105 | 0.257 | 0.141 | 0.125 |
| Air temperature, highest minus lowest (K) | 1.55 | 2.08 | 1.64 | 1.89 |

*The resolved fluctuation is the root-mean-square deviation of the three velocity components from their 15-s means, taken over the 76 stored samples (0.2 s apart). It is the unsteady motion that the calculation computes directly; the turbulence represented by the model is not included.*

Because the signals have not settled, the 15-s means depend on the chosen window. The mean speed in the window differs from the mean over the whole 135 s by −6, +12, +13 and −17 % at the four points. A stable estimate would need a longer record than the 135 s available. Figure 10 maps the resolved fluctuation. It is small in most of the room (area mean 0.012 m/s and 95th percentile 0.033 m/s at head height). The largest values occur around *x* = 2 to 3 m, *y* = 2.5 to 3.5 m in the plan and at *y* = 2.6 to 2.9 m, *z* = 1.5 to 2.2 m in the section, below the end of the jet, with a maximum of 0.09 m/s in the section. In the front half of the room the fluctuation is mostly below 0.01 m/s.

![Figure 10](figures/f08_fluctuation.png)

**Figure 10.** Resolved velocity fluctuation (root-mean-square deviation of the velocity from its mean over 120 to 135 s) in the plan at *z* = 1.1 m (left) and in the section *x* = 1.7 m (right). The turbulence represented by the model is not included.

### 5.4 Thermal comfort in the occupied zone

The volume-averaged comfort indicators (Table 14) are close to neutral and slightly cool. In the whole occupied zone the PMV is −0.23 and the PPD 6.2 %, at an operative temperature of 20.8 °C and an air temperature of 20.6 °C. The four seat zones differ little: the PMV lies between −0.23 and −0.21, and the PPD between 6.0 and 6.4 %. These values satisfy the limits of Category B (PPD below 10 %, \|PMV\| ≤ 0.5) at every seat. They are just outside Category A (PPD below 6 %, \|PMV\| ≤ 0.2).

**Table 14.** Comfort indicators in the occupied zone and in the zone around each seat (volume averages, 120 to 135 s).

| Zone | Air temperature (°C) | Operative temperature (°C) | Air speed (m/s) | PMV | PPD (%) |
|:---|---:|---:|---:|---:|---:|
| Occupied zone | 20.62 | 20.80 | 0.082 | −0.23 | 6.2 |
| Seat 1 | 20.75 | 20.87 | 0.092 | −0.22 | 6.1 |
| Seat 2 | 20.67 | 20.83 | 0.064 | −0.21 | 6.0 |
| Seat 3 | 20.87 | 20.93 | 0.109 | −0.23 | 6.4 |
| Seat 4 | 20.77 | 20.88 | 0.087 | −0.22 | 6.1 |

*Clothing 1.0 clo, metabolic rate 1.2 met, relative humidity 40 %. The operative temperature is calculated by the OpenFOAM comfort function with one mean radiant temperature for the whole room.*

On the horizontal planes the picture is the same (Table 15 and Figure 11). The mean PMV of the occupied region is −0.21 at head height and −0.28 at ankle height, where the air is 0.7 K cooler and the radiant temperature is the same. The PMV is within the limits of Category B on 99.0 % of the area at head height and on 99.2 % at the ankles, but within the limits of Category A on only 30 % and 0.3 %. The lowest PMV, −0.54, is found in the aisle between the window-side desks, at *x* = 3.15 m and *y* = 3.20 m, where the stream described in Section 5.2 arrives; no one sits at this location. It is slightly outside the limit of Category B, and 1.4 % of the area at head height has a PPD above 10 %.

**Table 15.** Comfort statistics on the two horizontal planes (area-weighted over the occupied region, 120 to 135 s).

| Quantity | *z* = 1.1 m (head) | *z* = 0.1 m (ankles) |
|:---|---:|---:|
| Mean PMV | −0.21 | −0.28 |
| Lowest PMV | −0.54 at (3.1, 3.2) m | −0.48 at (1.3, 3.2) m |
| Mean PPD (%) | 6.2 | 7.1 |
| Area with \|PMV\| ≤ 0.2 (Category A) | 29.7 % | 0.3 % |
| Area with \|PMV\| ≤ 0.5 (Category B) | 99.0 % | 99.2 % |
| Area with \|PMV\| ≤ 0.7 (Category C) | 99.6 % | 99.3 % |
| Area with PPD above 10 % | 1.4 % | 1.0 % |
| Mean draught rating, ISO equation (%) | 7.6 | 5.3 |
| Mean draught rating, built-in function (%) | 4.8 | 3.5 |
| Area with draught rating above 10 % | 27.3 % | 17.6 % |
| Area with draught rating above 20 % | 4.7 % | 4.8 % |
| Highest draught rating, ISO equation | 41 % at (3.1, 3.2) m | 26 % at (1.5, 3.1) m |

*The draught rating is calculated from the time-mean speed and temperature with a turbulence intensity of 40 %. At ankle level 66 % of the area is below 20 °C, outside the range of validity of the equation (20 to 26 °C), so the ankle values are indicative. The PMV is a whole-body index; the values at 0.1 m show the local conditions only.*

The draught rating at neck height is 7.6 % on average, with values above 10 % on 27 % of the occupied area and above 20 % on 4.7 % (Table 15). The high values lie beside the bodies and the monitors and in the aisle where the stream arrives (Figure 11, bottom right); the highest, 41 %, is at the location of the lowest PMV. The draught rating calculated by the built-in OpenFOAM function is lower, 4.8 % on average.

![Figure 11](figures/f09_comfort_maps.png)

**Figure 11.** Time-averaged (120 to 135 s) maps at head height (*z* = 1.1 m): air temperature, predicted mean vote (PMV), predicted percentage dissatisfied (PPD) and draught rating at neck level. The hot strips are the monitors; the high draught ratings beside bodies and monitors are the effect of their own warm plumes.

![Figure 12](figures/f10_comfort_seats.png)

**Figure 12.** Comfort around each seat. Left and centre: PMV and PPD as volume averages of the seat zones, with the standard deviation over the averaging window as error bars; the dashed line is the occupied zone as a whole and the dotted red lines are the limits of Category B. Right: draught rating on the vertical line 0.45 m beside each occupant at neck level (circles) and ankle level (squares); the dotted lines are the limits of Categories A (10 %) and B (20 %).

### 5.5 Vertical temperature difference and draught

The air temperature difference between head (1.1 m) and ankles (0.1 m) is small at all four seats (Table 16 and Figure 13): 0.5 to 0.9 K, which according to Eq. (15) corresponds to 0.5 to 0.7 % dissatisfied, well below the 3 % of Category A. Over the full height from 0.05 m to 2.7 m the temperature on the same lines rises by 0.9 to 2.1 K; the smallest rise is on the line of seat 4, where the temperature falls again above 2.3 m. The draught rating at the neck, evaluated on the lines beside the occupants, is 1–7 % and at the ankles 0–8 %; both are below the 10 % of Category A.

**Table 16.** Vertical air temperature difference and draught rating beside each occupant (vertical lines 0.45 m to the side, 120 to 135 s).

| Quantity | Seat 1 | Seat 2 | Seat 3 | Seat 4 |
|:---|---:|---:|---:|---:|
| Air temperature at 1.1 m (°C) | 20.68 | 20.65 | 20.74 | 20.63 |
| Air temperature at 0.1 m (°C) | 19.83 | 19.78 | 20.24 | 19.75 |
| Difference head minus ankle (K) | 0.85 | 0.88 | 0.50 | 0.89 |
| Percentage dissatisfied caused by the difference (%) | 0.65 | 0.66 | 0.48 | 0.67 |
| Air speed at 1.1 m / 0.1 m (m/s) | 0.070 / 0.071 | 0.061 / 0.033 | 0.084 / 0.076 | 0.052 / 0.087 |
| Draught rating at the neck, ISO equation (%) | 4.9 | 3.3 | 7.1 | 1.1 |
| Draught rating at the ankles, ISO equation (%) | 5.4 | 0.0 | 6.0 | 8.1 |

*The lines are 0.45 m to the +x side of each occupant, at the y position of the seat. The lines at seats 3 and 4 do not pass through the shins of the occupants, which are under the desks at y = 3.05 m.*

![Figure 13](figures/f11_vertical.png)

**Figure 13.** Time-averaged air temperature (left) and air speed (right) on vertical lines 0.45 m beside each occupant. The horizontal dotted lines mark the head level (1.1 m) and ankle level (0.1 m) of a seated person.

On all four lines the air speed is below 0.11 m/s from the floor up to 1.0 m (Figure 13, right). The two lines in the left half of the room, at seats 1 and 3, show speeds of about 0.2 m/s between 1.5 and 2.1 m, whereas the lines in the right half stay below 0.17 m/s over the full height. These lines, however, do not capture the conditions at the feet of the two window-side occupants, whose shins are under the desks. The ankle-level plane (Figure 14) shows that the highest speeds at floor level occur next to the window: in the strip *y* = 3.0 to 3.5 m, which includes the shins of the window-side occupants, the mean speed is 0.13 m/s at an air temperature of 20.7 °C, compared with 0.05 m/s at 20.0 °C in the strip *y* = 0.5 to 1.5 m and 0.07 m/s at 20.1 °C in the occupied region as a whole. The air in the window-side strip is therefore faster and not cooler than the air in the rest of the plane.

![Figure 14](figures/f12_ankle.png)

**Figure 14.** Time-averaged draught rating (left), air speed (centre) and air temperature (right) at ankle level (*z* = 0.1 m). The dark spots at the desks are the shins of the occupants; the dashed rectangles are the seat zones.

In the footprints of the seats of the window-side occupants the ankle-level draught rating averages 10.7 % (seat 3) and 9.4 % (seat 4) (Table 17), with 43 % and 39 % of the footprint above 10 % and local values up to 26 % and 24 %. At the two seats farther from the window the means are 5.7 % (seat 1) and 0.2 % (seat 2). At neck height the means in the footprints are 9.9, 5.7, 9.7 and 7.8 % for seats 1 to 4. The footprints include the warm plumes of the monitors, which the draught equation treats like any other air movement.

**Table 17.** Draught rating inside the footprint of each seat (area-weighted over the seat zone, ISO equation with a turbulence intensity of 40 %, 120 to 135 s).

| Quantity | Seat 1 | Seat 2 | Seat 3 | Seat 4 |
|:---|---:|---:|---:|---:|
| ***Neck level, *z* = 1.1 m*** | | | | |
| Mean draught rating (%) | 9.9 | 5.7 | 9.7 | 7.8 |
| Share of the footprint above 10 % | 48 % | 12 % | 47 % | 29 % |
| ***Ankle level, *z* = 0.1 m*** | | | | |
| Mean draught rating (%) | 5.7 | 0.2 | 10.7 | 9.4 |
| Share of the footprint above 10 % | 6 % | 0 % | 43 % | 39 % |
| Highest draught rating (%) | 17 | 5 | 26 | 24 |

*The footprint of a seat is the area of its seat zone (1.2 m × 1.5 m). Seats 1 and 2 are in the row far from the window and seats 3 and 4 in the row near the window.*

### 5.6 Conditions at the window

Along the glass, 0.1 m from it, the time-mean vertical velocity is directed downwards over the whole height (Figure 15, left) but is weak: between 0.042 and 0.061 m/s at the height of the glass (mean 0.049 m/s), with a maximum of 0.067 m/s at a height of 0.63 m, below the lower edge of the glass. The air temperature on this line lies between 19.7 and 21.8 °C. At floor level (0.15 m above the floor) the speed away from the window reaches 0.117 m/s at 0.11 m from the glass (Figure 15, right), and the lowest air temperature within 0.4 m of the glass at this height is 19.6 °C, 1.0 K below the mean of the occupied zone (20.6 °C). At the heights of 0.5 m and 0.88 m the highest speeds are 0.14 and 0.22 m/s and occur 0.65 and 0.78 m from the glass. The latter peak lies in the aisle where the stream described in Section 5.2 arrives, so it belongs to the circulation of the room and not to a current from the glass.

![Figure 15](figures/f13_window.png)

**Figure 15.** Conditions near the window (120 to 135 s). Left: vertical air velocity on the line 0.1 m from the glass (negative is downwards); the shaded band is the height of the glass. Right: air speed along three horizontal lines at heights of 0.15, 0.5 and 0.88 m, from the room towards the window.

The inner surface temperature of the window in the steady coarse calculation is 5.8 °C, and the heat loss through the window is 114 W in the steady and 108 W in the transient calculation (Table 11). These values are examined in Section 6.2 and Section 6.4.

## 6 Critical discussion

Section 5 describes what the model computes. This section asks how far the results can be trusted and what they mean for the building, by testing them against the principles of Section 2. It follows the objectives of Section 1: conservation of energy (Section 6.1), heat transfer at the room surfaces (Section 6.2), ventilation and energy demand (Section 6.3), airflow and draught (Section 6.4), thermal comfort (Section 6.5) and the strength of the evidence as a whole (Section 6.6).

### 6.1 Conservation of energy and state of the room

The heat balance of the transient calculation closes: the unaccounted part is 1.5 W, 0.35 % of the net heat flow, and the check with absolute enthalpies leaves 0.74 W. The mass flows, surface heat fluxes and temperatures extracted from the calculation are therefore consistent with each other, and the numerical method conserves energy when it is run in its time-dependent form. The balance also shows that the room was not in equilibrium: the storage term of 90 W is 13 % of the gains and 21 % of the net heat flow, and it is carried by the thermal expansion of the air that leaves the room (Section 5.1).

How far is the room from equilibrium? The nominal time constant of the ventilation is 13.3 min, so the 135 s of the run cover 0.17 of it. Because heat is also lost through the envelope, the air temperature of the model follows a shorter time constant, the heat capacity of the air (77 kJ/K) divided by the sum of the ventilation and envelope conductances (101 + 70 W/K), which is 7.5 min. The model has no heat capacity in its walls and furniture, so this is the whole thermal response of the calculation. The lumped balance with the conductances of the model (Table 19) gives an equilibrium return temperature of 21.8 °C, 0.54 K above the 21.28 °C reached at 135 s. A gap of this size, divided by the time constant, predicts a warming rate of 4.3 K per hour, which agrees with the 4.2 K per hour found in the calculation. The room of the model would therefore continue to warm, by roughly 0.5 K, within about 23 minutes (three time constants), and the results of Section 5.4 describe an intermediate state that is about 0.5 K cooler than the equilibrium of the same model. In a real room the thermal mass of the building would slow this approach considerably.

The steady calculations behave differently. Neither closes: 111 W (26 %) and 191 W (44 %) of the net heat flow are not carried away by the ventilation, and the return air is 0.2 K (coarse mesh) and 0.8 K (fine mesh) cooler than in the transient calculation. A steady solver iterates towards a state in which nothing changes with time. When the flow itself is unsteady, such a state does not exist, the iteration does not converge, and the conservation laws are not satisfied by the last iterate. The residuals of both runs stopped at 10<sup>−3</sup> to 10<sup>−2</sup> (Section 3.5), and refining the mesh from 675,182 to 1,656,338 cells, including the supply slot from 1 to 8 cells across, did not cure the problem: the imbalance became larger in relative terms. It is therefore a property of the flow, not of the mesh. A steady calculation of this room gives maps that look plausible but are not a solution of the equations, and the heat balance is a more sensitive indicator of this than the residual plot. For buoyant, partly separated flows in rooms the transient calculation is the appropriate tool.

A closed energy balance is a necessary condition for a reliable result, not a sufficient one. It shows that the calculation conserves energy given its boundary conditions; whether the boundary conditions represent a real room is a separate question, examined next.

### 6.2 Surface heat transfer and thermal radiation

In the model, the heat flow through the envelope is the result of two resistances in series: the inner film, which the CFD calculates from the near-wall flow, and a fixed resistance *R*<sub>b</sub> for the rest of the construction and the outer film (Section 3.2). Because the model has no radiation, its inner film is convective only. The standard inner film of Eq. (7) contains both parts, and about 67 % of it is radiative (Section 2.2). Table 18 compares the two.

**Table 18.** Heat transfer through the envelope: standard inner film and CFD model.

| Quantity | Window | Walls, floor and ceiling |
|:---|---:|---:|
| Area (m<sup>2</sup>) | 4.5 | 92.9 |
| *R*<sub>b</sub>, rest of the construction (m<sup>2</sup> K/W) | 0.227 | 0.667 |
| *U*-value with the standard inner film *R*<sub>si</sub> = 0.13 (W/(m<sup>2</sup> K)) | 2.80 | 1.255 |
| Inner surface temperature expected with the standard film (°C) | 13.1 | 20.2 |
| Inner surface temperature in the CFD, steady coarse run (°C) | 5.8 | 19.1 |
| Heat loss expected with the standard film (W) | 259.7 | 305.3 |
| Heat loss in the CFD, steady / transient (W) | 114.3 / 107.7 | 157.6 / 169.6 |
| CFD loss as a share of the expected loss | 41–44 % | 52–56 % |
| Effective inner film coefficient of the CFD (W/(m<sup>2</sup> K)) | 1.73 | 1.30 |
| Conductance with the standard film (W/K) | 12.6 | 116.6 |
| Conductance delivered by the model (W/K) | 5.2 | 64.8 |
| Ratio standard / model | 2.4 | 1.8 |

*The expected values are calculated for the occupied-zone air temperature of the transient calculation (20.62 °C) as room temperature, 0 °C outdoors and neighbouring rooms at 18 °C. The standard inner film is 1/*R*<sub>si</sub> = 7.69 W/(m<sup>2</sup> K), of which 5.14 W/(m<sup>2</sup> K) is radiative. The effective coefficient of the CFD is the heat flux divided by the difference between the zone air temperature and the surface temperature.*

The window is the clearest case. Its inner surface is 5.8 °C in the model, 7.3 K colder than the 13.1 °C that the standard film gives, and the heat lost through it, 108–114 W, is 41–44 % of the 260 W expected. The effective coefficient of the model, 1.7 W/(m<sup>2</sup> K) at the window and 1.3 at the other surfaces, is of the order of the convective part of the standard film (2.5 W/(m<sup>2</sup> K)); the radiative part, 5.1 W/(m<sup>2</sup> K), is absent. The boundary layer on the window is also not resolved: the first cell is 100 mm thick on the coarse mesh and the wall distance *y*<sup>+</sup> lies between 24 and 95 (Table 10), so the wall function is applied to a thin, buoyancy-driven layer for which it was not developed. The envelope as a whole then conducts 70 W/K instead of 129 W/K, a factor of 1.85: at the temperatures of the CFD, standard films would transmit 565 W instead of the 277 W of the model (2.0 times as much).

Two practical consequences follow. First, a model with these conductances would underestimate the transmission heat loss, and with it the heating demand of the room. Second, it would mislead on condensation. The dew point of air at 20.6 °C and the relative humidity of 40 % assumed for the comfort calculation (the temperature below which water vapour condenses) is 6.5 °C. The model’s window surface, 5.8 °C, is below it, whereas the standard film gives a surface temperature 6.6 K above it. Moisture is not part of the model, so the comparison shows only how a model error of this kind would translate into a wrong design conclusion.

The heated surfaces show the same deficiency in the opposite direction. With a fixed convective heat flux and no radiation, the surfaces can lose their heat only to the air, and they must become hot to do so: in the steady coarse run the area-weighted surface temperature is 32 °C on the occupants, 57 °C on the equipment and 79 °C on the luminaires. In reality a large part of this heat is exchanged by radiation, and the surfaces are much cooler. These surface temperatures are artefacts of the missing radiation and should not be read as predictions; they also influence the radiant temperature used in the comfort calculation (Section 6.5).

**Lumped balance with standard films.** The consequence for the room temperature is estimated with Eq. (20) (Table 19). Fed with the conductances of the model, the lumped balance gives a room temperature of 21.2 °C, close to the 20.6 °C of the CFD at 135 s; the difference is the warming still to come (Section 6.1). This agreement shows that the lumped balance represents the CFD model well. With the standard films the same balance gives 19.8 °C, 1.4 K lower. The heat leaves differently: window 249 W, fabric 206 W and ventilation 245 W, against 108, 170 and 331 W in the CFD. The variants in Table 19 test the assumptions of the comparison. The result is most sensitive to the temperature of the neighbouring rooms, which was set to 18 °C in the model: at 16 °C the room would be 1.0 K cooler and at 20 °C 1.0 K warmer. The standard film (0.10 to 0.17 m<sup>2</sup> K/W), the temperature difference between return air and room (0.3 to 1.1 K) and the heat gains (650 to 750 W) change the result by less than 0.5 K. In every variant the room with standard films is cooler than the model, by 0.4 to 2.4 K.

**Table 19.** Whole-room heat balance (Eq. (20)) with the conductances of the model and with standard surface films, and sensitivity of the standard-film result.

| Case | Room air (°C) | Return air (°C) | Window loss (W) | Fabric loss (W) | Heat to air flow (W) | PMV | PPD (%) |
|:---|---:|---:|---:|---:|---:|---:|---:|
| ***Conductances of the model*** | | | | | | | |
| Conductances delivered by the CFD model | 21.2 | 21.8 | 110 | 204 | 385 | −0.11 | 5.3 |
| ***Standard surface films, *R*<sub>si</sub> = 0.13 m<sup>2</sup> K/W*** | | | | | | | |
| Reference case | 19.8 | 20.4 | 249 | 206 | 245 | −0.42 | 8.7 |
| Neighbouring rooms at 16 °C | 18.8 | 19.4 | 236 | 321 | 143 | −0.64 | 13.6 |
| Neighbouring rooms at 20 °C | 20.8 | 21.4 | 262 | 91 | 347 | −0.20 | 5.8 |
| *R*<sub>si</sub> = 0.10 m<sup>2</sup> K/W | 19.6 | 20.3 | 270 | 198 | 232 | −0.45 | 9.2 |
| *R*<sub>si</sub> = 0.17 m<sup>2</sup> K/W | 19.9 | 20.6 | 226 | 214 | 261 | −0.38 | 8.1 |
| Return air 0.3 K warmer than the room | 19.9 | 20.2 | 251 | 224 | 225 | −0.38 | 8.1 |
| Return air 1.1 K warmer than the room | 19.6 | 20.7 | 247 | 183 | 270 | −0.46 | 9.5 |
| Internal gains 650 W | 19.6 | 20.2 | 246 | 181 | 223 | −0.47 | 9.6 |
| Internal gains 750 W | 20.0 | 20.6 | 252 | 231 | 267 | −0.37 | 7.9 |

*All cases: internal gains 700 W, supply air 84 L/s at 18 °C, outdoor temperature 0 °C, neighbouring rooms at 18 °C, and a return air temperature 0.66 K above the room temperature (the CFD value) unless the case states otherwise. PMV and PPD are calculated for a uniform room (air temperature equal to radiant temperature), 1.0 clo, 1.2 met, 0.08 m/s and 40 % relative humidity.*

**Radiant asymmetry caused by the window.** A cold window affects an occupant not only through the room air but also by radiation. The radiant temperature asymmetry of a seat towards the window, calculated by integrating the view factor between a point at head height and the window (Section 3.7), is 1.4–1.5 K at the seats far from the window and 3.4–3.6 K at the seats near the window with the window temperature of the model, and 0.7–1.7 K with the standard film (Table 20). The percentage of dissatisfied people caused by it, calculated with Eq. (16), does not exceed 0.5 %, and the mean radiant temperature at the seats falls by at most 1.1 K, which changes the PMV by at most 0.11. The window subtends only a small part of the field of view of an occupant (view factor of a sphere 0.03 to 0.09). Radiation to the window is therefore not a comfort problem in this room, although it matters for the energy balance of the room, where it carries more than half of the heat exchange at inner surfaces near room temperature.

**Table 20.** Effect of the window on the radiant environment of each seat, calculated with the window temperature of the CFD model and with the standard film.

| Seat | Asymmetry Δ*t*<sub>pr</sub> (K) | Dissatisfied PD (%) | Change of mean radiant temperature (K) | Change of PMV |
|:---|---:|---:|---:|---:|
| Seat 1 (far from window) | −1.4 / −0.7 | 0.22 / 0.17 | −0.40 / −0.19 | −0.037 / −0.018 |
| Seat 2 (far from window) | −1.5 / −0.7 | 0.22 / 0.17 | −0.41 / −0.20 | −0.038 / −0.019 |
| Seat 3 (near window) | −3.4 / −1.6 | 0.43 / 0.23 | −1.07 / −0.51 | −0.101 / −0.048 |
| Seat 4 (near window) | −3.6 / −1.7 | 0.47 / 0.25 | −1.13 / −0.55 | −0.107 / −0.051 |

*Each cell gives the value with the window temperature of the CFD model (5.8 °C) before the slash and with the standard film (13.1 °C) after it. The other surfaces are taken at 19.5 °C.*

### 6.3 Ventilation rate and energy demand

The model supplies 84 L/s, which is 4.5 air changes per hour, 21 L/s per person or 3.5 L/(s m<sup>2</sup>). For comparison, the requirement of EN 16798-1 for Category II in a low-polluting building is 44.8 L/s (2.4 air changes per hour, Eq. (17)), so the supply is 1.9 times the requirement, and it is 5.25 times the lower limit of 4 L/s per person (16 L/s) that the standard sets for the total rate. The model therefore describes a generously ventilated room. Whether the higher rate is needed for air quality cannot be said, because pollutants were not simulated.

The heat needed to warm the supplied air is the largest energy flow in the room. Heating 0.100 kg/s of air from 0 °C to the supply temperature of 18 °C takes 1817 W (Eq. (18)), which is 2.6 times the internal gains of 700 W. The heat balance of the room explains why this is a poor match for a room at 0 °C outdoors. With standard films the envelope loses 614 W when the room is at 21 °C and the neighbouring rooms at 18 °C. The internal gains are 114 % of this loss, so that only 86 W has to be removed by the ventilation. The 84 L/s supplied at 18 °C remove 245 W and cool the room to 19.8 °C. To hold 21 °C the supply air would have to be at 20.8 °C, that is almost at room temperature, and heating it from 0 °C would take 2108 W. The room has a surplus of heat at 0 °C outdoors only in comparison with the transmission loss of the envelope; relative to the heating of the ventilation air, the gains are small.

**Table 21.** Ventilation options for holding the room at 21 °C at 0 °C outdoors (standard surface films, neighbouring rooms at 18 °C, no heat recovery unless stated).

| Option | Flow (L/s) | Air changes per hour | Per person (L/s) | Supply air (°C) | Heating power (W) | Balance-point outdoor temperature (°C) |
|:---|---:|---:|---:|---:|---:|---:|
| Design flow of the model | 84 | 4.5 | 21 | 20.8 | 2108 | 18.5 |
| EN 16798-1, Category II, low-polluting building | 44.8 | 2.4 | 11.2 | 20.1 | 1084 | 16.3 |
| Lower limit of 4 L/s per person | 16 | 0.9 | 4 | 17.2 | 332 | 10.4 |
| Design flow with heat recovery, effectiveness 50 % (assumed) | 84 | 4.5 | 21 | 20.8 | 1054 | – |
| Design flow with heat recovery, effectiveness 70 % (assumed) | 84 | 4.5 | 21 | 20.8 | 632 | – |

*The supply air temperature and the heating power are those needed to hold the room at 21 °C with the internal gains of 700 W, a return air temperature 0.66 K above the room temperature and an air density of 1.2 kg/m<sup>3</sup>. The balance-point temperature is the outdoor temperature below which the unheated outdoor air can no longer hold the room at 21 °C. Heat recovery is a heat exchanger that transfers heat from the extracted air to the supplied air; its effectiveness is the share of the heating that it saves.*

Table 21 shows how strongly the energy demand depends on the ventilation rate. Reducing the flow to the Category II requirement halves the heating power, from 2108 to 1084 W, and lowers the outdoor temperature below which heating is needed from 18.5 to 16.3 °C. The design flow would need heating whenever the outdoor temperature is below 18.5 °C, which is for most of a heating season. Heat recovery with an effectiveness of 70 % (an assumed value, as is the 50 %) would bring the heating power at the design flow down to 632 W. At the lower limit of 4 L/s per person the supply air would have to be at 17.2 °C, 3.8 K below the room temperature, to remove the 86 W, and it would need only 332 W of heating (16 % of the design value). The standard sets this rate as a minimum for the total ventilation, not as a design target: the Category II requirement is 2.8 times higher. These figures follow from the flow rate and the building-physics balance, not from the CFD calculation; the CFD adds the information on how the air is distributed.

The temperature effectiveness of the model is 1.25 (Eq. (19)): the extracted air is 0.66 K warmer than the mean of the occupied zone, because the warm air collects below the ceiling, where the return opening is. The ventilation therefore removes heat more effectively than a perfectly mixed system would, and the supply jet, which is directed away from the return, does not short-circuit to it. This says nothing about the removal of pollutants, which depends on the distribution of the pollutant sources and is not part of this study.

### 6.4 Airflow, stratification and draught

**The supply jet and the mixing of the room.** The jet leaves the slot at 0.40 m/s with a Reynolds number of 2632 (the ratio of inertial to viscous forces, here based on the slot height of 0.1 m) and an Archimedes number of 0.07, calculated with the 3.3 K temperature difference between room and supply air (Section 2.4). The jet is thus dominated by its momentum, not by buoyancy. It entrains room air, and its temperature contrast with the room disappears within about half a metre of the slot, while its momentum carries it on as a band of 0.15 to 0.3 m/s over more than a metre (Section 5.2). The mean air speed in the occupied zone is 0.09 m/s at head height, and 69 % of the area has a speed below 0.1 m/s. Such low speeds are the intended result of mixing ventilation. The vertical temperature differences are small: 0.5 to 0.9 K between head and ankles, which causes 0.5 to 0.7 % dissatisfied against the limit of 3 % of Category A. Over the full height the temperature rises by 0.9 to 2.1 K, and the return air is 0.7 K warmer than the occupied zone. The room is well mixed up to head height and has a warm layer below the ceiling.

**Plumes and the breathing zone.** The occupants and the equipment produce buoyant plumes. At seat 2 the breathing point is in such a plume: the air is 1.8 K warmer than the occupied-zone mean and rises at 0.29 m/s. At the other seats the flow at the breathing point is mixed. Zone averages of temperature and speed therefore do not describe the air at the face. The mean temperature at the four breathing points ranges from 20.8 to 22.4 °C, whereas the temperatures of the four seat zones differ by only 0.2 K. An assessment of the ventilation from zone averages would not capture the conditions at the face; the calculation does not state the pollutant concentration there.

**Unsteadiness.** The flow in the room fluctuates with periods of tens of seconds, and the temperature at a breathing point varies by 1.5 to 2.1 K over the run. The human body responds to its thermal environment over minutes, so the 15-s means are suitable for PMV, but they are not statistically stable: the mean speeds at the four points differ by 6 to 17 % from the whole-run means (Section 5.3). Draught is perceived through the fluctuation of the speed as well as through its mean, which the draught equation includes through the turbulence intensity. The standard value of 40 % was used here. The resolved fluctuation of the calculation is only 6–29 % of the mean speed at the breathing points and does not include the modelled turbulence, so the two cannot be compared directly.

**Draught in the occupied zone.** At the lines beside the occupants the draught rating is below 10 % at neck and ankles (Category A), and the vertical temperature difference is within Category A. Elsewhere in the room the rating is higher: it exceeds 10 % at neck height on 27 % of the occupied area (Section 5.4). Two causes can be distinguished. The first is the stream that crosses the aisle between the window-side desks. It arrives with a speed of 0.29 m/s at 20.6 °C, which gives the highest rating of the plane, 41 %, and the lowest PMV, −0.54. Nobody sits there in this layout, but a different arrangement of the desks would place an occupant in the stream. The second is the rising warm plumes of bodies and monitors. The draught equation was derived for air movement caused by the ventilation, not for the warm convective flow that a body or a monitor produces itself, so ratings above 10 % close to bodies and monitors should be interpreted with caution. At ankle level the window-side seats see mean ratings of 10.7 % and 9.4 %, compared with 5.7 % and 0.2 % at the other seats, in air that is not cooler than average; the cause is the faster floor-level circulation next to the window (0.13 m/s in the strip *y* = 3.0 to 3.5 m, against 0.05 m/s in the strip *y* = 0.5 to 1.5 m). The ratings of 9 to 11 % are at the limit between Categories A and B, and since 66 % of the ankle plane is below 20 °C, the range of validity of the equation, they are indicative.

**Downdraught at the window.** The correlation of Heiselberg [4] (Eq. (11)) allows the cold current at the window to be compared with the CFD result. For a glass height of 1.5 to 2.4 m and the surface temperature of the standard film it predicts a speed of 0.18 to 0.23 m/s at the foot of the window and an air temperature 2.5 K below the room temperature. The CFD gives 0.12 m/s at 0.11 m from the glass and an air temperature 1.0 K below the room temperature. The model’s speed is therefore 50–63 % of the correlation and its temperature deficit about 41 %. The comparison is an order-of-magnitude check only. The correlation was derived for a cooled wall that spans the room and reaches the floor, in a room without ventilation, whereas the window here is 3 m wide in a wall of 6 m, ends 0.9 m above the floor, and faces a supply jet. The speeds of the correlation were measured within 0.03 m of the floor, whereas the line of the CFD is at 0.15 m. The CFD calculation, for its part, does not resolve the thin buoyant layer on the glass, its buoyancy acts on the mean flow only and not in the turbulence equations, and its window is 7.3 K colder than with the standard film. With the surface temperature of the model, the correlation gives 0.26 to 0.33 m/s. The CFD speed therefore lies below every value of the correlation. With the equation of ISO 7730, extrapolated below its range of validity, the CFD speed and temperature give a draught rating of 13 % at the floor next to the window, and the correlation with the standard film gives 27 to 37 %. Without measurements the downdraught of this window cannot be quantified more closely than this range.

### 6.5 Thermal comfort assessment

Table 22 collects the comfort results against the categories of ISO 7730. In the model, the occupied zone is in Category B for overall comfort and in Category A for the local effects measured beside the occupants. The margin to Category A for overall comfort, 0.03 in PMV, is smaller than the effect of any of the assumptions analysed below.

**Table 22.** Results of the transient calculation against the categories of ISO 7730 (Category A is the strictest).

| Criterion | Result | Category A | Category B | Category C | Category reached |
|:---|---:|---:|---:|---:|:---|
| PMV, occupied zone | −0.23 | ±0.2 | ±0.5 | ±0.7 | B |
| PMV, seats 1 to 4 | −0.23 to −0.21 | ±0.2 | ±0.5 | ±0.7 | B |
| PPD (%), occupied zone | 6.2 | < 6 | < 10 | < 15 | B |
| PPD (%), seats 1 to 4 | 6.0–6.4 | < 6 | < 10 | < 15 | B |
| Draught rating at the neck beside the occupants (%) | 1–7 | < 10 | < 20 | < 30 | A |
| Draught rating at the ankles beside the occupants (%) | 0–8 | < 10 | < 20 | < 30 | A |
| Mean draught rating at the ankles in the footprints of seats 3 and 4 (%) | 10.7 and 9.4 | < 10 | < 20 | < 30 | A at seat 4, B at seat 3 (indicative) |
| Percentage dissatisfied from the vertical temperature difference (%) | 0.5–0.7 | < 3 | < 5 | < 10 | A |

*The results are those of the model before any of the corrections discussed in this section. The category limits are those of Section 2.5.*

**Sensitivity of PMV to its inputs.** The PMV of the four seats varies by only 0.03, whereas the assumptions behind the calculation shift it by much more (Table 23). An error of 1 K in the temperature of the room (air and radiant together) changes the PMV by 0.22, a change of the clothing insulation from 1.0 to 0.85 clo by −0.24, and a change of the metabolic rate from 1.2 to 1.1 met by −0.23. The air speed below 0.1 m/s has no influence, and an increase to 0.2 m/s lowers the PMV by 0.22. The flow details that a CFD calculation provides, the spatial variations of speed and temperature, are therefore of secondary importance for the overall rating. They matter for the local effects, draught and temperature differences, and for the identification of positions where the local conditions deviate. The category of the overall comfort is determined by the level of the room temperature and by the clothing and activity assumptions. The same room would give a PMV of −0.44 for a person in 0.85 clo, which is still Category B but near its limit, −0.73 for 0.7 clo, beyond Category C, and +0.01 for 1.15 clo.

**Table 23.** Sensitivity of the PMV to the inputs of the comfort calculation.

| Input varied | Value | PMV | Change |
|:---|---:|---:|---:|
| Base case: air 20.6 °C, radiant 21.0 °C, 0.08 m/s, 40 % relative humidity, 1.0 clo, 1.2 met | – | −0.197 | – |
| Room temperature (air and radiant), +1 K | +1 K | +0.024 | +0.221 |
| Air temperature only, +1 K | +1 K | −0.072 | +0.125 |
| Radiant temperature only, +1 K | +1 K | −0.102 | +0.095 |
| ***Clothing insulation*** | | | |
| Clothing insulation | 0.7 clo | −0.735 | −0.538 |
| Clothing insulation | 0.85 clo | −0.440 | −0.243 |
| Clothing insulation | 1.15 clo | +0.005 | +0.202 |
| ***Metabolic rate*** | | | |
| Metabolic rate | 1.0 met | −0.708 | −0.511 |
| Metabolic rate | 1.1 met | −0.425 | −0.228 |
| Metabolic rate | 1.3 met | −0.010 | +0.187 |
| Metabolic rate | 1.4 met | +0.148 | +0.345 |
| ***Air speed*** | | | |
| Air speed | 0.13 m/s | −0.291 | −0.094 |
| Air speed | 0.2 m/s | −0.415 | −0.218 |
| ***Relative humidity*** | | | |
| Relative humidity | 30 % | −0.251 | −0.054 |
| Relative humidity | 60 % | −0.089 | +0.108 |

*Calculated with the independent PMV code described in Section 3.6. The PMV of the base case, calculated from the mean inputs, is 0.03 higher than the average of the local PMV values in the occupied zone (−0.23), because the PMV is not a linear function of its inputs, so that the PMV of the mean inputs differs slightly from the mean of the local PMV values.*

**The mean radiant temperature of the comfort function.** The radiant temperature used by the comfort function is 20.99 °C in the transient run, 0.4 K above the air temperature of the occupied zone. This is unusual for a room with a cold window in winter, and it follows from the definition: the function averages the temperatures of all surfaces of the model weighted by area, including the occupants, the equipment and the luminaires. In the steady coarse run the area-weighted mean of the surface groups of Section 6.2 is 20.86 °C, which agrees within 0.03 K with the 20.82 °C that the comfort function implies for that run (twice the operative temperature minus the air temperature). The passive surfaces alone, walls, floor, ceiling and window, average 18.5 °C. The heated surfaces cover only about 10 % of the area, but because they are unrealistically hot they raise the average by 2.3 K. An occupant sees mainly the passive surfaces. With standard films these would average 19.9 °C at the room temperature of the CFD, 0.8 K below the room air, so the radiant temperature of the comfort function is probably too high by roughly 1.1 K, which corresponds to 0.11 in PMV. This is an uncertainty of the post-processing, not of the flow calculation.

**Combined estimate.** Three effects change the PMV of the CFD result, −0.23 at 135 s. First, the room of the model is still warming and would settle 0.5 K warmer, which raises the PMV by about 0.12 (the lumped balance gives −0.11 at equilibrium). Second, with standard surface films the equilibrium room temperature is 1.4 K lower, which lowers the PMV by 0.31, to −0.42 (8.7 % dissatisfied), the value of the lumped balance with standard films and a uniform room temperature. Third, if the radiant temperature of the occupant is taken as the mean of the passive surfaces, 0.6 K below the air temperature, the PMV falls by a further 0.06, to −0.48. The best estimate for a room with standard surface films is therefore a PMV between −0.4 and −0.5. This is Category B, but close to its limit of 0.5, whereas the CFD result suggests a comfortable margin. Category A is not supported. The temperature of the neighbouring rooms, 18 °C in the model, matters as much: at 16 °C the lumped balance gives a PMV of −0.64, in Category C, and at 20 °C −0.20. Figure 16 shows these estimates on the PMV curves of different clothing insulation.

![Figure 16](figures/f_pmv_sensitivity.png)

**Figure 16.** Predicted mean vote as a function of the room temperature (air and radiant temperature equal) for four values of the clothing insulation, with the CFD result and the lumped balances. The coloured bands are the limits of Categories A and B of ISO 7730. The horizontal bar is the range of the lumped balance with standard films for neighbouring rooms at 16 to 20 °C.

**Draught equation.** The built-in draught function of OpenFOAM has no turbulence term (Section 3.6). Its mean draught rating on the occupied region is 4.8 % at head height and 3.5 % at ankle height, which is 36 % and 33 % lower than the 7.6 % and 5.3 % of the equation of ISO 7730, and its highest values are 58 % and 49 % lower. Draught ratings that are obtained with the built-in function therefore understate the risk of draught complaints by about a third. All values in this report use the equation of the standard.

### 6.6 Strength of the evidence

The reliability of the results differs from one result to the next, depending on how it was tested (Table 24). The verification on the benchmark (Section 4.6) shows that the numerical method reproduces the mean velocity of a ventilated-room jet with a root-mean-square error of about 0.05 to 0.16 of the inlet velocity, and that this error does not decrease when the mesh is refined, so it comes from the physical model, not from the discretisation. For a velocity of the order of the supply speed of the office (0.40 m/s) the same relative error would be about 0.04 m/s, which is 45 % of the mean speed at head height in the occupied zone. The transfer of the benchmark error to the office is an analogy: the Reynolds number is lower (2632 against 5000), the flow is three-dimensional and buoyancy is present.

**Table 24.** Strength of the evidence for the main results.

| Result | Evidence | Assessment |
|:---|:---|:---|
| Energy conservation of the transient calculation | Balance closes to 0.35 % of the net heat flow; independent enthalpy check 0.74 W | Supported |
| Flow pattern: jet, recirculation cells, plumes, order of magnitude of the speeds in the occupied zone | Benchmark: mean-velocity error 0.05 to 0.16 of the inlet velocity, independent of the mesh; two-dimensional and different Reynolds number | Supported qualitatively; local speeds uncertain by roughly 0.04 m/s |
| Differences between the seats | Differences of 0.03 in PMV; raising the speed from 0.08 to 0.13 m/s changes the PMV by 0.09; the 15-s means of the speeds vary by 6 to 17 % | Not supported |
| Overall comfort category (B) | Lumped balance with standard films gives a PMV of −0.42 (−0.64 to −0.20 for neighbouring rooms at 16 to 20 °C); 1 K changes the PMV by 0.22 | Category B supported; Category A not supported |
| Local comfort beside the occupants (draught, vertical temperature difference) | Draught rating 1 to 8 %, vertical difference 0.5 to 0.9 K, both far from the limits; speed uncertainty of 0.04 m/s changes the draught rating by a few per cent | Supported |
| Ankle-level draught at the window-side seats and downdraught at the window | Boundary layer unresolved; model result 0.12 m/s against 0.19 to 0.33 m/s from the correlation; draught equation outside its range at the floor | Indicative only |
| Window surface temperature and heat loss through the envelope | Window 5.8 °C against 13.1 °C; conductance 70 against 129 W/K | Not supported (convection-only films) |
| Absolute room temperature | Lumped balance: 1.4 K difference between the conductances of the model and standard films | Not supported; at equilibrium the model would be 1.4 K too warm |
| Ventilation heating demand and the comparison with EN 16798-1 | Follows from flow rate and heat capacity of air (Eq. (18)) | Supported (independent of the CFD) |

*Local speeds and temperatures in the model are further limited by the short averaging time and by the absence of an experiment for the office.*

Overall, the calculation is a reliable source of the structure of the flow and of the order of magnitude of speeds and temperature differences, and it conserves energy. It is not a reliable source of absolute temperatures or heat flows at the surfaces, because of the missing radiation, nor of differences between seats, because of the unsteadiness. The most valuable additions would be a radiation model or equivalent boundary conditions, a longer transient calculation and measurements in the room.

## 7 Limitations

The conclusions of this report are limited by the following features of the model and of the study. Each is stated with its consequence for the results.

- **No thermal radiation.** All heat exchange at the surfaces is convective. The window surface is 7.3 K colder and the conductance of the envelope a factor of 1.85 lower than with standard films, the heated surfaces are unrealistically hot, and the mean radiant temperature of the comfort function is uncertain by about 1 K (Section 6.2, Section 6.5). A calculation with the discrete-ordinates radiation model of OpenFOAM was attempted but did not run stably with the settings tried and is not part of this report.
- **A short transient calculation that is not in equilibrium.** The run covers 135 s, 0.17 of the nominal time constant of the room, and the air is still warming at 4.2 K per hour. It started from a steady field that had not converged and that had slightly different heat loads. The averaging window of 15 s is short compared with the fluctuations of tens of seconds, and the 15-s mean speeds at the breathing points differ by 6 to 17 % from the whole-run means.
- **Steady calculations that did not converge.** The residuals stayed at 10<sup>−3</sup> to 10<sup>−2</sup> and the heat balances do not close (26 % and 44 %). They are used only to initialise the transient calculation and to compare meshes.
- **One mesh for the transient calculation.** The transient calculation used the coarse mesh of 675,182 cells, and the transient calculation on the fine mesh was prepared but not run. No mesh-independence study exists for the unsteady results. The supply slot is one cell wide on the coarse mesh, and the wall distance *y*<sup>+</sup> is 1 to 101 at the room surfaces and 24 to 95 at the window, so that the boundary layers there are modelled by wall functions.
- **Turbulence model.** The k–ω SST model has no buoyancy term. On the benchmark it gives an error of 0.05 to 0.16 of the inlet velocity that does not depend on the mesh, at a Reynolds number of 5000, and the office jet has a Reynolds number of 2632.
- **Simplified geometry and loads.** The occupants are built from spheres and cylinders with a uniform heat flux, there is no breathing and no movement, and the equipment is represented by monitors and laptops. All heat gains are convective. The desks and the cabinet are adiabatic. The model has no thermal mass in walls and furniture, no infiltration, no solar gain and no door, and the temperatures outdoors (0 °C) and in the neighbouring rooms (18 °C) are fixed.
- **No moisture and no pollutants.** The relative humidity of 40 % is an assumption of the comfort calculation. Air quality and the effectiveness of the ventilation in removing pollutants are not assessed.
- **No measurements in the office.** The benchmark verifies the numerical method for a two-dimensional isothermal flow. The buoyancy-driven features of the office, the plumes and the downdraught at the window, are not validated, and the comparison with the correlation of Heiselberg gives an order of magnitude only.
- **Comfort model.** PMV and PPD rest on the assumed clothing insulation (1.0 clo) and metabolic rate (1.2 met) and are defined for steady conditions, and the draught equation is outside its range of validity at ankle level, where 66 % of the area is below 20 °C. The differences between the seats are small compared with the uncertainty of the inputs.
- **Standard values.** The ventilation requirements are the default values of EN 16798-1 for Category II and a low-polluting building. The values that apply to an actual building depend on the national application of the standard and on the pollution category of the building.

## 8 Conclusions

The conclusions follow the objectives of Section 1.2.

- **1** **Model (O1).** A three-dimensional model of a mechanically ventilated four-person office with a cold window was built and run to a steady state (not converged) on two meshes of 675,182 and 1,656,338 cells and as a 135-s transient calculation on the coarse mesh (3.8 h on 6 cores).
- **2** **Verification (O2).** On the two-dimensional ventilated-room benchmark, the root-mean-square error of the mean velocity is 0.05 to 0.09 of the inlet velocity at two room heights and 0.13 to 0.16 at one room height, where the simulated jet is thinner and faster than the measured one. The error does not decrease with mesh refinement, so it is an error of the physical model and not of the discretisation. By analogy, the uncertainty of the mean speeds in the office is of the order of 0.04 m/s.
- **3** **Energy balance (O3).** The transient heat balance closes to 1.5 W (0.35 % of the net heat flow) once the 90 W needed to warm the room air at 4.2 K per hour is counted; the heat taken up by the air appears as extra air leaving the room because of thermal expansion. The steady calculations do not close (26 % and 44 % of the net heat flow) because the flow is unsteady, and refining the mesh does not change this. A steady RANS calculation is therefore not an appropriate tool for this room.
- **4** **Airflow and comfort (O4).** The supply jet mixes the room well: the mean speed in the occupied region is 0.09 m/s at head height and 0.07 m/s at the ankles, and the temperature differences between head and ankles are 0.5 to 0.9 K. The mean PMV of the occupied zone is −0.23 (PPD 6.2 %), Category B and just outside Category A. At the neck and ankles beside the occupants the draught rating is 0 to 8 %, Category A. The flow is unsteady with periods of tens of seconds, and a stream of 0.29 m/s that reaches the aisle between the window-side desks produces the lowest PMV (−0.54) and the highest draught rating (41 %) of the plane, at a location where nobody sits.
- **5** **Building physics (O5).** Because the model has no radiation, the inner surfaces exchange heat by convection only. The window surface is at 5.8 °C instead of 13.1 °C, the heat loss through the envelope is 49 % of the value with standard films, and a whole-room balance with standard films settles at 19.8 °C instead of 21.2 °C. The room temperature of the model, and with it the PMV of the CFD result, is therefore too high: the best estimate of the PMV is between −0.4 and −0.5, Category B near its limit, and Category A is not supported. Radiant asymmetry caused by the window is negligible for comfort (at most 0.5 % dissatisfied).
- **6** **Ventilation (O5).** The supplied flow of 84 L/s is 1.9 times the requirement of EN 16798-1 for Category II and 5.25 times the lower limit of 4 L/s per person. Heating it from 0 °C to the supply temperature takes 1.8 kW, 2.6 times the internal gains, and holding the room at 21 °C would need 2.1 kW. At the Category II flow the heating power halves to 1.1 kW, and heat recovery with an effectiveness of 70 % would reduce the design-flow demand to 0.6 kW.
- **7** **Reliability (O6).** The calculation is a reliable source of the structure of the flow, of the order of magnitude of speeds and temperature differences and of energy conservation. It is not a reliable source of absolute temperatures, of heat flows at the surfaces, of the downdraught at the window or of differences between seats. Section 6.6 lists the strength of the evidence for each result.

**Implications for the design of the office.** Three points follow from the calculations, independently of the flow details. First, the ventilation rate should be matched to the requirement for air quality instead of being set at 1.9 times the requirement, as this is the largest lever on the heating demand. Second, at 0 °C outdoors the internal gains almost balance the transmission loss of the envelope, so the supply air must be warmed to about 21 °C, not delivered at 18 °C, if the room is to be held at 21 °C and not to cool towards 20 °C. Third, the direction of the supply jet places its arrival point in the aisle between the window-side desks; in this layout this is harmless, but a change of the desk positions would have to be accompanied by a check of the draught at the new positions.

## 9 Recommendations for further work

In order of priority, the following steps would remove the main limitations.

1. **Include thermal radiation.** Use a surface-to-surface radiation model with stable settings, or add the radiative part of the film coefficient to the wall boundary condition as an interim measure. Then repeat the comparison of Section 6.2; the expected result is a warmer window surface and a higher heat loss through the envelope.
2. **Run the transient calculation to equilibrium.** Start from the final state of the present run, continue for at least 23 minutes of physical time (three time constants of the model) and average over several minutes. Compute the same period on the fine mesh to test the sensitivity to the mesh.
3. **Measure in the room.** Record the supply and return temperatures and flows, the temperature of the window and the walls, and air speed and temperature with omnidirectional anemometers at the four breathing points, at the ankles and in the aisle where the supply stream arrives. These data would validate the plumes, the draught and the heat balance.
4. **Improve the near-window flow.** Resolve the boundary layer on the glass with a wall-resolved mesh in a band along the window, and test a turbulence model with a buoyancy term. Compare the result with measurements, because the correlation of Heiselberg does not match the geometry of this window.
5. **Add air quality.** Simulate a tracer gas, for example carbon dioxide from the occupants, to determine the ventilation effectiveness for pollutants and the concentration at the breathing points.
6. **Study the design options.** Vary the supply direction, supply temperature and flow rate, the position of the desks, and the ventilation strategy (demand-controlled flow, heat recovery), and assess each with the energy and comfort criteria of this report.

## References

[1] OpenCFD Ltd (ESI Group). *OpenFOAM v2406.* https://www.openfoam.com  
[2] ISO 7730:2005. *Ergonomics of the thermal environment – Analytical determination and interpretation of thermal comfort using calculation of the PMV and PPD indices and local thermal comfort criteria.* International Organization for Standardization, Geneva, 2005.  
[3] ISO 6946:2017. *Building components and building elements – Thermal resistance and thermal transmittance – Calculation methods.* International Organization for Standardization, Geneva, 2017.  
[4] Heiselberg, P. (1993). Draught risk from cold vertical surfaces. *Proceedings of Indoor Air '93, 6th International Conference on Indoor Air Quality and Climate*, Helsinki, July 1993. Aalborg University, Indoor Environmental Technology Paper No. 35, ISSN 0902-7513 R9338.  
[5] Fanger, P. O. (1970). *Thermal Comfort: Analysis and Applications in Environmental Engineering.* Danish Technical Press, Copenhagen.  
[6] EN 16798-1:2019. *Energy performance of buildings – Ventilation for buildings – Part 1: Indoor environmental input parameters for design and assessment of energy performance of buildings addressing indoor air quality, thermal environment, lighting and acoustics – Module M1-6.* European Committee for Standardization, Brussels, 2019.  
[7] Menter, F. R. (1994). Two-equation eddy-viscosity turbulence models for engineering applications. *AIAA Journal*, 32(8), 1598–1605. https://doi.org/10.2514/3.12149  
[8] Zhai, Z. J., Zhang, Z., Zhang, W. and Chen, Q. Y. (2007). Evaluation of various turbulence models in predicting airflow and turbulence in enclosed environments by CFD: Part 1 – Summary of prevalent turbulence models. *HVAC&R Research*, 13(6), 853–870.  
[9] Nielsen, P. V. (1990). *Specification of a two-dimensional test case.* Department of Building Technology and Structural Engineering, Aalborg University, Denmark. ISSN 0902-7513 R9040 (International Energy Agency, Annex 20).  
[10] Nielsen, P. V., Restivo, A. and Whitelaw, J. H. (1978). The velocity characteristics of ventilated rooms. *Journal of Fluids Engineering*, 100(3), 291–298. https://doi.org/10.1115/1.3448669  
[11] Celik, I. B., Ghia, U., Roache, P. J., Freitas, C. J., Coleman, H. and Raad, P. E. (2008). Procedure for estimation and reporting of uncertainty due to discretization in CFD applications. *Journal of Fluids Engineering*, 130(7), 078001. https://doi.org/10.1115/1.2960953  

## Appendix A Reproducibility: files, software and computing resources

The tables and figures of this report are generated from the files written by the calculations, with the scripts listed in Table 25; the numerical results quoted in the text are taken from the same files. The files are in the project folder `office_cfd_portfolio`.

**Table 25.** Folders and scripts that produce the results of this report.

| Folder or file | Content |
|:---|:---|
| `office_3d` | Coarse mesh and the steady calculation (3000 iterations): settings, logs and fields at 2500 and 3000 iterations |
| `office_3d_fine` | Fine mesh and the steady calculation (1500 iterations) |
| `office_3d_transient` | Transient calculation on the coarse mesh, 0 to 135 s |
| `office_3d_analysis` | Sampled planes, lines, probes, zone averages and wall distance of the transient calculation; `scripts/analyse_report.py` and `results_report.json` |
| `office_3d_fine_transient` | Prepared transient calculation on the fine mesh (not run) |
| `nielsen_benchmark`, `nielsen_spec_study` | Benchmark case with three meshes, measured profiles, comparison scripts (`compare_nielsen.py`, `gci_compare.py`) and `gci_comparison.json` |
| `report_calcs` | `building_physics.py` and `building_physics.json` (balances, films, lumped model, ventilation, window radiation, downdraught); `check_pmv_vs_openfoam.py` (independent PMV check) |
| `academic_report` | This report: `extra_numbers.py`, `nielsen_metrics.py`, `make_figures.py`, `data.py`, the text modules `c1_front.py` to `c7_end.py`, the builder `rep_lib.py`, `build.py` and the folder `figures` |

*No new flow calculation was run for this report: all results come from the files written by the calculations listed above and from the analysis scripts that read them.*

**Software and hardware.** The CFD calculations used OpenFOAM v2406 [1] on a workstation with 6 physical cores (12 threads) and 15 GB of memory, in parallel on 6 processes for the office and in serial for the benchmark. Post-processing and the building-physics calculations used Python 3 with the NumPy and Matplotlib libraries. The meshes were generated with `blockMesh` and `snappyHexMesh`. The transient calculation was split into two stages (0 to 120 s with 3,544 time steps and 120 to 135 s with 446 time steps, with a maximum Courant number of 1.65), which took 3.4 and 0.4 h. The steady calculations took 1.1 h (coarse) and 1.4 h (fine), and the benchmark calculations 8 s, 107 s and 14 min on the three meshes.
