# Talk I3DA 2026: slide

Paper #16, sessione S11 *Creative Practice & Immersive Media*, venerdì 20 novembre 2026, 9:30, Warwick hall (chair J. Berger). File di presentazione da consegnare entro il 16 novembre.

## File

- `I3DA2026_Marra_ScoreDrivenSpatialAutomation.pptx`: 15 slide più una di backup (equazioni), 16:9, note del relatore in inglese con i tempi. Costruito sul **modello ufficiale I3DA 2026** (`template/`, scaricato da i3da2026.org il 1 nov): slide del titolo con logo I3DA 2026 e fascia degli sponsor, piè di pagina della conferenza, font Arial. Verificato in Keynote (apertura ed esportazione PDF).
- Attenzione: il modello in `~/Desktop/templates/` è quello del **2025** (logo I3DA 2025, sponsor di Bologna). Quello giusto è in `template/`.
- Keynote 12 rifiuta i .pptx con note del relatore se il notes master è quello generato da python-pptx: per questo lo script parte dal modello I3DA (fatto con PowerPoint).
- `make_slide_figures.py`: figure per lo schermo in `figure_slide/`, generate dagli stessi dati corretti del paper (`../i3da edit 1 Novembre - materiali/dati_corretti/`), più due schemi nuovi (R1 a t = 0 / 0.39 / 1, schema di R2 e R3).
- `build_deck.py`: costruisce il .pptx con python-pptx (Node non è installato su questa macchina).

Per rigenerare tutto (serve un venv con `python-pptx matplotlib pandas`):

```
python make_slide_figures.py
python build_deck.py
```

## Tempi (circa 12'30", slot da 15')

1 titolo 0:20 · 2 problema 0:55 · 3 formule 0:45 (riducibile a 0:20) · 4 paradigmi 0:45 · 5 livelli L1–L3 0:50 · 6 pipeline 0:50 · 7 tensione 1:00 · 8 R1 1:00 · 9 R2–R3 0:45 · 10 caso di studio 0:40 · 11 battute 1 e 19 1:10 · 12 tutte le posizioni (+ video) 0:45 · 13 calibrazione 1:15 · 14 limiti 0:50 · 15 conclusione 0:40 · 16 backup.
Le note dell'ultima slide contengono le tre domande probabili con la risposta.

## Da fare prima del 16 novembre

- Video di 20–30 s (oggetti che si muovono nel renderer + audio) nella slide 12, se pronto: per la sala serve un render **stereo**, non binaurale (la sala principale non ha impianto multicanale).
- URL del codice: nel paper è ancora un segnaposto; quando c'è, aggiungerlo (o un QR) alla slide 15.
- Logo del Conservatorio di Vicenza in alto a destra nella slide 1 (il posto del logo d'esempio di Bologna, tolto): non è obbligatorio, gli organizzatori lo chiedono.
- Nel modello il logo AES Italia della fascia è un SVG che Keynote non mostra: problema del modello, non del deck.
- Consegna: .pptx + PDF esportato da Keynote. Tenere anche una copia su chiavetta.
- Se la camera-ready cambia numeri, rigenerare con i due script (leggono gli stessi CSV del paper).

## Animazione delle posizioni (4 nov)
`make_position_video.py` disegna le posizioni del passaggio MTC (timeline calibrata, valori tagliati come in `mtc_sync.py`) in vista dall'alto e vista frontale x–z, perché l'Object View del renderer di Nuendo non mostra z. Segni vuoti = altezza calcolata dalle regole sotto il piano; segni pieni = posizione inviata ad Atmos. Le voci che coincidono hanno un'etichetta unica ("Vla = Vc").
- `figure_slide/positions_animation_silent.mp4` (104 s, 1920×1080, 25 fps, rampa 1000 ms dopo ogni attacco come il dispatcher, da `src/cre/glide.py`): per la slide 12;
- `figure_slide/positions_bar1.png` e `positions_bar3.png`: confronto quattro oggetti / raddoppio d'ottava;
- con il binaurale: `python make_position_video.py --audio render_binaurale.wav` → `positions_animation.mp4` (il wav deve partire da 00:00:00:00).

## Video unico posizioni + partitura (4 nov, due versioni da scegliere)
`make_score_video.py`: in alto l'animazione (da `make_position_video.draw`), in basso la partitura di Dorico (`figures/01 - Partitura completa…pdf`, 300 dpi) con cursore sulla timeline (battuta b = [4(b−1), 4b] s). Stanghette e fine di chiave/armatura rilevate dall'immagine (25 battute in 4 sistemi), pentagrammi riallineati a distanza uniforme, etichette degli strumenti nei colori dei segni.
- **A, scorrimento:** riga unica che scorre sotto un cursore fisso (38 % della larghezza).
- **B, pagina:** due sistemi affiancati (bb. 1–13, poi 14–25), cursore mobile, battuta corrente evidenziata.
- Anteprime 0–24 s: `figure_slide/score_video_A_preview_silent.mp4`, `score_video_B_preview_silent.mp4`. Video completo: `python make_score_video.py --version A|B [--audio bin.wav]` (~2 min 20 s di calcolo).
- **Scelta: B** (4 nov). Versione sobria (`draw(..., minimal=True)`): niente didascalie né frase sui raddoppi, solo "Bar N" in alto a destra, titoli "Top view" / "Front view". Video finale senza audio: `figure_slide/score_video_B_silent.mp4` (102 s, 1920×1080, 25 fps). Per rigenerarlo: `python make_score_video.py` (B è il default).
- 4 nov (3): in alto a sinistra "Tension t" e "Dynamics" (segno + v̄); nella vista dall'alto l'anello tratteggiato è il cerchio di R2 (raggio s = 1 + 0,3(½ − v̄)) trasformato dalla calibrazione (x → 0,778(x + 0,409)): un'ellisse di centro x = 0,32 su cui le posizioni calibrate cadono esattamente; si allarga nel piano, si stringe nel forte, con la stessa rampa delle posizioni. Versione per il talk a velocità doppia: `python make_score_video.py --speed 2` → `figure_slide/score_video_B_x2_silent.mp4` (51 s).
- 4 nov (4): due video. **Video 1** senza calibrazione con vista 3D: `python make_score_video.py --timeline raw --view3d [--speed 2]` → `score_video_B_raw_3d_silent.mp4` (102 s) / `_raw_3d_x2_` (51 s). La vista 3D mostra la geometria delle regole (z NON tagliata, voci sotto il piano più chiare): le quattro voci come vertici di un solido trasparente, piano dell'ascoltatore e anello di R2; camera fissa (elev 22°, azim −62°). **Video 2** con calibrazione e grafico "Scene centre x": `--timeline calibrated --calib-chart` → `score_video_B_cal_silent.mp4` / `_cal_x2_`. Restano anche `score_video_B_raw_silent.mp4` / `_raw_x2_` (video 1 senza 3D).
