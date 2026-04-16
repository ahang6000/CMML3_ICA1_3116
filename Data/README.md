# Data Directory

This directory contains the archived numerical outputs used in the mini-project.

## Contents

- `raw_results_60/`
  - Formal `stim_ca = 60` CSV outputs for all three models and their baseline runs.
- `raw_results_250/`
  - Formal `stim_ca = 250` CSV outputs used in the comparison analysis.
- `stitched_60_1235/`
  - Long-horizon stitched outputs used to standardize shorter `stim_ca = 60` protocols to a common 1235 time-unit horizon.
- `stitched_250_1235/`
  - Long-horizon stitched Slot-model outputs used in the `stim_ca = 250` comparison.
- `stitched_60_1235_validation/`
  - Validation tables for the 60-calcium stitching pipeline.
- `stitched_250_1235_validation/`
  - Validation tables for the 250-calcium Slot stitching pipeline.
- `source_data/`
  - Compact summary tables used by the figure scripts and manuscript text.

## Important Convention

The plotting scripts always prefer stitched 1235-time-unit outputs when they exist.
If a stitched file is not available for a given condition, the scripts fall back to the corresponding formal raw result.
