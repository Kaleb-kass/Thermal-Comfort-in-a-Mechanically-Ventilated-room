#!/usr/bin/env python3
"""Section A results from the transient run (coarse mesh): tables to results.json, figures to ../images/analysis/.
Time window for averages: 120-135 s (76 frames, 0.2 s apart). Run from office_3d_analysis/."""
import glob, json, os, re
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.tri import Triangulation
from matplotlib.patches import Circle, Rectangle

PP = "postProcessing"; OUT = "../images/analysis_report"; os.makedirs(OUT, exist_ok=True)
SEATS = {1: (1.7, 1.0), 2: (4.2, 1.0), 3: (1.7, 2.6), 4: (4.2, 2.6)}
res = {}
BG, FG, MUT, GRID = "#ffffff", "#1f2328", "#57606a", "#d0d7de"
SEATC = {1: "#0072B2", 2: "#D55E00", 3: "#009E73", 4: "#CC79A7"}          # Okabe-Ito subset, readable on dark
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": FG, "axes.labelcolor": FG,
                     "xtick.color": FG, "ytick.color": FG, "axes.edgecolor": GRID, "font.size": 11, "grid.color": GRID, "axes.grid": True,
                     "grid.linewidth": 0.6})
tdirs = sorted([d for d in os.listdir(f"{PP}/lines") if 120 <= float(d) <= 135], key=float)
tt = np.array([float(d) for d in tdirs])

# ---------------------------------------------------------------- 1 zone averages
def zone(name):
    f = glob.glob(f"{PP}/zone_{name}/*/volFieldValue.dat")[0]; g = glob.glob(f"{PP}/speed_{name}/*/volFieldValue.dat")[0]
    a = np.loadtxt(f, comments="#"); b = np.loadtxt(g, comments="#")
    return dict(t=a[:, 0], PMV=a[:, 1], PPD=a[:, 2], DR=a[:, 3], Top=a[:, 4] - 273.15, T=a[:, 5] - 273.15, U=b[:, 1])
zones = {}
for z in ["occupied", "seat1", "seat2", "seat3", "seat4"]:
    d = zone(z); m = (d["t"] >= 120) & (d["t"] <= 135.001)
    zones[z] = {k: (float(np.mean(v[m])), float(np.std(v[m]))) for k, v in d.items() if k != "t"}
res["zones"] = zones
print("ZONE AVERAGES (mean over 120-135 s, std over time)")
for z, d in zones.items(): print(f"  {z:9s} " + "  ".join(f"{k} {v[0]:7.3f}±{v[1]:.3f}" for k, v in d.items()))

# ---------------------------------------------------------------- 2 probe time series
def probes(field):
    rows = []
    for l in open(f"{PP}/probes/0/{field}"):
        if l.startswith("#") or not l.strip(): continue
        rows.append([float(x) for x in re.findall(r"[-+0-9.eE]+", l)])
    return np.array(rows)
Tp, Up = probes("T"), probes("U")
tp = Tp[:, 0]; Ux = Up[:, 1:].reshape(len(Up), -1, 3); spd = np.linalg.norm(Ux, axis=2); Tc = Tp[:, 1:] - 273.15
win = (tp >= 120)
names = {0: "Seat 1", 1: "Seat 2", 2: "Seat 3", 3: "Seat 4"}
ts = {}
for i in range(4):
    u = Ux[win, i, :]; mean = np.linalg.norm(u.mean(0)); fl = np.sqrt(((u - u.mean(0)) ** 2).sum(1).mean() / 3)
    ts[f"seat{i+1}_breathing"] = dict(mean_speed=float(spd[win, i].mean()), fluct_u=float(fl), rel_intensity=float(fl / max(spd[win, i].mean(), 1e-6)),
                                       T_mean=float(Tc[win, i].mean()), T_std=float(Tc[win, i].std()), T_min=float(Tc[win, i].min()), T_max=float(Tc[win, i].max()))
res["probes"] = ts
res["probes_whole_run"] = {f"seat{i+1}": dict(t_start=float(tp[0]), t_end=float(tp[-1]), speed_min=float(spd[:, i].min()), speed_max=float(spd[:, i].max()), speed_mean=float(spd[:, i].mean()),
                                              T_min=float(Tc[:, i].min()), T_max=float(Tc[:, i].max()), T_peak_to_peak=float(Tc[:, i].max() - Tc[:, i].min()), T_std=float(Tc[:, i].std()))
                           for i in range(4)}
print("BREATHING-ZONE PROBES 120-135 s:", json.dumps({k: {a: round(b, 3) for a, b in v.items()} for k, v in ts.items()}, indent=0)[:900])

fig, ax = plt.subplots(2, 1, figsize=(12, 7.2), sharex=True)
for i in range(4):
    ax[0].plot(tp, spd[:, i], color=SEATC[i + 1], lw=1.6); ax[1].plot(tp, Tc[:, i], color=SEATC[i + 1], lw=1.6)
    ax[0].text(tp[-1] + 0.8, spd[-1, i], f"Seat {i+1}", color=SEATC[i + 1], va="center", fontsize=11)
for a in ax: a.axvspan(120, 135, color="#000000", alpha=0.06); a.set_xlim(0, 150)
ax[0].set_ylabel("air speed [m/s]"); ax[1].set_ylabel("air temperature [°C]"); ax[1].set_xlabel("time [s]")
ax[0].set_title("Breathing zone, 0.25 m in front of each face (z = 1.25 m)", loc="left", fontsize=13)
ax[0].text(0.995, 0.93, "shaded: window used for the averages (120–135 s)", transform=ax[0].transAxes, ha="right", color=MUT, fontsize=10)
ax[1].text(0.005, 0.06, "t = 0 is the steady-state field; samples every 2 s to 120 s, every 0.2 s after", transform=ax[1].transAxes, color=MUT, fontsize=10)
fig.tight_layout(); fig.savefig(f"{OUT}/A2_breathing_zone_time_series.png", dpi=170); plt.close(fig)

# ---------------------------------------------------------------- 3 line data
def lines(name):
    arr = [np.loadtxt(f"{PP}/lines/{d}/{name}_T_U.xy") for d in tdirs]; return np.array(arr)
res["head_ankle"] = {}
fig, ax = plt.subplots(1, 2, figsize=(12, 6.2), sharey=True)
for i, (px, py) in SEATS.items():
    L = lines(f"vert{i}"); z = L[0, :, 0] + 0.05; Tm = L[:, :, 1].mean(0) - 273.15; sp = np.linalg.norm(L[:, :, 2:5], axis=2).mean(0)
    t_head, t_ank = np.interp(1.1, z, Tm), np.interp(0.1, z, Tm); s_head, s_ank = np.interp(1.1, z, sp), np.interp(0.1, z, sp)
    res["head_ankle"][f"seat{i}"] = dict(T_1p1=float(t_head), T_0p1=float(t_ank), dT=float(t_head - t_ank), speed_1p1=float(s_head), speed_0p1=float(s_ank))
    ax[0].plot(Tm, z, color=SEATC[i], lw=2); ax[1].plot(sp, z, color=SEATC[i], lw=2)
    ax[0].plot([], [], color=SEATC[i], lw=2, label=f"Seat {i}")
for a in ax:
    for h, s in ((1.1, "1.1 m (head, seated)"), (0.1, "0.1 m (ankle)")): a.axhline(h, color=MUT, ls=":", lw=1)
ax[0].text(ax[0].get_xlim()[0] + 0.02, 1.13, "head level 1.1 m", color=MUT, fontsize=10); ax[0].text(ax[0].get_xlim()[0] + 0.02, 0.13, "ankle level 0.1 m", color=MUT, fontsize=10)
ax[0].set_xlabel("air temperature [°C]"); ax[1].set_xlabel("air speed [m/s]"); ax[0].set_ylabel("height z [m]"); ax[0].set_ylim(0, 2.75)
ax[0].set_title("Vertical temperature, beside each occupant", loc="left"); ax[1].set_title("Vertical air speed", loc="left")
ax[0].legend(frameon=False, loc="upper left", fontsize=10)
fig.suptitle("Time-averaged over 120–135 s, on a vertical line 0.45 m beside each occupant", x=0.01, y=1.0, ha="left", color=MUT, fontsize=10)
fig.tight_layout(rect=(0, 0, 1, 0.96)); fig.savefig(f"{OUT}/A3_vertical_profiles.png", dpi=170); plt.close(fig)
print("HEAD-ANKLE (1.1 m minus 0.1 m):", {k: round(v["dT"], 2) for k, v in res["head_ankle"].items()})
print("  speeds 1.1/0.1 m:", {k: (round(v["speed_1p1"], 3), round(v["speed_0p1"], 3)) for k, v in res["head_ankle"].items()})

# ---------------------------------------------------------------- 4 plume check
fig, ax = plt.subplots(1, 2, figsize=(12, 5.2)); res["plume"] = {}
for i, (px, py) in SEATS.items():
    P = lines(f"plume{i}"); S = lines(f"vert{i}")
    z = P[0, :, 0] + 1.5; zs = S[0, :, 0] + 0.05
    w = P[:, :, 4].mean(0); dT = P[:, :, 1].mean(0) - np.interp(z, zs, S[:, :, 1].mean(0))
    z0 = 0.9; h = z - z0; m = (z >= 1.6) & (z <= 2.3) & (w > 0) & (dT > 0)
    sw = np.polyfit(np.log(h[m]), np.log(w[m]), 1)[0] if m.sum() > 5 else np.nan
    sT = np.polyfit(np.log(h[m]), np.log(dT[m]), 1)[0] if m.sum() > 5 else np.nan
    res["plume"][f"seat{i}"] = dict(slope_velocity=float(sw), slope_temp_excess=float(sT), w_at_1p6=float(np.interp(1.6, z, w)), dT_at_1p6=float(np.interp(1.6, z, dT)))
    ax[0].plot(w, z, color=SEATC[i], lw=2, label=f"Seat {i}"); ax[1].plot(dT, z, color=SEATC[i], lw=2)
for a, t, lab in ((ax[0], "Rise speed on the plume axis", "vertical speed [m/s]"), (ax[1], "Temperature excess on the plume axis", "T(plume) − T(beside occupant) [K]")):
    a.set_title(t, loc="left"); a.set_xlabel(lab); a.set_ylabel("height z [m]"); a.axhline(1.43, color=MUT, ls=":", lw=1)
ax[0].text(ax[0].get_xlim()[1], 1.45, "top of head", color=MUT, ha="right", fontsize=10); ax[0].legend(frameon=False, loc="lower right")
fig.tight_layout(); fig.savefig(f"{OUT}/A6_plume_axis.png", dpi=170); plt.close(fig)
print("PLUME slopes (theory: velocity -1/3 = -0.33, excess -5/3 = -1.67):", {k: (round(v["slope_velocity"], 2), round(v["slope_temp_excess"], 2)) for k, v in res["plume"].items()})
print("  plume axis speed at 1.6 m:", {k: round(v["w_at_1p6"], 3) for k, v in res["plume"].items()}, " excess K:", {k: round(v["dT_at_1p6"], 2) for k, v in res["plume"].items()})

# ---------------------------------------------------------------- 5 window downdraught
V = lines("win_vert"); z = V[0, :, 0] + 0.02; uz = V[:, :, 4].mean(0); Tw = V[:, :, 1].mean(0) - 273.15
res["window"] = dict(max_down_speed_vertical_line=float(-uz.min()), height_of_max=float(z[uz.argmin()]), T_at_line_min=float(Tw.min()), T_at_line_max=float(Tw.max()))
fig, ax = plt.subplots(1, 2, figsize=(12, 5.2))
ax[0].plot(uz, z, color="#0072B2", lw=2); ax[0].axvline(0, color=GRID); ax[0].set_xlabel("vertical air velocity [m/s]  (negative = downwards)"); ax[0].set_ylabel("height z [m]")
ax[0].set_title("Along the glass, 0.1 m from the window (y = 3.9 m)", loc="left", fontsize=12)
ax[0].axhspan(0.9, 2.4, color="#0072B2", alpha=0.10); ax[0].text(ax[0].get_xlim()[0] + 0.005, 2.3, "window glass 0.9–2.4 m", color="#0072B2", fontsize=10)
cols = {"win_h015": ("#D55E00", "0.15 m above floor"), "win_h050": ("#009e73", "0.5 m"), "win_h090": ("#0072B2", "0.88 m")}
res["window"]["floor_jet"] = {}
for n, (c, lab) in cols.items():
    H = lines(n); d = 4.0 - (3.0 + H[0, :, 0]); spd_ = np.linalg.norm(H[:, :, 2:5], axis=2).mean(0)
    ax[1].plot(d, spd_, color=c, lw=2, label=lab); res["window"]["floor_jet"][n] = dict(peak=float(spd_.max()), at_distance=float(d[spd_.argmax()]))
ax[1].set_xlabel("distance from the window [m]"); ax[1].set_ylabel("air speed [m/s]"); ax[1].set_title("Speed away from the window, at three heights", loc="left", fontsize=12)
ax[1].legend(frameon=False); ax[1].invert_xaxis()
fig.tight_layout(); fig.savefig(f"{OUT}/A7_window_downdraught.png", dpi=170); plt.close(fig)
print("WINDOW:", json.dumps(res["window"], indent=0)[:600])

# ---------------------------------------------------------------- 6 planes
def dr_iso(v, T, Tu=40.0):
    v = np.maximum(v, 0.05); return np.clip((34.0 - T) * (v - 0.05) ** 0.62 * (0.37 * v * Tu + 3.14), 0.0, 100.0)
def plane(level, field):
    arr = []
    for d in tdirs:
        a = np.loadtxt(f"{PP}/planes/{d}/{field}_plane_{level}.raw", comments="#"); arr.append(a)
    return np.array(arr)
def tri_for(xy):
    t = Triangulation(xy[:, 0], xy[:, 1]); T = t.triangles
    e = np.max(np.hypot(xy[T, 0] - xy[T[:, [1, 2, 0]], 0], xy[T, 1] - xy[T[:, [1, 2, 0]], 1]), axis=1); t.set_mask(e > 0.16); return t
def decorate_plan(ax, torso=True):
    for px, py in SEATS.values():
        if torso: ax.add_patch(Circle((px, py), 0.17, fc="none", ec=FG, lw=1.0))
        ax.add_patch(Rectangle((px - 0.7, py + 0.35), 1.4, 0.7, fc="none", ec=MUT, lw=0.8, ls="--"))
    ax.add_patch(Rectangle((5.0, 2.8), 0.5, 0.6, fc="none", ec="#009E73", lw=1.2)); ax.plot([1.5, 4.5], [2.0, 2.0], color="#009E73", lw=3)
    ax.plot([1.5, 4.5], [3.985, 3.985], color="#0072B2", lw=4); ax.add_patch(Rectangle((5.5, 0.3), 0.5, 2.0, fc="#d0d7de", ec=GRID))
    ax.set_xlim(0, 6); ax.set_ylim(0, 4); ax.set_aspect("equal"); ax.set_xlabel("x [m]"); ax.grid(False)
def panel(fig, ax, tri, vals, cmap, lo, hi, title, label, torso=True):
    c = ax.tripcolor(tri, vals, cmap=cmap, vmin=lo, vmax=hi, shading="gouraud"); decorate_plan(ax, torso); ax.set_title(title, loc="left", fontsize=12)
    cb = fig.colorbar(c, ax=ax, orientation="horizontal", pad=0.14, fraction=0.05); cb.set_label(label); return c
res["planes"] = {}; res["seats"] = {}
BOX = {1: (1.1, 2.3, 0.5, 2.0), 2: (3.6, 4.8, 0.5, 2.0), 3: (1.1, 2.3, 2.1, 3.6), 4: (3.6, 4.8, 2.1, 3.6)}      # seat footprints (as in topoSetDict)
def tri_geom(tri, xy):
    Tt = tri.triangles; msk = tri.mask if tri.mask is not None else np.zeros(len(Tt), bool); P = xy[Tt]
    area = 0.5 * np.abs((P[:, 1, 0] - P[:, 0, 0]) * (P[:, 2, 1] - P[:, 0, 1]) - (P[:, 2, 0] - P[:, 0, 0]) * (P[:, 1, 1] - P[:, 0, 1]))
    return Tt[~msk], area[~msk], P.mean(1)[~msk]
for lev, hgt in (("z11", 1.1), ("z01", 0.1)):
    xyz = np.loadtxt(f"{PP}/planes/{tdirs[0]}/T_plane_{lev}.raw", comments="#")[:, :2]; tri = tri_for(xyz); Tt, w, cen = tri_geom(tri, xyz)
    Uall = np.linalg.norm(plane(lev, "U")[:, :, 3:6], axis=2); Tall = plane(lev, "T")[:, :, 3]; Topall = plane(lev, "Top")[:, :, 3]
    Tm = Tall.mean(0) - 273.15; Um = Uall.mean(0)                                   # time-mean air temperature and time-mean speed
    PMV = plane(lev, "PMV")[:, :, 3].mean(0); PPD = plane(lev, "PPD")[:, :, 3].mean(0)
    DRof = plane(lev, "DR")[:, :, 3].mean(0)                                        # OpenFOAM built-in draught rate (time mean)
    DR = dr_iso(Um, Tm)                                                             # ISO 7730 draught equation on the time-mean speed, Tu = 40 %
    Trad = float((2 * Topall - Tall).mean() - 273.15)
    occ = (cen[:, 0] >= 0.5) & (cen[:, 0] <= 5.5) & (cen[:, 1] >= 0.5) & (cen[:, 1] <= 3.5)     # occupied rectangle (>= 0.5 m from the walls)
    def block(sel):
        ww = w[sel]; tt = Tt[sel]
        aw = lambda v: float((v[tt].mean(1) * ww).sum() / ww.sum()); fr = lambda v, f: float(ww[f(v[tt].mean(1))].sum() / ww.sum())
        k = int(np.argmax(np.where(np.isin(np.arange(len(xyz)), np.unique(tt)), DR, -1))); kp = int(np.argmin(np.where(np.isin(np.arange(len(xyz)), np.unique(tt)), PMV, 9)))
        return dict(area_m2=float(ww.sum()), T_mean=aw(Tm), speed_mean=aw(Um), PMV_mean=aw(PMV), PPD_mean=aw(PPD), DR_iso_mean=aw(DR), DR_of_mean=aw(DRof),
                    DR_iso_max=float(DR[np.unique(tt)].max()), DR_iso_max_xy=[float(xyz[k, 0]), float(xyz[k, 1])], DR_of_max=float(DRof[np.unique(tt)].max()),
                    frac_area_DR_iso_gt10=fr(DR, lambda v: v > 10), frac_area_DR_iso_gt20=fr(DR, lambda v: v > 20),
                    frac_area_PMV_cat_A=fr(PMV, lambda v: np.abs(v) <= 0.2), frac_area_PMV_cat_B=fr(PMV, lambda v: np.abs(v) <= 0.5), frac_area_PMV_cat_C=fr(PMV, lambda v: np.abs(v) <= 0.7),
                    frac_area_PPD_gt10=fr(PPD, lambda v: v > 10), frac_area_T_lt_20=fr(Tm, lambda v: v < 20.0), frac_area_T_gt_26=fr(Tm, lambda v: v > 26.0),
                    PMV_min=float(PMV[np.unique(tt)].min()), PMV_min_xy=[float(xyz[kp, 0]), float(xyz[kp, 1])], PPD_max=float(PPD[np.unique(tt)].max()))
    res["planes"][lev] = dict(occupied=block(occ), whole=block(np.ones(len(w), bool)), Trad_C=Trad)
    aw = lambda v: float((v[Tt].mean(1) * w).sum() / w.sum())
    res["seats"][lev] = {}
    for sid, (x0, x1, y0, y1) in BOX.items():
        m = (cen[:, 0] >= x0) & (cen[:, 0] <= x1) & (cen[:, 1] >= y0) & (cen[:, 1] <= y1); ww = w[m]; vm = (xyz[:, 0] >= x0) & (xyz[:, 0] <= x1) & (xyz[:, 1] >= y0) & (xyz[:, 1] <= y1)
        f = lambda v: float((v[Tt[m]].mean(1) * ww).sum() / ww.sum())
        res["seats"][lev][f"seat{sid}"] = dict(DR_iso=f(DR), DR_iso_max=float(DR[vm].max()), DR_of=f(DRof), T=f(Tm), speed=f(Um), PMV=f(PMV), PPD=f(PPD), frac_area_DR_iso_gt10=float(ww[DR[Tt[m]].mean(1) > 10].sum() / ww.sum()))
    if lev == "z11":
        fig, ax = plt.subplots(2, 2, figsize=(12.4, 9.0)); ax = ax.ravel()
        panel(fig, ax[0], tri, Tm, "coolwarm", 18, 24, f"Air temperature at z = {hgt} m", "[°C]")
        panel(fig, ax[1], tri, PMV, "RdBu_r", -1, 1, "Predicted mean vote (PMV)", "cold  ←  PMV  →  warm"); panel(fig, ax[2], tri, PPD, "YlOrRd", 5, 25, "Predicted % dissatisfied (PPD)", "[%]")
        panel(fig, ax[3], tri, DR, "YlOrRd", 0, 30, "Draught rate at neck level (z = 1.1 m)", "[%]  ISO 7730 equation, Tu = 40 %.  Limits: A < 10, B < 20")
        for a_ in (ax[0], ax[2]): a_.set_ylabel("y [m]  (window at top)")
        fig.suptitle("Time-averaged over 120–135 s at seated head height (z = 1.1 m). Hot strips are the heated monitors.\nHigh draught rates beside bodies and monitors are their own convective plumes.", x=0.01, y=0.995, ha="left", va="top", color=MUT, fontsize=10)
        fig.tight_layout(rect=(0, 0, 1, 0.95)); fig.savefig(f"{OUT}/A1_comfort_maps_time_averaged.png", dpi=170); plt.close(fig)
    else:
        fig, ax = plt.subplots(1, 3, figsize=(17, 4.7))
        panel(fig, ax[0], tri, DR, "YlOrRd", 0, 20, "Draught rate at ankle level (z = 0.1 m)", "[%]  ISO 7730 equation, Tu = 40 %.  Limits: A < 10, B < 20", torso=False)
        panel(fig, ax[1], tri, Um, "magma", 0, 0.3, "Air speed at ankle level", "[m/s]", torso=False); panel(fig, ax[2], tri, Tm, "coolwarm", 17, 22, "Air temperature at ankle level", "[°C]", torso=False)
        ax[0].set_ylabel("y [m]  (window at top)"); fig.suptitle("Time-averaged over 120–135 s, ankle level (z = 0.1 m). The small round spots are the shins", x=0.01, y=0.98, ha="left", color=MUT, fontsize=10)
        fig.savefig(f"{OUT}/A4_ankle_level_draught.png", dpi=170, bbox_inches="tight"); plt.close(fig)
print("PLANES:", json.dumps(res["planes"], indent=0)[:900])

# fluctuation maps (resolved unsteadiness only)
fig, ax = plt.subplots(1, 2, figsize=(14, 5.4)); res["fluct"] = {}
for k, (lev, ttl) in enumerate((("z11", "Plan view, z = 1.1 m"), ("x17", "Section x = 1.7 m (through two occupants)"))):
    A = plane(lev, "U")[:, :, 3:6]; xyz = np.loadtxt(f"{PP}/planes/{tdirs[0]}/T_plane_{lev}.raw", comments="#")
    uprime = np.sqrt(A.var(axis=0).sum(axis=1) / 3)
    xy = xyz[:, :2] if lev == "z11" else xyz[:, 1:3]; tri = tri_for(xy)
    c = ax[k].tripcolor(tri, uprime, cmap="magma", vmin=0, vmax=0.06, shading="gouraud"); ax[k].set_title(ttl, loc="left", fontsize=12); ax[k].set_aspect("equal"); ax[k].grid(False)
    ax[k].set_xlabel("x [m]" if lev == "z11" else "y [m]  (window at right)"); ax[k].set_ylabel("y [m]" if lev == "z11" else "z [m]")
    fig.colorbar(c, ax=ax[k], orientation="horizontal", pad=0.14, fraction=0.05).set_label("velocity fluctuation u' [m/s]")
    res["fluct"][lev] = dict(mean=float(uprime.mean()), p95=float(np.percentile(uprime, 95)), max=float(uprime.max()))
fig.suptitle("Resolved velocity fluctuation over 120–135 s (modelled turbulence not included)", x=0.01, ha="left", color=MUT, fontsize=10)
fig.savefig(f"{OUT}/A8_velocity_fluctuation.png", dpi=170, bbox_inches="tight"); plt.close(fig)
print("FLUCT:", json.dumps(res["fluct"]))

# ---------------------------------------------------------------- per-seat figure
fig, ax = plt.subplots(1, 3, figsize=(13, 4.4))
for a, key, lab, lim in ((ax[0], "PMV", "PMV", (-0.5, 0.5)), (ax[1], "PPD", "PPD [%]", (10, 10)), (ax[2], "DR", "draught rate [%]  (ISO 7730 equation, Tu = 40 %)", (10, 20))):
    if key == "DR":
        for j, sname in enumerate(["seat1", "seat2", "seat3", "seat4"]):
            h = res["head_ankle"][sname]; h["DR_1p1"] = float(dr_iso(h["speed_1p1"], h["T_1p1"])); h["DR_0p1"] = float(dr_iso(h["speed_0p1"], h["T_0p1"]))
            a.plot(j + 0.9, h["DR_1p1"], "o", color=SEATC[j + 1], ms=9)
            a.plot(j + 1.1, h["DR_0p1"], "s", mfc="none", mec=SEATC[j + 1], mew=2, ms=9)
        from matplotlib.lines import Line2D
        a.legend(handles=[Line2D([], [], marker="o", ls="", color=MUT, ms=8, label="neck level (z = 1.1 m)"), Line2D([], [], marker="s", ls="", mfc="none", mec=MUT, mew=2, ms=8, label="ankle level (z = 0.1 m)")], frameon=False, fontsize=9, loc="upper center", ncol=2)
    else:
      for j, s in enumerate(["seat1", "seat2", "seat3", "seat4"]):
        m, sd = zones[s][key]; a.errorbar(j + 1, m, yerr=sd, fmt="o", color=SEATC[j + 1], ms=9, capsize=4, lw=2)
      m, _ = zones["occupied"][key]; a.axhline(m, color=MUT, ls="--", lw=1)
    for l in set(lim):
        if key != "PMV" or True: a.axhline(l, color="#C62828", ls=":", lw=1)
    if key == "PMV": a.axhline(-lim[0], color="#C62828", ls=":", lw=1)
    a.set_xticks([1, 2, 3, 4]); a.set_xticklabels([f"Seat {i}" for i in range(1, 5)]); a.set_title(lab, loc="left", pad=10); a.set_xlim(0.5, 4.5)
    a.set_ylim({"PMV": (-0.7, 0.7), "PPD": (0, 12), "DR": (-1, 25)}[key])
fig.suptitle("Comfort around each seat, mean over 120–135 s. Dashed grey: whole occupied zone. Dotted red: ISO 7730 limits\n(PMV, PPD: Category B; draught: Categories A and B). Draught is evaluated on the line 0.45 m beside each occupant.", x=0.01, y=0.995, va="top", ha="left", color=MUT, fontsize=10)
fig.tight_layout(rect=(0, 0, 1, 0.89)); fig.savefig(f"{OUT}/A5_comfort_by_seat.png", dpi=170); plt.close(fig)
json.dump(res, open("results_report.json", "w"), indent=1)
print("DONE, figures in", OUT)
