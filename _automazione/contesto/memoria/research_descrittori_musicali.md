---
name: research-descrittori-musicali
description: "1 dic 2026: quali descrittori funzionano musicalmente (Ghisi 2017 + letteratura percettiva); lo strumento ricalca già il trio di Caclin; v1.2 ADOTTA baricentro dell'attacco + densità (vedi strumento)"
metadata:
  type: project
---

1 dic 2026, domanda di Lorenzo dopo la spiegazione delle 5 qualità dello strumento [[project-icst-timbre-space-tool]].

**Risultati:** attacco e brillantezza sono le dimensioni più solide; poi la struttura fine dello spettro (Caclin 2005); il flusso spettrale non regge. Il baricentro temporale dell'attacco batte il tempo d'attacco (Kazazis, Depalle, McAdams 2021, JASA 150(5)). Altezza e brillantezza interferiscono in modo simmetrico (Allen e Oxenham 2014). Il centroide corretto per la f0 vale se l'ascoltatore ignora la nota (Marozeau e de Cheveigné 2007); se non la ignora, vale il centroide assoluto (Schubert e Wolfe 2006). Lessico: luminosità, tessitura, massa (Zacharakis 2014). Corpus-dipendenza (Thoret 2021). Ghisi 2017: un parametro per concatenazione, "traiettoria in uno spazio" pp. 39–40; categorie basso/medio/alto livello pp. 25–26; mancano ruvidità, inarmonicità e baricentro temporale p. 107; MFCC per abbinare, scartati per la risintesi p. 138. Già nel paper: czedik2025 (sharpness 0,73 > centroide 0,63; Vassilakis 0,82).

**Dove:** paper ICST §2.3, §4.3, registro "1 dicembre (3)", 6 riferimenti nuovi; tesi cap. 5, note di lavoro. Il PDF di Ghisi è in 06_bibliography/tesi_ircam/ghisi.pdf.

**How to apply:** modifiche allo strumento NON decise: baricentro dell'attacco al posto del tempo 10–90 %; ruvidità come sesta qualità; controllo della correlazione fra brillantezza riferita e forma fine sul materiale vero. Lo strumento v1 è congelato secondo [[project-icst-plan-dec-jan]]: qualunque cambio va nel registro del protocollo.

**1 dic, proposta di Lorenzo (NON decisa):** usare brillantezza (assoluta/riferita), sovrapposizione spettrale e dinamica RMS. Risposta data: sono tre misure di natura diversa. La brillantezza è una qualità del suono. La dinamica è anch'essa una qualità del suono, ma non timbrica, e il livello_db è già calcolato nel CSV. La sovrapposizione è un rapporto di coppia: esiste già come colore in comune (somiglianza.py colore()), dipende dall'altezza e non può essere un asse della mappa. Sovrapposizione + differenza di livello = mascheramento orientato, che è la misura più adatta a "uno o molti". Proposta: X brillantezza, Y dinamica come assi; il mascheramento come termine di coppia solo fra suoni simultanei. Lo strumento v1 è congelato: serve il via di Lorenzo e una voce nel registro del protocollo.

**1 dic, domanda "se decidessi tu, max 4, vicini alla forma" (raccomandazione di Claude, ADOTTATA da Lorenzo e costruita come v1.2 la sera stessa, vedi [[project-icst-timbre-space-tool]]):**
1. brillantezza riferita;
2. rumorosità (massa: tonico/misto/rumoroso);
3. attacco come baricentro temporale (impulsivo/tenuto);
4. densità di eventi (attacchi/s su 2–4 s, scala della sezione).

Fuori: altezza (resta solo per aprire gli stati), forma fine, dinamica (la decide il compositore; nello spazio è un indizio di distanza), sovrapposizione (eventuale fase 2, fra suoni simultanei).

Tre scelte d'uso per la forma: (a) 3 categorie per qualità (condizioni di McAdams 1989), così la stessa combinazione riporta la stessa configurazione spaziale (ritorni); (b) due scale di tempo, l'evento e la sezione, con tenuta di 2–4 s; (c) le quattro qualità corrispondono ai comandi del modulare (filtro, rumore, inviluppo, clock).
