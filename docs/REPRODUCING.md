# Reproducing the cases

## Requirements
OpenFOAM v2406 (ESI), Open MPI, Python 3 with NumPy and Matplotlib. The transient office case needs 6 cores, about 15 GB of memory and about 3.8 h; the steady coarse case about 1.1 h.

## Office cases
Run inside `cases/<case>/`:
```bash
python3 scripts/gen_snappy.py        # geometry and snappyHexMesh settings
python3 scripts/gen_fields.py        # boundary conditions and initial fields
blockMesh
snappyHexMesh -overwrite
topoSet && createPatch -overwrite    # patch groups (see logs/ for the expected output)
decomposePar
mpirun -np 6 buoyantSimpleFoam -parallel      # steady cases
reconstructPar -latestTime
```
Use `mpirun -np 6`: Open MPI refuses more ranks than physical cores on a 6-core machine.

## Transient case
The transient case uses the mesh of `office_3d` (build it there first) and starts from the coarse steady fields at iteration 3000. Copy the mesh and fields into `cases/office_3d_transient/`, run `scripts/gen_fields.py` to apply the calibrated heat fluxes, then `mpirun -np 6 buoyantPimpleFoam -parallel` (`system/controlDict.stage1` is the first stage, 0–120 s). `scripts/run_with_video.sh` and `render_video*.py` make the animation.

## Benchmark
`cases/nielsen_benchmark/<mesh>/`: `blockMesh`, `simpleFoam`, then `analysis/compare_nielsen.py` and `analysis/nielsen_spec_scripts/gci_compare.py`.

## Post-processing
Sampling uses `analysis/sampling_system/system/`; run `analysis/analyse_report.py` from the folder holding the sampled `postProcessing` data. Building-physics results: `python3 analysis/building_physics/building_physics.py`.

The setups in this repository are those used for the published results; mesh, field and sampled data are not included.
