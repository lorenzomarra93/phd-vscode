# Stato della ricerca

Aggiornato: 2026-06-10

## Anno 1 (sintesi dal report annuale 2025, redatto ~dicembre 2025)

### Ricerca tecnica
- **Pipeline Python di analisi ADM/Dolby Atmos** (5 moduli): parsing AXML → sincronizzazione audio/metadati su griglia 10ms → estrazione feature (descrittori spaziali per-object e globali + descrittori spettrali MFCC/centroid/contrast/flatness) → matrici di correlazione → dashboard Streamlit.
- **Validazione object vs bed**: traiettoria lineare precisa dai metadati object, rumore e deviazioni dall'analisi channel-based (r=0.997, RMSE=0.066 sul test sinusoidale). [Complemento percettivo: Reichman, Immersive Sound Vol. II Ch. 22]
- **Indici spazio-spettro** proposti (es. Indice di Immersività: entropia spaziale + varianza spettrale + densità di movimento). Formalizzazione e validazione = obiettivo anno 2.

### Quadro teorico
- **Teoria TSF (Timbro-Spazio-Forma)**: la relazione dinamica timbro-spazio come generatore primario della forma. Ogni decisione compositiva considera simultaneamente cosa (timbro), dove (spazio), come evolve (forma).
- Bibliografia: 100+ articoli categorizzati. Riferimenti portanti: Smalley (spectromorphology), Vande Gorne, Kerins (Beyond Dolby Stereo, mixaggio screen-centric), Idrovo Zambrano (Immersive Continuity, Cuarón), **Dobos 2024** (spazio come elemento compositivo primario, decisioni spaziali in fase concettuale — validazione teorica diretta), Ligeti/spettralismo (lo spazio interno del suono come matrice formale).
- **Gap identificato**: manca letteratura che tratti lo spazio come parametro generativo della forma nella fase di scrittura, non come effetto di post-produzione.

### Ricerca artistica
- **Book of Waters**: performance site-specific (Bagni di Mario, Bologna; 4 voci + elettronica, sistema quadrifonico, IR del luogo) + installazione con videomapping e 5.1. ArtCity Bologna, eseguita febbraio 2026.

## Anno 2 — stato attuale (giugno 2026)

### Pubblicazioni
| Lavoro | Stato | Capitolo tesi previsto |
|---|---|---|
| Paper I3DA (score-driven spatial automation, CRE) | under review (deadline camera-ready 2026-06-01) | Cap. 3 |
| Paper ISMIR | submitted | Cap. 3/4 |
| Paper research-creation (opera con pipeline) | da fare | Cap. 5 |
| Estensione tecnica o studio percettivo | da decidere | Cap. 4 (+6) |

### Filoni attivi
- **CRE / score-driven** (filone compositivo, NON il tema principale): framework a tre livelli L1/L2/L3, pipeline chroma+dinamica+registro → ADM. Vedi `../../research_framework/` e memoria di progetto.
- **Analisi ADM** (filone analitico): prossimo passo = casi di studio su colonne sonore con uso consapevole dello spazio (obiettivo anno 2 dal report).
- **Letteratura**: studiato Immersive Sound Vol. II (vedi `../01_letteratura/immersive_sound_vol2.md`).

### Periodo estero
- **ZHdK (Zurigo)**: visiting previsto ott 2026 – mar 2027 (ICST: Spat, HOA, Immersive Arts Space).
- **Greenwich (SOUND/IMAGE)**: risposta positiva Knight-Hill 2026-06-09, meeting 17 giugno; Dr. Emma Margetson (spatial composition) coinvolta.
- Guildhall: mail esplorativa inviata (Barbara De Biasi, film music).

### Decisioni aperte (da direzione_ricerca.md, 2026-06-08)
1. Quale opera comporre con la pipeline e per quale dispositivo/sala (determina Cap. 5).
2. Quale estensione tecnica: feature aggiuntiva / studio percettivo renderer / confronto fra renderer.
3. Forma tesi: ibrido monografia+portfolio (da confermare con Biscarini/Pellegrin).
4. Lingua della tesi: italiano o inglese.

### Nota di coerenza interna
Il report anno 1 inquadra la ricerca su **TSF / musica per film / metadati (analisi+composizione)**; la nota strategica del 2026-06-08 è centrata sul CRE. Le due visioni vanno riconciliate nella tesi: il CRE è lo strumento del lato compositivo, la pipeline ADM lo strumento del lato analitico, la TSF la cornice che li tiene insieme con il cinema come contesto primario.
