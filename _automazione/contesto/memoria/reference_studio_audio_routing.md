---
name: reference-studio-audio-routing
description: 1 dic 2026: dispositivi audio del Mac di Lorenzo e percorso Max → BlackHole → REAPER; Dispositivo combinato = BlackHole 16ch + Yamaha TF
metadata:
  type: reference
---
Dispositivi (1 dic 2026, tutti a 48 kHz): Yamaha TF (mixer, uscita predefinita quando collegato), Audient iD44 (cuffia = uscite 5–6), BlackHole 2ch/16ch, **Dispositivo combinato** = BlackHole 16ch + Yamaha TF, Flux:: Aggregate Device (master BlackHole 16ch), Pro Tools Aggregate I/O.
Percorso per gli strumenti Max nello studio ICST: Max (Audio Status) → BlackHole 16ch a 48 kHz, mappature 1→1; REAPER → Dispositivo combinato (ingressi BlackHole 1–16, uscite Yamaha TF). Se REAPER è sulla sola Yamaha TF non sente Max.
Impostazioni di Max: `~/Library/Application Support/Cycling '74/Max 9/Settings/Core Audio@.txt`; REAPER: `reaper.ini` (`coreaudioindevnew`, `coreaudiooutdevnew`). Dispositivi aggregati: `plutil -p /Library/Preferences/Audio/com.apple.audio.SystemSettings.plist`.
Collegati: [[project-otto-nastri]], [[project-otto-archi-synth]].
