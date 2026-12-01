---
name: project_microtonal_harmonizer
description: Armonizzatore microtonale in Max per flauto dal vivo (stereo, .scl, 8 voci) in "Max/armonizzatore_microtonale/"; logica e DSP verificati fuori da Max, da provare col flauto
metadata:
  type: project
---

13 ott 2026, richiesta di Lorenzo: armonizzatore microtonale in Max, ingresso e uscita stereo, scala da file .scl o testo incollato, 8 toggle per gli intervalli dell'accordo, per flauto dal vivo.

Costruito in `Max/armonizzatore_microtonale/`:
- `armonizzatore.maxpat` (Presentation Mode), generato da `make_patches.py`.
- `harmo_voice.maxpat`: voce caricata 8 volte in `poly~`. Pitch shift stereo a linea di ritardo con due letture e finestre di Hann complementari; f = (1 − r)·1000/W; W 50 ms, regolabile da 10 a 200.
- `harmonizer.js` in `[v8]`:
  - parser .scl con ripiego se il testo arriva senza a capo;
  - EDO 12/24/31;
  - modo 0 "intervallo fisso" (rapporto R(step));
  - modo 1 "segue la scala": fzero~ → grado più vicino sulla tonica in Hz, isteresi di 3 analisi, soglia d'ampiezza; rapporto R(d + step)/R(d).

Verifiche fatte: JS in JavaScriptCore (`osascript -l JavaScript`), con le terze giuste corrette in Just major; DSP simulato in numpy (440 → 550/330/660 Hz, livello invariato). Non ancora provato in Max con il flauto.

Limiti noti: latenza circa W; qualità "doppler" del pitch shifter a ritardo (alternativa: gizmo~ in pfft~); fzero~ può saltare d'ottava.

**How to apply:** se Lorenzo segnala problemi, chiedere screenshot e messaggi della Max Console; la patch si rigenera da make_patches.py. Stesso metodo dei test overlay ([[project_eaganmatrix_overlay]]).
