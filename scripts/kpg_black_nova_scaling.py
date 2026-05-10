# © 2026 Grimm Oracular Dæmon. Licensed under MIT License. See LICENSE file.
#!/usr/bin/env python3
"""
K-Pg Black Nova Scaling Analysis
Scales the Andromeda floor inversion calculation (project file: 
UTC_Andromeda_Analysis_md__2_.pdf) to stellar-mass MDO parameters
to determine what configuration would produce "kills dinosaurs 
but doesn't melt the crust."
"""

import math

# Constants
c = 299792458.0          # m/s
M_sun = 1.989e30         # kg (solar mass)
ly_to_m = 9.461e15       # meters per light-year
pc_to_m = 3.086e16       # meters per parsec
earth_surface = 5.1e14   # m² (Earth's surface area)

print("=" * 72)
print("K-Pg BLACK NOVA SCALING ANALYSIS")
print("Scaling from Andromeda SMBH calculation to stellar-mass MDO")
print("=" * 72)
print()

# ============================================================
# Reference: Andromeda case (from project calculation)
# ============================================================
M_andromeda = 1.4e8 * M_sun     # ~140 million solar masses
d_andromeda = 2.5e6 * ly_to_m   # ~2.5 million light-years
F_andromeda = 4.5e15             # J/m² at Earth (from project calc)
E_andromeda = 2.5e49             # J total (from project calc)
cone_half_angle_deg = 1.0        # degrees (2° full cone from project calc)

print("REFERENCE: ANDROMEDA FLOOR INVERSION (from project)")
print(f"  MDO mass:           {M_andromeda:.2e} kg ({M_andromeda/M_sun:.0e} M_sun)")
print(f"  Distance:           {d_andromeda:.2e} m ({d_andromeda/ly_to_m:.1e} ly)")
print(f"  Total energy:       {E_andromeda:.2e} J")
print(f"  Fluence at Earth:   {F_andromeda:.2e} J/m²")
print(f"  Cone half-angle:    {cone_half_angle_deg}° (2° full cone)")
print(f"  Effect:             Oceans flash-boil, crust melts to km depth")
print()

# ============================================================
# Reference thresholds (from NASA/mainstream studies)
# ============================================================
print("LETHALITY THRESHOLDS (mainstream + scaling)")
print("-" * 50)

F_ozone_50pct = 1e5      # J/m² — 50% ozone depletion (NASA/KU study, ~6-8 kly)
F_kpg_avg = 4.2e23 / earth_surface  # Chicxulub: ~4.2e23 J total / Earth surface
F_direct_kill = 1e6       # J/m² — estimated direct radiation kill on exposed hemisphere
F_crust_melt = 1e14       # J/m² — approximate threshold for crust melting

print(f"  50% ozone depletion:     {F_ozone_50pct:.0e} J/m² (NASA study, GRB at ~6-8 kly)")
print(f"  K-Pg impactor (avg):     {F_kpg_avg:.2e} J/m² (Chicxulub ~4.2e23 J / Earth surface)")
print(f"  Direct radiation kill:   ~{F_direct_kill:.0e} J/m² (exposed hemisphere, estimated)")
print(f"  Crust melting:           ~{F_crust_melt:.0e} J/m² (Andromeda-class)")
print(f"  Andromeda actual:        {F_andromeda:.1e} J/m² (45× crust melt threshold)")
print()

# ============================================================
# K-Pg scenario: scan MDO masses and distances
# ============================================================
print("=" * 72)
print("K-Pg SCENARIO SCAN")
print("Question: What MDO mass at what distance produces")
print("'lethal but not crust-melting' fluence?")
print("=" * 72)
print()

# Solid angle of cone
theta_rad = math.radians(cone_half_angle_deg)
omega = 2 * math.pi * (1 - math.cos(theta_rad))
print(f"Cone solid angle (2° full): {omega:.4e} sr")
print(f"Fraction of sphere:         {omega/(4*math.pi):.4e}")
print()

# Energy conversion efficiency (fraction of Mc² released)
# The Andromeda calc used a specific efficiency — back-calculate it
efficiency_andromeda = E_andromeda / (M_andromeda * c**2)
print(f"Andromeda implied efficiency (E/Mc²): {efficiency_andromeda:.4e}")
print(f"  ({efficiency_andromeda*100:.4f}% of rest-mass energy)")
print()

# Scan: MDO masses from 10 to 10,000 solar masses
# Distances from 500 to 50,000 light-years
print(f"{'MDO Mass':>12} {'Distance':>12} {'E_total':>12} {'Fluence':>14} {'Regime':>30}")
print(f"{'(M_sun)':>12} {'(ly)':>12} {'(J)':>12} {'(J/m²)':>14} {'':>30}")
print("-" * 84)

scenarios = []
for M_solar in [10, 30, 50, 100, 500, 1000, 5000, 10000]:
    for d_ly in [500, 1000, 2000, 5000, 8000, 10000, 20000, 50000]:
        M = M_solar * M_sun
        d = d_ly * ly_to_m
        
        # Use same efficiency as Andromeda calc
        E_total = efficiency_andromeda * M * c**2
        
        # Fluence at distance d through cone
        F = E_total / (omega * d**2)
        
        # Classify regime
        if F > F_crust_melt:
            regime = "CRUST MELT (too close/massive)"
        elif F > F_direct_kill:
            regime = "DIRECT KILL + ATMOSPHERE"
        elif F > F_kpg_avg:
            regime = ">>> K-Pg EQUIVALENT <<<"
        elif F > F_ozone_50pct:
            regime = "OZONE DEPLETION (survivable)"
        else:
            regime = "minimal effect"
        
        # Only print interesting scenarios
        if F_ozone_50pct < F < F_crust_melt:
            print(f"{M_solar:>12,} {d_ly:>12,} {E_total:>12.2e} {F:>14.2e} {regime:>30}")
            scenarios.append((M_solar, d_ly, E_total, F, regime))

print()
print("=" * 72)
print("K-Pg SWEET SPOT ANALYSIS")
print("=" * 72)
print()

# Find scenarios closest to K-Pg equivalent
kpg_scenarios = [s for s in scenarios if "K-Pg" in s[4]]
if kpg_scenarios:
    print("Scenarios producing K-Pg equivalent fluence:")
    print()
    for s in kpg_scenarios:
        M_solar, d_ly, E_total, F, regime = s
        ratio_to_kpg = F / F_kpg_avg
        print(f"  {M_solar:,} M_sun MDO at {d_ly:,} ly")
        print(f"    Energy:  {E_total:.2e} J")
        print(f"    Fluence: {F:.2e} J/m² ({ratio_to_kpg:.1f}× Chicxulub average)")
        print(f"    Effect:  Mass extinction class — atmosphere stripped/heated")
        print(f"             on exposed hemisphere, global firestorms, ozone")
        print(f"             destroyed, UV irradiation for years after")
        print()

# Also show the "just lethal enough" scenarios
print("Scenarios in the 'kills surface life but planet recovers' range:")
print(f"(Fluence between {F_direct_kill:.0e} and {F_kpg_avg:.0e} J/m²)")
print()
lethal_scenarios = [s for s in scenarios if "DIRECT KILL" in s[4]]
for s in lethal_scenarios[:10]:  # limit output
    M_solar, d_ly, E_total, F, regime = s
    print(f"  {M_solar:,} M_sun at {d_ly:,} ly → {F:.2e} J/m²")

print()
print("=" * 72)
print("COMPARISON: WHAT WE KNOW ABOUT THE K-Pg EXTINCTION")
print("=" * 72)
print()
print("Chicxulub impactor:")
print(f"  Total energy:     ~4.2e23 J")
print(f"  Avg fluence:      {F_kpg_avg:.2e} J/m² (distributed over Earth surface)")
print(f"  Peak local:       ~10^13 J/m² (near impact site)")
print(f"  Mechanism:        Impact → ejecta → firestorms → dust/aerosol → darkness → cold")
print()
print("A Black Nova at K-Pg equivalent fluence would differ:")
print("  - Radiation arrives at c (no warning)")
print("  - One hemisphere receives direct exposure")
print("  - Ozone destruction is GLOBAL (not localized like impact)")
print("  - No crater, no iridium layer, no shocked quartz")
print("  - BUT: atmospheric chemistry changes could leave isotopic signatures")
print("  - Hemispheric asymmetry in extinction pattern (exposed vs shielded)")
print()
print("DUAL MECHANISM HYPOTHESIS:")
print("  If a Black Nova weakened the biosphere (ozone depletion, UV stress)")
print("  and Chicxulub hit during the recovery window, the combined effect")
print("  would be more severe than either alone. This could explain why the")
print("  K-Pg extinction was unusually catastrophic compared to impacts of")
print("  similar scale.")
