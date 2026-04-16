#!/usr/bin/env python3

"""Recompute compact metric tables used by the portable figure pipeline."""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

THIS_DIR = Path(__file__).resolve().parent
sys.path.append(str(THIS_DIR.parent / "common"))

from project_paths import GENERATED_TABLES_DIR, MODELS, PROTOCOLS
from submission_utils import ensure_generated_dir, load_protocol, matched_delta, safe_ratio


def build_fig1_metrics() -> pd.DataFrame:
    rows = []
    for version in [60, 250]:
        for model_key, model_label in MODELS:
            for protocol_key, protocol_label in PROTOCOLS:
                delta_psd = matched_delta(version, model_key, protocol_key, "AMPA_PSD")
                peak = float(delta_psd.max())
                endpoint = float(delta_psd.iloc[-1])
                persistence = endpoint / peak if peak > 0 else float("nan")
                rows.append(
                    {
                        "version": version,
                        "model_key": model_key,
                        "model": model_label,
                        "protocol_key": protocol_key,
                        "protocol": protocol_label,
                        "peak_delta_psd": peak,
                        "endpoint_delta_psd": endpoint,
                        "persistence_ratio": persistence,
                    }
                )
    return pd.DataFrame(rows)


def build_cross_model_capture() -> pd.DataFrame:
    rows = []
    for protocol_key, protocol_label in PROTOCOLS:
        for model_key, model_label in MODELS:
            df = load_protocol(60, model_key, protocol_key)
            ratio = safe_ratio(df["AMPA_PSD"], df["AMPA_PSD"] + df["AMPA_X"])
            rows.append(
                {
                    "protocol": protocol_label,
                    "model": model_label,
                    "ratio_initial": float(ratio.iloc[0]),
                    "ratio_min": float(ratio.min()),
                    "ratio_max": float(ratio.max()),
                    "ratio_final": float(ratio.iloc[-1]),
                    "t_last": float(df["[T]"].iloc[-1]),
                }
            )
    return pd.DataFrame(rows)


def build_receptor_split_capture() -> pd.DataFrame:
    rows = []
    for protocol_key, protocol_label in PROTOCOLS:
        df = load_protocol(60, "receptor", protocol_key)
        ratio = safe_ratio(df["AMPA_PSD"], df["AMPA_PSD"] + df["AMPA_X"])
        rows.append(
            {
                "protocol": protocol_label,
                "initial": float(ratio.iloc[0]),
                "min": float(ratio.min()),
                "max": float(ratio.max()),
                "final": float(ratio.iloc[-1]),
                "t_last": float(df["[T]"].iloc[-1]),
            }
        )
    return pd.DataFrame(rows)


def main() -> None:
    ensure_generated_dir()

    fig1 = build_fig1_metrics()
    cross_model = build_cross_model_capture()
    receptor_capture = build_receptor_split_capture()

    fig1.to_csv(GENERATED_TABLES_DIR / "fig1_psd_metrics_portable.csv", index=False)
    cross_model.to_csv(GENERATED_TABLES_DIR / "cross_model_psd_capture_ratio_60_portable.csv", index=False)
    receptor_capture.to_csv(GENERATED_TABLES_DIR / "receptor_psd_capture_ratio_60_portable.csv", index=False)

    print(f"Wrote generated tables to {GENERATED_TABLES_DIR}")


if __name__ == "__main__":
    main()
