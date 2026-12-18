# Cellular Network Frequency Planning and Propagation Analysis

## Contents
- `Cellular_Network_Planning_Report.docx` — sample technical report
- `propagation.py` — Okumura-Hata path-loss calculator
- `propagation_results.csv` — calculated example values
- `README.md` — project notes and run instructions

## Example design assumptions
- Planning area: circular area with 5 km radius (illustrative sample area)
- Radio system: GSM, 900 MHz
- Frequency reuse: cluster size N = 4 (reuse pattern 4/12)
- Base-station antenna height: 30 m
- Mobile antenna height: 1.5 m
- Example cell radius: 1 km
- Antenna: sectorized macrocell site, 3 sectors, directional panels
- Propagation: Okumura-Hata model

These are educational planning assumptions, not a real operator's licensed frequency plan. Replace the sample area and assumptions with values specified by your instructor.

## Run the calculator
Install Python 3 if needed, then run:
```bash
python propagation.py
```
The program prints urban, suburban, and open-area path-loss estimates for selected distances.

## Important note
The Okumura-Hata model is an empirical large-scale model. Its common applicability range is approximately 150–1500 MHz, base-station height 30–200 m, mobile height 1–10 m, and distance 1–20 km. The 0.5 km result is included only as an illustrative extrapolation; treat it cautiously. Actual deployment requires drive tests, terrain/building data, interference analysis, and regulatory coordination.
