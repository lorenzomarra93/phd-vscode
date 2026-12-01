---
name: reference-ultrasonic-recording
description: "21 ott 2026 — SO.104 Sonorous Objects (capsula Primo EM258, fino a ~70 kHz, XLR) e requisiti della scheda audio per registrare ultrasuoni"
metadata:
  node_type: memory
  type: reference
  originSessionId: d3ee9598-9acd-4ebc-9b72-015f9de2c9ac
  modified: 2026-10-21T14:11:38.742Z
---

Lorenzo ha chiesto quale scheda audio serve per il Sonorous Objects SO.104 (omni ultrasonico, capsula Primo EM258, risposta oltre 20 kHz fino a ~70 kHz, curva individuale per esemplare, XLR bilanciato senza trasformatore, phantom).

Requisiti emersi:
- 192 kHz obbligatori (Nyquist 96 kHz); a 96 kHz si taglia a 48 kHz e si perde metà della banda della capsula.
- Conta la banda analogica reale a 192 kHz (filtri anti-aliasing, preamp), non il numero in copertina: molte schede a 192 kHz chiudono a 40–50 kHz. Cercare nel datasheet la risposta in frequenza "@192 kHz".
- Phantom 48 V, preamp a basso rumore (l'energia ultrasonica è debole).
- Verifica: registrare chiavi o carta stropicciata e guardare lo spettrogramma sopra 24 kHz; ascolto per rallentamento (time-expansion).

Possibile uso: Greenwich, dallo spazio al suono [[project-greenwich-research-question]]; idrofoni/ultrasuoni come impronta dei luoghi.

Scheda di Lorenzo: Audient iD44 MkII. Massimo 96 kHz (Nyquist 48 kHz), quindi taglia la banda del SO.104 a 48 kHz anche se i preamp arrivano a 65 kHz (±0,5 dB). Va bene per la fascia 20–48 kHz; per tutta la banda serve un registratore o una scheda a 192 kHz (da decidere).

## Dettaglio spostato dall'indice MEMORY.md (11 nov 2026)
SO.104 (EM258, ~70 kHz): serve 192 kHz con banda reale oltre 48 kHz; l'iD44 MkII di Lorenzo arriva a 96 kHz, quindi taglia a 48 kHz
