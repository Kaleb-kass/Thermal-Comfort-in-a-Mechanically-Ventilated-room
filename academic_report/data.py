# -*- coding: utf-8 -*-
"""All numbers quoted in the report are read from the result files here; none is typed into the text by hand."""
import json
import math
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(HERE, ".."))


def J(p, base=R): return json.load(open(os.path.join(base, p)))


bp = J("report_calcs/building_physics.json")
rr = J("office_3d_analysis/results_report.json")
gc = J("nielsen_spec_study/results/gci_comparison.json")
nm = J("nielsen_metrics.json", HERE)
ex = J("extra_numbers.json", HERE)

MINUS = "−"


def n(x, d=1):
    """Number with a true minus sign."""
    return f"{x:.{d}f}".replace("-", MINUS)


def sg(x, d=1): return ("+" if x > 0 else "") + n(x, d)
def pc(x, d=0): return n(100 * x, d)
def thou(x): return f"{x:,.0f}"
def sci(x, d=1):
    m, e = f"{x:.{d}e}".split("e"); return f"{m}×10<sup>{MINUS if int(e) < 0 else ''}{abs(int(e))}</sup>"


tr, sc, sf = bp["balance"]["transient"], bp["balance"]["steady_coarse"], bp["balance"]["steady_fine"]
rm, fl, cd, lp, vo, en, pm, wr, dd, sj = (bp[k] for k in ("room", "films", "conductance_W_per_K", "lumped", "vent_options", "en16798", "pmv", "window_radiation", "downdraught_check", "supply_jet"))
zo, ha, ps, pw, sw, fu = (rr[k] for k in ("zones", "head_ankle", "probes", "probes_whole_run", "window", "fluct"))
pz, st = rr["planes"], rr["seats"]


def zv(zone, key): return zo[zone][key][0]


# draught-related helpers (ISO 7730)
def pd_vertical(dt): return 100.0 / (1.0 + math.exp(5.76 - 0.856 * dt))


# y+ by surface group (coarse mesh, t = 135 s)
def yplus_groups():
    rows = [l.split() for l in open(os.path.join(R, "office_3d_analysis/postProcessing/yPlus/0/yPlus.dat")) if l[0].isdigit()]
    def grp(pred):
        sel = [(float(r[2]), float(r[3]), float(r[4])) for r in rows if pred(r[1])]
        return dict(n=len(sel), ymin=min(s[0] for s in sel), ymax=max(s[1] for s in sel), avg_lo=min(s[2] for s in sel), avg_hi=max(s[2] for s in sel))
    return dict(room=grp(lambda s: s == "room"), window=grp(lambda s: s == "window"), lights=grp(lambda s: s == "lights"), bodies=grp(lambda s: re.match(r"(head|torso|thigh|shin)", s)),
                desks=grp(lambda s: s.startswith("desk")), monitors=grp(lambda s: s.startswith("monitor")), laptops=grp(lambda s: s.startswith("laptop")), cabinet=grp(lambda s: s == "cabinet"))


yp = yplus_groups()

# derived quantities used in several places
share = dict(vent=tr["vent"] / tr["gains"], store=tr["storage"] / tr["gains"], window=-tr["window"] / tr["gains"], fabric=-tr["shell"] / tr["gains"])
dT_expansion = n((tr["m_out"] - tr["m_in"]) * 1e4, 2)


# further aliases and helpers used by the discussion
stg = bp["storage"]


def dr_iso(v, T, Tu=40.0):
    """Draught rating of ISO 7730 (speed below 0.05 m/s is set to 0.05 m/s; result limited to 0-100 %)."""
    v = max(v, 0.05)
    return min(max((34.0 - T) * (v - 0.05) ** 0.62 * (0.37 * v * Tu + 3.14), 0.0), 100.0)


def dew_point(T, RH):
    """Dew-point temperature (deg C) from air temperature (deg C) and relative humidity (%), Magnus approximation."""
    a, b = 17.62, 243.12
    g = math.log(RH / 100.0) + a * T / (b + T)
    return b * g / (a - g)


# radiant temperature of the passive surfaces with standard films (used in the discussion and the conclusions)
_W, _S = fl["window"], fl["shell"]
A_pass = _S["area_m2"] + _W["area_m2"]


def Tsi_std(T_room):
    """Area-weighted inner surface temperature of walls, floor, ceiling and window with standard films (0 deg C outdoors, neighbours 18 deg C)."""
    ts = T_room - _S["U_overall"] * fl["Rsi"] * (T_room - 18.0)
    tw = T_room - _W["U_overall"] * fl["Rsi"] * (T_room - 0.0)
    return (_S["area_m2"] * ts + _W["area_m2"] * tw) / A_pass


Tr_dev_std = Tsi_std(lp["standard"]["T_room"]) - lp["standard"]["T_room"]   # K, radiant temperature of the passive surfaces minus air temperature
dPMV_Tr = pm["per_K_Tr_only"] * Tr_dev_std
PMV_std_vf = lp["standard"]["PMV_uniform"] + dPMV_Tr


# draught rating: OpenFOAM built-in function against the equation of ISO 7730 (Tu = 40 %), from the sampled planes
_o11, _o01 = pz["z11"]["occupied"], pz["z01"]["occupied"]
dr_under_mean = [100 * (1 - _o["DR_of_mean"] / _o["DR_iso_mean"]) for _o in (_o11, _o01)]       # % by which the built-in mean is lower (head, ankle)
dr_under_max = [100 * (1 - _o["DR_of_max"] / _o["DR_iso_max"]) for _o in (_o11, _o01)]
dr_ratio_mean = [_o["DR_iso_mean"] / _o["DR_of_mean"] for _o in (_o11, _o01)]
