<!-- Fonte: https://ambisonics.ch/icst-ambisonics-plugins/12_render_bformat/
     Titolo: Render B-Format in REAPER | ICST Ambisonics
     Scaricata: 2026-11-11 (conversione automatica da HTML, impaginazione semplificata) -->

[Overview](/icst-ambisonics-plugins/01_overview/) [What's New](/icst-ambisonics-plugins/00_new/) [Quick Start: ICST Ambisonics Plugins in REAPER](/icst-ambisonics-plugins/04_quick_start/) [Installation](/icst-ambisonics-plugins/02_installation/) [Track Templates](/icst-ambisonics-plugins/05_open_track_templates/) [Step by Step Setup](/icst-ambisonics-plugins/06_step_by_step_setup/) [How it Works](/icst-ambisonics-plugins/03_how_it_works/) [ICST Encoders](/icst-ambisonics-plugins/10_icst_encoders/) [ICST Animator](/icst-ambisonics-plugins/11_animator/) [Motion Mapping](/icst-ambisonics-plugins/15_icst_ambi_motion_map/) [Setup & Workflow](/icst-ambisonics-plugins/16_motion_map_setup/) [ICST Kristall Motion Map — User Guide](/icst-ambisonics-plugins/18_kristall_motion_map/) [ICST Decoder](/icst-ambisonics-plugins/08_icst_decoder/) [ICST MultiDecoder](/icst-ambisonics-plugins/09_icst_multidecoder/) [Render B-Format in REAPER](/icst-ambisonics-plugins/12_render_bformat/) [OSC](/icst-ambisonics-plugins/13_osc/) [User Guide: 64 Sources with open-stage-control and ICST AmbiEncoder_64](/icst-ambisonics-plugins/13a_open_stage_control_64_sources/) [Best Practices](/icst-ambisonics-plugins/17_best_practices/) [Shortcuts](/icst-ambisonics-plugins/07_shortcuts/) [Downloads](/icst-ambisonics-plugins/08_downloads/)

# Render B-Format in REAPER

Level: Beginner | Audience: Composer, technician, student, studio user.

Use this page when you want the shortest reliable path to a clean Ambisonics export from REAPER. The goal is simple: render the **Bformat Master**, not the decoder output.

If you need to clarify ambiX, ACN/SN3D, FOA/HOA, or why the channel count matters, keep [Ambisonics Formats Explained](/learn/ambisonics-formats/) open next to this guide.

## What you will achieve

By the end, you will have:

- a correct B-format export from the **Bformat Master**
- the correct channel count for your HOA order
- a reusable metadata note for project handover and later verification

## REAPER tutorial: render B-format correctly

Use this short REAPER sequence for a clean Ambisonics export:

1. Set the **Bformat Master** track to **Solo**.
2. Open **File -> Render**.
3. Choose **Source: Stems (selected tracks)** or the equivalent track-based render mode.
4. Select **Bformat Master** as the render target.
5. Set **Sample rate** to `48000`.
6. Choose **Multichannel WAV / RF64** as the output format.
7. Set the **channel count** to match your HOA order:

  - `4` channels for FOA / 1st order
  - `9` channels for 2nd order
  - `16` channels for 3rd order
  - up to `64` channels for 7th order

8. Render one short test file first, then re-import it into REAPER and verify playback through the decoder or binaural path.

## Channel-count quick reference

| HOA order | Channels |
| --- | --- |
| 1st order / FOA | 4 |
| 2nd order | 9 |
| 3rd order | 16 |
| 4th order | 25 |
| 5th order | 36 |
| 6th order | 49 |
| 7th order | 64 |

## Meta text inside REAPER

Keep a short export note inside **Project Settings -> Notes** or in a session text file next to the render. This makes handover and later verification much easier.

Suggested meta text:

```
Render: B-format master
Format: ambiX (ACN / SN3D)
Sample rate: 48000 Hz
Channels: 64
HOA order: 7th
Source track: BFORMAT_MASTER
Decoder preset used for monitoring: [speaker preset name]
Binaural check: yes / no
Filename: scene01_O7_take01.wav
Notes: rendered from B-format master, not decoder output

```

## Common mistakes

- Rendering the **decoder output** instead of the **Bformat Master**
- Using the wrong channel count for the selected HOA order
- Forgetting to document whether monitoring was checked on speakers, headphones, or both
- Delivering a file without clear order and take information in the filename

## Related pages

- [Step-by-Step Setup](/icst-ambisonics-plugins/06_step_by_step_setup/)
- [Ambisonics Formats Explained](/learn/ambisonics-formats/)
- [Best Practices](/icst-ambisonics-plugins/17_best_practices/)
- [ICST Decoder](/icst-ambisonics-plugins/08_icst_decoder/)

[** ICST MultiDecoder](/icst-ambisonics-plugins/09_icst_multidecoder/)[OSC **](/icst-ambisonics-plugins/13_osc/)
