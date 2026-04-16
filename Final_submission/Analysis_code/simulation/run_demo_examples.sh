#!/usr/bin/env bash

# Run three representative KaSim examples using paths local to this submission package.
# This script is intentionally small so that a reader can inspect and reuse it easily.

set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
OUTPUT_DIR="$PROJECT_ROOT/Demo_runs"

mkdir -p "$OUTPUT_DIR/slot_weakltp_60" "$OUTPUT_DIR/receptor_stheta_60" "$OUTPUT_DIR/exocytosis_ctheta_60"

KaSim -mode batch -l 1235 -p 1 \
  -d "$OUTPUT_DIR/slot_weakltp_60" \
  -o slot_weakltp_60.csv \
  -i "$PROJECT_ROOT/Models/Slot/Agents.ka" \
  -i "$PROJECT_ROOT/Models/Slot/Variables.ka" \
  -i "$PROJECT_ROOT/Models/Slot/Rules.ka" \
  -i "$PROJECT_ROOT/Models/Slot/Observables.ka" \
  -i "$PROJECT_ROOT/Models/Slot/Modifications.ka" \
  -i "$PROJECT_ROOT/Protocols/calcium_only_60/weak_ltp_burst.ka" \
  -mixture "$PROJECT_ROOT/Models/Slot/8020.ka"

KaSim -mode batch -l 1235 -p 1 \
  -d "$OUTPUT_DIR/receptor_stheta_60" \
  -o receptor_stheta_60.csv \
  -i "$PROJECT_ROOT/Models/Receptor/Agents.ka" \
  -i "$PROJECT_ROOT/Models/Receptor/Variables.ka" \
  -i "$PROJECT_ROOT/Models/Receptor/Rules.ka" \
  -i "$PROJECT_ROOT/Models/Receptor/Observables.ka" \
  -i "$PROJECT_ROOT/Models/Receptor/Modifications.ka" \
  -i "$PROJECT_ROOT/Protocols/calcium_only_60/spaced_theta_burst_stheta.ka" \
  -mixture "$PROJECT_ROOT/Models/Receptor/8020.ka"

KaSim -mode batch -l 1235 -p 1 \
  -d "$OUTPUT_DIR/exocytosis_ctheta_60" \
  -o exocytosis_ctheta_60.csv \
  -i "$PROJECT_ROOT/Models/Exocytosis/Agents.ka" \
  -i "$PROJECT_ROOT/Models/Exocytosis/Variables.ka" \
  -i "$PROJECT_ROOT/Models/Exocytosis/Rules.ka" \
  -i "$PROJECT_ROOT/Models/Exocytosis/Observables.ka" \
  -i "$PROJECT_ROOT/Models/Exocytosis/Modifications.ka" \
  -i "$PROJECT_ROOT/Protocols/calcium_only_60/compressed_theta_burst_ctheta.ka" \
  -mixture "$PROJECT_ROOT/Models/Exocytosis/8020.ka"

echo "Demo KaSim runs completed under $OUTPUT_DIR"
