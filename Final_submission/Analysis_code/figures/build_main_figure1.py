#!/usr/bin/env python3

"""Build the portable version of the main Figure 1 panel board from archived CSV files."""

from __future__ import annotations

import math
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np
import pandas as pd

THIS_DIR = Path(__file__).resolve().parent
sys.path.append(str(THIS_DIR.parent / "common"))

from project_paths import FIGURES_DIR, MODELS, PROTOCOLS, PROTOCOL_COLORS
from submission_utils import load_protocol, matched_delta


OUT_DIR = FIGURES_DIR / "main"


def style_time_axis(ax: plt.Axes, ylabel: str = "AMPA_PSD") -> None:
    ax.set_xlabel("Time")
    ax.set_ylabel(ylabel)
    ax.set_xlim(0, 1235)
    ax.grid(alpha=0.18, linewidth=0.6)


def compute_metrics() -> pd.DataFrame:
    rows = []
    for version in [60, 250]:
        for model_key, model_label in MODELS:
            for protocol_key, protocol_label in PROTOCOLS:
                delta_psd = matched_delta(version, model_key, protocol_key, "AMPA_PSD")
                peak = float(delta_psd.max())
                endpoint = float(delta_psd.iloc[-1])
                persistence = endpoint / peak if peak > 0 else math.nan
                rows.append(
                    {
                        "version": version,
                        "model_key": model_key,
                        "model": model_label,
                        "protocol": protocol_label,
                        "protocol_key": protocol_key,
                        "peak_delta_psd": peak,
                        "endpoint_delta_psd": endpoint,
                        "persistence_ratio": persistence,
                    }
                )
    return pd.DataFrame(rows)


def panel_protocol_curves(ax: plt.Axes, model_key: str, model_label: str) -> None:
    for protocol_key, protocol_label in PROTOCOLS:
        df = load_protocol(60, model_key, protocol_key)
        ax.plot(df["[T]"], df["AMPA_PSD"], lw=2.2, color=PROTOCOL_COLORS[protocol_label], label=protocol_label)
    style_time_axis(ax)
    ax.set_title(f"{model_label}: five protocols at 60 calcium")
    ax.legend(frameon=False, fontsize=7, loc="best")


def panel_versions_all_protocols(ax: plt.Axes) -> None:
    styles = {60: "-", 250: "--"}
    for version in [60, 250]:
        for protocol_key, protocol_label in PROTOCOLS:
            df = load_protocol(version, "slot", protocol_key)
            ax.plot(df["[T]"], df["AMPA_PSD"], lw=2.0, color=PROTOCOL_COLORS[protocol_label], linestyle=styles[version])
    style_time_axis(ax)
    ax.set_title("Slot: 60 vs 250 across all protocols")
    protocol_handles = [Line2D([0], [0], color=PROTOCOL_COLORS[p], lw=2.5, label=p) for _, p in PROTOCOLS]
    version_handles = [
        Line2D([0], [0], color="#111827", lw=2.5, linestyle=styles[v], label=f"{v} calcium") for v in [60, 250]
    ]
    legend1 = ax.legend(handles=protocol_handles, frameon=False, fontsize=7, loc="upper left", title="Protocol", title_fontsize=8)
    ax.add_artist(legend1)
    ax.legend(handles=version_handles, frameon=False, fontsize=7, loc="upper right", title="Condition", title_fontsize=8)


def panel_versions_one_protocol(ax: plt.Axes, protocol_key: str, protocol_label: str) -> None:
    styles = {60: "-", 250: "--"}
    for version in [60, 250]:
        df = load_protocol(version, "slot", protocol_key)
        ax.plot(df["[T]"], df["AMPA_PSD"], lw=2.5, color=PROTOCOL_COLORS[protocol_label], linestyle=styles[version], label=f"{version} calcium")
    style_time_axis(ax)
    ax.set_title(f"Slot: {protocol_label}, 60 vs 250")
    ax.legend(frameon=False, fontsize=8, loc="best")


def panel_rank_change(ax: plt.Axes, metrics: pd.DataFrame) -> None:
    sub = metrics[metrics["model"] == "Slot"]
    x = np.arange(len(PROTOCOLS))
    offsets = {60: -0.12, 250: 0.12}
    colors = {60: "#1d4ed8", 250: "#dc2626"}

    rank_map = {}
    for version in [60, 250]:
        series = sub[sub["version"] == version].set_index("protocol")["endpoint_delta_psd"]
        rank_map[version] = series.rank(ascending=False, method="average")

    for i, (_, protocol_label) in enumerate(PROTOCOLS):
        y60 = float(rank_map[60][protocol_label])
        y250 = float(rank_map[250][protocol_label])
        ax.plot([x[i] + offsets[60], x[i] + offsets[250]], [y60, y250], color="#64748b", lw=1.6)
        ax.scatter(x[i] + offsets[60], y60, s=58, color=colors[60], zorder=3)
        ax.scatter(x[i] + offsets[250], y250, s=58, color=colors[250], zorder=3)

    ax.set_xticks(x)
    ax.set_xticklabels([label for _, label in PROTOCOLS], rotation=25, ha="right")
    ax.set_ylabel("Rank on endpoint delta of AMPA_PSD")
    ax.set_title("Slot: ranking changes (60 vs 250)")
    ax.invert_yaxis()
    ax.set_ylim(len(PROTOCOLS) + 0.5, 0.5)
    ax.grid(axis="y", alpha=0.18, linewidth=0.6)


def panel_heatmap(ax: plt.Axes, metrics: pd.DataFrame, metric_key: str, title: str, cmap: str) -> None:
    matrix = []
    order = ["Slot", "Exocytosis", "Receptor"]
    version60 = metrics[metrics["version"] == 60]
    for model_label in order:
        row = []
        for _, protocol_label in PROTOCOLS:
            row.append(float(version60[(version60["model"] == model_label) & (version60["protocol"] == protocol_label)][metric_key].iloc[0]))
        matrix.append(row)
    matrix = np.array(matrix, dtype=float)
    im = ax.imshow(matrix, aspect="auto", cmap=cmap)
    ax.set_xticks(np.arange(len(PROTOCOLS)))
    ax.set_xticklabels([label for _, label in PROTOCOLS], rotation=25, ha="right")
    ax.set_yticks(np.arange(len(order)))
    ax.set_yticklabels(order)
    ax.set_title(title)
    for i in range(matrix.shape[0]):
        for j in range(matrix.shape[1]):
            ax.text(j, i, f"{matrix[i, j]:.2f}" if metric_key == "persistence_ratio" else f"{matrix[i, j]:.0f}", ha="center", va="center", fontsize=8, color="white")
    plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    metrics = compute_metrics()
    metrics.to_csv(OUT_DIR / "fig1_psd_metrics_preview.csv", index=False)

    fig, axes = plt.subplots(3, 3, figsize=(17.5, 15.2))
    plt.subplots_adjust(wspace=0.32, hspace=0.36)

    panel_protocol_curves(axes[0, 0], "slot", "Slot")
    panel_protocol_curves(axes[0, 1], "exocytosis", "Exocytosis")
    panel_protocol_curves(axes[0, 2], "receptor", "Receptor")
    panel_versions_all_protocols(axes[1, 0])
    panel_versions_one_protocol(axes[1, 1], "weak_ltp", "weakLTP")
    panel_rank_change(axes[1, 2], metrics)
    panel_heatmap(axes[2, 0], metrics, "peak_delta_psd", "Peak delta of AMPA_PSD", "viridis")
    panel_heatmap(axes[2, 1], metrics, "endpoint_delta_psd", "Endpoint delta of AMPA_PSD", "magma")
    panel_heatmap(axes[2, 2], metrics, "persistence_ratio", "Persistence ratio", "cividis")

    for ax, letter in zip(axes.flatten(), list("ABCDEFGHI")):
        ax.text(-0.14, 1.08, letter, transform=ax.transAxes, fontsize=16, fontweight="bold", va="top")

    fig.suptitle("Figure 1 preview: protocol comparison using AMPA_PSD", fontsize=16, y=0.995)
    fig.tight_layout(rect=[0, 0, 1, 0.975])
    fig.savefig(OUT_DIR / "FIG1_PROTOCOLS_COMPARISON_PREVIEW.svg")
    fig.savefig(OUT_DIR / "FIG1_PROTOCOLS_COMPARISON_PREVIEW.png", dpi=220)
    plt.close(fig)
    print(f"Wrote Figure 1 outputs to {OUT_DIR}")


if __name__ == "__main__":
    main()
