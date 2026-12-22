"""Grid convergence (Celik et al. 2008 procedure, r = 2) and comparison with Nielsen's 1990 laser-Doppler data.
Run from nielsen_spec_study/ :  python3 -I scripts/gci_compare.py"""
import csv, glob, json, os, numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
H, U0 = 3.0, 0.455
REF = "../nielsen_benchmark/compare/nielsen_measurements_aau.csv"

def final_time(m):
    ts = [d for d in os.listdir(f"{m}/postProcessing/profiles") if d.replace('.', '').isdigit()]; return max(ts, key=float)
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
    assert len(tabs) == 2
    return {"vert1": np.array(tabs[0])[:, 0:3], "vert2": np.array(tabs[0])[:, 3:6], "horiz1": np.array(tabs[1])[:, 0:3], "horiz2": np.array(tabs[1])[:, 3:6]}
REFD = {k: v for k, v in read_ref().items() if k.startswith("vert")}   # only the two vertical lines were sampled in all three meshes
FILES = {"vert1": ("profiles", "x_H_k_U.xy"), "vert2": ("profiles", "x_2H_k_U.xy"), "horiz1": ("profilesHoriz", "y_top_k_U.xy"), "horiz2": ("profilesHoriz", "y_bottom_k_U.xy")}
def model(m, key, root="."):
    t = final_time(f"{root}/{m}"); fo, fn = FILES[key]; d = np.loadtxt(f"{root}/{m}/postProcessing/{fo}/{t}/{fn}")
    s = d[:, 0]; pos = (H - s) / H if key.startswith("vert") else s / H; o = np.argsort(pos)
    return pos[o], d[o, 2] / U0, np.sqrt(d[o, 1]) / 1.1 / U0
def at_stations(m, key, root="."):
    pos, u, r = model(m, key, root); x = REFD[key][:, 0]; ok = (x >= pos.min()) & (x <= pos.max())
    return x[ok], np.interp(x[ok], pos, u), np.interp(x[ok], pos, r), ok
res = {"meshes": {}, "gci": {}, "inputs_effect": {}}
cells = {"coarse": 4400, "medium": 17600, "fine": 70400}
for m in ("coarse", "medium", "fine"):
    res["meshes"][m] = {"cells": cells[m], "time": final_time(m)}
    for key in REFD:
        x, u, r, ok = at_stations(m, key); ref = REFD[key][ok]
        e = u - ref[:, 1]; res["meshes"][m][key] = dict(rmse_U=float(np.sqrt((e ** 2).mean())), bias_U=float(e.mean()), corr=float(np.corrcoef(u, ref[:, 1])[0, 1]))
# ---- Celik et al. (2008): global (L2-norm) version over the stations of each line, r = 2 ----
r21 = 2.0
for key in REFD:
    f = {m: at_stations(m, key)[1] for m in cells}; n = min(len(v) for v in f.values())
    f1, f2, f3 = f["fine"][:n], f["medium"][:n], f["coarse"][:n]
    d32 = np.sqrt(np.mean((f3 - f2) ** 2)); d21 = np.sqrt(np.mean((f2 - f1) ** 2)); nf = np.sqrt(np.mean(f1 ** 2))
    p = np.log(d32 / d21) / np.log(r21) if d21 > 0 and d32 > 0 else float("nan")
    gci = 1.25 * (d21 / nf) / (r21 ** p - 1) if np.isfinite(p) and p > 0 else float("nan")
    # station-wise: fraction of stations with monotone convergence
    s32, s21 = f3 - f2, f2 - f1; mono = float(np.mean(s32 * s21 > 0))
    res["gci"][key] = dict(L2_diff_coarse_medium=float(d32), L2_diff_medium_fine=float(d21), apparent_order_p=float(p), GCI_fine_rel=float(gci),
                           GCI_fine_abs_U_over_u0=float(gci * nf) if np.isfinite(gci) else float("nan"), frac_stations_monotone=mono)
# ---- effect of the input corrections (medium mesh): original 1.5e-5 / omega 3.5 vs specification 1.53e-5 / omega 14.74 ----
for key in REFD:
    xo, uo, ro = model("nielsen_benchmark", key, root="..")[0:3]; xm, um, rm, ok = at_stations("medium", key); ref = REFD[key][ok]
    pos, u0_, r0_ = model("nielsen_benchmark", key, root=".."); uo_st = np.interp(REFD[key][ok][:, 0], pos, u0_)
    res["inputs_effect"][key] = dict(rmse_original=float(np.sqrt(((uo_st - ref[:, 1]) ** 2).mean())), rmse_spec=float(np.sqrt(((um - ref[:, 1]) ** 2).mean())))
ts = sorted([d for d in os.listdir("fine/postProcessing/profiles") if d.replace('.', '').isdigit()], key=float)
t1, t0 = ts[-1], ts[-2]; st = {}
for fn in ("x_H_k_U.xy", "x_2H_k_U.xy"):
    a = np.loadtxt(f"fine/postProcessing/profiles/{t1}/{fn}"); b = np.loadtxt(f"fine/postProcessing/profiles/{t0}/{fn}")
    st[fn] = float(np.abs(a[:, 2] - b[:, 2]).max() / U0)
res["fine_stationarity"] = dict(times=[t0, t1], max_abs_change_U_over_u0=st)
json.dump(res, open("results/gci_comparison.json", "w"), indent=1)
for k, v in res["meshes"].items(): print(k, v["cells"], v["time"], {kk: {a: round(b, 3) for a, b in vv.items()} for kk, vv in v.items() if isinstance(vv, dict)})
for k, v in res["gci"].items(): print("GCI", k, {a: round(b, 4) for a, b in v.items()})
print("inputs", {k: {a: round(b, 3) for a, b in v.items()} for k, v in res["inputs_effect"].items()})

# ---------- figure ----------
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.alpha": .25})
titles = {"vert1": "x = H", "vert2": "x = 2H"}
col = {"coarse": "#999999", "medium": "#56B4E9", "fine": "#0072B2"}; sty = {"coarse": ":", "medium": "--", "fine": "-"}
fig, ax = plt.subplots(2, 2, figsize=(9.5, 8.2))
for j, key in enumerate(REFD):
    vert = key.startswith("vert"); ref = REFD[key]
    for i, comp in enumerate(("U", "rms")):
        a = ax[i, j]
        for m in cells:
            pos, u, r = model(m, key); y = u if comp == "U" else r
            (a.plot(y, pos, sty[m], color=col[m], lw=2 if m == "fine" else 1.5, label=f"{m} ({cells[m]:,} cells)") if vert else a.plot(pos, y, sty[m], color=col[m], lw=2 if m == "fine" else 1.5))
        meas = ref[:, 1] if comp == "U" else ref[:, 2]
        (a.plot(meas, ref[:, 0], "o", color="#D55E00", ms=4, label="Nielsen (1990) LDA") if vert else a.plot(ref[:, 0], meas, "o", color="#D55E00", ms=4))
        lab = "Mean velocity  ū/u₀" if comp == "U" else "rms velocity  u′/u₀"
        if vert: a.set_ylabel("y/H from ceiling"); a.invert_yaxis(); a.set_xlabel(lab)
        else: a.set_xlabel("x/H"); a.set_ylabel(lab)
        if i == 0: a.set_title(titles[key], fontsize=11, fontweight="bold")
        if i == 0 and j == 0: a.legend(frameon=False, loc="lower right", fontsize=8)
# (title omitted: the report caption describes the figure)
plt.tight_layout(); plt.savefig("results/nielsen_three_meshes.png", dpi=170, bbox_inches="tight"); print("saved")
