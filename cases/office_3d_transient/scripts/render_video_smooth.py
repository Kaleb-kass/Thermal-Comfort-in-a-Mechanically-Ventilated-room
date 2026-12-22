#!/usr/bin/env python3
"""Smooth 30 fps, real-time version (linear blend between saved 0.2 s states). Frames for the video from postProcessing/videoPlanes (section x = 1.7 m)."""
import glob, os, sys, numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.tri import Triangulation
from matplotlib.collections import LineCollection
OUT = "../images/video/frames_smooth"; os.makedirs(OUT, exist_ok=True)
times = sorted(os.listdir("postProcessing/videoPlanes"), key=float)
load = lambda t, f: np.loadtxt(f"postProcessing/videoPlanes/{t}/{f}_planeX1.raw", comments="#")

# interpolation weights computed once (the sample points do not move)
p = load(times[0], "T"); y, z = p[:, 1], p[:, 2]
tri = Triangulation(y, z); T_ = tri.triangles
edge = np.max(np.hypot(y[T_] - y[T_][:, [1, 2, 0]], z[T_] - z[T_][:, [1, 2, 0]]), axis=1); tri.set_mask(edge > 0.2)
nx, nz = 401, 281; gy, gz = np.linspace(0, 4, nx), np.linspace(0, 2.8, nz); GY, GZ = np.meshgrid(gy, gz)
idx = tri.get_trifinder()(GY, GZ); ok = idx >= 0; v = T_[idx[ok]]
x1, x2, x3, z1, z2, z3 = y[v[:, 0]], y[v[:, 1]], y[v[:, 2]], z[v[:, 0]], z[v[:, 1]], z[v[:, 2]]
den = (z2 - z3) * (x1 - x3) + (x3 - x2) * (z1 - z3)
w1 = ((z2 - z3) * (GY[ok] - x3) + (x3 - x2) * (GZ[ok] - z3)) / den
w2 = ((z3 - z1) * (GY[ok] - x3) + (x1 - x3) * (GZ[ok] - z3)) / den
W = np.stack([w1, w2, 1 - w1 - w2], axis=1)
def grid(vals):
    g = np.full(GY.shape, np.nan); g[ok] = np.sum(vals[v] * W, axis=1)
    for _ in range(4):                 # close pinhole gaps only (needs 5 of 8 valid neighbours, solids stay open)
        q = np.pad(g, 1, mode="edge")
        nb = np.stack([q[1+i:q.shape[0]-1+i, 1+j:q.shape[1]-1+j] for i in (-1, 0, 1) for j in (-1, 0, 1) if (i, j) != (0, 0)])
        cnt = np.sum(~np.isnan(nb), axis=0); hole = np.isnan(g) & (cnt >= 5)
        g[hole] = np.nansum(nb, axis=0)[hole] / cnt[hole]
    return g

def sample(F, P):                       # bilinear lookup of a grid field at points P (n,2)
    fy = np.clip(P[:, 0] / 4 * (nx - 1), 0, nx - 1.001); fz = np.clip(P[:, 1] / 2.8 * (nz - 1), 0, nz - 1.001)
    i, k = fy.astype(int), fz.astype(int); a, b = fy - i, fz - k
    return (F[k, i] * (1 - a) * (1 - b) + F[k, i + 1] * a * (1 - b) + F[k + 1, i] * (1 - a) * b + F[k + 1, i + 1] * a * b)

def streamlines(U, V, seeds, ds=0.02, n=16):
    """Unit-speed RK2 integration both ways from fixed seeds (instantaneous in-plane streamlines)."""
    halves = []
    for sgn in (-1, 1):
        P = seeds.copy(); alive = np.ones(len(P), bool); path = [P.copy()]
        for _ in range(n):
            u, w = sample(U, P), sample(V, P); s = np.hypot(u, w) + 1e-9
            M = P + 0.5 * ds * sgn * np.c_[u / s, w / s]
            u2, w2_ = sample(U, M), sample(V, M); s2 = np.hypot(u2, w2_) + 1e-9
            Q = P + ds * sgn * np.c_[u2 / s2, w2_ / s2]
            alive &= (s > 0.015) & (Q[:, 0] > 0) & (Q[:, 0] < 4) & (Q[:, 1] > 0) & (Q[:, 1] < 2.8)
            P = np.where(alive[:, None], Q, P); path.append(P.copy())
        halves.append(np.array(path))
    return np.concatenate([halves[0][::-1], halves[1][1:]]).transpose(1, 0, 2)

BG, FG = "#0d1117", "#e6edf3"
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": FG,
                     "axes.labelcolor": FG, "xtick.color": FG, "ytick.color": FG, "axes.edgecolor": "#30363d", "font.size": 12})
sy, sz = np.meshgrid(np.linspace(0.12, 3.88, 20), np.linspace(0.1, 2.72, 14)); seeds = np.c_[sy.ravel(), sz.ravel()]
rng = np.random.RandomState(1)
def newpts(m): return np.c_[rng.uniform(0.05, 3.95, m), rng.uniform(0.05, 2.75, m)]
dots = newpts(450); age = rng.uniform(0, 6, len(dots))
FPS = 30; tv = np.array([float(t) for t in times])
def state(t):
    a = load(t, "U"); return grid(load(t, "T")[:, 3] - 273.15), grid(a[:, 4]), grid(a[:, 5])
S = [state(t) for t in times]
nframes = int(round((tv[-1] - tv[0]) * FPS)) + 1
for n in range(nframes):
    now = tv[0] + n / FPS
    i = min(max(np.searchsorted(tv, now, "right") - 1, 0), len(tv) - 2); f = min((now - tv[i]) / (tv[i + 1] - tv[i]), 1.0)
    Tg, uu, ww = [(1 - f) * S[i][j] + f * S[i + 1][j] for j in range(3)]
    sp = np.hypot(uu, ww); U, V = np.nan_to_num(uu), np.nan_to_num(ww)
    if n:                                                  # dot positions, age in seconds
        dots = dots + np.c_[sample(U, dots), sample(V, dots)] / FPS; age += 1.0 / FPS
    dead = (age > 6) | (dots[:, 0] < 0) | (dots[:, 0] > 4) | (dots[:, 1] < 0) | (dots[:, 1] > 2.8) | (sample(np.hypot(U, V), dots) < 0.01)
    dots[dead] = newpts(dead.sum()); age[dead] = 0

    fig = plt.figure(figsize=(16, 9), dpi=120)
    axL = fig.add_axes([0.035, 0.17, 0.44, 0.67]); axR = fig.add_axes([0.525, 0.17, 0.44, 0.67])
    for ax, F, cmap, lo, hi, lab, ttl in ((axL, sp, "magma", 0, 0.45, "air speed [m/s]", "Air movement"),
                                          (axR, Tg, "coolwarm", 16, 26, "air temperature [°C]", "Temperature")):
        im = ax.imshow(np.ma.masked_invalid(F), origin="lower", extent=[0, 4, 0, 2.8], cmap=cmap, vmin=lo, vmax=hi, interpolation="bilinear", aspect="equal")
        ax.set_title(ttl, loc="left", fontsize=15); ax.set_xlabel("y [m]"); ax.set_ylabel("z [m]")
        cax = fig.add_axes([ax.get_position().x0, 0.085, 0.44, 0.022]); cb = fig.colorbar(im, cax=cax, orientation="horizontal"); cb.set_label(lab)
        ax.plot([3.985, 3.985], [0.9, 2.4], color="#58a6ff", lw=5); ax.plot([1.95, 2.05], [2.785, 2.785], color="#3fb950", lw=6)
        ax.set_xlim(0, 4); ax.set_ylim(0, 2.8)
    L = streamlines(U, V, seeds); s0 = np.clip(sample(np.hypot(U, V), seeds) / 0.3, 0, 1)
    cols = np.ones((len(seeds), 4)); cols[:, 3] = 0.12 + 0.65 * s0
    axL.add_collection(LineCollection(L, colors=cols, linewidths=0.7 + 1.4 * s0))
    fade = np.clip(np.minimum(age, 6 - age) / 1.2, 0, 1)
    dc = np.zeros((len(dots), 4)); dc[:] = (0.55, 0.95, 1.0, 0); dc[:, 3] = 0.9 * fade
    axL.scatter(dots[:, 0], dots[:, 1], s=7, c=dc, lw=0)
    axR.text(3.9, 1.65, "window", color="#58a6ff", ha="right", fontsize=11); axR.text(2.0, 2.62, "supply", color="#3fb950", ha="center", fontsize=11)
    fig.text(0.035, 0.945, "Airflow in an office: two seated occupants, ceiling supply and a cold window", fontsize=19)
    fig.text(0.035, 0.905, "OpenFOAM transient simulation · section x = 1.7 m", fontsize=12, color="#8b949e")
    fig.text(0.965, 0.945, f"t = {now:6.1f} s", fontsize=17, ha="right", family="monospace")
    fig.text(0.965, 0.905, "real time", fontsize=12, ha="right", color="#8b949e")
    fig.text(0.965, 0.012, "Convection only (no radiation), coarse mesh, not validated. Streamlines and dots show in-plane velocity.", fontsize=10, ha="right", color="#8b949e")
    fig.savefig(f"{OUT}/f_{n:04d}.png"); plt.close(fig)
print(nframes, "frames written")
