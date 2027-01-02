---
title: "Dialog+ in Broadcasting: First Field Tests Using Deep-Learning-Based Dialogue Enhancement"
authors: "Torcoli, M.; Simon, C.; Paulus, J.; Straninger, D.; Riedel, A.; Koch, V.; Wirts, S.; Rieger, D.; Fuchs, H.; Uhle, C.; Meltzer, S.; Murtaza, A."
year: 2021
venue: "Preprint arXiv:2112.09494 (dicembre 2021). Fraunhofer IIS, WDR Köln, International Audio Laboratories Erlangen. Il nome interno del PDF è 'Torcoli_IBC2021_paper': probabilmente un contributo a IBC 2021, da verificare. doi:10.48550/arxiv.2112.09494"
citekey: torcoli2021dialog
strand: [standard, percettivo]
tags: [object-based, mixing-practice, perceptual-eval]
status: letta
pdf: "https://arxiv.org/pdf/2112.09494 (arXiv); scaricato il 2 gen 2027. 12 pagine PDF senza numeri stampati: le pagine sotto sono quelle del PDF. Testo pp. 1-11, bibliografia pp. 11-12. Testo estratto con pdftotext. Letto per intero; le figure (grafici e nuvole di parole) solo nelle didascalie."
related: ["[[simon2019mpeg]]", "[[dienstfrey2016myth]]", "[[stenzel2019limits]]", "[[MOC_standard_tecnici]]"]
---

# Torcoli et al. 2021: Dialog+, la voce separata dal mix finito

*Nota dell'agente (2 gen 2027, giro della sera, coda di riserva). Voce `da-leggere` del cap. 1, aggiunta il 26 dic 2026. Per §1.1; di lato §3.6, §3.7 e §7.3.*

**Metadati.** In `tesi.bib` un autore è "Stefan Wits"; sul PDF è "S. Wirts". Il resto corrisponde. Il testo non dice dove è uscito; il nome del file interno fa pensare a IBC 2021.

## In una frase
Riporta tre prove pubbliche (WDR e BR, settembre 2020 - aprile 2021) di Dialog+, una rete neurale che separa il dialogo dal mix stereo finito e lo rimescola con lo sfondo più basso; un sondaggio online con 2.126 persone misura il gradimento.

## Tesi / risultato centrale
L'audio a oggetti risolve il problema della voce coperta, ma gran parte del materiale esiste solo come mix finito (p. 1). Dialog+ separa dialogo e sfondo con una rete piccola (circa 370.000 parametri, p. 3). Le due parti, rimesse insieme senza modifiche, danno di nuovo il mix originale (p. 4). Lo sfondo si abbassa un poco sempre e di più quando c'è la voce (p. 4). Nel sondaggio il 68% dice di capire male il parlato in TV spesso o molto spesso; sopra i 60 anni il 90% (p. 6). L'83% apprezza la possibilità di scegliere (p. 7). Come versione preferita vince Dialog+ con il 46%, il mix originale ha il 21%, gli altri non hanno una preferenza chiara (p. 7). Chi preferisce l'originale lo trova "more natural" (p. 8). La conclusione: nessun mix unico va bene per tutti (p. 9).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto e ricontrollate con una ricerca esatta, pagina per pagina (pagine del PDF).
- "It is a complex creative task to produce atmosphere and mood with music and other background sounds in addition to the dialogue." (p. 1) → §1.1: nella TV la musica è "background" con il rumore. È la stessa gerarchia del cinema: la voce prima, il resto dopo.
- "In other words, the default dialogue level was a good average of the listeners’ preferences, but it was preferred by only a small minority once being enabled to choose." (p. 3, sulla prova BBC di Wimbledon 2011) → §1.1 e §7.3: il mix di riferimento è una media, e una media che quasi nessuno sceglie. Argomento per il tema D: l'ascolto cambia con chi ascolta, non solo con l'impianto.
- "Other dialogue separation methods are based on the assumption that speech is panned to the center of a 2-channel stereo input signal" (p. 3) → §3.6 e §3.5: la regola del dialogo al centro è così stabile che gli algoritmi la usano come ipotesi di lavoro. Va con [[dienstfrey2016myth]].
- "attenuating the background while the dialogue is not active does not improve speech intelligibility while potentially damaging mood, atmosphere, and sounds of narrative importance." (p. 4) → §3.6: anche gli ingegneri riconoscono che lo sfondo, musica compresa, porta racconto. Per questo lo abbassano solo sotto la voce.
- "This clearly indicates that having the possibility to personalize the audio mix is very well received in general, even if this does not address a personal problem or if the original mix is preferred in the end." (p. 7) → §1.1: il pubblico accetta che il mix non sia uno solo. Il dato è del 83% (p. 7).
- "In the meantime, personalization of the audio mix is once again shown to be the only way to meet the taste and needs of everyone in the audience." (p. 9) → §1.1 e §7.3, con cautela: è la tesi degli autori, che sviluppano il sistema.

## Metodo riusabile
- Lo schema del sondaggio (frequenza del problema, gradimento della scelta, versione preferita, motivi a scelta multipla più testo libero; pp. 6-8) come esempio semplice di questionario a distanza. Può servire per il §2.5 se l'ascolto dei render del portfolio si fa online.
- L'analisi dei testi liberi in quattro passi (parole chiave, raggruppamento, frequenza, nuvola di parole; p. 9): leggera, ma chiara da riportare.
- Un dato utile per chi fa ascolti a distanza: fra chi non aveva preferenze, il 51% con gli altoparlanti del portatile trovava le versioni "too similar", contro il 28% con la TV e il 29% in cuffia (p. 8). L'impianto di ascolto cambia la risposta.

## Come si collega al mio lavoro
Continua [[simon2019mpeg]]: lì l'oggetto audio nasce per separare la voce; qui la separazione si fa a posteriori, con una rete, sul mix già chiuso. In entrambi i casi la musica resta sfondo e non diventa mai oggetto. Per il §1.1 questo è un dato di contesto: l'industria spende ricerca per staccare la voce dalla musica, non per dare alla musica uno spazio proprio. Per il §3.6 l'ipotesi del parlato al centro della stereofonia (p. 3) conferma la pratica che i film del corpus mostrano. Lo studio non tocca la posizione nello spazio: lavora solo sui livelli. Sulla tolleranza fra voce e immagine c'è [[stenzel2019limits]].

## Gap / limiti (spazio che lascio io)
- Lavora solo sul livello, mai sulla posizione; l'uscita delle prove è stereo a canali (p. 4).
- Il sondaggio è volontario, online, con tre estratti per meno di quattro minuti (p. 5); i picchi di adesione seguono gli articoli sui giornali (p. 6). Nessun controllo sull'impianto d'ascolto.
- Gli autori sviluppano il sistema che valutano.
- Della seconda e terza prova (DVB e HbbTV) non ci sono risultati, solo la descrizione (pp. 4-5, 10).
- La musica non è mai trattata a parte dal rumore di fondo.

## Bibliografia utile da inseguire
- Fuchs, Tuff e Bustard 2012, "Dialogue Enhancement - technology and experiments", *EBU Technical Review* (p. 11): la prova di Wimbledon 2011.
- Ward et al. 2019, "Casualty accessible and enhanced (A&E) audio", AES 147th Convention (p. 12), e Ward 2020, tesi di dottorato a Salford (p. 12): l'importanza narrativa dei suoni non verbali. In `tesi.bib` c'è `ward2019personalization`.
- Torcoli et al. 2018, "The Adjustment/Satisfaction Test (A/ST)…", *IEEE Transactions on Broadcasting* 64: 524-538 (p. 12): un test in cui l'ascoltatore regola e poi giudica; forse utile per §2.5.
- Paulus et al. 2019, "Source separation for enabling dialogue enhancement in object-based broadcast with MPEG-H", *JAES* 67: 510-521 (p. 12).

## Note dell'agente (2 gen 2027)
Letto per intero. Dodici stringhe cercate con una ricerca esatta sul testo estratto, pagina per pagina, con gli a capo normalizzati: tutte trovate alla pagina indicata. Le citazioni della nota sono fra queste. I numeri del sondaggio sono parafrasati dalle pagine indicate. Il legame con il corpus del cap. 3 e con il tema D è mio.
