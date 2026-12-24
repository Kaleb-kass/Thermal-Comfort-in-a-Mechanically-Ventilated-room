#!/usr/bin/env python3
"""Jet metrics of the Nielsen benchmark (measurement and three meshes), computed from the profiles that already exist.
Run from academic_report/ :  python3 -I nielsen_metrics.py     (no OpenFOAM involved)"""
import csv
import json
import os

import numpy as np

H, U0 = 3.0, 0.455
SPEC = "../nielsen_spec_study"
REF = "../nielsen_benchmark/compare/nielsen_measurements_aau.csv"


def read_ref():
    rows = list(csv.reader(open(REF))); tabs, cur = [], None

    def num(r, i):
        try: return float(r[i])
        except (ValueError, IndexError): return None
    for r in rows:
        v = [num(r, i) for i in (1, 2, 3, 5, 6, 7)]
        if all(x is not None for x in v):
            if cur is None: cur = []; tabs.append(cur)
            cur.append(v)
        else: cur = None
    return {"x_H": np.array(tabs[0])[:, 0:3], "x_2H": np.array(tabs[0])[:, 3:6], "top": np.array(tabs[1])[:, 0:3], "bottom": np.array(tabs[1])[:, 3:6]}


def final_time(m):
    return max([d for d in os.listdir(f"{SPEC}/{m}/postProcessing/profiles") if d.replace(".", "").isdigit()], key=float)


def model(m, fn):
    d = np.loadtxt(f"{SPEC}/{m}/postProcessing/profiles/{final_time(m)}/{fn}")
    pos = (H - d[:, 0]) / H; o = np.argsort(pos)                           # distance below the ceiling / H
    return pos[o], d[o, 2] / U0


def jet_metrics(pos, u):
    ip = int(np.argmax(u)); peak, ypeak = float(u[ip]), float(pos[ip])
    half = None; zero = None
    for i in range(ip, len(u) - 1):
        if half is None and u[i] >= 0.5 * peak > u[i + 1]: half = float(pos[i] + (u[i] - 0.5 * peak) / (u[i] - u[i + 1]) * (pos[i + 1] - pos[i]))
        if zero is None and u[i] > 0 >= u[i + 1]: zero = float(pos[i] + u[i] / (u[i] - u[i + 1]) * (pos[i + 1] - pos[i]))
    after = pos > (zero if zero is not None else ypeak)
    imin = int(np.argmin(np.where(after, u, np.inf)))
    return dict(peak=peak, y_peak=ypeak, half_peak_depth=half, zero_crossing=zero, return_min=float(u[imin]), y_return_min=float(pos[imin]), floor_end_value=float(u[-1]))


out = {}
ref = read_ref()
for key, fn in (("x_H", "x_H_k_U.xy"), ("x_2H", "x_2H_k_U.xy")):
    r = ref[key]; o = np.argsort(r[:, 0])
    out[key] = {"measured": jet_metrics(r[o, 0], r[o, 1])}
    for m in ("coarse", "medium", "fine"):
        p, u = model(m, fn); out[key][m] = jet_metrics(p, u)
# error by region of the room height (distance below the ceiling / H): jet layer, middle, lower part; models interpolated to the measured stations
def region_errors(key, fn):
    r = ref[key]; o = np.argsort(r[:, 0]); yr, ur = r[o, 0], r[o, 1]; out_r = {}
    for m in ("coarse", "medium", "fine"):
        p, u = model(m, fn); ui = np.interp(yr, p, u); e = ui - ur
        regs = {"jet_0_0p3": yr <= 0.3, "middle_0p3_0p7": (yr > 0.3) & (yr <= 0.7), "lower_0p7_1": yr > 0.7}
        out_r[m] = {k: dict(rmse=float(np.sqrt((e[s] ** 2).mean())), mean_error=float(e[s].mean()), n=int(s.sum())) for k, s in regs.items()}
        out_r[m]["lower_model_mean"] = float(ui[yr > 0.7].mean()); out_r[m]["lower_model_max"] = float(ui[yr > 0.7].max())
    out_r["lower_measured_mean"] = float(ur[yr > 0.7].mean())
    return out_r


out["regions"] = {"x_H": region_errors("x_H", "x_H_k_U.xy"), "x_2H": region_errors("x_2H", "x_2H_k_U.xy")}

# RMSE without the stations closest to the floor (distance below the ceiling / H > 0.95): the wall treatment dominates there
def rmse_excluding_floor(key, fn, ycut=0.95):
    r = ref[key]; o = np.argsort(r[:, 0]); yr, ur = r[o, 0], r[o, 1]; res = {}
    for m in ("coarse", "medium", "fine"):
        p_, u_ = model(m, fn); e = np.interp(yr, p_, u_) - ur; c = yr <= ycut
        res[m] = dict(rmse=float(np.sqrt((e[c] ** 2).mean())), n=int(c.sum()), n_all=int(len(yr)))
    return res


out["rmse_excluding_floor"] = {"x_H": rmse_excluding_floor("x_H", "x_H_k_U.xy"), "x_2H": rmse_excluding_floor("x_2H", "x_2H_k_U.xy")}
# lines near the floor and ceiling (medium mesh, original inputs, sampled after the run)
d_top = np.loadtxt("../nielsen_benchmark/postProcessing/profilesHoriz/3682/y_top_k_U.xy"); d_bot = np.loadtxt("../nielsen_benchmark/postProcessing/profilesHoriz/3682/y_bottom_k_U.xy")


def horiz(d, r):
    x = d[:, 0] / H; u = d[:, 2] / U0; rms = np.sqrt(d[:, 1]) / 1.1 / U0
    ok = (r[:, 0] >= x.min()) & (r[:, 0] <= x.max()); ui = np.interp(r[ok, 0], x, u); ri = np.interp(r[ok, 0], x, rms)
    e = ui - r[ok, 1]
    return dict(n=int(ok.sum()), rmse_U=float(np.sqrt((e ** 2).mean())), max_abs_err_U=float(np.abs(e).max()), x_at_max_err=float(r[ok, 0][np.argmax(np.abs(e))]), corr=float(np.corrcoef(ui, r[ok, 1])[0, 1]),
                rms_model_mean=float(ri.mean()), rms_measured_mean=float(r[ok, 2].mean()), rms_ratio=float(ri.mean() / r[ok, 2].mean()), U_model_at_x249=float(np.interp(2.49, x, u)), U_meas_at_x249=float(np.interp(2.49, r[:, 0], r[:, 1])))


out["horiz_top"] = horiz(d_top, ref["top"]); out["horiz_bottom"] = horiz(d_bot, ref["bottom"])


def first_below(x, u, level, x_from):
    """First position beyond x_from where the velocity has fallen below the level (linear interpolation)."""
    for i in range(len(x) - 1):
        if x[i] >= x_from and u[i] >= level > u[i + 1]: return float(x[i] + (u[i] - level) / (u[i] - u[i + 1]) * (x[i + 1] - x[i]))
    return None


xm, um = d_top[:, 0] / H, d_top[:, 2] / U0
out["top_line_drop"] = dict(level=0.3, measured=first_below(ref["top"][:, 0], ref["top"][:, 1], 0.3, 2.0), model=first_below(xm, um, 0.3, 2.0))
xb, ub = d_bot[:, 0] / H, d_bot[:, 2] / U0
out["bottom_line"] = dict(model_mean_x0_to_1p8=float(ub[(xb >= 0.0) & (xb <= 1.8)].mean()), model_max_x0_to_1p8=float(ub[(xb >= 0.0) & (xb <= 1.8)].max()),
                          measured_mean_x0_to_1p8=float(ref["bottom"][(ref["bottom"][:, 0] <= 1.8), 1].mean()), measured_min=float(ref["bottom"][:, 1].min()), model_min=float(ub.min()),
                          x_model_min=float(xb[np.argmin(ub)]), x_measured_min=float(ref["bottom"][np.argmin(ref["bottom"][:, 1]), 0]))
json.dump(out, open("nielsen_metrics.json", "w"), indent=1)
for k, v in out.items():
    print(k)
    for kk, vv in v.items(): print("  ", kk, {a: (round(b, 3) if isinstance(b, float) else b) for a, b in vv.items()} if isinstance(vv, dict) else vv)
