---
name: project-icst-movement-models
description: "16 nov 2026: tre modelli di rapporto di movimento fra due suoni nella pipeline (seguace, coppia simmetrica, legame variabile); Lorenzo li vuole tenere, soprattutto il (c)"
metadata:
  type: project
---

Nati dalla domanda di Lorenzo "due suoni devono necessariamente seguirsi?" (16 nov 2026). La regola 1 decide QUANTO sono lontani due suoni, non CHI muove CHI. Lorenzo ha chiesto esplicitamente di tenerli in memoria per la pipeline.

- **(a) Seguace** (attuale, `regola1_applica.lua`): il secondo suono è agganciato alla portante a una distanza data. Chiaro ma gerarchico (figura con ombra).
- **(b) Coppia simmetrica:** i due si allontanano da un centro comune, che è ciò che muove il compositore; nessuno privilegiato; vicino allo stretch del gruppo nell'encoder ICST (pipeline B).
- **(c) Legame variabile** — il preferito di Lorenzo: ogni suono ha un percorso proprio; la somiglianza decide quanto il secondo condivide il movimento del primo. Il destino comune è un indizio di raggruppamento (Gestalt/Bregman), quindi anche il "seguirsi" diventa un rapporto ricavato dal timbro: in accordo i simili si muovono insieme (fusione), in contraddizione i simili si muovono indipendenti (separazione).

**Ordine deciso:** (a) per il passo 2 (somiglianza da Python), poi (c) come seconda versione della regola 1: la seguace prende una parte del movimento della portante, e quella parte la decide la somiglianza.

**How to apply:** dopo il passo 2 proporre (c) come prossimo sviluppo; quando provato, riportarlo in §4.4 del paper. Collegato a [[project-icst-tool-pipeline-rule1]], [[project-icst-research-proposal]].

**23 nov 2026, (c) REALIZZATO su richiesta di Lorenzo** (sempre differenza di spettro): `reaper/legame_pannello.jsfx` + `legame_regola.lua` + `legame_LEGGIMI.md`. Percorsi propri = curve azimut nel pannello; L = w·s (accordo) o |w|·(1−s) (contraddizione) + correzione; separazione attorno alla media dei percorsi = (1−L)·D ("movimento e posizione", default, mia lettura di "raggruppa") o (1−L)·D + L·D₀ ("solo movimento", moto parallelo). Verificato solo con Reaper simulato (`reaper/prove/finto_reaper_legame.py`); da provare in Reaper e all'ascolto. Log ICST_Zurich §69; paper §4.4 "Chi muove chi".

**23 nov sera, prima prova in Reaper:** encoder scritto ma piatto (A −30°, B +30°) con legame variabile → percorsi senza curve + probabilmente "Solo movimento" (riprodotto identico nel simulatore). Aggiunti avvisi: proposta di percorsi di prova (Sì/No/Annulla) e avviso "solo movimento con percorsi fermi". Da confermare con la console; da controllare la differenza che va a 0 nelle code (~21 s).

**24 nov 2026, v2 FATTA su richiesta di Lorenzo:** `reaper/legame_v2_pannello.jsfx` ("Variable link v2"), `legame_v2_regola.lua`, `legame_v2_README.md`, tutto in inglese, senza finestra grafica. Controlli: Link, Spectral difference measure, What they share, Sensitivity (0…5). Scelte di Lorenzo: percorsi propri come curve nascoste; sensibilità = contrasto L = clamp(m + k·(Lr − m)), m = media del legame nella selezione (k 0 = legame fermo alla media, 1 = v1). Correzione tolta. Simulata: k = 1 identica alla v1; k = 3 satura in metà dei punti. Da provare in Reaper. ICST_Zurich §70.
