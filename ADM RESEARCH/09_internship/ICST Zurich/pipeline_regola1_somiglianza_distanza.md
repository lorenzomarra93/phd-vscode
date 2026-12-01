# Regola 1, somiglianza → distanza: due pipeline per lo strumento (16 novembre 2026)

Proposta tecnica per lo script Lua + Python in Reaper. **Non decisa, niente codice nuovo scritto.** Caso di prova: due tracce, due onde triangolari molto simili; il primo suono è la *portante* (la sua posizione e il suo movimento li scrive il compositore), il secondo si colloca rispetto al primo secondo la regola.

Che cosa esiste già in `reaper/` e `pipeline/`: `esporta_sorgenti.lua` (esporta l'audio che arriva a ogni sorgente dell'encoder, nella selezione temporale, più `manifesto.json`), `scrivi_automazioni.lua` (bozza non provata: scrive X/Y/Z delle sorgenti da `posizioni.csv`), `regole_pannello.jsfx` (bozza del pannello), `analizza.py` (profilo a 25 Hz), il progetto `prova ICST.RPP` con Source_1 e Source_2 inviate ai canali 1 e 2 dell'AmbiEncoder_64.

---

## 1. Il principio comune: tre curve separate, più una

L'errore da evitare è scrivere tutto dentro le curve X/Y/Z del secondo suono. Lì dentro portante, regola e correzioni a mano si mescolano e non si separano più: se cambio il percorso della portante devo rigenerare, e perdo le correzioni.

Conviene tenere separate quattro curve, tutte visibili in Reaper come automazioni di un pannello JSFX:

| Curva | Chi la scrive | Che cos'è |
|---|---|---|
| **Apertura** (−1…+1) | il compositore | il peso della regola: positivo = accordo, negativo = contraddizione |
| **Somiglianza** (0…1) | Python (analisi) | quanto i due suoni si somigliano nel colore, nel tempo; sola lettura |
| **Distanza** (gradi) | la regola | l'uscita della regola: quanto il secondo suono si stacca dal primo |
| **Correzione** (± gradi) | il compositore | ciò che aggiungo o tolgo a orecchio alla proposta della regola |

La distanza finale è *regola + correzione*. Così la curva di correzione **è** il registro delle correzioni: dove non è zero ho corretto la regola, e si vede di quanto. Non serve confrontare versioni.

**La regola.** Con apertura $w$, somiglianza $s$ e distanza massima $D_{max}$ (parametro di sala, per esempio 90°):
- accordo ($w \ge 0$): distanza $= w \cdot (1 - s) \cdot D_{max}$. Suoni simili restano insieme, suoni diversi si staccano;
- contraddizione ($w < 0$): distanza $= |w| \cdot s \cdot D_{max}$. Suoni simili si aprono.

Con due triangolari quasi uguali ($s \approx 1$) i pesi positivi non fanno niente: aprire il suono sta tutto sul lato negativo.

**La somiglianza.** Python calcola a 25 Hz brillantezza (sharpness, oppure centroide su scala uditiva se serve velocità) e rumorosità (piattezza in dB) dei due suoni, ne fa la distanza $d$ e $s = \exp(-d^2/\sigma^2)$, levigata su circa un secondo. Con due soli suoni non si può standardizzare sul corpus: si usano unità assolute (acum, dB) e $\sigma$ decide che cosa conta come "simile". I descrittori si salvano in cache per file: l'analisi lenta gira solo quando l'audio cambia.

---

## 2. Pipeline A, "portante e seguace" (la tua idea, resa più solida)

Lo script scrive le posizioni del secondo suono a partire dall'automazione del primo.

1. **Esporta** (Lua, esiste): audio delle due sorgenti nella selezione temporale → WAV + manifesto.
2. **Analizza** (Python, cache): descrittori → curva di somiglianza → `rapporti.csv`. Lua la scrive come automazione *Somiglianza* sul pannello.
3. **Regola** (Lua, istantanea): legge *Apertura* e *Somiglianza*, scrive *Distanza*.
4. **Applica** (Lua, istantanea): legge le curve X/Y/Z della portante (sorgente 1), le converte in azimut ed elevazione, sposta l'azimut di *Distanza + Correzione* (verso un lato scelto: destra, sinistra, alto), riconverte e scrive X/Y/Z della sorgente 2. Punti diradati (5–10 al secondo, linee rette), solo nella selezione temporale.

- **Pro:** separazione in gradi veri, sulla sfera; funziona con qualsiasi panner e si esporta in ADM per Atmos; ogni passo lascia un file leggibile; i pezzi 1 e in parte 4 esistono già.
- **Contro:** non è dal vivo. Dopo ogni modifica di apertura, correzione o portante va rilanciato "Applica" (un tasto, meno di un secondo, ma non si sente mentre si muove il cursore).
- **Da verificare:** la scala "compressa" dei parametri X/Y/Z dell'encoder (convertire con le funzioni di Reaper, non a mano).

## 3. Pipeline B, "gruppo e stretch" (usa la meccanica dell'encoder ICST)

L'AmbiEncoder_64 calcola da solo ciò che la pipeline A scrive a mano. Dal codice: *posizione assoluta = rotazione(relativa) × stretch + punto del gruppo*. Posizione del gruppo e stretch sono parametri automatizzabili.

- I due suoni stanno in **un gruppo**. Il primo suono sta sul punto del gruppo (posizione relativa zero); il secondo ha uno scarto fisso in una direzione scelta.
- **La portante è il punto del gruppo**: il compositore lo muove a mano, con l'automazione o con l'Animator.
- **La distanza è lo stretch**: lo script non scrive posizioni, scrive una sola curva.

1. **Esporta** e 2. **Analizza**: come nella pipeline A.
3. **Regola dal vivo** (JSFX sulla traccia dell'encoder): il pannello ha i cursori *Apertura*, *Somiglianza*, *Correzione* e calcola a ogni blocco il cursore *Distanza*.
4. **Collegamento** (una volta sola): il parametro *G_Stretch* dell'encoder segue il cursore *Distanza* con il parameter link di Reaper.

- **Pro:** si sente subito. Muovo l'apertura o la correzione e il suono si apre mentre ascolto: è il ciclo practice-led senza attese. Se cambio il percorso della portante il secondo suono la segue, senza rigenerare niente. Una sola curva da leggere e correggere. È dentro gli strumenti ICST (è ciò che Johannes intendeva con "potrebbe esistere dentro l'Animator"), quindi è un'eredità più naturale per l'istituto.
- **Contro:** lo stretch allontana in linea retta, non lungo la sfera: con aperture grandi il secondo suono esce dal raggio e si sente più lontano e più debole. Un gruppo ha un solo stretch: per più coppie servono più gruppi (massimo otto). Legata all'encoder ICST: per Atmos serve comunque un passo di esportazione, cioè lo scrittore della pipeline A.
- **Da verificare (mezz'ora in Reaper):** che l'automazione di *G_Stretch* funzioni e con che scala (0…100, centro in 1); che il parameter link legga un cursore JSFX calcolato dal codice; che l'Animator non blocchi l'automazione (preferenza *Automation Control*); come suona l'uscita dal raggio.

---

## 4. Confronto e consiglio

| | A, portante e seguace | B, gruppo e stretch |
|---|---|---|
| Ascolto mentre compongo | no, un tasto dopo ogni modifica | sì, immediato |
| Se cambio la portante | rilancio "Applica" | segue da sola |
| Geometria | gradi sulla sfera | linea retta dal punto del gruppo |
| Portabilità (Atmos, altri panner) | sì | solo encoder ICST |
| Più di due suoni | sì, coppia per coppia | un gruppo per famiglia |
| Già pronto | esportazione, bozza dello scrittore | niente, ma poco da scrivere |
| Rischio | basso | medio, quattro verifiche |

**Consiglio.** I passi 1–3 sono uguali nelle due pipeline: si costruiscono per primi (esportazione, analisi con cache, pannello con le quattro curve). Poi una prova di mezz'ora decide: se lo stretch si automatizza e suona bene, comporre con la **B** e tenere lo scrittore della **A** come esportazione per Atmos e per le altre sale. Se la prova fallisce, si compone con la A, che con le quattro curve separate resta un buono strumento.

## 5. Altri modi per rendere lo strumento più efficace

1. **Separare analisi e regole.** Python solo per l'analisi, in cache; le regole in Lua o JSFX, perché sono aritmetica semplice e devono rispondere subito.
2. **Rendere visibile l'analisi.** La curva di somiglianza in Reaper è già "l'analisi che si mostra mentre compongo" (obiettivo 2 del paper).
3. **Suoni di prova graduati.** Uno script Python genera coppie di triangolari con una sola differenza per volta: filtro più o meno chiuso (brillantezza), quota di rumore, scordatura di pochi cent, attacco sfasato. Servono a controllare che la somiglianza segua la differenza, e ad ascoltare dove lo spazio apre.
4. **Un primo studio con la somiglianza che cambia.** Due triangolari, un filtro che si chiude lentamente sulla seconda: la somiglianza scende, la distanza cambia. In accordo il suono si stacca mentre diventa diverso; in contraddizione si richiude. È già un passaggio "concorde/discorde" del paper (§4.7).
5. **Il motivo della correzione.** Un'azione chiede una riga di testo e la salva con tempo e valore: il registro ha anche il perché.
6. **Più avanti, non ora:** descrittori dal vivo in JSFX o FluCoMa; la sincronia come secondo termine della regola; più coppie.

## 6. Che cosa aspettarsi dal caso delle due triangolari

Due triangolari alla stessa altezza, con lo stesso attacco, probabilmente non si aprono: separate danno un suono solo, più largo o colorato (lezione, moduli 5 e 6). È un risultato da annotare, non un difetto dello strumento. Per sentire due suoni servirà una differenza nel tempo (attacco sfasato, scordatura, modulazione diversa): è il secondo termine della regola 1, la sincronia, che per ora resta fuori.
