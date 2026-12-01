---
title: "Robotic Piano Player Making Pianos Talk"
authors: "Ritsch, Winfried"
year: 2011
source: "Proc. 8th Sound and Music Computing Conference (SMC), Padova 2011. https://zenodo.org/record/849986 (PDF in ICST bibliography/)"
status: letto
tags: [Klavierautomat, Ritsch, Ablinger, Rhea, ripetizione, OSC, calibrazione]
---

# Ritsch 2011, Robotic Piano Player Making Pianos Talk

*Letto il 23 ottobre 2026, cercando la velocità massima di ripetizione.*

## Punti
- Tre versioni: Kantor (2003, 120 kg, 1,5 kW), Millitron (dinamica migliore nel pianissimo, niente PWM nella fase di tenuta quindi niente fischio dei solenoidi), **Rhea** (ripetizione più veloce, pianissimo migliore, trasporto e montaggio facili, controllo via Ethernet, open hardware). È la versione dell'ICST.
- **Ripetizione:** "restricted by the mechanics of the piano and can go as low as **50 ms** on pianos with good repetition mechanics. Grand pianos seem to be generally faster and have better dynamics" (§3.1). Con il PWM ad alta frequenza la ripetizione è passata da **80 ms a 50 ms** "on fast pianos" (§3.2.2). Quindi al massimo circa 20 colpi al secondo sullo stesso tasto, su un buon pianoforte a coda.
- La ripetizione dipende anche dalla velocità: i simulatori "differ in repetition rates at different velocities" rispetto al pianoforte vero (§2.3). Nella fase di tenuta il tasto non va abbassato fino in fondo, per ripetere più in fretta.
- **Tasto abbassato senza suono:** "with the new electronics it is also possible to press the key without a pluck sound of the hammer" (§3.1). L'hardware lo permette; nel 2018 Kocher scriveva che il firmware dell'ICST andava riprogrammato per farlo.
- Fino a 3 kg di spinta per dito al forte; dinamica = accelerazione nella prima fase del colpo; nel pianissimo il dito rimbalza e l'attacco va adattato; parametri interdipendenti, tarati tasto per tasto.
- Controllo: OSC su Ethernet UDP a una scheda master (Escher, dsPIC33F) che inoltra a due schede slave; file MIDI e file di messaggi in Pure Data. Il Disklavier del 2003 suonava solo 16 tasti insieme con 4 velocità parallele.

## Per il lavoro di Lorenzo
- Limite di progetto per le sequenze: ripetizioni non più strette di ~80 ms sullo stesso tasto (margine di sicurezza), 50 ms solo se il pianoforte dello studio è un buon coda e dopo una prova. A 126 BPM: sedicesimi 119 ms (sicuri), trentaduesimi 60 ms (al limite), terzine di trentaduesimi 40 ms (impossibili sullo stesso tasto).
- Alternare due tasti vicini o la stessa nota in ottave diverse raddoppia la frequenza percepita.
- Vedi [[kocher2018]], [[giannoutakis2026]].

## Come parla il pianoforte (Ablinger, *Quadraturen*; sintesi del 23 ottobre)
1. **Analisi:** FFT della registrazione (constant-Q per le ottave gravi), potenza raccolta per semitono e quantizzata in "quadrati" di tempo × frequenza: da qui il nome *Quadraturen*.
2. **Selezione dei tratti chiave:** si tengono le note che servono a riconoscere le vocali (formanti); fra ripetizioni dello stesso tasto si sceglie la più significativa (rispetta la meccanica e abbassa il rumore); regole di vicinato; numero di note parallele per banda come parametro compositivo.
3. **Note lunghe per le vocali:** note successive concatenate dove una formante dura, così si riducono gli attacchi.
4. **Potenza → velocità**, ritarata per ogni pianoforte e sala.
5. **Ascolto:** le consonanti si perdono e l'ascoltatore le ricostruisce; il riconoscimento cresce con la ripetizione; il testo proiettato dietro il pianoforte lo aiuta. Al centro c'è il confine fra sentire un pianoforte e sentire una voce.
Pezzi citati: *Audioanalyse / Die Auflösung / Freud in England* (2006, MAK Wien), *Deus Cantando* (2009, World Venice Forum; Ars Electronica Center dal 2011).
Collegamento con "uno o molti": molte note che si fondono in una voce sono una soglia di fusione; precedenti scientifici e musicali da verificare: sinewave speech (Remez et al. 1981), "synthrumentation" di Clarence Barlow (*Im Januar am Nil*).
