#!/usr/bin/env python3
"""Plot solver residual history from foamLog output (run `foamLog log.test` first)."""
import sys, numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
fields = ["Ux","Uy","Uz","h","p_rgh","k","omega"]
fig, ax = plt.subplots(figsize=(9,5), dpi=150)
for f in fields:
    try: d = np.loadtxt(f"logs/{f}_0")
    except OSError: continue
    ax.semilogy(d[:,0], d[:,1], lw=1.2, label=f)
ax.axhline(1e-4, ls="--", c="k", lw=0.8); ax.text(20, 1.2e-4, "target 1e-4", fontsize=8)
ax.set(xlabel="iteration", ylabel="initial residual", title="office_3d baseline: residual history")
ax.grid(True, which="both", alpha=0.3); ax.legend(ncol=4, fontsize=8)
fig.tight_layout(); fig.savefig(sys.argv[1] if len(sys.argv)>1 else "residuals.png")
