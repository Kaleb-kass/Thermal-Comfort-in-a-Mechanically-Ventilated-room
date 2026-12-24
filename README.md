# Thermal Comfort in a Mechanically Ventilated Room

**Airflow, energy balance and thermal comfort in a four-person office: a CFD study with benchmark verification**

![OpenFOAM](https://img.shields.io/badge/OpenFOAM-v2406-1f6feb)
![Python](https://img.shields.io/badge/Python-NumPy%20%2B%20Matplotlib-3776ab)
![Report](https://img.shields.io/badge/report-LaTeX-008080)
![Licence](https://img.shields.io/badge/licence-MIT-2e9e57)

Three-dimensional buoyant CFD of an office in winter, tested against a published ventilation benchmark and against building-physics principles (heat balance, surface films, ISO 7730 comfort, EN 16798-1 ventilation).

📄 **[Full report (PDF)](academic_report/output/Office_CFD_airflow_energy_comfort_report.pdf)** · [Compact version](academic_report/output/Office_CFD_report_compact.pdf) · 🎬 [Airflow animation](results/video/office_airflow_smooth.webm)

![Animation of the airflow in the four-person office](results/video/office_air_animation.gif)

*3D view of the airflow in the office: supply air from the ceiling slot and its circulation around the occupants.*

![Time-averaged air speed, streamlines and air temperature](academic_report/figures/f_flow_mean.png)

*Time-averaged air speed with streamlines (left) and air temperature (right): plan at seated head height (top) and section through two seats (bottom).*

## Contents
- [Key findings](#key-findings)
- [The model](#the-model)
- [Verification](#verification)
- [Results](#results)
- [What the model can and cannot say](#what-the-model-can-and-cannot-say)
- [Getting started](#getting-started)
- [Repository structure](#repository-structure)
- [Documentation](#documentation)

## Key findings

| Topic | Finding |
|---|---|
| **Energy balance** | The transient balance closes to **1.5 W (0.35 %)**. The steady runs leave 26 % and 44 % unaccounted because the flow is unsteady. |
| **Comfort** | Occupied zone **PMV −0.23**, PPD 6.2 % (ISO 7730 Category B). |
| **Local comfort** | Draught rating beside the occupants 0–8 %, head–ankle temperature difference 0.5–0.9 K (both Category A). |
| **Missing radiation** | The window surface is 5.8 °C instead of 13.1 °C. With standard surface films the best PMV estimate is **−0.4 to −0.5**. |
| **Ventilation** | 84 L/s is 1.9 × the EN 16798-1 Category II requirement. Heating it from 0 °C takes 1.8 kW, against 0.7 kW of internal gains. |

## The model

A 6.0 × 4.0 × 2.8 m office with four seated occupants facing a 4.5 m² window.

![Plan and section of the office](academic_report/figures/f01_layout.png)

| Item | Specification |
|---|---|
| Supply | Ceiling slot, 84 L/s at 18 °C, directed 45° towards the window (4.5 air changes per hour) |
| Return | Ceiling opening near the end wall |
| Internal gains | 700 W: occupants 300 W, equipment 240 W, luminaires 160 W (all convective) |
| Surroundings | 0 °C outdoors, neighbouring rooms 18 °C |
| Turbulence | k–ω SST with wall functions |
| Solvers | `buoyantSimpleFoam` (steady), `buoyantPimpleFoam` (transient, 135 s) |
| Meshes | 675,182 cells (coarse) and 1,656,338 cells (fine), `snappyHexMesh` |

![Coarse mesh with a close-up of an occupant](academic_report/figures/f_mesh.png)

Results below come from the **coarse-mesh transient run**, averaged over 120–135 s.

## Verification

The numerical method was tested on Nielsen's two-dimensional ventilated-room case (IEA Annex 20, Reynolds number 5000) on three meshes of 4,400 to 70,400 cells.

![Benchmark velocity profiles against laser-Doppler measurements](academic_report/figures/f03_nielsen_meshes.png)

| Profile | RMS error of mean velocity (fraction of inlet velocity) |
|---|---|
| Vertical, at two room heights from the inlet | 0.05–0.09 |
| Vertical, at one room height | 0.13–0.16 (simulated jet thinner and faster than measured) |
| Horizontal, below the ceiling and above the floor (medium mesh) | 0.19 and 0.14 |

The error does not fall with refinement, and mesh convergence is not shown. Modelled velocity fluctuations are only about 40 % of the measured ones. The benchmark is isothermal, so it does not test buoyancy or heat transfer.

<details>
<summary>Profiles along the ceiling and floor</summary>

![Horizontal benchmark profiles](academic_report/figures/f_nielsen_horizontal.png)

</details>

## Results

### Energy balance

![Heat balance of the office](academic_report/figures/f02_balance.png)

Of 700 W of gains, 108 W leaves through the window, 170 W through the fabric and 331 W with the extracted air; 90 W warms the room air at 4.2 K per hour.

### Thermal comfort

![Temperature, PMV, PPD and draught rating at head height](academic_report/figures/f09_comfort_maps.png)

The four seats differ little (PMV −0.23 to −0.21). The lowest PMV (−0.54) and highest draught rating (41 %) occur in the aisle between the window-side desks, where the supply stream arrives and nobody sits. At head height, 27 % of the occupied area has a draught rating above 10 %.

![PMV, PPD and draught rating by seat](academic_report/figures/f10_comfort_seats.png)

### Vertical profiles and ankle level

![Vertical temperature and air speed beside each occupant](academic_report/figures/f11_vertical.png)

![Draught rating, air speed and temperature at ankle level](academic_report/figures/f12_ankle.png)

Floor-level air is fastest next to the window. Ankle-level draught ratings are indicative only, as much of that plane is below the valid temperature range of the ISO 7730 equation.

### Unsteadiness and the breathing zone

The flow does not settle: the supply jet changes its path, and conditions at each face vary with periods of tens of seconds.

![Instantaneous air speed at three times](academic_report/figures/f_snapshots.png)

![Air speed and temperature at the four breathing points](academic_report/figures/f07_breathing_zone.png)

Seat 2 sits in a rising warm plume (0.29 m/s, 1.8 K warmer than the zone mean).

### Window

![Velocity near the window](academic_report/figures/f13_window.png)

The simulated downdraught reaches 0.12 m/s at floor level, below the 0.18–0.23 m/s of the Heiselberg correlation. The boundary layer on the glass is not resolved, so this is an order-of-magnitude comparison.

### What decides the comfort category

![PMV against room temperature and clothing](academic_report/figures/f_pmv_sensitivity.png)

Room temperature, clothing and activity matter far more than flow details: 1 K changes PMV by 0.22, while the seats differ by 0.03.

## What the model can and cannot say

| Result | Assessment |
|---|---|
| Energy conservation of the transient run | ✅ Supported |
| Flow pattern (jet, recirculation, plumes) | ✅ Supported qualitatively; local speeds uncertain by about 0.04 m/s |
| Overall comfort Category B | ✅ Supported (Category A is not) |
| Ventilation heating demand | ✅ Supported (follows from flow rate and heat capacity) |
| Ankle draught and window downdraught | ⚠️ Indicative only |
| Differences between seats | ❌ Not supported |
| Absolute temperatures and surface heat flows | ❌ Not supported (no radiation) |

Other limitations: the transient run is short (135 s, not in equilibrium) and uses one mesh, the steady runs did not converge, there is no moisture or pollutant modelling, and there are no measurements in the office. See [docs/LIMITATIONS.md](docs/LIMITATIONS.md).

## Getting started

**Requirements:** OpenFOAM v2406 (ESI), Open MPI and Python 3 with NumPy and Matplotlib. The transient case needs 6 cores, about 15 GB of memory and about 3.8 h.

```bash
git clone https://github.com/Kaleb-kass/Thermal-Comfort-in-a-Mechanically-Ventilated-room.git
cd Thermal-Comfort-in-a-Mechanically-Ventilated-room/cases/office_3d   # coarse steady case, about 1.1 h

python3 scripts/gen_snappy.py          # geometry and mesh settings
python3 scripts/gen_fields.py          # boundary conditions and initial fields
blockMesh
snappyHexMesh -overwrite
topoSet && createPatch -overwrite
decomposePar
mpirun -np 6 buoyantSimpleFoam -parallel
reconstructPar -latestTime
```

The transient case and the benchmark are described in [docs/REPRODUCING.md](docs/REPRODUCING.md).

> **Note:** meshes and result data are not included. Some transient preparation steps are not scripted, and the post-processing and report scripts need their file paths adjusted before they run from this repository.

## Repository structure

```
.
├── cases/                     OpenFOAM case setups
│   ├── office_3d/             coarse mesh, steady
│   ├── office_3d_fine/        fine mesh, steady
│   ├── office_3d_transient/   transient, 0–135 s
│   └── nielsen_benchmark/     2-D benchmark, three meshes
├── analysis/                  post-processing, building-physics scripts, benchmark data
├── academic_report/           technical report, its figures and build scripts
├── results/                   selected figures and an animation
└── docs/                      model, methods, results, reproduction, limitations
```

## Documentation

| File | Content |
|---|---|
| [Technical report](academic_report/) | theory, verification, results and critical discussion |
| [docs/MODEL.md](docs/MODEL.md) | geometry, boundary conditions, meshes, numerical settings |
| [docs/METHODS.md](docs/METHODS.md) | post-processing, comfort evaluation, reference calculations |
| [docs/RESULTS.md](docs/RESULTS.md) | key results and their interpretation |
| [docs/REPRODUCING.md](docs/REPRODUCING.md) | run instructions and requirements |
| [docs/LIMITATIONS.md](docs/LIMITATIONS.md) | what the model cannot say |

## Licence

MIT, see [LICENSE](LICENSE). The measured benchmark profiles in `analysis/nielsen_measurements_aau.csv` come from the published Nielsen test case and remain the property of their authors.
