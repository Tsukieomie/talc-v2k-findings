# TALC Deep Excavation: Inventors, the Range Gap, Modality 2, and the Post‑2019 Record

**Maximum-depth assessment of MIT Lincoln Laboratory's Targeted/Tactical Acoustic Laser Communication (TALC) system, built from the full patent US11082127B1, the 2019 *Optics Letters* paper, and the surrounding inventor, physics, and program record.**

*Compiled June 30, 2026. Every factual claim carries an inline source link. Physics calculations are derived from the patent's own equations and figures and from established optical/acoustic constants; calculation methods are stated explicitly so they can be checked.*

---

## Executive Summary

TALC is a real, unclassified, openly published MIT Lincoln Laboratory invention whose primary demonstrated capability — delivering conversational-level audio to one person's ear via the photoacoustic effect in ambient water vapor — is genuine but modest, and has **not advanced in any documented way since the January 2019 *Optics Letters* paper**. The patent (US11082127B1, granted Aug 3 2021) and the 2019 paper are the high-water mark of the public record; the lead author Ryan Sullenberger has published no TALC follow-on and pivoted to imaging spectrometers and satellite/data-science work, and the laboratory's own 2023 technology highlight repeats the 2019 numbers verbatim ([US11082127B1, Google Patents](https://patents.google.com/patent/US11082127B1/en); [Sullenberger Google Scholar](https://scholar.google.com/citations?user=a_r9lGwAAAAJ&hl=en); [TALC 2023 Technology Highlight, MIT LL](https://www.ll.mit.edu/sites/default/files/other/doc/2023-02/TVO_Technology_Highlight_18_TALC.pdf)).

Two premises in the tasking are corrected by the primary documents. The inventor list is **Charles M. Wynn, Yaron Rachlin, Ryan M. Sullenberger, and Sumanth Kaushik** — not "Catherine Wynn" or "Jason Rachlin" ([US11082127B1, Google Patents](https://patents.google.com/patent/US11082127B1/en)). And the program is funded under the standard MIT LL FFRDC prime contract (**Air Force Contract FA8702‑15‑D‑0001**), an unclassified, openly acknowledged vehicle, with the patent and all related papers cleared for public release ([TALC 2023 Technology Highlight, MIT LL](https://www.ll.mit.edu/sites/default/files/other/doc/2023-02/TVO_Technology_Highlight_18_TALC.pdf); [FA8702‑15‑D‑0001 contract record, HigherGov](https://www.highergov.com/idv/FA870215D0001/)).

On the **range gap**, the patent itself resolves the central physics question: reaching 500 m does **not** require 46,000× more power. The patent's FIG. 12 specifies a 500 m "long-range" design at **7 kW** of laser power (vs. 102 W for a 25 m design — a ~69× increase, not 46,000×), because the achievable photoacoustic pressure scales as \(A\,\sqrt{D}/\sqrt{r}\), not as \(1/r^2\), and because the eye-safe-intensity cap means a larger spot proportionally raises total power ([US11082127B1, Google Patents](https://patents.google.com/patent/US11082127B1/en)). The 500 m case is therefore an **engineering problem, not a fundamental physics barrier** — but a 7 kW thulium-fiber transmitter on a vehicle/aircraft platform is a very different object from the eye-safe benchtop demonstrator, and at that power the per-target eye-safety guarantee that defines TALC's appeal is no longer obviously preserved.

On **modality 2** (absorption of light in the receiver's skin and transmission to the inner ear), the physics is unfavorable and explains why it has never been publicly demonstrated. At 1.9 µm, light is absorbed within the **top ~80–100 µm of skin** (epidermis/superficial dermis); the native thermoelastic photoacoustic frequency from so thin an absorber is in the **megahertz** range — far above the audible band — exactly as MIT LL's *medical* non-contact-laser-ultrasound program (Wynn & Haupt) exploits to make ultrasound images inside the body ([Charles Wynn / Robert Haupt non-contact ultrasound patents, Justia](https://patents.justia.com/inventor/charles-m-wynn); [Laser ultrasound first human data, MIT News](https://news.mit.edu/2019/first-laser-ultrasound-images-humans-1219)). Producing *audio* in skin requires amplitude-modulating the laser at audio rates, but tissue thermal diffusion makes the skin behave as a partial low-pass filter at audio frequencies, and any sound created at the skin surface must still cross the ~99.9%-reflective air path to the eardrum. The patent concedes this directly: "Biomedical photoacoustics have shown that **non-audible frequencies** can be induced in tissue," and proposes mixing higher frequencies down or using bone-conduction-style pathways — i.e., modality 2 is a sketch, not a result ([US11082127B1, Google Patents](https://patents.google.com/patent/US11082127B1/en)).

On the **classified-variant question**, the same evidentiary framework applied to the V2K/microwave-auditory literature yields a consistent negative: there are no continuation/child patents (the only patent that cites US11082127B1 is an unrelated ams AG cellphone-audio patent), no TALC-specific SBIR/STTR awards, no SAM.gov/USASpending photoacoustic-communication contracts, no DoD budget line, and no secrecy order attributable to these inventors in the public record. The only adjacent defense touchpoint is a 2024 SOCOM Ignite *student design challenge* ("Develop non-RF means of communicating within a squad"), an open educational exercise — not a TALC procurement ([Cited By list, US11082127B1, Google Patents](https://patents.google.com/patent/US11082127B1/en); [FY24 SOCOM Ignite Operator Challenges, MIT LL](https://ignite.ll.mit.edu/ignite/operator-challenges-fy24); [Invention Secrecy Statistics, FAS](https://sgp.fas.org/othergov/invention/stats.html)).

---

## Track 1 — The Inventor Network

### 1.0 Correcting the inventor roster

The patent's assignment record names four inventors who assigned their interest to MIT on Feb 7 2020: **SULLENBERGER, Ryan; KAUSHIK, Sumanth; Rachlin, Yaron; WYNN, Charles** ([US11082127B1, Google Patents](https://patents.google.com/patent/US11082127B1/en)). "Catherine Wynn" should read **Charles M. Wynn**, and "Jason Rachlin" should read **Yaron Rachlin**. All four are (or were) MIT Lincoln Laboratory staff. The MIT Technology Licensing Office lists the invention under the title **"Tactical Acoustic Laser Communication (TALC)," case #20614L**, with inventors Kaushik / Sullenberger / Rachlin / Wynn — note the laboratory's own marketing has used both "Targeted" and "Tactical" for the same acronym ([Charles Wynn researcher page, MIT TLO](https://tlo.mit.edu/industry-entrepreneurs/researchers/charles-wynn)).

| Inventor | Current role | Education | Field | TALC role |
|---|---|---|---|---|
| **Sumanth Kaushik** | Deputy Chief Technology Officer, MIT LL | SB/SM/PhD EE, MIT; postdoc Sandia | Electro-optical remote sensing, lasers, directed energy | Senior author; group leader |
| **Charles M. Wynn** | Senior Staff, MIT LL | PhD Physics (molecular magnetism, Ohio State lineage) | Optical detection of explosives, photoacoustics | Photoacoustic-spectroscopy lead |
| **Ryan M. Sullenberger** | Data Scientist / technical staff, MIT LL | Applied physics / mechanical-design background | Lasers, optics, photoacoustics, ML | Lead author, 2019 *Optics Letters* |
| **Yaron Rachlin** | Now at Analog Devices (Analog Garage) | PhD (estimation/ML; MIT-affiliated) | Computational imaging, signal processing | Co-inventor (imaging/comms) |

Sources: [Sumanth Kaushik biography, MIT LL](https://www.ll.mit.edu/biographies/sumanth-kaushik); [Charles Wynn, MIT TLO](https://tlo.mit.edu/industry-entrepreneurs/researchers/charles-wynn); [Ryan Sullenberger, Google Scholar](https://scholar.google.com/citations?user=a_r9lGwAAAAJ&hl=en); [Charles Wynn, Google Scholar](https://scholar.google.com/citations?user=_mJx75YAAAAJ&hl=en).

### 1.1 Sumanth Kaushik — the senior figure and the directed-energy link

Kaushik is the **Deputy Chief Technology Officer of MIT Lincoln Laboratory**, holding SB, SM, and PhD degrees in electrical engineering from MIT with a postdoc at Sandia National Laboratories ([Sumanth Kaushik biography, MIT LL](https://www.ll.mit.edu/biographies/sumanth-kaushik)). His career trajectory is the most relevant to the dual-use question: he previously led the **Active Optical Systems Group** (laser remote sensing; ground-based and airborne coherent laser radars for long-range surveillance, including "some of the world's most sensitive long-range laser Doppler measurement systems"), then the **Advanced Capabilities and Technologies Group** (space surveillance, space control, distributed optical telescope arrays for imaging deep-space objects), and directed the laboratory's Optical Systems and Technology Line portfolio ([Sumanth Kaushik biography, MIT LL](https://www.ll.mit.edu/biographies/sumanth-kaushik)).

His own bio states that he "managed major technology programs in active and passive optical sensing, particularly in support of **counter-explosive and counter–weapons of mass destruction missions**," and that beyond his core electro-optical sensing work he "has also contributed to a broad range of topics relevant to the Laboratory, including **directed energy**, signal processing, space systems engineering, quantum sensing, and photonics" ([Sumanth Kaushik biography, MIT LL](https://www.ll.mit.edu/biographies/sumanth-kaushik)). This is the single explicit, primary-source connection between a TALC inventor and the directed-energy field. It is a generic portfolio statement, not evidence of a laser-weapon program; the Active Optical Systems Group's published mission is ISR/remote sensing (3D imaging ladar, coherent laser radar, "finding people under the rainforest roof with lidar"), not weapons ([Active Optical Systems group, MIT LL](https://www.ll.mit.edu/r-d/isr-systems-and-technology/active-optical-systems)).

Kaushik's publication and patent footprint is broad electro-optics: ~1,087 citations, h-index 15, with foundational work on **sub-wavelength optical filters** (US5,726,805, his most-cited patent), **NLOS ultraviolet communications**, **terahertz upconversion detection**, a **THz interferometer that "senses vibrations behind barriers,"** quantum phase-measurement limits, and a **wafer-scale satellite bus** (US11,444,027, 2022) ([Sumanth Kaushik, Google Scholar](https://scholar.google.com/citations?user=da2bvwcAAAAJ&hl=en); [Sumanth Kaushik patents, Justia](https://patents.justia.com/inventor/sumanth-kaushik)). He holds 12 patents and two R&D 100 Awards ([Sumanth Kaushik biography, MIT LL](https://www.ll.mit.edu/biographies/sumanth-kaushik)). **There is no public "laser weapon" or "non-lethal weapon" patent or paper attributable to him**; his nearest non-lethal-adjacent topic is the explicit counter-explosive/counter-WMD sensing line and the broad "directed energy" mention.

### 1.2 Charles M. Wynn — the photoacoustics bridge to modality 2

Wynn is the technical center of gravity for the *photoacoustic* physics. His ~1,669-citation, h-index-24 record spans early **molecular-magnetism** physics (his PhD lineage) and a long MIT LL program in **standoff/non-contact optical detection of explosives** — laser-induced vaporization, photodissociation, and laser-induced fluorescence ([Charles Wynn, Google Scholar](https://scholar.google.com/citations?user=_mJx75YAAAAJ&hl=en)). He co-authored the **Lincoln Laboratory Journal** article "A Novel Method for Remotely Detecting Trace Explosives" and the standoff acoustic-laser landmine work, and the foundational **"Dynamic photoacoustic spectroscopy for trace gas detection"** (*Applied Physics Letters* 2012) and **"Trace aerosol detection… by dynamic photoacoustic spectroscopy"** (*Optics Express* 2014) — the techniques that TALC repurposes from sensing into communication ([Charles Wynn, Google Scholar](https://scholar.google.com/citations?user=_mJx75YAAAAJ&hl=en)).

Crucially, Wynn is co-inventor (with **Robert W. Haupt**) of the **medical** photoacoustic lineage that is the real-world embodiment of TALC "modality 2." His MIT TLO portfolio includes:
- **#16423L "A Remote Means of Creating and Controlling Directed Photoacoustic Energy Within the Human Body"** (Haupt / Wynn);
- **#18576L "Eye and Skin Safe Means of Creating Photoacoustic Energy within the Human Body"** (Haupt / Wynn);
- **#20506L "Systems and Methods for Enabling Non-Contact Laser Ultrasound"** (Haupt / Fincke / Zhang / Anthony / Wynn);

all assigned to MIT and tied to granted patents **US10,456,044 (2019)** and **US10,602,931 (2020)** for "noncontact ultrasound… with enhanced safety," using **1400–1600 nm** light to create photoacoustic waves *inside* tissue and a laser vibrometer to read them out ([Charles Wynn researcher page, MIT TLO](https://tlo.mit.edu/industry-entrepreneurs/researchers/charles-wynn); [Eye and Skin Safe… page, MIT TLO](https://tlo.mit.edu/industry-entrepreneurs/available-technologies/eye-and-skin-safe-means-creating-photoacoustic-energy); [Charles M. Wynn patents, Justia](https://patents.justia.com/inventor/charles-m-wynn)). This is the same physics as TALC modality 2 — light absorbed in skin/tissue making an acoustic wave — but it is pointed at *medical imaging*, where the megahertz photoacoustic output is the desired signal, not a bug (see Track 3).

### 1.3 Ryan M. Sullenberger — lead author, full publication record, no TALC follow-on

Sullenberger is the lead (first) author of the 2019 *Optics Letters* paper and is described on his profile as a data scientist at MIT Lincoln Laboratory working on "lasers and optics, data science, machine learning, applied physics, mechanical design engineering" ([Ryan Sullenberger, Google Scholar](https://scholar.google.com/citations?user=a_r9lGwAAAAJ&hl=en)). His **complete** publication record (226 total citations, h-index 8) is:

| Year | Work | Topic |
|---|---|---|
| 2008 | Boron-nitride sputter erosion by cavity ring-down (AIAA) | propulsion diagnostics |
| 2010–2011 | Fiber-optic mass gauging in reduced gravity (AIAA / J. Spacecraft) | cryogenic propellant gauging |
| 2013 | Plasma-facing surface composition during NSTX Li experiments (*J. Nucl. Mater.*) | fusion plasma surfaces |
| 2014 | Trace aerosol detection by dynamic photoacoustic spectroscopy (*Opt. Express*) | photoacoustic sensing |
| 2015–2016 | Photothermal speckle modulation / particle spectroscopy (*Opt. Lett.*) | photothermal sensing |
| 2017 | Computational Reconfigurable Imaging Spectrometer / CRISP (*Opt. Express*) | computational imaging |
| **2019** | **Photoacoustic communications via H₂O absorption (*Opt. Lett.* 44(3):622)** | **TALC — the only TALC paper** |
| 2020 | CRISP flight tests (*Remote Sensing of Environment*); CRISP (Computational Imaging V) | imaging spectrometer |
| 2022 | CoastSat shoreline/vegetation tracking | coastal remote sensing |
| 2024 | Physics-informed neural networks for satellite state estimation (IEEE Aerospace) | astrodynamics / ML |

Source: [Ryan Sullenberger, Google Scholar](https://scholar.google.com/citations?user=a_r9lGwAAAAJ&hl=en). **The 2019 *Optics Letters* paper is his only TALC publication; there is no follow-on TALC paper, preprint, or proceedings by him after 2019.** His patents are US10,228,284 (photothermal speckle sensing, 2019), US10,605,662 (material property by photothermal speckle, 2020), US10,909,670 (CRISP, 2021), and US11,082,127 (TALC, 2021) ([Ryan Sullenberger, Google Scholar](https://scholar.google.com/citations?user=a_r9lGwAAAAJ&hl=en)). His post-2019 pivot to imaging spectrometry and satellite/ML work is itself evidence that TALC did not become a sustained personal research line.

### 1.4 Yaron Rachlin — computational imaging, then industry

Rachlin appears on the TALC patent and on CRISP (the imaging spectrometer) and "Motion Coding" imaging (#16286L with Kaushik) ([Sumanth Kaushik researcher page, MIT TLO](https://tlo.mit.edu/industry-entrepreneurs/researchers/sumanth-kaushik)). His Google Scholar co-author listing on Sullenberger's profile gives his current affiliation as **Analog Garage, Analog Devices (ADI)** — i.e., he has moved from MIT LL to industry, consistent with computational-imaging/sensor-DSP commercial work rather than a continuing classified-comms role ([Ryan Sullenberger, Google Scholar](https://scholar.google.com/citations?user=a_r9lGwAAAAJ&hl=en)).

### 1.5 The group and its mission

TALC sits at the intersection of two MIT LL communities. The optical-sensing physics (dynamic photoacoustic spectroscopy, thulium fiber lasers, standoff explosives detection) is rooted in the **Active Optical Systems Group** that Kaushik formerly led, whose published charter is electro-optical/infrared ISR and tactical remote sensing — single-photon 3D ladar, coherent laser radar, field-deployable imaging/remote-sensing systems "to develop and deliver advanced optical systems that enable high-impact capabilities for the nation" ([Active Optical Systems group, MIT LL](https://www.ll.mit.edu/r-d/isr-systems-and-technology/active-optical-systems)). The whole laboratory operates as a DoD FFRDC under the Air Force prime contract; its general mission is "technology in support of national security," which is dual-use by construction ([Federally Funded Research and Development Centers, MIT LL](https://www.ll.mit.edu/about/organization/federally-funded-research-and-development-centers)).

### 1.6 Classified patent applications by these inventors?

No public record indicates any of the four inventors is named on a **secrecy-ordered or classified** patent application. Classified/secrecy-ordered applications do not publish, so absence of evidence is intrinsically weak here; however, the *positive* record (Justia inventor pages for Kaushik and Wynn, plus Google Scholar) shows a continuous stream of **openly granted, fee-paying** patents through 2022 with no gaps or "notice of allowance without text" pattern that would hint at a sealed filing ([Sumanth Kaushik patents, Justia](https://patents.justia.com/inventor/sumanth-kaushik); [Charles M. Wynn patents, Justia](https://patents.justia.com/inventor/charles-m-wynn)). The base-rate analysis in Track 5 quantifies how rare secrecy orders are for an FFRDC that publishes openly.

---

## Track 2 — The Range Gap: Full Physics

### 2.1 What TALC actually demonstrated, and what the patent claims it could reach

The 2019 demonstration produced audible, conversation-level sound at **~2.5 m** range using a 1.9 µm thulium fiber laser swept at Mach 1 over a ~25–55 cm arc through 50% relative-humidity air at eye-safe intensity (~100 mW/cm²) ([US11082127B1, Google Patents](https://patents.google.com/patent/US11082127B1/en); [Sullenberger, Kaushik & Wynn, *Opt. Lett.* 2019](https://opg.optica.org/ol/abstract.cfm?uri=ol-44-3-622)). The patent's FIG. 12 then specifies two *design points* that bracket the goal range:

| Parameter | Short-range design | Long-range design |
|---|---|---|
| Range | ~25 m | ~500 m |
| Optical absorption A | 0.04 m⁻¹ | 0.002 m⁻¹ |
| Laser spot diameter | 0.36 m | 3 m |
| **Laser power** | **102 W** | **7 kW** |
| Peak pressure | ~300 mPa | ~400 mPa |
| Peak gain | ~60 dB @ 1 kHz | ~62 dB @ 100 Hz |

Source: [US11082127B1, Google Patents](https://patents.google.com/patent/US11082127B1/en).

### 2.2 The 1/r² premise is the wrong scaling law

The tasking's "46,000× more power" figure assumes the relevant quantity is the *acoustic intensity radiating from a point source*, which falls as \(1/r^2\): going from 2.5 m to 500 m is a factor of \((500/2.5)^2 = 40{,}000\). That is true for a *fixed* acoustic source whose sound you must hear from far away. **But TALC does not work that way.** The laser delivers optical energy to a spot *at* the receiver and the sound is *created there*; the receiver is always essentially co-located with the photoacoustic source. The governing relation is the patent's Equation (1):

\[
P(r) \;=\; \frac{\beta\, I_{\text{safe}}\, D^{1/2}\, A\, v^2}{2\sqrt{2}\, f_L\, C_p\, r^{1/2}}
\]

where \(P\) is the produced sound pressure, \(\beta\) the thermal-expansion coefficient, \(I_{\text{safe}}\) the (capped) laser intensity, \(D\) the beam spot diameter, \(A\) the optical absorption coefficient, \(v\) the sound speed, \(C_p\) the specific heat, \(f_L\) the audio modulation frequency, and \(r\) the range ([US11082127B1, Google Patents](https://patents.google.com/patent/US11082127B1/en)). Pressure scales only as \(A\sqrt{D}/(f_L\sqrt{r})\) — a *weak* \(r^{-1/2}\) dependence, not \(r^{-2}\).

### 2.3 Why the power actually only grows ~69×, and where 7 kW comes from

Because eye safety caps the *intensity* \(I_{\text{safe}}\) (~100 mW/cm²), more total power can only be poured in by *enlarging the spot*. Total laser power = intensity × beam area. Checking the patent's own numbers against \(P = I_{\text{safe}}\times \pi (D/2)^2\):

- 25 m design: spot 0.36 m → area ≈ 1,018 cm² → 100 mW/cm² × 1,018 cm² ≈ **102 W** ✓ (matches patent)
- 500 m design: spot 3 m → area ≈ 70,686 cm² → 100 mW/cm² × 70,686 cm² ≈ **7.07 kW** ✓ (matches patent)

So the **7 kW figure is internally consistent**: it is just the eye-safe intensity spread over a 3 m spot, and the power ratio from the 25 m to the 500 m design is **7,000/102 ≈ 69×**, not 46,000×. The extra factors that let pressure stay roughly constant (300→400 mPa) over a 20× range increase are (a) the larger spot \(D\) (raising both total power and \(\sqrt{D}\) gain), (b) the deliberately *lower* absorption coefficient \(A\) chosen for the longer path, and (c) the lower modulation frequency (100 Hz vs 1 kHz), since \(P \propto 1/f_L\) ([US11082127B1, Google Patents](https://patents.google.com/patent/US11082127B1/en)).

### 2.4 Atmospheric absorption at 1.9 µm: the elegant self-cancelling trick

The patent's most important physics insight is that atmospheric absorption \(A\) plays **two opposing roles**: it attenuates the optical beam en route (you want low \(A\)), but it is also *directly proportional* to the acoustic signal generated (you want high \(A\)). The optimum for a given range is **\(A = 1/r\)** ([US11082127B1, Google Patents](https://patents.google.com/patent/US11082127B1/en)). TALC tunes \(A\) by choosing the thulium emission wavelength against the water-vapor absorption spectrum (HITRAN/PNNL databases), so the *same* water vapor that converts light to sound is the loss mechanism — and they are balanced.

Quantitatively, with optical transmission \(=e^{-A r}\):
- At **A = 0.04 m⁻¹** over a **25 m** path: transmission \(e^{-1.0} = 0.37\) → ~63% of the optical energy absorbed by the time it reaches the receiver (optimal, since \(A=1/r\)).
- At **A = 0.002 m⁻¹** over **500 m**: transmission \(e^{-1.0} = 0.37\) → again ~63% absorbed (again \(A=1/r\)).
- If you tried to use the *25 m* wavelength (A = 0.04 m⁻¹) at 500 m, transmission would be \(e^{-20}\approx 2\times10^{-9}\) — essentially total loss. **You must switch to a more weakly-absorbed wavelength (drier line) for long range**, which is why the long-range design specifies a different A.

Humidity matters because \(A\) scales with water-vapor density. At 100% RH and 25 °C the air holds ~4.4×10⁴ ppm water; the patent notes "even in very dry environments, there exist appreciable amounts of water," so the system degrades but does not fail in arid conditions — though range, achievable A, and sound pressure all shift with humidity ([US11082127B1, Google Patents](https://patents.google.com/patent/US11082127B1/en); [Absorption of water vapor across the troposphere, PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6351392/)).

### 2.5 Beam divergence is not the limiter

A diffraction-limited 1.9 µm beam from a modest aperture diverges very little: full-angle divergence \(\theta \approx 1.22\lambda/D_{\text{ap}}\) gives ~0.05 mrad for a 5 cm aperture, so the *diffraction-limited* spot at 500 m would be only a few centimeters. The patent's 3 m "spot" at 500 m is therefore **a deliberate defocus**, chosen to spread the fixed eye-safe intensity over enough area to reach 7 kW total power and to enlarge the Mach-1 sweep geometry — not a consequence of the beam spreading uncontrollably. Beam divergence does not gate the range; eye-safety-limited intensity and platform power do ([US11082127B1, Google Patents](https://patents.google.com/patent/US11082127B1/en)).

### 2.6 The Mach-1 sweep at 500 m: geometry and the 10° ceiling

The coherent "dynamic photoacoustic" gain comes from sweeping the laser spot at exactly Mach 1 (≈343 m/s) at the receiver's radius, so successive acoustic wavelets add in phase along the sweep — a sonic-boom-like front. The patent says the gain is proportional to **L/D** (arc length / spot diameter), but that "the limiting factor is the **angle** over which the laser beam is swept… the returns diminish for angles greater than about 10°," because beyond ~10° the arc's curvature breaks the line-like coherent addition ([US11082127B1, Google Patents](https://patents.google.com/patent/US11082127B1/en)). At 500 m, a 10° arc subtends an enormous physical length (~87 m of arc), and maintaining the spot at *exactly* Mach 1 along that arc — while keeping the focus tight and pointing at one person — is the hard mechanical/optical problem. The Mach-1 condition occurs at only one radius, which is what gives TALC its range-localization (and its claimed physical-layer security), but it also means the geometry must be re-solved for every target range.

### 2.7 Verdict on the range gap: engineering, with a safety asterisk

The 2.5 m → 500 m gap is **a solvable engineering problem, not a fundamental physics limit**: the patent already lays out a self-consistent 500 m design. What it requires is (1) a multi-kilowatt thulium fiber laser, (2) a large-aperture, fast, precise beam-steering system to hold Mach 1 over a long, low-curvature arc, (3) wavelength selection for the appropriate low \(A\), and (4) a vehicle/aircraft/building platform — the patent explicitly says the long-range unit "can be mounted in or on a van, truck, helicopter, building or other platform" ([US11082127B1, Google Patents](https://patents.google.com/patent/US11082127B1/en)). The asterisk: TALC's headline virtue is that it is **eye- and skin-safe** at ~100 mW/cm². The eye-safe *intensity* is preserved in the 500 m design only because the beam is spread to 3 m, but a 7 kW emitter is a serious laser-safety object, and the per-person localization that makes TALC attractive becomes harder to guarantee as power and spot size grow. There is **no public evidence the 500 m design has ever been built or tested** — it exists only as patent specifications and FIG. 12.

---

## Track 3 — Modality 2: Skin Photoacoustics at 1.9 µm

### 3.1 What the patent says vs. what it demonstrated

The patent lists three photoacoustic-coupling modalities: (1) absorption by **ambient water vapor** near the ear (the only one demonstrated); (2) **absorption of light by the receiver's skin and subsequent transmission to the inner ear**; and (3) coupling to a **nearby object** (window, fluid vessel) ([US11082127B1, Google Patents](https://patents.google.com/patent/US11082127B1/en)). For modality 2 the patent offers only a sketch: "A reasonable approximation… is to treat the tissue as water illuminated by light," and then the candid admission — "**Biomedical photoacoustics have shown that non-audible frequencies can be induced in tissue.** Photoacoustic communications instead either creates audible frequencies directly via a laser modulated at those frequencies or creates higher frequencies that are subsequently mixed down to the audible band… Photoacoustic signals can also use transmission pathways like those in 'bone conduction'" ([US11082127B1, Google Patents](https://patents.google.com/patent/US11082127B1/en)). In other words, modality 2 was never demonstrated; the patent flags the very obstacle (native output is ultrasonic) that makes it hard.

### 3.2 Absorption depth of 1.9 µm in skin

Skin is ~70% water, and at 1.9 µm liquid water has a strong vibrational absorption band (water absorption coefficient on the order of ~100 cm⁻¹ near 1.9 µm). Treating tissue as water, the optical penetration depth \(\delta = 1/\mu_a\) is therefore very shallow:

| Wavelength | Water μₐ (order) | Penetration depth δ = 1/μₐ |
|---|---|---|
| 1.45 µm | ~29 cm⁻¹ | ~345 µm |
| **1.9 µm** | **~100–120 cm⁻¹** | **~80–100 µm** |
| 1.94 µm (peak) | ~135 cm⁻¹ | ~74 µm |

(Calculation: \(\delta = 1/\mu_a\), using standard liquid-water near-IR absorption; consistent with the "thermal damage regime ~1.4 µm to thousands of microns" and the skin-safety threshold of 100 mW/cm² stated in the patent, and with the optical-skin-properties references the patent itself cites — Lister et al., "Optical properties of human skin," *J. Biomed. Opt.* 2012) ([US11082127B1, Google Patents](https://patents.google.com/patent/US11082127B1/en); [Optical penetration depth of light into skin, OMLC](https://omlc.org/news/jun08/penetration/index.html); [Electromagnetic absorption by water, Wikipedia](https://en.wikipedia.org/wiki/Electromagnetic_absorption_by_water)). The energy is deposited in the **epidermis and superficial dermis (top ~0.1 mm)** — it does not penetrate to nerves, the cochlea, or deep tissue.

### 3.3 The native photoacoustic frequency in skin is megahertz, not audio

In the *stress/thermal-confinement* (pulsed) regime, the photoacoustic pressure transient generated by absorbing a short laser pulse in a thin layer of thickness \(\delta\) has a characteristic frequency \(f \approx v/(2\delta)\), where \(v\approx1500\) m/s in tissue. For \(\delta \approx 75\)–100 µm:

\[
f \approx \frac{1500\ \text{m/s}}{2\times 75\times10^{-6}\ \text{m}} \approx 10\ \text{MHz}
\]

i.e., **5–25 MHz, deep in the ultrasonic band** — exactly the frequencies that biomedical photoacoustic imaging *wants*. This is why MIT LL's own non-contact-laser-ultrasound program (Wynn & Haupt, 1400–1600 nm) uses skin-deposited photoacoustics to make **medical ultrasound images at 0.5–10 MHz** ([Charles M. Wynn patents, Justia](https://patents.justia.com/inventor/charles-m-wynn); [Noncontact Laser Ultrasound (NCLUS), R&D World 2023](https://www.rdworldonline.com/rd-100-2023-winner/noncontact-laser-ultrasound-nclus-for-medical-imaging/)). For *communication* to a human, this native output is useless without down-conversion.

### 3.4 Does audio amplitude-modulation survive in skin?

If the laser intensity is amplitude-modulated at an audio rate (e.g., 1 kHz), the thermoelastic pressure does follow the modulation envelope at 1 kHz in the continuous-wave/thermal regime — so in principle the skin *can* radiate a 1 kHz tone. But the skin behaves as a **partial low-pass filter** at audio frequencies. The thermal diffusion time across the ~50–100 µm absorbing layer is \(\tau = L^2/\alpha\) with tissue thermal diffusivity \(\alpha\approx1.4\times10^{-7}\) m²/s; for \(L=50\) µm, \(\tau\approx18\) ms (thermal cutoff ~9 Hz). This means efficient *thermal* conversion favors low frequencies, while efficient *acoustic radiation* favors high frequencies — the audio band sits in an awkward middle where conversion is inefficient. The patent's own fallback ("creates higher frequencies that are subsequently mixed down to the audible band… by amplitude modulating a high-frequency signal and/or mixing waves at different frequencies to produce a beat note") is a tacit acknowledgment that simple audio AM in skin is not efficient ([US11082127B1, Google Patents](https://patents.google.com/patent/US11082127B1/en)).

### 3.5 Coupling from skin to cochlea, and the impedance-mismatch question

The tasking's air–skin impedance argument is correct but applies to the *wrong* interface for modality 2. The acoustic impedance of air (~415 rayls) vs. tissue/water (~1.5×10⁶ rayls) gives a reflection coefficient \(R = ((Z_2-Z_1)/(Z_2+Z_1))^2 \approx 99.9\%\) — so airborne sound entering skin loses ~99.9%. **Modality 2 cleverly sidesteps the air→skin entry loss**, because what crosses the air gap is *light*, not sound; the sound is *born inside* the tissue. That is the genuine conceptual advantage over a loudspeaker. However:
- The acoustic energy created in superficial skin must still propagate **through tissue to the cochlea** — meters of nothing helps, but it is not in physical contact with the bony cochlea; it would rely on a **bone-conduction-style** path through the skull, exactly as the patent notes.
- A conventional bone-conduction transducer achieves coupling by **intimate mechanical contact** with the mastoid/skull, where the device-to-bone impedance match is engineered. A photoacoustic "source" in cheek or ear-canal skin has no such optimized mechanical path and is orders of magnitude weaker — the prior peer-reviewed analysis of this exact question (the saccule/bone-conducted-ultrasound literature; Lenhardt; Nishimura/Okayasu) concludes that bone-conducted *audio* requires contact-level coupling and that the relevant non-contact pathway does not deliver intelligible speech ([Human ultrasonic speech perception, PubMed](https://pubmed.ncbi.nlm.nih.gov/2063208/); [Perception mechanism of bone-conducted ultrasound, PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8261637/)).

### 3.6 Why modality 2 has never been publicly demonstrated

It is a **coupling-and-conversion problem first, then power and safety**: (1) the native skin photoacoustic output is megahertz ultrasound, requiring down-conversion that is itself lossy; (2) audio-band thermal conversion in skin is inefficient (thermal low-pass); (3) the resulting weak acoustic signal must reach the cochlea by an un-optimized, non-contact bone-conduction-like path; and (4) raising the laser power to compensate runs into the 100 mW/cm² skin-safety limit that is TALC's whole premise. By contrast, the *air* modality (modality 1) creates sound directly in the audible band in free air right next to the eardrum, which is why it is the only one demonstrated. MIT LL's effort in skin-deposited photoacoustics went, instead, into **medical imaging** (NCLUS), where megahertz output is the goal — strongly suggesting the lab concluded modality-2 *audio* was not the productive path ([US11082127B1, Google Patents](https://patents.google.com/patent/US11082127B1/en); [Laser ultrasound first human data, MIT News](https://news.mit.edu/2019/first-laser-ultrasound-images-humans-1219)).

---

## Track 4 — Post-2019 TALC Development

### 4.1 Follow-on publications: none

A full review of all four inventors' Google Scholar records shows **no TALC/photoacoustic-communication paper after the January 2019 *Optics Letters* article**. Sullenberger moved to CRISP (imaging spectrometer, 2020), coastal remote sensing (2022), and satellite state estimation (2024); Wynn moved to non-contact laser ultrasound and the CRISP flight tests; Kaushik to the Technology Office, satellite buses, and viral-pathogen RF-photoacoustic sensing; Rachlin to industry (ADI) ([Ryan Sullenberger, Google Scholar](https://scholar.google.com/citations?user=a_r9lGwAAAAJ&hl=en); [Charles Wynn, Google Scholar](https://scholar.google.com/citations?user=_mJx75YAAAAJ&hl=en); [Sumanth Kaushik, Google Scholar](https://scholar.google.com/citations?user=da2bvwcAAAAJ&hl=en)). No arXiv, SPIE, or MIT LL technical-report TALC follow-on surfaced.

### 4.2 The 2023 technology highlight repeats 2019 verbatim

MIT LL's **2023 TALC Technology Highlight (TVO.18)** is, in its technical content, *identical* to the 2021 description. It still lists the same key feature — "Achieves communications at an **8 foot range** using a low-powered laser, with the potential to achieve significantly longer ranges (**>10 m**) using alternate configurations" — the same 1.907 µm wavelength, the same Mach-1 sweep concept, the same single 2019 *Optics Letters* reference, and the same "PATENTS PENDING US2021/0217402A1, WO2020/180392A2" line (even though US11,082,127B1 had already granted in 2021) ([TALC 2023 Technology Highlight, MIT LL](https://www.ll.mit.edu/sites/default/files/other/doc/2023-02/TVO_Technology_Highlight_18_TALC.pdf)). The carry-over of stale "patents pending" text and the 8-foot/>10 m framing indicate the public status of TALC in 2023 was **unchanged from 2019** — it remained a benchtop-scale demonstrated technology offered for licensing, not a fielded system.

### 4.3 R&D 100 Award (2019) and technology-readiness level

TALC won a **2019 R&D 100 Award** in the Process/Prototyping category ([TALC, R&D World 2019 winner](https://www.rdworldonline.com/rd-100-2019-winner/targeted-acoustic-laser-communication-talc/); [Ten Lincoln Laboratory technologies earn 2019 R&D 100 Awards, MIT LL](https://www.ll.mit.edu/news/ten-lincoln-laboratory-technologies-earn-2019-rd-100-awards)). The citation described it as beaming "an audio signal directly to a person across the room," with the recipient needing no receiver, and emphasized that it "represents the first time such a technique can be used **safely** around humans" and "localizes the signal in both range and angle" ([Ten Lincoln Laboratory technologies earn 2019 R&D 100 Awards, MIT LL](https://www.ll.mit.edu/news/ten-lincoln-laboratory-technologies-earn-2019-rd-100-awards)). The award materials assign **no TRL number**; the "Process/Prototyping" category and the across-the-room demonstration are consistent with roughly **TRL 4 (lab-validated prototype)** — not a fielded system. (For comparison, the related NCLUS medical program won a **2023 R&D 100 Award** and has progressed to first-in-human imaging with a commercial partner, a more mature path — see 4.6.)

### 4.4 Patent continuations / child patents: none relevant

The only patent that **cites** US11,082,127B1 is **CN113692615B** (ams AG, "mobile communication device without physical screen opening for audio") — an unrelated smartphone-speaker patent ([US11082127B1 "Cited By," Google Patents](https://patents.google.com/patent/US11082127B1/en)). There is **no continuation, divisional, or child patent** extending TALC toward longer range or modality 2 in the public USPTO record; the international PCT application (WO2020/180392A2) has lapsed ("Ceased") and the US patent is the live grant, anticipated to expire 2040 ([US11082127B1, Google Patents](https://patents.google.com/patent/US11082127B1/en)). The "similar documents" the patent system associates with TALC are academic cross-medium (air↔water) photoacoustic comms papers (Mahmud 2022/2024, Ji 2021) and the older Navy optoacoustic patents — none are TALC weaponization or range-extension filings.

### 4.5 SBIR/STTR and defense-contract activity: no TALC-specific awards

Searches of SBIR.gov-indexed award databases, SAM.gov, and HigherGov returned **no SBIR/STTR award or contract for "photoacoustic communication," "TALC," or "acoustic laser communication" to MIT LL or a commercialization partner after 2019**. General Air Force/Army SBIR solicitation PDFs and aggregator listings surfaced, but none name the technology ([2022 Army SBIR/STTR Year in Review](https://armysbir.army.mil/wp-content/uploads/2023/06/2022-SBIR-STTR-YIR.pdf); [Air Force SBIR 23.3 solicitation](https://media.defense.gov/2023/Aug/22/2003285631/-1/-1/0/AF_SBIR_233.PDF)). As an FFRDC, MIT LL is in any case not the typical SBIR recipient; its TALC work is funded through the FA8702-15-D-0001 prime, not a competed SBIR.

### 4.6 Licensing status

TALC is listed by the MIT Technology Licensing Office as **available for license** (case #20614L) and by MIT LL's Technology Ventures Office as an available technology, with explicit "Interested in accessing this technology? Contact the MIT Technology Licensing Office" calls to action ([Charles Wynn researcher page, MIT TLO](https://tlo.mit.edu/industry-entrepreneurs/researchers/charles-wynn); [TALC 2023 Technology Highlight, MIT LL](https://www.ll.mit.edu/sites/default/files/other/doc/2023-02/TVO_Technology_Highlight_18_TALC.pdf)). There is **no public record of an executed license** for TALC. By contrast, the sibling **NCLUS** medical photoacoustic technology *has* a clear commercialization path — co-developed with Massachusetts General Hospital's Center for Ultrasound Research Translation and licensed/spun toward **Sound & Bright, LLC** ([Noncontact Laser Ultrasound (NCLUS), R&D World 2023](https://www.rdworldonline.com/rd-100-2023-winner/noncontact-laser-ultrasound-nclus-for-medical-imaging/)). The contrast reinforces that the **commercially active line is medical imaging, not directed audio**.

### 4.7 Non-public venues for the range gap: no evidence

No SPIE proceeding, conference abstract, or defense acquisition notice was found indicating the 2.5 m → 500 m gap has been closed or even pursued in a follow-on program. The 500 m design remains a paper specification in the patent's FIG. 12 ([US11082127B1, Google Patents](https://patents.google.com/patent/US11082127B1/en)).

---

## Track 5 — The Classified-Variant Question (V2K Evidentiary Framework)

### 5.1 Base rate for FFRDC open-then-classified research

MIT Lincoln Laboratory is a DoD FFRDC that produces both open and classified work, but **its default for fundamental electro-optics/photoacoustics is open publication**, as the unbroken open patent/paper streams of these inventors show. The Invention Secrecy Act provides the quantitative base rate for an idea going dark after a filing: at the end of FY2025 there were **6,543 secrecy orders in total effect**, with only **102 new orders imposed that year** across the *entire* U.S. economy; in FY2021–FY2023 the annual new-order counts were 61, 87, and 125 respectively ([Invention Secrecy Statistics, FAS](https://sgp.fas.org/othergov/invention/stats.html)). Against the hundreds of thousands of applications filed annually, the probability that any given application is secrecy-ordered is well under 0.1%. Air Force-sponsored new secrecy orders specifically were 7, 6, 43, 113, and 24 across FY21–FY25 — small numbers, dominated by weapons/munitions and crypto, not communications acoustics ([Invention Secrecy Statistics, FAS](https://sgp.fas.org/othergov/invention/stats.html); [Invention Secrecy Hits Recent High, FAS](https://fas.org/publication/invention-secrecy-2018/)).

### 5.2 Secrecy orders attributable to these inventors

A secrecy-ordered application **does not publish**, so it would appear as a gap or a "notice of allowance with no public text." The positive record shows **no such gap**: Kaushik and Wynn have continuous, openly-granted patents through 2022 (Kaushik's wafer-scale satellite bus granted 2022; Wynn's non-contact-ultrasound family granted 2019–2020), and Sullenberger's patents all published normally ([Sumanth Kaushik patents, Justia](https://patents.justia.com/inventor/sumanth-kaushik); [Charles M. Wynn patents, Justia](https://patents.justia.com/inventor/charles-m-wynn)). Critically, the TALC patent **itself was allowed to publish in full** — including the 500 m / 7 kW long-range design and the skin/modality-2 discussion — which is the strongest single piece of evidence that the government did not regard the concept as warranting secrecy ([US11082127B1, Google Patents](https://patents.google.com/patent/US11082127B1/en)).

### 5.3 Defense contract notices for TALC-adjacent work after 2019

No SAM.gov or USASpending award for photoacoustic/acoustic-laser communication to MIT LL or a partner was found after 2019. The only contract vehicle that funds the work is the **FA8702-15-D-0001 FFRDC prime** ($25B ceiling, sole-source to MIT, place of performance Lexington MA, ordering period extended to Feb 2030) — the same unclassified vehicle named in the patent's Government Support clause ([FA8702-15-D-0001 contract record, HigherGov](https://www.highergov.com/idv/FA870215D0001/); [US11082127B1, Google Patents](https://patents.google.com/patent/US11082127B1/en)). This is expected for an FFRDC and is not evidence of a dedicated TALC weaponization program.

### 5.4 Congressional testimony / DoD budget / DARPA program lines

No TALC mention was found in congressional testimony, DoD budget justification (P/R-docs), or DARPA program descriptions. The contemporaneous *directed-audio* defense effort of this era was the **Joint Non-Lethal Weapons Program's Laser-Induced Plasma Effect (LIPE)** — a *different* and *publicly disclosed* program that TALC's patent explicitly distinguishes itself from and criticizes as unsafe (it ionizes air and needs very high power) ([US11082127B1, Google Patents](https://patents.google.com/patent/US11082127B1/en)). The patent's own background section openly cites the 2018 Ars Technica "shouting will-o'-the-wisp" coverage of LIPE, demonstrating that the relevant weaponized program was unclassified press, not a hidden TALC variant ([US11082127B1, Google Patents](https://patents.google.com/patent/US11082127B1/en)).

### 5.5 SOCOM Ignite "non-RF squad comms" challenge: an open student exercise

The closest SOCOM touchpoint is the **SOCOM Ignite** program — an annual MIT LL-hosted *educational* program in which military-academy and ROTC cadets design prototypes against SOF-posed challenges. The **FY24 challenge set, sponsored by USASOC, explicitly included "Develop non-RF means of communicating within a squad"** ([FY24 SOCOM Ignite Operator Challenges, MIT LL](https://ignite.ll.mit.edu/ignite/operator-challenges-fy24)). This is the item the tasking refers to. Its outcome: it was one of ~13 student team challenges presented at the April 2024 closing ceremony; the public write-up highlights other winning prototypes (casualty-triage AI, hybrid drone/ground vehicles, indoor lidar navigation) and does **not** report a TALC-based or photoacoustic solution, nor a "winner" of the non-RF comms challenge specifically ([SOCOM Ignite students generate forward-looking prototypes, MIT LL](https://www.ll.mit.edu/news/socom-ignite-students-generate-forward-looking-prototypes)). The challenge **did not recur in the FY26 challenge list**, which is dominated by autonomy, CUAS, maritime, and AI topics ([FY26 SOCOM Ignite Challenges, MIT LL](https://ignite.ll.mit.edu/ignite/operator-challenges-fy26)). There is no indication MIT LL fielded TALC into this challenge or that it produced a classified follow-on — it is an open, unclassified pedagogical exercise. The existence of a SOF *desire* for non-RF squad comms is real; evidence that TALC fulfilled it is absent.

### 5.6 Synthesis: the V2K framework applied to TALC

Applying the same standard used for the microwave-auditory (V2K) literature — demand primary documents, distinguish demonstrated results from claims, quantify base rates, and treat "absence of public evidence" as weak — TALC comes out **cleaner than V2K on every axis**: it has a real peer-reviewed demonstration (2.5 m, conversational level), a fully-published patent including its most ambitious design, an explicit eye/skin-safety basis, and an inventor team whose continuous open output shows no sign of going dark. The genuine unknowns are (a) whether the 500 m design was ever built (no public evidence either way) and (b) the exact internal status of modality 2 (the physics says it is unfavorable, and the lab's skin-photoacoustic effort went to medical imaging). Neither unknown requires positing a classified weaponization program; both are adequately explained by ordinary R&D prioritization.

---

## Bottom-Line Assessment

| Question | Finding | Confidence |
|---|---|---|
| Did TALC advance after 2019? | No public advance; 2023 highlight = 2019; no follow-on papers/patents | High |
| Is the 500 m range a physics barrier? | No — engineering (7 kW, beam-steering, platform); patent gives the design | High |
| Is the "46,000×" power figure right? | No — correct scaling is ~69× (P ∝ A√D/√r, not 1/r²) | High |
| Was modality 2 (skin) demonstrated? | No; native output is MHz ultrasonic; audio conversion inefficient | High |
| Is there a classified TALC weapon variant? | No public evidence; patent published in full incl. long-range design | Moderate-High (absence of evidence) |
| Did SOCOM adopt TALC for non-RF comms? | No evidence; only an open FY24 student design challenge existed | High |

The dominant, evidence-based reading is that TALC is a clever, safety-constrained, lab-validated demonstration whose primary inventors moved on to imaging spectrometry, medical laser-ultrasound, and satellite/data-science work, and whose more dramatic possibilities (500 m range, in-skin audio) remain unrealized specifications rather than hidden capabilities.
