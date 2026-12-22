"""Compare the converged simpleFoam solution with Nielsen's IEA Annex 20 2D laser-Doppler data.
Reference: P.V. Nielsen, Specification of a two-dimensional test case, Aalborg, Nov 1990 (data: AAU CFD benchmarks page).
Coordinates in the data: y/H measured DOWN from the ceiling, x/H along the room; velocities / u0 (0.455 m/s)."""
import csv, json, numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
H, U0, TIME = 3.0, 0.455, "3682"; C = "compare/"; P = "postProcessing/"

def read_ref():
    rows = list(csv.reader(open(C + "nielsen_measurements_aau.csv")))
    def num(r, i):
        try: return float(r[i])
        except (ValueError, IndexError): return None
    tabs, cur = [], None
    for r in rows:
        v = [num(r, i) for i in (1, 2, 3, 5, 6, 7)]
        if all(x is not None for x in v):
            if cur is None: cur = []; tabs.append(cur)
            cur.append(v)
        elif cur is not None and any(c.strip() for c in r): cur = None
        elif cur is not None and not any(c.strip() for c in r): cur = None
    assert len(tabs) == 2, len(tabs)
    out = {}
    for name, t in zip(("vert", "horiz"), tabs):
        a = np.array(t)
        out[name + "1"] = a[:, 0:3]; out[name + "2"] = a[:, 3:6]
    return out    # vert1: x=H, vert2: x=2H, horiz1: y=h/2 (ceiling jet), horiz2: y=H-h/2 (floor)

def read_model(path): 
    d = np.loadtxt(path); return d[:, 0], d[:, 1], d[:, 2]   # coord, k, Ux

ref = read_ref()
M = {"vert1": read_model(P + f"profiles/{TIME}/x_H_k_U.xy"), "vert2": read_model(P + f"profiles/{TIME}/x_2H_k_U.xy"),
     "horiz1": read_model(P + f"profilesHoriz/{TIME}/y_top_k_U.xy"), "horiz2": read_model(P + f"profilesHoriz/{TIME}/y_bottom_k_U.xy")}
titles = {"vert1": "x = H", "vert2": "x = 2H", "horiz1": "y = h/2  (under ceiling)", "horiz2": "y = H − h/2  (above floor)"}
res, curves = {}, {}
for key in ("vert1", "vert2", "horiz1", "horiz2"):
    s, k, ux = M[key]
    pos = (H - s) / H if key.startswith("vert") else s / H      # measurement coordinate (y/H from ceiling, or x/H)
    o = np.argsort(pos); pos, k, ux = pos[o], k[o], ux[o]
    r = ref[key]; xm, um, rm = r[:, 0], r[:, 1], r[:, 2]
    ok = (xm >= pos.min()) & (xm <= pos.max())
    um_mod = np.interp(xm[ok], pos, ux / U0); rm_mod = np.interp(xm[ok], pos, np.sqrt(k) / 1.1 / U0)
    e = um_mod - um[ok]; er = rm_mod - rm[ok]
    res[key] = dict(n=int(ok.sum()), rmse_U=float(np.sqrt((e**2).mean())), mae_U=float(np.abs(e).mean()), max_abs_U=float(np.abs(e).max()),
                    bias_U=float(e.mean()), rmse_rms=float(np.sqrt((er**2).mean())), bias_rms=float(er.mean()),
                    corr_U=float(np.corrcoef(um_mod, um[ok])[0, 1]), Umeas_range=[float(um.min()), float(um.max())])
    curves[key] = (pos, ux / U0, np.sqrt(k) / 1.1 / U0, xm, um, rm)
json.dump(res, open(C + "nielsen_comparison.json", "w"), indent=1)
for k, v in res.items(): print(k, {a: (round(b, 3) if isinstance(b, float) else b) for a, b in v.items()})

# ---------- figure (light, report-friendly) ----------
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.alpha": .25})
fig, ax = plt.subplots(2, 4, figsize=(17, 7.2))
for j, key in enumerate(("vert1", "vert2", "horiz1", "horiz2")):
    pos, u, rms, xm, um, rm = curves[key]; vert = key.startswith("vert")
    for i, (mod, meas, lab) in enumerate(((u, um, "Mean velocity  U/u₀"), (rms, rm, "rms velocity  u′/u₀"))):
        a = ax[i, j]
        if vert:
            a.plot(mod, pos, color="#0072B2", lw=2, label="OpenFOAM k–ω SST"); a.plot(meas, xm, "o", color="#D55E00", ms=4, label="Nielsen (LDA)")
            a.set_ylabel("y/H from ceiling"); a.invert_yaxis(); a.set_xlabel(lab)
        else:
            a.plot(pos, mod, color="#0072B2", lw=2); a.plot(xm, meas, "o", color="#D55E00", ms=4)
            a.set_xlabel("x/H"); a.set_ylabel(lab)
        if i == 0: a.set_title(titles[key], fontsize=11, fontweight="bold")
        if i == 0 and key == "vert1": a.legend(frameon=False, loc="lower right")
fig.suptitle("IEA Annex 20 two-dimensional isothermal test case (Re = 5000): OpenFOAM against Nielsen's laser-Doppler measurements", fontsize=13, y=1.05)
fig.text(0.5, -0.01, "Model rms is estimated from k with the specification's relation √k ≈ 1.1 √u′² (Nielsen 1990, eq. 14); it assumes the wall-jet turbulence ratios and is only indicative.", ha="center", fontsize=9)
plt.tight_layout(); plt.savefig("compare/nielsen_vs_openfoam.png", dpi=170, bbox_inches="tight"); print("saved")
