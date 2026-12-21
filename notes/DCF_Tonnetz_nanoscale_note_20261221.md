# How small can a note get? The 12-note scale at nanometer scale
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 21 December 2026
**Status: DEVELOPMENT, NOT GRADED.** No pre-registration; nothing here enters the record. The arithmetic was run (`nano_notes.py` output reproduced below). The physical rules of thumb (cycles needed for pitch, sound speed, mean free path, atomic spacing) are standard values from general knowledge, **not looked up this session**; treat them as order-of-magnitude.

## 1. The torus does not scale
The Tonnetz of the 12 notes is a map of ratios and step counts (ℤ/12). Multiplying every frequency by one factor leaves every interval, triad and torus relation unchanged. "Distance" on it is a count of fifths and thirds, not a length. Only a **physical carrier** of the notes has a size. This is also why lead T5 stays closed: shrinking the carrier tells you about phonons in a solid, not about the Tonnetz.

## 2. How many oscillations a note needs [V arithmetic, rule of thumb]
- A semitone is the ratio 2^(1/12) = 1.05946, a 5.9% step.
- To resolve neighbouring semitones you need about 1/0.0595 = **16.8, call it 17, cycles**. Rough pitch is possible from a few cycles; a clear pitch from about 10 or more.
- So a note lasts about 17/f. It shrinks in proportion to 1/f.
- The oscillation needs to survive that long: a decay time of at least 17 cycles, a quality factor of order 50 or more (17π ≈ 53).

## 3. Scaling the 12-note octave down (sound speed 5,000 m/s, a typical solid) [V arithmetic]
f₀ = v/λ₀. The octave runs from f₀ to 2f₀, so the top note has half the wavelength.

| λ₀ (bottom note) | f₀ | one cycle | 17 cycles | energy hf₀ | hf₀/kT at 300 K | hf₀/kT at 4 K | top-note λ |
|---|---|---|---|---|---|---|---|
| 100 nm | 50 GHz | 20 ps | 340 ps | 0.21 meV | 0.01 | 0.60 | 50 nm |
| 10 nm | 500 GHz | 2 ps | 34 ps | 2.07 meV | 0.08 | 6.0 | 5 nm |
| 5 nm | 1 THz | 1 ps | 17 ps | 4.14 meV | 0.16 | 12 | 2.5 nm |
| 2 nm | 2.5 THz | 0.4 ps | 6.8 ps | 10.3 meV | 0.40 | 30 | 1 nm |
| 1 nm | 5 THz | 0.2 ps | 3.4 ps | 20.7 meV | 0.80 | 60 | **0.5 nm** |

kT = 25.85 meV at 300 K and 0.34 meV at 4 K.

**Reading the table**
- **Atomic floor.** A crystal cannot carry a wave shorter than about two atomic spacings, roughly 0.5 nm (spacing taken as about 0.25 nm). The 1 nm row puts the top note exactly at that limit, so it is the **smallest octave that fits at all**, and it is marginal. The 2 nm row leaves headroom.
- **Heat.** At room temperature a quantum of the bottom note carries 1% to 80% of kT in these rows, so the notes sit in thermal noise. Cooling (4 K column) is what makes them separable.
- **Lifetime.** Each row needs the vibration to last the "17 cycles" column. At THz frequencies that is a few picoseconds, which is about the lifetime of high-frequency phonons in many solids. This is the second limit besides heat, and I have not checked it for any specific material.
- **Faster materials.** A stiffer solid (about 8,000 m/s) raises every frequency by 1.6 at the same size; the pattern does not change.

## 4. The 12 notes at λ₀ = 10 nm (f₀ = 0.5 THz) [V arithmetic]
| k | ratio 2^(k/12) | f (THz) | λ (nm) | period (ps) | 17 cycles (ps) |
|:-:|:-:|:-:|:-:|:-:|:-:|
| 0 | 1.0000 | 0.5000 | 10.000 | 2.000 | 34.00 |
| 1 | 1.0595 | 0.5297 | 9.439 | 1.888 | 32.09 |
| 2 | 1.1225 | 0.5612 | 8.909 | 1.782 | 30.29 |
| 3 | 1.1892 | 0.5946 | 8.409 | 1.682 | 28.59 |
| 4 | 1.2599 | 0.6300 | 7.937 | 1.587 | 26.99 |
| 5 | 1.3348 | 0.6674 | 7.492 | 1.498 | 25.47 |
| 6 | 1.4142 | 0.7071 | 7.071 | 1.414 | 24.04 |
| 7 | 1.4983 | 0.7492 | 6.674 | 1.335 | 22.69 |
| 8 | 1.5874 | 0.7937 | 6.300 | 1.260 | 21.42 |
| 9 | 1.6818 | 0.8409 | 5.946 | 1.189 | 20.22 |
| 10 | 1.7818 | 0.8909 | 5.612 | 1.122 | 19.08 |
| 11 | 1.8877 | 0.9439 | 5.297 | 1.059 | 18.01 |
| 12 | 2.0000 | 1.0000 | 5.000 | 1.000 | 17.00 |

## 5. Air, and the audible reference
- **Audible reference:** A4 = 440 Hz in air (343 m/s) has λ = 0.78 m, and 17 cycles last 39 ms.
- **Air stops carrying sound** when the wavelength approaches the molecular mean free path, about 68 nm at room conditions (general knowledge), which is about 5 GHz. A 1 nm wavelength in air would need 343 GHz, where there is no sound wave. Nanometer notes exist only in solids (as phonons) or in engineered nanomechanical structures.
- **Hearing:** a nanometer-scale chord lasts picoseconds to nanoseconds and is not audible. It would be probed by ultrafast pump-probe, Raman or Brillouin methods.

## 6. Smallest tuning, not smallest size
A separate result from L4157 and L4161: the generalised Tonnetz of an n-note tuning closes into a torus for every n from 7 upward (verified to n ≤ 120, see `rounds/L4157_L4161_report.md`). So 7 notes per octave is the smallest tuning that still gives a torus. This is a fact about ℤ/n and is unrelated to the physical scaling above.

## Summary
The torus is dimensionless, so only a physical carrier can be shrunk. A note needs about 17 cycles to separate semitones. In a solid with sound speed 5,000 m/s the whole 12-note octave fits down to about a 2 nm bottom wavelength with room to spare, and at 1 nm (5 to 10 THz) the top note reaches the atomic limit near 0.5 nm. Notes then last a few picoseconds, and at room temperature the vibration quanta are comparable to thermal energy, so cooling and phonon lifetime become the real limits. Air stops carrying sound long before that.

## Potential leads for future research
- **[Nano-material check]** Replace the 5,000 m/s guess and the 0.25 nm spacing with a specific crystal's dispersion (silicon, diamond or gold, say) and its measured phonon lifetimes. Requires looking up sources.
- **[Dispersion]** Real phonons slow down near the zone edge, so the 12-TET ratios would bend near the top of the octave. Compute how much for a 1D chain model, which is a short exercise.
- **[Q requirement]** Derive the Q or lifetime needed to resolve a semitone from first principles, instead of the rule of thumb.
- **[Nanomechanical resonators]** Check the highest frequencies reported for engineered resonators, to see how close the 100 nm and 10 nm rows are to real devices.
- **[T5 stays closed]** Do not read these numbers as support for any physical role of the Tonnetz.
