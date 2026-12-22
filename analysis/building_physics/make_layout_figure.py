"""Room layout figure drawn from the coordinates used by office_3d/scripts/gen_snappy.py and system/topoSetDict."""
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyArrowPatch
FG, MUT, WIN, SUP, RET, HEAT, FILL = "#1f2328", "#57606a", "#0072B2", "#009E73", "#CC79A7", "#D55E00", "#eef1f4"
plt.rcParams.update({"font.size": 10, "axes.edgecolor": MUT})
people = [(1.7, 1.0), (4.2, 1.0), (1.7, 2.6), (4.2, 2.6)]
fig, (a, b) = plt.subplots(1, 2, figsize=(13, 4.6), gridspec_kw={"width_ratios": [6, 4]})
# ---- plan ----
a.add_patch(Rectangle((0, 0), 6, 4, fc="white", ec=FG, lw=2))
a.plot([1.5, 4.5], [4, 4], color=WIN, lw=6, solid_capstyle="butt"); a.text(3.0, 4.12, "window 3.0 m × 1.5 m (sill 0.9 m), outdoor air 0 °C", ha="center", color=WIN)
a.plot([1.5, 4.5], [2.0, 2.0], color=SUP, lw=4, solid_capstyle="butt"); a.text(0.08, 2.0, "supply slot\n3.0 × 0.1 m", ha="left", va="center", color=SUP, fontsize=8)
a.annotate("", xy=(3.0, 2.45), xytext=(3.0, 2.05), arrowprops=dict(arrowstyle="->", color=SUP, lw=1.6)); a.text(3.0, 2.58, "jet 45° towards window", color=SUP, fontsize=8.5, ha="center", va="center")
a.add_patch(Rectangle((5.0, 2.8), 0.5, 0.6, fc="none", ec=RET, lw=2)); a.text(5.25, 3.5, "return", ha="center", color=RET, fontsize=9)
for x0, y0 in ((1.4, 1.3), (3.9, 1.3), (1.4, 2.7), (3.9, 2.7)): a.add_patch(Rectangle((x0, y0), 0.6, 0.6, fc="#fff3c4", ec="#b08900", lw=1, ls="--"))
a.add_patch(Rectangle((5.5, 0.3), 0.5, 2.0, fc="#c9d1d9", ec=MUT)); a.text(5.75, 1.3, "cabinet", rotation=90, ha="center", va="center", fontsize=9)
for i, (px, py) in enumerate(people, 1):
    a.add_patch(Rectangle((px - 0.7, py + 0.35), 1.4, 0.7, fc=FILL, ec=MUT, lw=1)); a.add_patch(Circle((px, py), 0.17, fc=HEAT, ec=FG, lw=0.8, alpha=0.8)); a.text(px, py - 0.35, f"seat {i}", ha="center", fontsize=9)
fig.text(0.02, 0.005, "Orange: occupants (4 × 75 W).  Grey boxes: desks with monitor and laptop (4 × 60 W).  Dashed yellow: ceiling light panels (4 × 40 W).", fontsize=8.5, color=MUT)
a.set_xlim(-0.2, 6.2); a.set_ylim(-0.1, 4.5); a.set_aspect("equal"); a.set_xlabel("x [m]"); a.set_ylabel("y [m]"); a.set_title("Plan view", loc="left", fontweight="bold")
# ---- section x = 1.7 ----
b.add_patch(Rectangle((0, 0), 4, 2.8, fc="white", ec=FG, lw=2)); b.add_patch(Rectangle((3.97, 0.9), 0.06, 1.5, fc=WIN, ec="none")); b.text(3.9, 1.65, "window", rotation=90, ha="right", va="center", color=WIN)
b.add_patch(Rectangle((1.95, 2.76), 0.1, 0.04, fc=SUP, ec="none")); b.annotate("", xy=(2.45, 2.3), xytext=(2.0, 2.75), arrowprops=dict(arrowstyle="->", color=SUP, lw=1.6)); b.text(2.05, 2.55, "supply", color=SUP, fontsize=9, ha="right")
for px, py in ((1.7, 1.0), (1.7, 2.6)):
    b.add_patch(Circle((py, 1.32), 0.11, fc=HEAT, ec=FG, lw=0.6)); b.add_patch(Rectangle((py - 0.17, 0.56), 0.34, 0.58, fc=HEAT, ec=FG, lw=0.6, alpha=0.85))
    b.add_patch(Rectangle((py, 0.415), 0.45, 0.17, fc=HEAT, ec=FG, lw=0.6, alpha=0.85)); b.add_patch(Rectangle((py + 0.385, 0.05), 0.13, 0.4, fc=HEAT, ec=FG, lw=0.6, alpha=0.85))
    b.add_patch(Rectangle((py + 0.35, 0.72), 0.7, 0.04, fc=MUT, ec="none")); b.add_patch(Rectangle((py + 0.93, 0.76), 0.04, 0.3, fc="#444c56", ec="none"))
b.set_xlim(-0.1, 4.2); b.set_ylim(-0.1, 2.95); b.set_aspect("equal"); b.set_xlabel("y [m]   (window at the right)"); b.set_ylabel("z [m]"); b.set_title("Section x = 1.7 m (through seats 1 and 3)", loc="left", fontweight="bold")
fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig("../images/report_layout.png", dpi=170, facecolor="white")
