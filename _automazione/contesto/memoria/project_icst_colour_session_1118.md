---
name: project-icst-colour-session-1118
description: "18 nov 2026: lavoro sul solo colore spettrale (come funziona il colore in comune, limiti, letteratura) e sessione in sala test 18-21 con 15 suoni continui e scheda d'ascolto"
metadata:
  type: project
---

18 nov 2026: Lorenzo chiede di lasciare da parte il paper ICST (la proposta = idee iniziali) e procedere per passi; oggi solo il **colore spettrale**, confronto fra due spettri continui.

**Spiegato passo per passo** il colore in comune di `somiglianza.py`:
1. STFT 4096 / hop 40 ms;
2. 24 bande Bark (Traunmüller; esclusi sotto 40 Hz e sopra 21 kHz);
3. soglia −60 dB relativa al fotogramma;
4. compressione ^0,23;
5. normalizzazione;
6. somma dei minimi, poi media mobile di 1 s.

**Scoperte:**
- la misura è una *sovrapposizione in frequenza* che dipende dall'altezza (triangolo all'ottava 0,16; dente di sega 0,68);
- la soglia e l'esponente cambiano molto i valori;
- la sovrapposizione non conosce la vicinanza fra bande: proposto come seconda curva lo **spostamento medio** (Wasserstein/EMD in bande), non ancora nello script.

**Letteratura** (solo estratti):
- mascheramento: Hafezi & Reiss 2015, Ronan, PEAQ; il livello relativo conta e la nostra normalizzazione lo toglie;
- fusione: Sandell, Tardieu & McAdams, Lembke & McAdams, Antoine 2021, Maccarini 2025; i fattori sono sincronia, armonicità e sovrapposizione, e il centroide basso aiuta;
- somiglianza: modulazioni spettrotemporali (Patil 2012, Thoret 2018/2021), MFCC+KL; l'invarianza all'altezza è solo approssimata (Marozeau 2003).

**Parcheggio:** l'idea di Lorenzo "24 bande = 24 oggetti, separati per banda secondo la sovrapposizione" esiste già nel mixaggio automatico (Pestana DAFx 2014; Tom, Reiss & Depalle AES 2019). La nostra differenza sarebbe la contraddizione compositiva. Rischio: rompere l'identità del suono.

**Sessione in sala (18–21):** 15 suoni in `ICST Zurich/suoni_prova/colore_2026-11-18/` (generatore `pipeline/genera_suoni_colore.py`), scheda `SCHEDA_ascolto_colore.md`, misure `misure_coppie.json`, `curve_S1_S2.png`. Due giudizi: quanti (1 / 1+ / 2) e colore 1–5. Posizioni 0°, 30° e 90°.

**How to apply:** alla ripresa chiedere la scheda compilata e confrontarla con sovrapposizione e spostamento; decidere quale misura (o quale combinazione) guida la regola 1. Log in ICST_Zurich.md §57–58. Collegato a [[project-icst-similarity-module-analysis]], [[project-icst-tool-pipeline-rule1]], [[project-lezione-space-timbre]].

**17:50, plugin minimale (A+B) DECISO e fatto:** `reaper/spettro_pannello.jsfx` (Regola ±90° con il segno = accordo/contraddizione, Misura sovrapposizione/spostamento, Correzione) + `reaper/spettro_regola.lua` (un tasto: esporta, analizza con `pipeline/differenza_spettro.py`, apre A/B simmetrici attorno al fronte, sorgenti 1 e 2) + `spettro_LEGGIMI.md`. Provato solo con Reaper simulato (lupa in scratchpad); JSFX installato in Effects/ICST_regole ma mai caricato. Il plugin in tempo reale (proposta C, JSFX con FFT e side-chain) resta l'obiettivo dopo la scelta della misura.

**Figura didattica (24 nov):** `ICST Zurich/figure/shared_colour_scheme/shared_colour.{pdf,png}`, stile LaTeX, cinque pannelli con dati veri della coppia dente di sega / filtro che scende: suoni → STFT → profili su 24 bande critiche → sovrapposizione (c = 0,55 a 30 s) → curva nel tempo. Pannelli da `make_panels.py` (usa `colore()` di somiglianza.py), impaginazione in `shared_colour.tex`. ICST_Zurich.md §76.
