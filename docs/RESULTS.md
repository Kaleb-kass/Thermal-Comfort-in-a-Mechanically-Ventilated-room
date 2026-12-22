# Results

## Energy balance (transient, 120–135 s)
Gains 700 W; window loss 108 W; fabric loss 170 W; extracted air 331 W; storage in the room air 90 W (4.2 K/h warming); unaccounted 1.5 W (0.35 % of the net heat flow). The mass flow out exceeds the flow in by 0.31 %, the thermal expansion of the warming air.
![Heat balance](results/figures/heat_mass_balance.png)

## Comfort and flow
Mean air speed in the occupied region 0.09 m/s (head) and 0.07 m/s (ankles). PMV −0.23, PPD 6.2 % (Category B). The lowest PMV (−0.54) and highest draught rating (41 %) occur in the aisle between the window-side desks, where the supply stream arrives and nobody sits.
![Comfort maps](results/figures/A1_comfort_maps_time_averaged.png)
![Comfort by seat](results/figures/A5_comfort_by_seat.png)

## Breathing zone and unsteadiness
Speed and temperature at the breathing points vary with periods of tens of seconds; seat 2 sits in a rising warm plume (0.29 m/s, about 1.8 K warmer than the zone mean).
![Breathing zone](results/figures/A2_breathing_zone_time_series.png)

## Vertical profile and draught
Head–ankle temperature difference 0.5–0.9 K; draught rating beside the occupants 0–8 %.
![Vertical profiles](results/figures/A3_vertical_profiles.png)
![Ankle draught](results/figures/A4_ankle_level_draught.png)

## Window
Window inner surface 5.8 °C in the model against about 13.1 °C with the standard film; heat loss 108–114 W against about 260 W expected.
![Window downdraught](results/figures/A7_window_downdraught.png)

## Benchmark
![Nielsen benchmark](results/figures/nielsen_vs_openfoam.png)
![Three meshes](results/figures/nielsen_three_meshes.png)

## Interpretation
- Without radiation the envelope conducts about 70 W/K instead of about 129 W/K; a whole-room balance with standard films settles at 19.8 °C instead of 21.2 °C, and the best PMV estimate becomes −0.4 to −0.5.
- Ventilation at 84 L/s is 1.9 × the Category II requirement (44.8 L/s); heating the supply air from 0 °C takes about 1.8 kW.
- Overall comfort depends on the room temperature, clothing and activity far more than on the flow details (1 K changes PMV by 0.22; the four seats differ by 0.03).

The full discussion, with tables and uncertainties, is in the technical report.
