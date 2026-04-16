# CMML3 AMPAR Mini-Project Reproducible Submission

This folder is a cleaned and portable submission package for the CMML3 AMPAR mini-project.
It is organized so that a reader can:

1. inspect the original Kappa models,
2. inspect the stimulation protocol files,
3. reuse the archived simulation outputs,
4. regenerate the main and supplementary figures from the archived CSV files, and
5. rerun representative `KaSim` simulations with copy-paste commands.

No file in this package depends on the original machine-specific working directory.
All analysis scripts use paths relative to this submission folder.

## Repository Layout

- `Models/`
  - Original Kappa model files for the three mechanistic hypotheses:
    - `Slot/`
    - `Receptor/`
    - `Exocytosis/`
- `Protocols/`
  - Calcium-only stimulation protocol files for `stim_ca = 60` and `stim_ca = 250`.
- `Data/`
  - Archived raw and stitched CSV outputs used in the project.
  - `source_data/` stores compact summary tables used by the figure pipeline.
- `Figures/`
  - Archived figure outputs included in the submission.
  - `main/` stores the main figures.
  - `supplementary/` stores the supplementary figures.
  - `assets/` stores static image assets used during figure assembly.
- `Analysis_code/`
  - Portable analysis and plotting scripts grouped into:
    - `common/`
    - `analysis/`
    - `figures/`
    - `simulation/`
- `Docs/`
  - English notes and figure legends for the packaged outputs.

## Software Requirements

The following tools are sufficient to reproduce the packaged outputs:

1. `KaSim`
2. `KaSa`
3. Python 3.10 or newer
4. Python packages:
   - `pandas`
   - `numpy`
   - `matplotlib`
   - `Pillow`

Example environment check:

```bash
cd "/Users/zhaochenghang/Desktop/CMML_pj/Final_submission"
eval $(opam env)
KaSim --version
KaSa --version
python3 --version
python3 -c "import pandas, numpy, matplotlib, PIL; print('Python packages OK')"
```

## Fastest Reproduction Path

If you only want to regenerate the submission figures from the archived data, run:

```bash
cd "/Users/zhaochenghang/Desktop/CMML_pj/Final_submission"
python3 Analysis_code/analysis/export_metrics_tables.py
python3 Analysis_code/figures/build_main_figure1.py
python3 Analysis_code/figures/build_figure2_panels.py
python3 Analysis_code/figures/build_figure2_with_mechanism.py
python3 Analysis_code/figures/build_supplementary_figures.py
```

This will rebuild:

- `Figures/main/FIG1_PROTOCOLS_COMPARISON_PREVIEW.svg`
- `Figures/main/FIG2_MECHANISTIC_PREVIEW.svg`
- `Figures/main/FIG2_WITH_MECHANISM.png`
- `Figures/supplementary/FIG_S1_SINGLE_PROTOCOL_BY_MODEL.{svg,png}`
- `Figures/supplementary/FIG_S2_SLOT_CALCIUM_AND_CAPTURE.{svg,png}`
- `Figures/supplementary/FIG_S3_RECEPTOR_PHOSPHO_AND_PSD.{svg,png}`

## Representative KaSim Reproduction Commands

These commands are fully portable within this package and can be copied directly into a terminal.

### 1. Slot model, `stim_ca = 60`, `weakLTP`

```bash
cd "/Users/zhaochenghang/Desktop/CMML_pj/Final_submission"
mkdir -p Demo_runs/slot_weakltp_60
KaSim -mode batch -l 1235 -p 1 \
  -d Demo_runs/slot_weakltp_60 \
  -o slot_weakltp_60.csv \
  -i "Models/Slot/Agents.ka" \
  -i "Models/Slot/Variables.ka" \
  -i "Models/Slot/Rules.ka" \
  -i "Models/Slot/Observables.ka" \
  -i "Models/Slot/Modifications.ka" \
  -i "Protocols/calcium_only_60/weak_ltp_burst.ka" \
  -mixture "Models/Slot/8020.ka"
```

### 2. Slot model, `stim_ca = 250`, `weakLTP`

```bash
cd "/Users/zhaochenghang/Desktop/CMML_pj/Final_submission"
mkdir -p Demo_runs/slot_weakltp_250
KaSim -mode batch -l 1235 -p 1 \
  -d Demo_runs/slot_weakltp_250 \
  -o slot_weakltp_250.csv \
  -i "Models/Slot/Agents.ka" \
  -i "Models/Slot/Variables.ka" \
  -i "Models/Slot/Rules.ka" \
  -i "Models/Slot/Observables.ka" \
  -i "Models/Slot/Modifications.ka" \
  -i "Protocols/calcium_only_250/weak_ltp_burst.ka" \
  -mixture "Models/Slot/8020.ka"
```

### 3. Receptor model, `stim_ca = 60`, `sTheta`

```bash
cd "/Users/zhaochenghang/Desktop/CMML_pj/Final_submission"
mkdir -p Demo_runs/receptor_stheta_60
KaSim -mode batch -l 1235 -p 1 \
  -d Demo_runs/receptor_stheta_60 \
  -o receptor_stheta_60.csv \
  -i "Models/Receptor/Agents.ka" \
  -i "Models/Receptor/Variables.ka" \
  -i "Models/Receptor/Rules.ka" \
  -i "Models/Receptor/Observables.ka" \
  -i "Models/Receptor/Modifications.ka" \
  -i "Protocols/calcium_only_60/spaced_theta_burst_stheta.ka" \
  -mixture "Models/Receptor/8020.ka"
```

### 4. Exocytosis model, `stim_ca = 60`, `cTheta`

```bash
cd "/Users/zhaochenghang/Desktop/CMML_pj/Final_submission"
mkdir -p Demo_runs/exocytosis_ctheta_60
KaSim -mode batch -l 1235 -p 1 \
  -d Demo_runs/exocytosis_ctheta_60 \
  -o exocytosis_ctheta_60.csv \
  -i "Models/Exocytosis/Agents.ka" \
  -i "Models/Exocytosis/Variables.ka" \
  -i "Models/Exocytosis/Rules.ka" \
  -i "Models/Exocytosis/Observables.ka" \
  -i "Models/Exocytosis/Modifications.ka" \
  -i "Protocols/calcium_only_60/compressed_theta_burst_ctheta.ka" \
  -mixture "Models/Exocytosis/8020.ka"
```

## Validation Workflow

To validate that the portable analysis code works after download:

```bash
cd "/Users/zhaochenghang/Desktop/CMML_pj/Final_submission"
python3 Analysis_code/analysis/export_metrics_tables.py
python3 Analysis_code/figures/build_main_figure1.py
python3 Analysis_code/figures/build_figure2_panels.py
python3 Analysis_code/figures/build_figure2_with_mechanism.py
python3 Analysis_code/figures/build_supplementary_figures.py
ls Figures/main
ls Figures/supplementary
```

If these commands complete successfully, the figure pipeline is functioning correctly on the downloaded package.

## Notes On Archived Data

- `Data/raw_results_60/` stores the formal `stim_ca = 60` simulation outputs.
- `Data/raw_results_250/` stores the formal `stim_ca = 250` simulation outputs.
- `Data/stitched_60_1235/` stores the stitched 1235-time-unit outputs used to standardize shorter protocols at `stim_ca = 60`.
- `Data/stitched_250_1235/` stores the stitched 1235-time-unit Slot outputs used in the `stim_ca = 250` comparison.
- `Data/source_data/` stores compact summary tables for figure generation and checking.

## Included Submission Figures

The package already contains the archived figure files used in the report:

- `Figures/main/FIG1_PROTOCOLS_COMPARISON_PREVIEW.svg`
- `Figures/main/FIG2_WITH_MECHANISM.png`
- `Figures/supplementary/FIG_S1_SINGLE_PROTOCOL_BY_MODEL.svg`
- `Figures/supplementary/FIG_S2_SLOT_CALCIUM_AND_CAPTURE.svg`
- `Figures/supplementary/FIG_S3_RECEPTOR_PHOSPHO_AND_PSD.svg`

These can be compared directly to freshly regenerated outputs.
