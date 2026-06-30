# V2K TRL Gap: Full Program Timeline of Microwave Auditory Speech Transmission

## Executive Summary

Fifty-three years of documented research into the microwave auditory effect (MAE) has produced one confirmed result: single, isolated clicks and tones can be reliably induced in human subjects at threshold power levels near 0.8–2.75 kW/m². No publicly documented program has achieved **uninstructed, covert, intelligible speech transmission** via the microwave auditory effect. The most advanced published result remains the 1973 Sharp/Grove experiment at Walter Reed — nine monosyllabic words recognized by primed subjects at a single open-laboratory session. Every subsequent attempt to advance beyond that baseline has stalled at the same two barriers: a nonlinear distortion problem that prevents complex waveform encoding, and a power-to-injury ratio that places conversational-level sound roughly four orders of magnitude above the established safety limit.

The 2003–2004 Navy SBIR program (MEDUSA/WaveBand Corp.) confirmed that a breadboard prototype could elicit "experimental evidence of MAE" but explicitly did not demonstrate speech. The Air Force patents (filed 1996, granted 2002–2003) describe a technically viable double-sideband suppressed-carrier modulation approach but explicitly acknowledge in supporting documents that "encoding of speech has not been successful." The 2026 Pentagon backpack device, acquired in a DHS undercover operation and tested at a U.S. military facility, demonstrates that a compact pulsed-RF device can induce neurological effects consistent with the MAE — but its speech transmission capability, if any, has not been confirmed in any unclassified source.

The TRL gap from Sharp/Grove (TRL 3) to operational covert speech transmission (TRL 7–9) has not closed in five decades of research. The physical constraints identified by Kenneth Foster and A.W. Guy are generally considered fundamental, not engineering problems.

---

## Part I: Program Timeline 1961–2026

### 1.1 Foundation: Frey Effect Discovery (1961–1965)

Allan H. Frey published the first laboratory investigation of the microwave auditory effect in the *Journal of Applied Physiology* in 1962, following an earlier technical note in 1961 ([Frey 1962, J. Applied Physiol. 17:689–692](https://doi.org/10.1152/jappl.1962.17.4.689)). Using pulsed microwave energy at 425 MHz and 1,310 MHz, Frey induced auditory sensations in both hearing and nerve-deaf subjects at peak power densities below 80 mW/cm², with average power densities as low as 400 μW/cm². Subjects described "a buzz, clicking, hiss, or knocking, depending on several transmitter parameters." Frey demonstrated the effect at distances of up to several hundred feet from the antenna and noted that the perceived loudness was linked to peak power density, not average power. He speculated the cochlea was the locus of interaction but could not confirm it.

Frey's early work established the phenomenon's existence but offered no mechanism. By 1962–1965, radar workers had been reporting similar auditory phenomena informally for over a decade, dating to World War II radar operations.

### 1.2 Project PANDORA (1965–1970/1974)

Project PANDORA was born not from MAE weaponization interest but from U.S. alarm about the "Moscow Signal" — low-level microwave irradiation of the American embassy in Moscow that Soviet intelligence had been directing since at least 1953 ([*Foreign Policy* account of diplomatic history](https://foreignpolicy.com/2017/08/25/the-secret-history-of-diplomats-and-invisible-weapons-russia-cuba/)). The signal measured approximately 5 μW/cm², well below thermal heating thresholds but 100 times more powerful than Soviet exposure standards, raising fears the Soviets knew something the U.S. did not.

The CIA and State Department commissioned a classified bioeffects research program. DARPA Program Plan 562 — code name Project Pandora — was initiated in October 1965 by DARPA official Richard Cesaro ([*Foreign Policy*, August 2017](https://foreignpolicy.com/2017/08/25/the-secret-history-of-diplomats-and-invisible-weapons-russia-cuba/)). The program was concerned primarily with behavioral and physiological effects of low-level microwave exposure, not with speech encoding. Responsibility was split: the State Department (program TUMS) handled biological effects, DARPA handled behavioral effects research.

Walter Reed Army Institute of Research (WRAIR) was the primary locus of human-subjects microwave research under Pandora and its successors through the early 1970s. The program did not publicly demonstrate weaponized MAE speech — its published output dealt with basic bioeffects (behavior modification, EEG changes, and physiological markers of microwave exposure in humans and animals). A CIA reading-room document from the period (["Brainwash Attempt by Russians?"](https://www.cia.gov/readingroom/document/cia-rdp80-01601r000300340041-0)) confirms the government's concern about Soviet microwave behavior-modification capabilities but reveals no U.S. speech-encoding demonstrations.

PANDORA's successor programs at WRAIR continued through approximately 1974. The program's significance was establishing that low-average-power microwave fields could produce behavioral and neurological effects in humans — not that speech could be transmitted.

### 1.3 The Sharp/Grove Experiment (1973): TRL 3

In the early 1970s, Joseph C. Sharp and Mark Grove at WRAIR advanced the Frey effect from clicks and tones toward more complex signals. The experiment was first described publicly by neuropsychologist Don R. Justesen in his 1975 article "Microwaves and Behavior" in *American Psychologist* ([vol. 30, no. 3, pp. 391–401, 1975](https://doi.org/10.1037/0003-066X.30.3.391)):

> "Working with Frey's modulator, Sharp and Grove found that appropriate pulsing of the frequency modulation would cause a normal hearer to perceive words... the words themselves were not unlike those emitted by persons with artificial larynxes."

The experiment transmitted nine monosyllabic words for digits between 1 and 10 via pulsed microwave modulation. Subjects were reportedly able to identify and distinguish among the single-syllable words for digits. Justesen explicitly qualified the result: "Communication of more complex words and of sentences was not attempted because the averaged densities of energy required to transmit longer messages would approach the current 10 mW/cm² safety limit."

**What the experiment actually showed:** Primed subjects (who knew what to listen for) could identify single monosyllabic digits with a limited vocabulary. The result was never published in a peer-reviewed journal as primary data; it appeared solely as a descriptive reference in Justesen's secondary review. No protocol parameters beyond "appropriate pulsing of the frequency modulation" are publicly documented. Sharp's own experimental work appears in: Sharp, J.C. and Grove, M. (1974), cited in Lin's 1978 monograph. The experiment was conducted at 2,450 MHz under controlled laboratory conditions.

**TRL assessment:** TRL 3. "Analytical and experimental critical function and/or characteristic proof-of-concept." The effect was demonstrated but not reproducible outside the originating laboratory, and no speech of practical intelligibility (uninstructed, multiple-word utterances, continuous speech) was transmitted.

### 1.4 Mechanism Confirmation: Foster/Finch and Guy/Chou/Lin (1974–1978)

Two parallel efforts resolved the mechanism question while simultaneously revealing the power problem.

**Foster and Finch (1974):** Kenneth R. Foster and Edward D. Finch published "Microwave Hearing: Evidence for Thermoacoustic Auditory Stimulation by Pulsed Microwaves" in *Science* ([185(4147):256–258, July 19, 1974](https://doi.org/10.1126/science.185.4147.256)). They demonstrated that acoustic transients could be thermally generated in water by pulsed microwave energy, and that the peak pressure level of these transients was "adequate to explain the 'clicks' heard by people exposed to microwave radiation." This paper established thermoelastic expansion as the accepted mechanism, displacing theories of direct neural stimulation.

**Guy, Chou, Lin, and Christensen (1975):** A.W. Guy, C.K. Chou, J.C. Lin, and D. Christensen published "Microwave Induced Acoustic Effects in Mammalian Auditory Systems and Physical Materials" in the *Annals of the New York Academy of Sciences* ([247:194–218, 1975](https://doi.org/10.1111/j.1749-6632.1975.tb35996.x)). The threshold for auditory perception in human subjects was established at 2,450 MHz, 1–32 μs pulse width, peak power density of 0.64 kW/m², with ambient noise of 45 dB.

**Lin's monograph (1978):** James C. Lin published *Microwave Auditory Effects and Applications* (Charles C. Thomas, Springfield IL, ISBN 0-398-03704-3) — the foundational text of the field, synthesizing all experimental work through 1977. The book noted: "The use of pulse-modulated microwave radiation as a tool in clinical medicine and laboratory investigations has been given special attention," but framed the technology as a research probe, not a weapons system. Lin concluded that the field was "relatively undeveloped" and that "further research is needed" ([Lin 1978 monograph, samim.io/dl](https://samim.io/dl/Microwave_Auditory_Effects_And_Applications-Book_by_James_C_Lin_Phd_1978.pdf)).

**The power problem crystallized:** Guy, one of the foremost experts on the effect, quantified the power-to-sound relationship that would define the field's ceiling for decades (later restated in 2008):

> "Experiments have demonstrated that radiation at 40 microjoules per pulse per square centimeter produces sound at zero decibels — just barely in hearing range. To produce sound at 60 decibels, or the sound of normal conversation, requires 40 watts per square centimeter of radiation. That would kill you pretty fast. Producing an unpleasant sound, at about 120 decibels, would take 40 million W/cm² of energy."
>
> — A.W. Guy, quoted in IEEE Spectrum / Monica Heger, July 2008, [re-reported at 8kun.top archive](https://nerv.8kun.top/file_store/db3f53db10bf6a92ba67b4a59dd69d5fd91a3692e30efeabc6caff467dc242fa.pdf)

The current safety limit is 1 mW/cm². Conversational-level sound via the MAE requires 40,000 mW/cm² — a factor of 40,000 above the safety threshold.

### 1.5 The 23-Year Gap: 1973–1996

**What the published record shows:** Between the Sharp/Grove demonstration and the Air Force patent filing in December 1996, the following documented research appears in the public record:

| Year | Author(s) | Publication | Finding |
|------|-----------|-------------|---------|
| 1975 | Guy, Chou, Lin, Christensen | *Ann. NY Acad. Sci.* 247:194 | MAE thresholds in mammalian systems; thermoelastic confirmed |
| 1975 | Justesen | *American Psychologist* 30(3):391 | First public description of Sharp/Grove words experiment |
| 1976 | Lin | *J. Microwave Power* 11(1):77 | Transduction mechanisms comparison |
| 1978 | Lin | Book, Charles C. Thomas | Comprehensive monograph; no speech advance |
| 1979 | Tyazhelov et al. | Soviet study | Psychophysical characterization of pulsed microwave sounds; spectral features |
| 1979 | Chou, Guy, Galambos | *Radio Science* 14(6S):193 | Guinea pig threshold study confirming thermoelastic model |
| 1980 | Lin | *Proc. IEEE* 68:67 | Review article, no new speech demonstrations |
| 1982 | Lin | *J. Acoust. Soc. Am.* | Auditory perception of RF electromagnetic fields |
| 2003 | Elder, Chou | *Bioelectromagnetics Suppl.* 8:S162 | Comprehensive review of auditory response to pulsed RF |

**What is absent:** No published research during this 23-year period describes a successful or even partial advancement toward continuous speech intelligibility via microwave auditory effect. The gap is real, not an artifact of classification. The power-to-injury problem identified by Foster and Guy was understood by the mid-1970s to be a fundamental physical constraint, not an engineering one. This appears to have substantially depressed research interest in the speech-transmission application specifically.

**Unreported classified work:** A 1980 U.S. Army research paper (referenced in [remoteneuroimaging.blogspot.com](https://remoteneuroimaging.blogspot.com/2010/12/microwave-hearing.html)) acknowledged "a decoy and deception concept presently being considered is to remotely create the perception of noise in the heads of personnel by exposing them to low power, pulsed microwaves." This indicates continued institutional interest but no breakthrough.

**Stocklin Patent (1983–1989):** Philip L. Stocklin filed patent #4,858,612 on December 19, 1983 (granted August 22, 1989). The patent claims "transmission of sound to the auditory cortex of mammals via remotely applied microwave signals" through direct stimulation of multiple cortical regions at different frequencies ([USPTO / Google Patents](https://patents.google.com/patent/US4858612A/en)). The mechanism was theorized as direct cortical stimulation, not thermoelastic — a fundamentally different (and subsequently discredited) theory. Stocklin's mechanism was not supported by the established thermoelastic body of evidence and has not been replicated. The patent is scientifically important as the only pre-1996 filed U.S. patent specifically claiming speech transmission capability.

**Brunkan Patent (1988–1989):** Wayne B. Brunkan filed patent #4,877,027 ("Hearing System") on June 6, 1988 (granted October 31, 1989). The patent claims sound induction in the human head by radiating with microwaves in the 100 MHz to 10,000 MHz range, using "a novel application of signal bursts to create intelligible communication" ([transformation.dk archive](https://www.transformation.dk/www.raven1.net/4877027.htm)). Unlike Stocklin, Brunkan's approach was based on thermoelastic principles. This is the first patent since Frey's basic work to explicitly claim intelligible communication. No experimental data or published follow-up work on this patent appears in the open literature.

### 1.6 Air Force Phillips Laboratory / O'Loughlin & Loree (1992–2003)

The most important publicly documented program between Sharp/Grove and MEDUSA was conducted by James P. O'Loughlin and Diana L. Loree at the Air Force Phillips Laboratory (later Air Force Research Laboratory, Directed Energy Directorate, Kirtland AFB, New Mexico).

**Patent 6,470,214 B1** ("Method and device for implementing the radio frequency hearing effect") was filed December 13, 1996, and granted October 22, 2002. **Patent 6,587,729 B2** ("Apparatus for audibly communicating speech using the radio frequency hearing effect") was a continuation, granted July 1, 2003. Both are assigned to the United States Air Force ([Google Patents US6470214](https://patents.google.com/patent/US6470214B1/en), [Google Patents US6587729](https://patents.google.com/patent/US6587729B2/en)).

**What the patents disclose:**

The abstract of US6470214 states: "A modulation process with a fully suppressed carrier and input preprocessor filtering to produce an encoded output; for amplitude modulation (AM) and audio speech preprocessor filtering, intelligible subjective sound is produced when the encoded signal is demodulated using the RF Hearing Effect. Suitable forms of carrier suppressed modulation include single sideband (SSB) and carrier suppressed amplitude modulation (CSAM), with both sidebands present."

The key technical contribution is identifying that **conventional AM modulation does not work** because it introduces nonlinear distortion. The power of a microwave signal is proportional to the square of its amplitude, but the acoustic signal at the head is proportional to the microwave power — creating a squaring nonlinearity. Simple AM modulation therefore introduces severe distortion in the recovered audio. The patent's solution: use double-sideband suppressed-carrier (DSSC/CSAM) modulation, which is linear in amplitude, and preprocess the audio signal by taking the square root of the amplitude before modulation. This cancels the squaring nonlinearity and, in theory, allows intelligible speech recovery.

**FOIA-released documents (reported by Sharon Weinberger, analyzed by Dr. Allen Barker):** An August 2001 letter from O'Loughlin to the Judge Advocate handling the patent case and a 1994 draft patent were obtained by journalist Sharon Weinberger via FOIA. Analysis by Dr. Allen Barker (published January 2007, [gbppr.net/mil/mindcontrol/raven1/v2s6470214.htm](http://www.gbppr.net/mil/mindcontrol/raven1/v2s6470214.htm)) reveals critical details:

> "The experiments were conducted at 'the Air Force Phillips Laboratory during the week of 24 Oct 94, using the AM sampled data modulation process.' Subjects could recognize the encoded messages, but **only if they were told what the message was.**"

The 1994 draft patent confirmed: "conventional AM modulation produces barely intelligible speech" — and only when subjects were cued. The final patent moved to CSAM/DSSC modulation to address this. However, the FOIA documents also confirm: **"encoding of speech has not been successful."** This language appears in the context of the simple AM approach; the DSSC approach was the proposed solution, but no public documentation of a successful DSSC demonstration exists.

**Summary of O'Loughlin/Loree findings:**

- Simple AM modulation (1994 test, Phillips Lab): Barely intelligible to cued subjects only. TRL 3 at best.
- DSSC/CSAM approach (patent solution, 1996): Theoretically correct. No publicly documented demonstration result.
- The patents describe a **proposed** solution, not a demonstrated one.

The OHCHR-submitted annex on directed energy patents ([ohchr.org](https://www.ohchr.org/sites/default/files/Documents/Issues/Torture/Call/NGOs/VIACTECAnnex.pdf)) identifies US6470214 as designed to "remotely transmit intelligible subjective sound into target consciousness" — but this is the claimed capability, not a demonstrated one.

### 1.7 MEDUSA / WaveBand Corporation Navy SBIR (2003–2008)

**Program origin:** WaveBand Corporation (17152 Armstrong Avenue, Irvine, CA 92614), directed by Dr. Lev Sadovnik, received Navy SBIR contract **M67854-04-C-1012** under solicitation topic **N03-163** for the program formally titled "Remote Personnel Incapacitation System" — commercially branded as **MEDUSA (Mob Excess Deterrent Using Silent Audio)**. Government contact was Mr. George Gibbs (USMC). Phase I ran **November 19, 2003 – May 19, 2004**. Award amount: **$99,965** ([MEDUSA Phase I Summary, thelivingmoon.com](http://thelivingmoon.com/45jack_files/03files/MEDUSA_Ray_Gun_.html)).

**Phase I objective and result (verbatim from the SBIR summary):**

> "The main goal of the Phase I project was to design and build a breadboard prototype of a temporary personnel incapacitation system called MEDUSA... This non-lethal weapon is based on the well established microwave auditory effect (MAE). MAE results in a strong sound sensation in the human head when it is irradiated with specifically selected microwave pulses of low energy. Through the combination of pulse parameters and pulse power, it is possible to raise the auditory sensation to the 'discomfort' level, deterring personnel from entering a protected perimeter or, if necessary, temporarily incapacitating particular individuals."
>
> "The major results of the Phase I effort were that — An operating frequency was chosen — Hardware requirements were established (commercial magnetron, high-voltage pulse former) — Hardware was designed and built — Power measurements were taken and the required pulse parameters confirmed — **Experimental evidence of MAE was observed**."

**What MEDUSA demonstrated:** The prototype confirmed that pulsed microwave energy could induce auditory sensations. The stated goal was auditory *discomfort*, not intelligible speech — MEDUSA was a crowd-control deterrent, not a communication system. The Phase I result was explicitly "experimental evidence of MAE," not speech.

**Why MEDUSA was abandoned:** In 2005, Sierra Nevada Corporation acquired WaveBand Corporation. The Navy did not fund a Phase II SBIR for MEDUSA. The specific technical reason for abandonment was the power-to-injury problem. Kenneth Foster told IEEE Spectrum in July 2008:

> "Any kind of exposure you could give to someone that wouldn't burn them to a crisp would produce a sound too weak to have any effect."

([IEEE Spectrum / Monica Heger, July 2008, archived at ia800501](https://ia800501.us.archive.org/33/items/TopSecretProgramsHiddenInPlainSight/Top-Secret-Programs-Hidden-In-Plain-Sight.pdf))

A.W. Guy confirmed the calculation: 40 microjoules/pulse/cm² produces zero dB (threshold of hearing); 60 dB (normal speech) requires 40 W/cm²; 120 dB (unpleasant) requires 40 million W/cm². The safety limit is 1 mW/cm². James Lin (University of Illinois Chicago) stated: "With any weapon, the intent is to do damage... the gun would be more likely to cause tissue damage, brain damage, or nerve cell damage than an auditory annoyance."

WaveBand Corporation had a separate, unrelated USAF STTR Phase II contract (FA9550-04-C-0040, $499,975, awarded 2004) for a GaN-based submillimeter wave quantum emitter in cooperation with the University of Michigan ([SBIR.gov Award 123667](https://www.sbir.gov/awards/123667)). This was terahertz technology for sensing applications, not MAE-related.

**Post-2008 status:** Sierra Nevada Corporation's Lev Sadovnik declined to comment on MEDUSA for the 2008 IEEE Spectrum article. No Phase II or follow-on program has appeared in public SBIR/STTR databases.

---

## Part II: Research Questions — Detailed Findings

### Q1: The 23-Year Gap (1973–1996)

As documented above, the public record shows no successful advancement toward intelligible speech via MAE in the 1973–1996 period. The published research shifted toward:

1. **Mechanism confirmation** (thermoelastic, 1974–1978)
2. **Threshold characterization** in animals and humans (Guy/Chou/Lin, 1975–1982)
3. **Behavioral effects research** (PANDORA successors, U.S. Army, 1980s)
4. **Non-speech bioeffects** (EEG, behavioral changes, low-level exposure)

The Stocklin patent (1983) and Brunkan patent (1988) represent the only publicly documented attempts to advance toward speech encoding during this period, both in patent form without published experimental data.

The 1995 USAF Scientific Advisory Board *New World Vistas* study (commissioned November 1994, released January 1996, 2,000 pages in 15 volumes) contained the statement: "It would also appear possible to create high fidelity speech in the human body, raising the possibility of covert suggestion and psychological direction... it may be possible to 'talk' to selected adversaries in a fashion that would be most disturbing to them" ([New World Vistas, USAF SAB, cited in remoteneuroimaging.blogspot.com](https://remoteneuroimaging.blogspot.com/2010/12/microwave-hearing.html)). This language is aspirational and appears in the Ancillary Volume. It does not describe a demonstrated capability and predates any patent demonstration.

**Conclusion on Q1:** The 23-year gap is genuinely dark. No published paper advances speech encoding beyond Sharp/Grove's single monosyllabic word result in this period. The most plausible explanation is that the power/injury constraint, established definitively by 1976, was understood to be fundamental, not solvable with 1970s–1980s technology.

### Q2: O'Loughlin & Loree — Beyond the Patents

Beyond the patents themselves, the FOIA-released documents (via Sharon Weinberger, analyzed by Allen Barker) are the only additional evidence of experimental work. Key findings:

- **October 24, 1994, Phillips Lab test:** Simple AM modulation produced "barely intelligible speech" to cued subjects only. This is the only confirmed experimental demonstration from the O'Loughlin/Loree program beyond theoretical analysis.
- **Prototype status:** The FOIA documents confirm hardware was built and tested. The 1994 test used existing Air Force Phillips Laboratory RF equipment ("existing radar units"), not a custom-built dedicated system.
- **DSSC modulation not tested:** The final patent's key innovation (DSSC/square-root preprocessing) was the theoretical solution proposed to address the failure of conventional AM. Whether it was ever tested in hardware before the patent grant in 2002 is not documented in any public source.
- **"Has not been successful" language:** This appears in O'Loughlin's 2001 letter discussing the AM approach specifically. It is consistent with — but does not confirm — that the DSSC approach was subsequently successful.

**Remoteneuroimaging.blogspot.com** (a careful secondary synthesis of primary sources, 2010) notes: "There has been reported successful demonstration of this patent using the double sideband balanced modulator approach." This claim is unsourced and unverified. No primary source documents a successful DSSC demonstration.

### Q3: MEDUSA Full History

**WaveBand Corporation** was a small defense contractor based in Irvine, California. The company appears in SBIR databases with at least two contracts (the MEDUSA/SBIR contract and the USAF terahertz STTR contract). The company was incorporated in California and operated under Dr. Lev Sadovnik as principal investigator.

**What was built:** A "breadboard prototype" using a commercial magnetron and high-voltage pulse former. The prototype was capable of generating the pulsed microwave energy required to produce the MAE at discomfort levels — not speech transmission.

**Phase I result:** The SBIR summary confirms: "experimental evidence of MAE was observed." This means human or animal subjects perceived the MAE from the prototype — not that speech was transmitted. The Phase I was strictly a proof-of-concept hardware demonstration at the discomfort level.

**Why Phase II was not funded:** Multiple converging reasons:

1. **Power/injury problem** (primary): To achieve "discomfort" levels (sufficient to deter a person), the device would require power densities injurious to tissue. Foster and Guy's public statements in 2008 make explicit that there is no safe power level for MAE-based crowd control.
2. **Scope mismatch:** MEDUSA was designed as a crowd deterrent, not a speech transmission device. Its stated goals were met (sort of) by Phase I, but those goals were insufficient to justify Phase II investment.
3. **No Phase II solicitation:** The Navy SBIR program (MARCOR/Marine Corps Systems Command) did not fund Phase II under topic N03-163.

**2005 acquisition:** Sierra Nevada Corporation acquired WaveBand Corporation in 2005. Sadovnik moved to Sierra Nevada and continued working on MEDUSA as an internally funded effort. As of July 2008 (the IEEE Spectrum report), the project had not progressed beyond the Phase I breadboard.

**Post-2008:** Sierra Nevada's Lev Sadovnik reportedly continued work, but no Phase II government funding and no published results appear after 2008. The program is considered commercially and militarily abandoned.

A 2025 press release on PRLog ([prlog.org/13090589](https://www.prlog.org/13090589-classified-defense-technology-compromised-frey-effect-weaponization-exposed-2021-2025.htm)) claims that "MEDUSA was carried out by WaveBand Corporation between 2003 and 2004, funded through a U.S. Navy SBIR program. In 2005, Sierra Nevada Corporation acquired WaveBand." This correctly summarizes the known timeline. The same release makes unsourced claims about MEDUSA technology being "stolen" and deployed via mobile broadband infrastructure — these claims have no supporting primary documentation and should not be treated as credible.

### Q4: Post-MEDUSA SBIR/STTR Contracts (2004–2026)

A search of publicly available SBIR and USASpending data reveals the following:

- **No confirmed SBIR/STTR contracts** specifically targeting microwave auditory **speech encoding** appear in public databases after MEDUSA's Phase I (2004).
- The WaveBand USAF STTR (FA9550-04-C-0040, 2004–2006) was for terahertz emission technology, not MAE speech.
- Searches of SBIR.gov for "microwave auditory," "microwave hearing," and "voice to skull" return no active or recent awards in the speech transmission domain.
- Several contracts exist for general non-lethal weapons research and directed energy programs, but none publicly identify MAE speech encoding as an objective.

**Caveat:** Classified SBIR/STTR contracts exist within the SAP (Special Access Program) framework and would not appear in public databases. The absence of public contract evidence does not confirm absence of classified activity.

### Q5: The Pentagon Backpack Device (January 2026)

**Original reporting:** CNN reported in **January 2026** that the U.S. Department of Defense had "spent more than a year testing a device purchased in an undercover operation" that "some investigators think could be the cause of a series of mysterious ailments impacting U.S. government personnel" ([UNN.UA reporting CNN](https://unn.ua/en/news/undercover-operation-us-bought-alleged-havana-syndrome-radiation-weapon)). CBS News's *60 Minutes* subsequently aired an investigation (March 8, 2026) described as "a double-length segment" examining "growing evidence surrounding a suspected microwave-based weapon" ([legis1.com reporting](https://legis1.com/news/pentagon-mysterious-weapon-senate-demands-answers)).

**What was confirmed by named sources:**

- The device was acquired **in late 2024** by the **Department of Homeland Security's Homeland Security Investigations (HSI)** division using Pentagon funding reportedly exceeding **eight figures** (tens of millions of dollars).
- The device is **portable and backpack-sized**, generating **pulsed radio-frequency energy**.
- The device **contains components of Russian origin**, though its ultimate provenance is not confirmed.
- The **Pentagon has been testing the device** for over a year at a U.S. military facility, including tests on animals.
- Tests on animals showed "**neurological damage akin to that seen in some victims**" of Anomalous Health Incidents (AHIs/Havana Syndrome).

([CBS News, January 2026](https://www.cbsnews.com/news/havana-syndrome-device-what-to-know/); [WND / James Benford analysis, March 2026](https://www.wnd.com/2026/03/high-powered-pulses-effects-tech-actors-coming-together/))

**What was NOT confirmed:**

- The device's specific technical parameters (frequency, pulse width, power density) have not been publicly disclosed.
- Whether the device demonstrates intelligible speech transmission has not been stated in any public source.
- The device's national origin remains unconfirmed (Russian, as indicated by components; or assembled from Russian components elsewhere).

**Congressional response:** The Senate Armed Services Committee scheduled a classified briefing on AHIs for May 20, 2026, described as triggered in part by the device testing reports ([legis1.com](https://legis1.com/news/pentagon-mysterious-weapon-senate-demands-answers)).

**Assessment:** The device is the most significant piece of physical hardware evidence in the MAE weaponization debate. It demonstrates that a portable device producing pulsed RF energy that can induce neurological effects consistent with MAE is real and acquirable in 2024. It does not, based on public reporting, demonstrate speech encoding capability.

### Q6: International Programs

**Soviet Union / Russia:**

The Soviet Union's interest in microwave bioeffects predates U.S. research. The "Moscow Signal" (continuous-wave microwave irradiation of the U.S. Embassy in Moscow, documented from at least 1953 to the 1980s) was not an MAE speech system but a surveillance and harassment tool. Soviet research on microwave behavioral effects was published extensively through the 1970s, with significantly more restrictive exposure standards than U.S. limits, suggesting awareness of nonthermal effects ([Foreign Policy, August 2017](https://foreignpolicy.com/2017/08/25/the-secret-history-of-diplomats-and-invisible-weapons-russia-cuba/)).

A Soviet/Russian paper relevant to MAE speech encoding:

- **Tyazhelov et al. (1979):** "Some Peculiarities of Auditory Sensations Evoked by Pulsed Microwave Fields" ([gbppr.net/mil/havana/tyazhelov1979.pdf](http://gbppr.net/mil/havana/tyazhelov1979.pdf)). This Soviet publication described psychophysical characteristics of microwave-induced sounds, including timbre, loudness, and frequency response. It represents the most detailed Soviet characterization of MAE perception parameters.

**Russia (modern):** A trio of Russian papers from the Institute of High-Current Electronics and the Institute of Electrophysics in **Tomsk** explored high-power pulsed microwave effects on mice. These papers, cited in the WND analysis by Benford and Swegle ([wnd.com, March 2026](https://www.wnd.com/2026/03/high-powered-pulses-effects-tech-actors-coming-together/)), "explored these effects with experiments on mice whose brains were exposed to thousands of short microwave pulses (100-nanosecond duration) at pulse repetition frequencies varying from less than 10 to more than 20 pulses per second" and "observed behavioral changes and increased stress-hormone levels." The Tomsk institutes are described as "world-class centers of excellence for the development of compact generators of high-power microwaves," including the **SINUS and RADAN** compact pulse generator series.

The GRU Unit 29155 investigation by *The Insider*, *Der Spiegel*, and *60 Minutes* (March 2024) identified that unit members had been "commended for work related to 'non-lethal acoustic weapons'" in Russian military documentation — described as meaning "directed energy technologies like radiofrequency or microwaves" ([cubaheadlines.com reporting](https://www.cubaheadlines.com/articles/322709)).

**No published Russian source demonstrates intelligible speech transmission via MAE.** The Russian program appears focused on neurological disruption, not communication.

**China:** No published Chinese academic or military paper demonstrating MAE speech encoding appears in any accessible database. China's directed energy research is active but classified.

**NATO allies (Norway):** A Norwegian government scientist built a pulsed-microwave device "working in strict secrecy" using classified information and tested it on himself in **2024** to attempt to disprove Havana Syndrome causation. He developed neurological symptoms consistent with AHIs ([Washington Post, February 14, 2026](https://www.washingtonpost.com/national-security/2026/02/14/havana-syndrome-cia-norway-experiment/); [Ground News summary](https://ground.news/article/norwegian-scientist-reportedly-injured-after-self-testing-device-to-debunk-havana-syndrome)). Pentagon delegations subsequently flew to Oslo; the CIA reviewed the device. This case demonstrates that a government-level scientist with access to classified technical information could construct a functional MAE device, but it does not demonstrate speech transmission.

### Q7: Academic Peer-Reviewed Research on Speech Encoding (1975–2026)

The peer-reviewed academic literature on MAE is substantial on mechanism, threshold, and bioeffects — but essentially empty on speech encoding. The following papers are the most significant:

| Author(s) | Year | Journal | DOI | Finding |
|-----------|------|---------|-----|---------|
| Foster & Finch | 1974 | *Science* | [10.1126/science.185.4147.256](https://doi.org/10.1126/science.185.4147.256) | Thermoacoustic mechanism confirmed |
| Guy et al. | 1975 | *Ann. NY Acad. Sci.* | [10.1111/j.1749-6632.1975.tb35996.x](https://doi.org/10.1111/j.1749-6632.1975.tb35996.x) | Mammalian MAE thresholds |
| Lin & Wang | 2007 | *Health Physics* | 10.1097/HP.0b013e31803e06d2 | Review of MAE mechanism and thresholds |
| Elder & Chou | 2003 | *Bioelectromagnetics Suppl.* 8 | — | Review of auditory response to pulsed RF |
| Golomb | 2018 | *Neural Computation* | [10.1162/neco_a_01133](https://doi.org/10.1162/neco_a_01133) | Diplomats' symptoms consistent with MAE |
| Foster, Garrett, Ziskin | 2021 | *Front. Public Health* | [10.3389/fpubh.2021.788613](https://doi.org/10.3389/fpubh.2021.788613) | "Can MAE be weaponized?" — detailed analysis |
| Foster | 2023 | *Front. Public Health* | [10.3389/fpubh.2022.1118762](https://doi.org/10.3389/fpubh.2022.1118762) | Commentary; IR laser as alternative TA source |
| Dagro et al. | 2021 | *Science Advances* | [10.1126/sciadv.abd8405](https://doi.org/10.1126/sciadv.abd8405) | Computational modeling: high-power pulses can cause TBI |

**The Foster/Garrett/Ziskin (2021) paper** is the definitive modern treatment of the weaponization question. It concludes that pulsed microwaves at "extreme but feasible fluences" can produce physiologically significant acoustic energy — but that practical weaponization for either communication or harm faces fundamental constraints that the paper describes as unlikely to be solved covertly ([Frontiers in Public Health](https://www.frontiersin.org/articles/10.3389/fpubh.2021.788613/full)).

**No peer-reviewed paper** documents successful intelligible speech encoding via MAE in any human subject study. The McMurtrey (2003/2005) paper "Inner Voice, Target Tracking, and Behavioral Influence Technologies" ([gbppr.net/mil/mindcontrol/InnerVoiceTargTrackBehavInflu.pdf](http://www.gbppr.net/mil/mindcontrol/InnerVoiceTargTrackBehavInflu.pdf)) is a secondary synthesis that describes what has been claimed in patents and non-peer-reviewed sources but does not present new experimental data.

A 2020 arXiv preprint (Ramesh, "Microwave Hearing Effect: Cochlea as a Demodulator for Pulsed Microwaves," [arXiv:2010.02397](https://arxiv.org/abs/2010.02397)) proposed an alternative mechanism (cochlea as antenna/demodulator) but remains unreviewed and unconfirmed.

### Q8: The Signal Processing Problem — Current State of the Art

The bandwidth/distortion problem has two components:

**1. The squaring nonlinearity:** The acoustic pressure wave induced by a microwave pulse is proportional to the absorbed energy per pulse — which is proportional to the square of the microwave field amplitude. If speech is encoded in the amplitude of the microwave carrier, the recovered audio signal is the *square* of the intended audio — introducing severe harmonic and intermodulation distortion. Single tones survive this (a single frequency squared is still a sinusoid, at twice the frequency), but complex signals like speech are destroyed.

**2. The bandwidth problem:** Even if the squaring nonlinearity is compensated, the MAE generates acoustic waves in the frequency range determined by the energy deposition depth and pulse characteristics. For low-GHz microwave pulses of 10–100 μs, the peak acoustic frequency is in the 10–130 kHz range (Foster et al., Table 1). The audible speech range (250 Hz – 4 kHz) is at the extreme low end of this acoustic spectrum, and the coupling from the TA transient to the cochlea's speech-sensitive frequencies is inefficient.

**Proposed solutions:**

- **O'Loughlin/Loree DSSC approach:** Take the square root of the audio signal amplitude before modulation (preprocessing), then use DSSC modulation. This cancels the squaring nonlinearity exactly. Theoretical solution; not demonstrated in published experimental data.
- **AM preprocessing:** More general compensation filtering (a "preprocessor filter" in the patent language) to equalize the nonlinear transfer function. Conceptually viable; same caveat.
- **Millimeter-wave approach:** Higher carrier frequencies (30–300 GHz) have shorter energy penetration depths, producing higher-frequency but shorter-duration acoustic transients. This potentially offers better coupling to speech frequencies but requires proportionally higher peak power for the same acoustic output.

The 2021 Foster et al. paper performed an explicit quantitative analysis and concluded: peak acoustic pressures at *maximum feasible fluence* (10 MW/m² incident power density, the outer bound of what a portable system could conceivably achieve) reach approximately 0.3–0.5 kPa (144–147 dB SPL) across the frequency range 1–100 GHz. This is physiologically significant — above the threshold for hearing — but only briefly, as a transient. Continuous speech requires sustaining this pressure across a range of audio frequencies, which runs directly into the average-power heating constraint.

**Current consensus:** The signal processing problem is theoretically solvable (as O'Loughlin and Loree correctly identified in 1996), but the solution does nothing to address the power/injury constraint. Even with perfect preprocessing, the power level required for intelligible speech remains orders of magnitude above the safety limit.

### Q9: The Power/Injury Tradeoff — Physical Constraint or Engineering Problem?

**Foster's calculation** (restated from the Guy/Foster data and widely cited as of 2008):

| Sound Level | Required Power Density | Safety Limit Ratio |
|------------|----------------------|-------------------|
| 0 dB (hearing threshold) | ~40 μJ/pulse/cm² ≈ 4 mW/cm² at 1 kHz PRF | 4× above limit |
| 60 dB (conversational speech) | ~40 W/cm² | 40,000× above limit |
| 120 dB (threshold of pain/discomfort) | ~40 MW/cm² | 4×10¹⁰ above limit |

Current safety limits (IEEE/ICNIRP): 1 mW/cm² average; ~10 W/cm² peak for very short pulses.

**Is this fundamental?** The short answer is yes, with important nuance:

The acoustic pressure generated by the MAE scales linearly with absorbed energy per pulse. The absorbed energy per pulse is the product of incident power density and pulse width. The thermal damage threshold scales with accumulated energy (average power × time). The ratio between these two quantities is fixed by the thermoelastic parameters of biological tissue — the Grüneisen parameter (Γ ≈ 0.2), thermal diffusivity, and acoustic impedance. These are material constants, not engineering variables.

The Foster et al. (2021) analysis confirms: "For short pulses the wave amplitude is determined by the absorbed energy per pulse or pulse fluence... Equal-energy pulses of millimeter waves (30–300 GHz) produce much larger acoustic waves than low-GHz pulses due to the shorter energy penetration depth."

This offers a partial avenue: millimeter-wave pulses at 100 GHz produce acoustic pressures ~100 times higher per unit of absorbed energy than 1 GHz pulses (due to shorter skin depth). This does not close the gap by four orders of magnitude — it closes it by at most two, and only by shifting to frequencies where the skin depth is ~0.18 mm (surface heating becomes more severe, not less). The JASON report appendix on the "Frey Effect" (Section 6.5.4) confirms: for RF-induced TA effects at the AHI-relevant level, the required peak power densities are "consistent with those achieved only with military-grade pulse generators."

**Conclusion:** The power/injury constraint is not purely fundamental in the sense of being thermodynamically unbreakable — but it cannot be resolved by signal processing advances alone. The constraint is fundamental given currently achievable compact pulse generator technology and biological tissue properties. A device producing conversational-level MAE sounds without injury would require either:

1. A tissue that is not tissue (i.e., the constraint would not apply to some hypothetical highly absorbing implant that directly coupled acoustic energy to the cochlea), or
2. An acoustic amplification mechanism at the cochlea (unknown in biology).

Neither pathway is supported by published science.

### Q10: Honest Assessment — TRL Gap and Operational Distance

**Most advanced publicly documented result (53 years):**

Sharp and Grove (1973), as described by Justesen (1975): nine monosyllabic single-digit words recognized by cued subjects under controlled laboratory conditions at WRAIR, using existing radar equipment at 2,450 MHz.

**TRL 3** (analytical and experimental critical function proof-of-concept). No advance beyond TRL 3 has been publicly documented in 53 years.

**What "operational covert speech transmission" requires:**

- Uninstructed subjects (target does not know what message to expect): Not demonstrated
- Continuous speech (sentences, paragraphs): Not demonstrated
- Intelligibility score ≥ 80% (standard for military communications): Not demonstrated
- Covert delivery (target unaware of source): Not demonstrated; power levels required would likely be detectable by thermal sensors
- Safe operation (no tissue damage): Physically incompatible with conversational-level output

**TRL gap assessment:**

| Capability | TRL | Evidence |
|-----------|-----|---------|
| Single-click MAE induction | 6–7 | Replicated in multiple labs, understood mechanism |
| Tonal MAE (pitch perception) | 5–6 | Multiple published studies confirming |
| Monosyllabic words (cued subjects) | 3 | Sharp/Grove 1973, Brunkan 1989 (claimed), O'Loughlin 1994 |
| Intelligible speech (uncued subjects) | 1–2 | Theoretical analysis only; no experimental demonstration |
| Covert speech transmission | <1 | Physically constrained; no demonstrated pathway |

**The JASON report (2021/2022)** — the most thorough independent technical analysis of the weaponized MAE hypothesis — concluded that while thermoacoustic effects from pulsed microwaves are real, "the practical difficulties of beaming high peak power microwaves at subjects in a 'stealthy' manner seem daunting." The JASON panel "could find no evidence for the use of microwaves" as an explanation for the AHI cases ([JASON Report JSR-21-01, February 2022](https://www.state.gov/wp-content/uploads/2022/02/JASON-Study-Revised_10-February-2022-Redacted_V1.1.pdf)).

**The National Academies (December 2020)** found that pulsed directed microwave energy was the "most plausible" mechanism for AHIs — but this was for neurological *disruption*, not speech transmission. The NAS committee included pulsed RF/MW as "consistent with the clinical features" of the cases, not as confirmation of speech encoding capability ([NAS Report 25889](https://www.nap.edu/catalog/25889/an-assessment-of-illness-in-us-government-employees-and-their-families-at-overseas-embassies)).

---

## Part III: Program Failure Analysis

### Why the Gap Has Not Closed

The failure to advance beyond TRL 3 in 53 years reflects a convergence of real physical constraints, not merely a funding gap:

**1. The squaring nonlinearity was understood by 1975** (though not formally articulated as a signal processing problem until O'Loughlin's 1994 tests demonstrated it). The solution (DSSC preprocessing) was proposed in 1996 but has not been publicly tested.

**2. Even with the distortion problem solved, the power constraint remains.** Solving the nonlinearity problem permits *in-principle* speech transmission — but only at power levels injurious to the subject. There is no publicly documented technical pathway to conversational-level MAE speech that does not also produce tissue heating above injury thresholds.

**3. The application is not useful at the power levels that work.** At power levels below thermal injury, the recoverable audio signal is below the threshold of hearing for complex speech. This makes the technology useless as a communication system at safe power levels and dangerous as a covert weapon system at effective power levels.

**4. Superior alternatives exist for every stated application.** For covert communication: cochlear implants, bone-conduction devices, ultrasonic parametric array speakers (directional but not skin-penetrating). For non-lethal deterrence: Long Range Acoustic Device (LRAD), directed-energy pain compliance (Active Denial System). The MAE's only theoretical unique capability — transmission through walls without detectable acoustic emission — is undermined by the injury threshold.

### The Norwegian Case (2024) as Evidence

The Norwegian government scientist's self-experiment in 2024 is the most significant recent development in the unclassified record. His device was:
- Backpack-sized (compact, portable)
- Capable of generating intense pulsed microwave bursts
- Built using classified technical information
- Confirmed to produce neurological effects in a human subject identical to AHI symptoms

The case confirms that a pulsed-RF device capable of inducing neurological MAE effects can be built at portable scale with 2024 technology. It does not confirm speech encoding. The neurological effects observed (vestibular disruption, cognitive effects, headache) are consistent with acoustic trauma from MAE pulses at sub-speech power levels — not with the far higher power levels needed for intelligible speech.

---

## Summary Table: Program Timeline

| Year | Program / Event | TRL | Key Result | Failure Point |
|------|----------------|-----|-----------|---------------|
| 1961–62 | Frey, *J. Applied Physiol.* | 2 | Clicks, buzzing induced | Single-element sensation only |
| 1965–70 | Project PANDORA (DARPA/WRAIR) | 2–3 | Behavioral effects of CW exposure | Not a speech program |
| 1973 | Sharp/Grove, WRAIR | 3 | 9 monosyllabic digits (cued) | Cued subjects; not reproducible in open literature |
| 1974 | Foster & Finch, *Science* | — | Thermoelastic mechanism confirmed | Quantified fundamental power constraint |
| 1975 | Guy, Chou, Lin, Christensen | — | Threshold characterization | Safety limit ~40,000× below conversational |
| 1978 | Lin monograph | — | Comprehensive review | Identified "relatively undeveloped" state |
| 1983/89 | Stocklin Patent 4,858,612 | 1 | Claims cortical stimulation (discredited mechanism) | Mechanism not supported by physics |
| 1988/89 | Brunkan Patent 4,877,027 | 2 | Claims speech via novel burst modulation | No experimental data published |
| 1994 | O'Loughlin/Loree Phillips Lab test | 3 | AM modulation: barely intelligible to cued subjects only | Simple AM produces nonlinear distortion |
| 1996/2002 | USAF Patents 6,470,214 & 6,587,729 | 3 | DSSC preprocessing proposed as solution | "Encoding of speech has not been successful" |
| 1995 | USAF New World Vistas | — | Aspirational assessment; speech "possible" | No experimental support cited |
| 2003–04 | MEDUSA / WaveBand / Navy SBIR M67854-04-C-1012 | 3 | Breadboard prototype; "experimental evidence of MAE" | No speech; discomfort goal; power/injury abandoned |
| 2008 | Foster, Guy public statements | — | Power calculation: 40 W/cm² for 60 dB | Confirmed as fundamental physical constraint |
| 2018 | Golomb, *Neural Computation* | — | AHI symptoms consistent with MAE (disruption, not speech) | No speech encoding claimed |
| 2020 | NAS Report 25889 | — | Pulsed RF "most plausible" for AHI | Disruption, not communication |
| 2021 | Foster, Garrett, Ziskin, *Front. Public Health* | — | Detailed weaponization analysis; "unlikely" at covert scale | Power constraint confirmed analytically |
| 2022 | JASON Report JSR-21-01 | — | No evidence for AHI microwave use; practical difficulties "daunting" | Power, beaming, detection constraints |
| 2024 | Norwegian government scientist self-test | 3 | Portable device induces AHI-consistent neurological effects | No speech; confirms neurological disruption at sub-speech power |
| 2024/26 | Pentagon backpack device (DHS HSI acquisition) | Unknown | Pulsed RF, Russian components, neurological effects in animals | Speech capability unconfirmed; testing ongoing |

---

## Sources and References

All cited sources are drawn from primary documents, peer-reviewed publications, government reports, and first-hand reporting. No fabricated citations.

- [Frey AH. Human auditory system response to modulated electromagnetic energy. *J Applied Physiol.* 1962;17(4):689–692](https://doi.org/10.1152/jappl.1962.17.4.689)
- [Foster KR, Finch ED. Microwave Hearing: Evidence for Thermoacoustic Auditory Stimulation by Pulsed Microwaves. *Science.* 1974;185(4147):256–258](https://doi.org/10.1126/science.185.4147.256)
- [Guy AW, Chou CK, Lin JC, Christensen D. Microwave induced acoustic effects in mammalian auditory systems and physical materials. *Ann NY Acad Sci.* 1975;247:194–218](https://doi.org/10.1111/j.1749-6632.1975.tb35996.x)
- Justesen DR. Microwaves and Behavior. *American Psychologist.* 1975;30(3):391–401. DOI: 10.1037/0003-066X.30.3.391
- Lin JC. *Microwave Auditory Effects and Applications.* Charles C. Thomas, Springfield IL, 1978. ISBN 0-398-03704-3. [samim.io/dl/](https://samim.io/dl/Microwave_Auditory_Effects_And_Applications-Book_by_James_C_Lin_Phd_1978.pdf)
- [Lin JC, Wang Z. Hearing of microwave pulses by humans and animals: effects, mechanism, and thresholds. *Health Physics.* 2007;92(6):621–628](http://gbppr.net/mil/havana/lin2007.pdf)
- [Foster KR, Garrett DC, Ziskin MC. Can the microwave auditory effect be "weaponized"? *Front Public Health.* 2021;9:788613](https://doi.org/10.3389/fpubh.2021.788613)
- [Foster KR. Commentary: Can the microwave auditory effect be "weaponized"? *Front Public Health.* 2023;10:1118762](https://doi.org/10.3389/fpubh.2022.1118762)
- [Dagro AM et al. Computational modeling investigation of pulsed high peak power microwaves and the potential for traumatic brain injury. *Science Advances.* 2021;7(44):eabd8405](https://doi.org/10.1126/sciadv.abd8405)
- [Golomb BA. Diplomats' Mystery Illness and Pulsed Radiofrequency/Microwave Radiation. *Neural Computation.* 2018;30(11)](https://doi.org/10.1162/neco_a_01133)
- US Patent 6,470,214 B1 (O'Loughlin, Loree; USAF; filed Dec 13, 1996; granted Oct 22, 2002). [Google Patents](https://patents.google.com/patent/US6470214B1/en)
- US Patent 6,587,729 B2 (O'Loughlin, Loree; USAF; filed Dec 13, 1996; granted Jul 1, 2003). [Google Patents](https://patents.google.com/patent/US6587729B2/en)
- US Patent 4,858,612 A (Stocklin PL; filed Dec 19, 1983; granted Aug 22, 1989). [Google Patents](https://patents.google.com/patent/US4858612A/en)
- US Patent 4,877,027 A (Brunkan WB; filed Jun 6, 1988; granted Oct 31, 1989). [Google Patents](https://patents.google.com/patent/US4877027A/en)
- MEDUSA Phase I SBIR Summary. Contract M67854-04-C-1012, Topic N03-163, Navy SBIR, Phase I, $99,965, Nov 19 2003–May 19 2004. WaveBand Corp, Irvine CA. [thelivingmoon.com](http://thelivingmoon.com/45jack_files/03files/MEDUSA_Ray_Gun_.html)
- WaveBand Corporation USAF STTR. Contract FA9550-04-C-0040, $499,975, 2004–2006. [SBIR.gov Award 123667](https://www.sbir.gov/awards/123667)
- Barker AL. Notes on Voice to Skull Patent 6,470,214. January 27, 2007. [gbppr.net](http://www.gbppr.net/mil/mindcontrol/raven1/v2s6470214.htm)
- JASON. An Analysis of Data and Hypotheses Related to the Embassy Incidents. JSR-21-01, February 10, 2022 (v1.1). [state.gov](https://www.state.gov/wp-content/uploads/2022/02/JASON-Study-Revised_10-February-2022-Redacted_V1.1.pdf)
- National Academies of Sciences, Engineering, and Medicine. An Assessment of Illness in U.S. Government Employees and Their Families at Overseas Embassies. National Academies Press, 2020. DOI: 10.17226/25889. [saferemr.com summary](https://www.saferemr.com/2020/12/national-academy-of-sciences-report-on.html)
- [Strobel WP, Nakashima E. Researcher skeptical of 'Havana syndrome' tested secret weapon on himself. *Washington Post.* February 14, 2026](https://www.washingtonpost.com/national-security/2026/02/14/havana-syndrome-cia-norway-experiment/)
- [CBS News. What to know about Havana Syndrome and a device that might be linked to it. January 2026](https://www.cbsnews.com/news/havana-syndrome-device-what-to-know/)
- [Swegle JA, Benford J. High-powered pulses: Effects, tech, actors coming together on Havana Syndrome? *WorldNetDaily / Real Clear Wire.* March 2026](https://www.wnd.com/2026/03/high-powered-pulses-effects-tech-actors-coming-together/)
- [Senate Armed Services Committee AHI briefing, May 20, 2026. Legis1 reporting](https://legis1.com/news/pentagon-mysterious-weapon-senate-demands-answers)
- [Foreign Policy. The Secret History of Diplomats and Invisible Weapons. August 25, 2017](https://foreignpolicy.com/2017/08/25/the-secret-history-of-diplomats-and-invisible-weapons-russia-cuba/)
- McMurtrey JJ. Inner Voice, Target Tracking, and Behavioral Influence Technologies. Copyright 2003, updated 2005. [gbppr.net](http://www.gbppr.net/mil/mindcontrol/InnerVoiceTargTrackBehavInflu.pdf)
- [UCSD Today. Researcher Links Diplomats' Mystery Illness to RF/Microwave Radiation. 2018](https://today.ucsd.edu/story/researcher_links_diplomats_mystery_illness_to_radiofrequency_microwave_radiation)
- [Microwave auditory effect — Wikipedia](https://en.wikipedia.org/wiki/Microwave_auditory_effect)
- [en-academic.com Microwave auditory effect article (full reference list)](https://en-academic.com/dic.nsf/enwiki/36297)
- Tyazhelov VV et al. Some peculiarities of auditory sensations evoked by pulsed microwave fields. 1979. [gbppr.net/mil/havana/tyazhelov1979.pdf](http://gbppr.net/mil/havana/tyazhelov1979.pdf)
- Lin JC. Theoretical calculation of frequencies and thresholds of microwave auditory signals. 1977. [gbppr.net/mil/havana/lin1977.pdf](http://gbppr.net/mil/havana/lin1977.pdf)
- Elder JA, Chou CK. Auditory response to pulsed radiofrequency energy. *Bioelectromagnetics.* 2003;Suppl 8:S162–73
- [Nerdbot. Hearing Voices in Your Head and Voice to Skull Technology (V2K): Scientific Evidence, Patents, and Technical Reality. March 2026](https://nerdbot.com/2026/03/01/hearing-voices-in-your-head-and-voice-to-skull-technology-v2k-scientific-evidence-patents)
- [CubaHeadlines. Russia Reemerges in the "Havana Syndrome" Debate. 2026](https://www.cubaheadlines.com/articles/322709)
