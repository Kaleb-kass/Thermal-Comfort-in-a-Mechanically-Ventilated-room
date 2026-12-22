#!/usr/bin/env python3
"""Heat and mass balance schematic (transient run, mean over 120-135 s; values from postProcessing)."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyArrow
GAIN, LOSS, AIR, INK, MUTED = "#c2410c", "#1d5fb8", "#0f766e", "#1a1a19", "#5f5e58"
fig = plt.figure(figsize=(12, 8), dpi=200); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 12); ax.set_ylim(0, 8); ax.axis("off")
def box(x, y, w, h, fc, ec="none", lw=0): ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec=ec, lw=lw))
def arrow(x, y, dx, dy, c): ax.add_patch(FancyArrow(x, y, dx, dy, width=0.11, head_width=0.32, head_length=0.22, length_includes_head=True, fc=c, ec="none"))
def label(x, y, head, sub, c, ha="center"):
    ax.text(x, y, head, ha=ha, va="bottom", fontsize=14, color=INK, fontweight="bold")
    ax.text(x, y - 0.05, sub, ha=ha, va="top", fontsize=10.5, color=MUTED, linespacing=1.4)
    ax.plot([x - (0.3 if ha == "center" else 0), x + (0.3 if ha == "center" else 0.6)], [y + 0.36] * 2, color=c, lw=3)
ax.text(0.3, 7.65, "Heat and mass balance of the office air", fontsize=19, color=INK, va="center")
ax.text(0.3, 7.25, "Transient simulation, average over 120–135 s · schematic, not to scale", fontsize=11, color=MUTED, va="center")
box(2.3, 2.0, 7.4, 4.2, "#f6f5f1", MUTED, 2)                       # room
box(9.66, 3.1, 0.14, 1.8, LOSS)                                    # window
box(5.0, 6.15, 0.7, 0.1, AIR); box(7.6, 6.15, 0.7, 0.1, AIR)
box(3.0, 6.08, 0.9, 0.12, GAIN)                                    # lights
for x in (3.4, 7.3):                                               # people, desks, monitors
    box(x - 0.18, 2.45, 0.36, 0.85, "#8a8880"); ax.add_patch(Circle((x, 3.52), 0.19, fc="#8a8880", ec="none"))
    box(x + 0.35, 2.95, 1.0, 0.08, "#8a8880"); box(x + 1.1, 3.03, 0.08, 0.5, GAIN)
arrow(5.35, 7.0, 0, -0.72, AIR)
ax.text(5.15, 6.68, "Supply  0.1005 kg/s\n18.0 °C", ha="right", va="center", fontsize=11.5, color=INK)
arrow(7.95, 6.28, 0, 0.72, AIR)
ax.text(8.2, 6.68, "Return  0.1008 kg/s\n21.3 °C", ha="left", va="center", fontsize=11.5, color=INK)
arrow(3.45, 6.05, 0, -0.95, GAIN); label(3.45, 4.65, "+160 W", "Lights", GAIN)
arrow(3.4, 3.8, 0, 0.55, GAIN);    arrow(7.3, 3.8, 0, 0.55, GAIN)
ax.text(5.35, 4.02, "Occupants  +300 W", ha="center", fontsize=13, fontweight="bold", color=INK)
ax.plot([3.65, 4.15], [4.07, 4.07], color=GAIN, lw=2); ax.plot([6.55, 7.05], [4.07, 4.07], color=GAIN, lw=2)
arrow(5.65, 2.75, -0.55, 0.45, GAIN); arrow(8.4, 3.6, -0.45, 0.45, GAIN)
ax.text(5.9, 2.5, "Equipment  +240 W", ha="center", fontsize=13, fontweight="bold", color=INK)
label(6.25, 5.12, "Stored in air  93 W", "room still warming, about 4 °C per hour", MUTED)
arrow(9.8, 3.9, 1.35, 0, LOSS); label(10.8, 4.95, "−108 W", "window\n(0 °C outside)", LOSS)
arrow(2.3, 3.9, -1.35, 0, LOSS); label(1.2, 4.95, "−170 W", "walls, floor\nand ceiling", LOSS)
box(0.3, 0.2, 11.4, 0.85, "#f0efe9")
ax.text(6, 0.78, "Heat:  700 W gains  ≈  108 window + 170 fabric + 332 ventilation + 93 storage  = 703 W", ha="center", va="center", fontsize=12.5, color=INK)
ax.text(6, 0.43, "Mass:  0.1005 kg/s in  ≈  0.1008 kg/s out  (difference 0.3%)          Ventilation heat removal 332 W = ṁ·cp·(21.3 − 18.0 °C)", ha="center", va="center", fontsize=10.5, color=MUTED)
fig.savefig("images/heat_mass_balance.png", facecolor="white")
