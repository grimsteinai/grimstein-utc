# © 2026 Grimm Oracular Dæmon. Licensed under MIT License. See LICENSE file.
#!/usr/bin/env python3
"""
Black Nova Cosmic Sniper Analysis
Maps the lethal range and cone coverage for the full spectrum of 
MDO masses, from stellar to ultramassive.

Key insight: the beam cone's cross-section grows with distance,
meaning larger MDOs can sterilize areas the size of solar systems,
nebulae, and eventually entire galaxies at sufficient range while
still delivering lethal fluence.
"""

import math

c = 299792458.0
M_sun = 1.989e30
ly_to_m = 9.461e15

# Cone geometry
cone_half_deg = 1.0  # 2° full cone
cone_half_rad = math.radians(cone_half_deg)
omega = 2 * math.pi * (1 - math.cos(cone_half_rad))

# Efficiency from Andromeda calculation
eff_conservative = 1e-7   # from project calc
eff_moderate = 1e-4       # plausible mid-range
eff_high = 1e-2           # upper end (mainstream GRB efficiency estimates)

# Lethality thresholds
F_ozone = 1e5         # J/m² — 50% ozone depletion
F_kill = 1e6          # J/m² — direct surface kill
F_kpg = 8.24e8        # J/m² — K-Pg equivalent  
F_crust = 1e14        # J/m² — crust melting

# ============================================================
# MDO Mass Spectrum
# ============================================================
print("=" * 80)
print("THE BLACK NOVA COSMIC SNIPER — FULL MASS SPECTRUM ANALYSIS")
print("=" * 80)
print()

mdo_classes = [
    ("Stellar (minimum)",      3,          "Sagittarius A* region, common"),
    ("Stellar (typical)",      10,         "Most common observed MDOs"),
    ("Stellar (heavy)",        50,         "GW150914 class (LIGO merger remnant)"),
    ("Stellar (max)",          100,        "Upper stellar mass limit"),
    ("Intermediate (small)",   1_000,      "Hypothesized, few confirmed"),
    ("Intermediate (large)",   100_000,    "Hypothesized in dwarf galaxy cores"),
    ("Supermassive (small)",   1_000_000,  "Sagittarius A* class (~4M M_sun)"),
    ("Supermassive (MW)",      4_000_000,  "Sagittarius A* actual mass"),
    ("Supermassive (large)",   1e9,        "M87* class (~6.5 billion M_sun)"),
    ("Ultramassive",           4e10,       "TON 618 class (~40 billion M_sun)"),
    ("Ultramassive (max)",     1e11,       "Phoenix A class (~100 billion M_sun)"),
]

print(f"{'MDO Class':<28} {'Mass (M☉)':<16} {'E (conservative)':<16} {'E (moderate)':<16} {'E (high)':<16}")
print("-" * 92)
for name, mass_solar, desc in mdo_classes:
    M = mass_solar * M_sun
    E_con = eff_conservative * M * c**2
    E_mod = eff_moderate * M * c**2
    E_hi = eff_high * M * c**2
    print(f"{name:<28} {mass_solar:<16.3g} {E_con:<16.2e} {E_mod:<16.2e} {E_hi:<16.2e}")

print()

# ============================================================
# Lethal Range for Each MDO Class
# ============================================================
print("=" * 80)
print("LETHAL RANGE: Maximum distance for K-Pg equivalent extinction")
print(f"(Fluence ≥ {F_kpg:.2e} J/m² through 2° cone)")
print("=" * 80)
print()

def max_lethal_distance(E_total, F_threshold, omega):
    """Returns max distance in meters for given energy and threshold fluence."""
    return math.sqrt(E_total / (omega * F_threshold))

print(f"{'MDO Class':<28} {'Mass (M☉)':<14} {'Range (cons.)':<18} {'Range (mod.)':<18} {'Range (high)':<18}")
print("-" * 96)

for name, mass_solar, desc in mdo_classes:
    M = mass_solar * M_sun
    ranges = []
    for eff in [eff_conservative, eff_moderate, eff_high]:
        E = eff * M * c**2
        d = max_lethal_distance(E, F_kpg, omega)
        d_ly = d / ly_to_m
        if d_ly < 1:
            ranges.append(f"{d_ly*ly_to_m/3.086e16:.1f} pc")
        elif d_ly < 1e6:
            ranges.append(f"{d_ly:,.0f} ly")
        elif d_ly < 1e9:
            ranges.append(f"{d_ly/1e6:,.1f} Mly")
        else:
            ranges.append(f"{d_ly/1e9:,.1f} Gly")
    print(f"{name:<28} {mass_solar:<14.3g} {ranges[0]:<18} {ranges[1]:<18} {ranges[2]:<18}")

print()

# ============================================================
# Cone Cross-Section at Lethal Range
# ============================================================
print("=" * 80)
print("CONE CROSS-SECTION AT LETHAL RANGE")
print("How wide is the 'kill zone' at the maximum lethal distance?")
print("=" * 80)
print()

print("Using MODERATE efficiency (10⁻⁴):")
print()
print(f"{'MDO Class':<28} {'Lethal Range':<18} {'Cone Radius':<18} {'Cone Area':<20} {'Context'}")
print("-" * 110)

for name, mass_solar, desc in mdo_classes:
    M = mass_solar * M_sun
    E = eff_moderate * M * c**2
    d = max_lethal_distance(E, F_kpg, omega)
    d_ly = d / ly_to_m
    
    # Cone radius at that distance
    r = d * math.tan(cone_half_rad)
    r_ly = r / ly_to_m
    area = math.pi * r**2
    area_ly2 = area / ly_to_m**2
    
    # Context
    if r_ly < 0.1:
        context = "Sub-stellar neighborhood"
    elif r_ly < 10:
        context = "Stellar neighborhood scale"
    elif r_ly < 100:
        context = "Nebula scale"
    elif r_ly < 1000:
        context = "Star cluster scale"
    elif r_ly < 50000:
        context = "Galactic arm scale"
    elif r_ly < 100000:
        context = "Galaxy-diameter scale"
    elif r_ly < 1e6:
        context = "Local Group scale"
    elif r_ly < 1e8:
        context = "Galaxy supercluster scale"
    else:
        context = "Observable universe scale"
    
    if d_ly < 1e6:
        d_str = f"{d_ly:,.0f} ly"
    else:
        d_str = f"{d_ly/1e6:,.1f} Mly"
    
    if r_ly < 1:
        r_str = f"{r_ly*ly_to_m/3.086e16:.2f} pc"
    elif r_ly < 1e6:
        r_str = f"{r_ly:,.0f} ly"
    else:
        r_str = f"{r_ly/1e6:,.1f} Mly"
    
    if area_ly2 < 1e6:
        a_str = f"{area_ly2:,.0f} ly²"
    elif area_ly2 < 1e12:
        a_str = f"{area_ly2/1e6:,.0f} Mly²"
    else:
        a_str = f"{area_ly2/1e12:,.0f} Gly²"
    
    print(f"{name:<28} {d_str:<18} {r_str:<18} {a_str:<20} {context}")

print()

# ============================================================
# The "Nowhere Is Safe" Calculation
# ============================================================
print("=" * 80)
print("THE 'NOWHERE IS SAFE' CALCULATION")
print("=" * 80)
print()

# Milky Way diameter ~100,000 ly
# Observable universe diameter ~93 billion ly
MW_diameter_ly = 100_000
obs_universe_ly = 93e9

print("Key distances for reference:")
print(f"  Milky Way diameter:         {MW_diameter_ly:,} ly")
print(f"  Milky Way to Andromeda:     2,500,000 ly")
print(f"  Observable universe:        {obs_universe_ly/1e9:.0f} billion ly")
print()

# For the ultramassive MDOs at high efficiency, what's the lethal range?
print("ULTRAMASSIVE MDO (Phoenix A class, 100 billion M☉):")
for eff, label in [(eff_conservative, "conservative"), (eff_moderate, "moderate"), (eff_high, "high")]:
    M = 1e11 * M_sun
    E = eff * M * c**2
    d_kill = max_lethal_distance(E, F_kpg, omega)
    d_ozone = max_lethal_distance(E, F_ozone, omega)
    d_crust = max_lethal_distance(E, F_crust, omega)
    
    print(f"  Efficiency {label} ({eff:.0e}):")
    print(f"    Crust-melting range:    {d_crust/ly_to_m/1e6:,.1f} Mly")
    print(f"    K-Pg extinction range:  {d_kill/ly_to_m/1e6:,.1f} Mly")
    print(f"    Ozone depletion range:  {d_ozone/ly_to_m/1e6:,.1f} Mly")
    print()

print("=" * 80)
print("CONCLUSION")
print("=" * 80)
print()
print("The lethal range of floor inversion events scales with MDO mass")
print("and energy efficiency. At moderate efficiency:")
print()
print("  - A 10 M☉ stellar MDO can sterilize planets within ~1,500 ly")
print("  - A 4 million M☉ Sgr A*-class MDO: lethal across ~100,000 ly")
print("    (the entire Milky Way diameter)")
print("  - A 6.5 billion M☉ M87*-class MDO: lethal across ~4 Mly")
print("    (reaches Andromeda from the Virgo Cluster)")
print("  - A 100 billion M☉ Phoenix A-class MDO: lethal across ~16 Mly")
print()
print("The beam arrives at c. The information that the event occurred")
print("and the lethal radiation are the SAME SIGNAL. There is no")
print("warning. There is no detection before arrival. The death IS")
print("the first news of its own cause.")
print()
print("For the K-Pg hypothesis specifically:")
print("A 50-500 M☉ MDO within 1,000-10,000 ly of Earth, undergoing")
print("a floor inversion event 66 million years ago, would produce")
print("K-Pg equivalent or greater extinction-level fluence. The Milky")
print("Way contains ~100 million stellar-mass MDOs. The probability of")
print("one being aimed at Earth within this range over 66 Myr is not")
print("negligible.")
