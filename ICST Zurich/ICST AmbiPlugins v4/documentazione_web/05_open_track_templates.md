<!-- Fonte: https://ambisonics.ch/icst-ambisonics-plugins/05_open_track_templates/
     Titolo: Track Templates | ICST Ambisonics
     Scaricata: 2026-11-11 (conversione automatica da HTML, impaginazione semplificata) -->

[Overview](/icst-ambisonics-plugins/01_overview/) [What's New](/icst-ambisonics-plugins/00_new/) [Quick Start: ICST Ambisonics Plugins in REAPER](/icst-ambisonics-plugins/04_quick_start/) [Installation](/icst-ambisonics-plugins/02_installation/) [Track Templates](/icst-ambisonics-plugins/05_open_track_templates/) [Step by Step Setup](/icst-ambisonics-plugins/06_step_by_step_setup/) [How it Works](/icst-ambisonics-plugins/03_how_it_works/) [ICST Encoders](/icst-ambisonics-plugins/10_icst_encoders/) [ICST Animator](/icst-ambisonics-plugins/11_animator/) [Motion Mapping](/icst-ambisonics-plugins/15_icst_ambi_motion_map/) [Setup & Workflow](/icst-ambisonics-plugins/16_motion_map_setup/) [ICST Kristall Motion Map — User Guide](/icst-ambisonics-plugins/18_kristall_motion_map/) [ICST Decoder](/icst-ambisonics-plugins/08_icst_decoder/) [ICST MultiDecoder](/icst-ambisonics-plugins/09_icst_multidecoder/) [Render B-Format in REAPER](/icst-ambisonics-plugins/12_render_bformat/) [OSC](/icst-ambisonics-plugins/13_osc/) [User Guide: 64 Sources with open-stage-control and ICST AmbiEncoder_64](/icst-ambisonics-plugins/13a_open_stage_control_64_sources/) [Best Practices](/icst-ambisonics-plugins/17_best_practices/) [Shortcuts](/icst-ambisonics-plugins/07_shortcuts/) [Downloads](/icst-ambisonics-plugins/08_downloads/)

# Track Templates

Level: Beginner | Audience: Composer, technician, student, studio user.

Use this page when you want to choose the right ICST project or track template instead of building every routing block manually.

The ICST Ambisonics Plugins install two sets of ready-made REAPER templates: **project templates** for starting a complete session, and **track templates** for inserting pre-configured tracks into an existing session.

## Project templates vs. track templates

**Project templates** (`.RPP` files) give you a complete, empty session with the full signal chain already in place: encoder, B-format master, and decoder. Use these when starting from scratch.

**Track templates** let you add a pre-configured encoder block — with the correct channel count and routing — into an existing project. Use these when you are expanding a session or building a custom layout.

## Available project templates

Two project templates are installed to `Users/Shared/AmbiPluginsTemp/ProjectTemplates`:

| Template | Contents | When to use |
| --- | --- | --- |
| `ICST_AmbiPlugins_MonoEncoder.RPP` | Single mono source, encoder, B-format master, decoder | First sessions, minimal setups, or testing a single moving source |
| `ICST_AmbiPlugins_MultiEncoder.RPP` | MultiEncoder with 16 mono source child tracks, B-format master, decoder | Most production work — start here for multi-source sessions |

## Available track templates

Two groups of track templates are installed to `Users/Shared/AmbiPluginsTemplatesTemp/TrackTemplates`:

**ICST AmbiPlugins** — core encoder blocks:

- `ICST_AmbiEncoder_Multi_8src` — MultiEncoder with 8 pre-routed mono sources. The most common starting point for adding a new source group to an existing session.
- MonoEncoder template — single source track with encoder pre-loaded and 64-channel output.

**ICST AmbiPlugins 3rdParty** — integrations with third-party spatial audio plugins such as IEM and SPARTA tools. Use these when combining ICST encoders with external processing in the same signal path.

![tracktemplate.png](/icst-ambisonics-plugins/05_open_track_templates/tracktemplate.png)

## How to insert a track template

1. Right-click in the empty track area in **REAPER**.
2. Select **Insert track from template**.
3. Navigate to the desired template group (**ICST AmbiPlugins** or **ICST AmbiPlugins 3rdParty**) and choose the template.

![Track_template](/icst-ambisonics-plugins/05_open_track_templates/Track_templates.gif)

After inserting, verify the routing between the new tracks and the existing B-format master to ensure a valid signal flow before adding audio.

## Related pages

- [Quick Start](/icst-ambisonics-plugins/04_quick_start/)
- [Step-by-Step Setup](/icst-ambisonics-plugins/06_step_by_step_setup/)
- [Best Practices](/icst-ambisonics-plugins/17_best_practices/)

[** Installation](/icst-ambisonics-plugins/02_installation/)[Step by Step Setup **](/icst-ambisonics-plugins/06_step_by_step_setup/)
