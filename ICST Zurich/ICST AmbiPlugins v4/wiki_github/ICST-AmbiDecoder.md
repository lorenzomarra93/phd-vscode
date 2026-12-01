<img src="Screenshot_Decoder_3.0.0.png" width=250>

## General

Since Version 3.0, the ICST Ambisonics Plugins are shipped with variable ambisonics order. The order can be defined in the settings window. This allows to switch between orders without recreating spatial information.

### Input

The number of used input signals equals to the number of ambisonics channels of the chosen ambisonics order.

Requirements:

* ACN channel order [Ambisonic Channels](https://ambisonics.ch/post/ambisonic-channels-sequence)
* SN3D normalization

Note: The following Coordinate system of type Navigation (clockwise angle) is assumed. The AmbiX cartesian coordinate system (Right = +X, Front = +Y, Top = +Z).

### Output

The number of processed output channels corresponds to the number of defined speakers in the plug-in. A maximum of 64 channels is supported.

## Viewing-Layers

* Edit mode: Shows the speaker placements.
* Standard mode: Shows all movements and placements from all connected AmbiEncoder-Plugin.

## Settings <img src=settings.png height=30>

Click on the settings button opens an always-on-top window, containing all plugin settings. The individual tabs are described here:

![Decoder_Settings](Screenshot_Decoder_3.0.0_Settings.png)

### Speakers

Edit mode: Toggle between speaker edit mode and source display mode

#### Presets

| Control | Description |
| ------- | ----------- |
| Drop down list | choose existing preset |
| Button ***save*** | store current settings as preset |
| Button ***manage*** | import/export/reset/delete presets |
| Button ***manage filters*** | import/export/reset/delete speaker filter presets |

#### Speaker list

| Columns | Description |
| ------- | ----------- |
| CH | Channel Index |
| Name | Source name (display) |
| X, Y, Z | Individual cartesian speaker coordinates (relative in Group Mode) |
| A, E | Individual polar speaker corrdinates (relative in Group Mode) |
| D [m] | Distance metered from the center of the room/hall in meters |
| Delay [ms] | Total sound delay from speaker to center |
| Delay comp. [ms] | Automatic Delay compensation for the speaker position in milliseconds |
| Color | Color of the speaker in the radar view |
| Mute | Individual mute for each speaker |
| Gain [dB] | An individual gain for each speaker can be applied |
| Test | Speaker audio tester - White noise generator for each individual channels |
| Filter | Shows if any filter is active, the filter curve is displayed as thumbnail. A click on the thumbnail opens the detailled filter setting dialog |

#### Buttons

| Button | Description |
| ------ | ----------- |
| Test all speakers | Sends a white noise signal [clockwise] to the speakers |
| CSV | Import/Export speaker settings list from/into a CSV file |
| Scaling | Allows to proportionally stretch/shrink the existing speaker placements in all 3 dimensions (X/Y/Z) |

#### Filters

(can be individually configured for each speaker)

| Parameter | Description |
| --------- | ----------- |
| Type | Filter types: <ul><li>Low pass</li><li>High Pass</li><li>Band Pass</li><li>Low Pass 1st order</li><li>High Pass 1st order</li><li>Notch</li><li>Low Shelf</li><li>High Shelf</li><li>Peak</li></ul> |
| Frequency [Hz] | Cut-off/Center-Frequency for the filter |
| Q-Value | Used for all filters, except 1st order low/high pass |
| Gain factor | Used for notch, peak, low/high shelf filters |
| Graph | The filter curve is precalculated and displayed in the graph |
| Presets | Settings can be loaded from presets, or saved to a new preset |

### Ambisonics

The following channel weightings can be selected:

| Method | Description |
| ------ | ----------- |
| In-phase | The weighting of ambisonics channels is based on the order of the channels. [calculate in phase](https://www.zhdk.ch/file/live/6b/6b596cd1d45e8b5caad2242a2971f5bda279cf8e/2007_neukom_aes_ambipanning.pdf) |
| Max-rE | Same with slightly different algorithm |
| Basic | Sets all weights to 1 |
| Manual | The weights of each ambisonics-dimension can be individually changed using the sliders |

The ambisonics order can be selected at the top right corner.

### OSC

| Setting | Description |
| ------- | ----------- |
| Enable | Enable/Disable OSC receiving |
| OSC-Port | Defines the OSC-Port for receiving OSC messages from AmbiEncoders. (default: 50000) |
| Timeout [ms] | Timeout interval between the OSC-messages (default: 1000 ms). Sources will disappear if no updated position within this time frame is received. |
