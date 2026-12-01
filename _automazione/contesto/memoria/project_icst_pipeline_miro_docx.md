---
name: project-icst-pipeline-miro-docx
description: "16 nov 2026: schema della pipeline (regola 1) su Miro e documento Word che spiega ricerca e pipeline; dove sono e come sono stati fatti"
metadata:
  type: project
---

**Miro**, board ICST Zurich (space Lorenzo), sotto tutto il resto: titolo a y 8500, tre frame a y 8800 ("1. La pipeline" x −640, id 3458764690611448761; "2. Che cosa misura Python" x 3140, id 3458764690611448762; "3. La regola 1" x 5720, id 3458764690611448763). Plex Sans; arancio = compositore, viola = script/encoder, blu = Python. Link: https://miro.com/app/board/uXjVHhC34uA=/?moveToWidget=3458764690611448761 . Riquadri 1–3 aggiornati la sera del 16 nov alla misura v2 (colore in comune + sincronia, affinità). Trappola: per modificare un testo dentro un frame il <g> deve avere data-frame="titolo" oltre al data-miro-id, altrimenti l'update fallisce; le forme invece si aggiornano con il solo stub.

**Word**: `ADM RESEARCH/09_internship/ICST Zurich/Ricerca_e_pipeline_2026-11-16.docx`, italiano, ~1700 parole, per lettori che non conoscono il progetto. Sulla macchina mancano node e LibreOffice: fatto con python-docx in un venv temporaneo; anteprima con `qlmanage -t` (solo prima pagina).

**How to apply:** per modifiche allo schema usare canvas_update_from_svg con i data-miro-id (rileggere prima); per il Word rigenerare con python-docx. Collegato a [[project-icst-tool-pipeline-rule1]], [[project-icst-similarity-module-analysis]], [[reference-miro-canvas-quirks]].
