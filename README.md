# Ventilated Office CFD: Airflow, Energy Balance and Thermal Comfort

Three-dimensional buoyant CFD of a mechanically ventilated four-person office in **OpenFOAM v2406**, checked against a published benchmark and against building-physics principles (heat balance, surface films, ISO 7730 comfort, EN 16798-1 ventilation).

![Time-averaged comfort maps at head height](results/figures/A1_comfort_maps_time_averaged.png)

## Highlights
- Transient heat balance closes to **1.5 W (0.35 %)**; the steady runs do not (26 % / 44 % unaccounted) because the flow is unsteady.
- Occupied zone: **PMV −0.23** (ISO 7730 Category B), draught rating beside occupants 0–8 %, head–ankle difference 0.5–0.9 K.
- The model has **no thermal radiation**: window surface 5.8 °C instead of about 13 °C with standard surface films. With standard films the best PMV estimate is −0.4 to −0.5 (Category B near its limit).
- The 84 L/s supply is 1.9 × the EN 16798-1 Category II requirement; heating it from 0 °C needs about 1.8–2.1 kW against 0.7 kW of internal gains.
- Benchmark (Nielsen, IEA Annex 20): RMS velocity error 0.05–0.16 of the inlet velocity on the two vertical profiles (three meshes) and up to 0.19 on the horizontal profiles; mesh convergence is not shown.

## Repository structure
```
.
├── cases/                  OpenFOAM case setups (no meshes, no results)
│   ├── office_3d/          coarse mesh, steady
│   ├── office_3d_fine/     fine mesh, steady
│   ├── office_3d_transient/  transient, 0-135 s
│   └── nielsen_benchmark/  2-D benchmark, coarse / medium / fine
├── analysis/               post-processing and building-physics scripts, benchmark data
├── results/                selected figures and an animation
├── academic_report/        technical report, its figures and build scripts
└── docs/                   model, methods, results and reproduction guide
```

## Documentation
| File | Content |
|---|---|
| [docs/MODEL.md](docs/MODEL.md) | geometry, boundary conditions, meshes, numerical settings |
| [docs/METHODS.md](docs/METHODS.md) | post-processing, comfort evaluation, benchmark and building-physics checks |
| [docs/RESULTS.md](docs/RESULTS.md) | key results with figures and their interpretation |
| [docs/REPRODUCING.md](docs/REPRODUCING.md) | step-by-step run instructions and requirements |
| [docs/LIMITATIONS.md](docs/LIMITATIONS.md) | what the model cannot say |

A full technical report (about 48 pages, with theory, benchmark details and discussion) and a 15-page compact version are in [academic_report/](academic_report/). Where the documentation says "the report" it means that document.

## Quick start
Requirements: OpenFOAM v2406 (ESI), Python 3 with NumPy and Matplotlib, 6 cores and about 15 GB of memory for the transient case. See [docs/REPRODUCING.md](docs/REPRODUCING.md).

## Limitations in one paragraph
Convection-only heat transfer (a radiation attempt was unstable), a 135 s transient run that is not in equilibrium on one mesh, non-converged steady runs, no moisture or pollutants, and no measurements in the office. See [docs/LIMITATIONS.md](docs/LIMITATIONS.md).

## Licence
MIT, see [LICENSE](LICENSE). The measured benchmark profiles in `analysis/nielsen_measurements_aau.csv` come from the published Nielsen test case and remain the property of their authors.
