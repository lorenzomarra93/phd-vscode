<!-- Fonte: https://ambisonics.ch/icst-ambisonics-plugins/06_step_by_step_setup/
     Titolo: Step by Step Setup | ICST Ambisonics
     Scaricata: 2026-11-11 (conversione automatica da HTML, impaginazione semplificata) -->

[Overview](/icst-ambisonics-plugins/01_overview/) [What's New](/icst-ambisonics-plugins/00_new/) [Quick Start: ICST Ambisonics Plugins in REAPER](/icst-ambisonics-plugins/04_quick_start/) [Installation](/icst-ambisonics-plugins/02_installation/) [Track Templates](/icst-ambisonics-plugins/05_open_track_templates/) [Step by Step Setup](/icst-ambisonics-plugins/06_step_by_step_setup/) [How it Works](/icst-ambisonics-plugins/03_how_it_works/) [ICST Encoders](/icst-ambisonics-plugins/10_icst_encoders/) [ICST Animator](/icst-ambisonics-plugins/11_animator/) [Motion Mapping](/icst-ambisonics-plugins/15_icst_ambi_motion_map/) [Setup & Workflow](/icst-ambisonics-plugins/16_motion_map_setup/) [ICST Kristall Motion Map — User Guide](/icst-ambisonics-plugins/18_kristall_motion_map/) [ICST Decoder](/icst-ambisonics-plugins/08_icst_decoder/) [ICST MultiDecoder](/icst-ambisonics-plugins/09_icst_multidecoder/) [Render B-Format in REAPER](/icst-ambisonics-plugins/12_render_bformat/) [OSC](/icst-ambisonics-plugins/13_osc/) [User Guide: 64 Sources with open-stage-control and ICST AmbiEncoder_64](/icst-ambisonics-plugins/13a_open_stage_control_64_sources/) [Best Practices](/icst-ambisonics-plugins/17_best_practices/) [Shortcuts](/icst-ambisonics-plugins/07_shortcuts/) [Downloads](/icst-ambisonics-plugins/08_downloads/)

# Step by Step Setup

Level: Beginner to Intermediate | Audience: Composer, technician, student, studio user.

Use this page when you want to build the ICST Ambisonics routing manually instead of starting only from a ready-made template.

## Prerequisites

Before we begin, make sure you have **Reaper**, the **ICST Ambisonics plugins**, and any recommended **3rd-party plugins** installed.

❗ Important

Recommended baseline before starting:

- Reaper project sample rate: **48 kHz**
- All Ambisonics tracks set to **64 channels**
- ICST plugin set installed and visible in the FX browser
- Audio interface output mapping verified

## Creating a Reaper template

We will create the template step by step from top to bottom.

#### 1. Prepare Reaper

1. Open a **new, empty Reaper session**.

![empty_reaper](/icst-ambisonics-plugins/06_step_by_step_setup/empty_reaper.png)

2. Create a new track (**double-click** or use the menu).
3. Name the track **Decoder** and remove the master bus.

![01_dec](/icst-ambisonics-plugins/06_step_by_step_setup/01_Decoder_A.gif)

🔥 Tip

Create all tracks with **64 channels** by default and keep an eye on routing.

#### 2. Set up decoder routing

Decoder routing for an Oktagon setup:

- **Inputs:** 64 channels from the **Bformat Master** track
- **Outputs:** 8 channels to the audio interface

1. Open **ICST AmbiPlugins Decoder** in the **FX** window.

![open__FX_decoder](/icst-ambisonics-plugins/06_step_by_step_setup/FX_Decoder.png)

2. Open the AmbiDecoder and select a **speaker preset** (e.g. Oktagon).

![open_dec](/icst-ambisonics-plugins/06_step_by_step_setup/choose_dec_preset.gif)

3. Customize AmbiDecoder settings:

  - Ambisonics weighting
  - Ambisonics order (1st to 7th order)

![Dec-setting](/icst-ambisonics-plugins/06_step_by_step_setup/7_choose_dec_setting.gif)

4. Run a speaker test:

  - Press the **Speaker Test** button or test individual speakers.

![speaker_test](/icst-ambisonics-plugins/06_step_by_step_setup/speaker_test.png)

⚠️ Warning

Keep an eye on output volume.

🔥 Tip

**Routing sanity check (20 sec):**

1. Send pink noise or a test signal into the Bformat Master.
2. Confirm level activity on Decoder input meters.
3. Trigger speaker test and verify output order physically in the room.

#### 3. Create a Bformat master track

Create the **Bformat Master** track:

![02_BF-Master | 700](/icst-ambisonics-plugins/06_step_by_step_setup/02_BF-Master.gif)

- This track receives signals from:

  - Ambience encoders
  - B-format SFX
  - B-format players

- This is the main recording/render point for the final **B-format** signal.
- Set the track color to **red** (recommended).
- Route it to the **AmbiDecoder** and in parallel to a **binaural monitor** track.

#### 4. Create a Bformat player track

- Create a **64-channel track** and route it into the **Bformat Master** track.

![bformat-player](/icst-ambisonics-plugins/06_step_by_step_setup/bformat-player.png)

🔥 Tip

This allows **B-format files from 1st to 7th order** to be played.

#### 5. Enable binaural listening

- Create a new **64-channel track** and load a **binaural plugin** (e.g. *DearVR Ambi Micro.vst3*).
- Move the track to the top of your Reaper project.
- Route the **output of Bformat Master** to this binaural track.
- Mute **AmbiDecoder** if you want to monitor only the binaural output.

![Binaural-track](/icst-ambisonics-plugins/06_step_by_step_setup/Binaural_Track.gif)

🔥 Tip

Compare playback with **Solo/Mute** between AmbiDecoder and binaural decoder.

Example below shows a 5th-order B-format Ambisonic file on the player track:

![5th-order_bf](/icst-ambisonics-plugins/06_step_by_step_setup/5th-order-bf.png)

 Now you can play and monitor B-format files on speakers or headphones.

### Naming Convention (recommended)

Use stable names early to avoid routing mistakes:

- `DECODER`
- `BFORMAT_MASTER`
- `BINAURAL_MONITOR`
- `SRC_01` … `SRC_08`
- `MULTIENCODER_8SRC`

### 6. Mono Source & Ambisonics Encoder

- Create a new **Mono Source** track and load a mono audio file.

**Video Tutorial: AmbiEncoder Setup**

Mono AmbiEncoder overview:

![open monoencoder](/icst-ambisonics-plugins/06_step_by_step_setup/MonoEncoder_01.png)

- In the FX window, load the **ICST MonoEncoder**.
- Add an **AmbiEncoder (ICST)** (1-4) to the mono source.

Routing:

- MonoEncoder -> 64-channel output -> Bformat Master.

![MonnoEncoder](/icst-ambisonics-plugins/06_step_by_step_setup/MonoEncoder.png)

#### 7. Record motions in the Reaper track

Record motions in the MonoEncoder:

![rec_xyz](/icst-ambisonics-plugins/06_step_by_step_setup/rec_xyz.gif)

Play back saved motion:

![play_xyt](/icst-ambisonics-plugins/06_step_by_step_setup/play_xyz.gif)

### 8. Using the Multi-Encoder

In the next example, we use the **Multi-Encoder**:

1.

**Insert the Multi-Encoder Track**

  - Right-click in an empty Reaper track area and select **Insert Track from Template**.
  - Navigate to **ICST AmbiPlugins** and choose **ICST_AmbiEncoder_Multi_8src**.
  - This opens a Multi-Encoder with **8 mono sources** already routed into the encoder.

![MultiEncoder_routing | 550](/icst-ambisonics-plugins/06_step_by_step_setup/MultiEncoder_routing.png)

2.

**Control Sources in the Multi-Encoder**

  - If routing is correct, you can control the **placement and movement** of up to **8 sources**.

### AmbiEncoder Settings

1. **Understanding AmbiEncoder settings**

- AmbiEncoder settings are central to the workflow.
- The GIF below shows key AmbiEncoder features:

![Enc_Settings](/icst-ambisonics-plugins/06_step_by_step_setup/Enc_Settings.gif)

🔥 Tip

Watch the AmbiEncoder [Video tutorial](https://www.youtube.com/watch?v=aDa-vNWriLM&t=31s) for more details.

1. **ICST Distance Function**

- A unique feature of the **ICST Ambisonics Encoder** is its **distance function**, developed by **Martin Neukom** at ICST.
- This function enables different spatial configurations, from very fast to very slow movement behavior.

![Distanc_overview](/icst-ambisonics-plugins/06_step_by_step_setup/Distance.gif)

For in-depth instructions, refer to the **Distance tutorial**.

🔥 Tip

If you work with **distance**, define it at the start of the project to keep **XYZ scaling** consistent (example: `0.0` to `1.0`).

### Recording & Editing Source Movements

🔥 Tip

**Automation mode quick guide:**

- **Write:** overwrite completely (best for first pass)
- **Touch:** write only while touching control
- **Latch:** keeps writing after first touch until stop

For clean results, record in **Write**, then refine in **Touch**.

1. **Recording Movements in the Multi-Encoder**

To understand Multi-Encoder behavior, run this recording example:

- Set automation envelopes to **Write** mode.
- Press **Play** (Spacebar) and move **Src_1** in the Multi-Encoder radar.
- Repeat for other sources.

![MultiEnc_01_write](/icst-ambisonics-plugins/06_step_by_step_setup/MultiEnc_01_write.gif)

 Example with **Src_3**:

![Encoder_move_03](/icst-ambisonics-plugins/06_step_by_step_setup/Move_03.gif)

1. **Manually Editing XYZ Envelopes**

- To refine motion, edit **XYZ envelopes** manually.
- Hold **Shift** and click an envelope to create a new edit point.
- Move the point to adjust XYZ coordinates.

![Manuel_edit](/icst-ambisonics-plugins/06_step_by_step_setup/MultiEnc_Manuell_edit.gif)

1. **Playing Back the Recorded Ambisonic Scene**

![MultiEnc_plays_scene](/icst-ambisonics-plugins/06_step_by_step_setup/play_multienc.gif)

### Working with Groups

1. **Creating a Group in the Multi-Encoder**

- In the **Radar Display**, select multiple **Src points** to form a group.
- Assign a **group name** (e.g. **G1**).

![create_a_GP](/icst-ambisonics-plugins/06_step_by_step_setup/GP_select_scaled.png)

1. **Recording Group Movements**

- Choose a recording mode:

  - **Latch**: records after touching a source
  - **Touch**: records only while touching
  - **Write**: overwrites existing automation

![Rec_GP](/icst-ambisonics-plugins/06_step_by_step_setup/Rec_GP.gif)

1. **Playback & Evaluation**

![Play_GP](/icst-ambisonics-plugins/06_step_by_step_setup/play_GP.gif)

- Listen to the final group movement via **speakers (Decoder)** or **headphones (Binaural Decoder)**.

### Finalizing & Exporting

For a compact dedicated rendering guide, see [Render B-Format in REAPER](/icst-ambisonics-plugins/12_render_bformat/).

### Pre-Render Checklist

Before rendering, confirm:

- **Bformat Master** is soloed
- Ambisonics format/order matches your target pipeline
- No unintended limiter/compressor on the master path
- Filename contains order and take (example: `scene01_O5_take03.wav`)

1. **Rendering the Bformat Master**

Once satisfied, export the B-format:

- Select **Bformat Master** track and set it to **Solo**
- Open **Menu > Render**

**Render Settings:**

![Render_Master | 200](/icst-ambisonics-plugins/06_step_by_step_setup/render-master.png)

1. **Select Track (Stem Render)** → Choose **Bformat Master**.
2. **File Name** → Assign a **B-Format filename**.
3. **Sample Rate** → **48,000 Hz**.
4. **Channels** → 64 (for **7th-order Ambisonics**).
5. **Multichannel Format** → Set to **Multichannel Files**.
6. **Large File Support** → Use **Wave/RF64**.
7. **Click “Render”**.

Rendering info:

![render-info](/icst-ambisonics-plugins/06_step_by_step_setup/render_info.png)

 After rendering, Reaper shows a **Rendering Info** window with peak and LUFS values.

1. Drag and drop the rendered B-format file onto the **Bformat player** track, set it to **Solo**, and verify playback through the ICST decoder or binaural decoder.

### Troubleshooting (Quick)

- **No movement playback:** check automation lane visibility and write/touch/latch mode.
- **No decoder output:** verify send from Bformat Master to Decoder input.
- **Wrong speaker localization:** run speaker test again and verify hardware output mapping.
- **Binaural only / no speakers:** check mute/solo state between Decoder and Binaural track.

[** Track Templates](/icst-ambisonics-plugins/05_open_track_templates/)[How it Works **](/icst-ambisonics-plugins/03_how_it_works/)
