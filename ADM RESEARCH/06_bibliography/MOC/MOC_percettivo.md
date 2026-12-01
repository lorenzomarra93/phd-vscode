---
type: MOC
strand: percettivo
---

# MOC — Filone percettivo

> Psicoacustica e **valutazione percettiva** dello spazio. Nodo critico della tesi: il modello a regole è renderer-agnostic, ma la **salienza percettiva è layout-dependent**. Qui si gestisce quel caveat. Vedi memoria [[research_psychoacoustic_caveat]].

## Tesi del filone
Una posizione dichiarata nei metadati (renderer-agnostic) non equivale a una posizione *percepita*: cono di confusione, immagini fantasma e differenze di layout fanno sì che lo stesso ADM suoni diverso su sistemi diversi. La tesi deve riconoscere e, idealmente, dimostrare empiricamente questo scarto.

## Argomenti chiave e fonti
### Lo scarto renderer ⇄ percezione (dimostrabile)
- [[barry2026]] — Binaspect mostra come la stessa scena degrada/scivola tra FOA/HOA, codec, e downmix 7.1→5.1 (VBAP). **Prova empirica del caveat**, non solo affermazione. Tag `renderer-agnostic`, `binaural`.
- [[skov2026]] — conferma sul campo: *"immersive formats are not directly portable, must be re-composed per system"*.

### Fondamenti psicoacustici
- Blauert *Spatial Hearing* (in `06.2` e `08`); Ratliff BBC RD 1974/38 (phantom imaging, in `08_paper_i3da_2026/bibliography PAPER I3DA/1974-38.pdf`).
- Rumsey (scene-based spatial quality); Berg & Rumsey; Conetta et al. → terminologia e metodi di valutazione.

### Protocolli di valutazione percettiva
- [[garcia2026]] — triangolazione self-report + fisiologia (HRV/Polar H10) + movimento (OpenPose). Template se vorrò validare il mio sistema. Tag `perceptual-eval`.
- [[fraisse2022]] — bed HOA registrato + suoni aggiunti auralizzati (EVERTims), stanza tarata a orecchio da esperti e scelta con panel N=12; la stanza si sente solo sui transitori. Template per Salento e per il livello 2-3 della validazione. Tag `perceptual-eval`.

## Come si collega agli altri filoni
- Vincola la realizzabilità di [[MOC_filone_compositivo]].
- Limita le conclusioni di [[MOC_filone_analitico]] (channel-based ≠ percepito).
- Dipende dai renderer in [[MOC_standard_tecnici]].

## Buchi da colmare
- Manca un test percettivo che misuri **quanto** la mia spazializzazione a regole sopravvive al cambio di renderer/layout. Candidato esperimento (Binaspect + protocollo EMORSION).
