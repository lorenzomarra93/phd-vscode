# Apple Music, audio spaziale e metadati (29 set 2026)

Domanda di Lorenzo: con le AirPods, cosa succede ai metadati dell'audio spaziale di Apple Music?

## Il percorso
1. L'etichetta consegna un ADM BWF (master Atmos completo, fino a 128 elementi).
2. Apple codifica in Dolby Digital Plus JOC a 768 kbps: lo spatial coding riduce il mix a 12–16 cluster con posizioni dinamiche.
3. L'iPhone decodifica e usa il **renderer binaurale di Apple** (non quello Dolby), con HRTF personalizzato (scansione delle orecchie) e tracciamento della testa dai sensori delle AirPods.
4. Alle AirPods arrivano solo due canali binaurali via Bluetooth: i metadati si consumano sul telefono.

## Cosa si perde
- Gli oggetti originali (fusi nei cluster).
- Le impostazioni binaurali del mixer (Off / Near / Mid / Far), ignorate da Apple; Amazon Music e Audible usano invece il rendering Dolby.
- Da Apple TV verso un ricevitore Atmos, il flusso con i metadati arriva al ricevitore, che rende sui diffusori con il proprio algoritmo.
- "Spatialize Stereo" sui brani stereo è un upmix di Apple senza metadati.

## Uso nella ricerca
Esempio reale della slide 3 del deck ICST: le coordinate arrivano all'ascoltatore, l'intenzione (distanza binaurale) no; ogni renderer produce una versione diversa dello stesso master. I flussi Apple Music sono protetti da DRM: non sono una fonte di analisi.

## Fonti
- https://www.production-expert.com/production-expert-1/why-your-atmos-mix-will-sound-different-on-apple-music
- https://www.production-expert.com/production-expert-1/if-you-are-mixing-dolby-atmos-for-music-for-apple-music-read-this-now
- https://professionalsupport.dolby.com/s/article/What-is-Binaural-Render-Mode-and-how-do-the-settings-affect-my-mix?language=en_US
- https://www.mixonline.com/recording/how-to-apple-spatial-audio-explained
