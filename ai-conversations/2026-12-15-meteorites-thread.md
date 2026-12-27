# Conversation: choosing the topic, finding the sources, asking permission, first look at the data (project thread)

- **Date:** 15 December 2026, 21:38 to 23:23 (Italian time)
- **Tool and model:** Claude (Anthropic); model version not recorded for this date, in a Claude project on claude.ai
- **Phase and purpose:** Find (topic ideas, research questions, where to download the data, licence check, draft of the permission e-mail) and Clean (random row checks, cleaning plan)
- **Appendix A:** rows 1, 2
- **In this file:** 19 messages by Sara, 29 messages by Claude, 2 questions with options, 2 options chosen by Sara, 1 e-mail draft
- **Left out:** 5 internal messages between two Claude sessions (marked at their place, text not included); 9 progress checklists (not shown); 8 notes saved by Claude to the project memory (not shown)
- **Redactions:** link to a private project file, replaced by the file name (7); technical wrapper around attached files, replaced by the file names (5)

Transcript exported by Claude from the project, message by message, with the original wording. The conversation is mostly in Italian. Tool calls and the internal work of Claude (reading files, running code) are not part of the visible conversation. Attached files are listed by name. The work of this day took place both in the project chat and in the project thread: the other part is in [`2026-12-15-meteorites-project-chat.md`](2026-12-15-meteorites-project-chat.md). The first message of the project chat opened this thread, so it appears in both files.

---

**Sara (21:38:17):**

nuova attività, possiamo resettare tutto e rifare tutto da capo? non ci ho capito niente di quello che hai fatto

**Claude (21:38:37):**

Preparo la modifica che svuota il repository tenendo l'Esercizio 1, e te la mostro prima di applicarla.

**Claude (21:39:38):**

Ok Sara, ripartiamo da zero. Ho preparato la pulizia del repository nella [PR 14](https://github.com/saralorussoo/dataviz-project/pull/14). **Scrivimi "vai" e la unisco.**

**Cosa fa la PR 14:** toglie tutto il lavoro fatto finora (dati ECDC, script, grafici, bozze delle sezioni). Restano solo le cartelle vuote con le loro istruzioni e l'**Esercizio 1**, che è già consegnato. Ho anche chiuso la PR 13 (la bozza dell'Esercizio 4). Niente è perso per sempre: se un giorno servisse, si può recuperare.

**Come funziona il progetto, in breve:**
1. Scegli un **tema** che ti interessa
2. Trovi dei **dati pubblici** su quel tema (tabelle di numeri)
3. Li **sistemi** (pulizia)
4. Fai dei **grafici** che rispondono a una domanda
5. Scrivi cosa hai scoperto

Faremo un passo alla volta, e prima di ogni passo ti spiego cosa facciamo e perché.

**Passo 1: il tema.** È la domanda più importante, perché tutto il resto dipende da questa. Prima avevi scelto la resistenza agli antibiotici. Ti chiedo solo questo: **vuoi tenere quel tema, o preferisci sceglierne uno nuovo?** Se ne vuoi uno nuovo, dimmi due o tre cose che ti incuriosiscono (anche vaghe, tipo "il sonno", "gli animali", "lo sport") e ti propongo qualche idea semplice.

*[21:47:23: internal message between two Claude sessions, text not included]*

**Claude (21:47:40):**

Fatto: ho unito la [PR 14](https://github.com/saralorussoo/dataviz-project/pull/14). Il repository adesso è vuoto, c'è solo l'Esercizio 1. Anche il tema è azzerato: partiamo da un foglio bianco.

**Passo 1: scegliere il tema.**
*Cos'è:* l'argomento di tutto il progetto, per esempio "quanto dormono gli europei" o "i terremoti in Italia".
*Perché si parte da qui:* tutto il resto (i dati da cercare, i grafici, le domande) dipende dal tema.

Per aiutarti a scegliere, dimmi **due o tre cose che ti incuriosiscono**, anche molto vaghe (es. "la salute", "gli animali", "il clima", "lo sport", "il cibo"). Poi ti propongo 3 idee semplici, ognuna con dei dati pubblici facili da trovare, e scegli tu.

*[21:52:09: internal message between two Claude sessions, text not included]*

**Claude (21:52:24):**

Ok, letta! Ed è un'email importante: per fortuna abbiamo azzerato, perché il progetto di prima (dati per paese e anno dell'ECDC) era proprio il tipo che il prof **non accetta**.

**Cosa chiede, in parole semplici:**
1. **Dati "a grana fine":** non medie nazionali, ma una riga per ogni singola cosa (una persona, un evento, un luogo, un prodotto, un annuncio...). Esempio: non "quanti terremoti in Italia nel 2024", ma "ogni singolo terremoto, con data, luogo e magnitudo".
2. **Una seconda fonte diversa** da collegare alla prima (di un altro ente, in un altro formato o con un altro livello di dettaglio).
3. **Una domanda** a cui puoi rispondere *solo* mettendo insieme le due fonti.
4. **Misurare quanto bene si collegano:** quante righe riesci ad abbinare, quante no e perché, cosa manca.

Quindi, quando mi dici cosa ti incuriosisce, ti propongo 3 idee che rispettano già queste regole. **Aspetto le tue due o tre parole** (es. "salute", "animali", "clima", "cibo").

*[21:54:52: internal message between two Claude sessions, text not included]*

**Claude (21:55:07):**

Ecco la panoramica, in parole semplici.

**🎯 L'obiettivo**
Scegli una domanda, trovi dei dati che possono rispondere, li sistemi e la rispondi con dei **grafici** che raccontano una storia. Il prof vuole vedere *come* ci sei arrivata, passo dopo passo.

**📦 Cosa consegni**
1. **Un PDF** (in inglese, circa 15-25 pagine), fatto con il template del corso. Ha sezioni fisse, in quest'ordine:
   1. Domande di ricerca
   2. I dati
   3. Fonti e licenze
   4. Metodo (cosa hai fatto ai dati)
   5. Risultati
   6. Grafici e storia (con **almeno 2 strumenti diversi**, es. Excel + Datawrapper)
   7. Risposta e limiti
   8. Esercizi
   9. Licenza del tuo lavoro
   + Appendice A: come hai usato l'AI (obbligatoria)
2. **Il repository** su GitHub (quello che abbiamo appena svuotato): dentro ci vanno i dati originali, le modifiche fatte e i grafici, così il prof può controllare tutto.

**🧩 Come deve essere il progetto (email del prof)**
Dati "a grana fine" (una riga per ogni persona, evento, luogo...) + una seconda fonte diversa da collegare. La domanda deve avere risposta solo unendo le due, e devi misurare quante righe riesci ad abbinare e quante no.

**✏️ Gli esercizi**
Sono pezzi del progetto fatti in anticipo.
- **Obbligatori: 1, 4, 7, 11.** Se ne manca uno, il progetto non viene valutato. L'1 l'hai già fatto.
- **Facoltativi** (2, 3, 5, 6, 8, 9, 10): +0,5 punti ciascuno, massimo +2.

**🗓️ Come si svolge**
1. Mandi una **bozza** (il PDF, anche incompleto, con tutte le sezioni)
2. Il prof ti risponde con dei consigli entro 7 giorni
3. Correggi e carichi la versione finale **entro la data dell'appello**

Appelli: **22 gennaio**, **8 febbraio** e **26 febbraio 2027**. Potrebbe esserci anche un breve orale online.

**🤖 L'AI**
Puoi usarla, ma ogni uso va dichiarato nell'Appendice A, con il link alla conversazione. Alcuni compiti (es. interpretare i risultati) devi farli con parole tue.

**Il percorso che faremo insieme:**
tema → domanda → trovare i dati → pulirli (Es. 4) → collegarli → grafici → scrivere il PDF.

Il primo passo resta **il tema**: quando vuoi, dimmi due o tre cose che ti incuriosiscono.

*[21:59:01: internal message between two Claude sessions, text not included]*

**Claude (21:59:19):**

Okay, perfetto, lavoriamo così. Ogni passo avrà sempre tre parti: **cosa chiede il prof**, **un po' di teoria** e **cosa devi fare tu**. Si comincia.

## Passo 1 · Il tema

**📋 Cosa chiede il prof**
Un tema su cui esistano dati pubblici **a livello di singolo record**, da collegare a **una seconda fonte diversa**. Il tema è tuo, puoi scegliere quello che vuoi.

**📚 Un po' di teoria** (utile all'orale)
- **Dato aggregato e dato granulare.** "In Italia nel 2024 ci sono stati 300 incidenti stradali" è un dato *aggregato*: un numero che riassume tante cose. "Il 3 marzo alle 8:15, in via Roma 12, uno scontro tra due auto" è un dato *granulare*: una riga per ogni singolo evento. Il prof vuole il secondo tipo, perché lì ci sono i problemi veri da risolvere (errori, duplicati, valori mancanti).
- **Fallacia ecologica.** È il motivo per cui il prof rifiuta i confronti tra paesi. Se i paesi che bevono più caffè hanno più premi Nobel, non vuol dire che *chi* beve caffè vince il Nobel. Una media di un gruppo non ti dice nulla sulle singole persone.
- **Integrazione dei dati.** Vuol dire collegare due tabelle diverse attraverso qualcosa che hanno in comune: un luogo, una data, un nome, un codice. Per esempio "ogni terremoto" (fonte 1) + "gli edifici scolastici di quel comune" (fonte 2), collegati tramite il comune. Il bello (e il difficile) è che spesso non combaciano: nomi scritti diversamente, codici mancanti... e il prof vuole che tu misuri proprio questo.

**✍️ Cosa devi fare tu**
Pensare a cosa ti piace. Un tema che ti interessa davvero rende tutto più facile, anche l'orale. Dimmi **due o tre argomenti** che ti incuriosiscono (es. salute, animali, cibo, clima, musica, sport, viaggi). Io poi ti propongo **3 idee concrete**, ognuna con le due fonti di dati già individuate, e scegli tu.

*[22:03:01: internal message between two Claude sessions, text not included]*

**Claude (22:04:18):**

Ecco l'elenco: **topic-per-sito.md**. Contiene tutti i 26 siti dell'elenco del prof (Modulo 4), ognuno con 5 idee.

**Come leggerlo:**
- 🟢 = **dati granulari** (una riga per ogni farmacia, frana, meteorite...). Possono essere la fonte principale del progetto.
- 🟡 = **dati aggregati** (medie per paese o regione). Vanno bene solo come seconda fonte, per "arricchire".
- 🔗 = con cosa si potrebbe collegare, cioè la seconda fonte che chiede il prof.
- ⭐ = siti adatti a temi scientifici o medici, che ti piacevano.

**Cosa si nota subito:** World Bank, ONU, OECD e OMS sono quasi tutti 🟡, quindi **non** vanno bene come base. I più promettenti per te sono **Ministero della Salute**, **ISPRA**, **NASA** e **Wikidata**.

Sono idee da verificare: quando ne scegli una, controlliamo insieme che i dati esistano e si possano usare.

**Cosa devi fare tu:** leggi con calma e segna 2 o 3 idee che ti incuriosiscono. Poi le guardiamo da vicino.

**Sara (22:09:29):**

mi piace il topic sulla NASA

* meteoriti caduti sulla terra  
* pianeti extrasolari

**Claude (22:09:35):**

Ottima scelta! Controllo subito se i dati di meteoriti e pianeti esistono e quale seconda fonte si può collegare.

**Claude (22:09:47), question with options:**

**Quale tema scegli per il progetto?**

- Meteoriti caduti sulla Terra (recommended): Fonti: elenco NASA + database Meteoritical Bulletin, più paesi e popolazione. Più visivo (mappe) e più facile da spiegare.
- Pianeti extrasolari: Fonti: NASA Exoplanet Archive + catalogo europeo exoplanet.eu. Più scientifico, ma i concetti di astronomia sono più difficili.
- Voglio capirne di più prima: Ti spiego meglio le due idee con esempi di righe dei dati, poi scegli.
- Reason for the recommendation: I meteoriti hanno dati semplici (nome, peso, anno, luogo), si prestano a mappe e permettono sia il collegamento per nome sia quello per luogo.

**Claude (22:09:56):**

Ho controllato: **tutti e due i dati esistono** e si possono scaricare ([Meteorite Landings su data.nasa.gov](https://data.nasa.gov/dataset/meteorite-landings), [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/docs/planetarysystems_about.html)). Ecco le due idee, viste con gli occhi del prof.

**☄️ Meteoriti**
- *Una riga =* un meteorite: nome, tipo, peso, anno, coordinate. Circa 45.000 righe.
- *Seconda fonte:* il **Meteoritical Bulletin**, il registro ufficiale degli scienziati, più aggiornato. Più i confini dei paesi e la popolazione, per sapere *dove* sono caduti.
- *Domanda possibile:* "Troviamo i meteoriti dove cadono davvero, o dove ci sono persone che li cercano?" (ad esempio molti sono trovati nei deserti e in Antartide).
- *Cosa misuri:* quanti meteoriti della NASA ritrovi nel registro (stesso nome? stesso peso?) e quanti no, e perché.

**🪐 Pianeti extrasolari**
- *Una riga =* un pianeta fuori dal sistema solare: massa, dimensione, anno e metodo della scoperta. Circa 6.000 righe.
- *Seconda fonte:* il catalogo europeo **exoplanet.eu**, fatto da un altro gruppo di scienziati.
- *Domanda possibile:* "I due cataloghi sono d'accordo su quali pianeti esistono e su quanto pesano?"
- *Cosa misuri:* i pianeti presenti in un catalogo ma non nell'altro, i nomi scritti in modo diverso e le masse in disaccordo. È un problema studiato davvero ([articolo](https://arxiv.org/pdf/2002.01834)).

**📚 Un po' di teoria: "entity resolution"**
In tutte e due le idee il lavoro centrale è capire se *due righe di due fonti diverse parlano della stessa cosa*. Facile se il nome è identico, difficile se una fonte scrive "Kepler-22 b" e l'altra "Kepler-22b". Il prof lo cita nell'email: è proprio ciò che vuole vederti fare.

**✍️ Tu:** scegli nella scheda qui sopra. Io consiglio i **meteoriti**: dati più semplici e mappe belle da mostrare.

**Sara (22:11:25), chosen option:** Meteoriti caduti sulla Terra

**Claude (22:11:42):**

Ottimo, tema scelto: **i meteoriti caduti sulla Terra** ☄️

## Passo 2 · Le domande di ricerca

**📋 Cosa chiede il prof**
Nella sezione 1 del PDF servono:
- **una domanda principale (Q1)**, in una frase, a cui i tuoi dati possono rispondere;
- **almeno due domande secondarie (Q2, Q3)** che aiutano a rispondere alla prima;
- due righe su **perché la domanda è interessante e per chi** (il tuo pubblico).

In più, per l'email: la Q1 deve avere risposta **solo unendo le due fonti**.

**📚 Un po' di teoria**
- **Domanda ≠ tema.** "I meteoriti" è un tema. "Dove vengono trovati i meteoriti, e perché proprio lì?" è una domanda: si può rispondere con i dati.
- **Ipotesi** (Modulo 3): una domanda si può scrivere come un'affermazione da mettere alla prova. Ad esempio: "La maggior parte dei meteoriti viene trovata dove è facile vederli (deserti, ghiacci), non dove ne cadono di più". Se i dati dicono il contrario, l'ipotesi è **smentita**, e va bene lo stesso: anche quello è un risultato.
- **Variabili:** sono le colonne che usi. Ad esempio *luogo* (dove), *anno*, *peso*, *"visto cadere" o "trovato"* (nei dati NASA c'è proprio una colonna così: *Fell* = qualcuno l'ha visto cadere, *Found* = trovato dopo, per caso).

**✍️ Cosa devi fare tu**
Pensaci un attimo: **che cosa ti incuriosisce dei meteoriti?** Scrivimi anche solo una o due curiosità, con parole tue, anche ingenue (es. "ne cadono di più in certi posti?", "quelli più grandi dove sono?"). Partendo da quelle, ti aiuto a trasformarle in domande come le vuole il prof.

**Sara (22:14:16):**

i meteoriti cadono spesso negli stessi posti o in posti con caratteristiche in comune? perchè? che cosa accade dopo il loro impatto? come cambia l'ambiente se cambia?

**Claude (22:14:34):**

Belle domande! Ti rispondo prima come scienza, poi vediamo quali si possono trasformare in domande "da dati".

**🔭 La scienza, in breve**
- **Cadono negli stessi posti?** No. I meteoriti cadono in modo quasi **uniforme** su tutta la Terra, e circa il 70% finisce in mare.
- **Ma vengono *trovati* sempre negli stessi posti:** deserti (Sahara, Oman) e **Antartide**. Il motivo è che lì una pietra scura su sabbia o ghiaccio si vede bene, non si rovina con la pioggia e il ghiaccio la "accumula". Quindi la mappa dei meteoriti mostra soprattutto **dove li cerchiamo**, non dove cadono.
- **Dopo l'impatto:** quasi tutti sono piccoli (sassi da pochi grammi a qualche kg) e non cambiano nulla. Solo quelli enormi lasciano **crateri** (ne sono confermati circa 200 al mondo) o, rarissimamente, cambiano il clima, come quello dei dinosauri 66 milioni di anni fa.

**📚 Un po' di teoria: il "bias di osservazione"**
È quando i dati non mostrano la realtà ma **il modo in cui sono stati raccolti**. I meteoriti ne sono un esempio perfetto, ed è un ottimo argomento da spiegare all'orale.

**🧩 Le tue curiosità, trasformate in domande**
- **Q1 (principale):** *I meteoriti vengono trovati dove cadono, o dove è facile trovarli?*
 → Si risponde **unendo** i meteoriti NASA con una mappa dei climi della Terra (deserto, ghiaccio, foresta...): per ogni meteorite si guarda in che tipo di ambiente si trova. Confronti quelli **visti cadere** (*Fell*) con quelli **trovati dopo** (*Found*).
- **Q2:** *I meteoriti visti cadere sono vicini a dove vive la gente?* → si unisce con la **densità di popolazione**.
- **Q3:** *I due elenchi (NASA e Meteoritical Bulletin) sono d'accordo su nomi, pesi e anni?* → è la "misura della qualità" che chiede il prof.

**E l'ambiente dopo l'impatto?** È una domanda bellissima, ma non ci sono dati "riga per riga" su come cambia l'ambiente. Si può usare come **contesto** nell'introduzione (crateri, dinosauri), non come domanda.

**✍️ Cosa devi fare tu**
Leggi Q1, Q2 e Q3 e dimmi: **ti tornano? Le capisci?** Se una non è chiara, o vuoi cambiarla, dimmelo. Sono le tue domande, devono convincere prima di tutto te.

**Sara (22:16:21):**

le domande mi tornano e mi piacciono molto, confermo!

**Claude (22:16:45):**

Perfetto, domande confermate! Le ho salvate.

## Passo 3 · Trovare i dati

**📋 Cosa chiede il prof**
- Nel repository, nella cartella `raw/`, i **file originali così come li hai scaricati**, senza toccarli. Così il prof può ripartire da lì e controllare tutto.
- Per ogni file: **chi lo pubblica, da dove viene, quando l'hai scaricato**.

**📚 Un po' di teoria: i 2 tipi di dati che useremo**
- **Tabelle** (righe e colonne, file CSV): ogni riga è una cosa. Esempio: un meteorite.
- **Mappe "a quadretti"** (dati *raster*): il mondo diviso in una griglia di quadratini da 1 km, e ogni quadratino ha un valore (il tipo di clima, quante persone ci vivono). Per collegare un meteorite a una mappa si guarda **in quale quadratino cade** il punto con le sue coordinate. Si chiama **integrazione spaziale**, ed è proprio l'esempio che fa il prof nell'email.

**🗂️ Le 4 fonti che servono**
1. ☄️ **Meteorite Landings**: [data.nasa.gov](https://data.nasa.gov/dataset/meteorite-landings) (tabella, ~45.000 meteoriti). Fonte principale.
2. 📖 **Meteoritical Bulletin Database**: lpi.usra.edu/meteor (tabella). Il registro ufficiale, per la Q3.
3. 🌍 **Mappa dei climi Köppen-Geiger** (Beck et al., 2023, rivista *Scientific Data*): [figshare](https://figshare.com/articles/dataset/High-resolution_1_km_K_ppen-Geiger_maps_for_1901_2099_based_on_constrained_CMIP6_projections/21789074) (mappa). Per la Q1: deserto, ghiaccio, foresta...
4. 👥 **Popolazione mondiale GHSL** (Commissione Europea, JRC): [human-settlement.emergency.copernicus.eu](https://human-settlement.emergency.copernicus.eu/ghs_pop2023.php) (mappa). Per la Q2.

**✍️ Cosa devi fare tu adesso**
Il computer su cui lavoro io non può aprire questi siti. **Ti appare una scheda per autorizzarli: premi "Consenti".** Poi scarico i file, li metto in `raw/` con la descrizione e ti mostro cosa c'è dentro prima di andare avanti.

**Claude (22:18:05):**

Siti autorizzati, grazie! Ecco come è andata.

**☄️ Fonte 1, NASA: scaricata ✅**
L'ho salvata in meteorite-landings_nasa_downloaded-2026-12-15.csv. Per ora **non** la metto su GitHub, perché prima dobbiamo controllare la licenza (è il passo 4, e la NASA scrive "License not specified").

*Cosa c'è dentro:* **45.716 meteoriti**, una riga ciascuno. Le colonne sono: nome, tipo di roccia, peso in grammi, *Fell/Found*, anno, latitudine e longitudine. Esempio di una riga: *"Yamato 791012, H4, 14,56 g, Found, 1979, Antartide"*.

*Primi numeri interessanti:*
- Solo **1.107** sono stati visti cadere (*Fell*); **44.609** sono stati trovati dopo (*Found*). La tua Q1 parte già bene!
- Il più pesante è **Hoba** (Namibia): 60 tonnellate.

*Primi problemi* (li sistemeremo nel passo di pulizia, l'Esercizio 4):
- 7.315 meteoriti **senza coordinate**;
- 6.214 con coordinate **0,0**, cioè un punto nell'oceano: quasi certamente vuol dire "non so";
- un anno **2101** (impossibile) e alcuni anni molto antichi.

Sono proprio i problemi che il prof vuole vederti trovare e misurare 👍

**📖 Fonte 2, Meteoritical Bulletin: serve il tuo aiuto ✋**
Il sito ha un controllo anti-robot, quindi io non posso entrare, ma tu dal tuo browser sì. È anche una buona occasione per fare tu un pezzo del lavoro (utile per l'orale):
1. Apri **https://www.lpi.usra.edu/meteor/metbull.php**
2. Lascia tutti i filtri vuoti, così ottieni *tutti* i meteoriti, e premi **Search**
3. Cerca l'opzione per **scaricare i risultati** (di solito "tab-delimited" o "download")
4. **Caricami il file qui in chat** e annota la data di oggi

Se non trovi l'opzione per scaricare, mandami uno screenshot della pagina e ti guido io.

(Le due mappe, climi e popolazione, le scarichiamo quando servono, nel passo dell'integrazione.)

**Sara (22:22:38):**

*[attached: `image.png`]*

**Claude (22:22:47):**

Perfetto, sei nella pagina giusta! E c'è già una cosa interessante: in alto c'è scritto **80.790 meteoriti** validi, mentre il file NASA ne ha **45.716**. Il file NASA è fermo al 2013, quindi ne mancano circa 35.000: questa è già materia per la tua Q3 👀

**Cosa fare, nella colonna centrale "Display":**
1. Nel menu **"100 lines/page"** scegli l'opzione **più grande** (se c'è "All" scegli quella).
2. Nel menu **"Normal table"** scegli **"Tab-delimited"** (o un nome simile, tipo "text" o "download").
3. Lascia **tutto il resto com'è**: "All countries", "All classifications", nessuna casella spuntata, campo "Search Text" vuoto.
4. Premi **Search**.

Dovrebbe scaricarsi un file (o aprirsi una pagina di solo testo: in quel caso usa *File → Salva pagina come*, oppure *Ctrl+S* / *Cmd+S*). **Caricamelo qui.**

Se con il campo vuoto la ricerca non parte, o non trovi l'opzione "Tab-delimited", mandami uno screenshot dei menu aperti.

**Sara (22:24:30):**

in Normal Table le opzioni sono:

* Normal table  
* Provisional  
* Bullettin table  
* Oxygen isotopes

**Claude (22:24:38):**

Grazie! Allora in quel menu lascia **"Normal table"**. Prova invece così:

1. Apri il menu **"Link to Google Earth"** (il primo della colonna Display): se tra le opzioni c'è qualcosa come **"tab-delimited"**, **"download"** o **"text"**, scegli quella.
2. Nel menu **"100 lines/page"** scegli l'opzione più grande (es. "All" o "5000").
3. Premi **Search**.

**Se nel punto 1 non c'è nessuna opzione di download** va bene lo stesso: quando appare la tabella dei risultati, salva la pagina con **Ctrl+S** (Mac: **Cmd+S**), formato *"Pagina web, solo HTML"*, e caricami il file. Da quel file riesco a estrarre la tabella io. Se la tabella è divisa in più pagine, salvale tutte.

Se vuoi, mandami anche uno screenshot delle opzioni dei due menu, così vediamo insieme qual è la scelta migliore.

**Sara (22:25:57):**

*[attached: `meteorite-rss.php`]*

**Claude (22:26:03):**

Grazie! Questo però è il file del pulsante **RSS**: sono solo le "ultime notizie", cioè i **47 meteoriti approvati nelle ultime settimane**. A noi servono **tutti**, circa 80.000. Nessun problema, capita 🙂

Rifacciamo così, partendo dalla pagina dello screenshot di prima:
1. **Non** premere RSS (è più in basso, lascialo stare).
2. Colonna centrale **"Display"**, menu **"100 lines/page"** → scegli l'opzione più grande.
3. Premi il pulsante azzurro **Search**, sotto i menu.
4. Si apre una **tabella** con i meteoriti. Mandami uno **screenshot di quella pagina**, così vediamo insieme come salvarla.

(Curiosità utile per dopo: nel feed si vede bene il "bias di osservazione" della tua Q1. Quasi tutti sono stati **trovati** nei deserti: *Northwest Africa*, Marocco, Libia, Algeria. Solo 4 sono stati **visti cadere**.)

**Sara (22:27:16):**

premendo Search la pagina è così:

*[attached: `image.png`]*

**Claude (22:27:32):**

Ho capito: con il campo di ricerca vuoto il sito non cerca niente, e al massimo mostra 1.000 righe per pagina. Per scaricare tutti gli 80.000 meteoriti dovresti salvare **81 pagine** a mano: troppo.

**Propongo di scaricare solo i meteoriti *visti cadere* (Falls).** Sono circa 1.400, quindi bastano 2 pagine. Ed è proprio il gruppo che serve alla **Q2** ("i meteoriti visti cadere sono vicini a dove vive la gente?"). La **Q3** diventa: "NASA e Meteoritical Bulletin sono d'accordo sui meteoriti visti cadere?". All'orale lo spieghi così: *"ho limitato il confronto alle cadute osservate, perché il sito non permette di scaricare tutto il database"*. È una scelta che si dichiara nel progetto, e va bene.

**Prova così:**
1. **Search for:** scegli **Years**
2. **Search Type:** scegli **Starts with**
3. **Search Text:** scrivi **1** (vuol dire: tutti gli anni che iniziano con 1, cioè dal 1000 al 1999)
4. Spunta la casella **Falls** (a sinistra)
5. Lascia **1000 lines/pg** e premi **Search**
6. Quando appare la tabella, salva con **Ctrl+S** (Mac: **Cmd+S**)
7. Poi rifai tutto con **2** al punto 3 (gli anni dal 2000 in poi) e salva anche quella pagina.

Caricami i file salvati. Se esce di nuovo la pagina vuota, mandami uno screenshot.

**Sara (22:28:32):**

*[attached: `MetBull Search Results 20261215152818.csv`]*

**Claude (22:28:53):**

Bravissima, hai trovato da sola il download in CSV! 🎉 L'ho salvato in metbull-falls_meteoritical-society_downloaded-2026-12-15.csv.

**Cosa c'è dentro:** **1.430 meteoriti visti cadere**, dall'anno -465 al 2026. Rispetto al file NASA ci sono delle colonne in più: **Place** (regione e paese, es. *"Nordrhein-Westfalen, Germany"*) e **Status** (*Official*, *Doubtful*, *Pseudo*...).

**Un primo assaggio della Q3** (solo un'occhiata veloce, l'analisi vera la faremo dopo):
- 1.104 meteoriti sono **in tutti e due** i file;
- 327 sono **solo** nel Meteoritical Bulletin (probabilmente quelli caduti dopo il 2013, più quelli "dubbi");
- 3 sono **solo** nel file NASA. Perché? Lo scopriremo.
- Per collegarli c'è un aiuto: la colonna **Code** del Bulletin è lo stesso numero della colonna **id** della NASA (Aachen = 1 in entrambi).

**📚 Teoria: la "chiave"**
La colonna che usi per unire due tabelle si chiama **chiave**. Qui abbiamo una chiave comune, il codice, e possiamo anche controllare se i **nomi** coincidono: è un doppio controllo. Già ora vedo valori strani, ad esempio anni scritti come *"fell 1947"* invece di un numero: li sistemeremo nella pulizia.

**✍️ Una domanda per te**, che serve per la documentazione (il prof vuole i passi per riscaricare i dati): **come hai fatto a scaricare il CSV?** Che opzioni hai scelto, e dove era il pulsante? Scrivimelo con parole tue, così lo riportiamo nel repository.

Quando mi rispondi passiamo al **Passo 4: licenze**, cioè controllare se possiamo usare e pubblicare questi dati.

**Sara (22:30:48):**

una volta impostato i filtri, premuto su Search la pagina mi ha mostrato la tabella con i dati e un button Export CSV

**Claude (22:31:36):**

Perfetto, grazie! Lo scrivo nella documentazione così: *"filtri: Falls → Search → pulsante Export CSV"*.

## Passo 4 · Licenze e condizioni d'uso

**📋 Cosa chiede il prof** (Regole del corso, sezione 3)
Per ogni fonte devi:
1. trovare la **licenza**, cioè il permesso scritto dall'autore che dice cosa puoi fare con i dati;
2. controllare le **condizioni d'uso** del sito da cui li prendi;
3. **non decidere da sola** se puoi usarli: ti basi solo su quello che c'è scritto.
Se **nessuna licenza** permette di riusarli, puoi usarli solo con un **permesso scritto** dell'autore, da conservare nel repository.

**📚 Un po' di teoria**
- Le licenze più comuni sono le **Creative Commons**. Ad esempio **CC0** (fai quello che vuoi) e **CC BY** (fai quello che vuoi, ma citi l'autore).
- Per il corso il tuo grafico è un'**opera derivata** dai dati, quindi la licenza deve permettere di "trasformarli".
- **"Nessuna licenza" NON vuol dire "libero"**: vuol dire "tutti i diritti riservati".

**🔍 Cosa ho trovato**
- ☄️ **NASA**: la pagina dice *"License not specified"*. La NASA spiega che i dati non suoi sono forniti "così come sono" e invita a *"verificare i diritti d'uso presso la fonte originale"* ([pagina licenze NASA](https://science.data.nasa.gov/about/license)). E la fonte originale è proprio la Meteoritical Society.
- 📖 **Meteoritical Bulletin**: l'accesso è libero, ma l'unica indicazione è *"Copyright Meteoritical Society"*, senza nessuna licenza ([scheda re3data](https://www.re3data.org/repository/r3d100011756)).

**In pratica:** per entrambe le fonti serve il **permesso scritto della Meteoritical Society**. Per fortuna basta **una sola email**, perché i dati NASA vengono da loro. Nel sito c'è il contatto *"Meteoritical Bulletin Database Editor"* (in fondo alla pagina che hai usato).

Ti chiedo come preferisci procedere nella scheda qui sotto.

**Claude (22:31:39), question with options:**

**Come procediamo con la licenza dei dati sui meteoriti?**

- Chiedere il permesso via email (recommended): Ti preparo un'email in inglese per il Database Editor; la invii tu. Intanto continuiamo a lavorare, senza pubblicare i dati su GitHub.
- Cercare un'altra fonte con licenza: Cerco dati sui meteoriti con licenza aperta (es. Wikidata, CC0). Più lavoro adesso, ma nessuna attesa.
- Chiedere prima al prof: Ti preparo una domanda breve per il prof su come gestire fonti senza licenza.
- Reason for the recommendation: È ciò che le regole del corso prevedono, ci teniamo i dati migliori e non blocca il lavoro mentre aspetti la risposta.

**Sara (22:36:29), chosen option:** Chiedere il permesso via email

**Claude (22:36:41), e-mail draft on a card:**

Bozza dell'email per il Meteoritical Bulletin Database Editor, per chiedere il permesso di usare i dati.

> **Subject:** Permission to use Meteoritical Bulletin Database data in a university project
>
> Dear Meteoritical Bulletin Database Editor,
>
> I am a student at the University of Milano-Bicocca (Italy), attending the course Data Visualization 2026/27. For my individual project work I would like to study where meteorites are observed to fall and where they are found, and I would like to use data that come from the Meteoritical Bulletin Database.
>
> I could not find a licence for the data, so, as the rules of my course require, I am writing to ask for your written permission. The data are:
>
> 1. The list of observed falls that I exported from the Meteoritical Bulletin Database (search with the "Falls" option, "Export CSV", 15 December 2026, 1,430 records).
> 2. The "Meteorite Landings" dataset published on data.nasa.gov, which states that its data come from The Meteoritical Society.
>
> I would like to:
> - clean the data and combine them with other open data (a world climate map and population data);
> - make charts and maps from them, for a non-commercial university project;
> - publish the raw data, my transformations and the charts in a public GitHub repository, so that my instructor can check my work.
>
> I will credit The Meteoritical Society and the Meteoritical Bulletin Database as the source in every chart and in the repository, and I will state every change I made to the data. If you prefer that I do not publish the data files themselves, I will publish only the link and the steps to download them.
>
> Could you tell me whether this is possible, and how you would like the source to be credited?
>
> Thank you very much for your time and for maintaining the database.
>
> Kind regards,
> Sara Lo Russo
> University of Milano-Bicocca

**Claude (22:36:48):**

Ecco la bozza dell'email per il **Meteoritical Bulletin Database Editor** (qui sopra). **Mandala tu**, dalla tua email universitaria: l'indirizzo lo trovi cliccando *"the Meteoritical Bulletin Database Editor"* in fondo alla pagina del database. Prima di inviarla rileggila, così sai cosa hai chiesto: all'orale te lo potrebbero domandare.

**Cosa chiede l'email, in breve:** il permesso di usare i dati, di fare grafici e di pubblicarli su GitHub per un progetto universitario non commerciale, citando sempre la fonte. Se non vogliono che pubblichiamo i file, ci basta mettere il link e i passi per scaricarli.

**Mentre aspetti la risposta** andiamo avanti lo stesso, ma **senza** mettere i dati su GitHub. Quando l'hai mandata, scrivimi "inviata" e passiamo al **Passo 5: guardare la qualità dei dati**. È la base dell'Esercizio 4, il primo obbligatorio che ci manca.

**Sara (22:41:56):**

ho inviato l'email, procediamo

**Claude (22:42:22):**

Ottimo! Quando arriva la risposta, inoltramela: andrà salvata nel repository (senza i dati personali di chi la firma).

## Passo 5 · Guardare i dati e fare un piano (Esercizio 4, parte 1)

**📋 Cosa chiede il prof**
L'Esercizio 4 è **obbligatorio** e ha 4 parti: **piano → pulizia → registro (log) → limiti**. Oggi facciamo solo la prima: **guardare i dati e scrivere il piano *prima* di cambiare qualsiasi cosa**. Il prof chiede esplicitamente di fare *"controlli a caso su righe intere"*.

**📚 Un po' di teoria: la checklist del Modulo 5**
Sono 8 controlli, da fare in quest'ordine:
1. **Struttura**: una riga = un meteorite? Le intestazioni sono giuste?
2. **Tipo e formato**: i numeri sono numeri? (es. l'anno *"fell 1947"* non lo è)
3. **Unità di misura**: grammi ovunque? Coordinate sempre in gradi?
4. **Valori mancanti**: celle vuote, oppure "finti" valori come le coordinate 0,0
5. **Più valori in una cella**: es. *"Nordrhein-Westfalen, Germany"* = regione + paese
6. **Scrittura**: lo stesso nome scritto in modi diversi
7. **Ambiguità**: due cose diverse con lo stesso nome
8. **Duplicati**: sempre **per ultimi**, dopo aver verificato che siano davvero la stessa cosa

**🤖 Una nota importante sull'AI** (vale per l'orale)
Per il Learning Agreement, chiedere all'AI di *suggerire* i passi di pulizia è **permesso**. Farle *pulire direttamente* i dati è **"Restricted"**: si può, ma devi verificare a campione e dichiararlo. Per questo la pulizia vera la farai tu, e io ti guido.

**✍️ Cosa devi fare tu**
1. Apri il file NASA meteorite-landings_nasa_downloaded-2026-12-15.csv con **Google Sheets** o **Excel**.
2. Guarda **10 righe a caso**: scorri qua e là, non solo le prime.
3. Per ognuna chiediti: *c'è qualcosa di strano? manca qualcosa?*
4. Scrivimi cosa hai notato, anche solo 2 o 3 cose, con parole tue.

E dimmi anche **quale programma preferisci usare** per la pulizia: Google Sheets / Excel (più semplice, con le formule) oppure Python (te lo scrivo io, ma poi devi saperlo spiegare). Io ti consiglio **Google Sheets**: è l'esempio del corso ed è il più facile da spiegare all'orale.

**Sara (23:07:18):**

riga 39: 
Northwest Africa 5815  
il campo mass ha un valore con la virgola (gli altri che noto sono interi)  
reclat ha valore 0.00  
il campo year è vuoto

riga 55:  
Atemajac  
il campo mass ha un valore con la virgola (gli altri che noto sono interi)

riga 57:  
Atoka  
il campo mass ha un valore con la virgola (gli altri che noto sono interi)

riga 95:  
Belville  
il campo mass è vuoto

riga 218:  
Crescent  
il campo mass ha un valore strano 78400000000000000, molto alto rispetto agli altri

riga 369:  
Hashima  
il campo mass ha un valore strano 11105999999999900, molto alto rispetto agli altri

riga 387:  
Hoxie  
il campo mass ha un valore strano 26610000000000000, molto alto rispetto agli altri

riga 394:  
Ibrisim  
il campo mass è vuoto

riga 522:  
Cumulus Hills 04075  
il campo reclat è vuoto

riga 1640  
Allan Hills 03541  
i campi reclat, reclong, GeoLocation sono vuoti

riga 1641  
Allan Hills 03542  
i campi reclat, reclong, GeoLocation sono vuoti

da riga 1657(Allan Hills 09004) a riga 1669(Allan Hills 10912):  
i campi reclat, reclong, GeoLocation sono rispettivamente: 0.00, 0.00, (0.0, 0.0)

da riga 1640(Allan Hills 03541) a 3408(Allan Hills A81317)  
i nomi sono tutti Allan Hills + un numero, ma il nome davanti è uguale per tantissimi

riga 4264:  
Cumulus Hills 04064  
i campi reclat, reclong, GeoLocation sono vuoti

riga 3478(Asuka 8601) dopo ci sono tantissime righe con lo stesso nome e il numero diverso però ogni tanto in mezzo ho trovato altre righe per poi continuare con Asuka, come:  
riga 3563 (Cumulus Hills 04057)  
riga 3657 (Cumulus Hills 04058)  
inoltre tutti gli Asuka (con numeri diversi) hanno stessi valori per reclat, reclong, GeoLocation  
rispettivamente: -72.00.00, 26.00.00, (-72.0, 26.0)

**Claude (23:07:48):**

Lavoro bellissimo, Sara! Hai trovato quasi tutti i problemi veri, e uno che è una **trappola** molto istruttiva. Vediamoli uno per uno.

**✅ Problemi veri (finiranno nel piano)**
- **Massa vuota** (Belville, Ibrisim) e **anno vuoto** (NWA 5815) → *valori mancanti* (punto 4 della checklist).
- **Coordinate vuote** (Cumulus Hills, Allan Hills 03541...) → *valori mancanti*.
- **Coordinate 0,0** (NWA 5815, Allan Hills 09004...) → sono **mancanti travestiti**: lo 0,0 è un punto nell'oceano Atlantico, nessun meteorite viene trovato lì. Sono 6.214 righe! È il problema più importante per le tue Q1 e Q2.
- **Tutti gli Asuka con le stesse coordinate** (-72, 26): ottima osservazione. Sono 1.505! Vuol dire che per quei meteoriti la posizione è quella **della zona di raccolta in Antartide**, non del punto esatto. Non è un errore, ma un **limite di precisione**, e va scritto nei limiti.

**🤔 Non sono errori**
- **Allan Hills + numero, Asuka + numero:** in Antartide e nei deserti si trovano migliaia di meteoriti nella stessa zona, quindi la regola ufficiale li chiama *"nome del luogo + numero"*. Sono meteoriti **diversi**, non doppioni. Ecco perché il prof dice *"i duplicati per ultimi, dopo aver verificato che siano davvero la stessa cosa"*.
- **Masse con la virgola:** è normale, la massa è in grammi con i decimali (es. 94,2 g). Anzi, la maggior parte le ha.

**⚠️ La trappola: le masse enormi**
Nel file originale Crescent pesa **78.400000000000006** grammi, cioè 78,4 g. Ma **Google Sheets in italiano** legge il punto come separatore delle migliaia e lo trasforma in *78 milioni di miliardi*! Lo stesso vale per *-72.00.00*. Il problema non è nei dati: è nel modo in cui il programma li ha **importati**. È proprio il punto 3 della checklist, **convenzioni**: punto o virgola per i decimali.

👉 **Come sistemarlo:** in Google Sheets vai su *File → Impostazioni → Impostazioni internazionali → **Stati Uniti*** → Salva, e poi importa di nuovo il file. Controlla che Crescent ora mostri 78,4.

📝 Annota questa cosa: è un ottimo esempio da raccontare all'orale (*"ho scoperto che il programma leggeva male i decimali"*).

**Prossimo passo:** quando hai reimportato il file, scriviamo insieme il **piano di pulizia** usando la tabella del corso. Dimmi solo "fatto".

**Sara (23:11:38):**

ho modificato in Stati Uniti ma il valore di Crescent è uguale

**Claude (23:11:46):**

Normale: cambiare l'impostazione **non ricalcola** i numeri già importati. Quelli sono già stati letti male, e bisogna **importare di nuovo** il file *dentro lo stesso foglio* che adesso è impostato su Stati Uniti. Fai così:

1. Resta nel foglio dove hai appena messo **Stati Uniti**.
2. Menu **File → Importa → Carica**, e scegli il file CSV della NASA.
3. Nella finestra che si apre:
   - **Posizione di importazione:** *Sostituisci foglio corrente*
   - **Tipo di separatore:** *Virgola*
   - **Converti testo in numeri, date e formule:** lascia la spunta ✓
4. Premi **Importa dati**.

Ora Crescent (colonna *mass (g)*) dovrebbe mostrare **78,4** o 78.4.

⚠️ Attenzione: se invece apri il CSV con doppio clic da Google Drive, si crea un **foglio nuovo**, che torna in italiano e rifà lo stesso errore. L'impostazione vale per **un foglio alla volta**.

Dimmi se ora va.

**Sara (23:13:09):**

ora mostra 78.4

**Claude (23:13:23):**

Perfetto, risolto! 🎉 Ricordati di segnarlo: sarà la **riga 1 del tuo log** (*"importato il CSV in Google Sheets con impostazioni Stati Uniti, perché in italiano i decimali venivano letti male"*).

## Passo 6 · Scrivere il piano di pulizia

**📋 Cosa chiede il prof**
Una tabella con 3 colonne, scritta **prima** di cambiare qualsiasi cosa:

| Problem | Task (checklist item) | Priority |
|---|---|---|
| il problema che hai visto | quale degli 8 punti della checklist | alta / media / bassa |

(il prof la vuole in inglese, ma puoi scriverla prima in italiano e la traduciamo insieme)

**📚 Un po' di teoria: come si decide la priorità**
La priorità dipende dalle **tue domande**, non dal problema in sé:
- **Alta** = senza sistemarlo non puoi rispondere a Q1, Q2 o Q3. Per esempio le coordinate servono per sapere *dove* si trova un meteorite (Q1, Q2).
- **Media** = influisce sui risultati, ma meno.
- **Bassa** = è un difetto, ma non tocca le tue domande. Per esempio la massa mancante: nessuna delle tue domande parla di peso.

E una regola d'oro (Modulo 5): **pulire senza perdere informazioni**. Una riga con le coordinate 0,0 non si cancella: si **segna** come "coordinate mancanti", così sai sempre quante sono e perché le hai escluse.

**Esempio di una riga già fatta:**
| Problem | Task | Priority |
|---|---|---|
| 6,214 rows have coordinates 0,0 (a point in the ocean): fake values meaning "unknown" | 4 · NULL values: mark them as missing, do not delete the rows | High (Q1, Q2 need the location) |

**✍️ Cosa devi fare tu**
Scrivi le altre righe partendo da quello che hai trovato: massa vuota, anno vuoto, coordinate vuote, Asuka con le stesse coordinate, il problema dei decimali... Per ognuna scegli **il punto della checklist** e **la priorità**, e prova a dire **perché**. Mandamela qui: la controlliamo insieme. Non preoccuparti di sbagliare, è proprio così che si impara 🙂

**Sara (23:16:53):**

Tutti gli Asuka con le stesse coordinate  
TASK 8  
media

**Claude (23:17:04):**

Buon inizio! Ti correggo il punto della checklist e ti spiego perché, così all'orale sai difenderlo.

**Perché non è il punto 8 (duplicati)**
Un duplicato è **la stessa cosa scritta due volte**. Gli Asuka invece sono meteoriti **diversi**: hanno nomi diversi (*Asuka 8601, 8602...*), pesi diversi e tipi diversi. Hanno solo la stessa posizione, perché è stata scritta quella **della zona di raccolta** invece del punto esatto.

**Il punto giusto è il 3 · Convenzioni di misura**
Non tutte le righe misurano la posizione allo stesso modo: alcune danno il **punto esatto** (es. Aachen, in Germania), altre il **centro di una zona** grande decine di km (Asuka, in Antartide). È una differenza di **precisione**.

**La priorità: "media" va bene ✓**
Per la Q1 conta in che *tipo di ambiente* si trova il meteorite: tutta quella zona è ghiaccio antartico, quindi anche con una posizione approssimata la risposta non cambia. Però va **segnato** e scritto nei **limiti**.

Ecco la tua riga sistemata:
| Problem | Task | Priority |
|---|---|---|
| 1,505 Asuka meteorites share the same coordinates (-72, 26): position of the collection area, not of the find | 3 · Measurement conventions: flag rows with approximate coordinates; write it in the limits | Medium (Q1 needs only the type of environment) |

**Vai avanti con le altre:** massa vuota, anno vuoto, coordinate vuote, il problema dei decimali in Google Sheets. Anche una alla volta va benissimo.

**Sara (23:18:04):**

massa vuota, anno vuoto, coordinate vuote 
task 4  
alta

**Claude (23:18:12):**

Punto 4 (valori mancanti) è **giusto** ✓ per tutte e tre! Sulla priorità però ti propongo di **dividerle in tre righe**, perché non pesano allo stesso modo sulle tue domande. È proprio il ragionamento che il prof vuole vedere.

Ripensa alle domande:
- **Q1 e Q2** chiedono *dove* sono i meteoriti → servono le **coordinate**.
- **Q3** confronta NASA e Bulletin su **nomi, pesi e anni** → servono anche **massa** e **anno**, ma solo per i meteoriti *visti cadere*.

| Problem | Task | Priority |
|---|---|---|
| 7,315 rows have no coordinates | 4 · NULL values: mark as missing, keep the rows, count them | **High** (Q1, Q2) |
| 291 rows have no year | 4 · NULL values: mark as missing | **Medium** (only Q3) |
| 131 rows have no mass | 4 · NULL values: mark as missing | **Medium** (only Q3) |

(I numeri li ho contati io sul file: nel report scriveremo come li abbiamo contati.)

📌 Nota che qui non "riempiamo" i vuoti inventando valori: li **segniamo e contiamo**. Così nei limiti potrai scrivere, per esempio, *"il 16% dei meteoriti è escluso dalla Q1 perché non ha coordinate"*.

**Ultima riga che manca:** il problema dei **decimali** in Google Sheets. Secondo te quale punto della checklist è, e che priorità ha? (Suggerimento: rileggi i punti 2 e 3.)

**Sara (23:18:45):**

il problema dei decimali  
task 2  
alta

**Claude (23:19:09):**

**Giusto!** ✓ Punto 2 (tipo e formato) e priorità **alta**, perché rovinava sia le masse sia le **coordinate** (il *-72.00.00*), quindi Q1 e Q2. Va anche bene dire punto 3 (convenzioni: punto o virgola), ma il 2 è più preciso, perché il risultato era un *numero sbagliato*.

Ho messo insieme tutte le righe che hai fatto nel file cleaning-plan-draft.md. Sono **7 problemi**, compreso quello dei nomi tipo "Allan Hills", che hai giustamente controllato e che *non* sono duplicati.

**Dove siamo arrivati stasera** 💪
Tema ✓ · Domande ✓ · Dati scaricati ✓ · Email per la licenza ✓ · Metà del piano di pulizia ✓

**La prossima volta** (anche domani, con calma):
1. Fai lo stesso controllo a caso sul file del **Meteoritical Bulletin**. Un indizio: c'è un **anno scritto in modo strano**.
2. Un indizio anche sul file NASA: c'è un meteorite trovato in un **anno impossibile**. Riesci a trovarlo? (Suggerimento: ordina la colonna *year*.)

Poi completiamo il piano e passiamo alla **pulizia vera**, fatta da te in Google Sheets.

**Sara (23:21:43):**

sul foglio NASA:  
Northwest Africa 7701 ha anno 2101  
task 2  
alta

**Claude (23:21:56):**

Trovato! 🎯 Il 2101 è nel futuro, quindi è sicuramente un errore (forse un errore di battitura per 2010 o 2011).

**Punto della checklist:** il 2 va bene ✓. Il numero è scritto correttamente, ma è un valore **fuori dall'intervallo possibile**: i controlli di "tipo e formato" servono anche a questo.

**La priorità però è bassa, non alta.** Ecco il ragionamento:
- è **1 sola riga** su 45.716;
- è un meteorite **trovato** (*Found*), e la Q3, l'unica che usa l'anno, riguarda solo quelli **visti cadere**.
Quindi non cambia nessuna delle tue risposte. All'orale potresti dire: *"la priorità dipende da quanto il problema tocca le mie domande, non da quanto è grave in sé"*.

**Come si sistema:** non si inventa l'anno. Lo si cerca nella **fonte originale**: scrivi *Northwest Africa 7701* nella ricerca del Meteoritical Bulletin (Search for: Names). Se lì c'è l'anno giusto, lo correggi e lo scrivi nel log, altrimenti lo segni come mancante. È anche un bell'esempio di come **una seconda fonte aiuta a correggere la prima**.

L'ho aggiunto al piano come riga 8: cleaning-plan-draft.md. Manca solo il controllo del file del Bulletin.

**Sara (23:23:31):**

anno giusto: 2010 dal sito originale

*[attached: `Screenshot 2026-12-15 alle 23.23.08.png`]*

**Claude (23:23:42):**

Perfetto, **2010**: hai appena fatto il tuo primo **controllo incrociato tra due fonti** 🎉 Il Bulletin conferma anche gli altri dati: tipo CK6 e 55 g, uguali alla NASA. Quindi era proprio solo un errore di battitura nell'anno.

Ho salvato il tuo screenshot come **prova**: metbull-nwa-7701_checked-2026-12-15.png. Ho anche aggiornato la riga 8 del piano. Nel log poi scriverai: *"NWA 7701: year 2101 → 2010, source: Meteoritical Bulletin, checked 15/12/2026"*.

📌 Nota anche una cosa: questo meteorite ha le coordinate **0,0**. Rientra già nella riga 2 del piano.

Per stasera il piano del file NASA è **completo** (8 righe). La prossima volta guardiamo il file del Bulletin e poi si comincia a pulire. Buona notte! 🌙
