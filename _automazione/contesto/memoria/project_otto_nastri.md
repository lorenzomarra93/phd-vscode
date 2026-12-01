---
name: project-otto-nastri
description: "30 nov 2026: strumento Max 'Otto nastri' (grani lunghi in fase, varispeed, fluid.audiotransport~ fra due campioni, compensazione di livello, Freeze/Strike/wow/flutter); prototipo verificato, mai aperto in Max"
metadata:
  type: project
---

30 nov 2026, dopo [[project-otto-grani]]: Lorenzo vuole un suono più fermo e "tape" (spunto Arbhar), cross fra gli spettri di due file. Scelte sue: grani lunghi alla Arbhar, trasporto ottimo FluCoMa, varispeed, Freeze + Scorrimento + wow/flutter/saturazione + Strike. Cartella `PHD - VScode/Max/otto_nastri/` (LEGGIMI con ricerca e controlli); log `ICST_Zurich.md` §92.

Catena: gen~ lettura (16 flussi A/B) → 8 fluid.audiotransport~ (@fftsettings 2048 256 4096, interpolation per voce da js = Morph + Spread·scarto) → gen~ uscita (24 ingressi: compensazione, brillantezza, saturazione, inviluppo, Strike). Buffer on_A, on_B.

Scoperte: grani sovrapposti dallo stesso punto si cancellano (20–30 dB) → grani in fase (spostamento di un numero intero di periodi del campione) + normalizzazione sulle finestre → 0,6 dB. audiotransport perde −4,5 dB a 0,5 e −8 a 0,75 con ogni FFT → compensazione automatica per voce (±0,2 dB). CLI FluCoMa: `-fftsettings` vuole 4 valori.

**How to apply:** alla ripresa chiedere se i due gen~ compilano, se gli 8 audiotransport~ reggono la CPU (altrimenti FFT piccola) e com'è il suono; prossimo per il confronto: script della versione *caso* ([[project-icst-plan-dec-jan]]).

**30 nov, clic e buchi in Max:** trasporti in poly~ nastri_trasporto 8 @parallel 1 (thispoly~/selector~/gate~, js manda target k + interpolation), FFT a 4 sovrapposizioni (predefinita 2048 512 4096), indicatore CPU % (adstatus cpu); consigliati Parallel Processing on, I/O 1024, Signal 512. Da verificare se basta. §92.1.

**30 nov, saltelli dei grani:** causa = battimenti fra grani che leggono punti del file con intonazioni diverse (verificato: intonazione ferma 0 dB, deriva ±20 cent 2,5 dB). Rimedio Appiattisci (fluid.bufpitch~ YIN 4096/256 → js pulisce → cent in on_X_f0 → velocità secondo nota locale) + WSOLA sul periodo locale + Livella: flauto 10 → 0,6 dB, violoncello 3,8 → 2,3 dB. Livellamento da solo inutile. Prossimo: motore additivo (scelto da Lorenzo). §92.2.

**30 nov sera, caricamento:** bufpitch @blocking 0, ripiego a 1,5 s che non rilancia l'analisi, intonazione scritta in una chiamata (portato da [[project-otto-armonici]]); da riprovare in Max.

**1 dic, non suona più:** patch integra (verificata), nessuna causa nei file; sospetti: Max dentro Ableton Live (dac~ delle patch normali forse muto) oppure valore non numerico che resta nei filtri della Brillantezza del gen~ d'uscita. In attesa di: quale Max, CPU %, Max Console. ICST_Zurich §92.3.
**1 dic, controlli:** causa nel percorso audio, non nello strumento: Max standalone → BlackHole 16ch a 44,1 kHz con rimappatura 1→5/2→6 rimasta dall'Audient; REAPER su Yamaha TF da solo (non vede BlackHole). Esiste "Dispositivo combinato" = BlackHole 16ch + Yamaha TF: REAPER va messo lì, Max a 48 kHz. ICST_Zurich §92.3.
**1 dic, causa:** Otto grani suona, Otto nastri no → percorso audio ok. Nel gen~ di lettura (WSOLA) x1/x2 nascevano solo nei rami di un if/else e venivano usate fuori: gen~ non compila. Corretto (dichiarate prima), patch rigenerata 1 dic 10:56; da riprovare.
