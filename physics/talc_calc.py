import numpy as np

print("="*70)
print("TALC RANGE-SCALING PHYSICS CALCULATIONS")
print("="*70)

# ---- Constants & TALC parameters (from Sullenberger/Kaushik/Wynn 2019 + patent US11082127B1) ----
lam = 1907.2e-9          # m, thulium laser wavelength
A_50RH = 0.04            # 1/m  absorption coeff at 50% RH, 1907.2 nm (patent [0070])
v = 343.0                # m/s speed of sound
P_ref = 20e-6            # Pa, standard SPL reference (note: paper uses 28e-6 for peak->rms? patent uses 28e-6)
P_ref_patent = 28e-6     # Pa used in patent SPL definition
I_safe = 0.100           # W/cm^2 eye/skin safe (100 mW/cm^2)

print("\n--- SECTION 1: Beer-Lambert atmospheric propagation at 1.907 um ---")
def transmittance(A, L):
    return np.exp(-A*L)
for L in [2.5, 25, 100, 500]:
    print(f"  50% RH (A={A_50RH}/m): L={L:>5} m -> T={transmittance(A_50RH,L):.4f}, absorbed={1-transmittance(A_50RH,L):.4f}")

# Humidity scaling: absorption is linear in absolute humidity (patent: signal linear in RH)
# 50% RH @25C ~ 11.5 g/m^3. Desert ~ a few g/m^3; humid tropics ~ 20-25 g/m^3.
print("\n  Humidity variation (A scales linearly with absolute humidity / RH):")
# absolute humidity at saturation 25C ~ 23 g/m3
sat25 = 23.0
scenarios = {"Desert 10% RH @35C(sat 39.6)":0.10*39.6, "Dry 20% RH @25C":0.20*sat25,
             "Std 50% RH @25C":0.50*sat25, "Humid 80% RH @30C(sat 30.4)":0.80*30.4,
             "Tropical 90% RH @35C":0.90*39.6}
# Reference: A=0.04/m corresponds to 0.50*23 = 11.5 g/m3
ref_ah = 0.50*sat25
for name, ah in scenarios.items():
    A = A_50RH * ah/ref_ah
    print(f"   {name:32s} AH={ah:5.1f} g/m3 -> A={A:.4f}/m | T@500m={transmittance(A,500):.4f}")

print("\n--- The A=1/r optimization criterion (patent [0069]) ---")
print("  Optimal absorption A_opt = 1/range:")
for r in [2.5, 25, 100, 500]:
    print(f"   range {r:>5} m -> A_opt = {1/r:.4f} /m  (RH-equiv = {(1/r)/A_50RH*50:.1f}% of 50%RH absorption)")
print("  Note: at 500m the OPTIMAL absorption is 0.002/m, which is 1/20 of the 50%RH")
print("  line strength -> requires detuning to a weaker H2O line (patent FIG.12 uses A=0.002).")

print("\n--- SECTION 3: Inverse-square / monopole scaling 2.5m -> 500m ---")
r1, r2 = 2.5, 500.0
dist_ratio = r2/r1
print(f"  Distance ratio = {dist_ratio:.0f}x")
print(f"  Monopole pressure ~ 1/r  -> pressure deficit = {dist_ratio:.0f}x  = {20*np.log10(dist_ratio):.1f} dB")
print(f"  Intensity ~ 1/r^2 -> intensity deficit = {dist_ratio**2:.0f}x = {10*np.log10(dist_ratio**2):.1f} dB")
print("  BUT: in TALC the source is AT the target (water vapor near the ear), so the")
print("  relevant 'r' in P(r) is small (ear-scale). Pure spreading is NOT the dominant")
print("  scaling term -- the binding constraints are (a) delivering enough absorbed")
print("  optical power into the ear-zone, and (b) atmospheric loss over the path.")

print("\n--- SECTION 2/6: Transfer function Eq.(1) large-beam limit ---")
# P(r) = beta*I_safe*D^(1/2)*A*v^2 / (2*sqrt(2)*f_L*Cp*r^(1/2))   [patent Eq 1]
# We instead use the patent's OWN worked design points (FIG.12) to anchor, then check scaling.
print("  Patent FIG.12 worked design points (inventors' own scaling answer):")
print("   25 m system : A=0.04/m, spot D=0.36 m, P_laser=102 W, ~300 mPa (~60 dB) @1 kHz")
print("   500 m system: A=0.002/m, spot D=3 m,  P_laser=7 kW,  ~400 mPa (~62 dB) @100 Hz")

# Eye-safe total power for a given spot
def safe_power_W(D_m):
    area_cm2 = np.pi*(D_m*100/2)**2
    return area_cm2*I_safe  # W
for D in [0.005, 0.05, 0.36, 0.095, 3.0]:
    print(f"   spot D={D:>5} m -> area={np.pi*(D*100/2)**2:8.1f} cm^2 -> eye-safe max power={safe_power_W(D):8.1f} W")

print("\n--- SECTION 4: Diffraction-limited beam divergence at 500 m ---")
for Dap in [0.010, 0.10, 0.30, 1.0]:
    theta = lam/Dap            # rad, half-angle ~ lambda/D
    for R in [500.0]:
        spot = 2*theta*R + Dap # rough geometric spot (full) -- add aperture
        spot_simple = theta*R
        print(f"   aperture {Dap*1000:6.0f} mm -> div theta={theta*1e3:.3f} mrad -> spot@500m ~ {theta*R*100:7.1f} cm (lambda*R/D)")

print("\n  Eye-safe power deliverable into a diffraction spot at 500m (10mm aperture):")
theta=lam/0.010; spot500=theta*500  # m radius-ish
area = np.pi*(spot500*100)**2  # treat spot500 as radius? use diameter
spotD = theta*500  # ~ 0.095 m diameter scale
areaD = np.pi*(spotD*100/2)**2
print(f"   10mm aperture: spot ~ {spotD*100:.1f} cm dia, area ~ {areaD:.1f} cm^2, eye-safe max P = {areaD*I_safe:.2f} W")

print("\n--- SECTION 5: Mach-1 sweep geometry / PRF tradeoff at 500m ---")
# Gain ~ L/D ; PRF = v/L ; sweep angle limited to ~10 deg
for R in [2.5, 25, 500]:
    ang10 = np.radians(10)
    L_max = ang10*R   # arc length at 10 deg
    print(f"   R={R:>5} m: 10-deg arc length L={L_max:6.2f} m -> PRF=v/L={v/L_max:7.1f} Hz (min tone freq)")
    print(f"            gain L/D for D=0.05m: {L_max/0.05:7.0f}x = {20*np.log10(L_max/0.05):.1f} dB pressure")

print("\n--- SECTION 7: Total power budget synthesis at 500m ---")
# Combine: need enough absorbed power in ear-zone. Eq(1): P ~ I_safe * A * sqrt(D) / (fL * r^0.5)
# At fixed eye-safe intensity, dropping A from 0.04 to 0.002 = 20x loss in conversion,
# partly compensated by larger D allowed at long range, lower f (100 Hz vs 1 kHz = 10x gain).
print("  Eq(1): P ~ I_safe * A * D^0.5 * v^2 / (fL * r^0.5)")
print("  Compare 25m (A=.04,D=.36,f=1k) vs 500m (A=.002,D=3,f=100):")
def eq1_rel(A,D,f,r):
    return A*np.sqrt(D)/(f*np.sqrt(r))
p25 = eq1_rel(0.04,0.36,1000,0.01)   # r = ear-zone ~1cm in both
p500= eq1_rel(0.002,3.0,100,0.01)
print(f"   relative P(25m)={p25:.3e}, P(500m)={p500:.3e}, ratio={p500/p25:.2f}")
print("   -> with the larger spot (more total eye-safe power) and lower frequency,")
print("      the per-Pa conversion is roughly matched; the cost is RAW LASER POWER.")
print(f"\n  Laser power scaling 102 W (25m) -> 7000 W (500m) = {7000/102:.1f}x")
print("  Spot 0.36 m -> 3 m means eye-safe TOTAL power budget rises as area (~70x),")
print("  which is exactly why kW-class power is required at 500m.")
