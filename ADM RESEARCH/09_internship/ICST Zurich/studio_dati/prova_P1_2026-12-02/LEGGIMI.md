# Prova P1: brillantezza e rumorosità (2 dicembre 2026)

Protocollo completo: `Prova_P1_brillantezza_rumorosita.docx` (obiettivo, ipotesi, criteri, metodo, istruzioni per chi ascolta, passi in REAPER, scheda da stampare). Sintesi in `ICST_Zurich.md` §105.

- `stimoli/` 16 stem + 8 di pratica; `sessione/` le quattro sorgenti per tutta la sessione e `sessione_posizioni.csv`
- `chiave_SEGRETA.csv` **non aprire prima del report**
- `scheda_risposte.csv` da copiare e riempire (una copia per ascoltatore)
- `verifica/` misure dello strumento v1.2 e indice di accordo
- `analisi/analizza_risposte.py SCHEDA.csv --uscita analisi/report_XX.md` analisi preregistrata
- `documento/` figura e script che generano il Word (`crea_documento.py`, con python-docx)

Rigenerare tutto (con lo stesso seme gli stessi file; un altro seme cambia ordine e chiave): `python pipeline/genera_prova_P1.py studio_dati/prova_P1_2026-12-02 --seme 20261202`.
Posizioni in REAPER: `reaper/prova_P1_posizioni.lua`.
