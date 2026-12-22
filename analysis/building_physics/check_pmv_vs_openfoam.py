"""Point-by-point check of the independent PMV implementation against OpenFOAM's comfort function (z = 1.1 m plane, t = 135 s)."""
import numpy as np, re, sys
src = open("building_physics.py").read(); ns = {}
exec(src[src.index("def pmv"):src.index("ppd = lambda")], {"np": np}, ns); pmv = ns["pmv"]
P = "../office_3d_analysis/postProcessing/planes/135/"
ld = lambda f: np.loadtxt(P + f, comments="#")
T, U, Pm, Top = ld("T_plane_z11.raw"), ld("U_plane_z11.raw"), ld("PMV_plane_z11.raw"), ld("Top_plane_z11.raw")
Tr = (2 * Top[:, 3] - T[:, 3]).mean() - 273.15
idx = np.arange(0, len(T), 7); d = []
for i in idx:
    v = np.linalg.norm(U[i, 3:6]); ta = T[i, 3] - 273.15
    if 10 <= ta <= 30: d.append((pmv(ta, Tr, max(v, 0.0), 40, 1.2, 1.0), Pm[i, 3]))
d = np.array(d); e = d[:, 0] - d[:, 1]
print(f"n={len(d)} Trad={Tr:.2f} C  mean(mine-OF)={e.mean():.3f}  mean|diff|={np.abs(e).mean():.3f}  p95|diff|={np.percentile(np.abs(e),95):.3f}  max|diff|={np.abs(e).max():.3f}  corr={np.corrcoef(d[:,0],d[:,1])[0,1]:.4f}")
