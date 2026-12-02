---
name: project_eaganmatrix_overlay
description: "L'utente vuole programmare un overlay per EaganMatrix/Continuum; protocollo ricavato da HakenMidi.h, Motif Lite smontato come modello; note in \"EaganMatrix overlay/\""
metadata:
  node_type: memory
  type: project
  originSessionId: 0c975505-1c53-49c3-ba54-866e39bb8f8d
  modified: 2026-10-12T21:44:02.309Z
---

12 ott 2026: l'utente chiede di programmare un "overlay" per l'EaganMatrix (Haken Continuum). Per lui overlay = software o script che controlla l'EaganMatrix (skin che espone macro e poke di un preset), non una striscia stampabile né un visualizzatore. Possiede **Motif Lite** (Clément Roussillat, standalone Max) in /Applications.

Fatto finora: analizzato anche Ratio (Haken, sorgente Max in ~/Downloads/Ratio 20250226, solo trasmissione, 4 bus txMacro/txCtl1/txCtl16/txPoke = modello più semplice); protocollo da HakenMidi.h (copiato in `EaganMatrix overlay/reference/`); Motif Lite smontato (la .mxf contiene patcher JSON leggibili, preset `Motif Lite.mid` decodificato); sintesi in `EaganMatrix overlay/NOTE_overlay.md`.

Non ancora deciso: cosa deve fare il suo overlay, su quale hardware, e se Max o Web MIDI (13 ott ha chiesto come funziona Web MIDI; nota chiave: il browser non manda OSC/UDP, serve un ponte).

**Why:** strumento per il lavoro compositivo; possibile aggancio con la pipeline spaziale (macro→OSC/ADM), ma va chiesto, non dato per scontato.
**How to apply:** non scaricare zip di codice esterno (il classificatore blocca; gli header di testo da GitHub invece passano). Il modello di architettura è il router unico di Motif (`m`/`fpoke`/`mpoke`/`direct` → MIDI). Collegato a [[research_framework_three_levels]].

**13 ott, prova Max riuscita:** FM synth generato come JSON da script Python (`EaganMatrix overlay/prova_fm/FM_synth.maxpat`) si apre e suona in Max 9.0.0; unico difetto: larghezze dei box sottostimate → per interfacce grandi far costruire a `[v8]` dentro Max. Lorenzo ha Max 9, Chrome, niente Node.

**13 ott, aggancio ICST (idea, non decisa):** ContinuuMini come strumento per Zurigo, overlay che genera suono + OSC agli AmbiEncoder ICST. Vincolo: uscita stereo mescolata → due strati del preset su L e R = due sorgenti mono. Proposta: V1 invariata, ContinuuMini subito come materiale offline (stem L/R + MIDI), overlay dal vivo come V3 o dopo. Registrato in quaderno §30 e ICST_Zurich §36; paper non toccato finché Lorenzo non decide. Legame con "aprire un suono" ([[project-icst-aesthetic-direction]]) e con [[project-icst-space-sound-paper]].

**13 ott, DECISO come integrazione** (Lorenzo: non sostituisce Reaper/macro): due strumenti, stesse regole. Condizione: un solo motore Python condiviso (overlay → OSC → regole → AmbiEncoder). Valore: (1) verità di riferimento per il profilo con sweep di sintesi, risponde al limite §4.8; (2) soglia di fusione col metodo dell'aggiustamento per sala; (3) L2 scritto vs improvvisato con L1/L3 fissi ([[research-framework-three-levels]]), estende l'argomento allografico, aggancio con Toro Pérez; (4) confronto offline vs live sugli stessi stem. Paper §4.9 scritto (refs Marshall 2007, Gescheider 1997 da verificare), quaderno §30.1, ICST_Zurich §36.

**13 ott, TEST DA FARE (nel paper §4.3, quaderno §30.2–30.3; modalità da definire):** verifica tecnica della pipeline con suoni campione EaganMatrix suonati via MIDI dal computer, un parametro alla volta (monotonia, selettività, risoluzione, tempo), anche sulle regole; profilo dal solo audio contro parametri registrati. Perché: i descrittori sono validati su note acustiche, non sul materiale elettronico del brano (limite §4.8). Valida la misura, non la percezione (resta l'ascolto). Problema della classe (violino Haken ≠ timpano registrato): verificare ≠ calibrare; descrittori fissi, si regolano solo normalizzazione (sugli stem del brano) e fiducia per classe → mappa classe × descrittore; classi: sintesi semplice, modelli fisici sostenuti/percossi, campioni etichettati (verità ordinale). I parametri restano riferimento, non ingresso, per non spezzare il metodo.
- 13 ott, chiarimento a Lorenzo: la verifica non cambia il calcolo dei descrittori (sono fissi, funzionano su ogni suono); controlla se il numero descrive la proprietà che gli attribuiamo sul nostro materiale e ne decide l'uso (quali tenere, quale differenza conta, quale inerzia). Tre domande separate: A analisi (numeri giusti?), B regole/comportamento spaziale (profilo noto → relazione scritta?), C ascolto (si sente?). Analogia del termometro. Paper §4.3 aggiornato.

**13 ott, Haken Editor 1080 analizzato** (`~/Desktop/Haken Editor 1080`): Editor 10.80 è JUCE, non Max; dentro c'è la **Overlay Developer's Guide** ufficiale (192 pp., 22 set 2026) + HakenMidi.h 10.80 (copiato in reference/) + 615 preset ContinuuMini + Simple FM Tutorial.mid. Regole chiave: avvio = cc45 124 poi cc109 16 (dal 10.77); riconoscere il preset da nome o marcatore in fondo al testo; non aprire Editor e overlay insieme; evitare m70–m90 (Mobile View); macro sempre −1..1, scala nella formula. Strati L/R confermati: colonne Master L/R asciutte (scavalcano master), SL/SR passano per il master. Debug: Console Log dell'Editor. Sintesi in NOTE_overlay.md. Da chiedere: firmware del ContinuuMini (deve essere 10.80 come l'Editor).
- 13 ott, Minimoog: forme d'onda discrete solo nei WaveBank A/B (poke 20: id 99/98, 0 saw 1 square 2 tri 3 LeCaine); DSF = spectral balance continuo. Test 1 proposto su preset di sistema 'Analog ADSR' (2 WaveBank + LPF + inviluppo, macro i–iv), poi preset Minimoog nostro. Lorenzo vuole prima test per capire le possibilità, paper con Continuum dopo.
- 13 ott, TEST 1 costruito: 'EaganMatrix overlay/test1_analog_adsr/' (overlay_test1.maxpat generata da make_patch.py, motore em_overlay.js in [v8]: avvio cc45 124 + cc109 16 + 79, lettura nome/testo/firmware/hw/macro, macro i–vi 14 bit, WaveBank A/B via poke 99/98, panic, log in overlay_log.txt accanto alla patch). Motore provato con simulazione JavaScriptCore (osascript -l JavaScript): ok. Da provare col Mini; porta MIDI ancora ignota (menu nell'overlay).
- 13 ott, overlay tipo Loris: fattibile. Analisi = 512 fette × 64 parziali con rumorosità, 40 slot in flash; codifica e download documentati in HakenMidi.h (startData, dData00–11, header 16 byte, CRC). Strada proposta: Loris Lite gratuito per capire → convertitore Python (loristrck) che scrive lo stesso file .mid, verificato su un file di Loris Lite, caricato col Drop di Loris Lite (niente scrittura in flash da codice nostro all'inizio) → overlay Max additivo (due banchi su L/R = 'aprire un suono' con parziali/residuo). Dettagli in NOTE_overlay.md. Fase di test: paper non toccato.
- 13 ott, FORMATO ANALISI LORIS DECIFRATO: loris/em_analysis.py legge e scrive i file di analisi; i 6 file gratuiti ricodificati identici al byte. Header Haken sbagliato su dData01/10 (bit alti invertiti). Layout fetta: 64 ampiezze | 64 rumorosità | 64 freq 16 bit BE. Marcatore preset Loris: testo che inizia con 'ovl=LorisCycle'. Prossimo: convertitore loristrck → 512×64 (canalizzazione, rumorosità da capire). Loris Synth Lite in ~/Desktop/loris synth (non fa analisi, solo drop + overlay).
- 13 ott, prova hardware Loris: Lorenzo usa Nnaa-Analysis3.mid (voce, f0 ~589 Hz, 36 parziali, slot 3) col Drop di Loris Synth Lite. Preparata copia scritta dal nostro modulo: loris/prove/Nnaa-Analysis10.mid (slot 10) per verificare sullo strumento che i nostri file vengono accettati.
- 13 ott, CONVERTITORE FATTO: loris/em_from_audio.py (audio → .mid EaganMatrix + anteprima); prima analisi di un suono di Lorenzo: prove/clip1_tonale-Analysis11.mid (strato tonale di clip 1, 1,6–6,0 s, slot 11, res 30, min 8 fette, 96% energia). Da caricare col Drop di Loris Lite; prima verificare Nnaa-Analysis10 (nostro writer).
- 13 ott: scoperta fetta 0 muta + nnRef (= fondamentale) nelle analisi ufficiali; aggiunto modo armonico al convertitore; creata prove/flauto-Analysis12.mid da flute.wav di Lorenzo (do5, 523,4 Hz, 37 armonici, 8,24 s); clip1 slot 11 rigenerato.
- 13 ott: clip 1.wav convertito in due analisi Raw (slot 13: 0–8,2 s; slot 14: 8,2–11,7 s, confine di sezione); auto armonico solo se ≥80% energia sugli armonici.
- 13 ott: violoncello (cello.wav, la2 110 Hz, 4,15 s) → prove/violoncello-Analysis15.mid, modo armonico (96%), 64 armonici fino a 7 kHz, riferimento 110 Hz.
- 13 ott: Lorenzo sente il violoncello Loris metallico e tagliato. File coerente alle misure; ipotesi: limite additivo per archi (rumore d'arco, corpo), formanti non conservate trasponendo (Loris Pro canalizza, noi no), DSP del Mini, codifica rumore ipotetica. Varianti 16 (rumore 0), 17 (rumore ×3), 18 (32 parziali) per isolare la causa; chiesto se anche l'anteprima WAV suona metallica.

**18 ott, zona bassa per i controlli (NOTE_overlay.md):**
- **Estensione del Mini:** note 52–80; con il taglio a 60, 8 semitoni sotto per i controlli e 21 sopra per suonare.
- **Split:** la modalità split NON vale per il Mini. Due strade:
  - intervalli W delle formule (pokes 118/119/124, Developer's Guide §6.11);
  - Max come smistatore: superficie staccata dal DSP, Max rimanda le note da 60 in su.
- **Limiti:** il Mini è a due dita e la pressione Z è comune alle due dita; la Y è debole alle estremità. Per i controlli si usa la X (tocco = pulsante, scorrimento = cursore).
**Senza computer:**
- Il taglio a 60 si salva nel preset: si fa una volta nell'Editor, dove la nota 60 si chiama "C5", e si salva in uno dei 16 user preset.
- Il Mini non ha Touch Area e le voci sono indipendenti: la zona bassa può avere un secondo suono (bordone), non fare da controllo. I controlli senza computer sono pedali Ext, leva, Y e Z.

**18 ott, preset Archita enarmonico** (`EaganMatrix overlay/archita/`):
- **Preset:** Diatonic Cluster Triangle + rumore nei filtri 0,06 + Round Rate 127/Initial + Grid 80.
- **Griglie:** 80 = un tasto per grado (do centrale = 1/1), 81 = posizioni reali; si inviano con `invia_griglie.maxpat` (seq→midiout), perché python-rtmidi non si installa su Python 3.13.
- **Generatore:** `make_archita.py` accetta qualsiasi .scl.
- **Da provare da Lorenzo:** se il preset conserva cc51 = 80.
- **Trappola:** un punto 0,0 equivale a un terminatore.

## Dettaglio spostato dall'indice MEMORY.md (11 nov 2026)
overlay Max per Haken (protocollo, Motif, Ratio, prova FM ok); idea ContinuuMini come strumento ICST con strati L/R → AmbiEncoder, da decidere; 18 ott preset Archita enarmonico (.scl → griglie 80/81, rounding)

**2 dic 2026, uscite separate?** ContinuuMini: solo uscita stereo TRS (audio/cuffia), quindi al massimo 2 sorgenti (strati su L e R). Uscite per voce: (a) CVC Haken via i2c, 16 CV (4 voci × gate/X/Y/Z; Dual CVC 8 voci) verso il modulare, ogni voce del modulare ha la sua uscita; (b) MIDI per canale (una nota per canale) → sintesi in Max con un'uscita per voce. Nessuna fonte trovata su jack CV propri del Mini.
