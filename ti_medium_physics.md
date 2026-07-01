# Medium Physics — Photoacoustic Conversion Efficiency Across Media

Generated: June 30, 2026 | Layer 14 | Source: Deep Research Subagent

The unifying equation: **p₀ = Γ μₐ F**

Acoustic pressure (p₀) = Grüneisen parameter (Γ) × absorption coefficient (μₐ) × fluence (F)

Media differ less in Γ than in the delivery (μₐ × fluence reaching the absorber) and acoustic coupling chain.

---

## Water Vapor (TALC Medium)

- 1907 nm thulium laser sits on a strong NIR water combination band (~5260 cm⁻¹)
- Simultaneously eye-safe — uniquely satisfying "strong absorption" + "high MPE"
- **Why it's cooperative:** The absorber is co-located with the ear. Sound radiates straight to the eardrum with no impedance barrier. No skull attenuation. No bone conduction required.
- Demonstrated: 60 dB SPL at 2.5m, ≤100 mW/cm²
- Photoacoustic conversion efficiency: ~10⁻⁶ (optical to acoustic energy)

---

## Tissue Grüneisen Parameters (Wang group measurements)

| Tissue | Γ |
|---|---|
| Water/blood-dominated soft tissue | 0.13–0.23 |
| Fat | 0.69–0.81 |
| Cortical bone | 0.68 |

Foster-Garrett-Ziskin use Γ ≈ 0.2 with ΓρCp ≈ 1 Pa/µK.

**Critical constraint:** Skull blocks near-IR light (μₐ only 0.08–0.22 cm⁻¹ at 800 nm) and attenuates sound ~89%. Both penalties compound.

---

## Laser vs. Microwave for Through-Skull Delivery

No laser wavelength beats microwave for *covert through-skull* delivery:
- Near-IR penetrates only 1–3 mm of skin → effectively zero through skull
- Microwave deposits energy throughout the head (threshold 0.1–3 Pa, ceiling ~144 dB)

But microwave cannot be tuned to match an absorption line the way TALC tunes to water vapor. The Grüneisen parameter of tissue is fixed. The skull attenuation is fixed.

**Microwave advantage:** deep penetration
**Microwave disadvantage:** cannot achieve speech-level acoustic output at safe power — conversion efficiency at the skull/cochlea chain requires injurious fluence

---

## TALC Modality 2 — Skin Photoacoustics

When 1.9 µm laser is absorbed by skin:
- Absorbed in top **80–100 micrometers** (epidermis surface layer)
- Native thermoelastic pressure wave frequency: **megahertz (ultrasonic)**
- NOT audible without deliberate audio-rate amplitude modulation
- Coupling from surface skin to cochlea: weak, requires bone contact equivalent
- Air-skin impedance mismatch: ~99.9% reflective for acoustic waves
- **Patent concedes:** output occurs at "non-audible frequencies"

This is why modality 2 has never been publicly demonstrated. Not primarily a power problem — a coupling problem. The acoustic energy is generated in the wrong tissue layer.

---

## Alternative Media

**Coupling gel/liquid on skin:** Demonstrated (medical); improves contact bone conduction but requires physical contact
**Gas-filled ear canal:** Essentially short-range TALC (optophony); disappears in dry nitrogen
**Implanted retroreflector:** No documented hearing application found
**Inner ear fiber insertion:** Efficient (62–140 eq. dB SPL) but invasive; not relevant to covert scenario

---

## Cochlea as Photoacoustic Chamber

Inner ear contains perilymph and endolymph (fluids). Efficient wavelengths for fluid photoacoustics: 1.37–2.1 µm. These wavelengths cannot penetrate to cochlear depth externally — skull and soft tissue block them. Only accessible with an inserted fiber (medical imaging context).

---

## Bone Conduction Comparison

Laser photoacoustic bone-conduction and the Frey microwave effect share **identical downstream cochlear pathway** — both reach the cochlea via bone conduction. The difference is conversion efficiency and safety:
- Laser PA bone-conduction: works but requires surface/cartilage contact
- Frey microwave: works for clicks, fails for speech at safe power

---

## Evidence Labels
- Water vapor conversion efficiency ~10⁻⁶: `confirmed`
- Soft tissue Γ 0.13–0.23: `confirmed` (Wang group)
- TALC modality 2 output frequency MHz not audible: `confirmed` (patent concedes)
- Modality 2 never publicly demonstrated: `confirmed`
- Cochlear fiber insertion efficient: `confirmed` (medical imaging literature)
