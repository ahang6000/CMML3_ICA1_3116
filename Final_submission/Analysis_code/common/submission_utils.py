#!/usr/bin/env python3

"""Utility helpers shared by the portable analysis and plotting scripts."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from project_paths import GENERATED_TABLES_DIR, RAW_RESULTS, STITCHED_RESULTS


def ensure_generated_dir() -> None:
    GENERATED_TABLES_DIR.mkdir(parents=True, exist_ok=True)


def find_raw_csv(version: int, model_key: str, protocol_key: str | None = None, baseline: bool = False) -> Path:
    base = RAW_RESULTS[version] / model_key
    if baseline:
        folder = base / "calcium_only_baseline" / "no_protocol"
    else:
        folder = base / "calcium_only" / protocol_key
    matches = sorted(folder.glob("*.csv"))
    if not matches:
        raise FileNotFoundError(folder)
    return matches[0]


def find_stitched_csv(version: int, model_key: str, protocol_key: str) -> Path | None:
    folder = STITCHED_RESULTS[version] / model_key / "calcium_only_uniform1235" / protocol_key
    matches = sorted(folder.glob("*.csv"))
    return matches[0] if matches else None


def load_protocol(version: int, model_key: str, protocol_key: str) -> pd.DataFrame:
    stitched = find_stitched_csv(version, model_key, protocol_key)
    path = stitched if stitched is not None else find_raw_csv(version, model_key, protocol_key=protocol_key)
    return pd.read_csv(path, comment="#")


def load_baseline(version: int, model_key: str) -> pd.DataFrame:
    return pd.read_csv(find_raw_csv(version, model_key, baseline=True), comment="#")


def matched_delta(version: int, model_key: str, protocol_key: str, column: str) -> pd.Series:
    protocol_df = load_protocol(version, model_key, protocol_key)
    baseline_df = load_baseline(version, model_key)
    common_times = sorted(set(protocol_df["[T]"]).intersection(set(baseline_df["[T]"])))
    protocol_df = protocol_df[protocol_df["[T]"].isin(common_times)].copy().reset_index(drop=True)
    baseline_df = baseline_df[baseline_df["[T]"].isin(common_times)].copy().reset_index(drop=True)
    return protocol_df[column] - baseline_df[column]


def safe_ratio(numerator: pd.Series, denominator: pd.Series) -> pd.Series:
    return (numerator / denominator.replace(0, np.nan)).replace([np.inf, -np.inf], np.nan)
