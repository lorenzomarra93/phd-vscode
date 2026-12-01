<!-- Fonte: https://ambisonics.ch/icst-ambisonics-plugins/08_icst_decoder/
     Titolo: ICST Decoder | ICST Ambisonics
     Scaricata: 2026-11-11 (conversione automatica da HTML, impaginazione semplificata) -->

[Overview](/icst-ambisonics-plugins/01_overview/) [What's New](/icst-ambisonics-plugins/00_new/) [Quick Start: ICST Ambisonics Plugins in REAPER](/icst-ambisonics-plugins/04_quick_start/) [Installation](/icst-ambisonics-plugins/02_installation/) [Track Templates](/icst-ambisonics-plugins/05_open_track_templates/) [Step by Step Setup](/icst-ambisonics-plugins/06_step_by_step_setup/) [How it Works](/icst-ambisonics-plugins/03_how_it_works/) [ICST Encoders](/icst-ambisonics-plugins/10_icst_encoders/) [ICST Animator](/icst-ambisonics-plugins/11_animator/) [Motion Mapping](/icst-ambisonics-plugins/15_icst_ambi_motion_map/) [Setup & Workflow](/icst-ambisonics-plugins/16_motion_map_setup/) [ICST Kristall Motion Map — User Guide](/icst-ambisonics-plugins/18_kristall_motion_map/) [ICST Decoder](/icst-ambisonics-plugins/08_icst_decoder/) [ICST MultiDecoder](/icst-ambisonics-plugins/09_icst_multidecoder/) [Render B-Format in REAPER](/icst-ambisonics-plugins/12_render_bformat/) [OSC](/icst-ambisonics-plugins/13_osc/) [User Guide: 64 Sources with open-stage-control and ICST AmbiEncoder_64](/icst-ambisonics-plugins/13a_open_stage_control_64_sources/) [Best Practices](/icst-ambisonics-plugins/17_best_practices/) [Shortcuts](/icst-ambisonics-plugins/07_shortcuts/) [Downloads](/icst-ambisonics-plugins/08_downloads/)

# ICST Decoder

Level: Intermediate | Audience: Technician, composer, student, studio user.

Use this page when you want reliable loudspeaker playback from the B-format master and need a decoder that matches a real speaker array.

For the practical meaning of **B-Format**, **FOA/HOA**, **ambiX**, **ACN/SN3D**, and channel counts, see [Ambisonics Formats Explained](/learn/ambisonics-formats/).

## When to use ICST Decoder

Use the **ICST Decoder** when:

- you need playback on a defined loudspeaker array
- you want to load or build speaker presets for a room
- you need control over Ambisonics order, weighting, delay, and filtering
- you want reproducible speaker-based monitoring in REAPER

Use a separate **binaural decoder** when the goal is headphone monitoring only.

## What the decoder does

Decoding is the stage between the Ambisonics B-format field and physical loudspeaker reproduction. Geometry, delay, weighting, filtering, and order all influence the resulting spatial image.

The **ICST Decoder** was developed for flexible loudspeaker setups in studio and live contexts. In addition to standard arrays such as Quadro, Octagon, or 7.1.4, it can also handle asymmetric or individually measured speaker layouts.

## Plugin formats

The **ICST Decoder** is available as:

- `VST3`
- `AU (Component)`
- `LV2`
LV2 is experimental and should not be treated as the main production path.

All examples on this page assume **REAPER**, which supports up to 128 audio channels per track.

## Overview

![ICST Ambisonics Decoder Overview](/icst-ambisonics-plugins/08_icst_decoder/decoder-overview.png)

### Main areas of the interface

1. **Radar** for the horizontal speaker view
2. **Vertical radar view**
3. **Speaker parameters**

  - channel index
  - speaker name
  - Cartesian and polar coordinates

🔥 Tip

Double-click parameter fields to enter values directly.

### Settings and help

1. Gear icon -> speaker settings window
2. Question mark -> help window

**Speaker Parameter Editor:**

![Speaker Parameter Editor](/icst-ambisonics-plugins/08_icst_decoder/CleanShot%202026-02-11%20at%2010.59.50@2x.png)

### Keyboard shortcuts

| Action | Shortcut |
| --- | --- |
| Mute selected source or speaker | `Ctrl + Shift + M` |
| Solo selected source or speaker | `Ctrl + Shift + S` |

## Recommended REAPER structure

![Workflow schematic](/icst-ambisonics-plugins/08_icst_decoder/CleanShot%202026-02-10%20at%2017.28.25@2x.png)

Create three 64-channel tracks:

1. **B-format source track**
2. **Ambisonics bus / Bformat Master**
3. **Decoder track**

![Track setup](/icst-ambisonics-plugins/08_icst_decoder/CleanShot%202026-02-10%20at%2017.36.04@2x.png)

This separation keeps the session transparent and makes later troubleshooting much easier.

📝 Note

The decoder is not just a speaker router. It projects a **B-format sound field** onto a real loudspeaker array. This is why speaker geometry, Ambisonics order, weighting, delay, and filtering all affect the perceived image.

If you want the conceptual background, see: [Why the decoder sounds the way it does – Methodological context](/post/decoder-methodological-context/)

## Decoder logic in three steps

You can think of decoder work in three stages:

1. **Geometry**
Loudspeaker coordinates define **where** the system places speakers in space.
2. **Timing**
Delay compensation defines **when** signals arrive at the listening position.
3. **Voicing**
Weighting, filtering, and related settings shape **how clearly** or **how coloured** the result is perceived.

That order matters. First make geometry reliable, then stabilise timing, then refine the sound.

🔥 Tip

**Decoder series:**

- **Geometry:** [XYZ and AED – Comparing coordinate systems](/post/xyz-vs-aed-koordinatensysteme/)
- **Timing:** [Scaling and delay compensation](/post/decoder-skalierung-laufzeitkompensation/)
- **Voicing:** [The Filter tab – Practical examples and use cases](/post/decoder-filter-praxisbeispiele/)

## Basic setup

1. Insert the **ICST AmbiDecoder** on the decoder track.
2. Open the speaker settings.
3. Load a preset or define your own loudspeaker layout.
4. Set the Ambisonics **order** and **channel weighting**.
5. Scale room dimensions if needed.
6. Run a speaker test before rehearsal, recording, or export.

![Add plugin](/icst-ambisonics-plugins/08_icst_decoder/CleanShot%202026-02-10%20at%2017.54.52@2x.png)

![Speaker editing](/icst-ambisonics-plugins/08_icst_decoder/Speaker_Editing.gif)

![Ambisonics order](/icst-ambisonics-plugins/08_icst_decoder/CleanShot%202026-02-11%20at%2009.30.18@2x.png)

### Choosing a weighting scheme

Weighting changes the trade-off between spatial focus and stability.

- **Max-rE:** usually the best starting point for clear localization and focused images
- **In-Phase:** often more stable on irregular arrays or difficult listening positions
- **Basic:** useful as a neutral reference when comparing behaviours

If you are unsure, start with **Max-rE**, then compare with **In-Phase** on the real array.

## Per-speaker control

You can edit speaker-specific parameters and save them as presets.

![Speaker settings detail](/icst-ambisonics-plugins/08_icst_decoder/CleanShot%202026-02-10%20at%2018.57.37@2x.png)

Optional filter processing is available per speaker:

![Filter types](/icst-ambisonics-plugins/08_icst_decoder/CleanShot%202026-02-11%20at%2011.11.32@2x.png)

## Audio test function

![Audio test](/icst-ambisonics-plugins/08_icst_decoder/Decoder%20Audio%20test.gif)

The integrated test section includes:

- pink noise generator
- individual speaker tests
- sequential speaker test
- mute and solo shortcuts

This is the fastest way to verify whether the physical system matches the preset and output routing.

## Quick session check

Before rehearsal or recording, verify:

1. level is visible at the decoder input
2. the speaker order matches the room
3. the correct preset is loaded
4. the decoder order matches the B-format source
5. loudspeaker and binaural monitoring are not accidentally running in parallel

🔥 Tip

Save presets with a stable naming scheme such as `Room_Array_Order_Date`.

## Common mistakes

- sending the wrong track into the decoder
- loading a speaker preset that does not match the real hardware mapping
- forgetting to verify order and weighting against the source material
- treating the decoder as the render target instead of the Bformat Master
- running loudspeaker and binaural monitoring in parallel unintentionally

## Presets

![Save presets](/icst-ambisonics-plugins/08_icst_decoder/save%20decoder%20presets.gif)

Speaker presets can be saved and reloaded at any time, which is essential for reproducible room setups.

## Next step

If your array uses multiple elevation layers or different speaker subsets, continue with:

- [ICST MultiDecoder](/icst-ambisonics-plugins/09_icst_multidecoder/)

Related pages:

- [Step by Step Setup](/icst-ambisonics-plugins/06_step_by_step_setup/)
- [Render B-Format in REAPER](/icst-ambisonics-plugins/12_render_bformat/)
- [Ambisonics Formats Explained](/learn/ambisonics-formats/)
- [Best Practices](/icst-ambisonics-plugins/17_best_practices/)

## Go deeper

These articles extend the concepts on this page with practical examples and theoretical background:

- [Why the decoder sounds the way it does – Methodological context](/post/decoder-methodological-context/)
- [How it Works](/icst-ambisonics-plugins/03_how_it_works/)
- [ICST MultiDecoder](/icst-ambisonics-plugins/09_icst_multidecoder/)
- [Best Practices](/icst-ambisonics-plugins/17_best_practices/)
- [Binaural Monitoring im ICST-Workflow](/post/binaural-monitoring-icst-workflow/)
- [Den B-Format-Master exportieren – AmbiX, Kanalreihenfolge und Normalisierung](/post/b-format-export-reaper/)
- [Ambisonics-Mikrofon aufnehmen – A-Format, B-Format und die ICST-Integration](/post/ambisonics-mikrofon-a-format-b-format/)
- [Welche Ambisonics-Ordnung brauche ich?](/post/hoa-ordnung-wahl-praxis/)
- [Szenen-Rotation – Das gesamte B-Format-Feld drehen](/post/szenen-rotation-b-format-transform/)

[** ICST Kristall Motion Map — User Guide](/icst-ambisonics-plugins/18_kristall_motion_map/)[ICST MultiDecoder **](/icst-ambisonics-plugins/09_icst_multidecoder/)
