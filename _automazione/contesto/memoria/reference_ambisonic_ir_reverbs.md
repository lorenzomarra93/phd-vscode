---
name: reference-ambisonic-ir-reverbs
description: "26 nov 2026: riverberi a convoluzione per Ambisonics (Blue Ripple shaped convolution, mcfx_convolver, SPARTA MatrixConv/HO-SIRR, 360reverb) e raccolte di IR HOA (BBC Maida Vale, Motus, HARP, OpenAIR)"
metadata:
  type: reference
---

Ricerca del 26 nov 2026 (domanda di Lorenzo, dopo aver verificato che gli ICST AmbiPlugins non hanno riverbero, [[reference-icst-ambiplugins-v4]]).

**Punto chiave:** la convoluzione di una mandata mono con una IR Ambisonics misurata dà riflessioni dalle direzioni della misura, non dalla posizione nell'encoder. Con sorgenti mosse dalla regola ([[project-icst-timbre-space-tool]]) serve un riverbero la cui direzione segua l'ingresso.

**Plugin:** Blue Ripple O3A/O7A Reverb – Shaped Convolution (a pagamento; direzionalità dell'uscita dipende da quella dell'ingresso; O7A = 7° ordine come l'AmbiEncoder_64) → CONSIGLIATO da Claude; Blue Ripple O3A/O7A Convolution (WAV fino a 16 canali, accetta anche IR di 1°/2° ordine); mcfx_convolver (Kronlachner) e SPARTA MatrixConv (gratis, convolutori a matrice); SPARTA HO-SIRR (porta IR di 1° ordine a ordine superiore); Audio Ease 360reverb (1°-3° ordine, AmbiX); Noise Makers Ambi Verb HD (fino al 3°, fonte senza data).

**IR gratis:** BBC Maida Vale (York, Zenodo 10.5281/zenodo.7267561, 3° ordine misurate, studi); Motus (Aalto, Zenodo 4923187, alto ordine, una stanza); HARP / HiFi-HARP (Hannover, 7° ordine simulate); OpenAIR (spazi veri, per lo più primo ordine, da portare su con HO-SIRR; ordine non verificato).

**Da verificare:** convenzione dei canali e normalizzazione dell'encoder ICST (AmbiX ACN/SN3D o N3D) contro quella delle IR e del plugin. Non deciso se il riverbero entra nella regola (terzo rapporto: vicinanza all'ascoltatore).

**IRCAM (26 nov 2026):** approccio diverso: modello di sala per sorgente con fattori percettivi (presenza della sala, riverberanza iniziale/finale, avvolgimento, vivacità della coda), le prime riflessioni seguono la posizione della sorgente. Spat5 (Max, IRCAM Forum; anche `spat5.conv~` per IR B-format); `spat5.hybrid~` (convoluzione + FDN, Carpentier DAFx 2014) dichiarato sperimentale e sconsigliato dagli sviluppatori sul forum; Spat Revolution (Flux/Harman, v25.12, fino a 3 sale in parallelo, accanto a REAPER via OSC); IRCAM Verb v3 (Flux, canali e Ambisonics da verificare). Idea: terzo rapporto = presenza della sorgente contro presenza della sala guidata dal timbro (NON deciso). Licenze ICST di Spat da chiedere a Kocher/Färber.
