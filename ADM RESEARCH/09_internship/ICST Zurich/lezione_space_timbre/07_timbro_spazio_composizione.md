# Modulo 7. Timbro → spazio nella composizione: da Wessel a oggi (16 novembre 2026)

Rilettura dei precedenti con la teoria dei moduli 1–6. Per ciascuno: livello su cui lavora, che cosa decide la posizione, che cosa dice la teoria.

## 7.1 Wessel (1979): lo spazio timbrico come controllo
- Livello: il suono intero, in uno spazio timbrico misurato (MDS).
- Lo spazio fisico non c'è, ma c'è l'idea di una geometria del timbro da cui ricavare relazioni.
- Teoria: è l'unico che parte da distanze percettive misurate. Tutti i successori useranno descrittori senza misura (modulo 2).

## 7.2 Topper, Burtner & Serafin (2002): S.O.S. synthesis
- Livello: le parziali di un suono di sintesi additiva, distribuite su altoparlanti diversi.
- Descrivono il passaggio fra un suono unico e componenti separate.
- Teoria: le parziali di una serie armonica con attacco comune restano fuse anche separate nello spazio (lo spazio è indizio debole nel simultaneo); si separano quando si aggiunge una modulazione indipendente o un'asincronia (modulo 5). Il precedente più diretto di "aprire un suono", a livello di parziale.

## 7.3 Kim-Boyle (2008): spazializzazione spettrale
- Livello: i bin della FFT, mossi da boids o da una sorgente di rumore.
- Ammette che l'orecchio ricompone i bin in una figura: *"the use of a noise control source is virtually indistinguishable from the use of boids"*.
- Teoria: i bin di un suono condividono attacchi, armonicità e modulazioni, quindi il raggruppamento simultaneo vince sullo spazio. Il risultato atteso è "uno largo", non "molti": il soffitto percettivo che Kim-Boyle osserva è previsto dalla teoria. Il peggioramento sui transitori riguarda la sua tecnica (ritardi per bin che spappolano l'attacco), non il panning d'ampiezza.

## 7.4 Normandeau (2009): Timbre Spatialisation
- Livello: bande di frequenza fisse, inviate ad altoparlanti diversi.
- Premessa: lo spazio è un parametro composto, non aggiunto alla fine. Domanda aperta dichiarata: *"what the perceptual threshold regarding location angle is"*.
- Teoria: bande dello stesso suono condividono attacchi → al centro "uno largo"; fuori dal centro l'effetto di precedenza fa prevalere le bande dell'altoparlante più vicino, e ogni ascoltatore sente un missaggio diverso del suono. La soglia che chiede è proprio la domanda di "uno o molti".

## 7.5 Einbond & Schwarz (2010), Einbond (2017)
- Livello: grani di un corpus (sintesi concatenativa, CataRT).
- Posizione = valore di due descrittori (lo spazio dei descrittori proiettato sulla sala, Klangdom o WFS). Nel 2017, modelli di descrittori pianificati guidano la spazializzazione dal vivo.
- Teoria: grani in successione → raggruppamento sequenziale, dove lo spazio è indizio forte. Timbro e posizione variano insieme: **codifica ridondante**, lo spazio rinforza una separazione che il timbro già produce. Mappa di valori assoluti (descrittore → posizione), non di relazioni (distanza timbrica → separazione).

## 7.6 Schumacher & Bresson (2010): spatial sound synthesis
- Livello: dentro la sintesi (parziali, grani), con OMPrisma in OpenMusic. Lo spazio è un parametro della sintesi scritto nella composizione assistita.
- Teoria: stessi limiti di fusione di 7.2–7.3. Forza: lo spazio è scritto e ricalcolabile (vicino alla tesi allografica del paper).

## 7.7 James (2014)
- Livello: spettro distribuito nello spazio con panning a velocità audio (AEP, DBAP), controllato da forme ("sound shapes").
- Teoria: come 7.3–7.4, con il rischio "uno largo"; utile per il lessico morfologico frequenza–spazio.

## 7.8 Barrett (2002), Kendall (2010)
- Livello: oggetti sonori e scena. Barrett: le relazioni contano più delle posizioni, la separazione aumenta i suoni distinguibili. Kendall: l'analisi della scena uditiva come materiale compositivo.
- Teoria: sono i più vicini a Bregman. Descrivono le relazioni, non le rendono operative con una misura.

## 7.9 Gottfried (Carpentier et al. 2016): spatial timbre
- Freccia inversa: lo spazio produce timbro (*Fluoresce*). Il timbro nasce dalla distribuzione spaziale, con affinità scelte a orecchio.
- Teoria: modulo 1, §1.4 (HRTF, filtraggio a pettine, sala). Dove il suono si allarga o si colora invece di aprirsi, si è nel suo territorio.

## 7.10 Lynch & Sazdov (2017)
- Confronto percettivo fra tecniche di spazializzazione (avvolgimento, *engulfment*) con un metodo d'ascolto controllato. Modello di metodo, non di composizione.

## 7.11 Quadro d'insieme
| Lavoro | Livello | Che cosa decide la posizione | Esito atteso dalla teoria |
|---|---|---|---|
| Topper et al. 2002 | parziale | il compositore | uno, finché manca un indizio temporale |
| Kim-Boyle 2008 | bin FFT | boids, rumore | uno largo |
| Normandeau 2009 | banda fissa | il compositore | uno largo; diverso per ogni posto |
| Einbond & Schwarz 2010 | grano | valori dei descrittori | separazione sequenziale rinforzata |
| Schumacher & Bresson 2010 | parziale, grano | partitura (CAC) | come le parziali |
| Barrett, Kendall | oggetto, scena | il compositore, relazioni descritte | molti, se gli oggetti sono distinti |
| Gottfried | distribuzione spaziale | il compositore | timbro nuovo (spazio → timbro) |

Che cosa nessuno fa (gap del paper §2.7, rafforzato):
1. misurare la soglia uno/molti in funzione della relazione timbrica e temporale fra le parti;
2. distinguere fra allargare e aprire (coerenza);
3. usare le **relazioni** (distanza, coerenza) invece dei valori assoluti per decidere le separazioni;
4. lavorare a livello di strato morfologico (parziali/residuo, fasi d'inviluppo), fra il bin e l'oggetto intero.

## 7.12 Domande di verifica
1. Perché, secondo i moduli 5 e 6, l'orecchio ricompone i bin di Kim-Boyle sparsi nello spazio?
2. In Einbond & Schwarz timbro e posizione variano insieme. Lo spazio aggiunge informazione o la rinforza soltanto? Che cosa impareresti mettendoli in conflitto?
3. Le bande di Normandeau: al centro della sala si sente "uno", "uno largo" o "molti"? E fuori dal centro?

## Fonti
- Wessel, D. L. (1979). *CMJ* 3(2). Nota `wessel1979.md`.
- Topper, D., Burtner, M., & Serafin, S. (2002). Spatio-operational spectral (S.O.S.) synthesis. *DAFx-02*, Amburgo.
- Kim-Boyle, D. (2008). Spectral spatialization: an overview. *ICMC 2008*. Nota in `Greenwich University/note_lettura_KimBoyle_Normandeau.md`.
- Normandeau, R. (2009). Timbre spatialisation: the medium is the space. *Organised Sound* 14(3). Nota `timbre_spatialisation.md`.
- Einbond, A., & Schwarz, D. (2010). Spatializing timbre with corpus-based concatenative synthesis. *ICMC 2010*. https://hal.archives-ouvertes.fr/hal-01161253
- Einbond, A. (2017). Mapping the Klangdom live: cartographies for piano with two performers and electronics. *CMJ* 41(1). https://openaccess.city.ac.uk/id/eprint/17394/15/Einbond2017.pdf
- Schumacher, M., & Bresson, J. (2010). Spatial sound synthesis in computer-aided composition. *Organised Sound* 15(3).
- James, S. (2014). ICMC|SMC 2014, Atene, pp. 1437–1442 (metadati da correggere in Zotero).
- Barrett, N. (2002). Spatio-musical composition strategies. *Organised Sound* 7(3). Nota `barrett2002.md`.
- Kendall, G. S. (2010). Spatial perception and cognition in multichannel audio for electroacoustic music. *Organised Sound* 15(3). Nota `kendall2010.md`.
- Carpentier, T., Barrett, N., Gottfried, R., & Noisternig, M. (2016). Holophonic sound in IRCAM's concert hall. *CMJ* 40(4). Nota `carpentier2016.md`.
- Lynch, H., & Sazdov, R. (2017). A perceptual investigation into spatialization techniques used in multichannel electroacoustic music for envelopment and engulfment. *CMJ* 41(1).

## Risposte e discussione (16 novembre)
Lorenzo è passato al modulo 8 senza rispondere. Risposte attese, date in breve:
1. I bin di uno stesso suono condividono attacchi, armonicità e modulazioni, gli indizi forti del raggruppamento simultaneo; la posizione è un indizio debole nel simultaneo. Il raggruppamento prevale e il risultato è "uno largo".
2. Lo rinforza soltanto: codifica ridondante. Metterli in conflitto (suoni simili lontani, suoni diversi vicini) misura quanto pesa lo spazio da solo, cioè l'effetto che "uno o molti" vuole isolare.
3. Al centro "uno largo" (bande con attacchi comuni). Fuori dal centro l'effetto di precedenza fa prevalere le bande dell'altoparlante più vicino: il timbro cambia da posto a posto, e in qualche posto le bande lontane possono staccarsi.
