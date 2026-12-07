"""Reproduce the paired diagnostic chart from the public JSON excerpt.
Run: python scripts/plot_stability.py
Dependency: matplotlib
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / "data/stability-comparison.json").read_text(encoding="utf-8"))
before = data["candidates"]["C283"]
after = data["candidates"]["C286"]
metrics = ("first100ms_camera_deg_s", "after200ms_camera_deg_s")
matplotlib.rcParams["svg.fonttype"] = "none"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11,
    "axes.spines.top": False, "axes.spines.right": False,
})
fig, ax = plt.subplots(figsize=(9, 3.8), facecolor="#f8fafc")
ax.set_facecolor("#f8fafc")
x = [0, 1]
a = ax.bar([i - .18 for i in x], [before[k] for k in metrics],
           .32, color="#94a3b8", label="C283")
b = ax.bar([i + .18 for i in x], [after[k] for k in metrics],
           .32, color="#0d9488", label="C286")
ax.bar_label(a, fmt="%.2f", padding=4)
ax.bar_label(b, fmt="%.2f", padding=4)
ax.set_xticks(x, ["First 100 ms after handoff", "After 200 ms"])
ax.set_ylim(0, 9.8)
ax.set_ylabel("Peak camera speed (deg / engine s)")
ax.set_title("Retiming reduced wrist-camera motion at stage handoff",
             loc="left", pad=18, fontweight="bold", fontsize=14)
ax.legend(frameon=False, ncol=2, loc="upper right")
ax.yaxis.grid(True, color="#e2e8f0")
ax.set_axisbelow(True)
fig.text(.13, .02,
         "Paired diagnostic: Task 1, seed 2026102900.  First 100 ms: -53.2%.",
         color="#475569", fontsize=10)
fig.subplots_adjust(bottom=.19, top=.82, left=.13, right=.97)
fig.savefig(ROOT / "assets/wrist-stability.svg", format="svg", metadata={"Date": None})
plt.close(fig)
