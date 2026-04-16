#!/usr/bin/env python3

"""Build the supplementary figures used in the submission package."""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

THIS_DIR = Path(__file__).resolve().parent
sys.path.append(str(THIS_DIR.parent / "common"))

from project_paths import FIGURES_DIR, MODEL_COLORS, MODELS, PROTOCOL_COLORS, PROTOCOLS
from submission_utils import load_protocol, safe_ratio


OUT_DIR = FIGURES_DIR / "supplementary"


def style_time_axis(ax: plt.Axes, ylabel: str, title: str) -> None:
    ax.set_title(title, fontsize=11)
    ax.set_xlabel("Time")
    ax.set_ylabel(ylabel)
    ax.set_xlim(0, 1235)
    ax.grid(alpha=0.18, linewidth=0.6)
    ax.tick_params(labelsize=8)


def add_row_label(ax: plt.Axes, text: str) -> None:
    ax.text(-0.32, 0.5, text, rotation=90, va="center", ha="center", fontsize=12, fontweight="bold", transform=ax.transAxes)


def save_svg_png(fig: plt.Figure, stem: str) -> None:
    fig.savefig(OUT_DIR / f"{stem}.svg")
    fig.savefig(OUT_DIR / f"{stem}.png", dpi=220)
    plt.close(fig)


def make_fig_s1() -> None:
    fig, axes = plt.subplots(3, 5, figsize=(22, 12.2))
    plt.subplots_adjust(wspace=0.28, hspace=0.38)

    for row_idx, (model_key, model_label) in enumerate(MODELS):
        for col_idx, (protocol_key, protocol_label) in enumerate(PROTOCOLS):
            ax = axes[row_idx, col_idx]
            df = load_protocol(60, model_key, protocol_key)
            ax.plot(df["[T]"], df["AMPA_PSD"], lw=2.25, color=PROTOCOL_COLORS[protocol_label])
            style_time_axis(ax, "AMPA_PSD", protocol_label)
            if col_idx == 0:
                add_row_label(ax, f"{model_label}\nAMPA_PSD")

    fig.suptitle("Supplementary Figure S1. Single-protocol AMPA_PSD trajectories for each model", fontsize=16, y=0.995)
    fig.tight_layout(rect=[0.03, 0, 1, 0.975])
    save_svg_png(fig, "FIG_S1_SINGLE_PROTOCOL_BY_MODEL")


def make_fig_s2() -> None:
    fig, axes = plt.subplots(3, 5, figsize=(22, 12.6))
    plt.subplots_adjust(wspace=0.28, hspace=0.4)

    styles = {60: "-", 250: "--"}
    for col_idx, (protocol_key, protocol_label) in enumerate(PROTOCOLS):
        ax = axes[0, col_idx]
        for version in [60, 250]:
            df = load_protocol(version, "slot", protocol_key)
            ax.plot(df["[T]"], df["AMPA_PSD"], lw=2.2, color=PROTOCOL_COLORS[protocol_label], linestyle=styles[version], label=f"{version} calcium")
        style_time_axis(ax, "AMPA_PSD", protocol_label)
        if col_idx == 0:
            add_row_label(ax, "Slot\nAMPA_PSD\n60 vs 250")
        ax.legend(frameon=False, fontsize=7, loc="best")

    for col_idx, (protocol_key, protocol_label) in enumerate(PROTOCOLS):
        ax = axes[1, col_idx]
        df = load_protocol(60, "slot", protocol_key)
        ratio = safe_ratio(df["AMPA_PSD"], df["AMPA_PSD"] + df["AMPA_X"])
        ax.plot(df["[T]"], ratio, lw=2.2, color=PROTOCOL_COLORS[protocol_label])
        style_time_axis(ax, "PSD-capture ratio", protocol_label)
        ax.set_ylim(0.0, 1.0)
        if col_idx == 0:
            add_row_label(ax, "Slot\nPSD-capture\nratio")

    for col_idx, (protocol_key, protocol_label) in enumerate(PROTOCOLS):
        ax = axes[2, col_idx]
        for model_key, model_label in [("slot", "Slot"), ("receptor", "Receptor"), ("exocytosis", "Exocytosis")]:
            df = load_protocol(60, model_key, protocol_key)
            ratio = safe_ratio(df["AMPA_PSD"], df["AMPA_PSD"] + df["AMPA_X"])
            ax.plot(df["[T]"], ratio, lw=2.0, color=MODEL_COLORS[model_label], label=model_label)
        style_time_axis(ax, "PSD-capture ratio", protocol_label)
        ax.set_ylim(0.45, 1.0)
        if col_idx == 0:
            add_row_label(ax, "Cross-model\nPSD-capture\nratio")
        ax.legend(frameon=False, fontsize=7, loc="best")

    fig.suptitle("Supplementary Figure S2. Slot calcium comparison and PSD-capture ratio views", fontsize=16, y=0.995)
    fig.tight_layout(rect=[0.03, 0, 1, 0.975])
    save_svg_png(fig, "FIG_S2_SLOT_CALCIUM_AND_CAPTURE")


def make_fig_s3() -> None:
    fig, axes = plt.subplots(3, 5, figsize=(22, 12.6))
    plt.subplots_adjust(wspace=0.28, hspace=0.4)

    for col_idx, (protocol_key, protocol_label) in enumerate(PROTOCOLS):
        df = load_protocol(60, "receptor", protocol_key)

        ax1 = axes[0, col_idx]
        ax1.plot(df["[T]"], df["S831_P"], lw=2.2, color=PROTOCOL_COLORS[protocol_label])
        style_time_axis(ax1, "S831_P", protocol_label)
        if col_idx == 0:
            add_row_label(ax1, "Receptor\nS831_P")

        ax2 = axes[1, col_idx]
        ax2.plot(df["[T]"], df["S845_P"], lw=2.2, color=PROTOCOL_COLORS[protocol_label])
        style_time_axis(ax2, "S845_P", protocol_label)
        if col_idx == 0:
            add_row_label(ax2, "Receptor\nS845_P")

        ax3 = axes[2, col_idx]
        ax3.plot(df["[T]"], df["AMPA_PSD"], lw=2.2, color=PROTOCOL_COLORS[protocol_label])
        style_time_axis(ax3, "AMPA_PSD", protocol_label)
        if col_idx == 0:
            add_row_label(ax3, "Receptor\nAMPA_PSD")

    fig.suptitle("Supplementary Figure S3. Receptor-model phospho trajectories aligned with AMPA_PSD", fontsize=16, y=0.995)
    fig.tight_layout(rect=[0.03, 0, 1, 0.975])
    save_svg_png(fig, "FIG_S3_RECEPTOR_PHOSPHO_AND_PSD")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    make_fig_s1()
    make_fig_s2()
    make_fig_s3()
    print(f"Wrote supplementary figures to {OUT_DIR}")


if __name__ == "__main__":
    main()
