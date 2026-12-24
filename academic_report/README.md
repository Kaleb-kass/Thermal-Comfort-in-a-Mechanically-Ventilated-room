# Technical report

| Version | Files |
|---|---|
| Full | [PDF](output/Office_CFD_airflow_energy_comfort_report.pdf), [Markdown](output/Office_CFD_airflow_energy_comfort_report.md), and Word, HTML and LaTeX versions in `output/` |
| Compact | [PDF](output/Office_CFD_report_compact.pdf) |

`figures/` holds the images used in the report. `c1_front.py` to `c7_end.py` and `compact.py` hold the text; `build.py` and `build_compact.py` assemble it.

The scripts are included for reference and do not run from this repository as it stands: they read result files using the folder names of the original working directory, and some of those files are not included.

The full PDF is compiled from the LaTeX file (run `tectonic Office_CFD_airflow_energy_comfort_report.tex` in `output/`). `build.py` with its `pdf` target would overwrite it with a differently laid out version.
