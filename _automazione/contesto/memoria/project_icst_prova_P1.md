---
name: project-icst-prova-p1
description: "2 dic 2026: prova P1 v1.1 PRONTA (attacchi sincroni, C0/A/X su 8 altoparlanti, divisione M/S/V/3a/3b/4, criteri C1/C1b/C2/C3); la v1.0 aveva le coppie al tetto"
metadata:
  type: project
---

2 dic 2026, richiesta di Lorenzo: stimoli generati da Claude, stanza con 8 altoparlanti in cerchio, due descrittori, documento Word con obiettivo, metodo e istruzioni di valutazione, passi esatti in REAPER per l'encoder ICST. Sostituisce il disegno dinamico regola±/caso di [[project-icst-aggregazione-separazione]]. Log: `09_internship/ICST_Zurich.md` §105.

**Disegno:** stessi 4 stem per qualità e ruolo in tre disposizioni scritte a mano: C0 stesso punto, A accordo (simili su altoparlanti vicini), X contraddizione (stesse direzioni, simili a 180°; X = permutazione di A). Altezze fisse su settima diminuita, coppie di timbro a incastro (tritono). 2 qualità × 3 disposizioni × 2 rotazioni × 2 ruoli × 2 blocchi = 48 prove + 4 di pratica, 30 minuti. Criteri preregistrati: C1 G(A) − G(X) ≥ 0,25 e p < 0,05; C2 rapporto giusto ≥ 12/16 (A e X, caso 1/2); C3 kappa pesata fra blocchi ≥ 0,40.

**File:** `ICST Zurich/studio_dati/prova_P1_2026-12-02/` con `Prova_P1_brillantezza_rumorosita.docx` (14 pp.), `analisi/analizza_risposte.py`, `documento/crea_documento.py` (python-docx dal `.venv` alla radice; node non c'è). Generatore `pipeline/genera_prova_P1.py`; posizioni `reaper/prova_P1_posizioni.lua` (chiede preset 1 Octagon / 2 Centered), provato con `reaper/prove/finto_reaper_prova_P1.py`.

**Fatti verificati:** preset ICST "Regular 2D - Octagon (8)" ha l'altoparlante 1 a −22,5° e poi senso orario (d0 = altoparlante 2); "Centered Octagon" l'1 a 0°. L'indice di accordo dello strumento dà A +0,63, X −0,15, C0 −0,27: mette C0 sotto X (questione per D2).

**Why:** con regola e caso un esito negativo non distingue il rapporto dalla taratura; le disposizioni fisse agli estremi isolano il rapporto.

**How to apply:** alla ripresa chiedere se l'ascolto pilota è stato fatto; poi far lanciare l'analisi sulla scheda compilata, riportare i risultati nel paper §4.5 (segnaposto [Risultati.]), nel registro, nel protocollo blocco 10 e nella tesi ([[feedback-update-icst-paper]], [[feedback-ricerche-nella-tesi]]). Non aprire la chiave prima del report. Per il Word: verifica visiva con Microsoft Word via AppleScript nel container `~/Library/Containers/com.microsoft.Word/Data/` (LibreOffice non installato).

**2 dic, pratica in sala con la v1.0 e versione 1.1** (ICST_Zurich §105–106). Tre prove di pratica: rapporto giusto 3 su 3, coppie sempre a 2, separazione 5/4/5 indipendente dallo spazio, scuri più uniti dei brillanti; Lorenzo: "essendo musicista percepisco sempre le note e le voci separate"; in contraddizione i gruppi "si muovono tra le casse". Diagnosi: con ritmi indipendenti si parte da "molti", la scala delle coppie satura. Lorenzo ha scelto gli attacchi sincroni; altezze diverse mantenute (non forme d'onda diverse: dentro una coppia il timbro deve restare uguale; segnali identici farebbero immagini fantasma). v1.1 in `studio_dati/prova_P1b_sincroni_2026-12-02/` (Word 13 pp., analisi nuova); posizioni/ordine/chiave identici alla v1.0, in REAPER si sostituiscono solo i quattro file. C3 = accordo esatto ≥ 8/12 fra i blocchi (la kappa crolla con una risposta dominante). Lorenzo ha imparato le prove di pratica ascoltandole: è un ascoltatore esperto che sente le note analiticamente.

**2 dic, pratica v1.1** (ICST_Zurich §106): PROVA 1 (A, coppie a 180°) = B · M · 2 · ? → la sincronia fonde tutto, il contrario della v1.0. Proposta di Claude, da decidere dopo PROVE 2–4: se PROVA 3 (C0) è più chiusa della 1, prove T così come sono (C1b, "aprire un suono"); se uguale, niente prove T e sonda breve con asincronie per voce 0/~30/~80 ms. Timbri complessi dopo (§101), con il rapporto di tempo scelto apposta. Nelle note ora anche "dove sta la massa e quanto è larga". La scheda accetta CSV con , o ; (Excel/Numbers italiani).
**Decisione 2 dic:** Lorenzo fa oggi la v1.1 sincrona con le prove T; la sonda con asincronie (quasi sincroni = condizione per C1) dopo i risultati.
**Pratica v1.1 completa (2 dic sera):** brillantezza M in A e C0 (separazione 3 contro 2), rumorosità S in A e X; rapporto giusto 2/4 ("senza" in A). Test non al pavimento; Lorenzo compila in un foglio di calcolo non ancora salvato come CSV: a fine test esportarlo nella cartella v1.1.
