# Prova P1, versione 1.1: attacchi sincroni (2 dicembre 2026)

Protocollo: `Prova_P1_v1.1_attacchi_sincroni.docx` (§1.1 spiega il cambio rispetto alla 1.0). Sintesi in `ICST_Zurich.md` §106.

- `sessione/sorgente_1…4.wav` da mettere sulle sorgenti 1–4 (in una sessione 1.0 basta sostituire i file: posizioni, regioni, ordine e chiave sono identici)
- `chiave_SEGRETA.csv` **non aprire prima del report**
- `scheda_risposte.csv` nuova: qualità, divisione (M/S/V/3a/3b/4/?), separazione, rapporto, note (compilarne una copia, es. `scheda_risposte_compilata.csv`; l'analisi legge separatori , e ; e il BOM di Excel; in divisione solo il codice, altro testo conta come ?)
- `analisi/analizza_risposte.py SCHEDA.csv --uscita analisi/report_XX.md`
- `verifica/` misure dello strumento v1.2; `documento/` figura e generatore del Word

Rigenerare: `python pipeline/genera_prova_P1.py studio_dati/prova_P1b_sincroni_2026-12-02 --sincroni` (stesso seme, stessi file).
- `analisi/controllo_cieco.py SCHEDA.csv`: controllo a metà prova senza aprire la chiave (formato, varietà delle risposte per qualità dichiarata; dalla chiave solo il totale delle qualità riconosciute). Aggiunto il 2 dic dopo 20 prove T.
- `Prova_P1_risultati_sessione1_2026-12-02.docx`: risultati intermedi (pratica e T01–T20, solo totali), da `documento/dati_risultati.py` + `documento/crea_risultati.py`.
