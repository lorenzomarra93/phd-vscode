# Animator: formato dei file di scena XML

Ricavato dal codice al tag 4.0.0: `Encoder/Source/TimelineModel.h` (`toXml`, `fromXml`, `writeClipBase`, `readClipBase`) e `Encoder/Source/AnimatorMainView.cpp` (`importScene`, `exportScene`, `exportAllScenes`, `readTimelinesFromXml`).

Esempio pronto: `esempi/scena_esempio_animator.xml`. **Importazione verificata l'11 novembre 2026**: il file, scritto a mano fuori dal plugin, si carica con *File → Import*; i due gruppi compaiono con nomi, tempi e colori giusti su entrambe le tracce, e la validazione passa. Un file scritto da uno script entra quindi nell'Animator senza passare dall'interfaccia.

**Lettura campo per campo verificata sul primo clip** (finestra *Edit Movement Clip* di "verso sinistra", 11 novembre): nome, inizio 0,75 s, durata 0,25 s, colore FFA500, tipo MoveTo (Cartesian), *Use Defined Start Position* attivo, partenza (0; 0,60; 0), destinazione (−0,50; 0,40; 0), ripetizioni 1, palindromo e curva di velocità spenti. Tutto coincide con il file. L'anteprima disegna la destinazione a sinistra della partenza: X negativo = sinistra, Y = davanti, come letto nel codice.

Resta da confermare all'ascolto il comportamento dei singoli campi (stretch, rotazione, jitter, curva di velocità). Per controllare i campi che l'esempio non usa (waypoint, Spiral, Helix, Lissajous, Rose, Random Walk) conviene esportare la scena demo (*File → Load Demo*, poi *File → Export → All Groups*) e confrontare.

---

## 1. Due radici possibili

| Radice | Scritta da | Contenuto |
|---|---|---|
| `<AnimatorTimelines distanceScaler="…">` | *Export → All Groups* | una `<Timeline>` per gruppo, nell'ordine degli slot |
| `<Timeline distanceScaler="…">` | *Export → Group N* | una sola timeline |

`distanceScaler` è il Distance Scaler del progetto al momento dell'esportazione. `0` significa *Infinite*. Se manca, o è infinito da una delle due parti, o coincide con quello del progetto, l'importazione non chiede nulla. Se è diverso e finito offre *Rescale* o *Keep Original*.

La stessa struttura `<Timeline>` sta nello stato del plugin, sotto `<Timelines>`.

Il lettore accetta solo file `.xml`. Non c'è un numero di versione del formato.

## 2. Struttura

```xml
<AnimatorTimelines distanceScaler="1">
  <Timeline>
    <MovementLayer>
      <MovementClip …attributi…>
        <Waypoints>                       <!-- solo Spline e Polygon -->
          <Waypoint x="…" y="…" z="…" newSegment="0"/>
        </Waypoints>
      </MovementClip>
    </MovementLayer>
    <ActionLayer name="">
      <ActionClip …attributi…>
        <Actions>
          <Action actionType="…" timingType="…" value="…" startValue="…" useStartValue="…" jitterSpeed="…"/>
        </Actions>
      </ActionClip>
    </ActionLayer>
  </Timeline>
</AnimatorTimelines>
```

## 3. Attributi comuni a ogni clip

| Attributo | Tipo | Predefinito | Note |
|---|---|---|---|
| `id` | testo | `""` | è il nome mostrato sul clip |
| `start` | intero, ms | 0 | tempo assoluto del progetto |
| `length` | intero, ms | 250 | l'editor rifiuta meno di 10 |
| `colour` | 8 cifre esadecimali ARGB | `ff6495ed` | |
| `muted` | 0/1 | 0 | |
| `palindrome` | 0/1 | 0 | |
| `repetitions` | intero ≥ 1 | 1 | |
| `easingEnabled` | 0/1 | 0 | |
| `easeX1`, `easeY1` | 0…1 | 1/3, 1/3 | prima maniglia della Bézier |
| `easeX2`, `easeY2` | 0…1 | 2/3, 2/3 | seconda maniglia |
| `easePerRepetition` | 0/1 | 1 | 0 = la curva copre tutto il clip |
| `easePerDirection` | 0/1 | 1 | solo con palindromo |

Gli attributi mancanti prendono il valore predefinito. Le maniglie fuori da 0…1 vengono riportate dentro alla lettura.

Preset della curva nell'editor (`SpeedCurveComponent.h`), come `easeX1, easeY1, easeX2, easeY2`:

| Preset | Valori |
|---|---|
| Linear | 1/3, 1/3, 2/3, 2/3 |
| Ease In | 0.42, 0, 1, 1 |
| Ease Out | 0, 0, 0.58, 1 |
| Ease In-Out | 0.42, 0, 0.58, 1 |
| Slow Start | 0.75, 0, 1, 0.6 |
| Slow End | 0, 0.4, 0.25, 1 |

## 4. Attributi di `MovementClip`

| Attributo | Tipo | Predefinito | Usato da |
|---|---|---|---|
| `movementType` | intero 0…9 | 0 | tutti |
| `startPointGroupX/Y/Z` | decimale | 0 | partenza, se `useStartPoint="1"` |
| `targetPointGroupX/Y/Z` | decimale | 0 | destinazione (MoveTo) oppure **centro** (Circle, Spiral, Lissajous, Rose, Helix, Random Walk) |
| `useStartPoint` | 0/1 | 0 | tutti |
| `count` | decimale | 1 | giri o cicli: Circle, Spiral, Helix, Lissajous, Rose, Random Walk |
| `radiusChange` | decimale | 0 | Spiral, Helix: variazione del raggio per giro |
| `tension` | 0…1 | 0 | Spline: 0 rotonda, 1 retta |
| `closedPath` | 0/1 | 0 | Spline, Polygon, Lissajous |
| `heightRise` | decimale | 0 | Helix: salita totale in Z |
| `freqRatioA` | decimale | 3 | Lissajous: frequenza X. Rose: numero di petali |
| `freqRatioB` | decimale | 2 | Lissajous: frequenza Y |
| `phaseDeg` | gradi | 0 | Lissajous, Rose |
| `randomSeed` | intero | 1 | Random Walk |

`movementType`:

| 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| MoveTo Cartesian | MoveTo Polar | Circle | Spiral | Spline | Polygon | Lissajous | Rose | Helix | Random Walk |

Un valore fuori intervallo viene riportato fra 0 e 9. L'elenco può solo allungarsi in coda: il numero è salvato così com'è.

Coordinate: X destra, Y davanti, Z alto, in unità del Distance Scaler. Fuori dai limiti dello scaler il plugin le taglia.

`Waypoint`: `x`, `y`, `z` decimali; `newSegment="1"` apre un sotto-percorso (salto istantaneo). I punti con valori non finiti vengono scartati.

Per Lissajous la partenza non è un punto del percorso: le sue componenti X e Y sono le **ampiezze** della figura.
Per Circle, Spiral, Rose, Helix il raggio è la distanza fra partenza e centro. Per Random Walk quella distanza è l'ampiezza del vagare.

## 5. Attributi di `Action`

| Attributo | Tipo | Predefinito | Note |
|---|---|---|---|
| `actionType` | intero | 0 | 0 None, 1 RotationX, 2 RotationY, 3 RotationZ, 4 Stretch, 5 Jitter |
| `timingType` | intero | 0 | 0 None, 1 AbsoluteTarget, 2 RelativeDuringClip, 3 ConstantPerSecond |
| `value` | decimale | 0 | gradi, fattore, oppure intensità del jitter |
| `startValue` | decimale | 0 | angolo o fattore di partenza |
| `useStartValue` | 0/1 | 0 | |
| `jitterSpeed` | decimale | 1 | cicli al secondo, solo Jitter |

Con `timingType="0"` rotazione e stretch non fanno nulla. Il jitter ignora `timingType`.

A differenza di `movementType`, `actionType` e `timingType` non vengono controllati alla lettura: un numero sbagliato resta nel file caricato.

## 6. Regole pratiche per chi scrive il file da uno script

1. **Un clip per evento.** I waypoint non hanno tempo: Spline e Polygon scorrono a velocità uniforme. Per far arrivare il gruppo in un punto a un istante preciso serve un clip che finisca lì.
2. **Partenze e valori iniziali sempre definiti** (`useStartPoint="1"`, `useStartValue="1"`): il file diventa ripetibile anche con loop, salti e pause.
3. **Niente sovrapposizioni sulla stessa traccia.** Il clip più recente sostituisce quello in corso e la validazione le segna in rosso.
4. **Una sola traccia Movement e una sola Action per gruppo**, ma più azioni nello stesso clip Action.
5. **Tempi in millisecondi interi**, assoluti. Per i tempi relativi usare *Insert at Cursor* all'importazione.
6. **Otto timeline al massimo**, una per slot di gruppo. Una timeline in più resta visibile ma inattiva, marcata *(No Source)*.
7. Scrivere sempre `distanceScaler`: senza, le coordinate non si possono riscalare all'importazione.
8. Fra un clip e il successivo il gruppo resta dove l'ha lasciato l'ultimo clip. Chi comanda nei vuoti dipende da *Automation Control*.
9. **La scena deve fissare anche la posizione iniziale.** Un clip con partenza definita fa saltare il gruppo da dove si trova alla partenza. Nell'esempio i tre clip sono in catena (la partenza di ciascuno è la destinazione del precedente), ma il primo salta: nella prova il gruppo stava a (0,39; 0,19; 0) e la partenza è (0; 0,60; 0). Rimedi: far cominciare il primo clip dalla posizione di riposo del gruppo, oppure mettere a tempo zero un clip brevissimo (10 ms) che porta il gruppo sulla posizione iniziale.
