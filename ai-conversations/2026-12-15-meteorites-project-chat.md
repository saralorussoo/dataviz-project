# Conversation: restarting the project and choosing how to work (project chat)

- **Date:** 15 December 2026, 21:38 to 22:04 (Italian time)
- **Tool and model:** Claude (Anthropic); model version not recorded for this date, in a Claude project on claude.ai
- **Phase and purpose:** Find (overview of the project work, topic ideas from the data sites suggested by the professor)
- **Appendix A:** row 1
- **In this file:** 6 messages by Sara, 9 messages by Claude, 1 question with options, 1 option chosen by Sara
- **Left out:** 7 automatic notices that a message was passed on (not shown)
- **Redactions:** none

Transcript exported by Claude from the project, message by message, with the original wording. The conversation is mostly in Italian. Tool calls and the internal work of Claude (reading files, running code) are not part of the visible conversation. Attached files are listed by name. The work of this day took place both in the project chat and in the project thread: the other part is in [`2026-12-15-meteorites-thread.md`](2026-12-15-meteorites-thread.md). The first message of the project chat opened this thread, so it appears in both files.

---

**Sara (21:38:17):**

nuova attività, possiamo resettare tutto e rifare tutto da capo? non ci ho capito niente di quello che hai fatto

**Claude (21:38:23), question with options:**

Finora sul repository GitHub ci sono l'Esercizio 1 (completato), i dati ECDC sui superbatteri con la pulizia e 4 grafici esplorativi, le sezioni 1, 3 e 5 del project work e una bozza dell'Esercizio 4. Cancellare il lavoro già pubblicato (merged) è difficile da annullare.

**Prima di cancellare qualcosa: cosa intendi con "resettare tutto"?**

- Spiegami tutto da zero (recommended): Non cancello niente. Ti spiego passo passo, in modo semplice, cosa c'è e perché, poi decidi tu.
- Ricomincia insieme, tenendo i file: Rifacciamo il percorso un passo alla volta con te, riusando o riscrivendo i file man mano.
- Cancella e riparti da capo: Svuoto il repository (tranne l'Esercizio 1) e ripartiamo anche dalla scelta del tema.
- Reason for the recommendation: Così capisci cosa c'è prima di buttarlo via, e non perdi lavoro che potrebbe servirti per l'esame.

**Sara (21:38:29), chosen option:** Cancella e riparti da capo

**Claude (21:38:37):**

Va bene, preparo il reset del progetto (tengo solo l'Esercizio 1) e poi ripartiamo insieme, un passo alla volta.

**Claude (21:39:41):**

La pulizia del repository è pronta nella [PR 14](https://github.com/saralorussoo/dataviz-project/pull/14) e resta solo l'Esercizio 1: scrivi "vai" nel thread per applicarla. Poi si riparte dal tema: vuoi tenere la resistenza agli antibiotici o sceglierne uno nuovo?

**Sara (21:47:19):**

vai  
azzera tutto anche la scelta del tema, l'esercizio 1 dimmi veloce cos'era

**Claude (21:47:25):**

Fatto, azzero tutto, anche il tema. L'Esercizio 1 era il tuo "personal statement" del Learning Agreement: una breve presentazione in inglese su chi sei, cosa ti aspetti dal corso e come userai l'AI (Claude) nel progetto. È già consegnato, quindi non devi rifarlo.

**Claude (21:47:43):**

Il repository ora è vuoto, con dentro solo l'Esercizio 1, e anche il tema è azzerato. Per ripartire, dimmi due o tre argomenti che ti incuriosiscono, anche vaghi, e ti propongo 3 idee semplici tra cui scegliere.

**Sara (21:52:00):**

ho aggiunto l'email che ha scritto il prof con dei suoi suggerimenti, dimmi ok quando hai letto

**Claude (21:52:11):**

Ok, letta. In breve il prof non vuole più progetti che confrontano medie nazionali (come il vecchio sui superbatteri): servono dati "singoli" (persone, eventi, luoghi, annunci…) da unire a una seconda fonte diversa, misurando quanti record si collegano bene. Ne terrò conto nelle idee di tema.

**Sara (21:54:47):**

parti facendomi una panoramica generale sul progetto da svolgere, come va fatto e l'obiettivo

**Claude (21:55:15):**

**Obiettivo:** scegli una domanda, trovi dei dati che possono rispondere, li sistemi e rispondi con dei **grafici** che raccontano una storia. Il prof vuole vedere *come* ci sei arrivata.

**Cosa consegni**
1. **Un PDF in inglese** (circa 15-25 pagine) fatto con il template del corso, con queste sezioni: domande di ricerca, dati, fonti e licenze, metodo, risultati, grafici (con **almeno 2 strumenti diversi**), risposta e limiti, esercizi, licenza, più l'Appendice A sull'uso dell'AI.
2. **Il repository GitHub**, con i dati originali, le modifiche e i grafici.

**Requisiti del prof (dalla sua email):** dati a livello di singola riga (persone, eventi, luoghi…) più una seconda fonte diversa da collegare. La domanda deve avere risposta solo unendo le due, e devi misurare quante righe si abbinano e quante no.

**Esercizi:** sono obbligatori l'1 (già fatto), il 4, il 7 e l'11. Gli altri valgono +0,5 punti ciascuno, fino a +2.

**Tempi:** mandi una bozza con tutte le sezioni, il prof risponde entro 7 giorni, poi carichi la versione finale entro l'appello (22 gennaio, 8 febbraio o 26 febbraio 2027).

**AI:** puoi usarla, ma va dichiarata. Alcune parti, come l'interpretazione dei risultati, vanno scritte con parole tue.

**Il percorso:** tema → domanda → dati → pulizia → collegamento → grafici → PDF. Per partire dal tema, dimmi due o tre argomenti che ti incuriosiscono.

**Sara (21:58:56):**

lavoriamo in questo modo:  
per ogni step che andremo a fare uno alla volta mi spiegherai in modo molto semplice cosa chiede il prof, cosa devo fare mi spieghi un po' di teoria(se c'è o se serve)  
andiamo piano piano in modo tale che oltre a svolgere semplicemente il progetto io capisca, soprattutto nelle parti che devo svolgere da sola  
perché se devo affrontare un esame orale so bene cosa dire.  
okay?

**Claude (21:59:04):**

Okay, lavoriamo così: un passo alla volta, e per ognuno ti spiego cosa chiede il prof, cosa devi fare tu e la teoria che serve. Il primo passo è il tema e te lo preparo in questo formato.

**Claude (21:59:26):**

## Passo 1 · Il tema

**📋 Cosa chiede il prof**
Un tema con dati pubblici **a livello di singola riga** (una riga per ogni evento, persona o luogo), da collegare a **una seconda fonte diversa**. Il tema lo scegli tu.

**📚 Un po' di teoria** (utile all'orale)
- **Dato aggregato e dato granulare.** "In Italia nel 2024 ci sono stati 300 incidenti" è un dato *aggregato*, cioè un numero che ne riassume tanti. "Il 3 marzo alle 8:15, in via Roma 12, uno scontro tra due auto" è un dato *granulare*, con una riga per ogni evento. Il prof vuole il secondo, perché è lì che compaiono i problemi veri: errori, duplicati, valori mancanti.
- **Fallacia ecologica.** Se i paesi che bevono più caffè hanno più premi Nobel, non vuol dire che *chi* beve caffè vince il Nobel. La media di un gruppo non dice niente sulle singole persone. È per questo che il prof rifiuta i confronti tra paesi.
- **Integrazione dei dati.** Significa collegare due tabelle attraverso qualcosa che hanno in comune, come un luogo, una data o un codice. Per esempio ogni terremoto (fonte 1) con le scuole del comune colpito (fonte 2). Spesso le due tabelle non combaciano del tutto, e il prof vuole che tu misuri quanto.

**✍️ Cosa devi fare tu**
Dimmi **due o tre argomenti** che ti incuriosiscono, per esempio salute, animali, cibo, clima, musica o sport. Ti propongo **3 idee concrete**, ognuna con le due fonti di dati già trovate, e poi scegli tu.

**Sara (22:02:56):**

per ogni sito che ha proposto il prof da cui estrarre dati, elencami almeno 5 topic interessanti che posso approfondire

**Claude (22:04:24):**

Ecco l'elenco, con 5 idee per ciascuno dei 26 siti del prof. 🟢 vuol dire dati a riga singola, adatti come base. 🟡 vuol dire medie, buone solo come seconda fonte. ⭐ segna i temi scientifici o medici. Per te i siti più promettenti sono Ministero della Salute, ISPRA, NASA e Wikidata. Segna 2 o 3 idee che ti incuriosiscono e le guardiamo da vicino.

*[attached: `topic-per-sito.md`]*
