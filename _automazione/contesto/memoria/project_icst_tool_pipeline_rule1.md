---
name: project-icst-tool-pipeline-rule1
description: "16 nov 2026: due pipeline proposte per lo strumento Reaper (Lua + Python) sulla regola 1 somiglianza → distanza; scelta la A; passo 1 scritto il 16 nov, da provare in Reaper"
metadata:
  type: project
---

Documento: `ADM RESEARCH/09_internship/ICST Zurich/pipeline_regola1_somiglianza_distanza.md`; sintesi in `ICST_Zurich.md` §52. Idea di Lorenzo: due tracce (prova: due onde triangolari simili), la prima è la **portante** (la sua automazione nel panner), lo script legge l'automazione aperto/chiuso, manda l'audio a Python e genera l'automazione della seconda.

**Principio proposto (vale per entrambe):** quattro curve separate su un pannello JSFX: Apertura (compositore, −1…+1), Somiglianza (Python, sola lettura), Distanza (uscita della regola), Correzione (compositore). Distanza finale = regola + correzione → la curva di correzione È il registro delle correzioni. Regola: accordo w·(1−s)·Dmax; contraddizione |w|·s·Dmax. Python solo per l'analisi (cache per file); regole in Lua/JSFX.

**Pipeline A "portante e seguace":** Lua legge X/Y/Z della sorgente 1 dell'AmbiEncoder_64, sposta l'azimut, scrive X/Y/Z della sorgente 2. Portabile (ADM), non dal vivo. Esistono già `reaper/esporta_sorgenti.lua` e la bozza `scrivi_automazioni.lua`.

**Pipeline B "gruppo e stretch":** sfrutta la formula dell'encoder (assoluta = rotazione(relativa) × stretch + punto del gruppo): portante = punto del gruppo, distanza = parametro G_Stretch (indice 330 + (g−1)·8 + 7) collegato al cursore JSFX col parameter link. Dal vivo; stretch in linea retta; solo encoder ICST. Quattro verifiche da fare in Reaper (automazione e scala dello stretch, parameter link da cursore calcolato, blocco dell'Animator, uscita dal raggio).

**Consiglio dato:** passi comuni prima (esportazione, analisi, pannello), poi prova di mezz'ora sullo stretch; B per comporre, scrittore di A come esportazione. Attesa: due triangolari sincrone alla stessa altezza si allargano, non si aprono (serve la sincronia, rimandata).

**16 nov, DECISO: si parte dalla pipeline A, in tre passi.** Passo 1 FATTO (solo Lua, somiglianza a mano): `ICST Zurich/reaper/regola1_pannello.jsfx` (9 cursori; slider7 = distanza proposta scritta dallo script; slider8/9 = sorgente portante/seguace), `regola1_applica.lua`, `regola1_LEGGIMI.md`. Pannello copiato in `~/Library/Application Support/REAPER/Effects/ICST_regole/` (ricopiarlo se si modifica). Lo script Lua supera 10 controlli con un Reaper simulato (lupa in scratchpad); NON provato in Reaper, JSFX mai caricato. Incognite: sintassi JSFX, scala delle curve dei cursori JSFX (attese in unità del cursore), nomi dei parametri "X 1" nella v4. Passo 2: Python calcola la somiglianza (unità assolute, cache) e la scrive sulla curva Somiglianza. Passo 3: suoni di prova graduati e primo studio col filtro. La prova dello stretch (pipeline B) rimandata.

**16 nov sera, prima prova in Reaper:** errore "Parametro inatteso per la portante: 'Y 2'" → nell'encoder installato l'indice 10 + (s−1)·5 NON vale più (ordine dei parametri diverso da quello di ottobre). Corretto: `regola1_applica.lua` cerca X/Y/Z per nome (pattern "X 1") e se fallisce stampa i primi 30 parametri in console. `cerchio_prova.lua` e `scrivi_automazioni.lua` usano ancora la formula fissa. Lezione: mai indici fissi dei parametri dell'encoder.

**16 nov sera, PASSO 1 VERIFICATO IN REAPER** (v7.82, progetto `PHD - VScode/ICST Ambisonic Reaper Setup/ICST Setup.RPP`, pannello sulla traccia S01): seguace scritta a 81° (apertura −1, somiglianza 0,9), radar conferma; parametri 10/11/12 e 15/16/17 (la formula valeva; causa del primo errore 'Y 2' non chiarita). Da fare: portante in movimento, curva di apertura, ascolto; poi passo 2 (Python).

**Causa dell'errore 'Y 2' chiarita (16 nov):** nel progetto c'è un secondo encoder ICST su una traccia sorgente (X 1..X 9 / Y / Z = parametri 0/9/18); lo script lo prendeva quando quella traccia era selezionata e ci scriveva sopra. Ora sceglie l'AmbiEncoder con più parametri fra tutti quelli del progetto e lo nomina in console. Lezione: mai scegliere l'encoder dalla traccia selezionata.

**16 nov, PASSO 1 COMPLETO in Reaper:** portante in movimento + apertura −1→+1 → la seguace segue e si avvicina (81° → ~0 → 9°). Encoder del progetto: traccia `Multi-AmbiEncoder_64ch_8x_IN`, 398 parametri. In attesa: ascolto di Lorenzo (uno o uno largo?) e via al passo 2.

**Idea emersa (16 nov sera, NON decisa):** i due suoni devono per forza seguirsi? Modelli: (a) seguace (attuale); (b) coppia simmetrica attorno a un centro comune; (c) legame variabile: seguace con percorso proprio, la somiglianza decide quanto condivide il movimento della portante (destino comune = indizio di raggruppamento, quindi coerente con la regola 1). Consiglio dato: (a) per il passo 2, (c) dopo.

**Passo 2 scritto (16 nov sera):** `reaper/regola1_somiglianza.lua` (due tracce selezionate, la più in alto = portante; esporta l'audio degli item PRIMA degli effetti; ExecProcess → `pipeline/somiglianza.py` col Python di `ADM RESEARCH/.venv`; scrive la curva Somiglianza, cursore indice 1). Python: centroide Bark + piattezza limitata a [−60, 0] dB (senza limite i sintetici danno −120 dB e s oscilla), s = exp(−d²), sigma 1 Bark / 15 dB, media mobile 1 s. Suoni di prova `ICST Zurich/suoni_prova/` via `pipeline/genera_suoni_prova.py`. Simulazione end-to-end con Python vero ok; da verificare in Reaper (ExecProcess con percorsi con spazi). Modelli di movimento in [[project-icst-movement-models]].

**16 nov sera, PASSO 2 VERIFICATO in Reaper:** ExecProcess con percorsi con spazi funziona; 01+02 → s da 1,00 a 0,15 (mediana 0,74). Trappola d'uso: se l'apertura è un valore fisso a 0 la regola è spenta e Applica scrive la seguace sopra la portante; ora la console lo segnala.

**16 nov 16:13, prima prova completa (video di Lorenzo):** apertura −1→+1 + somiglianza 1→0,16 → distanza a V (70° / 2° / 76°): stessa separazione all'inizio e alla fine per ragioni opposte (contraddizione vs accordo). Domanda d'ascolto proposta: a parità di angolo, inizio = uno largo, fine = due?

**Recap e ordine proposto (16 nov, ICST_Zurich §53):** Lorenzo ascolta in studio fra qualche giorno, intanto solo progettazione. Prima dello studio: scheda d'ascolto + modello (c). Dopo I3DA (dal 23 nov): sincronia, tavola dei rapporti, registro col motivo, analisi dopo gli effetti, schizzo 1. Regole 2–3 a dicembre.

**How to apply:** alla ripresa chiedere l'esito della prima prova in Reaper prima di scrivere il passo 2; le correzioni a orecchio vanno sulla curva Correzione, mai sulle X/Y/Z della seguace. Collegato a [[project-icst-research-proposal]], [[reference-icst-ambiplugins-v4]], [[project-icst-space-sound-paper]].
