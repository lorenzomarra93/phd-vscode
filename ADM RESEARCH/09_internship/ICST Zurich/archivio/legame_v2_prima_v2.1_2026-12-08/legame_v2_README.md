# Variable link v2: rule 1, model (c) (24 November 2026)

Each sound has its own path. Spectral similarity decides how much movement the two sounds share. With a positive Link (agreement), the more similar the spectra, the more the sounds group together. With a negative Link (contradiction) the opposite holds: similar sounds take different ways.

Version 2 has four controls and no graphics window. The own paths are hidden parameters, drawn as automation lanes. The ear correction of v1 is gone. Sensitivity is new.

The analysis is the same as in the 18 November panel (`../pipeline/differenza_spettro.py`): overlap or shift over 24 Bark bands.

## Files
- `legame_v2_pannello.jsfx`: the panel. Installed copy in `~/Library/Application Support/REAPER/Effects/ICST_regole/`; if you edit it here, copy it there again.
- `legame_v2_regola.lua`: analysis and application in one go.
- `prove/finto_reaper_legame_v2.py`: test with a simulated REAPER (needs `lupa`, see the end of this file).

Version 1 (`legame_pannello.jsfx`, `legame_regola.lua`) stays as it was. The two versions find their own panels by name and do not interfere, but both write the same encoder sources: use one at a time.

## The panel
| Control | What it does |
|---|---|
| **Link** (−1…+1) | + agreement: similar spectra → shared movement. − contradiction: similar spectra → independent movements. 0 = rule off, each sound follows its own path. The absolute value sets how much the rule counts. |
| **Spectral difference measure** | *Overlap* (how far the two spectral shapes coincide band by band) or *Shift* (how far one spectrum must move in frequency to match the other). |
| **What they share** | *Movement and position*: when linked, the two sounds go to the same point (one group). *Movement only*: when linked, they move in parallel at the distance they had at the start of the selection. |
| **Sensitivity** (0…5) | Contrast around the average link of the selection. 0 = the link stays at its average: the spectrum moves nothing. 1 = as in v1. Above 1 small spectral changes become large spatial changes. |

Hidden parameters (automation lanes of the panel):
- **Own path of A / of B** (azimuth, −180…+180°, 0 = front, positive = right): draw these.
- Written by the script: the two differences, the applied link, the applied azimuths of A and B. Open their lanes to see what the rule did.

## How it works
For each instant:
- similarity s = 1 − difference;
- rule link Lr = Link × s (agreement) or |Link| × (1 − s) (contradiction);
- m = mean of Lr over the time selection;
- link L = m + Sensitivity × (Lr − m), kept between 0 and 1;
- centre = mean of the two own paths; D = distance between the paths;
- separation = (1 − L) × D, or, with *Movement only*, (1 − L) × D + L × D₀;
- A = centre − separation/2, B = centre + separation/2, on the horizontal plane, radius 1.

With L = 0 the sounds follow their own paths exactly. With L = 1 they are one group: at the same point, or in parallel motion.

## Use
1. Add **JS: Variable link v2 - rule 1c (ICST 2026)** to any track (if it does not show up: F5 in the FX browser).
2. Put the two sounds on the tracks of encoder **sources 1 and 2**. The upper track is A (source 1).
3. Draw the automation lanes **Own path of A** and **Own path of B** (track envelope button → the panel's parameters). If they are missing, the script offers to create two test paths (A from −30° to −150°, B from +30° to +150°).
4. Time selection over the sounds; select **the two tracks**.
5. *Actions → Load ReaScript… → `legame_v2_regola.lua`* → Run.
6. The console reports similarity, mean link, applied link and distances. The encoder's radar shows A and B.
7. Change a control or a curve → run the script again.

## Suggested tests
Pair `SA_dente220_40s` (A) + `S1_dente220_filtro_scende` (B), 40 s, Link +1, Overlap, test paths, *Movement and position*. Similarity falls from 0.98 to 0.37 as the filter closes; the mean link is 0.71.

| Sensitivity | t = 0 s | t = 20 s | t = 30 s | t = 40 s |
|---|---|---|---|---|
| 0 | ±9° | ±26° | ±35° | ±43° (link fixed at 0.71) |
| 1 (= v1) | ±1° | ±24° | ±55° | ±95° |
| 3 | 0° | ±19° | ±96° | ±150° (link from 1 to 0) |

Contradiction (Link −1), Sensitivity 2: the sounds follow their own paths at the start, then link as the spectra drift apart; at the end they are at ±4°.

Values computed with the simulated REAPER.

## Limits
- The mean m depends on the time selection: a different selection gives a different centre for the contrast.
- With high Sensitivity the link saturates at 0 or 1 (with Sensitivity 3 in the test above, in more than half of the points): the movement becomes all-or-nothing. The console reports how many points were clipped.
- The audio of the items is analysed, before effects.
- Horizontal plane, fixed radius: paths are azimuth only.
- *Movement only* takes the starting distance at the start of the selection.
- Tested only with a simulated REAPER (real Lua 5.4, real Python, real audio). The JSFX has not yet been loaded in REAPER.
- The Python analysis is shared with v1 and is not translated; v2 does not show its messages.

## Repeating the simulated test
```sh
python3 -m venv /tmp/lupa_env && /tmp/lupa_env/bin/pip install lupa soundfile numpy
/tmp/lupa_env/bin/python prove/finto_reaper_legame_v2.py
```
