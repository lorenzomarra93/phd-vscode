<!-- Fonte: https://ambisonics.ch/icst-ambisonics-plugins/01_overview/
     Titolo: Overview | ICST Ambisonics
     Scaricata: 2026-11-11 (conversione automatica da HTML, impaginazione semplificata) -->

[Overview](/icst-ambisonics-plugins/01_overview/) [What's New](/icst-ambisonics-plugins/00_new/) [Quick Start: ICST Ambisonics Plugins in REAPER](/icst-ambisonics-plugins/04_quick_start/) [Installation](/icst-ambisonics-plugins/02_installation/) [Track Templates](/icst-ambisonics-plugins/05_open_track_templates/) [Step by Step Setup](/icst-ambisonics-plugins/06_step_by_step_setup/) [How it Works](/icst-ambisonics-plugins/03_how_it_works/) [ICST Encoders](/icst-ambisonics-plugins/10_icst_encoders/) [ICST Animator](/icst-ambisonics-plugins/11_animator/) [Motion Mapping](/icst-ambisonics-plugins/15_icst_ambi_motion_map/) [Setup & Workflow](/icst-ambisonics-plugins/16_motion_map_setup/) [ICST Kristall Motion Map — User Guide](/icst-ambisonics-plugins/18_kristall_motion_map/) [ICST Decoder](/icst-ambisonics-plugins/08_icst_decoder/) [ICST MultiDecoder](/icst-ambisonics-plugins/09_icst_multidecoder/) [Render B-Format in REAPER](/icst-ambisonics-plugins/12_render_bformat/) [OSC](/icst-ambisonics-plugins/13_osc/) [User Guide: 64 Sources with open-stage-control and ICST AmbiEncoder_64](/icst-ambisonics-plugins/13a_open_stage_control_64_sources/) [Best Practices](/icst-ambisonics-plugins/17_best_practices/) [Shortcuts](/icst-ambisonics-plugins/07_shortcuts/) [Downloads](/icst-ambisonics-plugins/08_downloads/)

# Overview

Level: Beginner | Audience: Composer, technician, student, studio user.

Use this page when you want a fast orientation before diving into setup, routing, or plugin-specific details.

The ICST Ambisonics Plugins form a REAPER-based production environment for Higher-Order Ambisonics: source positioning, B-format encoding, loudspeaker decoding, template-based session building, and OSC-based control.

![Overview_v3.1](/icst-ambisonics-plugins/01_overview/Overview_v3.1.png)

## Start here

Choose the fastest entry point for what you want to do next:

- **First working session:** [Quick Start](/icst-ambisonics-plugins/04_quick_start/)
- **Clean installation:** [Installation](/icst-ambisonics-plugins/02_installation/)
- **Build the routing from scratch:** [Step by Step Setup](/icst-ambisonics-plugins/06_step_by_step_setup/)
- **Render the B-format master correctly:** [Render B-Format in REAPER](/icst-ambisonics-plugins/12_render_bformat/)

## Core plugin chain

The standard production chain is:

`Source -> Encoder -> Bformat Master -> Decoder -> Speakers`

Optional monitoring branch:

`Bformat Master -> Binaural Decoder -> Headphones`

The key logic is simple:

- **Encoders** place or move sources in the Ambisonics field.
- The **Bformat Master** collects the encoded HOA signal.
- The **Decoder** turns the B-format field into loudspeaker playback.
- A separate **binaural decoder** is used for headphone monitoring.
- Final exports should be rendered from the **Bformat Master**, not from the decoder output.

## What the suite includes

The ICST Ambisonics Plugins are available in these formats:

- `VST3`
- `AU (Component)`
- `LV2`
LV2 is currently experimental and should not be treated as the primary production path.

The main modules are:

- **ICST Encoders** for source positioning and movement
- **ICST Decoder** for loudspeaker playback
- **ICST MultiDecoder** for layered or segmented loudspeaker arrays
- **Track templates** and **project templates** for faster setup
- **OSC support** for external control workflows

## Choose your path

If your goal is mainly practical, follow one of these paths:

- **I want sound quickly:** Quick Start -> Step by Step Setup -> Render B-Format
- **I want to understand the signal flow:** How it Works -> Decoder -> Best Practices
- **I want movement and external control:** Encoders -> OSC -> Best Practices

## Downloads and references

- Plugin releases: [https://github.com/schweizerweb/icst-ambisonics-plugins/releases](https://github.com/schweizerweb/icst-ambisonics-plugins/releases)
- Project documentation wiki: [https://github.com/schweizerweb/icst-ambisonics-plugins/wiki](https://github.com/schweizerweb/icst-ambisonics-plugins/wiki)
- Tutorials and site hub: [https://ambisonics.ch/](https://ambisonics.ch/)
- YouTube channel: [https://www.youtube.com/@ICSTAmbisonics](https://www.youtube.com/@ICSTAmbisonics)

## Development

Developer team:

- Christian Schweizer
- Johannes Schuett
- Martin Neukom

Additional production support:

- Video editing: Axel Kolb

[What's New **](/icst-ambisonics-plugins/00_new/)
