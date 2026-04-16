#!/usr/bin/env python3

"""Shared project paths and plotting constants for the portable submission package."""

from __future__ import annotations

from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
MODELS_DIR = PROJECT_ROOT / "Models"
PROTOCOLS_DIR = PROJECT_ROOT / "Protocols"
DATA_DIR = PROJECT_ROOT / "Data"
FIGURES_DIR = PROJECT_ROOT / "Figures"
DOCS_DIR = PROJECT_ROOT / "Docs"

RAW_RESULTS = {
    60: DATA_DIR / "raw_results_60",
    250: DATA_DIR / "raw_results_250",
}

STITCHED_RESULTS = {
    60: DATA_DIR / "stitched_60_1235",
    250: DATA_DIR / "stitched_250_1235",
}

SOURCE_DATA_DIR = DATA_DIR / "source_data"
GENERATED_TABLES_DIR = SOURCE_DATA_DIR / "generated"

PROTOCOLS = [
    ("single_theta", "Single theta"),
    ("ctheta", "cTheta"),
    ("stheta", "sTheta"),
    ("weak_ltp", "weakLTP"),
    ("hfs", "HFS"),
]

MODELS = [
    ("slot", "Slot"),
    ("exocytosis", "Exocytosis"),
    ("receptor", "Receptor"),
]

PROTOCOL_COLORS = {
    "Single theta": "#2a6f97",
    "cTheta": "#c44536",
    "sTheta": "#7a3e9d",
    "weakLTP": "#2d6a4f",
    "HFS": "#b08900",
}

MODEL_COLORS = {
    "Slot": "#1d4ed8",
    "Receptor": "#c2410c",
    "Exocytosis": "#0f766e",
}
