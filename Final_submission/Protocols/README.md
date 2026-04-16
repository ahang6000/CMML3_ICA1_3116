# Protocols Directory

This directory stores the calcium-only stimulation protocol files used in the project.

## Subfolders

- `calcium_only_60/`
  - Protocol files built around `stim_ca = 60`.
- `calcium_only_250/`
  - Protocol files built around `stim_ca = 250`.

## Protocol Set

Each subfolder contains the five protocol variants used in the study:

- `single_theta_burst_train.ka`
- `compressed_theta_burst_ctheta.ka`
- `spaced_theta_burst_stheta.ka`
- `weak_ltp_burst.ka`
- `high_frequency_stimulation_hfs.ka`

These files are used as additional `-i` inputs during `KaSim` execution.
