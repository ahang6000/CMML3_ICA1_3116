#!/usr/bin/env python3

"""Append the packaged mechanistic schematic beneath the figure-2 panel board."""

from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image

THIS_DIR = Path(__file__).resolve().parent
sys.path.append(str(THIS_DIR.parent / "common"))

from project_paths import FIGURES_DIR


FIG2_PREVIEW = FIGURES_DIR / "main" / "FIG2_MECHANISTIC_PREVIEW.png"
MECHANISM_PANEL = FIGURES_DIR / "assets" / "mechanism_panel.png"
OUT_PNG = FIGURES_DIR / "main" / "FIG2_WITH_MECHANISM.png"

TARGET_WIDTH = 6000
GAP = 90
MARGIN = 40


def fit_width(image: Image.Image, width: int) -> Image.Image:
    if image.width == width:
        return image
    height = round(image.height * width / image.width)
    return image.resize((width, height), Image.Resampling.LANCZOS)


def main() -> None:
    fig2 = Image.open(FIG2_PREVIEW).convert("RGBA")
    mechanism = Image.open(MECHANISM_PANEL).convert("RGBA")

    fig2 = fit_width(fig2, TARGET_WIDTH)
    mechanism = fit_width(mechanism, TARGET_WIDTH)

    canvas_width = TARGET_WIDTH + 2 * MARGIN
    canvas_height = fig2.height + mechanism.height + GAP + 2 * MARGIN
    canvas = Image.new("RGBA", (canvas_width, canvas_height), (255, 255, 255, 255))

    canvas.alpha_composite(fig2, (MARGIN, MARGIN))
    canvas.alpha_composite(mechanism, (MARGIN, MARGIN + fig2.height + GAP))

    canvas.convert("RGB").save(OUT_PNG, quality=95)
    print(f"Wrote final Figure 2 composite to {OUT_PNG}")


if __name__ == "__main__":
    main()
