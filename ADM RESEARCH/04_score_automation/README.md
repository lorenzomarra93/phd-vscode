# 04 — Score Automation: CC11 Curve Reshaper

Trasforma le curve di automazione CC11 (Expression) esportate da Dorico da **lineari** a **logaritmiche**, in modo che crescendo e diminuendo rispecchino la percezione naturale del volume.

## Problema

Dorico esporta le forcelle di dinamica come sequenze di CC11 con interpolazione **lineare**. Fisicamente corretta, ma percettivamente piatta: l'orecchio umano percepisce il volume in modo logaritmico, quindi un crescendo lineare sembra "già forte" fin dall'inizio.

## Soluzione

Il reshaper rileva automaticamente i segmenti monotoni di CC11 (crescendo = valori in salita, diminuendo = valori in discesa) e li ridisegna con una curva logaritmica:

```
crescendo  →  logaritmica:        rapida salita iniziale, poi si appiattisce
diminuendo →  speculare (mirror): plateau iniziale, poi discesa ripida
```

I valori di start e end di ogni segmento sono **sempre preservati**, qualunque sia il range (non richiede 0→127).

## Utilizzo

```bash
python src/cc11_curve_reshaper.py --input data/midi/miofile.mid
# Output: data/midi/miofile_log.mid

# Opzioni avanzate:
python src/cc11_curve_reshaper.py \
  --input  data/midi/miofile.mid \
  --output data/output/miofile_log.mid \
  --base   10 \        # steepness della curva log (default: 10)
  --min-points 6       # segmenti più corti vengono ignorati (default: 6)
```

## Parametri

| Parametro | Default | Descrizione |
|---|---|---|
| `--base` | `10` | Base del logaritmo. Più alto = ginocchio più marcato. |
| `--min-points` | `6` | Segmenti con meno punti non vengono reshapati. |

## Struttura

```
04_score_automation/
├── src/
│   └── cc11_curve_reshaper.py   ← script principale
├── data/
│   ├── midi/                    ← file MIDI input (da Dorico)
│   └── output/                  ← file MIDI output (reshapati)
└── README.md
```
