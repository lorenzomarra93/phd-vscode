---
title: "Twenty Years of Ircam Spat: Looking Back, Looking Forward"
authors: "Carpentier, T.; Noisternig, M.; Warusfel, O."
year: 2015
venue: "Proc. 41st International Computer Music Conference (ICMC), Denton, TX, pp. 270–277"
citekey: carpentier_spat
strand: [standard]
tags: [spatialization-tools]
status: da-leggere
pdf: "non scaricato. HAL hal-01247594 (controllo anti-bot) e quod.lib.umich.edu, handle 2027/spo.bbp2372.2015.056 (Cloudflare, 403): bloccati, non aggirati."
related: ["[[carpentier2019steering]]", "[[carpentier2016]]", "[[zbyszynski2023admosc]]", "[[lossius2009]]", "[[wolstanholme2023]]"]
---

# Carpentier, Noisternig e Warusfel 2015: vent'anni di Spat

*Nota del giro del pomeriggio, 12 dic 2026. Solo abstract. Il testo integrale è su HAL (hal-01247594) e negli atti ICMC 2015 su quod.lib.umich.edu, ma entrambi i siti hanno bloccato l'accesso automatico (controllo anti-bot su HAL, Cloudflare su quod). Non ho aggirato i blocchi. Le pagine 270–277 vengono dal record HAL e dalla bibliografia di Carpentier 2024 (HDR, copia locale in `06_bibliography/tesi_ircam/carpentier.pdf`). Da leggere per intero da un browser.*

## In una frase
Il testo ripercorre la storia di Spat, la suite IRCAM per la spazializzazione e il riverbero artificiale, e ne presenta lo stato nel 2015 con le funzioni nuove (dall'abstract, nella forma riportata dal record HAL; da controllare sul PDF).

## Tesi / risultato centrale
Non letto. Dai risultati di ricerca: Spat~ è stato riscritto in C++, e il motore di riverbero è stato esteso (più canali di retroazione, filtri per l'assorbimento dell'aria). È una sintesi di terzi, non una citazione: va controllata sul testo.

Fonte secondaria letta (Carpentier 2024, HDR, `carpentier2024orchestrating`, p. 43): spat~ "is designed as a modular and scalable C++ library for sound spatialization and artificial reverberation, and is primarily distributed as a set of Max/MSP external objects. The software provides a unified framework for multichannel processing covering a wide range of spatialization algorithms [Carpentier et al., 2015], accessed through high-level perceptual control interfaces." Lo stesso HDR dice che nella versione 5 di spat~ "Communication is based on OSC messages and bundles" (p. 117, con rimando a Carpentier 2018b, non a questo testo).

## Cosa citare (e dove nella mia tesi)
- Per ora nessuna citazione testuale dal testo del 2015. Si può citare come riferimento generale per "Spat è una suite per la spazializzazione e il riverbero", che è il contenuto dell'abstract.
- Per dire che Spat raccoglie molti algoritmi di spazializzazione sotto controlli percettivi, la frase sicura è quella dell'HDR di Carpentier 2024 (p. 43, sopra), che rimanda a questo testo.

## Dove entra nella tesi
- **Cap. 4.** Il testo del capitolo non cita Spat. La citazione sta nel paper I3DA (Marra 2026), da cui il cap. 4 nasce: il motore "emits ADM-aligned per-object parameters as OSC messages and delegates rendering to existing tools such as the Dolby Atmos Renderer or Ircam Spat" (`08_paper_i3da_2026/paper.tex`, r. 328–335; nella versione finale `main.tex` la citazione di Spat non compare). Nel cap. 4 la frase entrerebbe nel §4.1 (la scena va "al renderer") o nel §4.9 ("la scena raggiunge qualunque renderer li legga"). Oggi i "Riferimenti del capitolo" non elencano Carpentier 2015.
- **§2.6** (strumenti): accanto a Carpentier 2018 (Spat in Max), Carpentier 2024 (HDR) e [[carpentier2019steering]].
- **§5.4** (la bib lo indica anche lì): Spat come strumento delle sale dell'ICST e dell'IRCAM.

## Verifica della citazione nel cap. 4 (paper I3DA)
**Da precisare.** Che Spat sia un renderer di spazializzazione è confermato dall'abstract. Che Spat riceva i parametri ADM-OSC del motore il testo del 2015 non lo può dire: è precedente ad ADM-OSC (vedi [[zbyszynski2023admosc]]), e l'HDR lega la comunicazione OSC alla versione 5 (Carpentier 2018b; HDR p. 117). Se la tesi vuole dire "Spat riceve messaggi OSC", conviene citare Carpentier 2018 (`carpentier2018implementation`) o l'HDR, e tenere Carpentier 2015 per "Spat come suite di spazializzazione".

## Metodo riusabile
—

## Come si collega al mio lavoro
Spat è uno dei renderer possibili a valle del motore a regole: le posizioni restano metadati, la resa è del renderer. Nel cap. 5 le sale dell'ICST usano strumenti di questa famiglia (vedi [[wolstanholme2023]]: VBAP con Spat~ su 16 canali). [[carpentier2019steering]] (simone, distribuito con Spat~) è il precedente generativo dello stesso gruppo.

## Gap / limiti (spazio che lascio io)
Da quanto si vede dall'abstract, Spat è uno strumento di resa e di controllo, non di scrittura: non ricava lo spazio dalla partitura. Da verificare sul testo, soprattutto la parte "looking forward".

## Bibliografia utile da inseguire
- Jot e Warusfel 1995 (prima versione di Spat, citata nell'HDR, p. 43).
- Carpentier 2018, *Une nouvelle implémentation du Spatialisateur dans Max* (`carpentier2018implementation`, aperto su HAL).
- Carpentier 2024, HDR (`carpentier2024orchestrating`, copia locale).
