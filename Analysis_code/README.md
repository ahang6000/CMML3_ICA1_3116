# Analysis Code Overview

This directory contains the portable code used to reproduce the packaged tables and figures.

## Subfolders

- `common/`
  - Shared path helpers and project constants.
- `analysis/`
  - Scripts that export compact metric tables from the archived CSV files.
- `figures/`
  - Scripts that rebuild the main and supplementary figures from archived results.
- `simulation/`
  - Helper shell scripts for rerunning representative `KaSim` examples.

## Design Rules

All scripts in this directory:

1. resolve the submission root relative to their own file location,
2. avoid machine-specific absolute paths,
3. write outputs back into this submission package, and
4. operate directly on the archived data included in `Data/`.

## Recommended Order

Run the scripts in the following order when validating the package:

```bash
python3 Analysis_code/analysis/export_metrics_tables.py
python3 Analysis_code/figures/build_main_figure1.py
python3 Analysis_code/figures/build_figure2_panels.py
python3 Analysis_code/figures/build_figure2_with_mechanism.py
python3 Analysis_code/figures/build_supplementary_figures.py
```
