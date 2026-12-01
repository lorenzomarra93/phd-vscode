---
name: project-otto-archi-synth
description: "30 nov 2026: synth Max 'Otto archi' (8 oscillatori, morph forma d'onda, Slop verso scala .scl, 8 uscite) per il primo schizzo ICST; verificato col prototipo Python, mai aperto in Max"
metadata:
  type: project
---

30 nov 2026, richiesta di Lorenzo per comporre oggi il primo schizzo ICST e ascoltare il confronto domani. Cartella `PHD - VScode/Max/otto_archi/` (LEGGIMI.md); log `ICST_Zurich.md` §90.

Risposte di Lorenzo: 8 file + stereo; morph soprattutto della forma d'onda (sinusoide, triangolo, quadra come synth classici o Serge), suono organico "quasi una sezione d'archi"; scala da .scl ma che apra molto le voci in frequenza (letto come controllo Ambito in ottave); solo cursori a schermo. Esempio: estratto di Alva Noto sul Desktop (grappolo su Fa ~350 Hz, stonatura 60 → 150 cent, crescendo).

Fatto: `gen~` incorporato (otto_archi.genexpr), js ES5 (scala, gradi, registro parametri, registrazione con dsp start + 300 ms), make_patch.py, prototipo.py (numba, copia riga per riga). Controlli: Morph, Spread, Brillantezza, Arco, Fondamentale, Slop, Ambito, Vibrato, Vita, Suona/Attacco/Rilascio, Volume, Larghezza, Carica .scl, Nuovo caso, Registra. Uscite in `registrazioni/`: _voci.wav (8 ch), _mix.wav, _parametri.csv.

**Why:** materiale con parametri noti per lo studio; deviazione dalla sintesi modulare annotata nel blocco 10 del protocollo ([[project-icst-plan-dec-jan]]).

**How to apply:** alla ripresa chiedere se il gen~ compila in Max (errori nella finestra del gen~ e nella Max Console) e se la registrazione esce a 48 kHz; correggere nel .genexpr e rigenerare con make_patch.py. Ricordare che con Spread 0 lo strumento [[project-icst-timbre-space-tool]] vede le 8 voci uguali. Collegato a [[project-microtonal-harmonizer]] (parser .scl ripreso).

**30 nov, BlackHole:** interruttore *Uscite separate* (voci su dac~ 1–8, mix 9–10). BlackHole 16ch installato ma a 44,1 kHz; in reaper.ini ingresso e uscita erano entrambi su BlackHole (rimettere l'uscita sull'Audient iD44). Procedura nel LEGGIMI, ICST_Zurich §90.1.

**30 nov, cuffie:** ICST = ACN/SN3D, 7° ordine; sulla traccia ICST-Decoder del progetto c'è un AmbiEncoder_64 AU (non un decoder, da chiarire). Consigliato IEM BinauralDecoder (ordine 7, SN3D) su quella traccia, uscita REAPER su Audient o jack del Mac, mai su BlackHole. §90.2.

**30 nov, aggregato:** REAPER mostra un solo dispositivo → aggregato 'Audient + BlackHole' (Audient primo e clock, deriva su BlackHole, 48 kHz); voci = ingressi 23–30 in REAPER. §90.3.

**30 nov, livello basso:** BlackHole 16ch aveva volume master −40 dB (in e out): riportato a 0 dB via CoreAudio; aggregato di Lorenzo = 'Dispositivo combinato', tutto a 44,1 kHz. §91.1.
