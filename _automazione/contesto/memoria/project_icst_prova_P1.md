---
name: project-icst-prova-p1
description: "2 dic 2026: prova P1 PRONTA (brillantezza e rumorosità, disposizioni fisse C0/A/X su 8 altoparlanti, 48 prove, criteri preregistrati, Word + script REAPER); da ascoltare"
metadata:
  type: project
---

2 dic 2026, richiesta di Lorenzo: stimoli generati da Claude, stanza con 8 altoparlanti in cerchio, due descrittori, documento Word con obiettivo, metodo e istruzioni di valutazione, passi esatti in REAPER per l'encoder ICST. Sostituisce il disegno dinamico regola±/caso di [[project-icst-aggregazione-separazione]]. Log: `09_internship/ICST_Zurich.md` §105.

**Disegno:** stessi 4 stem per qualità e ruolo in tre disposizioni scritte a mano: C0 stesso punto, A accordo (simili su altoparlanti vicini), X contraddizione (stesse direzioni, simili a 180°; X = permutazione di A). Altezze fisse su settima diminuita, coppie di timbro a incastro (tritono). 2 qualità × 3 disposizioni × 2 rotazioni × 2 ruoli × 2 blocchi = 48 prove + 4 di pratica, 30 minuti. Criteri preregistrati: C1 G(A) − G(X) ≥ 0,25 e p < 0,05; C2 rapporto giusto ≥ 12/16 (A e X, caso 1/2); C3 kappa pesata fra blocchi ≥ 0,40.

**File:** `ICST Zurich/studio_dati/prova_P1_2026-12-02/` con `Prova_P1_brillantezza_rumorosita.docx` (14 pp.), `analisi/analizza_risposte.py`, `documento/crea_documento.py` (python-docx dal `.venv` alla radice; node non c'è). Generatore `pipeline/genera_prova_P1.py`; posizioni `reaper/prova_P1_posizioni.lua` (chiede preset 1 Octagon / 2 Centered), provato con `reaper/prove/finto_reaper_prova_P1.py`.

**Fatti verificati:** preset ICST "Regular 2D - Octagon (8)" ha l'altoparlante 1 a −22,5° e poi senso orario (d0 = altoparlante 2); "Centered Octagon" l'1 a 0°. L'indice di accordo dello strumento dà A +0,63, X −0,15, C0 −0,27: mette C0 sotto X (questione per D2).

**Why:** con regola e caso un esito negativo non distingue il rapporto dalla taratura; le disposizioni fisse agli estremi isolano il rapporto.

**How to apply:** alla ripresa chiedere se l'ascolto pilota è stato fatto; poi far lanciare l'analisi sulla scheda compilata, riportare i risultati nel paper §4.5 (segnaposto [Risultati.]), nel registro, nel protocollo blocco 10 e nella tesi ([[feedback-update-icst-paper]], [[feedback-ricerche-nella-tesi]]). Non aprire la chiave prima del report. Per il Word: verifica visiva con Microsoft Word via AppleScript nel container `~/Library/Containers/com.microsoft.Word/Data/` (LibreOffice non installato).
