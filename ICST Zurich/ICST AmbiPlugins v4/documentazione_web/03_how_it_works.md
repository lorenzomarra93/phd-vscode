<!-- Fonte: https://ambisonics.ch/icst-ambisonics-plugins/03_how_it_works/
     Titolo: How it Works | ICST Ambisonics
     Scaricata: 2026-11-11 (conversione automatica da HTML, impaginazione semplificata) -->

[Overview](/icst-ambisonics-plugins/01_overview/) [What's New](/icst-ambisonics-plugins/00_new/) [Quick Start: ICST Ambisonics Plugins in REAPER](/icst-ambisonics-plugins/04_quick_start/) [Installation](/icst-ambisonics-plugins/02_installation/) [Track Templates](/icst-ambisonics-plugins/05_open_track_templates/) [Step by Step Setup](/icst-ambisonics-plugins/06_step_by_step_setup/) [How it Works](/icst-ambisonics-plugins/03_how_it_works/) [ICST Encoders](/icst-ambisonics-plugins/10_icst_encoders/) [ICST Animator](/icst-ambisonics-plugins/11_animator/) [Motion Mapping](/icst-ambisonics-plugins/15_icst_ambi_motion_map/) [Setup & Workflow](/icst-ambisonics-plugins/16_motion_map_setup/) [ICST Kristall Motion Map — User Guide](/icst-ambisonics-plugins/18_kristall_motion_map/) [ICST Decoder](/icst-ambisonics-plugins/08_icst_decoder/) [ICST MultiDecoder](/icst-ambisonics-plugins/09_icst_multidecoder/) [Render B-Format in REAPER](/icst-ambisonics-plugins/12_render_bformat/) [OSC](/icst-ambisonics-plugins/13_osc/) [User Guide: 64 Sources with open-stage-control and ICST AmbiEncoder_64](/icst-ambisonics-plugins/13a_open_stage_control_64_sources/) [Best Practices](/icst-ambisonics-plugins/17_best_practices/) [Shortcuts](/icst-ambisonics-plugins/07_shortcuts/) [Downloads](/icst-ambisonics-plugins/08_downloads/)

# How it Works

Level: Beginner | Audience: Composer, technician, student, studio user.

Use this page when you want to understand the basic logic of the ICST Ambisonics workflow before building or modifying a session.

## The signal chain in one minute

The standard production chain is:

`Source -> Encoder -> Bformat Master -> Decoder -> Speakers`

Optional monitoring branch:

`Bformat Master -> Binaural Decoder -> Headphones`

The most important rule is this:

- the **encoder** creates the HOA / B-format field
- the **Bformat Master** is the central collection and render point
- the **decoder** is for monitoring over loudspeakers
- headphone monitoring should use a **separate binaural decoder**
- final export should come from the **Bformat Master**, not from the decoder output

A helpful way to think about Ambisonics is this: the system does not primarily store speakers or objects, but a **sound field representation**. The decoder does not “create space” afterwards. It projects an already encoded spatial field onto a concrete loudspeaker setup.

## What each part does

- **Source**
A mono or multichannel sound source that you want to place in space.
- **Encoder**
Positions or moves the source inside the Ambisonics field.
- **Bformat Master**
Receives the encoded HOA signal and acts as the main recording and rendering point.
- **Decoder**
Translates the B-format field into loudspeaker signals for the actual room.
- **Binaural decoder**
Converts the same HOA signal into headphone monitoring without changing the loudspeaker decoder setup.

## Required vs optional

Required for a basic loudspeaker setup:

- source track
- encoder
- Bformat Master
- decoder

Optional but often useful:

- binaural monitoring path
- B-format player track
- track templates or project templates
- OSC control
- MultiDecoder for layered or segmented arrays

## Typical REAPER structure

The following image shows a typical Ambisonics workflow:

![01_easyworkflow](/icst-ambisonics-plugins/03_how_it_works/01_easy_workflow.png)

The next image shows the ICST plugin signal flow:

![0_workflow_](/icst-ambisonics-plugins/03_how_it_works/02_workflow.png)

In **REAPER**, the signal flow often appears like this:

![03_reaper_workflow](/icst-ambisonics-plugins/03_how_it_works/03_reaper_workflow.png)

Typical track roles:

- **Decoder**
- **Bformat Master**
- **B-format (ambiX) Player**
- **MultiEncoder** with mono child tracks

![Ambi_Signalflow](/icst-ambisonics-plugins/03_how_it_works/Ambi_Signalflow.jpg)

## Which encoder should you use?

Use **MonoEncoder** when:

- you want to position or automate one source at a time
- you are learning the workflow
- you want the clearest routing per source

Use **MultiEncoder** when:

- you want to manage several sources in one interface
- you need grouped motion or choreographic movement
- you want a template-based setup with multiple source tracks already prepared

## Common misunderstandings

- **The decoder is not the render target.**
It is mainly the loudspeaker-monitoring stage.
- **The Bformat Master is not just another bus.**
It is the central HOA signal that should stay stable and clearly named.
- **Binaural monitoring is not the same as the loudspeaker decoder.**
Treat it as a separate listening branch.
- **Higher order is not automatically better.**
The HOA order should match the real loudspeaker density and the production goal.

## Next steps

- [Step by Step Setup](/icst-ambisonics-plugins/06_step_by_step_setup/)
- [ICST Encoders](/icst-ambisonics-plugins/10_icst_encoders/)
- [ICST Decoder](/icst-ambisonics-plugins/08_icst_decoder/)
- [Best Practices](/icst-ambisonics-plugins/17_best_practices/)

[** Step by Step Setup](/icst-ambisonics-plugins/06_step_by_step_setup/)[ICST Encoders **](/icst-ambisonics-plugins/10_icst_encoders/)
