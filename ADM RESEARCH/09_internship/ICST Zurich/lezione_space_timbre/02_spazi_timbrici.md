# Modulo 2. Gli spazi timbrici: la geometria del timbro (16 novembre 2026)

## 2.1 Il metodo: prima lo spazio, poi i descrittori
1. Si scelgono N suoni equalizzati in altezza, intensità e durata (Grey: 16 suoni; McAdams 1995: 18).
2. Gli ascoltatori giudicano ogni coppia su una scala di dissomiglianza (per esempio da 1 a 9). Con N suoni le coppie sono N(N−1)/2: 16 suoni danno 120 coppie.
3. Lo scaling multidimensionale (MDS) cerca una disposizione di N punti in k dimensioni in cui le distanze euclidee riproducano il più fedelmente possibile i giudizi. Si sceglie k guardando quanto migliora l'adattamento (stress) aggiungendo dimensioni.
4. Solo dopo si interpretano gli assi, correlando le coordinate dei suoni con grandezze acustiche.

I descrittori nascono come spiegazioni a posteriori di uno spazio misurato sugli ascoltatori. Nella pipeline si fa il contrario: si parte dai descrittori e si costruisce uno spazio senza averlo misurato.

## 2.2 Grey (1977)
16 note di strumenti risintetizzate. Tre dimensioni:
- distribuzione dell'energia spettrale (brillantezza, poi misurata col centroide);
- sincronia di attacco e decadimento delle armoniche, cioè quanto lo spettro cambia nel tempo (il futuro *spectral flux*);
- energia acuta e debole durante l'attacco (rumore d'attacco, transitori).

## 2.3 Wessel (1979): lo spazio come struttura di controllo
Due dimensioni (brillantezza, "bite" dell'attacco). Tre idee:
- **controllo:** si sintetizza muovendosi nello spazio, interpolando fra timbri;
- **analogie timbriche** (Ehresman & Wessel 1978): un intervallo timbrico è un vettore, e trasporlo vuol dire tracciare un parallelogramma. McAdams & Cunibile (1992) lo confermano solo in parte: alcuni ascoltatori e alcune coppie sì, altre no;
- **segregazione:** grandi salti di brillantezza spezzano una linea in due flussi.
È il primo testo che tratta il timbro come uno spazio con distanze e direzioni sfruttabili in composizione: l'antenato diretto della proiezione dello spazio timbrico nella sala.

## 2.4 McAdams et al. (1995) e il modello CLASCAL
18 suoni sintetici. Il modello aggiunge due cose alla distanza euclidea:
- **tre dimensioni comuni:** logaritmo del tempo d'attacco, centroide spettrale, flusso spettrale (Krimphoff et al. 1994 trovano per la terza dimensione l'irregolarità spettrale, cioè quanto l'inviluppo spettrale è frastagliato);
- **specificità:** tratti propri di un suono, non condivisi dagli altri (per esempio il rilascio meccanico del clavicembalo), che lo allontanano da tutti;
- **classi latenti:** gruppi di ascoltatori che danno pesi diversi alle dimensioni. La distanza percepita non è la stessa per tutti.

## 2.5 I limiti
- **Dipendenza dal corpus.** Le dimensioni emergono da ciò che varia nel set di suoni. Cambia il set, cambiano gli assi.
- **Replicabilità.** Thoret et al. (2021) rianalizzano 17 studi dal 1977 al 2016: i risultati si replicano solo in parte. Il timbro ha correlati generali e correlati propri di ogni esperimento. Le metriche apprese sulle modulazioni spettro-temporali (una rappresentazione vicina alla corteccia uditiva) spiegano meglio dei descrittori classici.
- **Altezza fissa.** Marozeau et al. (2003): lo spazio timbrico dipende dalla fondamentale; centroide e altezza si confondono.
- **Note isolate.** Suoni tenuti e isolati, non miscele, non tessiture, non suoni che cambiano molto nel tempo.
- **Numero di dimensioni.** Due-quattro dimensioni per i limiti degli esperimenti (poche coppie, ascoltatori stanchi), non perché il timbro abbia tre dimensioni.

## 2.6 Che cosa vuol dire per "uno o molti"
- La "distanza timbrica (profili standardizzati)" del paper (§4.4) è uno spazio timbrico **ipotizzato**: distanza euclidea con pesi uguali, senza specificità, senza classi di ascoltatori.
- Tre strade per la metrica: (a) distanza pesata sui descrittori standardizzati, con pesi dichiarati come scelta; (b) embedding appresi (CLAP, Thoret 2021); (c) **un piccolo test di dissomiglianza sui suoni dell'étude** → MDS → spazio misurato per quel corpus. Con 8 suoni sono 28 coppie, circa 10 minuti per ascoltatore. La (c) costa poco e risponde al consiglio ICST sulla percezione. Permette anche di confrontare (a) e (b) con un dato percettivo.
- Proiettare uno spazio timbrico nella sala significa ridurre k dimensioni alle direzioni di una sfera, che non è uno spazio euclideo e non ha una risoluzione uniforme. Il minimo angolo udibile è di circa 1° davanti e molto maggiore di lato (Mills 1958). Una mappa che preservi le distanze deve tenerne conto (modulo 6).

## 2.7 Domande di verifica
1. Nell'MDS i descrittori vengono prima o dopo lo spazio? Che cosa cambia per la pipeline?
2. Se calcoli le distanze fra i suoni dell'étude con centroide, tempo d'attacco e flusso standardizzati e pesati allo stesso modo, che cosa dai per scontato che McAdams et al. 1995 mostrano non essere sempre vero?
3. Due coppie di suoni hanno la stessa distanza timbrica. Una è davanti, l'altra di lato. Le separeresti dello stesso angolo? Perché?

## Fonti
- Grey, J. M. (1977). Multidimensional perceptual scaling of musical timbres. *JASA* 61(5), 1270–1277.
- Wessel, D. L. (1979). Timbre space as a musical control structure. *CMJ* 3(2), 45–52. Nota: `06_bibliography/literature_notes/wessel1979.md`.
- Ehresman, D., & Wessel, D. (1978). *Perception of timbral analogies*. Rapport IRCAM 13.
- McAdams, S., & Cunibile, J.-C. (1992). Perception of timbral analogies. *Phil. Trans. R. Soc. B* 336, 383–389.
- Krimphoff, J., McAdams, S., & Winsberg, S. (1994). Caractérisation du timbre des sons complexes II. *Journal de Physique IV* 4(C5), 625–628.
- McAdams, S., Winsberg, S., Donnadieu, S., De Soete, G., & Krimphoff, J. (1995). Perceptual scaling of synthesized musical timbres: common dimensions, specificities, and latent subject classes. *Psychological Research* 58, 177–192.
- Marozeau, J., de Cheveigné, A., McAdams, S., & Winsberg, S. (2003). The dependency of timbre on fundamental frequency. *JASA* 114(5), 2946–2957.
- Thoret, E., Caramiaux, B., Depalle, P., & McAdams, S. (2021). Learning metrics on spectrotemporal modulations reveals the perception of musical instrument timbre. *Nature Human Behaviour* 5, 369–377. Codice: https://github.com/EtienneTho/musical-timbre-studies
- Mills, A. W. (1958). On the minimum audible angle. *JASA* 30(4), 237–246.

## Risposte e discussione (16 novembre)
1. **Lorenzo:** prima; i descrittori sono dedotti senza considerare lo spazio, solo dai suoni "puri"; nella pipeline i descrittori danno indicazioni sullo spazio. **Da correggere: nell'MDS i descrittori vengono dopo.** La confusione nasce dalla parola "spazio": qui "spazio timbrico" è la geometria dei giudizi di dissomiglianza, non lo spazio fisico. Ordine: giudizi → MDS → spazio → descrittori come spiegazione degli assi. La seconda parte descrive bene la pipeline, ed è proprio il punto: la pipeline mette i descrittori prima, quindi usa uno spazio timbrico ipotizzato e mai misurato. Rischio concreto: due suoni vicini nei descrittori possono sembrare lontani all'ascolto (identità, specificità), e la regola li tratterebbe come affini. Da qui la vigilanza sulle due parole: "spazio timbrico" (geometria percettiva) e "spazio" (sala, direzioni).
2. **Lorenzo:** dipende dai suoni usati; gli assi dipendono dai suoni ma anche dai test percettivi. **Vero, ma è il limite della dipendenza dal corpus (2.5) e del compito (Thoret 2021), non la risposta attesa.** Pesi uguali danno per scontato (a) che tutti gli ascoltatori pesino le dimensioni allo stesso modo, mentre le classi latenti mostrano di no; (b) che le dimensioni condivise bastino a descrivere la distanza, mentre le specificità allontanano alcuni suoni da tutti gli altri.
3. **Lorenzo:** no, perché la percezione 3D non è lineare. **Giusto nella direzione, da precisare.** La risoluzione angolare cambia con la direzione: circa 1° davanti, molto di più di lato (Mills 1958), peggio ancora in elevazione, con le confusioni davanti/dietro. Per la stessa separazione percepita la coppia di lato chiede un angolo maggiore. Formula operativa: misurare la separazione in soglie differenziali (multipli del minimo angolo udibile in quella direzione), non in gradi. La risoluzione dipende anche dallo spettro del suono (modulo 6).
