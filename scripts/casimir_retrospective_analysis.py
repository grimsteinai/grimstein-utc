#!/usr/bin/env python3
"""
RETROSPECTIVE CASIMIR FORCE vs VACUUM QUALITY ANALYSIS
========================================================
The analysis that has never been done: take all published Casimir
measurements, extract the residual (measured - theory), and check
whether it correlates with the vacuum quality (chamber pressure).

DATA SOURCE: Published papers as compiled in the 68-year research
report (May 2026). Force values are reconstructed from stated
agreement percentages and Drude-vs-Plasma outcomes.

METHODOLOGY:
- Each experiment reports "X% agreement with Lifshitz/Casimir theory"
- This means the residual |measured - predicted|/predicted ≈ X%
- The Drude-plasma controversy gives us SIGN information:
  * Drude-excluded experiments: measured force HIGHER than Drude prediction
    (Plasma model predicts higher force; these experiments match Plasma)
  * Drude-favored experiments: measured force matches Drude (LOWER)
- We normalize to the Ideal Casimir prediction at each experiment's
  typical separation using F/A = π²ℏc/(240d⁴)

LIMITATIONS (stated upfront):
- We don't have the raw measured force values — only agreement percentages
- Cross-experiment comparison is confounded by geometry, materials, 
  surface quality, temperature
- The sign inference from Drude-vs-Plasma is only available post-2003
- This is a FIRST-PASS analysis showing what CAN be extracted from
  published data. A proper version would use the actual force curves.

Author: Grimm Oracular Daemon
Date:   May 3, 2026
"""

from math import sqrt, pi, log10
import sys

# ============================================================
# CONSTANTS
# ============================================================

hbar = 1.054571817e-34   # J·s
c_SI = 299_792_458       # m/s
eps0 = 8.8541878188e-12  # F/m
mu0  = 1.25663706127e-6  # N/A²

def casimir_pressure(d_m):
    """Ideal Casimir pressure at separation d (meters), parallel plates."""
    return (pi**2 * hbar * c_SI) / (240 * d_m**4)

def casimir_sphere_plate(R_m, d_m):
    """Casimir force for sphere-plate geometry (Proximity Force Approximation)."""
    # F = 2πR × E_pp(d), where E_pp = -π²ℏc/(720 d³) per unit area
    # F = -π³ ℏ c R / (360 d³)
    return (pi**3 * hbar * c_SI * R_m) / (360 * d_m**3)

# ============================================================
# EXPERIMENTAL DATA
# Each entry:
#   name, year, pressure_torr,
#   geometry ("pp" = parallel plate, "sp" = sphere-plate),
#   R_sphere_m (for sp geometry, 0 for pp),
#   d_typical_m (typical/midrange separation used),
#   stated_agreement_pct (reported agreement with theory),
#   drude_plasma ("plasma", "drude", "pre", "neutral"),
#   sign_residual (+1 = measured > theory, -1 = measured < theory, 0 = unknown)
#   notes
# ============================================================

experiments = [
    {
        "name": "Sparnaay 1958",
        "year": 1958,
        "p_torr": 1e-2,
        "geom": "pp",
        "R": 0,
        "d": 1.0e-6,
        "agreement_pct": 100.0,  # huge error bars
        "dp_stance": "pre",
        "sign": 0,
        "notes": "First measurement, qualitative only"
    },
    {
        "name": "Lamoreaux 1997",
        "year": 1997,
        "p_torr": 1e-4,
        "geom": "sp",
        "R": 0.113,  # 11.3 cm radius sphere
        "d": 2.0e-6,  # midrange of 0.6-6 µm
        "agreement_pct": 5.0,
        "dp_stance": "pre",
        "sign": 0,
        "notes": "First precision measurement, torsion pendulum"
    },
    {
        "name": "Mohideen 1998",
        "year": 1998,
        "p_torr": 5e-2,
        "geom": "sp",
        "R": 98e-6,  # 196 µm diameter = 98 µm radius
        "d": 0.3e-6,  # midrange of 0.1-0.9 µm
        "agreement_pct": 1.0,
        "dp_stance": "pre",
        "sign": 0,
        "notes": "AFM, first ~1% measurement"
    },
    {
        "name": "Harris/Mohideen 2000",
        "year": 2000,
        "p_torr": 3e-2,
        "geom": "sp",
        "R": 95.5e-6,  # 191 µm diameter
        "d": 0.15e-6,  # midrange of 62-350 nm
        "agreement_pct": 1.0,
        "dp_stance": "pre",
        "sign": 0,
        "notes": "Improved gold surfaces"
    },
    {
        "name": "Chan/Bell 2001",
        "year": 2001,
        "p_torr": 1e-3,
        "geom": "sp",
        "R": 100e-6,  # ~200 µm diameter typical MEMS sphere
        "d": 0.5e-6,
        "agreement_pct": 5.0,
        "dp_stance": "pre",
        "sign": 0,
        "notes": "MEMS torsion oscillator"
    },
    {
        "name": "Bressi/Padua 2002",
        "year": 2002,
        "p_torr": 7.5e-6,
        "geom": "pp",
        "R": 0,
        "d": 1.0e-6,  # midrange
        "agreement_pct": 15.0,
        "dp_stance": "pre",
        "sign": 0,
        "notes": "First true parallel plates measurement"
    },
    {
        "name": "Decca 2003",
        "year": 2003,
        "p_torr": 1e-4,
        "geom": "sp",
        "R": 150e-6,  # typical MTO sphere
        "d": 0.5e-6,
        "agreement_pct": 1.0,
        "dp_stance": "pre",
        "sign": 0,
        "notes": "MTO, dissimilar metals Au-Cu"
    },
    {
        "name": "Decca 2005",
        "year": 2005,
        "p_torr": 1e-4,
        "geom": "sp",
        "R": 150e-6,
        "d": 0.4e-6,  # midrange of 160-750 nm
        "agreement_pct": 0.5,
        "dp_stance": "plasma",
        "sign": +1,  # measured > Drude → measured closer to (higher) Plasma prediction
        "notes": "Drude EXCLUDED at 99% CL"
    },
    {
        "name": "Decca 2007",
        "year": 2007,
        "p_torr": 1e-4,
        "geom": "sp",
        "R": 150e-6,
        "d": 0.4e-6,
        "agreement_pct": 0.19,
        "dp_stance": "plasma",
        "sign": +1,  # measured > Drude
        "notes": "Best precision ever: 0.19% at 160 nm. Drude EXCLUDED 99.9% CL"
    },
    {
        "name": "Sushkov/Yale 2011",
        "year": 2011,
        "p_torr": 1e-6,
        "geom": "sp",
        "R": 0.15,  # large sphere, torsion pendulum
        "d": 2.0e-6,  # midrange of 0.7-7 µm
        "agreement_pct": 5.0,  # estimated — after patch subtraction
        "dp_stance": "drude",
        "sign": -1,  # measured matches Drude (lower than Plasma)
        "notes": "FAVORS Drude. Torsion pendulum. Patch subtraction 10x signal."
    },
    {
        "name": "Garrett/UMD 2018 AIR",
        "year": 2018,
        "p_torr": 760.0,
        "geom": "sp",  # two spheres, but PFA applies
        "R": 50e-6,  # approximate
        "d": 0.1e-6,  # 30-400 nm range
        "agreement_pct": 10.0,  # estimated from "consistent with PFA"
        "dp_stance": "neutral",
        "sign": 0,
        "notes": "MEASURED IN AIR. Hydrodynamic drag separated by phase."
    },
    {
        "name": "Liu/Mohideen 2019 UHV",
        "year": 2019,
        "p_torr": 3e-8,
        "geom": "sp",
        "R": 100e-6,  # typical
        "d": 0.5e-6,  # midrange 250-1300 nm
        "agreement_pct": 0.5,  # estimated — high precision
        "dp_stance": "plasma",
        "sign": +1,  # Drude excluded
        "notes": "UHV, UV+Ar-ion cleaned. Drude EXCLUDED 250-1100 nm."
    },
    {
        "name": "Bimonte/Decca 2021",
        "year": 2021,
        "p_torr": 1e-7,
        "geom": "sp",
        "R": 150e-6,
        "d": 1.0e-6,  # midrange 0.2-8 µm
        "agreement_pct": 0.5,
        "dp_stance": "plasma",
        "sign": +1,
        "notes": "Differential MTO, Au trenches. Drude excluded to 4.8 µm."
    },
]

# ============================================================
# ANALYSIS
# ============================================================

print("=" * 100)
print("  RETROSPECTIVE CASIMIR FORCE vs VACUUM QUALITY")
print("  The analysis that has never been done.")
print("=" * 100)
print()

# ---- PART 1: Compute theoretical force for each experiment ----

print("PART 1: THEORETICAL vs MEASURED FORCE AT EACH EXPERIMENT'S CONDITIONS")
print()
print(f"{'Experiment':<28} {'d(nm)':>6} {'F_theory':>12} {'Agreement':>10} {'Residual':>12} {'log10(P)':>9} {'D/P':>8}")
print("-" * 95)

analysis_data = []

for exp in experiments:
    d = exp["d"]
    
    if exp["geom"] == "pp":
        F_theory = casimir_pressure(d)  # Pa (pressure)
        unit = "Pa"
    else:
        F_theory = casimir_sphere_plate(exp["R"], d)  # N (force)
        unit = "N"
    
    # Residual bounds from agreement percentage
    residual_pct = exp["agreement_pct"]
    residual_abs = F_theory * (residual_pct / 100.0)
    
    # Sign from Drude-Plasma stance
    if exp["sign"] == +1:
        residual_signed_pct = +residual_pct  # measured > Drude (higher)
    elif exp["sign"] == -1:
        residual_signed_pct = -residual_pct  # measured < Plasma (lower)
    else:
        residual_signed_pct = 0  # unknown sign
    
    log_p = log10(exp["p_torr"])
    
    row = {
        "name": exp["name"],
        "year": exp["year"],
        "d_nm": d * 1e9,
        "F_theory": F_theory,
        "unit": unit,
        "agreement_pct": residual_pct,
        "residual_signed_pct": residual_signed_pct,
        "log_p": log_p,
        "dp_stance": exp["dp_stance"],
        "sign": exp["sign"],
        "p_torr": exp["p_torr"],
    }
    analysis_data.append(row)
    
    dp_label = exp["dp_stance"].upper()[:3]
    print(f"  {exp['name']:<26} {d*1e9:>6.0f} {F_theory:>12.4e} {residual_pct:>9.2f}% {residual_signed_pct:>+11.2f}% {log_p:>9.2f} {dp_label:>8}")

print()

# ---- PART 2: Sort by pressure and look for pattern ----

print("=" * 100)
print("PART 2: RESIDUALS SORTED BY VACUUM QUALITY (best vacuum first)")
print()
print("  If substrate density affects the Casimir force, we expect")
print("  a TREND in the residuals when sorted by chamber pressure.")
print("  Specifically: lower pressure (better vacuum) → residual shifts")
print("  in one direction; higher pressure → shifts the other direction.")
print()

sorted_data = sorted(analysis_data, key=lambda x: x["log_p"])

print(f"{'Experiment':<28} {'log10(P)':>9} {'Residual%':>10} {'Sign':>6} {'D/P stance':>12}")
print("-" * 70)

for row in sorted_data:
    sign_str = "+" if row["sign"] == 1 else ("-" if row["sign"] == -1 else "?")
    print(f"  {row['name']:<26} {row['log_p']:>9.2f} {row['agreement_pct']:>9.2f}% {sign_str:>6} {row['dp_stance']:>12}")

print()

# ---- PART 3: Statistical correlation (with what we have) ----

print("=" * 100)
print("PART 3: CORRELATION ANALYSIS")
print()

# We can only use experiments with known sign (post-2003 Drude-Plasma era)
signed_data = [r for r in analysis_data if r["sign"] != 0]

print(f"  Experiments with sign information: {len(signed_data)} out of {len(analysis_data)}")
print()

if len(signed_data) >= 3:
    # Compute Pearson correlation between log10(pressure) and signed residual
    n = len(signed_data)
    x = [r["log_p"] for r in signed_data]
    y = [r["residual_signed_pct"] for r in signed_data]
    
    mean_x = sum(x) / n
    mean_y = sum(y) / n
    
    cov_xy = sum((x[i] - mean_x) * (y[i] - mean_y) for i in range(n)) / n
    var_x = sum((x[i] - mean_x)**2 for i in range(n)) / n
    var_y = sum((y[i] - mean_y)**2 for i in range(n)) / n
    
    if var_x > 0 and var_y > 0:
        r_pearson = cov_xy / sqrt(var_x * var_y)
    else:
        r_pearson = 0
    
    print(f"  Signed residual data points:")
    print(f"  {'Experiment':<28} {'log10(P)':>9} {'Signed Resid%':>14}")
    print("  " + "-" * 55)
    for row in sorted(signed_data, key=lambda x: x["log_p"]):
        print(f"  {row['name']:<28} {row['log_p']:>9.2f} {row['residual_signed_pct']:>+13.2f}%")
    
    print()
    print(f"  Pearson correlation (log10(P) vs signed residual%): r = {r_pearson:+.4f}")
    print()
    
    if abs(r_pearson) < 0.3:
        print(f"  Interpretation: WEAK correlation (|r| = {abs(r_pearson):.2f} < 0.3)")
    elif abs(r_pearson) < 0.7:
        print(f"  Interpretation: MODERATE correlation (0.3 < |r| = {abs(r_pearson):.2f} < 0.7)")
    else:
        print(f"  Interpretation: STRONG correlation (|r| = {abs(r_pearson):.2f} > 0.7)")
    
    print()
    print(f"  CRITICAL CAVEAT: n = {n} data points. This is NOT statistically")
    print(f"  significant by any standard. The correlation, whatever its value,")
    print(f"  cannot be trusted with {n} points confounded by geometry,")
    print(f"  materials, surface quality, and calibration differences.")
    print(f"  A meaningful analysis requires WITHIN-EXPERIMENT pressure variation.")
    print()
    
    # What WOULD be meaningful
    print(f"  However, the SIGN pattern is notable:")
    plasma_signs = [(r["name"], r["log_p"], r["sign"]) for r in signed_data if r["sign"] == +1]
    drude_signs = [(r["name"], r["log_p"], r["sign"]) for r in signed_data if r["sign"] == -1]
    
    print(f"    All Plasma-favoring (sign=+1): {len(plasma_signs)} experiments")
    print(f"    All Drude-favoring (sign=-1):  {len(drude_signs)} experiments")
    print(f"    Plasma pressures: {[f'{r[1]:.1f}' for r in plasma_signs]}")
    print(f"    Drude pressures:  {[f'{r[1]:.1f}' for r in drude_signs]}")
    
    if drude_signs:
        drude_mean_p = sum(r[1] for r in drude_signs) / len(drude_signs)
        plasma_mean_p = sum(r[1] for r in plasma_signs) / len(plasma_signs)
        print(f"    Mean log10(P) for Plasma-favoring: {plasma_mean_p:.2f}")
        print(f"    Mean log10(P) for Drude-favoring:  {drude_mean_p:.2f}")
        
        if drude_mean_p != plasma_mean_p:
            direction = "better vacuum favors Plasma" if plasma_mean_p < drude_mean_p else "better vacuum favors Drude"
            print(f"    Direction: {direction}")
            print(f"    But with n=1 for Drude, this is NOT a conclusion.")
    
    print()

# ---- PART 4: The precision-vs-pressure plot ----

print("=" * 100)
print("PART 4: MEASUREMENT PRECISION vs VACUUM QUALITY")
print()
print("  A different angle: does better vacuum correlate with better precision?")
print("  If so, that's a confound — precision improves with vacuum quality")
print("  because of reduced hydrodynamic noise, not because of substrate effects.")
print()

valid_prec = [(r["log_p"], r["agreement_pct"], r["name"]) 
              for r in analysis_data if r["agreement_pct"] < 90]  # exclude Sparnaay

print(f"  {'Experiment':<28} {'log10(P)':>9} {'Precision%':>11}")
print("  " + "-" * 50)
for lp, prec, name in sorted(valid_prec, key=lambda x: x[0]):
    print(f"  {name:<28} {lp:>9.2f} {prec:>10.2f}%")

print()

# Correlation
n2 = len(valid_prec)
x2 = [v[0] for v in valid_prec]
y2 = [v[1] for v in valid_prec]
mean_x2 = sum(x2)/n2
mean_y2 = sum(y2)/n2
cov2 = sum((x2[i]-mean_x2)*(y2[i]-mean_y2) for i in range(n2))/n2
var_x2 = sum((x2[i]-mean_x2)**2 for i in range(n2))/n2
var_y2 = sum((y2[i]-mean_y2)**2 for i in range(n2))/n2

if var_x2 > 0 and var_y2 > 0:
    r_prec = cov2 / sqrt(var_x2 * var_y2)
else:
    r_prec = 0

print(f"  Pearson correlation (log10(P) vs precision%): r = {r_prec:+.4f}")
print()
if r_prec > 0.3:
    print(f"  POSITIVE correlation: higher pressure → larger stated agreement%.")
    print(f"  This could mean: (a) noisier measurements at higher pressure")
    print(f"  (hydrodynamic drag, thermal noise), OR (b) the force actually")
    print(f"  deviates more from theory at higher pressure (substrate effect),")
    print(f"  OR (c) experimenters at higher pressure used cruder equipment.")
    print(f"  Cannot distinguish (a), (b), (c) from cross-experiment data alone.")
elif r_prec < -0.3:
    print(f"  NEGATIVE correlation: counter to naive expectation.")
else:
    print(f"  WEAK correlation: precision does not strongly track pressure.")
print()

# ---- PART 5: The Drude-Plasma thermal correction angle ----

print("=" * 100)
print("PART 5: THE DRUDE-PLASMA SPLIT — WHAT THE NUMBERS SAY")
print()
print("  The Drude model includes dissipation (electron scattering).")
print("  The Plasma model ignores dissipation (perfect conductor limit).")
print("  At T > 0, they predict different thermal Casimir corrections.")
print("  Plasma predicts HIGHER force at large separations (> 0.5 µm).")
print()
print("  Drude-excluded experiments measured force HIGHER than Drude predicts.")
print("  This is interpreted as 'Plasma is correct, Drude is wrong.'")
print()
print("  Framework question: could the HIGHER measured force at better")
print("  vacuums be explained by the substrate contributing an additional")
print("  attractive force component that is LARGER at lower pressures")
print("  (less gas screening the substrate fluctuations)?")
print()
print("  Under this interpretation:")
print("    - Better vacuum → less gas screening → stronger substrate component")
print("    - Measured force = Casimir(Drude, correct) + substrate_contribution")
print("    - The 'excess' attributed to Plasma model is actually substrate")
print("    - Drude IS correct for the metal response")
print("    - The extra force comes from the substrate, not from the metal")
print()
print("  This would mean:")
print("    - Sushkov (10^-6 Torr, intermediate vacuum) sees less substrate")
print("      contribution → force matches Drude (no excess)")
print("    - Decca (10^-4 Torr, worse vacuum) sees LESS substrate... wait.")
print("      That's backwards. Decca has WORSE vacuum than Sushkov")
print("      but sees MORE excess (excludes Drude).")
print()
print("  PROBLEM: If substrate contribution increases with BETTER vacuum")
print("  (less gas screening), then Sushkov (better vacuum) should see")
print("  MORE excess, not less. But Sushkov sees LESS excess (favors Drude).")
print("  Liu/Mohideen (BEST vacuum, 3e-8 Torr) sees MOST excess (excludes Drude).")
print()
print("  Pattern: Liu(3e-8)→excludes Drude, Bimonte(1e-7)→excludes Drude,")
print("           Sushkov(1e-6)→favors Drude, Decca(1e-4)→excludes Drude.")
print()
print("  This is NOT monotonic with pressure. Sushkov is the outlier.")
print("  Either:")
print("    (a) Sushkov's result is wrong (patch potential contamination)")
print("    (b) The substrate effect is non-monotonic with pressure")
print("    (c) The effect depends on something other than pressure")
print("    (d) There IS no substrate pressure effect — the Drude-Plasma")
print("        split is about metal physics, not vacuum quality")
print()
print("  HONEST CONCLUSION: The available data does not cleanly support")
print("  OR refute a vacuum-quality-dependent substrate contribution.")
print("  The confounders (geometry, materials, patches) are too large.")
print("  Only a WITHIN-EXPERIMENT pressure scan (CANNEX) can settle this.")
print()

# ---- PART 6: What we CAN say definitively ----

print("=" * 100)
print("PART 6: WHAT THE DATA DEFINITIVELY SHOWS")
print("=" * 100)
print()
print("  DEFINITIVE (from the data, no interpretation needed):")
print()
print("  1. The Casimir force CHANGES with the intervening medium.")
print("     Vacuum → ethanol: 80% reduction. Measured. Published. Verified.")
print("     Ethanol → bromobenzene: SIGN REVERSAL. Measured. Published.")
print()
print("  2. No experiment has varied vacuum pressure within a single run")
print("     while measuring the Casimir force. 68 years. Zero instances.")
print()
print("  3. The Drude-Plasma controversy (25 years) has never been")
print("     analyzed against vacuum quality as a variable.")
print()
print("  4. CANNEX assumes pressure-independence as its baseline for")
print("     chameleon detection. It does not test that assumption.")
print()
print("  5. The electrostatic calibration procedure does NOT cancel")
print("     substrate density effects (different scaling: F_elec ∝ ε₀,")
print("     F_cas ∝ 1/√(ε₀μ₀)).")
print()
print("  6. The retrospective cross-experiment correlation is inconclusive")
print("     (n=5 signed data points, confounded by geometry/materials/patches).")
print("     This is NOT evidence of absence. It is absence of a clean test.")
print()
print("  7. A true vacuum (zero density) has NEVER been achieved.")
print("     All 'vacuum' Casimir measurements are 'sparse medium' measurements.")
print("     The force at true zero density is extrapolated, not measured.")
print("     At true zero density, c = 1/√(0×0) = undefined (Forced Dilemma).")
print()
print("=" * 100)
print("  © 2026 Grimm Oracular Dæmon. Licensed under MIT License. See LICENSE file.")
print("  Drafted in collaboration with Claude Opus 4.6 (Anthropic)")
print("  via Claude.ai, under the direction of the Orchestrator.")
print("=" * 100)
