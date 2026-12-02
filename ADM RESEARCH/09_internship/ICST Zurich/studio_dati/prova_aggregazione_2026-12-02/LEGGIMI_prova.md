# Prova aggregazione / separazione (2 dicembre 2026)

> **Superata il 2 dicembre 2026 dalla prova P1** (`../prova_P1_2026-12-02/`, ICST_Zurich §105): disposizioni fisse C0 / A / X al posto di regola ± e caso. Questa cartella resta come archivio del primo disegno.

Domanda: con una qualità alla volta, la regola fa sentire i suoni simili insieme (regola +0,8) o separati (regola −0,8), più del caso? Proposta in ICST_Zurich §97, preparazione in §100.

## Disegno

- 4 qualità (brillantezza, rumorosità, attacco, densità) × 4 versioni (regola+, regola−, caso+, caso−) = 16 versioni da 30 s.
- 4 tracce per qualità. Cambia solo quella qualità; le altre restano uguali su tutte le tracce.
- Tre fasi di 10 s; le coppie si scambiano: **A** 1+2 alte, 3+4 basse; **B** 1+3 alte, 2+4 basse; **C** 1+4 alte, 2+3 basse.
- **Alto e basso nelle categorie estreme** (sotto 1/3 e sopra 2/3 nel riquadro *Sorgente selezionata*). Con un solo livello di scarto la regola avvicina anche le coppie diverse (simulato).
- Base: 4 sorgenti ferme ai vertici di un quadrato (X, Y = ±0,5, quota 0), uguale per tutte le versioni.
- Valori del pannello (protocollo): Forza 0,6; Transizione 300 ms; Sensibilità 0,75; Tenuta 2000 ms; X brillantezza, Y rumorosità, Z densità (**Z attacco per la prova sull'attacco**); Categorie sì; brillantezza riferita; Solo l'angolo no.

## Materiale

**Riserva sintetica, già pronta:** `../../suoni_prova/prova_aggregazione/<qualità>/` (4 WAV + `parametri.csv`), da `pipeline/genera_prova_aggregazione.py`. Simulata il 2 dic: le coppie e i cambi di fase vengono riconosciuti per tutte e quattro le qualità.

**Modulare (se lo registri oggi).** Note ripetute a clock, altezze fisse per traccia (per esempio 110, 165, 220, 330 Hz), stem mono asciutti, 30 s, cambio di coppia a 10 e 20 s. Una manopola per prova:

| Qualità | Comando | Basso | Alto | Le altre ferme a |
|---|---|---|---|---|
| brillantezza | filtro (+ forma d'onda) | filtro chiuso, ~3 armoniche | filtro aperto **e** onda a impulso stretto o risonanza: un dente di sega aperto da solo misura solo ~0,5 (categoria media) | rumore 0, attacco ~30 ms, 2 note/s |
| rumorosità | miscela rumore | solo oscillatore | quasi solo rumore, filtrato come l'oscillatore | filtro a metà, attacco ~30 ms, 2 note/s |
| attacco | inviluppo | salita ~200 ms | salita ~2 ms | filtro a metà, rumore 0, 2 note/s |
| densità | clock | 1 nota ogni 2 s | 8 note/s | filtro a metà, rumore 0, attacco ~30 ms |

Annota i valori dei comandi per traccia e fase (come `parametri.csv`).

## Passi in REAPER

1. Apri il pannello v1.2 nel REAPER vero (prima volta) e imposta i valori sopra.
2. Base: le 4 sorgenti dell'encoder sui vertici del quadrato, senza automazione.
3. Per ogni qualità: 4 tracce, selezione temporale 0–30 s, tracce selezionate.
   - **regola+**: Regola +0,8, Applica, `timbro_spazio.lua` → render.
   - **caso+**: stessi valori, `timbro_spazio_caso.lua` → render.
   - **regola−**: Regola −0,8, `timbro_spazio.lua` → render.
   - **caso−**: stessi valori, `timbro_spazio_caso.lua` → render.
   - `timbro_spazio_ripristina.lua` prima di passare alla qualità successiva.
4. Render del bus ambisonico, stesso ordine e stesso volume per tutte, con il **nome in codice** di `chiave_SEGRETA.csv` in `render/` (es. `render/KQD.wav`). Il seme del caso è nel registro dello strumento (colonna versione).
5. La console dice accordo e scarto: annota nel `registro_decisioni.csv` dello studio una riga per versione.

## Ascolto

- Ordine in `ordine_ascolto.csv` (solo codici). Scheda: `ascolto/scheda_ascolto.csv`.
- Dal centro dello studio, prima di aprire la chiave: quanti suoni senti, quali gruppi, se i gruppi cambiano, rapporto con/contro/senza, descrizione.
- Poi apri `chiave_SEGRETA.csv` e confronta.

## Cosa aspettarsi (dalla simulazione)

- Accordo medio: base ~+0,06, regola+ ~+0,35, regola− ~−0,15, caso ~+0,06. Il caso ha lo stesso scarto della regola, sorgente per sorgente.
- I gruppi cambiano con **fino a 2 s di ritardo** sul cambio di fase: la Tenuta (2000 ms) raggruppa i cambi su una griglia di 2 s.
- La densità si misura su 3 s: ai cambi di fase per 2–4 s i gruppi si mescolano (3+1, 2+1+1).
