---
title: "From Spatialization to Spatial Structure: A Spatial Grammar for Electroacoustic Composition"
authors: "Pavia, Marcela"
year: 2026
venue: "Atti di SMC 2026 (23rd Sound and Music Computing Conference, Zagabria, 5-7 nov 2026), pp. 121-126; deposito Zenodo, DOI 10.5281/zenodo.24022546"
citekey: pavia2026from
strand: [compositivo, standard]
tags: [renderer-agnostic, spatialization-tools, rules-as-composition]
status: letto
pdf: "accesso aperto (CC BY): https://zenodo.org/records/24022547 (file Paper_88.pdf, 6 pp., numerate 121-126). Letto per intero l'8 dic 2026."
related: ["[[utz2023]]", "[[sciarrino_figure]]", "[[smalley1997]]", "[[smalley2007]]", "[[kendall2010]]", "[[MOC_filone_compositivo]]", "[[MOC_standard_tecnici]]", "[[redfern2023]]"]
---

# Pavia 2026, una grammatica spaziale separata dalla resa

*Nota dell'agente (8 dic 2026, giro del pomeriggio). Serve a valutare la proposta delle funzioni di forma (ICST §122, `09_internship/ICST Zurich/funzioni_di_forma_sciarrino_2026-12-07.md`), che resta una proposta e non una decisione. Le pagine sono quelle stampate negli atti (121-126).*

**Stato del testo.** Non è un preprint libero. Zenodo lo registra come "Conference paper" con parola chiave Sound and Music Computing e luogo Zagabria. Le date coincidono con SMC 2026 (5-7 nov 2026, deposito del 7 nov) e la numerazione 121-126 è quella degli atti. SMC accetta i lavori dopo una selezione. Però il deposito non dice come è stato revisionato, e resta un articolo breve di convegno (6 pagine), non un articolo di rivista. Piccola incoerenza: il PDF dice CC BY 3.0, la scheda Zenodo CC BY 4.0.

## In una frase
Pavia propone una "Spatial Grammar" a quattro livelli (parametrico, gestuale, funzionale, sintattico) per descrivere le strutture spaziali di un brano senza legarle al sistema di resa, e la prova sul proprio brano *Risonanze*, nato in Wave Field Synthesis e portato su otto canali.

## Tesi / risultato centrale
Il problema è la portabilità: un brano composto dentro un sistema (qui WFS Collider) si traduce male in un altro (VBAP su otto altoparlanti). La risposta è spostare la cosa da conservare. Nella traduzione "the objective is not to preserve the exact realization at the parametric level, but the structural organizations that these parameters generate across the higher levels of the grammar" (p. 125). La domanda centrale non è se un parametro spaziale c'è, "but when a parametric transformation acquires structural relevance within the musical discourse" (p. 123). Lo strumento presentato però traduce solo traiettorie: da .wfspath a CSV, poi script Lua in REAPER (p. 125, fig. 3).

## I quattro livelli (fig. 2, p. 123)
- **Parametrico.** Indizi dell'oggetto: posizione, moto, larghezza, diffusione (quanto sono netti i bordi). Indizi del campo: estensione, inclusione, avvolgimento. L'inclusione è definita come "enclosure (whether the listener is inside it or facing it)" (p. 123).
- **Gestuale.** Variazioni raggruppate in unità percettive. Un gesto è un evento "delimited in time on both sides" (p. 123): una traiettoria, un'espansione o contrazione, un riorientamento improvviso. Il punto nuovo: il gesto non è solo il risultato della struttura, "Gesture is thus both emergent and generative" (p. 123).
- **Funzionale.** Tre domini (p. 124): fusione spaziale (integrazione ↔ esternalizzazione), organizzazione del campo (unità ↔ pluralità: il campo "may be perceived either as a unified configuration or as a plural spatial structure"), scala del campo, che "concerns the expansion or contraction of the field itself".
- **Sintattico.** L'organizzazione nel tempo: "Spatial syntax may involve processes such as permanence, modulation, discontinuity, or overlap (temporal superposition) of spatial configurations" (p. 124), a scale diverse, dal gesto breve all'opera intera.

I livelli "are analytical categories rather than perceptual stages, and they operate as an interdependent system rather than as a strict hierarchy" (p. 123). E non sono ricette: "Rather than prescribing compositional procedures, the four levels provide criteria for evaluating how spatial operations acquire structural relevance" (p. 123).

## Cosa citare (e dove nella mia tesi)
- **Il criterio di rilevanza.** "A spatial decision becomes compositionally relevant when a parametric transformation affects gestural salience, functional or syntactic organization within the sound-space field" (p. 123). → §5.3: la regola 1 (distanza di timbro → distanza nello spazio) è un'operazione parametrica. Secondo questo criterio conta solo se cambia un gesto, una funzione o la sintassi. È la stessa diagnosi di Lorenzo del 7 dicembre (il plugin "sa solo respirare").
- **Primo piano e sfondo sono una funzione, non un parametro.** "distance is a parametric cue, whereas the relation it helps to establish is functional" (p. 124). → §4.7 (dalla posizione al rapporto) e §5.3. Si lega anche al rapporto figura/sfondo di [[redfern2023]] per il cap. 3.
- **Conservare la struttura, non le posizioni.** La citazione di p. 125 sopra, più l'esempio di *Risonanze*: le traiettorie divergono e la scena passa da una configurazione integrata e unitaria a una "more externalized and plural one" (p. 125). Le traiettorie degli otto canali sono diverse da quelle WFS, ma la funzione resta. → §5.8 (D3: i rapporti reggono il cambio di sala meglio delle posizioni) e tema D. Attenzione: per Pavia è un'affermazione del compositore, non una misura (vedi limiti).
- **Le traiettorie sono una sola realizzazione possibile.** Sono la forma più diffusa, "but they constitute only one possible realization of broader compositional spatial structures" (p. 124). → §2.1, per mettere in prospettiva la tradizione delle traiettorie.
- **Lo spazio che trasforma il suono.** Fig. 1 (p. 122): nel modello tradizionale la spazializzazione viene dopo l'elaborazione del suono; nel modello proposto i parametri spaziali guidano la trasformazione del suono. → cap. 6 (Dallo spazio al suono): è la direzione opposta del cap. 5 e un precedente diretto per il cap. 6.
- **Il gesto genera.** "spatial gestures can themselves influence the formation of functional and syntactic organization" (p. 123). → §5.4, vedi sotto (little bang).

## Per le funzioni di forma (ICST §122)
*Proposta, non decisione. Confronto fra la grammatica di Pavia e lo strato di funzioni di forma sopra la regola 1.*

**L'architettura è la stessa.** La proposta mette la regola 1 sotto (distanze relative) e le funzioni di forma sopra (dove sta il gruppo, quanto è aperto, la quota, chi orbita attorno a chi). In Pavia la regola 1 starebbe al livello parametrico e le funzioni di forma fra il gestuale, il funzionale e il sintattico. Pavia dà quindi un lessico già pubblicato per dire che lo strato nuovo non è un'altra regola di posizione, ma un livello diverso. Pavia avverte però che i livelli non sono una gerarchia rigida (p. 123): anche nella proposta la funzione di forma deve poter cambiare la regola sotto, non solo stare sopra.

**La diagnosi del 7 dicembre si legge nei tre domini funzionali.** Il plugin oggi allarga e stringe il gruppo attorno al baricentro. In termini di Pavia agisce su un solo dominio, la scala del campo (p. 124). Gli altri due restano vuoti. L'unità ↔ pluralità è proprio la domanda "uno o molti" (§5.3). L'integrazione ↔ esternalizzazione è quello che la proposta chiede alla finestra (un suono che arriva da un altro spazio, più lontano e con più riverbero). Una prima verifica utile per ogni funzione: su quale dei tre domini agisce?

| Funzione (proposta) | Livello in Pavia | Dominio o processo |
|---|---|---|
| F-A accumulazione | funzionale + sintattico | pluralità che cresce; modulazione |
| F-M moltiplicazione | funzionale + sintattico | unità (figura regolare); permanenza o modulazione lenta |
| F-B little bang | gestuale | gesto delimitato che genera ("emergent and generative", p. 123) |
| F-G trasformazione | funzionale + sintattico | da pluralità a unità; modulazione |
| F-F finestra | funzionale + sintattico | esternalizzazione; discontinuità o sovrapposizione |

La tabella è mia, non di Pavia: lei non parla di Sciarrino.

**Little bang (F-B).** Il gesto "emergent and generative" (p. 123) è la descrizione più vicina al little bang di Utz, che innesca un processo formale ([[utz2023]], [4.4]). Conferma l'ordine della proposta (F-B per prima): è un gesto delimitato nel tempo, quindi si riconosce e si ascolta, e può far partire una funzione più lunga.

**Finestra (F-F): discontinuità o sovrapposizione.** La sintassi di Pavia separa la discontinuità dalla sovrapposizione ("overlap (temporal superposition)", p. 124). È la stessa differenza emersa da Utz: per Utz la finestra è prima un'interruzione che blocca uno sviluppo; nella proposta è un estraneo che arriva sopra il gruppo. Con Pavia le due letture diventano due operazioni sintattiche distinte, da provare separatamente negli schizzi.

**Processi e rotture.** I quattro processi sintattici si dividono in due come le figure in Utz: permanenza e modulazione sono continui, discontinuità è una rottura, sovrapposizione sta in mezzo. È una conferma indipendente della divisione in due strati (processo di fondo + eventi di rottura) suggerita nella nota su Utz.

**Che cosa Pavia non dà.** Nessuna regola che dica quando una funzione parte, né una misura dei domini funzionali. La proposta ha già un innesco (*w*, attacchi, densità). Questo è il contributo che Pavia non copre: ricavare la funzione dai descrittori del suono invece di sceglierla a mano.

## Metodo riusabile
Il criterio di p. 123 come domanda di controllo per il registro delle decisioni (§5.5): per ogni scelta spaziale, scrivere quale livello tocca (gesto, funzione, sintassi). Se non ne tocca nessuno, è solo parametrica. La traduzione via rappresentazione intermedia (CSV + script in REAPER, p. 125) è vicina alla pipeline di Lorenzo. La differenza: Pavia esporta traiettorie, la tesi lavora con ADM, che è già uno strato indipendente dalla resa.

## Come si collega al mio lavoro
È il riferimento più vicino, fra gli atti recenti, alla separazione fra struttura spaziale e resa che la tesi cerca con ADM e con le regole indipendenti dall'impianto (tema D, [[MOC_standard_tecnici]]). Si appoggia a Smalley ([[smalley1997]], [[smalley2007]]) e Kendall per la percezione, come il cap. 5 ([[MOC_filone_compositivo]]). Per §2.1 serve come voce attuale accanto a Smalley: dallo spazio come resa allo spazio come struttura. Il tag `rules-as-composition` vale per l'uso che ne faccio io: Pavia propone criteri di valutazione, non regole.

## Gap / limiti (spazio che lascio io)
- **Nessuna verifica d'ascolto.** Lo dice lei: la traduzione "is evaluated primarily through compositional use, by assessing whether the translated structures preserve their functional role within the musical form rather than by measuring perceptual equivalence between rendering systems" (p. 125). Che la funzione resti uguale fra WFS e otto canali è un giudizio dell'autrice su un solo brano suo.
- **La grammatica è più ricca dello strumento.** Lo strumento traduce solo traiettorie, cioè un parametro. Le funzioni, che secondo lei sono ciò che va conservato, non hanno una rappresentazione nei dati. Uno strato di funzioni di forma calcolate e scritte nei metadati sarebbe proprio la rappresentazione intermedia al livello funzionale che manca.
- **Nessuna definizione operativa.** Integrazione, pluralità, scala del campo non sono misurate. Niente quota, niente timbro come innesco (il timbro compare solo come parametro con cui le funzioni possono interagire, p. 124).
- **Niente ADM né audio a oggetti.** Non cita gli standard che già separano la scena dalla resa. Bibliografia breve (13 voci).

## Bibliografia utile da inseguire
Brümmer 2017, "Composition and perception in spatial audio", *Computer Music Journal* 41(1), pp. 46-60 (la distinzione fra spazializzazione e spazio come parametro, base di tutto l'articolo). Kang 2023, "Artistic approach to the WFS system", *Musica/Tecnologia* 17, pp. 27-45 (WFS Collider e strutture funzionali annidate). McGee 2015, "Spatial modulation synthesis", ICMC (lo spazio che trasforma il suono, per il cap. 6). Di Liscia e Calcagno 2014, metodo di analisi della spazialità nella musica elettroacustica (atti del I Congreso Internacional de Artes, pp. 579-595). Kröpfl 1997, analisi della musica elettroacustica per accenti percettivi (Bourges, pp. 322-327). Harley 1994, tesi McGill su spazio e spazializzazione.
