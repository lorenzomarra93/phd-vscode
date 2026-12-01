---
name: research-calibration-origin-r1
description: 4 nov 2026 — modello di calibrazione proposto: spostare la calibrazione nell'origine della mappa di R1 (quale classe di altezza sta a destra), scelta dalla tonica o per ottimizzazione vincolata; numeri sul quartetto I3DA
metadata:
  type: project
---

Domanda di Lorenzo (4 nov 2026): quale calibrazione resta musicalmente convincente senza appiattire la spazializzazione. Misure sul quartetto (pipeline R1→R2→R3 ricalcolata per ogni origine, controllo o=0 identico al paper):

- Calibrazioni a posteriori: ognuna sacrifica una regola. Sposta+comprime (paper) rompe R2 (correlazione distanza–dinamica 0,95→0,21); rotazione −42° rompe il fronte/retro di R1 (7 voci dietro in accordi consonanti, picco bb. 19–21 senza retro); deformazione dell'angolo e riproiezione spostano il "davanti" di 32–38°.
- **Origine di R1 come parametro L1** (o = classe di altezza all'estremo destro; oggi Do, scelta arbitraria): conserva distanze di R2, angoli relativi fra le voci (salvo la cucitura o−1/o), fronte a t=0. Con **Sol (tonica) esattamente davanti, o = 1,5**: media x −0,15 (da −0,41), una sola voce dietro e proprio al picco di tensione (b. 19), nessuna voce di accordo consonante dietro. o=1 (Sol 8° a sinistra): −0,24, dietro solo bb. 19 e 21. o=2: −0,05 ma niente retro. Tabella completa per o=0…11: D e F bilanciano ma perdono il retro; Eb, Ab, Bb, B mettono dietro accordi consonanti.
- Modello consigliato: **calibrazione come ottimizzazione vincolata dei parametri di L1** (origine o, eventualmente rotazione) che minimizza lo sbilanciamento rispettando invarianti dichiarati (distanze R2, fronte/retro R1, ordine sx-dx); per musica tonale il punto di partenza è "tonica davanti". Da tesi/ICST, non da camera-ready.

Vedi [[project-i3da-review-1]], [[research-calibration-layout-aware]], [[research-framework-three-levels]].

Verifica (4 nov): rifatte tutte le origini in processi separati, descrittori identici a quelli canonici, distanze = R2 in tutti i casi; numeri confermati (o=1,5: −0,15, dietro solo b. 19).
**Bug trovato:** chiamando `run_pipeline` più volte nello STESSO processo, in 2 prove su 13 le dinamiche delle bb. 3–11 sono uscite sbagliate (come il vecchio bug di cache di music21: forceSource non basta per le letture ripetute in memoria). I CSV del paper non sono toccati (un processo per esecuzione, verificati). Da correggere prima di qualunque uso in batch (es. ottimizzazione dell'origine).

## Dettaglio spostato dall'indice MEMORY.md (11 nov 2026)
4 nov: le calibrazioni a posteriori sacrificano sempre una regola; tonica davanti (o=1,5) → media x −0,15, retro solo al picco; modello = ottimizzazione vincolata dei parametri L1
