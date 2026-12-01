---
name: project-icst-timbre-difference-proposals
description: "26 nov 2026: un valore di differenza è poco; tre proposte, poi disegno combinato per eventi con altezza variabile (4 qualità con segno + simultaneità + gruppo); NON deciso, attende il via"
metadata:
  type: project
---

26 nov 2026: Lorenzo, lavorando sul descrittore dello spettro, ritiene che un solo valore (colore in comune 0–1) sia poco; con 4 suoni ognuno si rapporta agli altri 3; solo timbro, efficace nella percezione. Documento: `ADM RESEARCH/09_internship/ICST Zurich/proposte_differenze_timbro_2026-11-26.md`; log `ICST_Zurich.md` §85; paper aggiornato (§2.3 Caclin + Kazazis, §4.3 "Più di un valore", registro, 8 riferimenti).

**Prove dai suoni del 18 nov:** C5 sinusoide/rumore stretto → sovrapposizione 0,87 (cieca alla rumorosità); quinta 0,67 = ottava 0,68 (cieca all'armonicità comune).

**Tre proposte (NON decise):**
1. quattro qualità con il segno (sharpness, armonicità, irregolarità dispari/pari, ruvidità o attacco), in passi percepiti (Kazazis 2022); allarga il menu Misura del pannello;
2. costellazione: distanze globali (MFCC/STM, CLAP controllo) → MDS → intervalli timbrici come vettori (Ehresman & Wessel 1978), isolamento, forma del raggruppamento; Procrustes verso l'impianto;
3. suoni simultanei: mascheramento orientato, formanti principali (Lembke & McAdams 2015), armonicità comune.
Raccomandazione di Claude: 1 come base, poi 2 (suoni alternati) o 3 (simultanei).

**Risposte di Lorenzo (26 nov sera):** a volte insieme a volte alternati; eventi con attacco; altezza che cambia; valore/curve non sa; scheda 18 nov NON compilata (superata: era per suoni continui ad altezza fissa).

**Disegno combinato proposto (§6 del documento):** evento come unità; 4 qualità indipendenti dall'altezza (log attacco, centroide dell'inviluppo lisciato, armonicità, dispari/pari; f0 e sharpness assoluta solo controllo); 6 coppie × differenze con segno; mascheramento orientato + armonicità comune solo su eventi sovrapposti (profili NON normalizzati); gruppo (isolamento, forma 3+1/2+2…) dalle stesse qualità; valori tenuti fino all'evento successivo = curva a gradini (stati).

**How to apply:** in attesa del via di Lorenzo per lo script Python (prima su eventi sintetici, una qualità alla volta, più altezze), poi pannello Reaper. Taratura dei passi a orecchio con la verifica di §4.3 del paper. Collegato a [[project-icst-colour-session-1118]], [[project-icst-similarity-module-analysis]], [[project-icst-research-proposal]].

**26 nov sera: COSTRUITO** il disegno combinato (senza il mascheramento orientato, rimandato) → [[project-icst-timbre-space-tool]].
