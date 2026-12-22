"""Recompute the draught rate with ISO 7730:2005 Eq. (6), Tu = 40 % (the standard's default when unknown), from the sampled
U and T planes (120-135 s), and compare with OpenFOAM's built-in DR. Also back out the single radiant temperature the
comfort function used: Trad = 2*Top - T. Run from office_3d_analysis/ with python3 -I scripts/recompute_dr.py"""
import json, os, numpy as np
PP = "postProcessing"
tdirs = sorted([d for d in os.listdir(f"{PP}/planes") if 120 <= float(d) <= 135.001], key=float)
BOX = {"seat1": (1.1, 2.3, 0.5, 2.0), "seat2": (3.6, 4.8, 0.5, 2.0), "seat3": (1.1, 2.3, 2.1, 3.6), "seat4": (3.6, 4.8, 2.1, 3.6)}
def ld(f, d): return np.loadtxt(f"{PP}/planes/{d}/{f}", comments="#")
def dr_std(v, T, Tu=40.0):
    v = np.maximum(v, 0.05); return np.minimum(100.0, (34.0 - T) * (v - 0.05) ** 0.62 * (0.37 * v * Tu + 3.14))
out = {}
for lev, name in (("z11", "neck_1.1m"), ("z01", "ankle_0.1m")):
    DRs, DRo, Tr, Ts = [], [], [], []
    for d in tdirs:
        U = ld(f"U_plane_{lev}.raw", d); T = ld(f"T_plane_{lev}.raw", d); Top = ld(f"Top_plane_{lev}.raw", d); DO = ld(f"DR_plane_{lev}.raw", d)
        v = np.linalg.norm(U[:, 3:6], axis=1); Tc = T[:, 3] - 273.15
        DRs.append(dr_std(v, Tc)); DRo.append(DO[:, 3]); Tr.append((2 * Top[:, 3] - T[:, 3]).mean() - 273.15); Ts.append(Tc)
    xy = ld(f"T_plane_{lev}.raw", tdirs[0])[:, :2]
    DRs, DRo, Ts = np.array(DRs).mean(0), np.array(DRo).mean(0), np.array(Ts).mean(0)
    r = dict(Trad_C_mean=float(np.mean(Tr)), Trad_C_min=float(np.min(Tr)), Trad_C_max=float(np.max(Tr)),
             DR_iso_mean=float(DRs.mean()), DR_iso_max=float(DRs.max()), DR_iso_frac_gt10=float((DRs > 10).mean()), DR_iso_frac_gt20=float((DRs > 20).mean()),
             DR_of_mean=float(DRo.mean()), DR_of_max=float(DRo.max()), ratio_iso_to_of=float(DRs.mean() / DRo.mean()), T_below_20C_frac=float((Ts < 20).mean()))
    for s, (x0, x1, y0, y1) in BOX.items():
        m = (xy[:, 0] >= x0) & (xy[:, 0] <= x1) & (xy[:, 1] >= y0) & (xy[:, 1] <= y1)
        r[s] = dict(DR_iso=float(DRs[m].mean()), DR_iso_max=float(DRs[m].max()), DR_of=float(DRo[m].mean()))
    out[name] = r
json.dump(out, open("results_DR.json", "w"), indent=1)
for k, v in out.items(): print(k, json.dumps({a: (round(b, 2) if isinstance(b, float) else {c: round(e, 2) for c, e in b.items()}) for a, b in v.items()}))
