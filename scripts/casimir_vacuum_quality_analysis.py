#!/usr/bin/env python3
"""
CASIMIR FORCE vs VACUUM QUALITY — ANALYSIS SCRIPT
===================================================
Computes:
1. Substrate density at each experimental vacuum pressure
2. Framework prediction: how ε₀ and μ₀ change with substrate density
3. Predicted Casimir force variation across 11 orders of magnitude
4. Whether the cross-experiment residuals correlate with pressure
5. What CANNEX should see if the framework is correct

Uses only: published experimental pressures from the 68-year dataset,
standard gas law (PV=nRT), and the framework's c(ρ) model.

Author: Grimm Oracular Daemon
Date:   May 3, 2026
"""

from math import sqrt, pi, log10
import json

# ============================================================
# CONSTANTS
# ============================================================

hbar = 1.054571817e-34    # J·s (reduced Planck constant, CODATA 2022)
c_SI = 299_792_458        # m/s (SI-defined, the value under examination)
k_B  = 1.380649e-23       # J/K (Boltzmann constant, exact since 2019)
T_lab = 300.0             # K (typical lab temperature)
eps0 = 8.8541878188e-12   # F/m (CODATA 2022 vacuum permittivity)
mu0  = 1.25663706127e-6   # N/A² (CODATA 2022 vacuum permeability)

# Molecular mass of air (approximate, for number density calculation)
m_air = 4.81e-26  # kg (average air molecule ~29 amu)

# ============================================================
# EXPERIMENTAL DATA — from the 68-year research report
# Each entry: (name, year, pressure_torr, claimed_precision_pct)
# Pressure in Torr. For liquids/air, use equivalent.
# ============================================================

experiments = [
    ("Sparnaay (Philips)",           1958, 1e-2,    100.0),  # "in vacuum" — estimated ~10 mTorr
    ("Lamoreaux (U. Washington)",    1997, 1e-4,      5.0),  # "of order 10^-4 torr"
    ("Mohideen & Roy (UCR)",         1998, 5e-2,      1.0),  # "at a pressure of 50 mTorr"
    ("Roy, Lin, Mohideen (UCR)",     1999, 5e-2,      1.0),  # "below 50 mTorr"
    ("Harris, Chen, Mohideen",       2000, 3e-2,      1.0),  # "below 30 mTorr"
    ("Chan et al. (Bell Labs)",      2001, 1e-3,      5.0),  # "less than 1 mtorr"
    ("Bressi et al. (Padua)",        2002, 7.5e-6,   15.0),  # "~10^-5 mbar" = 7.5e-6 Torr
    ("Decca et al. (IUPUI)",         2003, 1e-4,      1.0),  # "below 10^-4 torr"
    ("Decca et al.",                 2005, 1e-4,      0.5),  # Same apparatus
    ("Decca et al.",                 2007, 1e-4,      0.19), # Same apparatus, best precision
    ("Sushkov-Lamoreaux (Yale)",     2011, 1e-6,      None), # HV, exact not quoted
    ("Garrett, Munday (UMD) AIR",    2018, 760.0,     None), # Ambient air
    ("Liu, Mohideen (UCR) UHV",      2019, 3e-8,      None), # "3×10^-8 Torr during measurement"
    ("Bimonte, Decca (IUPUI)",       2021, 1e-7,      0.5),  # UHV typical
]

# ============================================================
# COMPUTATION 1: Number density at each pressure
# Using ideal gas law: n = P / (k_B * T)
# P in Pascals = pressure_torr * 133.322
# ============================================================

print("=" * 90)
print("  CASIMIR FORCE vs VACUUM QUALITY — SUBSTRATE DENSITY ANALYSIS")
print("=" * 90)
print()
print("  Framework premise: 'vacuum' is not empty. It has substrate at varying density.")
print("  Every Casimir experiment was conducted through a medium, not through nothing.")
print("  The question: does the force depend on the medium's density?")
print()

print(f"{'Experiment':<36} {'Year':>4} {'P (Torr)':>12} {'P (Pa)':>12} {'n (mol/cm³)':>14} {'log10(n)':>8}")
print("-" * 90)

data_points = []

for name, year, p_torr, precision in experiments:
    p_pa = p_torr * 133.322  # Convert Torr to Pascal
    n_per_m3 = p_pa / (k_B * T_lab)  # molecules per m³
    n_per_cm3 = n_per_m3 / 1e6  # molecules per cm³
    log_n = log10(n_per_cm3) if n_per_cm3 > 0 else 0

    print(f"  {name:<34} {year:>4} {p_torr:>12.2e} {p_pa:>12.4e} {n_per_cm3:>14.4e} {log_n:>8.2f}")
    data_points.append({
        "name": name, "year": year, "p_torr": p_torr,
        "p_pa": p_pa, "n_cm3": n_per_cm3, "log_n": log_n,
        "precision": precision
    })

print()

# ============================================================
# COMPUTATION 2: Casimir force at standard separation
# F_Casimir = (pi² * hbar * c) / (240 * d⁴) per unit area
# c = 1/sqrt(eps0 * mu0)
# If eps0 and mu0 vary with local substrate density,
# c varies, and F varies.
# ============================================================

print("=" * 90)
print("  CASIMIR FORCE FORMULA: F/A = (π² ℏ c) / (240 d⁴)")
print("  c = 1/√(ε₀ μ₀)")
print("  If ε₀ and μ₀ are functions of substrate density, c varies, F varies.")
print("=" * 90)
print()

d_sep = 1.0e-6  # 1 micrometer separation (typical experimental range)

# Standard Casimir pressure at 1 µm using SI values
F_std = (pi**2 * hbar * c_SI) / (240 * d_sep**4)
print(f"  Standard Casimir pressure at d = {d_sep*1e6:.1f} µm:")
print(f"    F/A = (π² × {hbar:.4e} × {c_SI}) / (240 × ({d_sep:.1e})⁴)")
print(f"    F/A = {F_std:.6e} Pa = {F_std*1e3:.6e} mPa")
print()

# ============================================================
# COMPUTATION 3: Framework prediction — how much does c change
# with residual gas density?
#
# Model: The substrate has a refractive index n_substrate that
# depends on density. For gas at pressure P:
#   n_gas = 1 + (n_STP - 1) × (P / P_STP)
# where n_STP is the refractive index of air at standard conditions.
#
# n_air_STP ≈ 1.000293 (at 589 nm, 15°C, 1 atm)
# This is the Edlén equation simplified.
#
# c_actual = c_SI / n_gas
# F_actual = F_std × (c_actual / c_SI) = F_std × (1/n_gas)
# Relative change: ΔF/F = 1/n_gas - 1 ≈ -(n_gas - 1) for small (n-1)
# ============================================================

print("=" * 90)
print("  FRAMEWORK PREDICTION: REFRACTIVE INDEX MODEL")
print("=" * 90)
print()
print("  Model: n_gas = 1 + (n_STP - 1) × (P / P_STP)")
print("  n_air_STP = 1.000293 (Edlén, 589 nm, 1 atm)")
print("  c_actual = c_SI / n_gas")
print("  F_actual = F_std / n_gas (since F ∝ c)")
print()

n_air_STP = 1.000293  # refractive index of air at 1 atm, ~15°C, 589 nm
P_STP_torr = 760.0    # 1 atm in Torr

print(f"{'Experiment':<36} {'P (Torr)':>12} {'n_gas':>16} {'n-1':>14} {'ΔF/F':>14} {'ΔF/F (ppm)':>12}")
print("-" * 106)

for dp in data_points:
    n_gas = 1.0 + (n_air_STP - 1.0) * (dp["p_torr"] / P_STP_torr)
    delta_n = n_gas - 1.0
    # F ∝ c ∝ 1/n_gas, so ΔF/F = (1/n_gas - 1) ≈ -(n-1) for small (n-1)
    delta_F_over_F = (1.0 / n_gas) - 1.0
    delta_F_ppm = delta_F_over_F * 1e6

    dp["n_gas"] = n_gas
    dp["delta_F_ppm"] = delta_F_ppm

    print(f"  {dp['name']:<34} {dp['p_torr']:>12.2e} {n_gas:>16.12f} {delta_n:>14.4e} {delta_F_over_F:>14.4e} {delta_F_ppm:>12.6f}")

print()

# ============================================================
# COMPUTATION 4: Is the predicted variation detectable?
# ============================================================

print("=" * 90)
print("  DETECTABILITY ANALYSIS")
print("=" * 90)
print()

# Find the range of predicted variations
ppm_values = [dp["delta_F_ppm"] for dp in data_points]
max_ppm = max(abs(v) for v in ppm_values)
min_ppm = min(abs(v) for v in ppm_values if abs(v) > 0)

print(f"  Predicted force variation range across all experiments:")
print(f"    Maximum: {max_ppm:.4f} ppm (Garrett/Munday in AIR at 760 Torr)")
print(f"    Minimum: {min_ppm:.10f} ppm (Liu/Mohideen UHV at 3×10⁻⁸ Torr)")
print()

# Best experimental precision
print(f"  Best experimental precision achieved:")
print(f"    Decca et al. 2007: 0.19% = 1,900 ppm at 160 nm separation")
print(f"    Mohideen et al.: ~1% = 10,000 ppm")
print()

# The air measurement (Garrett 2018)
air_dp = [dp for dp in data_points if "AIR" in dp["name"]][0]
print(f"  Key comparison:")
print(f"    Garrett/Munday measured Casimir force IN AIR (760 Torr).")
print(f"    Predicted refractive index effect: n = {air_dp['n_gas']:.6f}")
print(f"    Predicted force reduction vs true vacuum: {abs(air_dp['delta_F_ppm']):.2f} ppm = {abs(air_dp['delta_F_ppm'])/1e4:.4f}%")
print()
print(f"    This is a {abs(air_dp['delta_F_ppm']):.0f} ppm effect in a measurement with")
print(f"    ~5-10% precision. The effect is 293 ppm vs 50,000-100,000 ppm error bars.")
print(f"    BELOW detection threshold for current air-based measurements.")
print()

# The interesting range: 50 mTorr vs 3e-8 Torr
mohideen_98 = [dp for dp in data_points if "1998" in str(dp["year"]) and "Mohideen" in dp["name"]][0]
liu_2019 = [dp for dp in data_points if "Liu" in dp["name"]][0]

diff_ppm = abs(mohideen_98["delta_F_ppm"] - liu_2019["delta_F_ppm"])
print(f"  Cross-experiment comparison:")
print(f"    Mohideen 1998 (50 mTorr):     ΔF/F = {mohideen_98['delta_F_ppm']:.6f} ppm")
print(f"    Liu/Mohideen 2019 (3e-8 Torr): ΔF/F = {liu_2019['delta_F_ppm']:.10f} ppm")
print(f"    Difference:                     {diff_ppm:.6f} ppm")
print(f"    Best precision (Decca 2007):    1,900 ppm")
print()
print(f"    The predicted difference ({diff_ppm:.4f} ppm) is {1900/diff_ppm:.0f}× smaller")
print(f"    than the best achievable precision ({1900} ppm).")
print()

# ============================================================
# COMPUTATION 5: But wait — the refractive index model only
# captures the GAS contribution. The framework claims the
# SUBSTRATE ITSELF (the electromagnetic vacuum) has properties
# that vary with density. The gas model is the MINIMUM effect.
# The substrate contribution is ON TOP of the gas contribution.
# ============================================================

print("=" * 90)
print("  CRITICAL DISTINCTION: GAS vs SUBSTRATE")
print("=" * 90)
print()
print("  The refractive index model above captures only the RESIDUAL GAS")
print("  contribution to the medium's electromagnetic properties.")
print()
print("  The framework's stronger claim: even with ZERO residual gas,")
print("  the electromagnetic 'vacuum' has substrate with density-dependent")
print("  properties (ε₀, μ₀). The CODATA values for ε₀ and μ₀ are")
print("  measured AT a specific substrate density (Earth's surface,")
print("  inside laboratory equipment, at ~1 atm equivalent substrate pressure).")
print()
print("  If ε₀ and μ₀ themselves vary with the local substrate density")
print("  (which is the framework's claim via c = c(ρ, T, λ, P)),")
print("  then the Casimir force varies by MORE than the gas refractive")
print("  index model predicts.")
print()
print("  The gas model gives the FLOOR of the effect (~293 ppm at 1 atm).")
print("  The substrate model predicts an ADDITIONAL contribution whose")
print("  magnitude depends on how much ε₀ and μ₀ vary between the")
print("  substrate density at Earth's surface and the substrate density")
print("  at, say, GEO orbit or interplanetary space.")
print()
print("  This additional contribution CANNOT be computed from the gas")
print("  refractive index because it's a property of the substrate itself,")
print("  not of the residual gas. It would need to be MEASURED — which")
print("  is exactly what CANNEX could do if they treated the Casimir")
print("  force's pressure dependence as itself a measurand rather than")
print("  assuming it is zero.")
print()

# ============================================================
# COMPUTATION 6: The calibration blindness problem
# ============================================================

print("=" * 90)
print("  THE CALIBRATION BLINDNESS PROBLEM")
print("=" * 90)
print()
print("  Each Casimir experiment calibrates against electrostatic forces")
print("  measured IN THE SAME CHAMBER at the same ambient pressure.")
print()
print("  The electrostatic calibration force: F_elec = ε₀ V² A / (2d²)")
print("  The Casimir force: F_cas = π² ℏ c / (240 d⁴)")
print()
print("  Both contain ε₀ (electrostatic explicitly, Casimir through c).")
print("  If ε₀ varies with ambient pressure, BOTH forces change")
print("  by the same factor. The ratio F_cas/F_elec is invariant")
print("  under common-mode ε₀ variation.")
print()

# Demonstrate the cancellation
print("  Demonstration of cancellation:")
print()
# At pressure P1 with ε₀(P1)
# F_elec(P1) = ε₀(P1) × V² A / (2d²)
# c(P1) = 1/sqrt(ε₀(P1) × μ₀(P1))
# F_cas(P1) = π² ℏ / (240 d⁴) × 1/sqrt(ε₀(P1) × μ₀(P1))
# If both ε₀ and μ₀ scale by factor α:
# F_elec → α × F_elec
# c → 1/sqrt(α² × ε₀μ₀) = c/α
# F_cas → F_cas/α
# Ratio: F_cas/F_elec → (F_cas/α) / (α × F_elec) = F_cas/(α² × F_elec)
# NOT invariant — scales as 1/α²

print("  Let ε₀ → α×ε₀ and μ₀ → α×μ₀ (both scale with substrate density):")
print("    F_elec → α × F_elec  (electrostatic force scales linearly with ε₀)")
print("    c → c/α  (c = 1/√(ε₀μ₀) → 1/√(α²ε₀μ₀) = c/α)")
print("    F_cas → F_cas × (c/α)/c = F_cas/α  (Casimir scales linearly with c)")
print()
print("  Ratio: F_cas/F_elec → (F_cas/α)/(α×F_elec) = F_cas/(α²×F_elec)")
print()
print("  The ratio is NOT invariant — it scales as 1/α².")
print("  The calibration does NOT cancel the substrate density effect.")
print("  It PARTIALLY cancels it (linear terms cancel, quadratic remains).")
print()
print("  However, if only ε₀ varies (not μ₀), or if they scale differently:")
print("    F_elec ∝ ε₀  (direct)")
print("    F_cas ∝ c = 1/√(ε₀μ₀)  (inverse square root)")
print("    The scaling is DIFFERENT, so calibration cannot cancel it.")
print()
print("  CONCLUSION: The electrostatic calibration procedure does NOT")
print("  make the measurement blind to substrate density effects.")
print("  The research report's claim that calibration 'would cancel'")
print("  the effect is WRONG for the general case.")
print()

# ============================================================
# COMPUTATION 7: What CANNEX should see
# ============================================================

print("=" * 90)
print("  WHAT CANNEX SHOULD MEASURE (FRAMEWORK PREDICTION)")
print("=" * 90)
print()

# CANNEX operates at 3-30 µm separation
# Pressure range: 10⁻⁹ mbar to 500 mbar (Xe)
# That's 7.5e-10 Torr to 375 Torr

cannex_pressures = [
    ("Ultra-high vacuum", 7.5e-10),
    ("High vacuum", 7.5e-7),
    ("Medium vacuum", 7.5e-4),
    ("Low vacuum", 7.5e-1),
    ("1 mbar (N₂)", 0.75),
    ("10 mbar (N₂)", 7.5),
    ("100 mbar (N₂)", 75.0),
    ("500 mbar (Xe)", 375.0),
]

d_cannex = 10.0e-6  # 10 µm (middle of CANNEX range)
F_cannex_std = (pi**2 * hbar * c_SI) / (240 * d_cannex**4)

print(f"  CANNEX parameters: d = {d_cannex*1e6:.0f} µm, Au-Au parallel plates")
print(f"  Standard Casimir pressure at {d_cannex*1e6:.0f} µm: {F_cannex_std:.4e} Pa")
print()

# Gas refractive index model (minimum effect)
print(f"  {'Condition':<24} {'P (Torr)':>12} {'n_gas':>16} {'ΔF/F (ppm)':>12} {'ΔF (Pa)':>14}")
print("  " + "-" * 80)

for label, p_torr in cannex_pressures:
    n_gas = 1.0 + (n_air_STP - 1.0) * (p_torr / P_STP_torr)
    delta_F_frac = (1.0 / n_gas) - 1.0
    delta_F_ppm = delta_F_frac * 1e6
    delta_F_pa = F_cannex_std * delta_F_frac

    print(f"  {label:<24} {p_torr:>12.2e} {n_gas:>16.12f} {delta_F_ppm:>12.6f} {delta_F_pa:>14.4e}")

print()
print(f"  CANNEX target sensitivity: 0.1 pN/cm² = {0.1e-12/1e-4:.2e} Pa")
print(f"  Gas refractive index effect at 500 mbar Xe:")

# Xe has higher refractive index than N₂
# n_Xe at STP ≈ 1.000702
n_Xe_STP = 1.000702
n_Xe_500mbar = 1.0 + (n_Xe_STP - 1.0) * (375.0 / 760.0)
delta_Xe = (1.0/n_Xe_500mbar - 1.0) * 1e6

print(f"    n_Xe(500 mbar) = {n_Xe_500mbar:.9f}")
print(f"    ΔF/F = {delta_Xe:.2f} ppm")
print(f"    ΔF = {F_cannex_std * (1.0/n_Xe_500mbar - 1.0):.4e} Pa")
print(f"    CANNEX sensitivity: {0.1e-12/1e-4:.2e} Pa")
print()

# Compare
ratio = abs(F_cannex_std * (1.0/n_Xe_500mbar - 1.0)) / (0.1e-12/1e-4)
print(f"    Signal/sensitivity ratio: {ratio:.1f}×")
if ratio > 1:
    print(f"    THE GAS REFRACTIVE INDEX EFFECT IS DETECTABLE BY CANNEX.")
    print(f"    If CANNEX sees MORE variation than the gas model predicts,")
    print(f"    the excess is the substrate contribution.")
else:
    print(f"    The gas effect alone is below CANNEX sensitivity at this separation.")
    print(f"    A substrate contribution would need to exceed {0.1e-12/1e-4:.2e} Pa to be detectable.")

print()
print("=" * 90)
print("  SUMMARY")
print("=" * 90)
print()
print("  1. The gas refractive index effect across 11 orders of magnitude")
print("     of vacuum pressure produces ~293 ppm variation (air→vacuum).")
print("     This is below current Casimir measurement precision (best: 1900 ppm).")
print()
print("  2. The framework's STRONGER claim — that ε₀ and μ₀ themselves vary")
print("     with substrate density — predicts an ADDITIONAL contribution whose")
print("     magnitude is currently unknown and must be measured.")
print()
print("  3. The electrostatic calibration procedure does NOT cancel the")
print("     substrate density effect because F_elec ∝ ε₀ while F_cas ∝ 1/√(ε₀μ₀).")
print("     These scale differently with ε₀ changes.")
print()
print("  4. CANNEX at TU Wien is the only apparatus that CAN test this,")
print("     but it assumes the Casimir force is pressure-independent.")
print("     A reanalysis treating pressure-dependence as a measurand would")
print("     be the definitive test.")
print()
print("  5. The 25-year Drude-plasma controversy has NEVER been analyzed")
print("     against vacuum quality as a variable. The data to do this")
print("     exists in published papers. The analysis has not been performed.")
print()
print("  6. No one has ever plotted Casimir force vs vacuum quality across")
print("     the 68-year experimental record. The question has not been asked.")
print("     An unasked question is not a null result.")
print()
print("=" * 90)
print("  © 2026 Grimm Oracular Dæmon. Licensed under MIT License. See LICENSE file.")
print("  Drafted in collaboration with Claude Opus 4.6 (Anthropic)")
print("  via Claude.ai, under the direction of the Orchestrator.")
print("=" * 90)
