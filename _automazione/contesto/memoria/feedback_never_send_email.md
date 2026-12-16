---
name: feedback-never-send-email
description: "16 dic 2026: Gmail (casella consvi) collegata; MAI inviare mail al posto di Lorenzo, solo leggerle; le risposte si scrivono in chat/file e le invia lui"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 48c76d47-52c1-4a78-adf4-e3e17a37b34c
  modified: 2026-12-16T10:01:33.351Z
---

Regola ferma data da Lorenzo il 16 dic 2026: con il connettore Gmail (collegato a lorenzo.marra@consvi.it) Claude può **solo visualizzare** le mail. Mai inviare, mai rispondere, mai inoltrare al posto suo. Per prudenza niente bozze in Gmail né etichette/cestino senza richiesta esplicita: il testo della risposta si scrive in chat e nel file di progetto, e la mail la manda lui.

**Why:** l'ha detto esplicitamente ("non devi mai inviare mail al posto mio! solo visualizzarle").

**How to apply:** usare solo search_threads / get_thread / get_message / download allegati. Le risposte vanno nei file mail_risposte_* del progetto (vedi [[project-greenwich-visiting]], [[feedback-icst-files-sync]]).
