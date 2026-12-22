# Methods

## Averaging
Transient results are averages over 120–135 s (76 frames, 0.2 s apart). Plane statistics are area-weighted; zone statistics are cell-volume weighted.

## Zones and sampling
- Occupied zone: box 0.5–5.5 m × 0.5–3.5 m × 0.1–1.7 m. Seat zones: 1.2 m × 1.5 m footprints.
- Planes at z = 1.1 m (head) and z = 0.1 m (ankles); sections at x = 1.7 m, x = 3.0 m and y = 1.0 m.
- Breathing points 0.25 m in front of each face (z = 1.25 m); vertical lines 0.45 m beside each occupant; lines near the window (see `analysis/sampling_system/system/`).

## Comfort
PMV, PPD and operative temperature from the OpenFOAM `comfort` function (1.0 clo, 1.2 met, 40 % relative humidity). `analysis/building_physics/check_pmv_vs_openfoam.py` reproduces the PMV independently (mean difference 0.002). OpenFOAM's built-in draught rating has no turbulence term, so `analysis/recompute_dr.py` and `analyse_report.py` use the ISO 7730 equation with a turbulence intensity of 40 %.

## Energy balance
`analysis/analyse_report.py` integrates heat flows through the window, the fabric and the return opening, the storage in the room air and the mass flows, and also checks the balance with absolute enthalpies.

## Building-physics reference
`analysis/building_physics/building_physics.py` computes expected surface temperatures and heat loss with standard surface films (ISO 6946, R_si = 0.13 m² K/W), a lumped whole-room balance, ventilation requirements (EN 16798-1) with heating demand and balance points, window radiant asymmetry, and a downdraught correlation (Heiselberg). Results: `building_physics.json`.

## Benchmark
`analysis/compare_nielsen.py` and `analysis/nielsen_spec_scripts/gci_compare.py` compare profiles on three meshes with the laser-Doppler data (`nielsen_measurements_aau.csv`) and between meshes.
