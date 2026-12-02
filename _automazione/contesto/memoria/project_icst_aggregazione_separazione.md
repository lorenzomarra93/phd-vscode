---
name: project-icst-aggregazione-separazione
description: "2 dic 2026: prova aggregazione/separazione, disegno dinamico regola±/caso SUPERATO lo stesso giorno dalla prova P1; storia delle decisioni e fonti"
metadata:
  type: project
---

2 dic 2026, domanda di Lorenzo: provare aggregazione contro separazione su ogni descrittore o sulle combinazioni? Log in `09_internship/ICST_Zurich.md` §97.

**Proposta di Claude:** fase 1 una qualità alla volta (brillantezza, rumorosità, attacco, densità), materiale modulare che cambia su un solo comando, 4 suoni in due coppie (bassi/alti), condizioni Regola +0,8 / −0,8 / caso → 12 versioni da ~30 s, ascolto alla cieca (uno o molti; con/contro/senza). Fase 2: le quattro insieme; coppie mirate (brillantezza + attacco) solo se la combinazione non si spiega con le singole.

**Why:** nella distanza combinata una qualità può dominare e non si attribuisce l'effetto; 45 versioni per tutte le combinazioni sono troppe. Lo strumento v1.2 ha sempre tre assi: l'isolamento lo dà il materiale.

**How to apply:** alla ripresa chiedere se la prova è stata fatta e con quale esito; registrare le versioni in studio_dati/registro_decisioni.csv e nel blocco 10 del protocollo ([[project-icst-plan-dec-jan]], [[project-icst-timbre-space-tool]]). Aggiornare il paper §4 quando ci sono risultati ([[feedback-update-icst-paper]]).

**2 dic pomeriggio, PREPARATA** (ICST_Zurich §100): cartella `studio_dati/prova_aggregazione_2026-12-02/` con LEGGIMI_prova, chiave segreta e ordine d'ascolto (16 versioni: regola±, caso±), scheda d'ascolto. Versione caso scritta: `pipeline/caso.py` + `reaper/timbro_spazio_caso.lua` (verificata in simulazione). Materiale di riserva sintetico in `suoni_prova/prova_aggregazione/`. Simulazione: alto/basso nelle categorie estreme; dente di sega aperto = brillantezza media; tenuta → ritardo ≤ 2 s. Righe nel blocco 10 del protocollo IT+EN e nel registro del paper. Prossimo: render in REAPER e ascolto alla cieca.

**2 dic, domanda suoni complessi (ICST_Zurich §101, proposta NON decisa):** non al posto dei sintetici ma dopo: passo 1 breve (rumorosità + brillantezza, 8 versioni) per tarare; passo 2 su 4 strati (violoncello asciutto/trattato, altro strumento asciutto/trattato) = identità della sorgente contro somiglianza di timbro. La chiave segreta è stata aperta: rigenerarla prima dei render.

**2 dic, uno per uno o a coppie (§102):** prima singole; coppie solo in conflitto (uguali in A, opposte in B), due mirate brillantezza×attacco e brillantezza×rumorosità; verificano il peso uguale delle qualità nella distanza (per la regola basta una qualità opposta per separare).

**2 dic, si parte dalla brillantezza (§103).** Obiettivo per il paper: controllo della misura (D2), controllo della manipolazione regola vs caso (D1), taratura per gli schizzi; va in §4.5, non è il risultato. Web: nessuno incrocia somiglianza di timbro e separazione in altoparlanti; fonti nuove Fischer 2021, Sandell 1995, Hartmann e Johnson 1991, Bregman e Woszczyk 2004 (da verificare, note nel cap. 5 della tesi). Scheda con scala 1–7. Attenzione: una modifica con replace annidato aveva duplicato Tesi_Lorenzo_Marra.md; riparata subito confrontando con HEAD.

**2 dic, fonti lette (§104):** Fischer 2021, Sandell 1995, Lembke e McAdams 2015, Hartmann e Johnson 1991 entrate nel paper §2.2. Attese: coppia scura più raggruppabile della brillante; centroide globale debole rispetto a piattezza/rumorosità; attacco da solo separa poco. In Zotero ci sono duplicati senza PDF (JC8BSTFD, 6BKCI8X9) delle voci con PDF di Lorenzo (LZS5QP6N, PPQSKDPN): eliminarli solo con conferma. LaTeX references.bib non aggiornato.

**2 dic sera, SUPERATA dalla prova P1** ([[project-icst-prova-p1]], ICST_Zurich §105): disposizioni fisse C0/A/X al posto di regola± e caso. Duplicati Zotero eliminati su richiesta di Lorenzo.
