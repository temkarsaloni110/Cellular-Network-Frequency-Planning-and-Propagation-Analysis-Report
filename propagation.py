"""
Cellular Network Frequency Planning & Okumura-Hata Calculator
Example assumptions: GSM 900 MHz, base-station height 30 m, mobile height 1.5 m.
Run: python propagation.py
"""
import math
F_MHZ = 900
HB_M = 30
HM_M = 1.5

def okumura_hata_urban(distance_km, frequency_mhz=F_MHZ, hb_m=HB_M, hm_m=HM_M):
    if distance_km <= 0:
        raise ValueError("Distance must be greater than zero.")
    if not (150 <= frequency_mhz <= 1500):
        raise ValueError("Okumura-Hata frequency range is approximately 150-1500 MHz.")
    a_hm = ((1.1 * math.log10(frequency_mhz) - 0.7) * hm_m
            - (1.56 * math.log10(frequency_mhz) - 0.8))
    return (69.55 + 26.16 * math.log10(frequency_mhz)
            - 13.82 * math.log10(hb_m) - a_hm
            + (44.9 - 6.55 * math.log10(hb_m)) * math.log10(distance_km))

def suburban_loss(urban_loss, frequency_mhz=F_MHZ):
    return urban_loss - 2 * (math.log10(frequency_mhz / 28))**2 - 5.4

def open_area_loss(urban_loss, frequency_mhz=F_MHZ):
    return (urban_loss - 4.78 * (math.log10(frequency_mhz))**2
            + 18.33 * math.log10(frequency_mhz) - 40.94)

if __name__ == "__main__":
    print("Distance | Urban (dB) | Suburban (dB) | Open area (dB)")
    print("-" * 58)
    for d in [0.5, 1, 1.5, 2, 3, 5]:
        urban = okumura_hata_urban(d)
        print(f"{d:8.1f} | {urban:10.2f} | {suburban_loss(urban):13.2f} | {open_area_loss(urban):13.2f}")
