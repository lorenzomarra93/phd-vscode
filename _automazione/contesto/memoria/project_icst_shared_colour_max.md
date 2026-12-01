---
name: project-icst-shared-colour-max
description: "26 nov 2026: colore in comune in tempo reale in Max (4 ingressi, fluid.melbands~ + js, uscita OSC /colore/12…); calcolo verificato, patch mai aperta in Max"
metadata:
  type: project
---

26 nov 2026, richiesta di Lorenzo: lo shared colour in tempo reale, in Max, 4 ingressi, uscita OSC. Cartella `ADM RESEARCH/09_internship/ICST Zurich/max_colore_comune/` (patch `colore_comune_4.maxpat`, `colore_comune.js`, `genera_patch.py`, `ricevi_osc.py`, `LEGGIMI.md`); log `ICST_Zurich.md` §88.

Catena: adc~ 1-4 (o sfplay~) → `fluid.melbands~ 24 @minfreq 40 @maxfreq 16000 @fftsettings 4096 1024 4096` → `[js]` (stessa misura di somiglianza.py: energia, soglia −60 dB, ^0,23, somma dei minimi; più lo spostamento; lisciatura esponenziale 1 s) → `udpsend 127.0.0.1 9001`: `/colore/12…34`, `/spostamento/12…34`. Differenza: bande mel invece di Bark.

Verificato: il js eseguito con JavaScriptCore (osascript -l JavaScript) coincide con Python alla quarta cifra. Non verificato: apertura in Max, uscita OSC reale.

**How to apply:** alla ripresa chiedere se la patch si apre e se l'OSC arriva (ricevi_osc.py); possibile uso: guidare dal vivo i parametri del pannello timbro e spazio o dell'encoder via OSC Learn di REAPER. Collegato a [[project-icst-colour-session-1118]], [[project-icst-timbre-space-tool]], [[project-flucoma-projects]].
