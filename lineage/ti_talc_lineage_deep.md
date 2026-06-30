# The Optoacoustic Audio-Delivery Lineage: Navy 2006-2009 Patents → MIT Lincoln Lab TALC (2019/2020)

**A deep-research excavation of the directed/photoacoustic audio lineage, the 2009-2019 gap, and the surrounding military context**

*Compiled June 30, 2026. All factual claims carry inline source links.*

---

## Executive Summary

The two U.S. Navy "optoacoustic communication" patents of 2006-2009 and MIT Lincoln Laboratory's 2019/2020 Targeted Acoustic Laser Communication (TALC) system are **not the same technology, and they were not aimed at the same receiver.** The Navy patents describe converting laser light into *underwater* sound at an air/water interface to talk to *submarines*; TALC converts laser light into *airborne* sound in ambient water vapor next to *a human ear*. They share the underlying physics — the photoacoustic (optoacoustic) effect, in which absorbed light produces sound — and they share a small community of acoustics researchers, but the Navy work is a maritime communications program and TALC is a directed person-to-person audio program ([US7613074, Google Patents](https://patents.google.com/patent/US7613074B1/en); [TALC patent US20210217402A1, Google Patents](https://patents.google.com/patent/US20210217402A1/en)).

The single strongest documented bridge across the "10-year gap" is the **Jiang et al. 2018 paper from Guilin University of Electronic Technology in China**, which MIT Lincoln Laboratory cites because it was the most directly relevant prior art on *speech-carrying* optoacoustic modulation — but it, too, was an *underwater*-lineage paper, not a human-ear paper ([Results in Physics 2018, ScienceDirect](https://www.sciencedirect.com/science/article/pii/S2211379717322209); [Guilin University affiliation, PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7348878/)).

A separate, contemporaneous, and **physically distinct** military program — the Joint Non-Lethal Weapons Program's Laser-Induced Plasma Effect (LIPE / NL-LIPE) — was the "shouting will-o'-the-wisp" project covered by the press in 2018. TALC's own patent explicitly distinguishes itself from LIPE and criticizes LIPE as unsafe (ionizing plasma, very high power). They are different approaches to the same goal of creating sound at a distance ([Defense One, 2018](https://www.defenseone.com/technology/2018/03/us-military-making-lasers-create-voices-out-thin-air/146824/); [TALC patent](https://patents.google.com/patent/US20210217402A1/en)).

One premise in the original tasking is **factually incorrect and is corrected below**: Flanagan's second patent, **US3,647,970, is not a hearing/neurophone device — it is a speech-waveform compression and secure-transmission system.** The Neurophone is the *first* Flanagan patent, US3,393,279 ([US3647970, Google Patents](https://patents.google.com/patent/US3647970A/en)).

---

## Track 1 — The Navy Patents: Full Excavation

### 1.1 The two patents and their inventors

| Patent | Title | Filed | Granted | Inventors | Assignee |
|---|---|---|---|---|---|
| **US7,505,366** (B1) | Method for linear optoacoustic communication and optimization | 2006-06-16 | 2009-03-17 | Fletcher A. Blackmon, Lee E. Estes, Gilbert Fain | U.S. Secretary of the Navy |
| **US7,613,074** (B1) | Non-linear optoacoustic narrowband communications technique | 2006-01-03 | 2009-11-03 | Fletcher A. Blackmon, Lee E. Estes, Gilbert Fain, Lynn T. Antonelli | U.S. Secretary of the Navy |

The inventor and assignee data come directly from the patent records ([US7613074, Google Patents](https://patents.google.com/patent/US7613074B1/en); [US7505366 abstract via Justia inventor page for Fletcher A. Blackmon](https://patents.justia.com/inventor/fletcher-a-blackmon)).

### 1.2 Which lab/command — NRL, SPAWAR, or ONR?

**Neither NRL nor SPAWAR — the lead inventor is at the Naval Undersea Warfare Center (NUWC), Newport, Rhode Island, in the Sensors and Sonar Systems / Science & Technology Division.** Fletcher Blackmon's companion peer-reviewed work lists his affiliation as "Naval Undersea Warfare Center, 1176 Howell Street, Newport, Rhode Island 02841" ([Antonelli & Blackmon, J. Acoust. Soc. Am. 2004, PubMed](https://pubmed.ncbi.nlm.nih.gov/15658691/)). An NDIA Undersea Warfare Conference profile describes Blackmon's "34+ year career" at NUWC Newport advancing "underwater acoustic communication, laser-based opto-acoustic communication, and acousto-optic communication systems," and notes he is now also a **Deputy ONR 321 Maritime Sensing Program Officer** ([NDIA USW Conference newsletter](https://www.ndia.org/-/media/sites/ndia/meetings-and-events/2024/3/usw-spring/4260-newsletter-v9.pdf?download=1)). So the institutional chain is **NUWC Newport (performing lab) with ONR (Office of Naval Research) sponsorship**, not NRL or SPAWAR — though SPAWAR/Navy did separately patent a related "Radio Frequency Optical Acoustic Communication Modem" out of SSC Pacific years later ([US20200044371A1, Google Patents](https://patents.google.com/patent/US20200044371A1/en)).

### 1.3 Stated application

**Underwater (maritime), not air, and explicitly not directed at humans.** Both patents describe a "non-contact optoacoustic communications downlink from an in-air platform to a submerged platform" — i.e., from an aircraft or surface vessel down to a **submarine or unmanned undersea vehicle.** The stated problem is that submarines historically had to surface or deploy sonobuoys to receive high-rate communications, and these patents aimed to let an aircraft "talk" to a submerged platform "at speed and depth" via a laser striking the water surface ([US7613074, Google Patents](https://patents.google.com/patent/US7613074B1/en); [Blackmon et al., "Linear optoacoustic underwater communication," PubMed](https://pubmed.ncbi.nlm.nih.gov/15989059/)). The non-linear patent explicitly markets the technique as "a non-contact, **covert**, optical method" eliminating "non-disposable tethered sound sources from the air or disposable resources such as sonobuoys" ([US7613074, Google Patents](https://patents.google.com/patent/US7613074B1/en)).

### 1.4 Wavelength, medium, and physics

- **Medium: water** (the sound is generated *in* the water, at the air/water interface).
- **Wavelength: ~1050-1064 nm** — the non-linear patent specifies "Nd:Glass or YAG with a wavelength of 1050-1064 nm," focused to a small spot on or just below the water surface ([US7613074, Google Patents](https://patents.google.com/patent/US7613074B1/en)).
- **Two regimes:** In the *linear* regime (US7,505,366), laser pulses simply heat the water, producing sound proportional to laser power, with low conversion efficiency. In the *non-linear* regime (US7,613,074), the laser vaporizes and optically breaks down (ionizes) the water, creating a shock wave and oscillating cavitation bubbles whose collapse generates much louder, broadband sound; the repetition rate is varied to place tonal energy (M-ary FSK / frequency-hopped spread spectrum) ([US7613074, Google Patents](https://patents.google.com/patent/US7613074B1/en)).

### 1.5 Power levels and demonstrated range

The patents are method/scheme patents and emphasize *optimization of range* rather than reporting a single demonstrated number; the companion 2005 *Applied Optics* paper "Linear optoacoustic underwater communication" (Appl. Opt. 44, 3833-3845) addresses "the communication range that can be achieved" and uses **oblique laser-beam incidence at the air-water interface** to extend in-air standoff range from the laser source to the in-water receiver ([PubMed 15989059](https://pubmed.ncbi.nlm.nih.gov/15989059/); [referenced as Blackmon, Estes & Fain, Appl. Opt. 44:3833-3845, NSF PAR](https://par.nsf.gov/servlets/purl/10333776)). Independent later analyses of this lineage cite the sound-pressure levels achievable: roughly **up to ~140 dB re 1 µPa for the linear regime, and over ~210 dB re 1 µPa at 1 m for the non-linear regime** — the latter being why the non-linear approach is preferred for reaching deep receivers ([arXiv 2201.08540, optoacoustic node localization](https://arxiv.org/pdf/2201.08540)). These are *underwater* sound pressure levels, not airborne dB-SPL figures, and are not directly comparable to TALC's "60 dB conversation-level" airborne figure.

### 1.6 What happened after — follow-on work and a broader program

These patents sit inside a **sustained, multi-decade NUWC/ONR optoacoustic and acousto-optic comms effort**, not a one-off:
- A related Navy patent, **US6,859,419**, covers the *reverse* (acousto-optic) link — reading an underwater acoustic signal optically from the air by interrogating the air/water interface ([Justia, Blackmon inventor record](https://patents.justia.com/inventor/fletcher-a-blackmon)).
- Years later, Navy SSC Pacific patented a "Radio Frequency Optical Acoustic Communication Modem" ([US20200044371A1](https://patents.google.com/patent/US20200044371A1/en)).
- The field continued to grow academically (cross-medium photoacoustic comms by Mahmud et al. 2022/2024, Ji et al. 2021, Tasnim et al. 2023), all of which the TALC patent lists as similar documents ([TALC patent similar-documents list](https://patents.google.com/patent/US20210217402A1/en)).
- Blackmon's continued role as an **ONR 321 program officer** indicates ongoing Navy investment in maritime sensing/communications ([Blackmon LinkedIn / NDIA profile](https://www.ndia.org/-/media/sites/ndia/meetings-and-events/2024/3/usw-spring/4260-newsletter-v9.pdf?download=1)).

### 1.7 Is there a classified program behind these?

There is **no public evidence of a classified human-directed optoacoustic program** of which these patents are "the public surface." The patents carry the standard "Statement of Government Interest" (manufactured/used by or for the U.S. Government) but are **unclassified, publicly granted, fee-paying patents** that openly describe a maritime mission ([US7613074, Google Patents](https://patents.google.com/patent/US7613074B1/en)). The "covert" language refers to the low-observable nature of a laser-to-submarine downlink, not to a covert program against humans. The genuinely weapons-adjacent, human-directed laser-audio effort of this era is a *different* program — the Joint Non-Lethal Weapons Program's LIPE (see Track 5) — which was publicly disclosed, not classified ([Defense One, 2018](https://www.defenseone.com/technology/2018/03/us-military-making-lasers-create-voices-out-thin-air/146824/)).

---

## Track 2 — The 2009-2019 Gap

### 2.1 The honest finding on the "gap"

The premise of a mysterious 10-year void is partly an artifact of conflating two different research lines. **Underwater** optoacoustic comms continued steadily and openly throughout 2009-2019 (Navy patents, academic follow-ons, and the Chinese Jiang work). **Human-directed airborne** photoacoustic audio was, in this period, pursued mainly through the *plasma* route (JNLWP/LIPE), not the *water-vapor-absorption* route that TALC would later use. TALC's water-vapor-absorption insight (using a 1.9 µm thulium laser tuned to an H₂O absorption line at *eye-safe* power) is what MIT Lincoln Lab presents as genuinely new in 2019 ([Sullenberger, Kaushik & Wynn, Opt. Lett. 2019, PubMed](https://pubmed.ncbi.nlm.nih.gov/30702694/); [MIT LL news, 2019](https://www.ll.mit.edu/news/laser-can-deliver-messages-directly-your-ear-across-room)).

### 2.2 DARPA / SBIR / service-lab activity

No public DARPA BAA specifically named "photoacoustic communication" or "disadvantaged receiver audio" surfaced for 2009-2019; DARPA solicitation databases of the period reflect unrelated acoustic/analog programs (e.g., the 2015 LADS analog-emissions security program) rather than directed-audio delivery ([Security Ledger on DARPA LADS, 2015](https://securityledger.com/2015/10/pentagon-looks-to-analog-monitoring-to-secure-iot/)). The military's directed-audio investment in this window flowed through the **Joint Non-Lethal Weapons Program (JNLWP/JNLWD)**, which funded the LIPE plasma-acoustic effort and the Distributed Sound and Light Array (DSLA) hailing/warning device ([DSLA fact sheet, JIFCO/DoD](https://jifco.defense.gov/Press-Room/Fact-Sheets/Article-View-Fact-sheets/Article/577990/distributed-sound-and-light-array/); [Defense Media Network, JNLWP](https://www.defensemedianetwork.com/stories/the-joint-non-lethal-weapons-program/4/)).

### 2.3 Jiang et al. 2018 — the citation that bridges the gap

The single 2018 paper most directly bridging the Navy lineage to TALC is **Jiang Hongyan, Qiu Hongbing, He Ning, Liao Xin, "Research on the optoacoustic communication system for speech transmission by variable laser-pulse repetition rates," *Results in Physics* 9 (2018): 1291-1296** ([ScienceDirect](https://www.sciencedirect.com/science/article/pii/S2211379717322209)). All authors are at **Guilin University of Electronic Technology (GUET), Guilin 541004, China** — School of Information and Communication / Guangxi Key Laboratory of Wireless Wideband Communication and Signal Processing ([author affiliation via PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7348878/)). Full analysis in Track 4.

### 2.4 Non-US programs (China, Russia, Israel)

- **China:** The GUET group (Jiang et al.) is the most visible non-US optoacoustic-speech effort of the period; their references are dominated by laser-induced-breakdown/underwater-acoustic physics, situating them in the *underwater* lineage rather than human-ear delivery ([ScienceDirect reference list](https://www.sciencedirect.com/science/article/pii/S2211379717322209)).
- **Russia (historical):** The non-linear Navy patent itself credits the **late-1970s Soviet researcher Lyamshev** with pioneering laser-intensity-modulation pulse trains for linear-regime optoacoustic sound, and a Russian patent RU2134023C1 (1999) on two-way communication with an underwater object appears in the TALC similar-documents list — again, underwater, not human-directed ([US7613074, Google Patents](https://patents.google.com/patent/US7613074B1/en); [TALC patent similar documents](https://patents.google.com/patent/US20210217402A1/en)).
- **Israel:** No public photoacoustic-audio-to-humans program from this period surfaced in this research.

---

## Track 3 — The Flanagan-to-Now "Missing Link" (and a corrected premise)

### 3.1 Flanagan US3,647,970 — what it actually claims (premise correction)

**US3,647,970, "Method and System for Simplifying Speech Waveforms" (Flanagan, filed Aug 29 1968, granted Mar 7 1972), is a speech-compression and secure-transmission invention — not a hearing or neurophone device.** It converts a speech waveform into a constant-amplitude square wave (via tuned high-pass filters with a 6 dB/octave slope from 0-15,000 Hz, followed by amplifier+clipper stages), so that the *zero-crossing transitions* carry the speech information; it pairs this with a single-sideband multi-channel radio transmitter/receiver "for transmitting secure speech information" ([US3647970, Google Patents](https://patents.google.com/patent/US3647970A/en)).

This is **categorically different** from the *first* Flanagan patent, **US3,393,279 ("Nervous System Excitation Device," the "Neurophone")**, which amplitude-modulates a ~40 kHz ultrasonic carrier with audio and couples it to the body so the audio is perceived without normal hearing ([EDN, "Hear with Ultrasound Using a Flanagan Neurophone"](https://www.edn.com/hear-with-ultrasound-using-a-flanagan-neurophone/)). **There is no documented technical link between US3,647,970 (speech compression) and the optoacoustic/TALC lineage; the relevant Flanagan device for directed-audio history is US3,393,279, the ultrasonic-coupling Neurophone.** TALC also does not use Flanagan's ultrasonic-contact method — TALC's primary modality is non-contact airborne sound from laser-heated water vapor ([TALC patent](https://patents.google.com/patent/US20210217402A1/en)).

### 3.2 Government study of Flanagan's device, 1968-2000

No primary-source government technical evaluation of the Flanagan Neurophone surfaced in this research; references to military interest are confined to popular/enthusiast accounts (KeelyNet-style archives) and cannot be treated as authoritative ([Scribd compilation of Neurophone articles](https://www.scribd.com/document/857973191/Patrick-FLANAGAN-Neurophone-II-Several-Articles-From-Keelynet-com-Archives)). This is a genuine documentation gap.

### 3.3 Lenhardt 1991 *Science* — funding and any DoD connection

The paper is **M. L. Lenhardt, R. Skellett, P. Wang, A. M. Clarke, "Human ultrasonic speech perception," *Science* 253(5015):82-85, 5 July 1991**, from the Department of Otolaryngology, Medical College of Virginia (Virginia Commonwealth University) ([PubMed 2063208](https://pubmed.ncbi.nlm.nih.gov/2063208/)). PubMed classifies its funding as **"Research Support, Non-U.S. Gov't"**, i.e., **no documented U.S. DoD funding** ([PubMed 2063208](https://pubmed.ncbi.nlm.nih.gov/2063208/)). (Note: a follow-up 1992 *Science* comment/reply thread on "Ultrasonic Hearing" carries NIH/NSF/McKnight/NIMH acknowledgments, but those belong to *unrelated authors* in the same issue, not to Lenhardt's group — they should not be misread as DoD support for Lenhardt ([Science 255(5051):1584, PDF](https://www.science.org/doi/pdf/10.1126/science.255.5051.1584.b)).)

### 3.4 The saccule pathway vs. cochlear bone conduction — and TALC modality 2

Lenhardt's central scientific claim is that humans can perceive ultrasound (20-100 kHz) delivered by **bone conduction at the mastoid**, perceiving frequencies well above the normal 20 kHz air-conduction limit (subjects detected signals up to ~62.5 kHz) ([Lenhardt 1991, PubMed 2063208](https://pubmed.ncbi.nlm.nih.gov/2063208/); [Chalmers ODR review of bone-conducted ultrasonic hearing](https://odr.chalmers.se/server/api/core/bitstreams/ed0ec3d6-c702-4008-bd94-a9b5f8273f85/content)). To explain how high-frequency-deaf subjects still perceive ultrasound, Lenhardt proposed **two candidate pathways**: (a) a part of the cochlea responding directly to ultrasound, or (b) **a non-cochlear inner-ear organ — the saccule — sensitive to >20 kHz vibration** transmitting to the brain; Lenhardt favored the latter (saccular) hypothesis ([Chalmers ODR review](https://odr.chalmers.se/server/api/core/bitstreams/ed0ec3d6-c702-4008-bd94-a9b5f8273f85/content)).

A competing, more conservative interpretation — argued in the 1992 *Science* exchange — is that ordinary even-order **nonlinearity in the transducer-to-skull path demodulates** the ultrasonic-carried speech back into audible-range bone-conducted vibration that the **normal cochlea** transduces; under this view no exotic saccular channel is needed ([Science 255(5051):1584 comment, PDF](https://www.science.org/doi/pdf/10.1126/science.255.5051.1584.b); ["Nonlinear explanation for bone-conducted ultrasonic hearing," ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0378595505000481)).

**Relationship to TALC modality 2 (skin absorption):** TALC's patent lists three conversion modalities, the second being "absorption of light by the receiver's skin and subsequent transmission to the inner ear," and elsewhere notes signals "can also use transmission pathways like those in 'bone conduction,' with a mechanical oscillator stimulating the ear cartilage from which sound is ultimately conducted to the inner ear" ([TALC patent](https://patents.google.com/patent/US20210217402A1/en)). **Physically, TALC modality 2 is a bone-/tissue-conduction pathway: the photoacoustic pulse is generated in/at the skin and travels mechanically to the inner ear — most naturally interpreted as the conventional cochlear bone-conduction route, not specifically the saccular ultrasound pathway Lenhardt hypothesized.** TALC's airborne audio is in the normal 20 Hz-20 kHz range (it cites modulation "20 Hz to ~20 kHz"), so it does not require the >20 kHz ultrasonic regime where the saccule debate lives ([TALC patent](https://patents.google.com/patent/US20210217402A1/en)). The two are therefore *analogous mechanical-conduction concepts* but operate in different frequency regimes and via (most likely) different end-organs.

### 3.5 The 1968-2006 gap in non-contact audio-to-humans

Between Flanagan's era and the 2006 Navy patents, the documented thread for *non-contact* audio-to-humans runs primarily through **microwave-auditory ("Frey effect")** research and **ultrasonic bone/air conduction**, not photoacoustics:
- Microwave auditory effect (Frey 1961; Sharp & Guy 1970s) demonstrated microwave pulses perceived as clicks/words — but the TALC patent notes these were limited to "barely audible clicks (no complex messages)" and could not localize an individual ([TALC patent background](https://patents.google.com/patent/US20210217402A1/en); [bionet.neuroscience archive summary](https://groups.google.com/g/bionet.neuroscience/c/oUg_UWfnJEU/m/Cvs13RkwQLkJ)).
- Ultrasonic/parametric airborne audio matured commercially (e.g., Holosonics Audio Spotlight; American Technology/LRAD), and the TALC patent explicitly distinguishes its optical approach from these phased-array/parametric systems on grounds of diffraction-limited spot size and range ([TALC patent](https://patents.google.com/patent/US20210217402A1/en)). A representative ultrasonic-carrier patent of the gap, **US6,631,196**, covers using an ultrasonic carrier with air-nonlinearity demodulation or bone conduction ([US6631196B1, Google Patents](https://patents.google.com/patent/US6631196B1/en)).

So the "38-year gap" is better described as a period dominated by *microwave-auditory* and *ultrasonic* directed-audio approaches; the *photoacoustic-in-air-to-human-ear* approach is genuinely a late development that TALC pioneered for safe operation around people ([MIT LL news, 2019](https://www.ll.mit.edu/news/laser-can-deliver-messages-directly-your-ear-across-room)).

---

## Track 4 — The Jiang et al. 2018 Paper: Full Analysis

| Question | Finding | Source |
|---|---|---|
| **Authors** | Jiang Hongyan, Qiu Hongbing, He Ning, Liao Xin | [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S2211379717322209) |
| **Institution / country** | Guilin University of Electronic Technology (GUET), Guilin 541004, **China** — School of Information & Communication / Guangxi Key Lab of Wireless Wideband Communication & Signal Processing | [PMC author affiliation](https://pmc.ncbi.nlm.nih.gov/articles/PMC7348878/) |
| **What they demonstrated** | An optoacoustic communication *system for speech transmission* by **varying the laser-pulse repetition rate** to encode/carry speech via the optoacoustic effect | [ScienceDirect title/abstract](https://www.sciencedirect.com/science/article/pii/S2211379717322209) |
| **Laser / medium** | Laser-induced acoustic generation in **water** (their reference list centers on "laser generated acoustic emission in water," laser-induced breakdown spectroscopy, and pulse-duration effects on laser-generated acoustic shock waves) — i.e., the *underwater* optoacoustic lineage, not human-ear airborne audio | [ScienceDirect reference list](https://www.sciencedirect.com/science/article/pii/S2211379717322209) |
| **Range / power** | Reported as a system/simulation-and-proof-of-concept study of repetition-rate modulation for speech; it is a physics/communications-system paper rather than a long-range field demonstration | [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S2211379717322209) |

### 4.5 Why does MIT Lincoln Lab cite a 2018 Chinese paper in its 2020 patent?

Because **Jiang et al. was the closest published prior art on the specific idea TALC needed to differentiate from: using *variable laser-pulse repetition rate* to carry *speech* via the optoacoustic effect.** US patent practice requires disclosing the nearest prior art, and the GUET paper directly addressed optoacoustic *speech* (not just tones) by repetition-rate modulation. MIT LL's novelty claim is not "optoacoustic speech" per se — that existed (Jiang; and the Navy's repetition-rate/M-ary FSK schemes) — but rather **doing it in air, next to a human ear, eye-safely, with localization via beam-sweeping at Mach 1** ([TALC patent, citing Jiang et al. 2018 among non-patent and similar references](https://patents.google.com/patent/US20210217402A1/en); [Opt. Lett. 2019 novelty framing](https://pubmed.ncbi.nlm.nih.gov/30702694/)). The citation thus marks the boundary between "optoacoustic speech existed" and "TALC's safe, human-directed, localized implementation is new."

---

## Track 5 — The Weaponization Question

### 5.1 TALC's stated applications and the "disadvantaged receiver" framing

The MIT LL technology page lists hailing/warning, localized communications in crowds, and theater/lecture-hall translation, plus consumer uses (smartphones, an alternative to earbuds) ([TALC technology page, MIT LL](https://www.ll.mit.edu/partner-us/available-technologies/targeted-acoustic-laser-communication-talc)). The patent's repeated use of **"disadvantaged user/receiver"** — defined in the patent as "a person without any electronic or mechanical detectors" — is consistent with both benign (a person without a radio) and military (a combatant without comms gear) readings; the patent itself frames applications as "communications across noisy rooms, hail and warn applications," "surreptitious or covert communications," secure key distribution, and **location-proving** ([TALC patent](https://patents.google.com/patent/US20210217402A1/en)).

### 5.2 The 2018 "shouting will-o'-the-wisp" program (Ars Technica reference)

That program is the **Laser-Induced Plasma Effect (LIPE / NL-LIPE)** run by the **DoD Joint Non-Lethal Weapons Program (JNLWD)**, led by technology-division chief **David Law**. It works in **two stages**: a femtosecond laser ionizes air into a plasma ball, then a second nanosecond laser modulates that plasma to produce light and sound at a distant point ([Defense One, 2018](https://www.defenseone.com/technology/2018/03/us-military-making-lasers-create-voices-out-thin-air/146824/); [Military Times, 2018](https://www.militarytimes.com/news/your-military/2018/03/22/the-future-of-nonlethal-laser-weapons-dazzling-lights-to-talking-plasma-balls/)). Law described creating the effect at ~1 km with a 5-inch mirror and ~5 km with an 8-inch mirror, with plasmas created at "20 or 30 kilometers," and stated they were "this close" to intelligible speech, hoping for it "within the next three years" ([Defense One, 2018](https://www.defenseone.com/technology/2018/03/us-military-making-lasers-create-voices-out-thin-air/146824/)). 

**Crucially, LIPE is a different physical mechanism than TALC, and TALC's patent explicitly distinguishes and criticizes it:** the patent calls out LIPE's "use of ionizing radiation for producing sound and the need for very high power lasers" as "safety concerns," positioning TALC's eye-safe, non-ionizing water-vapor-absorption approach as the safer alternative ([TALC patent background](https://patents.google.com/patent/US20210217402A1/en)). Whether LIPE achieved intelligible speech after 2018 is not documented in retrieved public sources; the JNLWP's fielded directed-audio hardware of the era is the non-laser DSLA hailing device ([DSLA fact sheet, JIFCO/DoD](https://jifco.defense.gov/Press-Room/Fact-Sheets/Article-View-Fact-sheets/Article/577990/distributed-sound-and-light-array/)).

### 5.3 SOCOM interest in photoacoustic / directed audio

No public record was found of **SOCOM directly testing TALC**. However, there is a relevant institutional channel: MIT Lincoln Laboratory runs the **SOCOM Ignite** program with U.S. Special Operations Command, and one of its standing challenges is to "develop a **non-RF means of communicating within a squad**" — precisely the niche directed-laser audio would fill — with Lincoln Lab scientists serving as technical mentors ([MIT LL, SOCOM Ignite](https://www.ll.mit.edu/news/military-students-innovate-technology-solutions-us-special-operations-command); [USSOCOM Ignite expansion](https://www.ll.mit.edu/news/ussocom-ignite-truly-joint-expanding-opportunities)). This shows SOCOM demand for non-RF/covert local comms and an active MIT-LL-to-SOCOM pipeline, but it is **circumstantial, not a documented TALC procurement.**

### 5.4 TALC and the Joint Non-Lethal Weapons Program (JNLWP)

No document was found tying **TALC** to the **JNLWP**. The JNLWP's laser-audio work is the *separate* LIPE/plasma program, and the JNLWP also fields DSLA for hail-and-warn ([Defense One, 2018](https://www.defenseone.com/technology/2018/03/us-military-making-lasers-create-voices-out-thin-air/146824/); [DSLA fact sheet](https://jifco.defense.gov/Press-Room/Fact-Sheets/Article-View-Fact-sheets/Article/577990/distributed-sound-and-light-array/)). The closest *thematic* overlap is that both JNLWP-LIPE and TALC pursue "directed audio at a distance for hail-and-warn," but they are institutionally and physically distinct: JNLWP-LIPE is a non-lethal-weapons plasma program, while TALC is an Air-Force-funded MIT LL communications technology ([TALC government support: Grant FA8702-15-D-0001, U.S. Air Force](https://patents.google.com/patent/US20210217402A1/en)).

---

## Cross-Track Synthesis: The Actual Lineage

1. **Common physics, different missions.** The optoacoustic/photoacoustic effect (light absorbed → sound) is the through-line from Alexander Graham Bell's 1880 photophone (cited in the TALC patent) to the Navy patents to TALC ([TALC patent](https://patents.google.com/patent/US20210217402A1/en)). But the Navy patents generate sound *in water for submarines*, while TALC generates sound *in air next to a human ear*.

2. **TALC funding is U.S. Air Force, performer is MIT Lincoln Lab.** TALC was "made with Government support under Grant No. FA8702-15-D-0001 awarded by the U.S. Air Force"; inventors Charles Wynn, Yaron Rachlin, Ryan Sullenberger, Sumanth Kaushik; assigned to MIT ([TALC patent](https://patents.google.com/patent/US20210217402A1/en)). The Navy patents are NUWC Newport / ONR. **There is no shared assignee or shared funding line between the Navy patents and TALC.**

3. **The documented bridge is scientific, not programmatic.** TALC cites the Navy non-linear patent (US7,613,074), the Chinese Jiang 2018 speech paper, and the broader underwater-optoacoustic literature as prior art — establishing intellectual lineage — but no contract, program, or personnel transfer linking the Navy program to TALC was found ([TALC patent citations/similar documents](https://patents.google.com/patent/US20210217402A1/en)).

4. **The "weaponization" thread is real but runs through a different program.** The human-directed, hail-and-warn laser-audio weapon is JNLWP's plasma-based LIPE, which TALC explicitly distinguishes itself from on safety grounds. TALC's military relevance is best evidenced by its "disadvantaged receiver" doctrine language, its "hail and warn" framing, and the SOCOM Ignite "non-RF squad comms" demand signal — not by any disclosed JNLWP/SOCOM TALC contract ([TALC patent](https://patents.google.com/patent/US20210217402A1/en); [SOCOM Ignite](https://www.ll.mit.edu/news/military-students-innovate-technology-solutions-us-special-operations-command)).

## Key Corrections to the Original Tasking Premises

- **Flanagan US3,647,970 is NOT a hearing device.** It is "Method and System for Simplifying Speech Waveforms" — speech compression + secure SSB transmission. The Neurophone is the *first* patent, US3,393,279 ([US3647970](https://patents.google.com/patent/US3647970A/en)).
- **The Navy optoacoustic lab is NUWC Newport / ONR**, not NRL or SPAWAR (though Navy SSC Pacific later filed a separate, related modem patent) ([NDIA profile](https://www.ndia.org/-/media/sites/ndia/meetings-and-events/2024/3/usw-spring/4260-newsletter-v9.pdf?download=1); [US20200044371A1](https://patents.google.com/patent/US20200044371A1/en)).
- **Lenhardt 1991 shows no documented DoD funding** (PubMed: "Research Support, Non-U.S. Gov't") ([PubMed 2063208](https://pubmed.ncbi.nlm.nih.gov/2063208/)).
- **The "shouting will-o'-the-wisp" program (LIPE) is distinct from TALC** and is criticized by TALC's own patent as unsafe ([Defense One](https://www.defenseone.com/technology/2018/03/us-military-making-lasers-create-voices-out-thin-air/146824/); [TALC patent](https://patents.google.com/patent/US20210217402A1/en)).

## Documented Gaps / Limitations

- No primary-source government technical evaluation of Flanagan's Neurophone (1968-2000) was located.
- No specific DARPA BAA naming "photoacoustic communication"/"disadvantaged receiver audio" (2009-2019) was located; directed-audio military investment ran through JNLWP/LIPE.
- No disclosed post-2019 SOCOM/JNLWP procurement or test of TALC specifically was located (only the circumstantial SOCOM Ignite non-RF-comms demand signal).
- Full TALC-patent non-patent citation list (including the exact Ars Technica reference) renders incompletely on Google Patents; the JNLWP/LIPE program it points to is nonetheless confirmed via Defense One and Military Times ([Defense One](https://www.defenseone.com/technology/2018/03/us-military-making-lasers-create-voices-out-thin-air/146824/)).
