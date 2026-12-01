---
name: project_bibliography_compilation
description: "Stato e TODO della compilazione delle note di lettura in 06_bibliography (filoni da finire, correzioni citekey)"
metadata: 
  node_type: memory
  type: project
  originSessionId: 56c84bcc-0b78-4820-881a-9210e485fc5f
---

Lavoro in corso su `ADM RESEARCH/06_bibliography/literature_notes/`: una nota `.md` per PDF, collegate ai MOC e a `INDEX.md`. Sistema descritto in `come_usare_il_sistema.md`.

**Fatto (al 2026-06-17):** compilato l'intero **filone compositivo + notazione SSMN** = 25 note `status: letto` (Smalley, Normandeau, Vande Gorne, Catena ×2, Bruemmer, Dobos, Wishart, Truax, Roads, Chion/Schaeffer, Xenakis/Santana, Hofmann, Bauer/Ligeti, Sciarrino, Reid, Thiebaut, Basanta, Otondo, Abbott, Diba, Tanzi, Simurra, Ellberger/SSMN). Aggiornati `MOC_filone_compositivo.md` e la tabella di `INDEX.md`.

**Da fare la prossima volta** — compilare gli stub `status: da-leggere` rimasti (16), per filone. Ordine consigliato: **film prima** (più vicino al tema centrale). Stub residui:
- film (8): beyond_dolby, burson_thesis, carreiro_filmsound, enlarging_diegetic, idrovo_thesis, laine_sami, manolas_pauletto, role_audio_storytelling
- percettivo (2): blauert_spatialhearing, kendall2010
- standard (3): fh2_manual, peters_thesis, spatial_comp_techniques
- analitico (2): librosa, ml_spatialaudio

**Correzioni citekey/metadati già applicate** (gli stub auto-generati avevano errori): `harrison2008`→`otondo2008` (autore vero Otondo); `gorne_artofsound`→`vandegorne2024`; timbre_spatialisation=`normandeau2009` (titolo "…the space"); xenakis_terretektorh = saggio di **Helena Santana** (non Xenakis); space_as_parameter=`abbott2015`. **Da verificare**: anno di Santana e di `simurra`; se esiste un *vero* paper di Jonty Harrison da reperire; allineare TUTTE le citekey a Better BibTeX quando Zotero sarà installato (vedi TODO in INDEX).

**Aperti:** possibili PDF duplicati in `06.1` (copie "(1)" di Composition-and-Perception, Extending Form, Thiebaut, FULL_TEXT) da deduplicare; `INDEX.md` con 47+ righe a mano diventa ingestibile, valutare se ripensarlo. Workflow tecnico di estrazione PDF/OCR in [[reference_pdf_extraction_workflow]].

**Flusso deciso (3 ott 2026):** Zotero + Better BibTeX per PDF, metadati e chiavi, con auto-export del `.bib` nel repo per i paper LaTeX; note di lettura in `literature_notes/` chiamate con la chiave Zotero, relazioni con link `[[chiave]]` e MOC (eventualmente viste in Obsidian). Niente plugin Zotero–Obsidian per ora. Per ogni articolo: Zotero → analisi → nota + link + riga in INDEX/MOC. Nuove note di ottobre: kane2007, carpentier2016 (da aggiungere a INDEX/MOC). Da fare quando Zotero è installato: configurare l'export e rinominare le note esistenti con le chiavi Better BibTeX.

**Zotero installato (3 ott 2026):** Zotero 7 + Better BibTeX in `~/Zotero`; libreria con Carpentier et al. 2016 e Barrett 2002 (*Spatio-musical composition strategies*); Kane 2007 non ancora aggiunto. API locale disattivata. Accesso: leggere il `.bib` auto-esportato (da configurare: Export → Better BibTeX → Keep updated, proposto `ADM RESEARCH/06_bibliography/library.bib`); il database solo su copia, in sola lettura; per aggiunte in blocco preparare file .bib/RIS da importare.
**Strategia dei progetti:** un file per progetto scritto come paper in bozza (proposto `PhD Tesis/wp_icst_spazio_timbro.md`), citazioni Pandoc `[@chiave]`, note fisse `> [!link]` (collegamenti), `> [!note]` (spiegazioni), `> [!question]` (punti aperti); le note di lettura restano separate e vengono collegate, non copiate.

## Dettaglio spostato dall'indice MEMORY.md (11 nov 2026)
note di lettura 06_bibliography: compositivo+SSMN fatti, restano 16 stub (film/percettivo/standard/analitico); correzioni citekey
