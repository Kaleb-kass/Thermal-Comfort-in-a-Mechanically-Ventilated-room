# Model

## Geometry
Room 6.0 m (x) × 4.0 m (y) × 2.8 m (z), floor area 24 m². Window 3.0 m × 1.5 m in the wall at y = 4 m (z = 0.9–2.4 m). Four workstations in two rows; seats at (x, y) = (1.7, 1.0), (4.2, 1.0), (1.7, 2.6), (4.2, 2.6) m, occupants facing the window. Seats 1–2 are far from the window, seats 3–4 near it. Each station has a desk, a monitor and a laptop; a cabinet stands at x = 5.5–6.0 m.
Supply: ceiling slot 3.0 m × 0.1 m at y = 2.0 m, 0.396 m/s at 45° towards the window (84 L/s). Return: ceiling opening 0.5 m × 0.6 m at x = 5.0–5.5 m, y = 2.8–3.4 m. Four luminaires.

## Heat loads (convective fluxes on surfaces)
| Source | Power |
|---|---|
| Occupants | 300 W (4 × 75 W) |
| Equipment | 240 W (4 × 60 W) |
| Luminaires | 160 W (4 × 40 W) |
| Total | 700 W |

The steady coarse case uses uncalibrated fluxes (44 / 130 / 110 W/m², giving 695 W); the transient and fine cases use fluxes calibrated to the measured patch areas.

## Boundary conditions
- Supply air 18 °C, fixed velocity; return a pressure outlet.
- Window: wall heat transfer coefficient 4.4 W/(m² K) to 0 °C. Walls, floor, ceiling: 1.5 W/(m² K) to 18 °C (neighbouring rooms). These stand for the construction and outer film only; the inner film is left to the CFD.
- Desks and cabinet adiabatic. No radiation, no infiltration, no solar gain.

## Meshes (snappyHexMesh)
| | Coarse | Fine |
|---|---|---|
| Cells | 675,182 | 1,656,338 |
| Supply slot | 1 cell across | 8 cells across |
| Cells around bodies | 12.5 mm | 6.25 mm |
Mesh quality: max non-orthogonality 39°, max skewness 1.1.

## Numerics
- Steady: `buoyantSimpleFoam`, SIMPLE, k–ω SST, wall functions, 3000 (coarse) / 1500 (fine) iterations.
- Transient: `buoyantPimpleFoam`, implicit Euler, max Courant number 1.5, 0–135 s; frames written every 2 s to 120 s and every 0.2 s afterwards.
- Ideal gas, constant specific heat 1005 J/(kg K), Prandtl number 0.71.
- Benchmark: `simpleFoam` (SIMPLEC), k–ω SST, Reynolds number 5000, meshes of 4,400 / 17,600 / 70,400 cells.
