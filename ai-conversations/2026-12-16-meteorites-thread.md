# Conversation: permission from the source, MetBull export, cleaning steps 1 to 7 (project thread)

- **Date:** 16 December 2026, 14:56 to 23:27 (Italian time)
- **Tool and model:** Claude (Anthropic); model version not recorded for this date, in a Claude project on claude.ai
- **Phase and purpose:** Find (answer of the database editor, new third question) and Clean (cleaning steps and Google Sheets formulas; Claude read the full CSV exports)
- **Appendix A:** rows 1, 2, 3
- **In this file:** 16 messages by Sara, 17 messages by Claude, 1 question with options, 1 option chosen by Sara
- **Left out:** 2 progress checklists (not shown); 5 notes saved by Claude to the project memory (not shown)
- **Redactions:** technical wrapper around attached files, replaced by the file names (2); name of the Meteoritical Bulletin Database editor (1); link to a private project file, replaced by the file name (10)

Transcript exported by Claude from the project, message by message, with the original wording. The conversation is mostly in Italian. Tool calls and the internal work of Claude (reading files, running code) are not part of the visible conversation. Attached files are listed by name.

---

**Sara (14:56:40):**

ecco la risposta del Meteoritical Bulletin Database Editor

Dear Sara,

You are free to use exports from the MetBull database in any way you like. We only ask that you give credit to the Meteoritical Society and report the date that you extracted the data, along with the web address of the MetBull site.

As for the "Meteorite Landings" page, this is not something produced by the Meteoritical Society. I advise you not to use it. Instead, continue to extract the needed data directly from the MetBull database. It has all of the data supposedly in the NASA-supplied data table, but it will be up to date and citeable.

Good luck on your project, and I'd love to see it when you are done!

[redacted: name of the database editor], MetBull database editor.

*[attached: `Screenshot 2026-12-16 alle 14.55.39.png`]*

**Claude (14:57:05), question with options:**

**Con cosa sostituiamo la Q3, ora che non usiamo più il file NASA?**

- Luogo scritto vs coordinate (recommended): Q3: il paese scritto nella colonna Place coincide con il paese delle coordinate? Si unisce con una mappa dei confini (Natural Earth, libera).
- Precisione delle posizioni: Q3: quanti meteoriti hanno una posizione esatta e quanti solo la zona di raccolta, e questo cambia la risposta alla Q1?
- Tenere solo Q1 e Q2: Nessuna Q3. Il prof ne chiede almeno due secondarie, quindi poi ne servirebbe un'altra.
- Reason for the recommendation: Confronta due informazioni diverse sulla stessa riga (testo e coordinate), quindi è un vero problema di integrazione e qualità, come chiede l'email del prof.

**Claude (14:57:14):**

Ottima notizia: **il permesso c'è!** 🎉 E ci ha anche dato un consiglio importante.

**Cosa dice, in breve:**
1. ✅ I dati del **Meteoritical Bulletin** si possono usare **come vuoi**, a 3 condizioni: citare *The Meteoritical Society*, la **data** di estrazione e l'**indirizzo** del sito.
2. ❌ Il file **NASA** *non* l'hanno fatto loro, ed è vecchio: consiglia di **non usarlo** e di prendere tutto dal Bulletin, che è aggiornato.

L'ho salvata in metbull-permission_2026-12-16.md, **senza il nome di chi firma**: è una regola del corso per la copia che va nel repository. Lo screenshot originale resta fuori dal repository.

**Cosa cambia per il progetto**
- La **fonte principale** diventa il Meteoritical Bulletin. Va benissimo: ha 80.000 meteoriti invece di 45.000, e ha il permesso.
- **Q1 e Q2 restano uguali.** Per la Q1 però servono **tutti** i meteoriti (visti cadere *e* trovati), non solo le cadute.
- La **Q3** (confronto NASA/Bulletin) non regge più: ti ho messo una scheda qui sopra per scegliere con cosa sostituirla.
- **Il piano di pulizia non è sprecato.** Il Bulletin ha la stessa origine della NASA, quindi probabilmente troveremo gli stessi problemi: lo ricontrolliamo sul nuovo file.

**✍️ Cosa devi fare tu:** prova a scaricare **tutto** il Bulletin con *Export CSV*:
1. *Search for:* **Years** · *Search Type:* **Starts with** · *Search Text:* **1** · casella **Falls** NON spuntata → **Search** → **Export CSV**
2. Rifai con **2** al posto di 1.
Dimmi quante righe hanno i file, o caricameli. Se l'export si ferma a 1.000 righe, mi organizzo diversamente.

**Sara (14:58:17), chosen option:** Luogo scritto vs coordinate

**Claude (14:58:23):**

Ottimo, la nuova **Q3** è: *"Il paese scritto nella colonna Place coincide con il paese indicato dalle coordinate?"*. La userò con la mappa dei confini **Natural Earth**, che è libera. Aspetto i file del download completo per ripartire con il controllo.

**Sara (22:20:06):**

*[attached: `MetBull Search Results 20261216151851.csv`, `MetBull Search Results 20261216151921.csv`]*

**Claude (22:20:45):**

Funziona! 🎉 Nessun limite a 1.000 righe. I tuoi due file insieme fanno **85.772 meteoriti**, e nessuno compare due volte (il codice è diverso per ognuno). Li ho salvati in raw.

**📚 Teoria: il controllo di completezza**
Prima di usare dei dati si controlla: *"ho preso tutto?"*. Il sito dice di avere circa **87.000** nomi (80.790 validi + 6.300 provvisori). Noi ne abbiamo 85.772, quindi ne mancano **circa 1.300**. Perché? Ho cercato la risposta confrontando con il file delle cadute di ieri:
- la ricerca "anno che inizia con 1 o 2" **salta** i meteoriti con anno **vuoto**, con **3 cifre** (es. Narni, 921) o **negativo** (es. *Aegospotami*, -465 a.C.);
- tra questi ci sono **24 cadute**, ma per la Q2 usiamo il file delle cadute di ieri, che è **completo** (1.430), quindi lì non perdiamo nulla.

Per la Q1 ci manca quindi circa l'1,5% dei meteoriti, quasi tutti senza anno. Ti propongo di **non** inseguirli e di scriverlo nei **limiti**: *"mancano circa 1.300 record senza anno o con anno a 3 cifre, che la ricerca per anno non restituisce"*. All'orale si spiega in una frase ed è un'ottima prova che hai controllato.

**👀 Prime cose che vedo nel nuovo file** (da guardare tu come l'altra volta):
- **32.807** meteoriti **senza coordinate** (38%). Qui però non ci sono gli "0,0" falsi della NASA: le celle sono vuote, ed è più onesto;
- nella colonna **Year** ci sono valori che non sono anni, come *"1960s"* o *"142 ± 2 Ma"*, cioè milioni di anni (l'età di un **cratere**);
- c'è una colonna **Antarctic** che dice da quale spedizione in Antartide viene il meteorite. Molto utile per la Q1!

**✍️ Cosa devi fare tu**
1. Dimmi se sei d'accordo a **non** recuperare i ~1.300 mancanti.
2. Poi apri il file *years-starting-2* in Google Sheets (impostazioni **Stati Uniti**, mi raccomando!) e fai di nuovo il **controllo a caso su 10 righe**, come per la NASA. Così aggiorniamo il piano di pulizia per il nuovo file.

**Sara (22:33:25):**

1. Sono d'accordo  
2. qui le righe esaminate in modo casuale:

Kamenetsk: year = 2.0-2.1 Ga  
Wells Creek: year = 200 ± 100 Ma  
Red Wing: year = 200 ± 25 Ma  
Rochechouart: year = 201 ± 2 Ma  
Vredefort: year = 2023 ± 4 Ma  
Manicouagan: year = 214 ± 1 Ma  
Tenoumer: year = 21400 ± 9700 a  
Saint Martin: year = 220 ± 32 Ma  
Kursk: year = 250 ± 80 Ma  
Araguainha: year = 254.7 ± 2.5 Ma  
Ternovka: year = 280 ± 10 Ma  
Clearwater West: year = 290 ± 20 Ma  
Dobele: year = 290 ± 35 Ma

inoltre tutti questi valori sono celle vuote: Mass, MetBull, Antarctic 
questi valori hanno anche Comment = From EIDB

molti valori hanno cella vuota in Lat e Long

Northwest Africa 18888, Northwest Africa 18889, Northwest Africa 18891, Northwest Africa 18892 hanno MetBull come cella vuota

Grove Mountains 250001, Grove Mountains 250002, Grove Mountains 250003, Grove Mountains 250004, Grove Mountains 250005 hanno il valore CARE nella colonna Antarctic

Tana River ha Yc come valore nella colonna Fall, questa colonna è praticamente vuota per gli altri valori, pochi altri hanno Yc invece della cella vuota

Österplana 071, Österplana 073 hanno Mass come cella vuota

**Claude (22:33:57):**

Controllo fatto benissimo, e hai trovato **la scoperta più importante di tutte**: quei nomi con anni tipo *"214 ± 1 Ma"* **non sono meteoriti**!

**🌋 I crateri**
*Ma* = milioni di anni, *Ga* = miliardi di anni, *a* = anni. **Vredefort**, **Manicouagan**, **Rochechouart** sono **crateri da impatto**: buchi enormi lasciati da asteroidi giganti tantissimo tempo fa. Ricordi la tua domanda di ieri, *"cosa succede dopo l'impatto?"* Eccola! 😄 Nel file sono **38**, tutti con *Status = Crater* e *Comment = "From EIDB"* (*Earth Impact Database*, un altro catalogo). Per questo non hanno massa: non c'è un sasso da pesare.
👉 Vanno **esclusi** dalle analisi, perché mischiarli ai meteoriti sarebbe sbagliato. Nella checklist è il punto **7, disambiguazione**: due cose diverse nella stessa tabella.

**Le altre tue osservazioni**
- **Fall vuoto / Yc** ✓: è la trappola più sottile. Qui la cella **vuota non vuol dire "mancante"**, vuol dire **"trovato"** (*Found*). *Y, Yc, Yp* = **visto cadere** (*Yc* = caduta confermata, come Tana River nel 2025). Sarà fondamentale per la Q1.
- **Lat/Long vuote** ✓: 32.807 righe, priorità **alta**.
- **CARE nella colonna Antarctic** ✓: è la sigla della spedizione **cinese** in Antartide (Grove Mountains è in Antartide). Utile per la Q1.
- **MetBull vuoto** ✓: è il numero del bollettino in cui il meteorite è stato pubblicato. Manca soprattutto per i nomi **provvisori**: non è un errore, priorità bassa.
- **Österplana senza massa** ✓: sono meteoriti **fossili** trovati in Svezia, dentro rocce di 470 milioni di anni fa (*Status = Relict*). La massa non si può misurare: priorità bassa.

Ho messo tutto in un **nuovo piano**: cleaning-plan-metbull-draft.md. Sono **11 righe**, con le tue osservazioni più 3 che servono per le domande, tra cui *dividere "regione, paese" nella colonna Place* per la Q3. **Leggilo con calma e dimmi se c'è qualcosa che non ti è chiaro**: è il TUO piano, devi saperlo spiegare.

Poi inizia la **pulizia vera**, in Google Sheets, un passo alla volta.

**Sara (22:35:46):**

si mi è tutto chiaro!

**Claude (22:36:05):**

Perfetto! Allora si comincia a pulire 🧹

## Passo 6 · La pulizia, primo step: unire i due file

**📋 Cosa chiede il prof**
- Il **file originale non si tocca mai**: si lavora su una copia.
- Prima di ogni passo che non si può annullare, si salva una **versione** (v1, v2, v3...).
- Ogni passo si scrive nel **log**: *cosa hai fatto, cosa è cambiato, quante righe, da quale versione a quale.*

**📚 Un po' di teoria: perché le versioni**
Se al passo 5 scopri di aver sbagliato al passo 3, torni alla v3 senza ricominciare da capo. E il prof può controllare ogni passaggio: è la **riproducibilità**.

**✍️ Cosa devi fare tu**
1. In Google Drive crea un **nuovo foglio** e chiamalo `metbull_v1`. Subito: *File → Impostazioni → Impostazioni internazionali → **Stati Uniti*** → Salva.
2. *File → Importa → Carica* → file **years-starting-1** → *Sostituisci foglio corrente* → Importa.
3. Di nuovo *File → Importa → Carica* → file **years-starting-2** → questa volta scegli ***Aggiungi al foglio corrente***.
4. ⚠️ Trappola: anche il secondo file ha la sua riga di **intestazione** (Code, Name, Status...), che ora sta in mezzo alla tabella, dopo la riga 31.050. **Trovala e cancellala.** (Suggerimento: *Ctrl+F* / *Cmd+F* e cerca `Antarctic`.)
5. **Controllo**: in una cella vuota a destra scrivi `=COUNTA(A2:A)` e in un'altra `=COUNTUNIQUE(A2:A)`. Tutte e due devono dare **85772**. Se sono uguali, vuol dire che nessun meteorite è ripetuto. Poi cancella le due formule.
6. Rinomina il foglio in `metbull_v2` (la v1 non esiste come file a parte: sono i due CSV originali).

**Il log, riga 1** (scrivila in un documento o qui in chat):
| Step | What changed | Rows affected | Version |
|---|---|---|---|
| 1 | Imported the two CSV files with US locale and appended them; removed the second header row; checked that every Code is unique | 31,049 + 54,723 = 85,772 rows | v1 (raw CSVs) → v2 |

Dimmi cosa ti danno le due formule del punto 5!

**Sara (22:45:31):**

le due formule al punto 5 mi danno entrambe 85772

Step: 1  
What changed: Imported the two CSV files with US locale and appended them; removed the second header row; checked that every Code is unique  
Rows affected: 31,049 + 54,723 = 85,772 rows  
Version: v1 (raw CSVs) → v2

**Claude (22:45:51):**

**85772 = 85772** ✅ Nessun duplicato di codice, il primo step è fatto e documentato. Ho iniziato il file del log con la tua riga: cleaning-log.md.

## Step 2 · Sistemare la colonna Year (checklist punto 2: tipo e formato)

**📚 Teoria: non sovrascrivere, aggiungere**
La regola del Modulo 5 è *"pulire senza perdere informazioni"*. Quindi **non modifichi** la colonna *Year*: ne **aggiungi una nuova**, *year_clean*, con il valore pulito. Così l'originale resta lì accanto e chiunque può controllare.

Le regole per la nuova colonna:
- anno di **4 cifre** (es. *2010*) → lo copi così com'è;
- **decennio** (es. *1960s*) → prendi 1960 e lo segni come **approssimato**;
- tutto il resto (le età dei crateri, *"214 ± 1 Ma"*) → cella vuota.

**✍️ Cosa devi fare tu**
1. Fai una **copia** del foglio: *File → Crea una copia*, e chiamala `metbull_v3`. Lavora sulla copia (la v2 resta come backup).
2. Nella prima colonna vuota a destra (dovrebbe essere la **O**), riga 1, scrivi l'intestazione `year_clean`.
3. In **O2** incolla questa formula:
```
=IF(REGEXMATCH(F2,"^\d{4}$"),VALUE(F2),IF(REGEXMATCH(F2,"^\d{4}s$"),VALUE(LEFT(F2,4)),""))
```
   (*F* deve essere la colonna Year: controlla!)
4. In **P1** scrivi `year_approx` e in **P2**:
```
=REGEXMATCH(F2,"^\d{4}s$")
```
5. Seleziona O2:P2 e fai **doppio clic** sul quadratino blu in basso a destra: la formula si copia fino all'ultima riga.

**Cosa dice la formula, in italiano:** *"se l'anno è fatto di 4 cifre, usalo; se è 4 cifre più una 's', prendi le prime 4; altrimenti lascia vuoto"*. `REGEXMATCH` controlla se un testo segue uno schema: `\d{4}` vuol dire "4 cifre". All'orale ti basta saperlo spiegare così.

**Controllo:** quante celle di *year_clean* sono vuote? (formula `=COUNTBLANK(O2:O85773)`). Dimmi il numero e quante righe hanno *year_approx* = TRUE (`=COUNTIF(P2:P85773,TRUE)`).

**Sara (22:49:03):**

nelle due formule (punto 3 e 4) da errore: Errore  
Parametro 1 della funzione REGEXMATCH prevede valori testo, ma "1880" è numero e non può essere interpretato come testo.

**Claude (22:49:09):**

Errore mio, scusa! E anche questo è istruttivo: Google Sheets, importando, ha trasformato *1880* in un **numero**, mentre *"1960s"* o *"214 ± 1 Ma"* sono rimasti **testo**. La stessa colonna contiene quindi **due tipi diversi**, che è proprio il problema del punto 2 della checklist (*tipo e formato*). `REGEXMATCH` accetta solo testo, e per questo si arrabbia.

**La soluzione:** prima di controllare, trasformiamo tutto in testo con `TO_TEXT(...)`.

In **O2**:
```
=IF(REGEXMATCH(TO_TEXT(F2),"^\d{4}$"),VALUE(F2),IF(REGEXMATCH(TO_TEXT(F2),"^\d{4}s$"),VALUE(LEFT(TO_TEXT(F2),4)),""))
```
In **P2**:
```
=REGEXMATCH(TO_TEXT(F2),"^\d{4}s$")
```
Poi di nuovo seleziona O2:P2 e doppio clic sul quadratino blu. Dimmi i due numeri del controllo (celle vuote e TRUE).

📝 Da mettere nel log: *"Year has mixed types: Google Sheets reads 4-digit years as numbers and the rest as text"*.

**Sara (22:59:49):**

le celle vuote di year_clean sono 38  
=COUNTIF(P2:P85773,TRUE) risulta 10

**Claude (23:00:04):**

Numeri **perfetti**, li ho ricontrollati anch'io sui file originali ✅
- **38 vuote** = esattamente i **38 crateri**: la formula ha scartato solo le età geologiche, nessun meteorite vero.
- **10 decenni** (es. *Camp Wood 1960s*, *Nova 077 1700s*), ora segnati come approssimati.

E questo è un **controllo incrociato**: due strade diverse (la tua formula sull'anno e la colonna *Status = Crater*) danno lo stesso 38. Quando due controlli indipendenti coincidono, puoi fidarti del risultato. È un'ottima frase da dire all'orale.

(Curiosità: c'era anche *Northwest Africa 2105* con l'anno scritto "2003 " con uno **spazio** finale. Google Sheets l'ha tolto da solo durante l'importazione, quindi per te non è stato un problema. Lo segno nei dettagli.)

Ho aggiunto la **riga 2** al log (file: `cleaning-log.md`).

Per stasera direi che basta, hai fatto due step veri di pulizia! 💪 **La prossima volta:** step 3, la colonna **Fall** (vuoto → *Found*, Y/Yc/Yp → *Fell*). È la colonna più importante per la tua Q1.

**Sara (23:00:40):**

continuiamo con lo step 3

**Claude (23:00:52):**

Si va! 

## Step 3 · La colonna Fall (checklist punto 4: valori mancanti)

**📚 Teoria: quando "vuoto" non vuol dire "mancante"**
Di solito una cella vuota significa *"non lo so"*. Qui invece il sito lascia vuoto quando il meteorite è stato **trovato** e scrive una sigla quando è stato **visto cadere**. Se un programma (o un grafico) trattasse il vuoto come "dato mancante", perderesti 84.000 meteoriti trovati! Per questo creiamo una colonna esplicita, *fall_clean*, con le parole **Fell** e **Found**.

**✍️ Cosa devi fare tu**

**A. Prima una piccola ricerca, tutta tua** 🔎
Nella pagina del database, in basso sotto *"NomCom resources"*, c'è il link **"Fall categories"**. Aprilo e scrivimi cosa vogliono dire **Y, Yc, Yp, Np, Nd**. Noi ipotizziamo che *Y* sia "visto cadere", ma un buon analista **controlla la definizione ufficiale** invece di indovinare. E all'orale citerai la fonte.

**B. Poi in Google Sheets**
1. *File → Crea una copia* → `metbull_v4`.
2. Controlla in quale colonna è **Fall** (dovrebbe essere la **E**).
3. In **Q1** scrivi `fall_clean`, e in **Q2**:
```
=IF(E2="","Found",IF(OR(E2="Y",E2="Yc",E2="Yp"),"Fell","CHECK"))
```
4. Doppio clic sul quadratino blu per copiarla in tutta la colonna.
5. Contiamo: in tre celle vuote scrivi
`=COUNTIF(Q2:Q85773,"Found")`, `=COUNTIF(Q2:Q85773,"Fell")`, `=COUNTIF(Q2:Q85773,"CHECK")`

*CHECK* raccoglie le sigle che ancora non conosciamo (Np e Nd): le sistemiamo appena mi dici cosa significano. Mandami la definizione e i tre numeri!

**Sara (23:05:16):**

A. Meteorites classified before 2015 have one of two entries in the Fall column:

* "Fall" (symbol Y; the meteorite was recorded in MetBull or older catalogs as a fall)  
* "Find" (column will be blank, indicating the meteorite was recorded as a find)

Starting in 2015 (MetBull 104), there are 5 categories of falls and finds:

* "Confirmed fall" (symbol Yc)  
* "Probable fall" (symbol Yp)  
* "Find, possible fall" (symbol Np)  
* "Find, doubtful fall" (symbol Nd)  
* "Find" (blank, just like older finds)


B. =COUNTIF(Q2:Q85773,"Found"): 84336  
=COUNTIF(Q2:Q85773,"Fell"): 1407  
=COUNTIF(Q2:Q85773,"CHECK"): 29

**Claude (23:05:30):**

Ricerca perfetta, ed è servita davvero! 🎯 Guarda cosa abbiamo scoperto:

**1. Np e Nd sono "Find"**, cioè **trovati**, non caduti! *"Find, possible fall"* vuol dire che è stato trovato, e *forse* è caduto da poco. Se avessimo indovinato ("N... boh, mettiamoli tra i Fell"), avremmo sbagliato 29 righe. Ecco perché si controlla la definizione ufficiale.

**2. Un "cambio di metodo" nel 2015** 📌 Prima del 2015 c'erano solo 2 categorie, dopo ce ne sono 5. Il prof, nei *limiti dei dati*, chiede esplicitamente i **"changes of method"**: questo è un esempio perfetto da scrivere.

**3. Una scelta da dichiarare:** gli *Yp* (*probable fall*, caduta probabile, 22 righe) li mettiamo tra i **Fell**. È una scelta ragionevole, ma va **scritta**: è un *giudizio tuo*, non un fatto. All'orale: *"ho incluso le cadute probabili; sono solo 22 su 1.407, quindi non cambiano il risultato"*.

**✍️ Cosa devi fare:** cambia la formula in **Q2** così (CHECK diventa Found) e ricopiala in tutta la colonna:
```
=IF(OR(E2="Y",E2="Yc",E2="Yp"),"Fell","Found")
```
I conti devono diventare: **Found = 84.365** (84.336 + 29), **Fell = 1.407**. Controlla!

Ho già scritto la riga 3 del log (file: `cleaning-log.md`), con le definizioni e la fonte.

📊 E guarda questo primo risultato per la Q1: solo l'**1,6%** dei meteoriti è stato visto cadere, il **98,4%** è stato trovato dopo. 🔭

**Sara (23:07:36):**

ho controllato, confermo i dati

**Claude (23:07:54):**

Ottimo, step 3 chiuso ✅ (nel log ho segnato che i conti li hai controllati tu).

## Step 4 · Le coordinate (checklist punto 4 + punto 2)

**📚 Teoria: due controlli diversi sulle coordinate**
1. **Ci sono?** → celle vuote = valore mancante.
2. **Sono possibili?** → la **latitudine** va da **-90 a +90** (dal Polo Sud al Polo Nord), la **longitudine** da **-180 a +180**. Un valore fuori da questi limiti è *impossibile* sulla Terra. È un **controllo di intervallo** (*range check*), come l'anno 2101 della NASA.

**✍️ Cosa devi fare tu**
1. *File → Crea una copia* → `metbull_v5`.
2. Controlla: **Lat** dovrebbe essere la colonna **L** e **Long** la **M**.
3. In **R1** scrivi `coord_status`, e in **R2**:
```
=IF(OR(L2="",M2=""),"missing",IF(OR(ABS(L2)>90,ABS(M2)>180),"impossible","ok"))
```
4. Copiala in tutta la colonna (doppio clic sul quadratino blu).
5. Conta i tre casi con `COUNTIF`: **missing**, **impossible**, **ok**.
6. 🕵️ **La sfida:** usa un filtro (*Dati → Crea un filtro*) su *coord_status* = **impossible**, guarda le righe che escono e prova a capire **perché** sono impossibili. Guarda bene la colonna **Place**: c'è una sorpresa... 👽

Mandami i tre numeri e la tua spiegazione!

**Sara (23:12:25):**

spiegami meglio i passi 5 e 6 da fare

**Claude (23:12:32):**

Certo, eccoli passo per passo.

**Passo 5 · Contare i tre casi**
È lo stesso che hai fatto per *Found/Fell*. Vai in tre celle vuote **fuori dalla tabella**, per esempio **T2**, **T3** e **T4**, e scrivi:
- in **T2**: `=COUNTIF(R2:R85773,"missing")` → quante righe **non hanno** coordinate
- in **T3**: `=COUNTIF(R2:R85773,"impossible")` → quante hanno coordinate **fuori dai limiti**
- in **T4**: `=COUNTIF(R2:R85773,"ok")` → quante hanno coordinate **buone**

*COUNTIF* vuol dire "conta le celle di questa colonna che contengono questa parola". **Controllo:** sommati, i tre numeri devono fare **85.772**.

**Passo 6 · Guardare le righe "impossible" con un filtro**
Un filtro **nasconde temporaneamente** le righe che non ti interessano, senza cancellare niente.
1. Clicca su una cella qualsiasi della tabella.
2. Menu **Dati → Crea un filtro**. Nelle intestazioni compaiono delle piccole icone a imbuto ▼.
3. Clicca l'icona ▼ nell'intestazione **coord_status** (colonna R).
4. Premi **"Cancella"** (toglie tutte le spunte), poi spunta solo **impossible** → **OK**.
5. Ora vedi **solo** le righe con coordinate impossibili. Guarda per ognuna **Name**, **Place**, **Lat** e **Long**, e chiediti: *perché è impossibile? cosa può essere successo?*
6. Quando hai finito, torna a vedere tutto: menu **Dati → Rimuovi filtro**.

Scrivimi i tre numeri e cosa hai notato nelle righe "impossible" 🕵️

**Sara (23:15:03):**

=COUNTIF(R2:R85773,"missing"): 32807  
=COUNTIF(R2:R85773,"impossible"): 2  
=COUNTIF(R2:R85773,"ok"): 52963

non noto nulla

**Claude (23:15:14):**

I numeri sono giusti ✅ (32.807 + 2 + 52.963 = **85.772**). Le due righe nascondono due storie diverse: te le racconto, perché all'orale sono oro.

**1. Fengning** · Place: *Hebei, China* · Lat **116,67** · Long **41,56**
Una latitudine di 116 è impossibile: il massimo è 90 (il Polo Nord). Però guarda i due numeri: la Cina sta a **latitudine circa 40** e **longitudine circa 116**. Sono **invertiti**! Qualcuno ha scritto Lat al posto di Long e viceversa. Si capisce grazie alla colonna **Place**: è un **controllo incrociato** tra due colonne della stessa riga, proprio l'idea della tua Q3.
👉 Soluzione: scambiare i due valori, e segnarlo nel log.

**2. Meridiani Planum** · Place: ***Mars*** 👽 · Long **354**
Questo meteorite è stato trovato **su Marte**, dal rover della NASA *Opportunity*, nel 2005! Le sue coordinate sono sulla superficie di Marte, che usa una longitudine da 0 a 360.
👉 Soluzione: **escluderlo**, perché le tue domande riguardano la Terra (punto 7, *disambiguazione*: una cosa diversa nella stessa tabella).

**✍️ Cosa devi fare tu**
1. Nella riga di **Fengning** scrivi **41.56** in Lat e **116.67** in Long. *coord_status* diventerà "ok" da solo.
2. **Meridiani Planum** non lo cancelli: lo escluderemo al prossimo step, insieme ai crateri.
3. Ricontrolla i conti: ora **impossible** dovrebbe essere **1**.

Ho già scritto la riga 4 del log (file: `cleaning-log.md`). Aggiungo la correzione di Fengning come riga 5 appena mi confermi.

💡 Il risultato più importante: il **38%** dei meteoriti **non ha coordinate**. Va scritto nei limiti della Q1.

**Sara (23:17:19):**

ho corretto tutto, ora impossibile è 1

**Claude (23:17:38):**

Perfetto! ✅ Riga 5 nel log (file: `cleaning-log.md`). Nota bene: lì è scritto che hai corretto **"a mano"** e che i valori originali restano nel CSV grezzo. Così il prof sa esattamente cosa è cambiato.

## Step 6 · Il paese dalla colonna Place (checklist punto 5: più valori in una cella)

**📚 Teoria**
*"Nordrhein-Westfalen, Germany"* contiene **due informazioni** in una cella: regione e paese. Per la **Q3** (il paese scritto coincide con quello delle coordinate?) ci serve il **paese da solo**, in una colonna sua. Il paese è sempre **l'ultima parte, dopo l'ultima virgola**.

**✍️ Cosa devi fare tu**
1. *File → Crea una copia* → `metbull_v6`.
2. In **S1** scrivi `country_written`, e in **S2**:
```
=TRIM(REGEXEXTRACT(G2,"[^,]*$"))
```
   (*G* = colonna Place. In italiano: *"prendi tutto quello che c'è dopo l'ultima virgola e togli gli spazi"*. `TRIM` = togli gli spazi in più.)
3. Copiala in tutta la colonna.
4. 🕵️ **Esplora:** metti un filtro sulla colonna *country_written* e scorri l'elenco dei valori nel menu del filtro (sono in ordine alfabetico). Cerca valori **strani**, che non sono veri paesi. Ti do qualche indizio: guarda quelli **tra parentesi**, quelli con il **punto interrogativo** e quelli con la parola **"or"**.

Scrivimi cosa trovi. Ed eccoti un'anteprima per la Q1: il paese più frequente di tutto il database è l'**Antartide** 🧊, con circa **49.500** meteoriti, più della metà del totale!

**Sara (23:21:23):**

(Northwest Africa) è tra parentesi  
(Sahara)  
(unknown)

**Claude (23:21:37):**

Esatto, li hai trovati! 👏 Le parentesi vogliono dire: **"non sappiamo il paese preciso, solo la zona"**.

**📚 Perché succede?** I meteoriti *Northwest Africa* (NWA) li trovano spesso dei cercatori nel deserto e li vendono ai commercianti. Quando arrivano a un laboratorio, nessuno sa più se venivano dal Marocco, dall'Algeria o dal Mali, e si sa solo che vengono "dal Nord-Ovest dell'Africa". È un **limite** importante: i dati ci dicono dove il meteorite è stato **registrato**, non sempre dove è stato **trovato**.

**I numeri** (li ho contati sul file):
- tra parentesi, cioè **solo la zona**: **12.329** → *(Northwest Africa)* 11.240, *(Sahara)* 1.039, *(unknown)* 45, *(Northeast Africa)* 5
- con il **punto interrogativo** o con **"or"**, cioè un **paese incerto**: **19** → es. *Morocco?*, *France or Belgium*, *North America?*
- **paese certo**: **73.424**

Per la Q3 servono solo i paesi **certi**: non puoi confrontare *"(Sahara)"* con un paese delle coordinate.

**✍️ Cosa devi fare tu:** aggiungi una colonna che lo dica.
1. In **T1** scrivi `country_status`, e in **T2**:
```
=IF(LEFT(S2,1)="(","region only",IF(OR(REGEXMATCH(S2,"\?"),REGEXMATCH(S2," or ")),"uncertain","country"))
```
   (In italiano: *"se inizia con una parentesi → solo zona; se contiene ? oppure ' or ' → incerto; altrimenti → paese"*.)
2. Copiala in tutta la colonna.
3. Conta con `COUNTIF` i tre valori: devono essere **12.329 / 19 / 73.424**.

Dimmi se ti tornano!

**Sara (23:24:00):**

region only=12329  
uncertain=19  
country=73424

**Claude (23:24:18):**

Tutti e tre giusti ✅ Riga 6 nel log (file: `cleaning-log.md`).

## Step 7 · Tenere solo i veri meteoriti terrestri (checklist punto 7: disambiguazione)

**📚 Teoria**
La tabella mescola cose **diverse** che hanno lo stesso formato. La colonna **Status** ci dice cosa sono:
- ✅ **Official**, **Provisional** (nome provvisorio, ma è un meteorite vero), **Relict** (meteorite fossile) → **teniamo**
- ❌ **Pseudo** (sembrava un meteorite ma non lo è), **Doubtful** (dubbio), **Discredited** (smentito), **Crater**, **Artifact**, **Undocumented** → **escludiamo**

**🔭 E una sorpresa:** cercando "Mars" ho scoperto che **Meridiani Planum non è l'unico**. Ci sono **13 meteoriti trovati su Marte** dai rover e **2 sulla Luna**, raccolti dagli astronauti dell'Apollo! Il controllo delle coordinate ne aveva trovato **uno solo**, perché gli altri non hanno coordinate. **Lezione:** un solo controllo non basta mai, ne servono diversi.

**✍️ Cosa devi fare tu**
1. *File → Crea una copia* → `metbull_v7`.
2. In **U1** scrivi `include`, e in **U2** (*D* = Status, *S* = country_written):
```
=AND(OR(D2="Official",D2="Provisional",D2="Relict"),S2<>"Mars",S2<>"Moon")
```
3. Copiala in tutta la colonna e conta TRUE e FALSE con `COUNTIF`.

**Non cancelliamo nessuna riga**: le escluse restano nel file con *include = FALSE*. Così puoi sempre dire *quante* e *quali* hai escluso.

I numeri attesi sono TRUE = **85.200** e FALSE = **572**. Dopo questo step, per stasera ci fermiamo: è tardi e hai fatto un lavoro enorme! 🌙

**Sara (23:27:21):**

TRUE=85198  
FALSE=574

**Claude (23:27:46):**

**Hai ragione tu, e avevo sbagliato io!** 🙈 Ho ricontato: i meteoriti su **Marte** sono **15**, non 13. Li avevo contati male a occhio. Quindi i numeri giusti sono i tuoi: **85.198 / 574**.

Ed è la lezione più bella di stasera: **non fidarti mai del numero di qualcun altro, nemmeno del mio**. Tu hai calcolato, il numero non tornava, e il controllo ha trovato l'errore. Ecco a cosa servono i controlli!

Le 574 righe escluse sono **557 non-meteoriti** (Pseudo, Doubtful, crateri...) più **17 trovati fuori dalla Terra** (15 su Marte, 2 sulla Luna). Ho scritto la riga 7 nel log (file: `cleaning-log.md`).

**🎉 Riepilogo di stasera:** 7 step di pulizia, tutti fatti da te in Google Sheets, con versioni da v2 a v7 e i conti verificati. Il tuo foglio ora ha **7 colonne nuove** e **nessun dato originale perso**.

**La prossima volta:** l'**integrazione**, il cuore del progetto secondo il prof. Collegheremo ogni meteorite a una **mappa** (paesi, climi, popolazione) usando le coordinate. Buona notte! 🌙
