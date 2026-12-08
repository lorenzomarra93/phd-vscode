# Variable link v2.1: rule 1, model (c) (8 December 2026; v2: 24 November)

*v2.1b, 8 December: places at the centre are not taken; see "Places: the first run".*

Each sound has a **place** (azimuth, distance, height). Spectral similarity decides how far the two sounds leave their places to meet: at their places they are *many*, at one shared point they are *one*. With a positive Link (agreement) similar spectra join; with a negative Link (contradiction) similar spectra stay apart. This pair version is the basis of the coming timbral accumulation/rarefaction.

The analysis is the one of the 18 November panel (`../pipeline/differenza_spettro.py`): overlap or shift over 24 Bark bands. v2.1 asks it for frame-by-frame values (`--liscio 0`) and smooths in Lua, looking only at the past.

## What changed from v2 (test of 8 December, `legame_v2_calibrazione_2026-12-08.md`)
| v2 | v2.1 | Why |
|---|---|---|
| Sensitivity: contrast around the mean of the selection | **Many / One window** on the similarity | The overlap never goes below about 0.28, so the most different sounds never fully separated (108° of 150°); and the mean changed with the selection |
| 1 s centred smoothing | **Time to join / Time to split**, causal | Space moved about 0.5 s before the sound; joining and splitting had the same speed |
| Radius always 1, horizontal plane | **Places with distance and height**, taken from the encoder at the first run | The rule always pushed the sounds to the edge instead of respecting where they were |
| Test paths offered by a dialog | Places in the panel (automatable = own movement) | Simpler |
| | Warning on identical signals | Two identical signals apart give one phantom image, not two sounds |

Copy of v2 in `../archivio/legame_v2_prima_v2.1_2026-12-08/`.

## Files
- `legame_v2_pannello.jsfx`: the panel. Installed copy in `~/Library/Application Support/REAPER/Effects/ICST_regole/`; if you edit it here, copy it there again.
- `legame_v2_regola.lua`: analysis and application in one go. REAPER action: **Custom: legame_v2_regola.lua**.
- `prove/finto_reaper_legame_v21.py`: test with a simulated REAPER on `track1.wav`/`track2.wav` (needs `lupa`, see the end).

Version 1 (`legame_pannello.jsfx`, `legame_regola.lua`) stays as it was. Both versions write the same encoder sources: use one at a time, and not together with *Timbre and space 2*.

## The panel
| Control | What it does |
|---|---|
| **Link** (−1…+1) | + agreement: similar spectra → the sounds join. − contradiction: similar spectra → they stay apart. 0 = rule off, each sound stays at its place. |
| **Spectral difference measure** | *Overlap* or *Shift*. |
| **What they share** | *Movement and position*: when linked they go to the same point (angle, distance and height meet). *Movement only*: when linked they move in parallel at their starting angle (needs moving places). |
| **Place of A / B: azimuth** | Degrees, 0 = front, + = right. Automatable: a moving place is the sound's own movement. |
| **Many** (default 0.35) | Below this similarity the link is 0: in agreement the sounds stay at their places. |
| **One** (default 0.85) | Above this similarity the link is 1: in agreement the sounds are one point. Linear in between. |
| **Time to join** (default 1 s) | How fast the link grows. 0 = immediate. |
| **Time to split** (default 0.3 s) | How fast the link falls. Slow join and fast split = an accumulation that bursts; the opposite = a rarefaction that gathers slowly. |
| **Place of A / B: distance** | 0 = centre, 1 = edge. |
| **Place of A / B: height** | −1 below, 0 ear level, +1 above. |

All controls can be automation curves: the script reads them at every instant.

Hidden parameters: the old Sensitivity (kept only so that old projects keep their numbering), the two differences, the applied link and azimuths (written by the script: open their lanes to see what the rule did), and *Places taken* (set by the script after the first capture).

## How it works
For each instant (20 points per second):
- similarity s = 1 − difference;
- window g = clamp((s − Many) / (One − Many), 0, 1);
- rule link Lr = Link × g (agreement) or |Link| × (1 − g) (contradiction);
- link L follows Lr with Time to join (when Lr > L) or Time to split (when Lr < L), looking only at the past;
- centre = midpoint of the two places' azimuths; D = angle between them;
- separation = (1 − L) × D, or, with *Movement only*, (1 − L) × D + L × D₀;
- A = centre − separation/2, B = centre + separation/2; with *Movement and position* distance and height of each sound move towards their mean by L.

With L = 0 the sounds are exactly at their places. With L = 1 they are one point (or move in parallel).

## Places: the first run
At the first run with the v2.1 panel the script reads where sources 1 and 2 are in the encoder (azimuth, distance, height) and copies these values into the panel's place controls. From then on the places are yours: change them in the panel.

A source at the centre of the encoder (distance below 0.05) has no direction: it is not taken, and the panel values stay (v2.1b). If both places end up at distance 0 the script asks whether to set them to 1: two sounds at the centre are always in one point, whatever their azimuth, and the encoder curves stay flat.

It does this only if the two encoder sources have **no X/Y/Z automation**: curves are probably written by an earlier run and would bring back the old result. In that case it uses the panel values and says so in the console. To capture again: delete the X/Y/Z lanes of sources 1 and 2, put the sources where you want them in the encoder, run.

In the project of 8 December the old *Own path* lanes (now *Place … azimuth*) are flat at −75° and +75°: that is the widest the sounds will go. Delete them or redraw them if you want other places.

## Use
1. After updating: remove the panel from the track and add **JS: Variable link v2 - rule 1c (ICST 2026)** again (F5 in the FX browser), so REAPER loads v2.1. The script refuses an old panel.
2. Put the two sounds on the tracks of encoder **sources 1 and 2**. The upper track is A (source 1).
3. Place the sources in the encoder, or type the places in the panel.
4. Time selection over the sounds; select **the two tracks**.
5. Run **Custom: legame_v2_regola.lua**.
6. The console says on which track the encoder X/Y/Z curves were written (and how many points) and where the panel curves are; it reports similarity, window, times, places, angles and distances, and warns on identical signals. Log: `legame_v2_last_run.csv` next to the project, with the window and the times in the first line.

## Test with track1 / track2 (simulated REAPER)
Places ±75°, distance 1, Link +1, Overlap, window 0.35/0.85:

| Passage | Similarity | Angle v2 | Angle v2.1, times 0 | Angle v2.1, join 1 s / split 0.3 s |
|---|---|---|---|---|
| 0–4 s, dark against bright noise | 0.28 | 108° | 150° | 150° |
| 6.5–7.5 s, close colours | 0.79 | 28° | 19° | 73° (still joining) |
| 8.5–9.5 s | 0.76 | 39° | 26° | 29° |
| 10.5–13.5 s, swapped | 0.29 | 107° | 150° | 150° |
| 14.6–15.4 s, identical | 1.00 | 0° | 0° | 44° (still joining) |
| 16.6–19.4 s, dark against mid | 0.45 | 82° | 119° | 122° |
| 21–32 s, identical | 1.00 | 0° | 0° | 0° |

Timing: the material splits at 15.95 s and the angle opens at 16.05 s (v2 began at about 15.5 s). Places captured from an encoder with A at −30°/0.6 and B at +35°/0.6: the sounds stay inside the circle (distance 0.6) and the widest angle is 65°. Link 0: the sounds sit exactly at their places (error 0). Contradiction mirrors agreement.

## Limits
- Two sources only; accumulation/rarefaction with N sources and a hand-written *Fill* curve is the next step (`legame_v2_calibrazione_2026-12-08.md` §5).
- Many/One are absolute values of this overlap measure: other material may need other values (the console warns when the similarity never reaches Many or always stays above One).
- The places move along the circle in azimuth and straight in distance and height.
- The audio of the items is analysed, before effects.
- Tested with a simulated REAPER (real Lua 5.4, real Python, real audio); the v2.1 JSFX has not yet been loaded in REAPER.

## Repeating the simulated test
```sh
python3 -m venv /tmp/lupa_env && /tmp/lupa_env/bin/pip install lupa soundfile numpy
/tmp/lupa_env/bin/python prove/finto_reaper_legame_v21.py
```
