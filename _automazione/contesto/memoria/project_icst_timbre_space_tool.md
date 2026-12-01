---
name: project-icst-timbre-space-tool
description: "26 nov 2026: COSTRUITO lo strumento timbro e spazio (Python + Lua + JSFX C3 in stile ICST, 2-8 suoni, base + scarto); provato con REAPER simulato, JSFX mai caricato in REAPER"
metadata:
  type: project
---

26 nov 2026, su "costruiamolo" di Lorenzo (modello C3, italiano, colori ICST originali). Istruzioni: `ADM RESEARCH/09_internship/ICST Zurich/reaper/timbro_spazio_LEGGIMI.md`; log `ICST_Zurich.md` §87; paper §4.3 e §4.5 aggiornati.

**File:** `pipeline/timbro_spazio.py` (analizza / applica), `reaper/timbro_spazio.lua`, `reaper/timbro_spazio_ripristina.lua`, `reaper/timbro_spazio_pannello.jsfx` (copia in REAPER/Effects/ICST_regole), prove: `pipeline/genera_eventi_prova.py`, `prova_qualita_eventi.py`, `reaper/prove/finto_reaper_timbro_spazio.py` (serve lupa in un venv a parte).

**Scelte tecniche:** attacchi = salita di livello 9 dB/30 ms (librosa sovrasegmentava); brillantezza "riferita" (ricetta armonica a 220 Hz) per togliere l'altezza; rumorosità = HNR; forma = quota pari; dati al pannello via gmem "ICST_timbro_spazio" (si perdono alla chiusura di REAPER); base salvata in file + ExtState stato/firma; encoder 0..1 = −1..+1; Z mai toccato.

**Stato:** analisi verificata su 8 tracce sintetiche; Lua verificato in REAPER simulato. 26 nov pomeriggio PRIMA PROVA IN REAPER: il pannello si apre e disegna (dopo la correzione di 1e-6). Con due suoni continui (S01/S02) non c'erano eventi e la regola era nulla → aggiunti eventi d'inizio e cambi di timbro (finestre 0,25 s, soglia 0,15), regola riscritta per coppia (obiettivo = base × (1 − r(2w − 1)), w = 1 − d/0,5), accordo = media (2w − 1)(1 − distanza). Sensibilità = solo gruppi mostrati (chiedere se deve entrare nella regola).

**26 nov sera:** su richiesta di Lorenzo tolta la striscia degli Stati; a sinistra mappa 3D del timbro sul modello Mosaïque (corpus di eventi + stati attuali + gruppi), assi nominati X/Y/Z (Z anche nessuno, slider11) invece di UMAP; la regola usa gli stessi tre assi; pannello 1180 × 700 con riquadro Sorgente selezionata.

**26 nov 16:18, video della prova in REAPER: FUNZIONA** (mappa 3D, corpus, scarto). Su suggerimento di Claude, approvato da Lorenzo: Sensibilità = soglia della regola (w = 0,5 + ((1 − d) − soglia)/0,3; gruppi = coppie avvicinate) e Tenuta minima degli stati (slider12, default 500 ms). Materiale reale: stati ogni 0,3 s, distanze di timbro ~0,26 → Sensibilità consigliata ~0,75.

**How to apply:** prossimo passo = Lorenzo rilancia lo script sulle stesse tracce e verifica che Applica sposti le sorgenti; poi materiale vero e taratura. Collegato a [[project-icst-timbre-gui-models]], [[project-icst-timbre-difference-proposals]], [[reference-icst-ambiplugins-v4]].

**1 dic 2026, v1.1: ALTEZZA come quinta qualità** (richiesta di Lorenzo: "lavorare sul centroide" + pitch come descrittore per le 8 voci dei synth Max). Il centroide c'era già (= brillantezza Bark; riferita/assoluta). La f0 (autocorrelazione) ora è q_altezza, in ottave 50–1500 Hz (semitono 0,017), vuota per i rumori; asse X/Y/Z nel pannello (indice 4; Z "nessuno" passa a 5 → progetti salvati con Z = nessuno mostrano altezza). Cambio di nota ≥ 1 semitono (`--soglia-altezza`) apre uno stato anche senza attacco (la v1 non lo vedeva). gmem: st_q spostato a 300000, 5 qualità per stato/evento; VERSIONE Lua "2026-12-01-altezza". Provato: f0 esatte da C2 a B5, REAPER simulato ok (X altezza/Y brill, accordo +0,13 → +0,39); pannello copiato in REAPER/Effects/ICST_regole; NON ancora aperto nel REAPER vero. strumento_v1_2026-11-30/ intatto; riga nel blocco 10 del protocollo IT+EN; ICST_Zurich §95; paper §4.3 + registro. Limite: una nota per traccia (accordi → nota sola).

**1 dic 2026 sera, v1.2 (VERSIONE Lua "2026-12-01-v1.2"), lavoro interrotto dalla chiusura di VS Code alle ~18 e ripreso.** Lorenzo: descrittori più vicini alla forma musicale, max 4. Proposta di Claude accolta: brillantezza, rumorosità, attacco (baricentro temporale), densità di eventi; più altezza e dinamica (loudness pesata K) come controlli. Forma fine tolta dalle qualità; categorie a tre livelli come opzione (slider "Categorie"). Pannello: spazio in 3D come il timbro, gruppi tolti, barra grigia in alto da togliere, controlli Altezza e Dinamica tenuti; 13 controlli. Copia di sicurezza in `strumento_v1.1_2026-12-01/` (con SHA256). Verificato: analisi su tracce di prova + prova apposta per densità/dinamica; REAPER simulato, 6 scenari, uscita 0 (accordo +0,05 → +0,22 con regola +0,8). JSFX: controlli statici ok, copiato in REAPER/Effects/ICST_regole, NON ancora aperto nel REAPER vero. DA FARE: timbro_spazio_LEGGIMI.md, ICST_Zurich §, paper/tesi.
