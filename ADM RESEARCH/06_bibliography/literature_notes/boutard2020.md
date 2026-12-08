---
title: "Preservation strategies for mixed music: the long tail and the short tail"
authors: "Boutard, Guillaume"
year: 2020
venue: "Array (ICMA), numero 2020 *Archiving*, pp. 36–46, doi:10.25370/array.v20202629"
citekey: boutard2020preservation
strand: [compositivo, standard]
tags: [object-based]
status: letto
pdf: "https://journals.qucosa.de/array/article/download/2629/2461 (accesso aperto). Letto per intero l'8 dic 2026"
related: ["[[lemouton2020]]", "[[stober2026]]"]
---

# Boutard 2020, coda corta e coda lunga nella conservazione della musica mista

*Nota dell'agente (8 dic 2026, giro del pomeriggio). Tag: il testo non parla di audio a oggetti; uso `object-based` come il meno lontano (come in [[lemouton2020]]), perché il mio interesse è applicarlo a un brano a oggetti. Nessun tag del glossario riguarda la conservazione.*

## In una frase
Boutard, che studia archivistica, chiede di trattare la conservazione della musica mista come quella delle biblioteche, archivi e musei: distingue le opere eseguite spesso (coda corta) da quelle eseguite di rado (coda lunga) e propone strategie e requisiti diversi per le due.

## Tesi / risultato centrale
Il testo parte dai tre livelli di conservazione (bit, logico, concettuale), ma non li sviluppa qui: li riprende dal suo articolo ICMC del 2019 e li chiama "a broad and widely discussed distinction" (p. 36). Il contributo del 2020 è un altro. La coda corta sono i brani di repertorio, "played on a regular basis and therefore are migrated to up-to-date software environments" (p. 39); la coda lunga sono i brani eseguiti troppo poco, per cui la migrazione diventa difficile senza conservare l'ambiente tecnologico originale (pp. 39–40). Per la coda lunga propone emulazione e "migration on request" (p. 40), biblioteche di software, e il coinvolgimento degli interpreti dell'elettronica. Per i sistemi di versione dice che l'accento va su "provenance, context, and usability" (p. 39). Senza requisiti vincolanti la coda lunga "is bound to disappear" (p. 43). Chiude rileggendo FAIR e TRUST (p. 44).

## Cosa citare (e dove nella mia tesi)
- I tre livelli come distinzione nota, ripresa da Boutard 2019 (p. 36). → §2.7 e §7.4: citare Boutard 2019 per la proposta, Boutard 2020 per l'uso.
- Il livello concettuale come documentazione che cattura "knowledge of human agents relating to the creative processes, whether from a compositional or interpretational perspective" (p. 41). → §7.4: è la definizione che giustifica il registro delle decisioni come livello concettuale.
- La documentazione "should complement the technology-driven and the creative process-oriented documentation with performance knowledge relating to the sensory experience of a piece" (p. 42). → §7.4: al registro delle decisioni manca una traccia di come la scena suona (per esempio un render binaurale di riferimento). Boutard chiede anche questo.
- Coda corta e coda lunga (p. 39). → §7.4: uno studio di tesi o una musica per film è quasi sempre coda lunga. Non verrà rieseguito spesso, quindi nessuno lo migrerà.
- Sui sistemi di versione: accento su "provenance, context, and usability" (p. 39). → §7.4: il codice delle regole in git con la data non basta, serve il contesto.
- Il rischio legale nella conservazione del software: Boutard cita la paura delle licenze restrittive e delle regole "anti-circumvention" (p. 40, citazione da Aufderheide et al. 2019). → §2.7, parte sugli strumenti: chi conserva un brano che dipende dal renderer Dolby o da Spat ha lo stesso problema.
- Il progetto SAD-SASK (2020) sulla documentazione dell'audio spaziale nelle installazioni sonore, con Guastavino (p. 42). → §7.4: il precedente più vicino al mio caso.

## Metodo riusabile
Una griglia per §7.4. Per ogni studio: livello dei bit (file audio, file ADM, checksum); livello logico (formati e versioni: BW64/ADM, versione del renderer, del codice delle regole); livello concettuale (registro delle decisioni più una traccia d'ascolto di riferimento, come chiede p. 42). E le voci FAIR/TRUST lette da Boutard (p. 44) come lista di controllo per il deposito. L'applicazione all'audio a oggetti è mia: Boutard non nomina ADM né formati a oggetti.

## Come si collega al mio lavoro
Va insieme a [[lemouton2020]], stesso numero di Array. Lemouton dice che nessuno fissa la parte elettronica; Boutard dice come organizzare la conservazione e che cosa chiedere a chi produce. Per la tesi: la pipeline del cap. 4 scrive metadati ADM (livello logico) e il cap. 5 tiene un registro delle correzioni (livello concettuale). Boutard aggiunge due cose che la bozza non ha: la distinzione fra coda corta e coda lunga, e la documentazione dell'esperienza d'ascolto. Vedi [[MOC_standard_tecnici]] e [[MOC_filone_compositivo]].

## Gap / limiti (spazio che lascio io)
Testo breve e programmatico, senza un caso analizzato in dettaglio (cita Voi(Rex) di Leroux, da Plessas e Boutard 2015, p. 39). Non definisce i tre livelli in questo articolo. Non parla di formati a oggetti, di metadati spaziali o di musica per film. Lo spazio entra solo tramite SAD-SASK e Boutard e Guastavino 2012 (p. 42). Non distingue fra conservare le regole che generano lo spazio e conservare lo spazio prodotto.

## Bibliografia utile da inseguire
Boutard 2019 ("Is There a Digital Archivist in the Room? The Preservation of Musique Mixte", ICMC): la fonte dei tre livelli. Boutard e Guastavino 2012 ("Archiving Electroacoustic and Mixed Music: Significant Knowledge Involved in the Creative Process of Works with Spatialisation", *Journal of Documentation* 68(6)): molto vicino al §7.4. Barok et al. 2019 (archiviare opere digitali complesse con sistemi di versione). Di Cosmo e Zacchiroli 2017 (Software Heritage). Lin et al. 2020 (principi TRUST); Wilkinson et al. 2016 (FAIR).
