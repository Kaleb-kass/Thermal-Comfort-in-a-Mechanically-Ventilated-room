#!/usr/bin/env python3
"""Figures for the academic report that are not produced by the analysis scripts.
Run from academic_report/ :  python3 -I make_figures.py
Reads only files that already exist (no OpenFOAM run):  postProcessing/planes of office_3d_analysis, building_physics.json, Nielsen profiles."""
import csv
import json
import os
import re

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyArrow
from matplotlib.tri import Triangulation, LinearTriInterpolator

ROOT = ".."
OUT = "figures"
PL = f"{ROOT}/office_3d_analysis/postProcessing/planes"
BG, FG, MUT, GRID = "#ffffff", "#1f2328", "#57606a", "#d0d7de"
OI = dict(blue="#0072B2", orange="#E69F00", green="#009E73", verm="#D55E00", pink="#CC79A7", sky="#56B4E9", yellow="#F0E442")
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": FG, "axes.labelcolor": FG, "xtick.color": FG,
                     "ytick.color": FG, "axes.edgecolor": GRID, "font.size": 10.5, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6})
bp = json.load(open(f"{ROOT}/report_calcs/building_physics.json"))
tdirs = sorted([d for d in os.listdir(PL) if 120 <= float(d) <= 135], key=float)


# ----------------------------------------------------------------------------------------------- 1. heat and mass balance diagram
def fig_balance():
    tr = bp["balance"]["transient"]
    GAIN, LOSS, AIR, INK, MUTED = "#c2410c", "#1d5fb8", "#0f766e", "#1a1a19", "#5f5e58"
    fig = plt.figure(figsize=(12, 6.95), dpi=200); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 12); ax.set_ylim(0, 6.95); ax.axis("off")

    def box(x, y, w, h, fc, ec="none", lw=0): ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec=ec, lw=lw))
    def arrow(x, y, dx, dy, c): ax.add_patch(FancyArrow(x, y, dx, dy, width=0.11, head_width=0.32, head_length=0.22, length_includes_head=True, fc=c, ec="none"))
    def label(x, y, head, sub, c):
        ax.text(x, y, head, ha="center", va="bottom", fontsize=14, color=INK, fontweight="bold")
        ax.text(x, y - 0.05, sub, ha="center", va="top", fontsize=10.5, color=MUTED, linespacing=1.4)
        ax.plot([x - 0.3, x + 0.3], [y + 0.36] * 2, color=c, lw=3)

    box(2.3, 1.7, 7.4, 4.2, "#f6f5f1", MUTED, 2)                                          # room
    box(9.66, 2.8, 0.14, 1.8, LOSS)                                                       # window
    box(5.0, 5.85, 0.7, 0.1, AIR); box(7.6, 5.85, 0.7, 0.1, AIR); box(3.0, 5.78, 0.9, 0.12, GAIN)
    for x in (3.4, 7.3):
        box(x - 0.18, 2.15, 0.36, 0.85, "#8a8880"); ax.add_patch(Circle((x, 3.22), 0.19, fc="#8a8880", ec="none"))
        box(x + 0.35, 2.65, 1.0, 0.08, "#8a8880"); box(x + 1.1, 2.73, 0.08, 0.5, GAIN)
    arrow(5.35, 6.7, 0, -0.72, AIR)
    ax.text(5.15, 6.38, f"Supply  {tr['m_in']:.4f} kg/s\n{tr['T_sup']:.1f} °C", ha="right", va="center", fontsize=11.5, color=INK)
    arrow(7.95, 5.98, 0, 0.72, AIR)
    ax.text(8.2, 6.38, f"Return  {tr['m_out']:.4f} kg/s\n{tr['T_ret']:.1f} °C", ha="left", va="center", fontsize=11.5, color=INK)
    ax.text(8.2, 5.62, f"removes {tr['vent']:.0f} W", ha="left", va="center", fontsize=10.5, color=MUTED)
    arrow(3.45, 5.75, 0, -0.95, GAIN); label(3.45, 4.35, f"+{tr['lights']:.0f} W", "Lights", GAIN)
    arrow(3.4, 3.5, 0, 0.55, GAIN); arrow(7.3, 3.5, 0, 0.55, GAIN)
    ax.text(5.35, 3.72, f"Occupants  +{tr['occupants']:.0f} W", ha="center", fontsize=13, fontweight="bold", color=INK)
    ax.plot([3.65, 4.15], [3.77, 3.77], color=GAIN, lw=2); ax.plot([6.55, 7.05], [3.77, 3.77], color=GAIN, lw=2)
    arrow(5.65, 2.45, -0.55, 0.45, GAIN); arrow(8.4, 3.3, -0.45, 0.45, GAIN)
    ax.text(5.9, 2.2, f"Equipment  +{tr['equipment']:.0f} W", ha="center", fontsize=13, fontweight="bold", color=INK)
    label(6.25, 4.82, f"Warming of the room air  {tr['storage']:.0f} W", f"volume-mean temperature rising by {tr['dTdt_K_per_h']:.1f} K per hour", MUTED)
    arrow(9.8, 3.6, 1.35, 0, LOSS); label(10.8, 4.65, f"−{-tr['window']:.0f} W", "window\n(0 °C outside)", LOSS)
    arrow(2.3, 3.6, -1.35, 0, LOSS); label(1.2, 4.65, f"−{-tr['shell']:.0f} W", "walls, floor\nand ceiling\n(neighbours at 18 °C)", LOSS)
    box(0.3, 0.15, 11.4, 0.95, "#f0efe9")
    tot = -tr["window"] - tr["shell"] + tr["vent"] + tr["storage"]
    ax.text(6, 0.82, f"Heat (W):  {tr['gains']:.0f} gains  ≈  {-tr['window']:.0f} window + {-tr['shell']:.0f} fabric + {tr['vent']:.0f} ventilation + {tr['storage']:.0f} air warming  =  {tot:.0f}"
            f"   (difference {tr['unaccounted']:.1f} W)", ha="center", va="center", fontsize=12, color=INK)
    ax.text(6, 0.42, f"Mass:  {tr['m_in']:.4f} kg/s in,  {tr['m_out']:.4f} kg/s out  (the warming air expands, so {tr['mass_imbalance_pct']:.2f} % more leaves than enters)"
            f"      Ventilation term = ṁ·c$_p$·(T$_{{ret}}$ − T$_{{sup}}$)", ha="center", va="center", fontsize=9.6, color=MUTED)
    fig.savefig(f"{OUT}/f02_balance.png", facecolor="white"); plt.close(fig)


# ----------------------------------------------------------------------------------------------- 2. time-averaged flow on three planes
def load_plane(name, field):
    """Return coordinates (n,3) and array (nt, n, ncomp) of a sampled plane over 120-135 s."""
    arrs = [np.loadtxt(f"{PL}/{d}/{field}_plane_{name}.raw", comments="#") for d in tdirs]
    return arrs[0][:, :3], np.array([a[:, 3:] for a in arrs])


def make_tri(a, b):
    t = Triangulation(a, b); T = t.triangles
    e = np.max(np.hypot(a[T] - a[T[:, [1, 2, 0]]], b[T] - b[T[:, [1, 2, 0]]]), axis=1); t.set_mask(e > 0.16); return t


def stream(ax, tri, ua, va, extent, density=1.6, color="#ffffff", lw=0.7):
    """Streamlines of the time-mean in-plane velocity on a regular grid (triangle masking keeps lines out of solids)."""
    x = np.linspace(extent[0], extent[1], 260); y = np.linspace(extent[2], extent[3], int(260 * (extent[3] - extent[2]) / (extent[1] - extent[0])) + 1)
    X, Y = np.meshgrid(x, y)
    U = LinearTriInterpolator(tri, ua)(X, Y); V = LinearTriInterpolator(tri, va)(X, Y)
    ax.streamplot(x, y, np.ma.filled(U, 0.0), np.ma.filled(V, 0.0), density=density, color=color, linewidth=lw, arrowsize=0.8, minlength=0.15)


def cbar(fig, ax, c, label, pad=0.12):
    cb = fig.colorbar(c, ax=ax, orientation="horizontal", pad=pad, fraction=0.06); cb.set_label(label); return cb


def furniture_plan(ax):
    for px, py in ((1.7, 1.0), (4.2, 1.0), (1.7, 2.6), (4.2, 2.6)):
        ax.add_patch(Circle((px, py), 0.17, fc="none", ec=FG, lw=0.9))
        ax.add_patch(Rectangle((px - 0.7, py + 0.35), 1.4, 0.7, fc="none", ec=MUT, lw=0.7, ls="--"))
    ax.add_patch(Rectangle((5.0, 2.8), 0.5, 0.6, fc="none", ec="#009E73", lw=1.1)); ax.plot([1.5, 4.5], [2.0, 2.0], color="#009E73", lw=3)
    ax.plot([1.5, 4.5], [3.985, 3.985], color="#0072B2", lw=4); ax.add_patch(Rectangle((5.5, 0.3), 0.5, 2.0, fc="#d0d7de", ec=GRID))
    ax.set_xlim(0, 6); ax.set_ylim(0, 4); ax.set_aspect("equal"); ax.grid(False)


def fig_flow_mean():
    fig, ax = plt.subplots(2, 2, figsize=(12.4, 9.4))
    # plan view z = 1.1 m
    xyz, U = load_plane("z11", "U"); _, T = load_plane("z11", "T"); tri = make_tri(xyz[:, 0], xyz[:, 1])
    Um = np.linalg.norm(U, axis=2).mean(0); Ub = U.mean(0); Tm = T[:, :, 0].mean(0) - 273.15
    c = ax[0, 0].tripcolor(tri, Um, cmap="magma", vmin=0, vmax=0.3, shading="gouraud"); furniture_plan(ax[0, 0]); stream(ax[0, 0], tri, Ub[:, 0], Ub[:, 1], (0, 6, 0, 4))
    ax[0, 0].set_title("Plan view, z = 1.1 m: air speed and streamlines", loc="left", fontsize=11.5); cbar(fig, ax[0, 0], c, "time-averaged air speed [m/s]")
    c = ax[0, 1].tripcolor(tri, Tm, cmap="coolwarm", vmin=18, vmax=24, shading="gouraud"); furniture_plan(ax[0, 1])
    ax[0, 1].set_title("Plan view, z = 1.1 m: air temperature", loc="left", fontsize=11.5); cbar(fig, ax[0, 1], c, "time-averaged air temperature [°C]")
    for a in ax[0]: a.set_xlabel("x [m]")
    ax[0, 0].set_ylabel("y [m]  (window at top)")
    # section x = 1.7 m
    xyz, U = load_plane("x17", "U"); _, T = load_plane("x17", "T"); tri = make_tri(xyz[:, 1], xyz[:, 2])
    Um = np.linalg.norm(U, axis=2).mean(0); Ub = U.mean(0); Tm = T[:, :, 0].mean(0) - 273.15
    for k, (vals, cm, lo, hi, lab, ttl) in enumerate(((Um, "magma", 0, 0.3, "time-averaged air speed [m/s]", "Section x = 1.7 m: air speed and streamlines"),
                                                    (Tm, "coolwarm", 18, 24, "time-averaged air temperature [°C]", "Section x = 1.7 m: air temperature"))):
        a = ax[1, k]; c = a.tripcolor(tri, vals, cmap=cm, vmin=lo, vmax=hi, shading="gouraud")
        if k == 0: stream(a, tri, Ub[:, 1], Ub[:, 2], (0, 4, 0, 2.8))
        a.add_patch(Rectangle((3.985, 0.9), 0.03, 1.5, fc="#0072B2", ec="none")); a.plot([1.95, 2.05], [2.795, 2.795], color="#009E73", lw=4)
        a.set_xlim(0, 4); a.set_ylim(0, 2.8); a.set_aspect("equal"); a.grid(False); a.set_xlabel("y [m]  (window at right)"); a.set_title(ttl, loc="left", fontsize=11.5); cbar(fig, a, c, lab)
    ax[1, 0].set_ylabel("z [m]")
    fig.tight_layout(); fig.savefig(f"{OUT}/f_flow_mean.png", dpi=170); plt.close(fig)


def fig_flow_y10():
    xyz, U = load_plane("y10", "U"); _, T = load_plane("y10", "T"); tri = make_tri(xyz[:, 0], xyz[:, 2])
    Um = np.linalg.norm(U, axis=2).mean(0); Ub = U.mean(0); Tm = T[:, :, 0].mean(0) - 273.15
    fig, ax = plt.subplots(2, 1, figsize=(10.2, 8.6))
    for k, (vals, cm, lo, hi, lab, ttl) in enumerate(((Um, "magma", 0, 0.3, "time-averaged air speed [m/s]", "Section y = 1.0 m (through the two front-row occupants): air speed and streamlines"),
                                                    (Tm, "coolwarm", 18, 24, "time-averaged air temperature [°C]", "Section y = 1.0 m: air temperature"))):
        a = ax[k]; c = a.tripcolor(tri, vals, cmap=cm, vmin=lo, vmax=hi, shading="gouraud")
        if k == 0: stream(a, tri, Ub[:, 0], Ub[:, 2], (0, 6, 0, 2.8), density=2.0)
        a.add_patch(Rectangle((5.5, 0), 0.5, 1.8, fc="#d0d7de", ec=GRID))
        a.set_xlim(0, 6); a.set_ylim(0, 2.8); a.set_aspect("equal"); a.grid(False); a.set_ylabel("z [m]"); a.set_title(ttl, loc="left", fontsize=11.5)
        cb = fig.colorbar(c, ax=a, orientation="vertical", pad=0.02, fraction=0.04); cb.set_label(lab)
    ax[1].set_xlabel("x [m]")
    fig.tight_layout(); fig.savefig(f"{OUT}/f_flow_y10.png", dpi=170); plt.close(fig)


def fig_snapshots():
    xyz, U = load_plane("x17", "U"); tri = make_tri(xyz[:, 1], xyz[:, 2]); tt = np.array([float(d) for d in tdirs])
    picks = [0, int(np.argmin(abs(tt - 127.6))), len(tt) - 1]
    fig, ax = plt.subplots(1, 3, figsize=(12.6, 3.9), sharey=True)
    for a, i in zip(ax, picks):
        sp = np.linalg.norm(U[i], axis=1); c = a.tripcolor(tri, sp, cmap="magma", vmin=0, vmax=0.4, shading="gouraud")
        a.add_patch(Rectangle((3.985, 0.9), 0.03, 1.5, fc="#0072B2", ec="none")); a.plot([1.95, 2.05], [2.795, 2.795], color="#009E73", lw=4)
        a.set_xlim(0, 4); a.set_ylim(0, 2.8); a.set_aspect("equal"); a.grid(False); a.set_xlabel("y [m]  (window at right)"); a.set_title(f"t = {tt[i]:.1f} s", loc="left", fontsize=11.5)
    ax[0].set_ylabel("z [m]")
    cb = fig.colorbar(c, ax=ax, orientation="vertical", fraction=0.025, pad=0.02); cb.set_label("instantaneous air speed [m/s]")
    fig.savefig(f"{OUT}/f_snapshots.png", dpi=170, bbox_inches="tight"); plt.close(fig)


# ----------------------------------------------------------------------------------------------- 2b. mesh illustration
def fig_mesh():
    """Section x = 1.7 m as sampled: each cut cell is split into triangles, so the triangle size follows the local cell size."""
    xyz, _ = load_plane("x17", "T"); tri = make_tri(xyz[:, 1], xyz[:, 2])
    fig, ax = plt.subplots(1, 2, figsize=(12.2, 4.9), gridspec_kw=dict(width_ratios=[4.0, 3.1]))
    ax[0].triplot(tri, lw=0.25, color="#1f2328"); ax[0].set_xlim(0, 4); ax[0].set_ylim(0, 2.8)
    ax[0].add_patch(Rectangle((0.55, 0.9), 0.9, 0.7, fc="none", ec=OI["verm"], lw=1.6)); ax[0].text(0.5, 0.82, "close-up\n(right)", color=OI["verm"], fontsize=9.5, ha="right", va="top")
    ax[0].text(0.08, 2.72, "100 mm cells", fontsize=9.5, va="top", bbox=dict(fc="white", ec="none", alpha=0.85, pad=1.5))
    ax[0].text(0.35, 1.93, "50 mm cells (refinement box around the occupied zone)", fontsize=9.5, va="top", bbox=dict(fc="white", ec="none", alpha=0.85, pad=1.5))
    ax[1].triplot(tri, lw=0.4, color="#1f2328"); ax[1].set_xlim(0.55, 1.45); ax[1].set_ylim(0.9, 1.6)
    ax[1].text(0.57, 1.57, "12.5 mm cells on the body surfaces", fontsize=9.5, va="top", bbox=dict(fc="white", ec="none", alpha=0.85, pad=1.5))
    for a in ax: a.set_aspect("equal"); a.grid(False); a.set_xlabel("y [m]  (window at y = 4 m)")
    ax[0].set_ylabel("z [m]")
    for sp in ax[1].spines.values(): sp.set_edgecolor(OI["verm"]); sp.set_linewidth(1.6)
    fig.tight_layout(); fig.savefig(f"{OUT}/f_mesh.png", dpi=170); plt.close(fig)


# ----------------------------------------------------------------------------------------------- 3. PMV against room temperature
def fig_pmv():
    src = open(f"{ROOT}/report_calcs/building_physics.py").read(); ns = {}
    exec(src[src.index("def pmv"):src.index("ppd = lambda")], {"np": np}, ns); pmv = ns["pmv"]
    T = np.linspace(17.5, 25.0, 151)
    fig, ax = plt.subplots(figsize=(8.4, 5.2))
    ax.axhspan(-0.2, 0.2, color="#009E73", alpha=0.10, lw=0); ax.axhspan(-0.5, 0.5, color="#E69F00", alpha=0.10, lw=0)
    ax.text(17.6, 0.10, "Category A  (|PMV| ≤ 0.2)", ha="left", va="center", fontsize=9, color="#007a5a"); ax.text(17.6, 0.35, "Category B  (|PMV| ≤ 0.5)", ha="left", va="center", fontsize=9, color="#9a6a00")
    cols = {0.7: OI["sky"], 0.85: OI["blue"], 1.0: "#1f2328", 1.15: OI["verm"]}
    for clo, c in cols.items():
        y = np.array([pmv(t, t, 0.08, 40, 1.2, clo) for t in T]); ax.plot(T, y, color=c, lw=2.4 if clo == 1.0 else 1.6, label=f"clothing {clo:.2f} clo")
    P = lambda t: float(pmv(t, t, 0.08, 40, 1.2, 1.0))
    lum = bp["lumped"]; cfd_top = 20.80; cfd_row = lum["model_equivalent"]["T_room"]
    lo, hi = lum["neighbours_16C"]["T_room"], lum["neighbours_20C"]["T_room"]; Ts_ = lum["standard"]["T_room"]
    h1 = ax.errorbar([Ts_], [P(Ts_)], xerr=[[Ts_ - lo], [hi - Ts_]], fmt="s", color=OI["green"], ms=8, capsize=4, lw=2, zorder=5,
                     label=f"lumped balance, standard films: {Ts_:.1f} °C\n(range {lo:.1f}–{hi:.1f} °C, neighbours at 16–20 °C)")
    h2, = ax.plot([cfd_top], [P(cfd_top)], "o", color=OI["verm"], ms=9, mec="white", zorder=6, label=f"simulation: operative temperature\nof the occupied zone, {cfd_top:.1f} °C")
    h3, = ax.plot([cfd_row], [P(cfd_row)], "D", color="#6b7280", ms=7, zorder=5, label=f"lumped balance, convection-only\nconductances: {cfd_row:.1f} °C")
    leg1 = ax.legend(frameon=False, loc="upper left", fontsize=9.5, title="clothing, seated office work, 1.2 met, 0.08 m/s, 40 % RH", title_fontsize=9, handles=[l for l in ax.get_lines()[:4]])
    ax.add_artist(leg1)
    ax.legend(handles=[h2, h3, h1], frameon=True, framealpha=0.95, edgecolor=GRID, loc="lower right", fontsize=8.6, labelspacing=0.9)
    ax.axhline(0, color=MUT, lw=0.8); ax.set_xlim(17.5, 25.0); ax.set_ylim(-1.3, 1.1)
    ax.set_xlabel("room temperature, air = radiant [°C]"); ax.set_ylabel("predicted mean vote (PMV)")
    fig.tight_layout(); fig.savefig(f"{OUT}/f_pmv_sensitivity.png", dpi=170); plt.close(fig)


# ----------------------------------------------------------------------------------------------- 4. Nielsen: horizontal lines (original inputs, medium mesh)
def fig_nielsen_horizontal():
    H, U0 = 3.0, 0.455
    rows = list(csv.reader(open(f"{ROOT}/nielsen_benchmark/compare/nielsen_measurements_aau.csv")))

    def num(r, i):
        try: return float(r[i])
        except (ValueError, IndexError): return None
    tabs, cur = [], None
    for r in rows:
        v = [num(r, i) for i in (1, 2, 3, 5, 6, 7)]
        if all(x is not None for x in v):
            if cur is None: cur = []; tabs.append(cur)
            cur.append(v)
        else: cur = None
    T1 = np.array(tabs[1])
    fig, ax = plt.subplots(2, 2, figsize=(11.6, 7.4))
    for j, (ttl, cols, fn) in enumerate((("Line 0.084 m below the ceiling (y = h/2 from the ceiling)", slice(0, 3), "y_top_k_U.xy"),
                                         ("Line 0.084 m above the floor (y = h/2 from the floor)", slice(3, 6), "y_bottom_k_U.xy"))):
        d = np.loadtxt(f"{ROOT}/nielsen_benchmark/postProcessing/profilesHoriz/3682/{fn}"); x = d[:, 0] / H; u = d[:, 2] / U0; rms = np.sqrt(d[:, 1]) / 1.1 / U0
        ref = T1[:, cols]
        ax[0, j].plot(x, u, color=OI["blue"], lw=2.2, label="OpenFOAM, k–ω SST"); ax[0, j].plot(ref[:, 0], ref[:, 1], "o", color=OI["verm"], ms=4.5, label="measurement (Nielsen 1990)")
        ax[1, j].plot(x, rms, color=OI["blue"], lw=2.2); ax[1, j].plot(ref[:, 0], ref[:, 2], "o", color=OI["verm"], ms=4.5)
        ax[0, j].set_title(ttl, loc="left", fontsize=10.5); ax[0, j].set_ylabel("mean velocity  ū / u₀"); ax[1, j].set_ylabel("rms velocity  u′ / u₀"); ax[1, j].set_xlabel("x / H")
    ax[0, 0].legend(frameon=False, fontsize=9.5)
    ax[1, 0].text(0.02, 0.04, "model rms estimated from k with √k ≈ 1.1 √(u′²)", transform=ax[1, 0].transAxes, fontsize=8.5, color=MUT)
    fig.tight_layout(); fig.savefig(f"{OUT}/f_nielsen_horizontal.png", dpi=170); plt.close(fig)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    fig_balance(); print("balance")
    fig_flow_mean(); print("flow mean")
    fig_flow_y10(); print("flow y10")
    fig_snapshots(); print("snapshots")
    fig_mesh(); print("mesh")
    fig_pmv(); print("pmv")
    fig_nielsen_horizontal(); print("nielsen horizontal")
