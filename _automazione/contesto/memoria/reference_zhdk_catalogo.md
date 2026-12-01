---
name: reference_zhdk_catalogo
description: Catalogo biblioteca ZHdK (swisscovery/Primo VE) interrogabile da riga di comando via API pubblica con token guest; script in PhD Tesis/strumenti
metadata:
  type: reference
---

3 nov 2026: il catalogo ZHdK (https://zhdk.swisscovery.slsp.ch, vid 41SLSP_ZHK:ZHDK, inst 41SLSP_ZHK) si interroga senza login: token guest da `/primaws/rest/pub/institution/41SLSP_ZHK/guestJwt?isGuest=true&viewId=41SLSP_ZHK:ZHDK`, poi `/primaws/rest/pub/pnxs` con Bearer. Restituisce titolo, autori, anno, tipo, collocazione (es. E65 Galeriegeschoss + segnatura) e disponibilità.

Script: `ADM RESEARCH/PhD Tesis/strumenti/zhdk_catalogo.py "query" [-n 20] [--campo any|title|creator|sub] [--tutte]` (`--tutte` = tutte le biblioteche swisscovery). Prestito e accesso agli e-book licenziati richiedono comunque la tessera SWITCH edu-ID durante il visiting [[project_zhdk_visiting]].

Trovato alla prima prova: nel catalogo ZHdK ci sono sessioni REAPER / bundle di Johannes Schütt (2026) per "The B-Format as Score: Composition, Interpretation, and Spatial Form in Ambisonics", pertinente all'asse uno o molti [[project_icst_space_sound_paper]].

3 nov, seconda ricerca: selezione in `ADM RESEARCH/09_internship/biblioteca_zhdk_selezione.md` (materiali ICST, spazio come composizione, musica per film libri 3617 e partiture U_62). Punti chiave: Brech *Der komponierte Raum* (Prometeo), Hirsch *suono mobile*, Kulezic-Wilson e Palgrave handbook, Peter *Grundlagen der Kinobeschallung* (unico su Atmos), full score di Herrmann *North by Northwest*, Eisler *Nuit et brouillard*. Manca Kerins. Lo script ora ha anche `--tipo scores|books` e `--recenti`.

## Dettaglio spostato dall'indice MEMORY.md (11 nov 2026)
3 nov: swisscovery ZHdK interrogabile senza login (zhdk_catalogo.py, --tipo scores); selezione film music + spazio in 09_internship/biblioteca_zhdk_selezione.md; Schütt "B-Format as Score"
