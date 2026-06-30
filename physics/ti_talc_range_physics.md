# TALC Range Scaling: Atmospheric Physics, Beam Divergence, and Power Requirements at 500 m

## Executive Summary

Scaling MIT Lincoln Laboratory's Targeted Acoustic Laser Communication (TALC) system from its demonstrated ~2.5 m range to the stated 100–500 m goal is **a solvable engineering problem, not a fundamental physics wall — but the cost is severe and concentrated almost entirely in raw laser power**. The single most authoritative data point on this question is the inventors' own patent, which works out the 500 m design explicitly: it requires a **~7 kW** thulium laser illuminating a **~3 m** spot through air detuned to an absorption coefficient of **0.002 m⁻¹**, producing ~400 mPa (~62 dB SPL) at a 100 Hz modulation frequency ([US Patent 11,082,127 B1 / US2021/0217402A1, FIG. 12](https://patents.google.com/patent/US20210217402A1/en)). For comparison, the same patent's 25 m design needs ~102 W, and the published 2.5 m demonstration used only ~400 mW ([Sullenberger, Kaushik & Wynn, Optics Letters 44(3), 622–625, 2019](https://opg.optica.org/abstract.cfm?URI=ol-44-3-622); [MIT Lincoln Laboratory, TALC technology page](https://www.ll.mit.edu/partner-us/available-technologies/targeted-acoustic-laser-communication-talc)).

The physics that drives this is a **double penalty from atmospheric absorption**. Absorption plays two opposing roles: it is what converts light into sound near the ear (more absorption → louder local sound), but it also attenuates the beam over the path (more absorption → less light arrives). The optimum is \(A \approx 1/r\), so the optimal absorption coefficient *falls* from ~0.4 m⁻¹ at 2.5 m to ~0.002 m⁻¹ at 500 m — a 200× reduction. Because acoustic pressure is directly proportional to absorption, this 200× drop in conversion efficiency must be bought back with vastly more optical power, larger spots (which raise the eye-safe power ceiling), and lower modulation frequencies. The task brief's "40,000× more acoustic power from inverse-square spreading" framing is **not** the operative scaling law for TALC, because the acoustic source sits *at* the target's ear, not at the transmitter; the true binding constraints are atmospheric path loss and the absorption-vs-conversion tradeoff.

The most fragile element under scaling is **not** power but the **Mach-1 swept-beam ("dynamic photoacoustic") gain mechanism**. Its coherent amplification scales as arc-length/spot-diameter (L/D), and the pulse-repetition frequency that sets the lowest audible tone is \(\text{PRF} = v/L\). At 500 m, the ~10° practical sweep limit produces an ~87 m arc, driving the single-beam PRF down to ~4 Hz — well below the audible band. Restoring audio-band tones at 500 m therefore requires multi-beam architectures (the patent's Haas-effect array) rather than a single swept beam.

---

## 1. Atmospheric Propagation at 1.907 µm

### Absorption coefficient under standard conditions

TALC uses a thulium fiber laser at **1907.2 nm**, deliberately tuned to a water-vapor absorption line ([MIT Lincoln Laboratory](https://www.ll.mit.edu/partner-us/available-technologies/targeted-acoustic-laser-communication-talc)). The inventors state directly that under **50% relative humidity** conditions the optical absorption of this laser line is **A = 0.04 m⁻¹**, with a corresponding "optimal" system range of 25 m ([US Patent US2021/0217402A1, ¶0070](https://patents.google.com/patent/US20210217402A1/en)). The 1.87–1.9 µm water band is one of several strong near-IR H₂O features, and published atmospheric absorption coefficients in these bands are of order 0.1–1 m⁻¹ at surface humidity levels ([Wikipedia, Electromagnetic absorption by water](https://en.wikipedia.org/wiki/Electromagnetic_absorption_by_water); [PMC: Absorption coefficient of water vapor across atmospheric bands](https://pmc.ncbi.nlm.nih.gov/articles/PMC6351392/)). The exact value of 0.04 m⁻¹ reflects the specific narrow line the thulium laser is parked on, which is weaker than the band peak — this is by design.

### Beer-Lambert calculation at 500 m

The Beer-Lambert law gives transmitted fraction \(T = e^{-A L}\). At the **50% RH line strength (A = 0.04 m⁻¹)**:

| Path length L | Transmittance T = e^(−AL) | Fraction absorbed |
|---|---|---|
| 2.5 m | 0.905 | 9.5% |
| 25 m | 0.368 | 63.2% |
| 100 m | 0.018 | 98.2% |
| 500 m | ~2 × 10⁻⁹ | ~100% |

At 500 m on the strong (0.04 m⁻¹) line, **essentially 100% of the beam is absorbed long before reaching the target** — the optical depth is AL = 20. This is precisely why a 500 m system **cannot** use the same absorption line as the 2.5 m demo. The design must detune to a far weaker H₂O line.

### The A = 1/r optimization criterion

The inventors formalize the tradeoff: absorption "attenuates the optical energy as it propagates to the receiver … but is also directly proportional to the acoustic signal near the receiver," and "a balance between these two constraints occurs when the absorption is the reciprocal of the range, A = 1/r" ([US Patent ¶0069](https://patents.google.com/patent/US20210217402A1/en)).

| Target range | Optimal absorption A = 1/r | Fraction of the 50%-RH line strength |
|---|---|---|
| 2.5 m | 0.40 m⁻¹ | 1000% (needs a *stronger* line / higher RH) |
| 25 m | 0.040 m⁻¹ | 100% (the demonstrated line at 50% RH) |
| 100 m | 0.010 m⁻¹ | 25% |
| 500 m | **0.002 m⁻¹** | **5%** |

The patent's 500 m design uses exactly **A = 0.002 m⁻¹** ([FIG. 12](https://patents.google.com/patent/US20210217402A1/en)), confirming the A = 1/r rule. At that absorption the optical depth over 500 m is AL = 1.0, so ~37% of the light survives to the conversion zone and ~63% is absorbed along the path — the mathematically optimal split. The penalty is that the *local* conversion efficiency near the ear is 20× weaker than at the 50% RH line, because acoustic pressure is linearly proportional to A.

### Humidity variation: desert vs. humid

Because the photoacoustic signal is linear in absolute humidity (the patent shows measured signal strength rising linearly with RH, [FIG. 9B](https://patents.google.com/patent/US20210217402A1/en)), the effective absorption on a *fixed* laser line scales with the water-vapor content of the air:

| Environment | Absolute humidity (g/m³) | Effective A (m⁻¹) | T at 500 m |
|---|---|---|---|
| Desert (10% RH, 35 °C) | ~4.0 | 0.014 | ~0.001 |
| Dry (20% RH, 25 °C) | ~4.6 | 0.016 | ~0.0003 |
| Standard (50% RH, 25 °C) | ~11.5 | 0.040 | ~2×10⁻⁹ |
| Humid (80% RH, 30 °C) | ~24.3 | 0.085 | ~0 |
| Tropical (90% RH, 35 °C) | ~35.6 | 0.124 | ~0 |

The practical consequence is counterintuitive: **on a strongly-absorbed line, humid air is worse for long range** because it absorbs the beam too quickly, while **dry/desert air actually extends usable range** for a given line. The inventors note TALC "can work even in relatively dry conditions because there is almost always a little water in the air" and that the key is matching line strength to conditions ([Photonics.com, Photoacoustic Approach Uses Lasers to Send Messages](https://www.photonics.com/Articles/Photoacoustic_Approach_Uses_Lasers_to_Send/a64334)). For a fixed 500 m range, the system must actively *retune* the thulium laser wavelength to hold A ≈ 0.002 m⁻¹ as humidity changes — the gain bandwidth of thulium makes this feasible, and the inventors explicitly anticipate using different fiber Bragg gratings to select lines for different ranges ([US Patent ¶0070](https://patents.google.com/patent/US20210217402A1/en)).

---

## 2. Photoacoustic Conversion Efficiency

### Fraction of absorbed optical energy converted to sound

The optical-to-acoustic energy conversion efficiency for gas-phase photoacoustics is intrinsically tiny — generally in the **10⁻⁹ to 10⁻⁶** range. For the *moving* (Mach-1 swept) source that TALC relies on, a companion Lincoln-Lab-adjacent analysis found that "a moving optical source can achieve an optical-to-acoustic power conversion efficiency … a relatively large figure for the photoacoustic effect" — i.e., the sweep boosts efficiency by orders of magnitude versus a static source, but it remains far below unity ([Spicer et al., PNAS 114, 2017](https://www.pnas.org/doi/10.1073/pnas.1706040114)). The task's quoted band of ~10⁻⁶ to 10⁻⁴ is on the optimistic (post-sweep-gain) end of this range and is consistent with TALC's measured behavior.

### Working backward from the 2.5 m demonstration

The published demonstration produced **60 dB SPL at 2.5 m** using "commercially available equipment" ([Photonics.com](https://www.photonics.com/Articles/Photoacoustic_Approach_Uses_Lasers_to_Send/a64334)). The patent's experimental section pins the laser power: the dynamic photoacoustic measurements used a **~400 mW** thulium beam swept over a 0.55 m arc at ~3 kHz through 50% RH air, yielding a **40× amplitude gain (32 dB SPL gain) for a total ~65 dB of swept-beam gain** over the static case ([US Patent ¶0061](https://patents.google.com/patent/US20210217402A1/en)). The transfer functions are given explicitly. In the large-beam limit ([Eq. 1](https://patents.google.com/patent/US20210217402A1/en)):

\[
P(r) = \frac{\beta\, I_{\text{safe}}\, D^{1/2}\, A\, v^2}{2\sqrt{2}\, f_L\, C_p\, r^{1/2}}
\]

where \(P\) is acoustic pressure, \(\beta\) the gas expansion coefficient, \(I_{\text{safe}}\) the eye-safe intensity (≤100 mW/cm²), \(A\) the optical absorption, \(v\) the sound speed, \(C_p\) the specific heat of air, \(r\) the distance from the absorption zone, \(f_L\) the modulation frequency, and \(D\) the beam diameter [1]. The crucial features for scaling are that **pressure is linear in absorption A**, linear in eye-safe intensity, scales as \(\sqrt{D}\), and falls as \(1/\sqrt{f_L}\) — louder at lower frequencies. This is why the 500 m design drops to 100 Hz.

---

## 3. The Inverse-Square Law: Why It Is *Not* the Dominant Term

A naive monopole argument says: going from 2.5 m to 500 m is 200× in distance, so pressure falls 200× (46 dB) and intensity falls 200² = 40,000× (also 46 dB), requiring 40,000× more acoustic power at a fixed source.

**This framing does not apply to TALC**, and understanding why is central to the whole analysis. In TALC the photoacoustic source is created **in the air immediately next to the target's ear** — the light travels the long distance, then converts to sound only at the destination. The patent is explicit: the conversion occurs "in the near area of the receiver's ear," and the signal localization comes from the rapid \(1/r^2\) falloff *away from that local conversion zone*, which is what makes the message private ([US Patent ¶0040, ¶0050](https://patents.google.com/patent/US20210217402A1/en)). The "r" in the transfer function P(r) above is the **ear-scale distance from the local acoustic source (~1 cm)**, not the 500 m standoff.

Consequently, the dominant scaling penalties are:
1. **Atmospheric path loss** (Section 1) — handled by retuning to A ≈ 1/r.
2. **The linear loss of local conversion efficiency** as A is forced down 20× (0.04 → 0.002 m⁻¹).
3. **The eye-safety power ceiling**, which forces larger spots and hence enormous total power (Sections 4, 6).

The 1/r² spreading law is real, but it governs *privacy/localization*, not the transmitter power budget. The honest scaling statement is: **power must rise ~70× (102 W → 7 kW) from the 25 m to 500 m design, driven by the absorption/area/frequency tradeoff — not by 40,000× free-space spreading.**

---

## 4. Beam Divergence at 500 m

A diffraction-limited beam from aperture D has half-angle divergence \(\theta \approx \lambda/D\). At λ = 1.907 µm:

| Transmit aperture | Divergence θ | Spot scale at 500 m (λR/D) |
|---|---|---|
| 10 mm | 0.191 mrad | ~9.5 cm |
| 100 mm | 0.019 mrad | ~1.0 cm |
| 300 mm | 0.006 mrad | ~0.3 cm |
| 1000 mm | 0.002 mrad | ~0.1 cm |

So the task brief is correct that a **10 mm aperture gives a ~9.5 cm spot at 500 m** — and crucially, **diffraction is not the limiting factor**. A modest 100 mm transmit aperture already focuses to a ~1 cm spot at 500 m, comfortably ear-scale. The patent confirms this is not a constraint, noting "If desired, a large focusing optic could be used near the AOM to shrink the spot sizes to millimeters" ([US Patent ¶0055](https://patents.google.com/patent/US20210217402A1/en)).

The deep tension is that **TALC does not want a small spot at long range** — it wants a *large* one, because the eye-safe power that can be delivered scales with spot area, and acoustic pressure rises as \(\sqrt{D}\). The patent's 500 m design deliberately uses a **3 m spot**, not a tight focus, specifically to raise the eye-safe total-power ceiling into the kilowatt regime ([FIG. 12, ¶0055](https://patents.google.com/patent/US20210217402A1/en)). Diffraction would let you make the spot small; the *physics of the system wants it large*. This inverts the usual "need adaptive optics for a tighter spot" intuition.

---

## 5. The Mach-1 Sweep Geometry at 500 m — The Real Breakdown

TALC's signature gain comes from sweeping the beam in an arc so the spot moves at exactly Mach 1 (~343 m/s) at the target range; acoustic wavefronts then add coherently along the sweep, "creating a local sound front similar to a shock wave" ([US Patent ¶0040, ¶0056](https://patents.google.com/patent/US20210217402A1/en); [MIT Lincoln Laboratory](https://www.ll.mit.edu/partner-us/available-technologies/targeted-acoustic-laser-communication-talc)). The underlying theory — that a source moving at the sound speed produces an acoustic amplitude that **grows linearly without bound** — holds rigorously **only in a one-dimensional geometry** ([Spicer et al., PNAS](https://www.pnas.org/doi/10.1073/pnas.1706040114); [Sullenberger et al., "Moving photoacoustic sources," J. Appl. Phys. 125, 060902, 2019](https://pubs.aip.org/aip/jap/article/125/6/060902/156242/Moving-photoacoustic-sources-Acoustic-waveforms-in)). In real 3D free air the gain is finite and set by the geometry.

Two quantitative laws govern the sweep ([US Patent ¶0041, ¶0060, ¶0080](https://patents.google.com/patent/US20210217402A1/en)):
- **Coherent gain ∝ L/D** (sweep arc length / spot diameter).
- **Pulse repetition frequency PRF = v/L** sets the lowest audible tone the swept beam can produce.
- The sweep angle is **practically limited to ~10°**, beyond which arc curvature destroys the linear coherent addition.

Applying the 10° sweep limit at each range:

| Range R | 10°-arc length L | Single-beam PRF = v/L | L/D gain (D = 5 cm) |
|---|---|---|---|
| 2.5 m | 0.44 m | ~786 Hz | ~9× (19 dB) |
| 25 m | 4.36 m | ~79 Hz | ~87× (39 dB) |
| 500 m | **87.3 m** | **~3.9 Hz** | ~1745× (65 dB) |

This is the genuine scaling breakdown. At 500 m the 10° arc is ~87 m long, so a single swept beam can only repeat its sweep ~4 times per second — its fundamental tone is **~4 Hz, far below the 20 Hz audible floor**. The patent acknowledges this PRF/gain tradeoff directly and notes that increasing the audible frequency requires either shortening the sweep (sacrificing gain) "or more laser beams could be added" ([US Patent ¶0080](https://patents.google.com/patent/US20210217402A1/en)). The 500 m design in FIG. 12 reflects this compromise: it operates at **only 100 Hz**, near the bottom of the audible band, and a fully intelligible voice channel at 500 m would require a **multi-beam (Haas sound-fusion) array** — N beams each sweeping a short arc, combining incoherently for √N gain or coherently for N gain ([US Patent ¶0062–0066, FIG. 6B/6C](https://patents.google.com/patent/US20210217402A1/en)).

So the Mach-1 sweep **does not cleanly scale to 500 m as a single beam**: the geometry forces a brutal tradeoff between coherent gain and audible bandwidth. It is rescued architecturally (beam arrays), not by simply sweeping faster.

---

## 6. Eye-Safety Constraint

The eye- and skin-safety threshold at 1.9 µm is dominated by **thermal damage**, with an irradiance limit of **100 mW/cm²** for extended exposure ([US Patent ¶0054, ¶0068](https://patents.google.com/patent/US20210217402A1/en)). This is consistent with ANSI Z136.1 skin/eye MPE behavior in the 1.4 µm–thousands-of-µm "retina-safe" thermal regime, where the cornea and skin absorb the beam and the retinal hazard vanishes ([ANSI Z136.1 overview](https://blog.ansi.org/ansi/ansi-z136-1-2022-safe-use-of-lasers/); [UChicago Laser Safety Calculation Guide](https://researchsafety.uchicago.edu/programs/laser-safety/mpe-and-nhz-calculation-guide/)). Choosing 1.9 µm specifically buys this safety margin — wavelengths that penetrate to the retina would be orders of magnitude more hazardous.

The maximum total power deliverable into a spot at 100 mW/cm² is just area × 100 mW/cm²:

| Spot diameter | Spot area | Eye-safe max total power |
|---|---|---|
| 5 mm (2.5 m demo) | 0.2 cm² | ~20 mW |
| 9.5 cm (10 mm aperture @ 500 m) | 71 cm² | **~7.1 W** |
| 0.36 m (patent 25 m design) | 1018 cm² | ~102 W |
| 3.0 m (patent 500 m design) | 70,686 cm² | **~7.07 kW** |

The task brief's "7 W into a 9.5 cm spot" is exactly right — and it answers the question: **7 W is nowhere near enough for 60 dB at 500 m.** With A forced down to 0.002 m⁻¹ (20× weaker conversion than the 25 m line), the transfer function shows that to reach ~400 mPa (~62 dB) you need the larger 3 m spot, which simultaneously *raises the eye-safe ceiling to ~7 kW* and supplies the area needed for the √D pressure term. In other words, **the eye-safety limit is the very reason the 500 m system must be physically huge**: you cannot pour kilowatts into a 9.5 cm spot safely, so you spread it over 3 m, and only then can you legally run 7 kW. The 9.5 cm/7 W configuration is self-defeating; the patent's 3 m/7 kW configuration is the eye-safe escape hatch.

Substituting the two patent design points into Eq. (1) confirms the per-pascal conversion is roughly matched between the 25 m and 500 m systems (relative pressure ratio ≈ 1.4 at fixed ear-zone r): the larger spot and lower frequency at 500 m almost exactly compensate the 20× absorption loss — **but only by burning ~70× more laser power**.

---

## 7. Is the Range Gap Solvable?

**Verdict: solvable engineering, not a physics wall — but it crosses from a tabletop curiosity into a kilowatt-class, multi-aperture, vehicle-mounted weapon-scale system.** The inventors evidently agree, since the patent itself specifies the 500 m design and notes it would be "mounted in or on a van, truck, helicopter, building or other platform" ([US Patent ¶0081, FIG. 12](https://patents.google.com/patent/US20210217402A1/en)).

### The scaling ledger (2.5 m demo → 500 m design)

| Parameter | 2.5 m demo | 25 m design | 500 m design | Scaling driver |
|---|---|---|---|---|
| Laser power | ~0.4 W | ~102 W | **~7 kW** | absorption + area + frequency |
| Spot size | ~5 mm | 0.36 m | **3 m** | eye-safety ceiling |
| Absorption A | 0.04 m⁻¹ | 0.04 m⁻¹ | **0.002 m⁻¹** | Beer-Lambert (A = 1/r) |
| Modulation freq | ~kHz | ~1 kHz | **~100 Hz** | PRF = v/L limit |
| Peak SPL | ~60 dB | ~60 dB | ~62 dB | (held constant) |

Sources: [Sullenberger et al., Optics Letters 2019](https://opg.optica.org/abstract.cfm?URI=ol-44-3-622); [US Patent ¶0061, ¶0081, FIG. 12](https://patents.google.com/patent/US20210217402A1/en).

### Specific technical advances needed to close the gap

1. **Kilowatt-class single-mode thulium fiber laser at the retuned line.** ~7 kW eye-safe-deliverable power is the headline requirement. Thulium fiber lasers at multi-hundred-watt to kW scale exist commercially (IPG and others), so this is an integration/cost problem, not a new-physics problem ([US Patent ¶0070](https://patents.google.com/patent/US20210217402A1/en)).
2. **Wavelength agility to hold A ≈ 1/r across humidity.** Selectable fiber-Bragg-grating lines or a tunable thulium source to keep the optical depth near AL ≈ 1 at 500 m as ambient water vapor swings (Section 1).
3. **Multi-beam Haas-effect arrays** to defeat the PRF = v/L collapse and restore audible-bandwidth, intelligible speech at long arc lengths (Section 5; [US Patent ¶0062–0066](https://patents.google.com/patent/US20210217402A1/en)).
4. **Large, possibly adaptive, transmit optics** — not to shrink the spot (diffraction is easy) but to *form and steer* a large controlled spot and correct turbulence-induced wander/scintillation over a 500 m path, which the published work has not yet addressed.
5. **Fast, precise beam steering at Mach-1 over long arcs** — sweeping a spot at 343 m/s along an 87 m arc demands extreme angular slew rates and timing precision from the AOM/fast-steering mirror.

### Published progress on the gap

The original 2019 demonstration reached >2.5 m and the team stated the next step was to "demonstrate the methods outdoors at longer ranges" ([Photonics.com](https://www.photonics.com/Articles/Photoacoustic_Approach_Uses_Lasers_to_Send/a64334)). The MIT Lincoln Laboratory technology page claims demonstrated operation at an "8-foot range using a low-powered laser, with the potential to achieve significantly longer ranges (>10 m) using alternate configurations," and the patent reports confirming the dynamic-photoacoustic spatial behavior at a **10 m standoff** ([MIT Lincoln Laboratory](https://www.ll.mit.edu/partner-us/available-technologies/targeted-acoustic-laser-communication-talc); [US Patent ¶0079](https://patents.google.com/patent/US20210217402A1/en)). The theoretical foundation for the moving-source gain at arbitrary range is established in the Lincoln Lab "Moving photoacoustic sources" analysis and the PNAS parts-per-quadrillion detection work, both of which confirm the Mach-1 amplification principle but also confirm its **1D-only unbounded-growth caveat** ([J. Appl. Phys. 125, 060902, 2019](https://pubs.aip.org/aip/jap/article/125/6/060902/156242/Moving-photoacoustic-sources-Acoustic-waveforms-in); [Spicer et al., PNAS 2017](https://www.pnas.org/doi/10.1073/pnas.1706040114)). No public peer-reviewed demonstration of TALC speech delivery at the full 100–500 m range has been published to date; the 500 m figure remains a *paper design* in the patent rather than a demonstrated result.

### Bottom line

The 2.5 m → 500 m gap is **bridgeable with brute-force optical power, large-aperture optics, wavelength retuning, and multi-beam architectures** — every required step is engineering, not new physics. But the brief's intuition that "7 W at a 9.5 cm spot" might suffice is decisively wrong: the eye-safety ceiling and the 20× absorption-conversion penalty conspire to demand a ~3 m spot fed by ~7 kW, ~1000× the demo's power. The most genuinely *fragile* piece is the Mach-1 sweep's PRF collapse at long arcs, which prevents a single beam from carrying audible speech at 500 m and forces a complex multi-beam system. TALC at 500 m is physically possible and patented on paper, but it ceases to be a discreet, smartphone-scale gadget and becomes a kilowatt-class, platform-mounted directed-energy acoustic system.
