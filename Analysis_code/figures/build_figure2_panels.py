#!/usr/bin/env python3

"""Build the portable figure-2 panel board from archived CSV files."""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

THIS_DIR = Path(__file__).resolve().parent
sys.path.append(str(THIS_DIR.parent / "common"))

from project_paths import FIGURES_DIR, PROTOCOLS, PROTOCOL_COLORS
from submission_utils import load_protocol, safe_ratio


OUT_DIR = FIGURES_DIR / "main"
PANELS_DIR = OUT_DIR / "fig2_panels"


def style_axis(ax: plt.Axes, ylabel: str, title: str) -> None:
    ax.set_xlabel("Time")
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    ax.grid(alpha=0.18, linewidth=0.6)
    ax.set_xlim(0, 1235)


def draw_slot_capture(ax: plt.Axes) -> None:
    for protocol_key, protocol_label in PROTOCOLS:
        df = load_protocol(60, "slot", protocol_key)
        ratio = safe_ratio(df["AMPA_PSD"], df["AMPA_PSD"] + df["AMPA_X"])
        ax.plot(df["[T]"], ratio, lw=2.2, color=PROTOCOL_COLORS[protocol_label], label=protocol_label)
    style_axis(ax, "PSD-capture ratio", "Slot: PSD-capture ratio over time")
    ax.legend(frameon=False, fontsize=8, loc="best")


def draw_receptor_s831(ax: plt.Axes) -> None:
    for protocol_key, protocol_label in PROTOCOLS:
        df = load_protocol(60, "receptor", protocol_key)
        ax.plot(df["[T]"], df["S831_P"], lw=2.2, color=PROTOCOL_COLORS[protocol_label], label=protocol_label)
    style_axis(ax, "S831_P", "Receptor: S831_P over time")
    ax.legend(frameon=False, fontsize=8, loc="best")


def draw_receptor_s845(ax: plt.Axes) -> None:
    for protocol_key, protocol_label in PROTOCOLS:
        df = load_protocol(60, "receptor", protocol_key)
        ax.plot(df["[T]"], df["S845_P"], lw=2.2, color=PROTOCOL_COLORS[protocol_label], label=protocol_label)
    style_axis(ax, "S845_P", "Receptor: S845_P over time")
    ax.legend(frameon=False, fontsize=8, loc="best")


def draw_exocytosis_endo(ax: plt.Axes) -> None:
    for protocol_key, protocol_label in PROTOCOLS:
        df = load_protocol(60, "exocytosis", protocol_key)
        ax.plot(df["[T]"], df["AMPA_endo"], lw=2.2, color=PROTOCOL_COLORS[protocol_label], label=protocol_label)
    style_axis(ax, "AMPA_endo", "Exocytosis: internal pool over time")
    ax.legend(frameon=False, fontsize=8, loc="best")


def draw_exocytosis_x(ax: plt.Axes) -> None:
    for protocol_key, protocol_label in PROTOCOLS:
        df = load_protocol(60, "exocytosis", protocol_key)
        ax.plot(df["[T]"], df["AMPA_X"], lw=2.2, color=PROTOCOL_COLORS[protocol_label], label=protocol_label)
    style_axis(ax, "AMPA_X", "Exocytosis: extrasynaptic surface pool over time")
    ax.legend(frameon=False, fontsize=8, loc="best")


def draw_exocytosis_psd(ax: plt.Axes) -> None:
    for protocol_key, protocol_label in PROTOCOLS:
        df = load_protocol(60, "exocytosis", protocol_key)
        ax.plot(df["[T]"], df["AMPA_PSD"], lw=2.2, color=PROTOCOL_COLORS[protocol_label], label=protocol_label)
    style_axis(ax, "AMPA_PSD", "Exocytosis: PSD-associated pool over time")
    ax.legend(frameon=False, fontsize=8, loc="best")


def draw_s845_stheta_vs_psd(ax: plt.Axes) -> None:
    df = load_protocol(60, "receptor", "stheta")
    ax.plot(df["[T]"], df["S845_P"], lw=2.2, color="#7a3e9d", label="S845_P")
    ax.plot(df["[T]"], df["AMPA_PSD"], lw=2.2, color="#94a3b8", label="AMPA_PSD")
    style_axis(ax, "Value", "Receptor: sTheta, S845_P and AMPA_PSD")
    ax.legend(frameon=False, fontsize=8, loc="best")


def draw_placeholder(ax: plt.Axes) -> None:
    ax.set_facecolor("#f8fafc")
    for spine in ax.spines.values():
        spine.set_linestyle("--")
        spine.set_color("#94a3b8")
    ax.set_xticks([])
    ax.set_yticks([])
    ax.text(0.5, 0.6, "Mechanistic schematic", ha="center", va="center", fontsize=14, fontweight="bold", color="#475569", transform=ax.transAxes)
    ax.text(0.5, 0.38, "Added in the final composite figure", ha="center", va="center", fontsize=11, color="#64748b", transform=ax.transAxes)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    PANELS_DIR.mkdir(parents=True, exist_ok=True)

    fig, axes = plt.subplots(3, 3, figsize=(17.5, 15.2))
    plt.subplots_adjust(wspace=0.32, hspace=0.34)

    draw_slot_capture(axes[0, 0])
    draw_receptor_s831(axes[0, 1])
    draw_receptor_s845(axes[0, 2])
    draw_exocytosis_endo(axes[1, 0])
    draw_exocytosis_x(axes[1, 1])
    draw_exocytosis_psd(axes[1, 2])
    draw_s845_stheta_vs_psd(axes[2, 0])
    draw_placeholder(axes[2, 1])
    draw_placeholder(axes[2, 2])

    for ax, letter in zip(axes.flatten(), list("ABCDEFGHI")):
        ax.text(-0.14, 1.08, letter, transform=ax.transAxes, fontsize=16, fontweight="bold", va="top")

    fig.suptitle("Figure 2 preview: mechanistic observables across the three models", fontsize=16, y=0.995)
    fig.tight_layout(rect=[0, 0, 1, 0.975])
    fig.savefig(OUT_DIR / "FIG2_MECHANISTIC_PREVIEW.svg")
    fig.savefig(OUT_DIR / "FIG2_MECHANISTIC_PREVIEW.png", dpi=220)
    plt.close(fig)
    print(f"Wrote Figure 2 panel board to {OUT_DIR}")


if __name__ == "__main__":
    main()
