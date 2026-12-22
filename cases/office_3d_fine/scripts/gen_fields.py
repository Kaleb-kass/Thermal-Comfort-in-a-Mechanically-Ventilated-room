#!/usr/bin/env python3
"""Writes 0/ fields + constant/ physics. ALL assumptions live in the table below."""
# ---------------- assumptions (winter day, steady snapshot) ----------------
T_INIT   = 293.15            # K  initial room air 20 C
T_SUPPLY = 291.15            # K  supply air 18 C
U_SUPPLY = (0, 0.28, -0.28)  # m/s  45 deg down toward window; normal part 0.28 over 0.3 m2 ~ 0.084 m3/s
T_OUT    = 273.15            # K  outdoor 0 C
H_WINDOW = 4.4               # W/m2K outside-of-glass conductance -> overall U ~2.8 W/m2K (single/old double glazing)
T_ADJ    = 291.15            # K  neighbouring spaces / floor / ceiling at 18 C
H_WALLS  = 1.5               # W/m2K shell conductance to neighbours (to be refined)
Q_OCC    = 42.5586              # W/m2  ~75 W per person over ~1.7 m2 (convective only until radiation is on)
Q_EQUIP  = 138.8403             # W/m2  ~60 W per desk (monitor + laptop) over ~0.45 m2
Q_LIGHT  = 111.1111             # W/m2  4 panels x 40 W over 1.44 m2
P0       = 1.0e5
K_IN, OMEGA_IN = 6e-4, 3.2   # supply turbulence (I=5%, L=0.07*hydraulic dia)
# ----------------------------------------------------------------------------
H = lambda cls, obj, loc: f"FoamFile {{ version 2.0; format ascii; class {cls}; location \"{loc}\"; object {obj}; }}\n"

def field(name, cls, dims, internal, bcs):
    s = H(cls, name, "0") + f"dimensions {dims};\ninternalField uniform {internal};\nboundaryField\n{{\n"
    for patch, body in bcs:
        key = '"' + patch + '"' if patch.startswith('.') else patch
        s += f'    {key:14s} {{ {body} }}\n'
    open(f"0/{name}", "w").write(s + "}\n")

def extT(mode_str, v=T_INIT):
    return f"type externalWallHeatFluxTemperature; kappaMethod fluidThermo; {mode_str} value uniform {v};"

# T --------------------------------------------------------------------
field("T", "volScalarField", "[0 0 0 1 0 0 0]", T_INIT, [
    ("room",      extT(f"mode coefficient; Ta constant {T_ADJ}; h uniform {H_WALLS};")),
    ("window",    extT(f"mode coefficient; Ta constant {T_OUT}; h uniform {H_WINDOW};")),
    ("occupants", extT(f"mode flux; q uniform {Q_OCC};")),
    ("equipment", extT(f"mode flux; q uniform {Q_EQUIP};")),
    ("lighting",  extT(f"mode flux; q uniform {Q_LIGHT};")),
    ("desks",     "type zeroGradient;"),
    ("furniture", "type zeroGradient;"),
    ("supply",    f"type fixedValue; value uniform {T_SUPPLY};"),
    ("return",    f"type inletOutlet; inletValue uniform {T_INIT}; value uniform {T_INIT};"),
])
# U --------------------------------------------------------------------
field("U", "volVectorField", "[0 1 -1 0 0 0 0]", "(0 0 0)", [
    (".*",    "type noSlip;"),
    ("supply", f"type fixedValue; value uniform ({U_SUPPLY[0]} {U_SUPPLY[1]} {U_SUPPLY[2]});"),
    ("return", "type zeroGradient;"),
])
# pressures ------------------------------------------------------------
field("p", "volScalarField", "[1 -1 -2 0 0 0 0]", P0, [(".*", f"type calculated; value uniform {P0};")])
field("p_rgh", "volScalarField", "[1 -1 -2 0 0 0 0]", P0, [
    (".*", f"type fixedFluxPressure; value uniform {P0};"),
    ("return", f"type fixedValue; value uniform {P0};"),
])
# turbulence -----------------------------------------------------------
field("k", "volScalarField", "[0 2 -2 0 0 0 0]", 1e-3, [
    (".*", "type kqRWallFunction; value uniform 1e-3;"),
    ("supply", f"type fixedValue; value uniform {K_IN};"),
    ("return", "type zeroGradient;"),
])
field("omega", "volScalarField", "[0 0 -1 0 0 0 0]", 1.0, [
    (".*", "type omegaWallFunction; value uniform 1.0;"),
    ("supply", f"type fixedValue; value uniform {OMEGA_IN};"),
    ("return", "type zeroGradient;"),
])
field("nut", "volScalarField", "[0 2 -1 0 0 0 0]", 0, [
    (".*", "type nutkWallFunction; value uniform 0;"),
    ("supply", "type calculated; value uniform 0;"),
    ("return", "type calculated; value uniform 0;"),
])
field("alphat", "volScalarField", "[1 -1 -1 0 0 0 0]", 0, [
    (".*", "type compressible::alphatWallFunction; value uniform 0;"),
    ("supply", "type calculated; value uniform 0;"),
    ("return", "type calculated; value uniform 0;"),
])

# constant/ ------------------------------------------------------------
w = lambda f, s: open(f, "w").write(s)
w("constant/g", H("uniformDimensionedVectorField", "g", "constant") + "dimensions [0 1 -2 0 0 0 0];\nvalue (0 0 -9.81);\n")
w("constant/pRef", H("uniformDimensionedScalarField", "pRef", "constant") + f"dimensions [1 -1 -2 0 0 0 0];\nvalue {P0};\n")
w("constant/thermophysicalProperties", H("dictionary", "thermophysicalProperties", "constant") + """
thermoType { type heRhoThermo; mixture pureMixture; transport const; thermo hConst;
             equationOfState perfectGas; specie specie; energy sensibleEnthalpy; }
mixture { specie { molWeight 28.96; }
          thermodynamics { Cp 1005; Hf 0; }
          transport { mu 1.8e-5; Pr 0.71; } }
""")
turb = H("dictionary", "momentumTransport", "constant") + "simulationType RAS;\nRAS { model kOmegaSST; turbulence on; printCoeffs on; }\n"
w("constant/momentumTransport", turb)
w("constant/turbulenceProperties", turb.replace("momentumTransport", "turbulenceProperties"))
print("fields + constant written")
