#!/usr/bin/env python3
"""Render sampled planes (postProcessing/planes/<t>/*.raw) to presentation images."""
import sys, numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.tri import Triangulation, LinearTriInterpolator
from matplotlib.patches import Rectangle, Circle
T = sys.argv[1] if len(sys.argv) > 1 else "3000"
D = f"postProcessing/planes/{T}"; OUT = sys.argv[2] if len(sys.argv) > 2 else "../images"
BG, FG = "#0d1117", "#e6edf3"
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": FG,
    "axes.labelcolor": FG, "xtick.color": FG, "ytick.color": FG, "axes.edgecolor": "#30363d", "font.size": 11})
AX = {"Y1": (0, 2), "Y2": (0, 2), "X1": (1, 2), "Z": (0, 1)}      # plane -> (horizontal, vertical) coords

def load(field, pl):
    a = np.loadtxt(f"{D}/{field}_plane{pl}.raw", comments="#"); return a
def grid(pl, field, comp=None, n=420):
    a = load(field, pl); h, v = AX[pl]; x, y = a[:, h], a[:, v]
    tri = Triangulation(x, y)
    e = np.max(np.hypot(x[tri.triangles] - x[tri.triangles][:, [1, 2, 0]], y[tri.triangles] - y[tri.triangles][:, [1, 2, 0]]), axis=1)
    tri.set_mask(e > 0.2)                                            # hide holes (solids)
    xs = np.linspace(x.min(), x.max(), n); ys = np.linspace(y.min(), y.max(), int(n * (y.max() - y.min()) / (x.max() - x.min())) + 2)
    X, Y = np.meshgrid(xs, ys)
    def interp(col): return LinearTriInterpolator(tri, col)(X, Y)
    return X, Y, interp, a
def speed_and_vel(pl):
    X, Y, interp, a = grid(pl, "U"); h, v = AX[pl]
    uh, uv = interp(a[:, 3 + h]), interp(a[:, 3 + v])
    return X, Y, uh, uv, np.hypot(uh, uv + 0 * uh)
def field(pl, f, scale=1.0, off=0.0):
    X, Y, interp, a = grid(pl, f); return X, Y, interp(a[:, 3]) * scale + off
def show(ax, X, Y, Z, cmap, vmin, vmax, label, fig):
    im = ax.imshow(Z, origin="lower", extent=[X.min(), X.max(), Y.min(), Y.max()], cmap=cmap, vmin=vmin, vmax=vmax, aspect="equal", interpolation="bilinear")
    cb = fig.colorbar(im, ax=ax, fraction=0.045, shrink=0.85, pad=0.02, aspect=22); cb.set_label(label); cb.outline.set_edgecolor("#30363d"); return im
def streams(ax, X, Y, uh, uv, sp):
    xs, ys = X[0], Y[:, 0]; U = np.ma.filled(uh, 0.0); V = np.ma.filled(uv, 0.0)
    ax.streamplot(xs, ys, U, V, color="white", density=2.2, linewidth=0.6 + 1.6 * np.clip(np.ma.filled(sp, 0) / 0.4, 0, 1), arrowsize=0.7, minlength=0.15)

# ---------- 1) vertical sections: temperature + airflow ----------
for pl, ttl, xl in (("X1", "Section x = 1.7 m (through two occupants, window and diffuser)", "y [m]  (window on the right)"),
                    ("Y1", "Section y = 1.0 m (through the front-row occupants)", "x [m]")):
    fig, axs = plt.subplots(*((1, 2) if pl == "X1" else (2, 1)), figsize=((14.5, 5.6) if pl == "X1" else (8.6, 7.6)), dpi=170, constrained_layout=True)
    X, Y, Z = field(pl, "T", off=-273.15); show(axs[0], X, Y, Z, "coolwarm", 16, 26, "air temperature [°C]", fig)
    X, Y, uh, uv, sp = speed_and_vel(pl); show(axs[1], X, Y, sp, "magma", 0, 0.45, "air speed [m/s]", fig); streams(axs[1], X, Y, uh, uv, sp)
    for a, t in zip(axs, ("Temperature", "Air speed and streamlines")): a.set_title(t, loc="left", fontsize=12); a.set_ylabel("z [m]")
    [a.set_xlabel(xl) for a in axs]; fig.suptitle(ttl + "  [FINE mesh]", fontsize=13)
    if pl == "X1":
        for a in axs:
            a.add_patch(Rectangle((3.97, 0.9), 0.03, 1.5, color="#58a6ff", lw=0)); a.add_patch(Rectangle((1.95, 2.77), 0.1, 0.03, color="#3fb950", lw=0))
        axs[0].text(3.9, 1.65, "window", color="#58a6ff", ha="right", va="center", fontsize=10); axs[0].text(2.0, 2.65, "supply", color="#3fb950", ha="center", fontsize=10)
    fig.savefig(f"{OUT}/section_{pl}.png"); plt.close(fig)

# ---------- 2) plan view at seated head height ----------
fig, axs = plt.subplots(1, 3, figsize=(18, 4.9), dpi=170, constrained_layout=True)
specs = [("T", "coolwarm", 18.5, 22.5, "air temperature [°C]", dict(off=-273.15), "Temperature"),
         ("PMV", "RdBu_r", -1.0, 1.0, "PMV  (blue cool, red warm)", {}, "Predicted mean vote"),
         ("PPD", "YlOrRd", 5, 25, "PPD [% dissatisfied]", {}, "Predicted % dissatisfied")]
for ax, (f, cm, lo, hi, lab, kw, t) in zip(axs, specs):
    X, Y, Z = field("Z", f, **kw); show(ax, X, Y, Z, cm, lo, hi, lab, fig); ax.set_title(t + " at z = 1.1 m", loc="left", fontsize=12)
    for (px, py) in [(1.7, 1.0), (4.2, 1.0), (1.7, 2.6), (4.2, 2.6)]:
        ax.add_patch(Rectangle((px - 0.7, py + 0.35), 1.4, 0.7, fc="#6e7681", ec="none", alpha=0.85)); ax.add_patch(Circle((px, py), 0.17, fc="#161b22", ec=FG, lw=1))
    ax.add_patch(Rectangle((5.5, 0.3), 0.5, 2.0, fc="#6e7681", ec="none", alpha=0.85))
    ax.plot([1.5, 4.5], [3.99, 3.99], color="#58a6ff", lw=4); ax.plot([1.5, 4.5], [2.0, 2.0], color="#3fb950", lw=2, ls="--"); ax.add_patch(Rectangle((5.0, 2.8), 0.5, 0.6, fc="none", ec="#3fb950", ls="--"))
    ax.set_xlabel("x [m]"); ax.set_ylabel("y [m]"); ax.set_xlim(0, 6); ax.set_ylim(0, 4.0)
axs[0].text(3.0, 3.8, "window (0 °C outside)", color="#58a6ff", ha="center", fontsize=8, va="center")
axs[0].text(3.0, 2.13, "ceiling supply slot", color="#3fb950", ha="center", fontsize=8, va="bottom")
fig.suptitle("Office, plan view at seated head height — FINE mesh, 1500 it (no radiation)", fontsize=13); fig.savefig(f"{OUT}/plan_comfort.png"); plt.close(fig)
print("images written to", OUT)
