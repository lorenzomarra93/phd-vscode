---
name: project-organised-sound-paper
description: "Idea di paper per Organised Sound sul rapporto suono-spazio-forma, come deliverable unico dei due visiting Zurigo+Greenwich"
metadata: 
  node_type: memory
  type: project
  originSessionId: d5bff44a-ac2c-4183-b36e-fc38ebacbca0
  modified: 2026-08-07T15:46:13.631Z
---

Ragionamento del 7 agosto 2026 (poi pausa: si riprende dopo metà agosto).

**Il gap.** La letteratura o descrive la forma spaziale fenomenologicamente a posteriori (Smalley, *Space-form and the acousmatic image*, Organised Sound 12/1 2007; Barrett OS 7/3 2002), o mappa localmente evento per evento (Normandeau OS 14/3 2009, cfr. [[project-prior-art-timbre-space]]). Nessuno chiede se la mappatura locale **produca** forma. Citazioni da verificare.

**Il paradosso che dà mordente.** Nella spazializzazione rule-based lo spazio è per costruzione una funzione della struttura musicale: allora non può articolare forma, può solo ripeterla. Ma la tradizione sostiene che lo spazio è form-bearing. Le due cose non stanno insieme.

**La tesi, dimostrabile col motore già esistente.** La divergenza fra forma spaziale e forma musicale non nasce dalle regole ma dalle **parti con stato e dalle operazioni globali** della pipeline — entrambe già implementate: (a) il mantenimento della posizione durante le pause, che fa sopravvivere la traccia spaziale all'evento musicale; (b) la calibrazione globale, unica operazione valutata sull'intero pezzo e non neutra (21% di compressione dell'asse x, cfr. [[project-i3da-review-1]]). Regole locali e deterministiche, forma spaziale globale ed emergente.

**Cosa lo rende scientifico.** Un metodo per misurare se una spazializzazione è form-bearing o form-following: descrittori nel tempo estratti dai metadati ADM (larghezza di scena, centroide, dispersione, tasso di cambiamento) confrontati con i confini formali della partitura. Dove divergono, lo spazio porta forma propria. Unisce le due metà già esistenti del dottorato: analisi ADM (TSF) e generazione.

**Perché servono entrambi i visiting** ([[project-visiting-two-axes]]): stesso motore, due front-end — ZHdK ingresso simbolico/discreto (contesto SSMN, [[reference-ssmn-zhdk]]), Greenwich ingresso morfologico/continuo ([[project-greenwich-research-question]]). Il confronto fra i due regimi **è** lo strumento di ricerca, e nessun altro può farlo perché nessuno ha un motore con due front-end. I due visiting non sono due esperienze ma un unico esperimento.

**Rischi.** (1) OS è di tradizione fenomenologica: porre i descrittori come evidenza della space-form, mai come sostituto dell'ascolto. (2) Se i descrittori seguono e basta la partitura il risultato è debole — puntare dall'inizio sui meccanismi con stato. (3) Serve un pezzo sostanziale per regime, non esempi giocattolo: è lavoro compositivo da pianificare dentro le residenze. (4) Torna il caveat percettivo ([[research-psychoacoustic-caveat]]): i descrittori sono geometrici — sta diventando ricorrente, forse va affrontato una volta per bene invece di attenuare in ogni paper.

**Da fare al rientro:** cercare le call per numeri tematici di Organised Sound, che cambierebbero l'inquadramento.

**Aggiunta 27 set 2026, Chowning *Turenas* (nota `06_bibliography/literature_notes/chowning2011.md`):** caso storico per il paper. In *Sabelithe* (1971) la forma è scritta nello spazio (canone spaziale = *Caccia*); in *Turenas* la traiettoria di Lissajous è una regola (funzione del tempo) che genera da sola azimut, distanza e Doppler, ma **indipendente** dal materiale musicale. Spazio, timbro FM e forma convivono ma non si derivano l'uno dall'altro: è il punto in cui entra la mia pipeline (spazio derivato da partitura/suono). Osservazione utile al caveat: fuori centro l'azimut è fragile, la distanza robusta.

## Dettaglio spostato dall'indice MEMORY.md (11 nov 2026)
gap suono-spazio-forma: regole locali, forma spaziale emergente da stato e calibrazione globale; i due visiting come unico esperimento
