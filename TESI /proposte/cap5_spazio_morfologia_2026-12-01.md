# Capitolo 5, *Spazio e morfologia del suono*: proposta di struttura sul modello Ghisi (1 dicembre 2026)

Proposta, non decisa. Base: il paper ICST `ADM RESEARCH/09_internship/ICST Zurich/paper_spazio_timbro.md` (bozza canonica in italiano, ~17.000 parole con registro e riferimenti) e la sua versione inglese breve in `ICST Zurich/paper_latex/timbre_space_outline.tex` (6 pp.).

## 1. Che cosa fa Ghisi in un capitolo

Il capitolo 2 della sua tesi (*Towards a Corpus-Based Composition*, 46 pp.) ha sempre la stessa forma:

1. **L'idea e il lignaggio** (2.1): da dove viene il prestito musicale, la sua posizione personale, i riferimenti personali, il confronto con altre ricerche compositive.
2. **Gli strumenti di descrizione** (2.2): descrittori e tecniche, spiegati solo quanto serve alla musica.
3. **Una tecnica per un'opera** (2.3–2.8). Ogni sezione parte da un brano preciso e scende nella tecnica:
   - una nota iniziale: "queste sezioni sono state pubblicate in forma diversa in [articolo]";
   - il brano: occasione, idea, punto di partenza della scrittura;
   - un riquadro **Opere collegate** (titolo, organico, durata, prima esecuzione, link);
   - un riquadro **Estratti** con il minuto esatto e il link all'audio o al video;
   - i dati (corpus, segmentazione) e il quadro compositivo (come lo strumento entra nella scrittura), con figure dello strumento e della partitura;
   - l'uso nel brano.
4. **Una poetica** (2.4, *A poetic of concatenation*): due pagine di riflessione estetica su che cosa la tecnica cambia nel modo di comporre.

Da prendere: brano e tecnica sempre insieme, il riquadro degli estratti con il minuto, la nota sull'articolo già pubblicato, la sezione di poetica. Da non prendere: Ghisi non ha domande, metodo né verifica. Il capitolo 5 li tiene, perché il bando e la lode chiedono "rilievo scientifico".

## 2. Struttura proposta (~30 pagine, ~10.000 parole)

| § | Titolo | Pagine | Da dove viene | Stato |
|---|---|---|---|---|
| 5.0 | *Apertura*: un ascolto, due suoni che nella cupola si fondono o si separano | 1 | uno degli schizzi | da registrare |
| 5.1 | **Aprire un suono**: idea, lignaggio, riferimenti personali | 5 | paper §1, §2.1, §2.6–2.7; direzione estetica (Polidoro, Sciarrino, Rothko, Fontana); spettralismo (l'analisi che diventa scrittura dell'armonia); Varèse, Scelsi, Boulez *Répons*, Smalley | bozza nel paper |
| 5.2 | Confronto con altre ricerche compositive | 2 | paper §2.4–2.5; Normandeau, Kim-Boyle, Schumacher e Giménez-Comas, Tamonontamo (CataRT + Spat), Schacher, Bisig e Kocher | bozza nel paper |
| 5.3 | **Domande e metodo**: D1–D3, practice-led, una regola sola, registro delle decisioni, versioni regola/mano/caso | 3 | paper §3, §4.1, §4.7; `protocollo/protocollo_studio_IT.md` | scritto |
| 5.4 | **Descrivere i suoni e metterli in rapporto**: quattro descrittori, colore in comune e sincronia, affinità | 4 | paper §4.3; `analisi_modulo_somiglianza.md`; sessione colore del 18 nov | bozza + prove |
| 5.5 | **La regola**: distanza di timbro → distanza nello spazio, con il segno; stati e non traiettorie; "uno o molti" come contraddizione | 3 | paper §4.4 | scritto |
| 5.6 | **Lo strumento** *timbro e spazio*: REAPER, mappa 3D, Sensibilità e Tenuta; il materiale (sintesi modulare, strumenti Max) | 4 | `strumento_v1_2026-11-30/`, log ICST §87, §90–93; figure della pipeline | fatto, da descrivere |
| 5.7 | **Gli schizzi e lo studio**: un sotto-paragrafo per passaggio (a, b, c), ognuno con riquadro *Opera collegata* ed *Estratti* al minuto, righe del registro, confronto regola/mano/caso | 6 | `studio_dati/` | dicembre–gennaio |
| 5.8 | **Tre sale**: studio, cupola, WFS (D3) | 2 | sessioni di gennaio | gennaio |
| 5.9 | **Che cosa si è sentito**: ascolto con colleghi; dove l'analisi sbaglia (D2) | 2 | `studio_dati/ascolto/`, registro | gennaio |
| 5.10 | **Una poetica dei rapporti**: comporre con la contraddizione della regola; che cosa cambia nel modo di scrivere lo spazio | 2 | diario, registro | dopo lo studio |
| 5.11 | Limiti | 1 | paper §4.8 | bozza |

In testa al capitolo, se l'articolo esce: "I §5.3–5.6 sono pubblicati in forma diversa in Marra (2027), *Organised Sound*" (serve il permesso dell'editore e l'ok del Conservatorio, bando art. 20).

## 3. Come si passa dal paper al capitolo

- **Il paper dà circa metà del capitolo** (§5.1–5.6 e 5.11): va accorciato nelle parti di rassegna (che in parte vanno nel cap. 2) e allungato nelle parti pratiche.
- **L'altra metà nasce dallo studio** (§5.7–5.10). Per scriverla servono, a dicembre e gennaio:
  - una riga di registro per ogni decisione (`studio_dati/registro/registro_decisioni.csv`);
  - il minuto preciso di ogni momento da citare, annotato subito nel diario;
  - una cattura dello schermo dello strumento per ogni schizzo (la figura alla Ghisi);
  - il render di ogni versione (regola, mano, caso) in `studio_dati/render/`.
- Senza questi quattro elementi i riquadri *Estratti* non si possono scrivere: conviene raccoglierli mentre si compone, non dopo.

## 4. Che cosa cambia nel lavoro di oggi

Niente di nuovo da costruire. Lo schizzo (a) di dicembre diventa il primo sotto-paragrafo di §5.7: la sua prima riga di registro è anche la prima riga del capitolo.
