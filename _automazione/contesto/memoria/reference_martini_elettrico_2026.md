---
name: reference-martini-elettrico-2026
description: Martini Elettrico 2026 al Conservatorio di Bologna (27–31 ott) e a Tempo Reale (1 nov); cosa conviene seguire e cosa si sovrappone a Piacenza
metadata:
  node_type: memory
  type: reference
  originSessionId: f77cde52-0530-4e52-a863-94d145a06bb6
  modified: 2026-10-26T09:36:03.116Z
---

Martini Elettrico 2026, Conservatorio G.B. Martini di Bologna, Piazza Rossini 2, 27–31 ottobre 2026, più due concerti a Tempo Reale (Firenze) l'1 novembre. Fonte: https://consbo.it/martini-elettrico-2026/. La pagina non indica costi; si prenotano solo il soundwalk e Senza Pubblico #2.

Selezione consigliata il 26 ott:
- **Mar 27, 10–13, Aula Banda:** Francesco Canavese, workshop sulla calibrazione e accordatura di un sistema multicanale immersivo. Priorità massima: è la calibrazione layout-aware ([[research-calibration-layout-aware]]).
- Mar 27, 20, Sala Fugazza: audiovisioni (Robert Cahen, Hong Kong Song 1989, più opere multimediali), utili per Salento e Greenwich. Alle 18:30–19:30 Lorenzo ha la Psico.
- **Mer 28, 11:30–13:** Kilian Schwoon, notazione della live electronics ([[project-horizontal-rules]], SSMN).
- Gio 29, 11:30–13: Dominic Thibault, comporre nell'era generativa (regole e generazione).
- Ven 30, 10–11:30 William Succi, la voce nella musica audiovisiva; 14:30–16 Arianna Ferrara-Gennari, sistemi simbolici video→musica (asse immagine di Greenwich). Si sovrappongono a Barrett a Piacenza ([[reference-barrett-piacenza]]), che ha la precedenza.
- Sab 31, 11: soundwalk di Francesco Giomi, max 20 persone, su prenotazione (dallo spazio al suono, [[project-greenwich-research-question]]).
- I concerti acusmatici (28, 29, 30 alle 18) sono di contorno.

**29 ott, seguito Thibault** (registrato come `Birreria Popolare.m4a` in Downloads/lezione martini elettrico, con foto delle slide HEIC): critica delle piattaforme text-to-music (dati rubati, musica media), poi **WÆnderer** (github.com/LFO-lab/WAEnderer), suo strumento in Python + interfaccia web, tutto in locale: il VAE codifica il corpus in latenti e in parallelo estrae i descrittori (stile FluCoMa), proiezione in uno spazio timbrico 3D, un piccolo "robot" addestrato in pochi minuti si muove nello spazio con parametri jump/drift e ricostruisce l'audio dalle sequenze latenti. Demo su clarinetto, Apache break, Amy Winehouse, improvvisazioni Buchla (pezzo *Burnt Memory*), percussioni binaurali. VST previsto per il 2027. Conclusioni (registrate a parte, `Oratorio di Santa Cecilia.m4a`): i dataset vanno registrati come improvvisazioni continue che passano da un timbro all'altro, se no il modello non salta; modelli addestrati sul sapere comune devono essere aperti; dataset CC0; "navigare i suoni" come nuovo paradigma; WÆnderer è open source; fondi FRQ e SSHRC. Trascrizione delle due parti in `PhD Tesis/masterclass/2026-10-29_Thibault_Martini_Elettrico/` ([[reference-audio-transcription]]). Rilevante per regole → spazio timbrico ([[project-flucoma-projects]], [[project-horizontal-rules]]).
Slide fotografate (20 su 29) trascritte e agganciate ai minuti in `slide_e_note.md` nella stessa cartella: pannello Wander (Jump Rate, Drift, Timbre Lock, Repeat Avoid, Phrase Scale), ipotesi (VAE generalisti riusati come ambienti navigabili), bibliografia della slide 29. Paper collegato **thibault2025** (Mosaïque, AIMC 2025, in Zotero dal 29 ott), nota in `06_bibliography/literature_notes/thibault2025.md`: spazio timbrico astratto senza spazio fisico, il polo "timbre space" di Reid 2013. *Navigating Calmer Oceans* (Thibault & Harvey 2024) era per SOUND/IMAGE Greenwich ([[project-greenwich-visiting]]).

## Dettaglio spostato dall'indice MEMORY.md (11 nov 2026)
Conservatorio di Bologna 27–31 ott: workshop di calibrazione multicanale di Canavese (27 mattina) priorità; Schwoon, Thibault, soundwalk Giomi; ven 30 si sovrappone a Barrett; 29 ott Thibault trascritto + slide + nota thibault2025 (WÆnderer: latenti VAE + descrittori, agente nello spazio timbrico)
