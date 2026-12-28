# Conversation: Exercise 5, how the publishers judge the quality of the data

- **Date:** 28 December 2026, 11:16 to 11:45 (Italian time)
- **Tool and model:** Claude (Anthropic), Claude Opus 5.6, thread «Confrontare la qualità dei dati», in a Claude project on claude.ai
- **Phase and purpose:** Find (two documents on data quality, comparison, report)
- **Appendix A:** row 11
- **In this file:** 1 message by Sara, 6 messages by Claude
- **Left out:** automatic notices, progress checklists and notes saved by Claude to the project memory (not shown); 5 internal messages between two Claude sessions (marked at their place, text not included)
- **Redactions:** links to private project files, replaced by the file names (3)
- **Files attached by Claude in this thread:** `05-quality-comparison-report.pdf`, `project-work-draft_v6.pdf`, `project-work-draft_v6.pptx`

Transcript exported by Claude from the project, message by message, with the original wording. The conversation is mostly in Italian; the texts for the project work are in English. Tool calls and the internal work of Claude (reading files, running code) are not part of the visible conversation. Attached files are listed by name. In this thread Claude prepared each step; Sara answered in the project chat, so Sara's answers are in [`2026-12-28-meteorites-project-chat.md`](2026-12-28-meteorites-project-chat.md). **It stops at 11:45 on 28 December 2026**: messages written after that time are not included.

---

### 28 December 2026

**Sara (11:16:59):**

facciamo gli altri esercizi, partiamo con il 5

**Claude (11:17:07):**

Leggo le istruzioni del prof e cerco i documenti sulla qualità pubblicati per i tuoi dati.

**Claude (11:19:47):**

Per l'Esercizio 5 ho trovato due documenti adatti. Il tuo primo compito è aprire il primo e leggerne due punti.

**Cosa chiede il prof.** Nell'Esercizio 4 hai giudicato tu la qualità dei dati. Qui guardi come la giudica chi li pubblica: trovi almeno due documenti, li confronti, scegli quello più adatto alla tua domanda e spieghi perché. Il risultato è un breve report in PDF.

**I due documenti**
- **A, meteoriti:** [Guidelines for Meteorite Nomenclature](https://www.lpi.usra.edu/meteor/docs/nc-guidelines.pdf) della Meteoritical Society. Sono le regole che un comitato segue prima di accettare un meteorite.
- **B, clima:** [l'articolo di Beck et al. 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10593765/). Gli autori confrontano la loro mappa con i dati di 19.643 stazioni meteo.

**Un po' di teoria.** Sono due modi diversi di controllare la qualità. A controlla ogni record **prima** di pubblicarlo, con delle regole. B misura gli errori **dopo**, confrontando il risultato con altri dati.

**Il tuo compito (solo documento A)**
1. Apri il [PDF delle Guidelines](https://www.lpi.usra.edu/meteor/docs/nc-guidelines.pdf). Se appare la verifica di sicurezza, completala tu.
2. Premi Ctrl+F (Cmd+F su Mac), cerca **7.1** e leggi l'elenco dalla (a) alla (g): è ciò che serve per far approvare un meteorite.
3. Cerca **3.4** e leggi i punti (a) e (b): dicono cosa si fa quando non si sa bene da dove viene.
4. Rispondimi qui, in italiano e con parole tue:
   - Le coordinate sono obbligatorie? Guarda bene la parola usata in 7.1 (a).
   - Quale limite che hai scritto nell'Esercizio 4 ti aiuta a capire?

Io ho potuto leggere A solo da una copia, quindi il tuo controllo sull'originale serve davvero. Poi passiamo a B.

**Licenza GHSL (popolazione), per ora non devi fare nulla.** La fonte ufficiale è il [rapporto GHSL 2023](https://publications.jrc.ec.europa.eu/repository/handle/JRC133256): i dati si possono riusare citando la fonte. Però «CC BY 4.0» lì è scritto per il documento, non per i dati. Il sito è fermo fino al 3 gennaio compreso, quindi lo controlliamo dal 4, prima che tu carichi il PDF.

*[11:26:06: internal message between two Claude sessions, text not included]*

**Claude (11:26:16):**

Hai letto bene il documento A: le coordinate non sono obbligatorie e, se la provenienza è incerta, si usa il nome della zona con un numero, oppure «Nova» con un numero.

Una precisazione: «preferably» vuol dire **preferibilmente**, non «indicativamente». Il luogo va indicato sempre, e le coordinate sono il modo preferito per farlo.

**Il collegamento con l'Esercizio 4** (la domanda rimasta aperta). Sono due limiti che avevi scritto:
- **32.807 record senza coordinate.** Le regole le preferiscono ma non le impongono, quindi un record può essere approvato anche senza.
- **12.329 record con solo una regione**, come «(Northwest Africa)». È il caso del punto 3.4: si scrive solo la zona di cui si è sicuri.

Quindi molte di queste mancanze non sono per forza errori: le regole le permettono. È una spiegazione probabile, perché le regole non dicono il motivo di ogni singolo caso.

**Adesso il documento B, la mappa dei climi.** Gli autori prendono le stazioni meteo e guardano se il clima misurato lì è uguale a quello della mappa. La percentuale di risposte giuste si chiama «classification accuracy».

**Il tuo compito**
1. Apri [l'articolo di Beck et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10593765/)
2. Premi Ctrl+F (Cmd+F su Mac), cerca **Table 2** e trova la riga **1991–2020**, il periodo della nostra mappa. Guarda la colonna **Five major classes**: sono i 5 climi del tuo grafico.
3. Cerca **slightly overestimate** e leggi da lì alla fine del paragrafo.
4. Rispondimi con parole tue:
   - Qual è la percentuale per i 5 climi?
   - In quali zone del mondo il controllo è più debole? Una di queste conta molto per i nostri meteoriti: quale, secondo te?

*[11:32:41: internal message between two Claude sessions, text not included]*

**Claude (11:32:50):**

Tutto giusto: 91,7% per i 5 climi, e l'Antartide è proprio il punto che conta. Nel tuo grafico il 65,1% dei meteoriti trovati dopo la caduta è in clima polare, cioè alle alte latitudini, dove gli autori hanno poche stazioni per controllare la mappa.

Ora hai tutto per il confronto:

| | A: regole sui meteoriti | B: mappa dei climi |
|---|---|---|
| **Chi** | Meteoritical Society | Beck et al. 2023 |
| **Per quali dati** | il database dei meteoriti | la mappa che dà il clima a ogni punto |
| **Cosa controlla** | che ogni meteorite abbia luogo, storia, massa, classificazione e un campione conservato | che il clima sulla mappa sia quello giusto |
| **Come** | un comitato approva ogni nome **prima** della pubblicazione | confronto con 19.643 stazioni, **dopo** aver fatto la mappa |
| **Dà una misura dell'errore?** | no, nei punti che abbiamo letto | sì: 91,7% giusto sui 5 climi |
| **Punto debole** | accetta record senza coordinate o con solo una regione | meno stazioni in zone tropicali, montuose e alle alte latitudini |

**Il tuo compito: scegliere.** Il prof chiede quale dei due documenti è più adatto ai tuoi dati e alla tua domanda principale: «I meteoriti si trovano dove cadono o dove è facile trovarli?». Non c'è una sola risposta giusta, conta il perché:
- **A** parla della tua fonte principale e ti dice come nasce ogni record.
- **B** ti dà un numero preciso, ma riguarda solo la mappa che hai aggiunto ai meteoriti.

Scrivimi **A oppure B** e una o due frasi sul perché, in italiano. Con la tua scelta e le tue ragioni scrivo il report in inglese e te lo faccio rileggere prima di pubblicarlo.

*[11:36:15: internal message between two Claude sessions, text not included]*

*[11:40:39: internal message between two Claude sessions, text not included]*

**Claude (11:40:55):**

Il report dell'Esercizio 5 (`05-quality-comparison-report.pdf`) è pronto da rileggere: sono 2 pagine in inglese, con la tua scelta e il tuo perché.

**Ho cambiato una cosa nella tua frase.** Hai scritto che A «spiega come nasce ogni valore». Nel report c'è «how each **record** is made and accepted»: le regole dicono come viene accettato un meteorite, non da dove viene ogni singolo numero. Ho anche aggiunto una frase mia: la tua domanda riguarda *dove* si trovano i meteoriti, quindi i limiti geografici sono quelli che contano di più.

**Il tuo compito**
1. Rileggi soprattutto la parte 3, «My choice»: è quella che devi saper spiegare a voce.
2. Nel documento A dai un'occhiata ai punti (c)–(g) di 7.1. Il report dice che chiedono massa, numero di pezzi, classificazione e dove sono conservati il pezzo principale e il campione.
3. Scrivimi «va bene», oppure cosa non ti è chiaro.

**Ho aggiornato anche le slide** (versione 6, `project-work-draft_v6.pdf`): una riga per l'Esercizio 5 nella sezione 8, due limiti in più nella sezione 2 e una riga nell'Appendice A, che ora occupa tre slide.

Non ho ancora pubblicato niente: con il tuo «va bene» metto il report nel repository GitHub.

*[11:45:01: internal message between two Claude sessions, text not included]*

**Claude (11:45:53):**

L'Esercizio 5 è finito: il [report è nel tuo repository](https://github.com/saralorussoo/dataviz-project/blob/main/exercises/05-publishers-quality/05-quality-comparison-report.pdf) ([PR 21](https://github.com/saralorussoo/dataviz-project/pull/21), già unita).

Da ora le slide giuste sono la versione 6 (`project-work-draft_v6.pptx`). Non caricarle ancora, perché mancano due cose, che non riguardano questo esercizio:
- **I link alle conversazioni del 28 dicembre** nell'Appendice A (righe 9, 10 e 11). Conviene aggiungerli tutti insieme, quando hai finito gli esercizi facoltativi.
- **La licenza GHSL.** Ho programmato un controllo per il 4 gennaio alle 10:00, quando il sito ufficiale dovrebbe essere di nuovo attivo. Ti scrivo qui cosa trovo.
