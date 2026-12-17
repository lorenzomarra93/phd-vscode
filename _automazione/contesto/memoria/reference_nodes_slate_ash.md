---
name: reference_nodes_slate_ash
description: "17 dic 2026: plugin Nodes (Slate + Ash, v1.0.1) passato dal prof di Lorenzo, permesso di modificarlo; solo binari, preset XML modificabili"
metadata:
  node_type: memory
  type: reference
  originSessionId: fe762e0e-bb6c-476f-93cb-a71c4fec480c
  modified: 2026-12-17T17:56:11.867Z
---

17 dic 2026: un prof di Lorenzo gli ha passato **Nodes**, synth uscito con Slate + Ash (v1.0.1, © 2026 SLATE + ASH LIMITED), dicendo che può modificarlo liberamente. Installato il 17 dic alle 18:23.

- Binari: `/Library/Audio/Plug-Ins/VST3/Nodes.vst3`, `Components/Nodes.component`, AAX in `/Library/Application Support/Avid/Audio/Plug-Ins/`. **Niente codice sorgente** sulla macchina (cercato il 17 dic).
- Contenuti di fabbrica: `/Library/Application Support/Slate + Ash/Nodes/` (Presets in 11 categorie, Samples/Factory con 8 wav, THIRD-PARTY-NOTICES: "grants no rights in Nodes itself", licenza EULA).
- Cartelle utente: `~/Library/Application Support/Slate + Ash/Nodes/Presets/User` (vuota) e `Samples/User` (c'è già "floating ritmo 2-DS FM.wav").
- Formato `.sapreset`: XML di JUCE (`PresetData` → `AudioParameterTree` con ~1800 PARAM, `HiddenAudioParamTree` con sequenze a 48 passi, mod per voce). Parametri spaziali: field, fieldShape/Size/Rotation, gravity, doppler, boundary, flutter, voicePan… → si possono generare/modificare preset da script.

**Uso:** solo per i test all'ICST (detto da Lorenzo il 17 dic), niente distribuzione.

**Come usarlo:** senza sorgente si interviene sui preset (anche generati in Python) e sui campioni; per cambiare il DSP serve il sorgente dal prof. Collegamenti possibili: [[project_icst_timbro_spazio3]], [[project_ambisonic_instruments_ideas]].
