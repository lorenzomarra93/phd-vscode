---
title: "Projetando o espectro do som no espaço: imagens-movimento de parciais e grãos sonoros"
authors: "Rossetti, D."
year: 2020
venue: "Revista Orfeu 5(1): 571–594 (set. 2020), DOI 10.5965/2525530405012020571"
citekey: rossetti2020projetando
strand: [compositivo]
tags: [spatialization-tools, spectral-descriptors]
status: letto
pdf: "copia aperta su periodicos.udesc.br: https://periodicos.udesc.br/index.php/orfeu/article/download/17084/12199. 24 pagine, numerate come nella rivista (pp. 571–594; testo fino a p. 591, poi bibliografia). Le tabelle 1 e 2 sono immagini: non ne riporto i valori. Letto per intero il 12 dic 2026."
related: ["[[timbre_spatialisation]]", "[[normandeau2009_annotazioni]]", "[[truax1998]]", "[[topper2002]]", "[[roads2001]]", "[[verfaille2006]]", "[[MOC_filone_compositivo]]"]
---

# Rossetti 2020, lo spettro del suono proiettato nello spazio

*Nota del giro del mattino, 12 dic 2026. Letto per intero (pp. 571–594, PDF aperto della rivista). Voce `da-leggere` di `tesi.bib`, cap. 5. Cercavo come l'autore decide la posizione di ogni parziale e di ogni grano, e se parla di fusione e separazione.*

## In una frase
Rossetti costruisce in Max/MSP due strumenti e poi un patch unico che dividono un suono in otto bande (parziali di una sintesi FM, oppure bande di un suono registrato) e le mandano in otto punti dello spazio in ambisonia di terzo ordine 2D; nel secondo strumento la sintesi granulare avviene dentro il dominio HOA, fra codifica e decodifica. Con il patch compone il pezzo *Imagens transdutivas* (8 canali).

## Tesi / risultato centrale
Proiettare lo spettro nello spazio apre il suono e ne mostra i dettagli interni: "Essa abertura para o conteúdo microtemporal do som seria uma das grandes vantagens da projeção do espectro do som no espaço" (p. 589). L'articolo è una proposta di compositore. Non c'è nessuna prova d'ascolto: le osservazioni percettive sono empiriche, fatte all'ascolto (p. 579). Uno studio sul moto percepito dei grani esiste, ma i risultati stanno in un altro articolo (Rossetti e Manzolli 2020, in stampa; nota 8, pp. 584–585).

## Struttura e contenuti (con le pagine)
- **Rassegna storica** (pp. 574–575). Breve e nota: Tallis, Berlioz, *Gesang der Jünglinge*, Padiglione Philips, Polytopes, *Gruppen*, *Terretektorh*; "Musik im Raum" di Stockhausen; Emmanuel Nunes e il legame fra ritmo e punti di spazializzazione. Poi i precedenti diretti (p. 575): Wakefield 2006, la libreria HOA di Paris 8 (Sèdes, Guillot, Paris 2014), Torchia e Lippe 2004, Normandeau 2009, Garavaglia 2016, Lyon 2019. Non cita Kim-Boyle, Truax 1998 né Topper et al. 2002.
- **Ambisonics** (pp. 576–577). Spiegazione divulgativa delle armoniche circolari e sferiche. Ordine 3 in 2D: 7 armoniche, almeno 7 altoparlanti. Usa solo questo caso (p. 576).
- **Due paradigmi** (pp. 577–579). Ondulatorio (continuo: parziali, sintesi additiva, AM, FM) e granulare (discontinuo: Gabor, Xenakis, Roads, micromontaggio). Per l'autore sono complementari, non opposti (pp. 582, 590).
- **Strumento 1, FM e spazializzazione dello spettro** (pp. 579–582). Una sintesi FM inarmonica (fondamentale a 51,91 Hz, due modulanti) passa per `el.splitspec~` (libreria Lyon/Potpourri) e si divide in 8 bande. Ogni banda ha il suo fader; `fiddle~` ne stima l'altezza. Le 8 bande diventano 8 sorgenti, codificate con `spat5.hoa.encoder~` (SPAT) e decodificate su 8 canali (pp. 580–581). Le sorgenti restano ferme in questo esempio (p. 582).
- **Strumento 2, grani dentro l'HOA** (pp. 582–585). Il suono d'ingresso (un growl di tuba) si divide in 8 bande; ogni banda è una sorgente. Poi, fra codificatore e decodificatore, sette granulatori lavorano ognuno su un'armonica circolare. Dall'ordine 0 all'ordine 3 la grandezza del grano e il ritardo calano, il feedback e la rarefazione crescono (pp. 583–584). Granulare prima della codifica dà invece una sorgente puntiforme che si può muovere (p. 584).
- **Il patch di *Imagens transdutivas*** (pp. 585–587). Cinque moduli. Posizioni e traiettorie si scrivono in una "partitura numerica" (coordinate X e Y iniziali e finali, durata in ms, rette o curve) e si lanciano da tastiera (p. 586). Quattro granulatori puntiformi; un modulo che divide ogni granulatore in 2 bande (8 in tutto); la FM divisa in 4 bande (sorgenti 5–8) (pp. 586–587).
- **Il pezzo** (pp. 587–588). Sei sezioni, descritte con il grafico "volume" (centroide, spread spettrale, loudness a colori; Rossetti e Manzolli 2019). Nella sezione 6 lo spettro dei granulatori si divide in otto punti che si muovono dal centro verso i bordi (p. 588).
- **Teoria** (pp. 589–590). Deleuze e Bergson: immagine-movimento, "blocchi di spazio-tempo"; Simondon per la trasduzione. Anche le frequenze separate dalla FFT appartengono al microtempo (p. 589).

## Come decide la posizione di ogni parziale
Il criterio non è acustico. Le bande non vanno nello spazio secondo la loro frequenza, la loro ampiezza o un caso: il compositore le colloca a mano con `ambmonitor`, oppure con la partitura numerica. Nell'esempio di base la disposizione è solo geometrica: "No exemplo da Fig. 1, as posições das oito fontes sonoras foram definidas de maneira equidistante, no limite da área do círculo." (p. 580). Il testo non dice con quale regola `el.splitspec~` taglia lo spettro in 8 bande. Per i grani dentro l'HOA il criterio è un altro: i parametri cambiano con l'ordine dell'armonica, non con la direzione; il moto che si sente nasce da questo e non da una traiettoria (p. 584).

## Fusione e separazione
- In mono o stereo i parziali si schiacciano: "quando o mesmo som gerado pela síntese concentra-se em um ou dois canais (mono ou stereo), os parciais desse som se comprimem em uma imagem frontal" (p. 579).
- Nello spazio a 360° si sentono insieme le parti e il tutto: "Por meio dessa imagem pode-se distinguir com mais clareza as qualidades sonoras dos parciais individualmente (altura, intensidade, rugosidade etc.), além da imagem totalizante do timbre produzido pela síntese que ressoa no espaço da sala de difusão." (p. 579). L'autore non spiega quando prevale la separazione e quando la fusione.
- Per i quattro granulatori puntiformi conta invece la fusione: "a possibilidade de imersão sonora pelo ouvinte se dá pela fusão da sonoridade das quatro fontes, e não por sua percepção individual." (p. 586).
- I grani in HOA danno un campo diffuso senza sorgente localizzabile: "Essa perceção de movimentação não ocorre por uma programação de movimento das fontes pontuais, mas, sim, pela percepção das diferenças de amplitude e bandas de frequência dos grãos produzidos criando um campo sonoro difuso com muitas reflexões, no qual não se tem a definição da localização da fonte sonora original." (p. 584). Nella nota 8 afferma, senza dati, che a un ordine ambisonico più alto corrisponde un moto dei grani più percepibile (p. 585).

## Cosa citare (e dove nella mia tesi)
- I parziali "se comprimem em uma imagem frontal" in mono o stereo (p. 579) → §5.1: il motivo compositivo per aprire lo spettro nello spazio.
- Parti distinte e "imagem totalizante do timbre" insieme (p. 579) → §5.1: la doppia percezione che il filone delle tessiture cerca. Utile accanto a Normandeau 2009.
- Le otto sorgenti "equidistante" sul cerchio (p. 580) → §5.4: un esempio chiaro di posizione decisa a mano, non dal suono.
- Il moto dei grani senza traiettoria programmata (p. 584) → §5.1: una seconda via, in cui lo spazio nasce dentro il dominio HOA.
- "o espectro do som se apropria do espaço amplificando as suas propriedades intrínsecas" (p. 590) → §5.1: formula sintetica della tesi dell'autore.

## Metodo riusabile
L'idea di granulare ogni armonica circolare con parametri diversi (p. 583) è un modo semplice di avere uno spazio diffuso e mobile senza traiettorie. La partitura numerica di posizioni e moti (p. 586) è un formato di scrittura dello spazio vicino alle mie liste di eventi. Il grafico "volume" (p. 588) è un altro modo di leggere la forma con i descrittori.

## Come si collega al mio lavoro
Appartiene al filone di [[MOC_filone_compositivo]] che compone lo spazio dentro il suono: [[timbre_spatialisation]] (Normandeau 2009, che Rossetti cita), [[truax1998]], [[topper2002]], la granulazione di [[roads2001]]. Come Topper et al. manda parti di spettro in otto altoparlanti, ma in HOA e con un patch pensato per il concerto.

*Lettura dell'agente.* Per §5.4 il contrasto con *timbro e spazio* è netto. Rossetti divide un solo suono e mette le parti dove vuole il compositore: la frequenza o il timbro della banda non decidono il posto. Lo strumento di Lorenzo fa il contrario su un altro piano: prende suoni diversi e ricava la loro distanza nello spazio dalla loro distanza di timbro. In Rossetti la regola è la mano del compositore; nello strumento di Lorenzo la regola viene dal suono. Si può dire così in una frase: Rossetti apre un timbro nello spazio, *timbro e spazio* mette in spazio le relazioni fra timbri.

*Lettura dell'agente.* La sua osservazione sulla compressione frontale (p. 579) è utile anche al contrario: se lo spazio separa i parziali, allora la vicinanza nello spazio favorisce la fusione. È la stessa logica che *timbro e spazio* usa fra suoni interi.

## Gap / limiti (spazio che lascio io)
Nessuna prova d'ascolto in questo articolo; le affermazioni percettive sono empiriche. Nessun criterio sonoro per la posizione delle bande, e il taglio in 8 bande non è spiegato. Solo 2D, ordine 3, 8 canali. Tratta un suono alla volta: manca il rapporto fra suoni diversi. La rassegna storica è generica e salta il filone anglofono delle tessiture (Kim-Boyle, Truax, Topper). Nessun discorso su audio a oggetti o metadati.

## Bibliografia utile da inseguire
Rossetti e Manzolli 2020 (in stampa allora), lo studio percettivo sul moto dei grani in HOA (nota 8, p. 584); Torchia e Lippe 2004, NIME, distribuzione spaziale con elaborazione in frequenza; Garavaglia 2016, *Computer Music Journal* 40(4), "granular spatialization" nel Cube; Lyon 2019, ICMC, "Multichannel Sound Design"; Wakefield 2006, ICMC, ambisonia di terzo ordine per Max; Sèdes, Guillot, Paris 2014, libreria HOA; Rossetti e Manzolli 2019, il grafico "volume".

## Per la tesi
- §5.1: compressione frontale e doppia immagine, parti e tutto (p. 579); i grani in HOA come spazio senza traiettoria (p. 584); la formula finale (p. 590).
- §5.4: la posizione decisa a mano, equidistante (p. 580), come contrasto con la distanza ricavata dal timbro.
