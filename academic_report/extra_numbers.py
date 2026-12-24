#!/usr/bin/env python3
"""Additional statistics quoted in the report, computed from the sampled planes and lines that already exist (no OpenFOAM involved).
Same triangulation, masking and area weighting as office_3d_analysis/scripts/analyse_report.py.
Run from academic_report/ :  python3 -I extra_numbers.py"""
import json
import os

import numpy as np
from matplotlib.tri import Triangulation

PP = "../office_3d_analysis/postProcessing"
tdirs = sorted([d for d in os.listdir(f"{PP}/lines") if 120 <= float(d) <= 135], key=float)
res = {"n_frames": len(tdirs), "t_first": float(tdirs[0]), "t_last": float(tdirs[-1])}


def tri_for(xy):
    t = Triangulation(xy[:, 0], xy[:, 1]); T = t.triangles
    e = np.max(np.hypot(xy[T, 0] - xy[T[:, [1, 2, 0]], 0], xy[T, 1] - xy[T[:, [1, 2, 0]], 1]), axis=1); t.set_mask(e > 0.16); return t


def tri_geom(tri, xy):
    Tt = tri.triangles; msk = tri.mask if tri.mask is not None else np.zeros(len(Tt), bool); P = xy[Tt]
    area = 0.5 * np.abs((P[:, 1, 0] - P[:, 0, 0]) * (P[:, 2, 1] - P[:, 0, 1]) - (P[:, 2, 0] - P[:, 0, 0]) * (P[:, 1, 1] - P[:, 0, 1]))
    return Tt[~msk], area[~msk], P.mean(1)[~msk]


def wq(x, w, q):
    o = np.argsort(x); c = np.cumsum(w[o]) / w.sum(); return float(np.interp(q, c, x[o]))


for lev in ("z11", "z01"):
    U = np.array([np.loadtxt(f"{PP}/planes/{d}/U_plane_{lev}.raw", comments="#") for d in tdirs]); xyz = U[0, :, :2]
    Um = np.linalg.norm(U[:, :, 3:6], axis=2).mean(0)
    tri = tri_for(xyz); Tt, w, cen = tri_geom(tri, xyz)
    occ = (cen[:, 0] >= 0.5) & (cen[:, 0] <= 5.5) & (cen[:, 1] >= 0.5) & (cen[:, 1] <= 3.5)
    s = Um[Tt[occ]].mean(1); ww = w[occ]
    r = dict(area_m2=float(ww.sum()), speed_mean=float((s * ww).sum() / ww.sum()), speed_p50=wq(s, ww, 0.5), speed_p95=wq(s, ww, 0.95), speed_max=float(s.max()),
             frac_gt_0p15=float(ww[s > 0.15].sum() / ww.sum()), frac_gt_0p20=float(ww[s > 0.20].sum() / ww.sum()), frac_lt_0p10=float(ww[s < 0.10].sum() / ww.sum()))
    # window-side band (y 3.0-3.5 m) and front band (y 0.5-1.5 m) of the occupied rectangle
    Tp = np.array([np.loadtxt(f"{PP}/planes/{dd}/T_plane_{lev}.raw", comments="#") for dd in tdirs]); Tm = Tp[:, :, 3].mean(0) - 273.15
    for lab, y0, y1 in (("band_y3p0_3p5", 3.0, 3.5), ("band_y0p5_1p5", 0.5, 1.5)):
        m = occ & (cen[:, 1] >= y0) & (cen[:, 1] <= y1); sm = Um[Tt[m]].mean(1); tm = Tm[Tt[m]].mean(1)
        r[lab] = dict(speed_mean=float((sm * w[m]).sum() / w[m].sum()), T_mean=float((tm * w[m]).sum() / w[m].sum()))
    res[lev] = r
    if lev == "z11":
        # jet arrival point, nearest sample point
        d = np.hypot(xyz[:, 0] - 3.15, xyz[:, 1] - 3.20); i = int(np.argmin(d))
        res["jet_arrival_z11"] = dict(x=float(xyz[i, 0]), y=float(xyz[i, 1]), speed=float(Um[i]), T=float(Tm[i]))

# built-in OpenFOAM draught rating against the ISO 7730 equation without turbulence term, point by point (all 76 frames, points with speed > 0.1 m/s)
bi = {}
for lev in ("z11", "z01"):
    ratios = []
    for d in tdirs:
        Uf = np.loadtxt(f"{PP}/planes/{d}/U_plane_{lev}.raw", comments="#"); Tf = np.loadtxt(f"{PP}/planes/{d}/T_plane_{lev}.raw", comments="#"); Df = np.loadtxt(f"{PP}/planes/{d}/DR_plane_{lev}.raw", comments="#")
        v = np.linalg.norm(Uf[:, 3:6], axis=1); vc = np.clip(v, 0.05, 0.5)
        ref = (307.15 - Tf[:, 3]) * np.maximum(vc - 0.05, 0.0) ** 0.62 * 3.14       # (34 - T)(v - 0.05)^0.62 * 3.14, i.e. turbulence intensity zero
        m = v > 0.10; ratios.append(Df[m, 3] / ref[m])
    r_ = np.concatenate(ratios)
    bi[lev] = dict(n_points=int(r_.size), median_ratio=float(np.median(r_)), share_within_5pct=float(np.mean(np.abs(r_ - 1) < 0.05)))
res["builtin_dr_without_turbulence_term"] = bi

# mean velocity vector at the four breathing points (probes 0-3) over 120-135 s
import re as _re
def _probe_rows(field):
    rows = []
    for l in open(f"{PP}/probes/0/{field}"):
        if l.startswith("#") or not l.strip(): continue
        rows.append([float(x) for x in _re.findall(r"[-+0-9.eE]+", l)])
    return np.array(rows)
_Tpr, _Upr = _probe_rows("T"), _probe_rows("U"); _tp = _Tpr[:, 0]; _w = _tp >= 120.0 - 1e-9
_Ux = _Upr[:, 1:].reshape(len(_Upr), -1, 3)
res["probe_mean_velocity"] = {f"seat{i+1}": dict(ux=float(_Ux[_w, i, 0].mean()), uy=float(_Ux[_w, i, 1].mean()), uz=float(_Ux[_w, i, 2].mean()), n_samples=int(_w.sum())) for i in range(4)}

# vertical air velocity along the line 0.1 m from the glass (win_vert), within the height of the glass
V = np.array([np.loadtxt(f"{PP}/lines/{d}/win_vert_T_U.xy") for d in tdirs]); zz = V[0, :, 0] + 0.02; uz = V[:, :, 4].mean(0)
g = (zz >= 0.9) & (zz <= 2.4)
res["window_line"] = dict(down_min_in_glass=float((-uz[g]).min()), down_max_in_glass=float((-uz[g]).max()), down_mean_in_glass=float((-uz[g]).mean()), z_of_max=float(zz[np.argmax(-uz)]), max_down=float((-uz).max()))

# vertical lines beside the occupants: temperature near the floor and near the ceiling
vl = {}
for i in (1, 2, 3, 4):
    L = np.array([np.loadtxt(f"{PP}/lines/{d}/vert{i}_T_U.xy") for d in tdirs]); z = L[0, :, 0] + 0.05; Tm = L[:, :, 1].mean(0) - 273.15
    vl[f"seat{i}"] = dict(T_floor=float(Tm[0]), z_floor=float(z[0]), T_top=float(Tm[-1]), z_top=float(z[-1]))
res["vertical_lines"] = vl
json.dump(res, open("extra_numbers.json", "w"), indent=1)
print(json.dumps(res, indent=1))

# ---------------------------------------------------------------------------------------------- solver statistics from the existing log files
import re
OFF = ".."


def last_residuals(path, from_it=None):
    txt = open(path, errors="replace").read(); out = {}; blocks = txt.split("\nTime = ")[1:]
    last = blocks[-1]
    for m in re.finditer(r"Solving for (\w+), Initial residual = ([0-9.eE+-]+)", last): out[m.group(1)] = float(m.group(2))
    return int(last.split()[0]), out


def step_stats(path):
    txt = open(path, errors="replace").read(); blocks = txt.split("\nTime = ")[1:]
    dts, cos, ex = [], [], []
    for b in blocks:
        m = re.search(r"deltaT = ([0-9.eE+-]+)", b); dts.append(float(m.group(1))) if m else None
        m = re.search(r"Courant Number mean: ([0-9.eE+-]+) max: ([0-9.eE+-]+)", b); cos.append(float(m.group(2))) if m else None
        m = re.search(r"ExecutionTime = ([0-9.]+) s", b); ex.append(float(m.group(1))) if m else None
    return dict(steps=len(blocks), dt_min=min(dts), dt_max=max(dts), dt_mean=sum(dts) / len(dts), courant_max=max(cos), wall_s=ex[-1])


# the steady coarse run kept its residual histories in foamLog files
cs = {}
for f, nm in (("Ux_0", "Ux"), ("Uy_0", "Uy"), ("Uz_0", "Uz"), ("h_0", "h"), ("p_rgh_0", "p_rgh"), ("k_0", "k"), ("omega_0", "omega")):
    d = np.loadtxt(f"{OFF}/office_3d/logs/{f}"); cs[nm] = float(d[-1, 1])
res["residuals_steady_coarse_it3000"] = cs
res["residuals_steady_fine_it1500"] = last_residuals(f"{OFF}/office_3d_fine/log.run")[1]
res["transient_stage1"] = step_stats(f"{OFF}/office_3d_transient/log.run")
res["transient_stage2"] = step_stats(f"{OFF}/office_3d_transient/log.video")

# wall-clock times and benchmark run statistics (existing logs only)
def wall_and_iters(path):
    txt = open(path, errors="replace").read(); blocks = txt.split("\nTime = ")[1:]
    ex = [float(m.group(1)) for m in re.finditer(r"ExecutionTime = ([0-9.]+) s", txt)]
    return dict(iterations=int(blocks[-1].split()[0]), wall_s=ex[-1], residuals=last_residuals(path)[1])


res["wall_steady_coarse_s"] = float(np.loadtxt(f"{OFF}/office_3d/logs/executionTime_0")[-1, 1])
res["wall_steady_fine_s"] = wall_and_iters(f"{OFF}/office_3d_fine/log.run")["wall_s"]
res["nielsen_runs"] = {m: wall_and_iters(f"{OFF}/nielsen_spec_study/{m}/log.simpleFoam") for m in ("coarse", "medium", "fine")}
json.dump(res, open("extra_numbers.json", "w"), indent=1)
print(json.dumps({k: res[k] for k in ("wall_steady_coarse_s", "wall_steady_fine_s", "nielsen_runs")}, indent=1))
