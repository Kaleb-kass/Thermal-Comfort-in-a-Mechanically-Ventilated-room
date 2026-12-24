# Limitations

- **No thermal radiation.** All surface heat exchange is convective: the window surface is about 7 K too cold, the envelope conductance about 1.85 times too low, heated surfaces unrealistically hot, and the radiant temperature of the comfort function uncertain by about 1 K. A discrete-ordinates attempt did not run stably.
- **Short transient run.** 135 s, 0.17 of the room's nominal time constant; the room is still warming (4.2 K/h) and the 15 s averages differ by 6–17 % from whole-run means.
- **Steady runs not converged.** Used only to start the transient run and to compare meshes.
- **One mesh for the unsteady results**; no mesh study for them.
- **Turbulence model.** k–ω SST without a buoyancy term; benchmark RMS velocity error (0.05–0.16 of the inlet velocity on the vertical profiles, up to 0.19 on the horizontal ones) does not shrink consistently with refinement, and mesh convergence is not shown.
- **Simplified geometry and loads.** Convective gains only, no thermal mass, infiltration, solar gain or door; fixed outdoor and neighbour temperatures.
- **No moisture or pollutants**, no measurements in the office; the benchmark tests only the isothermal numerical method.
- **Comfort model.** PMV rests on assumed clothing (1.0 clo), activity (1.2 met) and humidity (40 %); the draught equation is outside its range at the ankles.
- **Standard values** for ventilation come from the default Category II values of EN 16798-1 (checked against secondary sources only).
