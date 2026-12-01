<!-- Fonte: https://ambisonics.ch/icst-ambisonics-plugins/
     Titolo: ICST Ambisonics Plugins | ICST Ambisonics
     Scaricata: 2026-11-11 (conversione automatica da HTML, impaginazione semplificata) -->

[Overview](/icst-ambisonics-plugins/01_overview/) [What's New](/icst-ambisonics-plugins/00_new/) [Quick Start: ICST Ambisonics Plugins in REAPER](/icst-ambisonics-plugins/04_quick_start/) [Installation](/icst-ambisonics-plugins/02_installation/) [Track Templates](/icst-ambisonics-plugins/05_open_track_templates/) [Step by Step Setup](/icst-ambisonics-plugins/06_step_by_step_setup/) [How it Works](/icst-ambisonics-plugins/03_how_it_works/) [ICST Encoders](/icst-ambisonics-plugins/10_icst_encoders/) [ICST Animator](/icst-ambisonics-plugins/11_animator/) [Motion Mapping](/icst-ambisonics-plugins/15_icst_ambi_motion_map/) [Setup & Workflow](/icst-ambisonics-plugins/16_motion_map_setup/) [ICST Kristall Motion Map — User Guide](/icst-ambisonics-plugins/18_kristall_motion_map/) [ICST Decoder](/icst-ambisonics-plugins/08_icst_decoder/) [ICST MultiDecoder](/icst-ambisonics-plugins/09_icst_multidecoder/) [Render B-Format in REAPER](/icst-ambisonics-plugins/12_render_bformat/) [OSC](/icst-ambisonics-plugins/13_osc/) [User Guide: 64 Sources with open-stage-control and ICST AmbiEncoder_64](/icst-ambisonics-plugins/13a_open_stage_control_64_sources/) [Best Practices](/icst-ambisonics-plugins/17_best_practices/) [Shortcuts](/icst-ambisonics-plugins/07_shortcuts/) [Downloads](/icst-ambisonics-plugins/08_downloads/)

# ICST Ambisonics Plugins

The **ICST Ambisonics Plugins** are a comprehensive production environment for **Higher Order Ambisonics (HOA)**. They are designed for spatial composition, group movement, flexible loudspeaker layouts, and multichannel production workflows.

The suite supports up to **64 sources**, which can be encoded to **B-format / HOA** and decoded to freely configurable loudspeaker setups. Core modules include **MonoEncoder**, **StereoEncoder**, **MultiEncoder_64**, **AmbiDecoder**, and **MultiDecoder**.

ICST intentionally does not provide its own **binaural decoder**, since several strong free options already exist. Recommended choices include the **IEM BinauralDecoder** and the free **dearVR AMBI MICRO** ambisonics plugin.

A key strength is the direct connection between **panning, automation, and OSC control**. In **REAPER**, this creates a flexible workflow for both compositional and production-oriented work up to **7th order**.

[** Download (GitHub Releases)](https://github.com/schweizerweb/icst-ambisonics-plugins/releases)[** What's new in v4.0](/icst-ambisonics-plugins/00_new/)[** Quick Start](/icst-ambisonics-plugins/04_quick_start/)[** Ambisonics Formats](/learn/ambisonics-formats/)

**New to Ambisonics?** Start with [Ambisonics 101](/ambisonics-101/) and the [Ambisonics Formats reference](/learn/ambisonics-formats/), then move to the [Quick Start guide](/icst-ambisonics-plugins/04_quick_start/) — you’ll have a working spatial audio setup in REAPER in under 10 minutes.

[1

Overview

Orientation page for the ICST Ambisonics Plugins in REAPER: what the suite includes, how the core signal chain works, and where to start.

**](/icst-ambisonics-plugins/01_overview/)[2

What's New

**](/icst-ambisonics-plugins/00_new/)[3

Quick Start: ICST Ambisonics Plugins in REAPER

Get Ambisonics running in REAPER in minutes — open the MultiEncoder template, verify audio routing, and produce your first spatialised session with the ICST plugins.

**](/icst-ambisonics-plugins/04_quick_start/)[4

Installation

Install guide for the ICST Ambisonics Plugins on macOS and Windows, including REAPER dependencies, file locations, and first troubleshooting checks.

**](/icst-ambisonics-plugins/02_installation/)[5

Track Templates

Overview of the ICST track template groups in REAPER — what each template contains, when to use which, and how to insert them into your session.

**](/icst-ambisonics-plugins/05_open_track_templates/)[6

Step by Step Setup

Detailed REAPER setup guide for building an ICST Ambisonics session from scratch: decoder, Bformat Master, binaural path, encoders, and movement recording.

**](/icst-ambisonics-plugins/06_step_by_step_setup/)[7

How it Works

Core signal-flow overview for the ICST Ambisonics Plugins in REAPER: what each stage does, what is required, and what stays optional.

**](/icst-ambisonics-plugins/03_how_it_works/)[8

ICST Encoders

Guide to the ICST Encoders for source positioning, movement, grouping, and OSC-based control in Ambisonics sessions.

**](/icst-ambisonics-plugins/10_icst_encoders/)[9

ICST Animator

Tutorial and reference for the ICST Animator: move, rotate and transform source groups in the Multi-AmbiEncoder_64 on a timeline.

**](/icst-ambisonics-plugins/11_animator/)[10

Source Motion Mapping for Spatial Composition in REAPER

Create and automate spatial source trajectories in REAPER with the ICST AmbiEncoder64 Motion Map, including motion shapes, coordinates, timing, presets, automation writing, and live OSC preview.

**](/icst-ambisonics-plugins/15_icst_ambi_motion_map/)[11

Setup & Workflow

Install the ICST Ambi Motion Map, load its Lua scripts in REAPER, configure optional Python live OSC preview, and prepare the basic source-motion workflow on macOS or Windows.

**](/icst-ambisonics-plugins/16_motion_map_setup/)[12

ICST Kristall Motion Map — User Guide

Installation and user guide for JS_ICST_Kristall_Motion_Map.lua — a standalone REAPER script that moves up to 64 AmbiEncoder sources through a 3D crystal-lattice step sequencer with real-time GUI, OSC output, and named presets.

**](/icst-ambisonics-plugins/18_kristall_motion_map/)[13

ICST Decoder

Guide to the ICST Decoder for loudspeaker playback in Ambisonics sessions: when to use it, how to set it up, and which mistakes to avoid.

**](/icst-ambisonics-plugins/08_icst_decoder/)[14

ICST MultiDecoder

Guide to the ICST MultiDecoder for layered or segmented loudspeaker arrays: when to use it, how the units work, and which mistakes to avoid.

**](/icst-ambisonics-plugins/09_icst_multidecoder/)[15

Render B-Format in REAPER

Compact REAPER guide for rendering the Bformat Master correctly, choosing the right channel count, and documenting export metadata.

**](/icst-ambisonics-plugins/12_render_bformat/)[16

OSC

Practical entry page for OSC control with the ICST AmbiEncoder: what it can control, first test steps, and where to go for syntax and advanced workflows.

**](/icst-ambisonics-plugins/13_osc/)[17

User Guide: 64 Sources with open-stage-control and ICST AmbiEncoder_64

User guide for controlling 64 sources with open-stage-control and the ICST AmbiEncoder_64 in REAPER.

**](/icst-ambisonics-plugins/13a_open_stage_control_64_sources/)[18

Best Practices

Practical rules for stable Ambisonics sessions in REAPER, including signal flow, monitoring separation, export discipline, and setup order.

**](/icst-ambisonics-plugins/17_best_practices/)[19

Shortcuts

Shortcut reference for the ICST Encoder and Decoder interfaces in REAPER, including radar interaction and multi-source editing gestures.

**](/icst-ambisonics-plugins/07_shortcuts/)[20

Downloads

All download links for the ICST Ambisonics Plugins, the ICST Ambisonics Tools for Max/MSP, and the broader collection of templates, presets, and guides.

**](/icst-ambisonics-plugins/08_downloads/)
