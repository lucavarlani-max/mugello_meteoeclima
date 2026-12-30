# Mugello Meteo & Clima

Portale meteo-climatico della vallata del Mugello (Toscana): previsioni, dati in
tempo reale e analisi per gli undici comuni, da Firenzuola a San Godenzo.

Sito statico su GitHub Pages. Il file principale è `index.html` (foto e codice inclusi).

## Cosa mostra

- **Adesso** — dati in tempo reale dalla stazione personale **ISCARP2** (Scarperia)
  su Weather Underground: temperatura, vento, umidità, pressione, pioggia.
  Aggiornamento ogni 5 minuti; se la stazione è offline ripiega su Open-Meteo.
- **Previsioni 11 comuni + 7 giorni** — modello AI **WeatherNext 3** di Google
  (DeepMind), tramite la Google Weather API, aggiornate dalla GitHub Action che
  scrive `data/previsioni.json`. Per ogni giorno: icona, massima, minima, probabilità di pioggia (`pp`, %)
  e pioggia prevista (`mm`, somma di giorno e notte dalla `qpf` di Google, `precipitation_sum` con Open-Meteo). Se la chiave manca o l'API non risponde, ripiega
  automaticamente su **Open-Meteo** (server e, in ultima istanza, lato browser).
  Le pagine (`previsioni-allinea.js`) scartano i giorni già passati in ora italiana: le
  esecuzioni programmate di GitHub possono partire con ore di ritardo e, prima delle 7,
  Google conta ancora "oggi" il giorno precedente. Con meno di 3 giorni validi si passa a
  Open-Meteo dal browser.
- **Radar e dati** (`radar.html`, voce "Radar & dati" del menu) — riquadri "Adesso sul
  Mugello" (allerta, pioggia, temporali, fiumi, aria, terremoti); mappe Windy radar/satellite/
  previsione pioggia/vento; pioggia nelle prossime 2 ore ogni 15 minuti per comune (Open-Meteo);
  mappa fulmini Blitzortung e temporali previsti; idrometri del Mugello con soglie e grafico
  a 48 ore, 7 o 30 giorni (`data/idrometri.json` e `data/idrometri-storico.json`, aggiornati dal workflow `idrometri.yml`) e Bilancino; aria, pollini e UV;
  terremoti INGV degli ultimi 30 giorni. Si aggiorna da sola ogni 5 minuti.
  **Carte sinottiche** disegnate dal sito (`sinottica.js`): geopotenziale 500 hPa con isobare,
  temperatura 850 hPa con geopotenziale, pressione al suolo con A/B, sull'Europa in proiezione
  conica di Lambert, ogni 12 ore fino a 5 giorni. Dati ECMWF/GFS via Open-Meteo scaricati ogni
  6 ore da `scripts/fetch_sinottica.py` in `data/sinottica.json`; base cartografica e griglia in
  `data/sinottica-mappa.json` (Natural Earth).
  **Analisi e satellite**: immagini di Wetterzentrale richiamate dal loro sito (satellite
  EUMETSAT, ultima immagine oraria trovata da sola; analisi al suolo DWD e UK Met Office),
  ricaricate ogni 15 minuti; se non sono disponibili compare il link diretto.
  **Estremi nel mondo**: ticker scorrevole con le 10 temperature più alte, le 10 più basse e
  le 10 stazioni con più pioggia nel mondo nelle ultime 24 ore, dal ranking sinottico di OGIMET;
  dati in `data/estremi.json`, aggiornati dall'Action da `scripts/fetch_estremi.py`.
- **Monitoraggio** — qualità dell'aria (Open-Meteo Air Quality) e sismicità (INGV,
  ultimo evento entro 45 km) in tempo reale. Livelli Sieve e Bilancino: vedi Action sotto.
- **Andamento invaso di Bilancino** — grafico della serie giornaliera del volume
  (milioni di m³) nell'anno, con tacche dei mesi e hover, da OpenData Comune di Firenze.
- **Cielo** — alba, tramonto, ore di luce.
- **Piogge estreme in Toscana** (`piogge-estreme.html` + `piogge-estreme.js`, menu Toscana) — report interattivo
  sul documento regionale «Un secolo di precipitazioni estreme in Toscana» (Centro Funzionale Regionale, agg. 2021,
  dati 1923–2017): i 5 massimi per 10 durate da 5 minuti a 24 ore, grafico durata/pioggia, classifiche, linea del
  tempo, stazioni ed eventi (1996, 2017, 1930). Dati in `data/piogge-estreme.json`, PDF originale in `reports/toscana/`.
- **Archivio climatico** (`archivio-climatico.html`, link "Archivio climatico" del riquadro "Il mese in cifre"
  in home e sottomenu Toscana) — i report climatologici mensili di Borgo San Lorenzo (stazione SIR TOS01000999)
  e Firenzuola (stazione Arpae-SIMC, 476 m), da leggere online (HTML interattivo, se c'è) o in PDF. File in `reports/clima/AAAA-MM-<luogo>.html/.pdf`, elenco in
  `data/report-clima.json`: per aggiungere un mese basta copiare i due file e inserire un elemento in cima a `report`.
- **Mappe** (`mappe.html`) — mappa del Mugello con le previsioni per comune (WeatherNext 3) e, sotto, le
  **carte del Centro europeo ECMWF** (`ecmwf-carte.js`): 10 carte del modello IFS sull'Europa (pressione e vento,
  geopotenziale 500 hPa, precipitazioni, temperatura, nuvole, neve, zero termico, raffiche, instabilità) fino a
  10 giorni, con selettore, cursore e animazione. I link alle immagini (OpenCharts API, © ECMWF, CC BY 4.0) sono in
  `data/ecmwf.json`, raccolti da `scripts/fetch_ecmwf.py` nel workflow dedicato `.github/workflows/ecmwf.yml`
  (00:41, 02:41, 12:41 e 14:41 UTC; ~150 richieste distanziate di 4 s, perché l'API limita le richieste):
  una corsa nuova (00 o 12 UTC, vecchia almeno 12 ore) viene mostrata solo quando è completa.
- **Capitali del mondo** (`geek-capitali.html` + `capitali.js` + `capitali-dati.js`, MeteoGeek) — temperatura attuale
  delle 197 capitali su mappa Leaflet, con le 10 più calde e le 10 più fredde e un elenco ordinabile con ricerca e ora
  locale. Nessun file di dati né Action: il browser chiede a Open-Meteo 4 blocchi da 50 città (una richiesta per
  blocco), tiene il risultato 10 minuti in `localStorage` e si aggiorna da solo. Elenco e coordinate in `capitali-dati.js`.
- **Temperature in Toscana** (`temperature-toscana.html`) — tutte le stazioni della rete
  termometrica del CFR Toscana: temperatura attuale, minime e massime di oggi e di ieri,
  classifiche, anomalie rispetto alla quota, grafico temperatura/quota, andamento giorno
  per giorno e download per Excel. Stazioni della zona M (Mugello-Val di Sieve) in evidenza.
- **Borgo San Lorenzo nella storia** (`borgo-storico.html` + `borgo-storico.js`, menu Toscana) —
  confronto di un giorno (o di una temperatura scritta dall'utente) con tutta la serie della
  stazione CFR/SIR TOS01000999 dal 1951 (massima, minima, media) e della pioggia di un mese
  con lo stesso mese degli altri anni dal 1991. Dati in `data/bsl/borgo.json`, generato da
  `scripts/build_bsl.py` con gli export dell'archivio SIR (`data/bsl/*.csv`) e aggiornato
  ogni giorno da `scripts/fetch_bsl.py` nell'Action con i dati in tempo reale del CFR.
- **Effemeridi** (`effemeridi.html` + `effemeridi.js`, link dal box "Cielo di stasera") —
  per qualsiasi giorno dal 1950 al 2050: alba, tramonto, mezzogiorno vero, crepuscoli, ora
  d'oro e ora blu, altezza del Sole ora per ora, alba e tramonto nell'anno, fase e orari
  della Luna con calendario lunare, pianeti visibili e prossimi eventi (equinozi, solstizi,
  sciami meteorici, cambio dell'ora). Calcoli nel browser con `astro.js` (SunCalc, Meeus,
  elementi orbitali JPL), sempre in ora italiana; `cielo.js` usa gli stessi calcoli per il box
  della home.
  **Voyager 1 a un giorno-luce** (`voyager.js`, sezione `#voyager` della stessa pagina): contatore in tempo reale del
  tempo-luce e della distanza dalla Terra, orario di arrivo di un segnale inviato adesso, punto del cielo in cui si trova
  la sonda visto da Borgo, scala dei tempi-luce, tappe del viaggio, Sistema solare in scala sul Mugello (1 UA = 100 m) e
  curva della distanza da settembre 2026 a dicembre 2027. Posizione e velocità eliocentriche da JPL Horizons
  (epoca 1° gennaio 2027) prolungate in linea retta, con il tempo di viaggio della luce: scarto da Horizons sotto 0,3
  secondi-luce fino a fine 2027; traguardo il 19 novembre 2026 alle 02:17 UT (03:17 in Italia, sera del 18 in California).
  Nessun servizio esterno a pagina aperta: i due vettori sono costanti in `voyager.js`.
  Banner e fotografie in `img/cielo/voyager-*.jpg`: immagini NASA/JPL-Caltech di pubblico dominio, da Wikimedia Commons.
  Video di presentazione per i social (1080×1920, 32 s) in `scripts/video-voyager/`: `video.html` anima sei scene
  (apertura, quadrante delle 24 ore, scala logaritmica della luce, centro di Borgo con le orbite dei pianeti in scala,
  cartina in scala del Mugello, pagina del sito in un telefono) con caratteri Space Grotesk e JetBrains Mono (OFL, in
  `fonts/`). `borgo-osm.jpg` è un mosaico di tessere OpenStreetMap a zoom 17 (© OpenStreetMap contributors, ODbL),
  `pianeti/` contiene le fotografie scontornate (NASA, pubblico dominio; Marte ESA/MPS, CC BY-SA 3.0 IGO), `pagina.jpg`
  è una schermata della sezione;
  `node scripts/video-voyager/render.js voyager.mp4` le registra con Playwright e ffmpeg (`--prova 3,7,14` per i soli fotogrammi).
- **Serie storiche** (`serie-storiche.html`) — sezione dedicata alle stazioni centenarie,
  una pagina per stazione: **Milano Brera 1763–2024** (`milano-brera.html`) e
  **Kremsmünster 1767–2026** (`kremsmuenster.html` + `kremsmuenster.js`, dati mensili di GeoSphere Austria: stazione
  storica 5010 fino al 2008 in `data/serie/kremsmuenster-5010.csv`, stazione automatica 5012 dal 2009 scaricata
  ogni giorno da `scripts/fetch_kremsmuenster.py`, che aggiunge la neve per stagione e calcola lo scarto fra le due nel 1988–2008) e
  **New York Central Park 1869–2026** (`new-york-central-park.html`, con la neve) e
  **Padova 1725–2025** (`padova.html`, serie omogeneizzata di temperatura e, dal 1725, anche pioggia (serie separata degli stessi autori, Camuffo et al. e coautori, unita con il terzo argomento `src_pioggia` di `build_serie.py`), con la fonte di ogni anno e il periodo di sovrapposizione di ciascuno dei sette strumenti grezzi sorgente),
  **Moncalieri 1865–2025** (`moncalieri.html`, Collegio Carlo Alberto, Società Meteorologica Italiana, sola temperatura),
  **San Francisco 1921–2026** (`san-francisco.html`, stazione San Francisco Downtown, dati NOAA trascritti dai moduli storici in PDF),
  **Genova 1833–2025** (`genova.html`, Osservatorio Meteorologico Storico dell'Università di Genova, dati aperti HistObs UniGe, temperatura e pioggia),
  **Mont Aigoual 1896–2026** (`mont-aigoual.html`, osservatorio di Météo-France a 1567 m nelle Cevenne, dati NOAA GHCN-Daily: pioggia dal 1896, temperatura dal 1949, media giornaliera completata con TAVG, opzione `--tavg` di `build_serie.py`) e
  **De Bilt 1901–2026** (`de-bilt.html`, stazione di riferimento del KNMI nei Paesi Bassi, stazione centenaria OMM) e
  **Bangalore 1901–2026** (`bangalore.html`, India Meteorological Department, stazione centenaria OMM come osservatorio pluviometrico dal 1867: pioggia dal 1901, temperatura dal 1973, media giornaliera completata con TAVG e soglia di giorni validi per anno abbassata a 275 con `--min-anno=275` di `build_serie.py`, introdotta per questa serie) e
  **Firenzuola 1961–2026** (`firenzuola.html`, la prima serie di un comune del Mugello stesso: cella 01469 (5 km, quota media 580 m, contiene il capoluogo) del dataset su griglia Eraclito di ARPAE Emilia-Romagna, interpolato dalle stazioni; aggiornata da `scripts/fetch_arpae_firenzuola.py`, 66 anni praticamente senza lacune) e
  **Oxford 1815–2025** (`oxford.html`, Radcliffe Meteorological Station dell'Università di Oxford, stazione centenaria OMM: temperatura dal 1815, pioggia dal 1827, 211 anni con appena 5 valori mancanti) e
  **Domodossola 1872–2013** (`domodossola.html`, Osservatorio del Collegio Rosmini, stazione centenaria OMM: unica serie del sito senza dati giornalieri, costruita a mano dalle tabelle annuali e mensili pubblicate su *Nimbus* 72 della Società Meteorologica Italiana — niente massime/minime separate né "un giorno nella storia"; script di estrazione via `pdftotext -bbox` non versionato, dati finali in `domodossola.js` e `data/serie/domodossola.json`) e
  **Sodankylä 1908–2026** (`sodankyla.html`, Lapponia finlandese, ~90 km a nord del circolo polare artico, stazione centenaria OMM, dati NOAA GHCN-Daily: media giornaliera completata con TAVG, opzione `--tavg` di `build_serie.py`; il file NOAA ha anche l'altezza della neve al suolo, SNWD, diversa dalla neve caduta letta da `build_serie.py` per le altre stazioni — sezione dedicata "Neve al suolo" con dati 1973-2025 calcolati a parte e aggiunti a mano in `data/serie/sodankyla.json` sotto la chiave `neve_suolo`, con funzioni proprie `neveSuolo()`/`neveSuoloChart()` in `serie-storica.js` che non toccano la sezione neve esistente delle altre stazioni) e
  **Palermo 1797–2008** (`palermo.html`, Osservatorio Astronomico "Giuseppe S. Vaiana" nella Torre Pisana di Palazzo dei Normanni, stazione centenaria OMM dal 1791: pioggia dal 1797, temperatura dal 1865, costruita unendo tre estratti dell'utente — la serie termometrica storica fino al 2002, i dati giornalieri della stazione automatica 2000–2008 e le osservazioni orarie dello stesso periodo, aggregate per ricavare dicembre 2008; dove più pluviometri misuravano lo stesso giorno la pioggia è la media delle letture, come nella pratica dell'Osservatorio; la serie si ferma al 2008, più recente di questo punto non ce n'è) e
  **Hohenpeißenberg 1781–2026** (`hohenpeissenberg.html`, osservatorio di montagna del DWD in Baviera, 977 m, stazione centenaria OMM: dati giornalieri DWD Climate Data Center, stazione 02290, CC BY 4.0; temperatura media dal 1781, massime, minime e pioggia dal 1879, neve al suolo calcolata a parte nella chiave `neve_suolo`; serie ferma al 29 dicembre 2026, senza aggiornamento automatico).
  Analisi d'insieme **Italia, stazioni NOAA** (`italia-ghcn.html` + `italia-ghcn.js`): 100 stazioni
  italiane del registro GHCN-Daily (mappa, cronologia, tabella) e trent'anni di dati 1996–2025
  su 46 stazioni (temperatura, gelo e caldo, precipitazioni, quota, latitudine); dati in `data/serie/italia-ghcn.json`, file originali (CSV, riepilogo,
  script Python) in `data/serie/italia/`.
  Per ogni stazione:
  strisce del riscaldamento, temperatura annua, mese per mese e per stagione, giorni estremi,
  pioggia, normali climatiche, record e "un giorno nella storia". Approfondimento PDF sulle
  estati a Milano 1991–2026 (`reports/`).
  In cima alla pagina, il grafico **Il riscaldamento nelle stazioni** (`serie-confronto.js`) confronta
  l'anomalia annua rispetto al 1961–1990 di tutte le stazioni (media su 11 anni o valori annui), con tabella riassuntiva;
  per aggiungere una stazione basta inserirla nell'elenco `ST` del file e dare un colore `--sN` nella pagina.
  La pagina mostra anche un'anteprima del catalogo mondiale (numeri, mappa, 22 stazioni
  italiane); il catalogo completo delle 474 stazioni centenarie OMM, con mappa Mondo/Europa,
  filtri, tabella e scheda di ogni stazione, è in `stazioni-centenarie.html`
  (componente `wmo-catalogo.js`, dati in `data/serie/wmo-centenarie.json`).
- **Le serie più lunghe di Borgo San Lorenzo** (`borgo-serie-lunghe.html`, menu Toscana › Borgo S. Lorenzo) — quanti
  giorni di fila sopra o sotto una soglia (caldo, gelo, notti tropicali, siccità, pioggia o soglia libera), per periodo
  dell'anno e intervallo di anni, con il dettaglio giorno per giorno e la serie più lunga di ogni anno. Serie composita
  SIR Borgo S. Lorenzo (TOS01000999, dal 1951) con le lacune colmate da Borgo S. Lorenzo 2 (TOS11000017, dal 1993)
  corretto con lo scarto mensile. I dati sono in `data/borgo-serie-lunghe.json`, rigenerato da
  `scripts/build_borgo_serie.py` dall'archivio `data/sir/` (con lo scarto mensile ricalcolato e i giorni con massima
  più bassa della minima scartati).
- **Contatti** (`contatti.js`) — in fondo a ogni pagina, sopra il piè di pagina, la sezione «Contatti» con la pagina Facebook del sito,
  Instagram, LinkedIn ed email (l'indirizzo si compone al caricamento, non compare intero nel codice). Si carica da
  `menu.js` nelle pagine interne e direttamente in `index.html`; i contatti si cambiano solo in `contatti.js`.
- **Archivio SIR automatico** (Action `sir-archivio.yml`, ogni mattina): `fetch_sir_storico.py --mugello --pluvio9
  --recenti` scarica l'anno in corso e il precedente delle 47 stazioni SIR del Mugello (circa 15 minuti); il giorno 1
  del mese, o a mano con «giro completo», ricontrolla anche gli anni pre-validati. Poi rigenera `data/sir/mugello.json`
  e `data/borgo-serie-lunghe.json`; le altre pagine leggono direttamente i CSV di `data/sir/`.
- **Foto storiche degli osservatori** (`img/osservatori/<slug>.jpg`) — in testa a ogni pagina delle serie storiche
  un'immagine antica dell'osservatorio (stampe e fotografie dal 1842 al 1946) da Wikimedia Commons, salvata nel sito
  (lato lungo 1000 px) con autore, licenza e link alla pagina del file nella didascalia. Stile in `serie-storica.css`
  (`.foto-testa`). San Francisco, Bangalore e Firenzuola non hanno immagini storiche adatte.
- **Curiosità e notizie** (`notizie.html` + `notizie.js`) — i numeri della rassegna quotidiana
  *Terra & Cielo*: in cima l'ultimo numero (apertura, numero del giorno, notizie, rubriche),
  sotto l'archivio con ricerca e filtro per argomento. Dati in `data/notizie.json`, un elemento
  per numero (`data`, `apertura`, `numero`, `storie`, `rubriche`); ogni notizia ha `cat`
  (clima, oceani, vulcani, terremoti, uragani, ghiacci, ozono, cielo, temporali, mugello) e,
  se serve, `foto` (id in `data/notizie-foto.json`, foto di Wikimedia Commons con autore e
  licenza). Le ultime tre notizie compaiono anche in home.
- **Storico SIR del Mugello** (`data/sir/`, script `scripts/fetch_sir_storico.py`) — serie giornaliere
  delle 47 stazioni del Servizio Idrologico Regionale dei comuni del Mugello, scaricate dall'archivio
  storico pubblico (sir.toscana.it): `temp.csv` (massima e minima, dal 1951), `prec024.csv` (pioggia
  0→24, dal 2004) e `prec99.csv` (pioggia 9→9, dal 1916), più `stato.json` (stato di validazione di ogni
  anno) e `stazioni.csv`. Si aggiorna con `python3 scripts/fetch_sir_storico.py --mugello --pluvio9`
  (riprende da dove si era fermato). Dati Regione Toscana - SIR, licenza CC BY-SA 4.0.
- **Stazioni del Mugello** (`stazioni-mugello.html`) — confronto fra le stazioni SIR dei comuni del
  Mugello: classifica e andamento della pioggia annua con la quota, temperature massime e minime,
  confronto interattivo fino a quattro stazioni (clima mensile e pioggia anno per anno) ed elenco ordinabile.
  Dati sintetizzati in `data/sir/mugello.json` da `scripts/build_sir_mugello.py`.
- **Webcam** — nel menu un sottomenu con *Webcam Mugello* (mappa delle webcam della vallata in
  home, `data/webcam.json`) e *Webcam Panomax* (`webcam-panomax.html` + `webcam-panomax.js`):
  le 668 webcam panoramiche pubbliche Panomax su mappa Leaflet con ricerca, filtri per paese e
  tipo, ordinate per distanza dal Mugello. Elenco in `data/panomax.json`, ripreso dal progetto
  webcam-panomax.
- **Menu principale nelle pagine interne** (`menu.js`, incluso in tutte le pagine tranne la home e
  `fb-post.html`) — la stessa barra di navigazione della home, fissa in alto durante lo scorrimento, con la voce
  della pagina evidenziata e il menu ☰ sotto i 1180 px. Le voci sono nell'elenco `VOCI` del file: se si aggiunge
  una pagina al menu della home, va aggiunta anche lì.
- **MeteoGeek** (`meteogeek.html`, voce 🧪 MeteoGeek del menu) — il laboratorio: sperimentazioni, grafici insoliti,
  statistiche, curiosità e tabelle, come schede filtrabili per tipo e con ricerca. Elenco in `data/meteogeek.json`
  (un elemento in cima a `esperimenti`: titolo, tipo grafico/statistica/curiosita/tabella/esperimento, **tema**, data, testo,
  link, tag, stato e anteprima facoltativi). I **temi** (le sottosezioni della home: clima, pioggia, previsioni, stazioni,
  mondo) sono definiti nel blocco `temi` dello stesso file (id, icona, nome, testo, colore): per aggiungerne uno basta
  una voce lì. La home mostra i temi come riquadri e, senza filtri, le ultime 3 prove di ciascuno con "Tutte le N prove →";
  i filtri tema, tipo e ricerca si combinano e il tema è nell'indirizzo (`meteogeek.html?tema=pioggia`). Una scheda senza
  tema (o con un tema sconosciuto) finisce in "Altre prove". Le pagine delle nuove sperimentazioni si chiamano `geek-<nome>.html` e partono
  dal modello `geek-modello.html` (non indicizzato); nel menu evidenziano MeteoGeek.
  **Verifica delle previsioni** (`geek-verifica-modello.html`): `scripts/fetch_verifica.py` (nel giro dell'Action `update-data`)
  archivia le previsioni a 7 giorni degli undici comuni di WeatherNext 3 (solo se tutti da Google) e di Open-Meteo in
  `data/verifica/log.json` (per ogni giorno e anticipo, la previsione emessa entro le 12) e il riepilogo giornaliero di
  ISCARP2 (Weather Underground, chiave pubblica di `stazioni.js`) in `data/verifica/iscarp2.json`. La pagina li confronta con le misure
  (ISCARP2 per Scarperia e San Piero, SIR per Borgo San Lorenzo) e con persistenza e climatologia. Una tantum,
  `python scripts/fetch_verifica.py --da-git` recupera dalla storia git le previsioni WeatherNext passate.
  **Spaghetti plot** (`geek-ensemble.html`): i 51 membri dell'ensemble ECMWF IFS (Open-Meteo Ensemble API; riserva NOAA GFS)
  per Borgo San Lorenzo e Firenzuola, fino a 15 giorni (temperatura a 2 m, pioggia cumulata, pressione, temperatura a 850 e 500 hPa), in `data/ensemble.json` scritto da `scripts/fetch_ensemble.py` nel giro
  dell'Action (scarica al massimo ogni 6 ore). La pagina disegna i membri, la media e la fascia 10°–90°, e calcola
  probabilità di pioggia e incertezza per giorno.
  **Microclima** (`geek-microclima.html`): profilo verticale della temperatura con le otto stazioni attive della rete regionale tra
  196 e 960 m (`data/termo.json`), ISCARP2 (Weather Underground, dal browser) e Netatmo, confronto ISCARP2/Netatmo sulle ultime 24 ore e
  statistiche storiche sulle notti d'inversione termica da `data/sir/<id>/temp.csv` (minima in basso < minima in alto).
  **Skew-T** (`geek-skewt.html`): `scripts/fetch_skewt.py` scarica da Open-Meteo (ECMWF IFS, riserva GFS) i profili su livelli di
  pressione da 1000 a 200 hPa per Borgo San Lorenzo e Firenzuola, ogni 3 ore fino a 5 giorni, in `data/skewt.json` (al massimo ogni 6 ore).
  La pagina ricalcola punto di rugiada, LCL, particella, CAPE/CIN, zero termico, indice K e acqua precipitabile e disegna il diagramma.
- **Le mie stazioni** (`stazioni.html` + `stazioni.js`, voce Stazioni del menu) — la stazione ISCARP2 di Scarperia
  (Weather Underground, letta dal browser come in home) e la stazione Netatmo: valori attuali, min/max di oggi,
  temperature delle ultime 24 ore a confronto e ultimi 7 giorni di ISCARP2. La Netatmo è letta dall'Action con
  `scripts/fetch_netatmo.py` (API Netatmo con OAuth) che scrive `data/netatmo.json`, solo moduli esterni e senza
  coordinate. Servono i segreti `NETATMO_CLIENT_ID`, `NETATMO_CLIENT_SECRET`, `NETATMO_REFRESH_TOKEN` (permesso
  read_station) e `NETATMO_KEY` (frase a piacere): il refresh token che Netatmo rinnova a ogni accesso viene
  salvato cifrato in `data/netatmo-token.enc`. Senza segreti la scheda Netatmo mostra «in arrivo».
- **Webcam del Mugello** (`webcam.html`) — mappa grande in stile scuro (OpenStreetMap / CARTO) con l'anteprima di ogni
  webcam di `data/webcam.json` (aggiornata ogni 5 minuti) e **galleria** delle foto migliori (`data/galleria.json`,
  foto in `reports/webcam/galleria/`). L'Action `webcam-scatti.yml` (una catena di esecuzioni che aspettano l'ora giusta e si riavviano da sole,
  perché le esecuzioni programmate di GitHub arrivano in ritardo di ore; all'alba avvia anche `nebbia-alba.yml`)
  10 minuti dopo l'alba e 15 minuti prima del tramonto salva una foto da ogni webcam
  nel ramo `webcam-candidati` (un solo commit, riscritto ogni volta) e apre una segnalazione «Galleria AAAA-MM-GG …»:
  si risponde con i numeri e la categoria (`2 tramonto, 5 arcobaleno`) o `no`, e `webcam-galleria.yml` aggiunge le
  foto scelte. Per temporali e arcobaleni: tab Actions → «Galleria webcam» → Run workflow (scatta subito). Una webcam
  si esclude dalla galleria con `"galleria": false` in `data/webcam.json`.
- **Gli estremi del Mugello** (`geek-hall-of-fame.html`, MeteoGeek) — record di temperatura e pioggia giornaliera
  delle stazioni SIR (`data/sir/`, Borgo da `data/bsl/borgo.json`) con controllo di qualità dichiarato (limiti fisici,
  picchi isolati, coerenza spaziale delle anomalie, piogge non confermate): `scripts/build_hall_of_fame.py` →
  `data/hall-of-fame.json`, rigenerato da `update-data.yml`.
  Comprende le stazioni ARPAE Emilia-Romagna di Firenzuola (476 m) e Bibbiana (858 m, Palazzuolo sul Senio), dal 2006, e i pluviometri di Palazzuolo sul Senio
  e Marradi:
  `scripts/fetch_arpae_stazioni.py` legge l'archivio mensile delle osservazioni ARPAE (BUFR-JSON) e scrive
  `data/arpae/stazioni.csv` e `data/arpae/<id>/temp.csv`, `prec024.csv` nel formato del SIR (una volta al giorno;
  `--dal 2006-01` ricostruisce tutto).
- **Siccità e serie secche** (`geek-siccita.html` + `geek-siccita.js`, MeteoGeek) — indice di siccità SPI a 1, 3, 6, 12 e
  24 mesi (distribuzione gamma per ogni mese del calendario, metodo di Thom), situazione attuale sugli ultimi 30, 90, 180
  e 365 giorni, classifica degli episodi di siccità e serie più lunga di giorni consecutivi sotto 1 mm di ogni anno.
  Stazioni: Borgo San Lorenzo, Firenzuola (`data/serie/firenzuola.csv`, dal 1961) e i pluviometri di
  `data/sir/mugello.json` con una serie dal 1995 o prima che arriva a oggi (`data/sir/<id>/prec99.csv`). Nessun file di
  dati né Action: tutto si ricalcola nel browser.
- **Proverbi alla prova dei dati** (`geek-proverbi.html` + `geek-proverbi.js`, MeteoGeek) — dodici proverbi del tempo
  (San Martino, giorni della merla, santi di ghiaccio, Candelora, Santa Bibiana, Santa Lucia…) verificati con le serie di
  Borgo San Lorenzo (`data/borgo-serie-lunghe.json`, pioggia da `data/sir/TOS01000999/prec99.csv`) e Firenzuola
  (`data/serie/firenzuola.csv`): scarto dalla curva stagionale liscia per i proverbi legati a una data, test di
  permutazione per quelli «se… allora», classifica dei mesi, astronomia (`astro.js`) per Santa Lucia. Nessun file di dati
  né Action: grafici, numeri e verdetti si ricalcolano nel browser a ogni visita. Per aggiungere un proverbio: un elemento
  nell'elenco `PROVERBI` di `geek-proverbi.js`.
- **Ricerca analoghi** (`geek-analoghi.html`, MeteoGeek) — i giorni dal 1951 più simili a un giorno scelto (per
  default oggi) e che cosa è successo nei tre giorni successivi. Confronta la pressione al livello del mare su 12 punti
  intorno all'Italia più temperatura, pioggia, vento e umidità a Borgo San Lorenzo (distanza euclidea pesata, calcolata
  nel browser). Dati: `data/geek/analoghi-archivio.json` (rianalisi ERA5 dal 1951 e misure SIR di Borgo, circa 2 MB,
  si allunga da solo quando è indietro di oltre 40 giorni) e `data/analoghi-oggi.json` (ultimi 92 giorni e previsione,
  ogni 3 ore), generati da `scripts/build_analoghi.py` con Open-Meteo. La carta usa `data/sinottica-mappa.json`.
- **Giornate tipo** (`geek-giornate-tipo.html`, MeteoGeek) — diagramma di flusso (Sankey) fra le 13 «giornate tipo» (gelata,
  caldo secco, afa estrema, piovoso…) di Borgo San Lorenzo, 2000-2026 (9.605 giorni, SIR): come un tipo di giornata si trasforma
  nel giorno dopo, con persistenza, cambi più frequenti e stagionalità. Dati in `data/geek/giornate-tipo.json` (conteggi per tipo,
  per stagione e successioni da almeno 20 volte), fissi: non c'è uno script che li rigeneri. Il layout è di `vendor/d3-sankey.min.js`
  (d3-sankey 0.12.3 in un file unico da 9 KB, senza CDN).
- **Nebbia in valle** (`geek-nebbia.html`, MeteoGeek) — inversione termica notturna misurata (termometri CFR,
  minime SIR di Borgo S. Lorenzo e Monte Giovi), umidità e vento CFR (`scripts/fetch_nebbia.py` → `data/nebbia.json`)
  e **diario della nebbia**: l'Action `nebbia-alba.yml` ogni mattina (appena dopo l'alba, entro le 10:30) salva la foto della webcam del lago di
  Bilancino in `reports/nebbia/AAAA-MM-GG.jpg` e le condizioni della notte, più la previsione emessa il giorno prima,
  in `data/nebbia-diario.json` (`scripts/fetch_nebbia_alba.py`). **Classificare le mattine**: in
  `data/nebbia-diario.json` mettere `"nebbia": true` (nebbia o banchi in valle), `false` (limpido) o `"incerto"`
  guardando la foto. **Metodo rapido**: ogni mattina `scripts/nebbia_issue.py apri` apre una segnalazione GitHub
  «Nebbia AAAA-MM-GG» con la foto (arriva come notifica nell'app GitHub o per email): basta rispondere con un commento
  **1** (sereno), **2** (nuvoloso), **3** (pioggia), **4** (nebbia) o **?** e l'Action `nebbia-classifica.yml` scrive
  `"cielo"` e `"nebbia"` nel diario e chiude la segnalazione («sì» e «no» valgono ancora). In alternativa,
  `geek-nebbia.html?classifica` mostra sotto ogni foto i pulsanti sereno / nuvoloso / pioggia / nebbia / incerto. Il
  calendario della nebbia colora ogni giorno secondo il cielo (nebbia in grigio). Contano solo le risposte
  del proprietario del repository. La sera lo script salva anche la previsione corrente per l'alba successiva
  (`previsione_sera`, con nuvole per strato, suolo, 850 hPa e strato limite che l'archivio Previous Runs non ha). Con almeno 60 mattine classificate (15 con nebbia e 15 senza) la pagina calibra da sola una
  regressione logistica e mostra la probabilità di nebbia delle prossime notti, solo se batte la frequenza climatologica.
  Le grandezze sono quelle delle ore dell'alba (da 3 ore prima a 1 dopo il sorgere del sole: scarto temperatura–rugiada,
  vento) più le nuvole medie e alte della notte; sei candidati aggiungono uno alla volta nubi basse, punto di rugiada,
  crossover (minima meno rugiada delle 15 del giorno prima), pioggia delle 24 ore prima, umidità del suolo o inversione
  a 850 hPa; si tiene il candidato con il Brier score più basso in leave-one-out. Il diario registra anche umidità
  all'alba, pressione, strato limite e il punto di rugiada misurato a Borgo S. Lorenzo 2.
- **Contatore visite** (`analytics.js`, incluso in tutte le pagine) — GoatCounter, gratuito e
  senza cookie, account `mugellometeoeclima`. In fondo a ogni pagina mostra il totale delle
  visite (serve l'opzione "Allow adding visitor counts on your website" in GoatCounter).
  **Google Analytics 4** (facoltativo, sempre in `analytics.js`): si attiva scrivendo l'ID di misurazione
  (`G-...`) in `GA_ID`. Usa cookie, quindi parte solo se il visitatore accetta nel banner; la scelta resta nel
  browser e si cambia con il link "Preferenze cookie" in fondo a ogni pagina. GoatCounter continua a contare tutti.
- **Pagine meteo per comune** (`meteo-<comune>.html`, 9 pagine) — una pagina statica indicizzabile per ogni comune
  (titolo, descrizione, dati strutturati e testo propri, 7 giorni già scritti nel codice per i motori di ricerca,
  link agli altri comuni). Sono **generate** da `comune.html` con `python scripts/build_pagine_comuni.py` e
  rigenerate dall'Action a ogni aggiornamento delle previsioni: non modificarle a mano, cambia `comune.html` o lo
  script (i testi introduttivi sono nell'elenco `COMUNI` dello script). Le vecchie URL `comune.html?c=N`
  rimandano alla pagina del comune. Dopo aver aggiunto pagine esegui `python scripts/gen_sitemap.py`.
- **Feed RSS** (`feed.xml`) — gli ultimi 20 numeri di *Terra & Cielo* per lettori RSS e aggregatori, con un
  elemento per numero (link a `notizie.html#n-AAAA-MM-GG`). Generato da `data/notizie.json` con
  `python scripts/build_rss.py` e rigenerato dall'Action; non va modificato a mano. È deterministico: se
  `notizie.json` non cambia, `feed.xml` non cambia. Le pagine lo annunciano con il tag `<link rel="alternate">`.
- **Crea post** (`fb-post.html`) — genera l'immagine-previsione pronta da scaricare e pubblicare su Facebook e
  Instagram: **Feed 4:5** (1080×1350), **Quadrato** (1080×1080) e **Storie 9:16** (1080×1920, con le zone alta e bassa
  lasciate libere dall'interfaccia di Instagram). Il **canale** (Facebook/Instagram) cambia la didascalia: su Facebook
  il link è nel testo e gli hashtag sono 4, su Instagram i link nel testo non sono cliccabili quindi si rimanda alla
  bio e gli hashtag sono 10, per le Storie il testo è breve e il link va nell'adesivo «Link». Gli **hashtag** sono locali
  (#mugello #meteomugello #valdisieve…) più quello del comune scelto e del tempo del giorno (#nebbia, #pioggia, #sole…).
  Il **link** ha i parametri UTM (`utm_source` = facebook/instagram, `utm_medium` = social/story, `utm_campaign` =
  previsione-oggi/domani) e può puntare alla home, a una delle 9 pagine dei comuni, al radar o alla pagina sulla nebbia;
  in GoatCounter e GA4 si vede così quale canale porta visite.
- **Condividi e installa l'app** (`condividi.js`) — sopra i «Contatti», in fondo a ogni pagina: pulsanti WhatsApp,
  Facebook, «Copia link» e, sui telefoni, «Altro…» (menu di condivisione del sistema). I link portano l'UTM
  `utm_source` = whatsapp/facebook/link/share, `utm_campaign` = condividi-pagina. Sotto, l'invito a installare l'app:
  su Chrome/Edge/Android il pulsante «Installa l'app» (evento `beforeinstallprompt`), su iPhone/iPad l'istruzione
  «Condividi → Aggiungi alla schermata Home»; non compare se l'app è già installata e «Non ora» lo nasconde per 30
  giorni. Se GoatCounter è attivo conta anche i clic come eventi (`evento/condividi-whatsapp`, `evento/installa-si`…).
  Si carica da `menu.js` nelle pagine interne e direttamente in `index.html`.
- **PWA** — installabile su telefono (icona in home, apertura a schermo intero, cache offline della struttura).

## Struttura del repo

```
index.html                     home
fb-post.html                   generatore immagini per Facebook e Instagram (feed, quadrato, Storie)
manifest.webmanifest           PWA
sw.js                          service worker (cache offline)
icon-192.png / icon-512.png / icon-maskable-512.png / favicon-64.png
data/previsioni.json           previsioni 11 comuni + 7 giorni (WeatherNext/Open-Meteo)
data/fiumi.json                livelli fiumi + invaso (aggiornato dall'Action)
data/bilancino.json            serie giornaliera invaso Bilancino (grafico)
data/allerta.json              avviso criticità meteo mostrato nel banner in alto
data/termo.json                temperature stazioni CFR Toscana (aggiornato dall'Action)
data/termo_storico.json        riepilogo giornaliero delle temperature (una riga al giorno)
scripts/fetch_previsioni.py    aggiorna data/previsioni.json (Google Weather API)
scripts/fetch_fiumi.py         aggiorna data/fiumi.json
scripts/fetch_allerta.py       aggiorna data/allerta.json
scripts/fetch_termo.py         aggiorna data/termo.json e data/termo_storico.json
scripts/fetch_idro.py          aggiorna data/idrometri.json (livelli + storico 48 ore) e data/idrometri-storico.json (30 giorni)
scripts/fetch_sinottica.py     aggiorna data/sinottica.json (carte sinottiche, ogni 6 ore)
scripts/fetch_estremi.py       aggiorna data/estremi.json (estremi meteo nel mondo, da OGIMET)
scripts/build_serie.py         prepara i dati di una stazione centenaria (data/serie/<slug>.csv/.json)
data/serie/                    serie storiche giornaliere ripulite e aggregati per il sito
reports/                       report PDF di approfondimento
.github/workflows/update-data.yml   esegue gli script ogni 30 min
.nojekyll
```

## Fiumi (GitHub Action)

`data/fiumi.json` viene aggiornato automaticamente da una GitHub Action ogni 30
minuti (o a mano dal tab **Actions → Aggiorna dati fiumi → Run workflow**).
Lo script `scripts/fetch_fiumi.py` raccoglie:
- **Fiume Sieve** — livello a **Fornacina** (TOS01004641) dalla pagina idrometria
  del Centro Funzionale Regione Toscana (CFR), con data/ora e stato
  (normale/attenzione/allarme sulle soglie CFR).
- **Invaso di Bilancino** — quota (m slm) e volume (milioni di m³) dal CSV OpenData
  del Comune di Firenze (`datastore.comune.fi.it/od/livelli_bilancino_<anno>.csv`),
  aggiornato ~quotidianamente.

Se una fonte non risponde, lo script mantiene l'ultimo valore valido.

## Previsioni WeatherNext (Google Weather API) — setup della chiave

Le previsioni degli 11 comuni usano il modello AI **WeatherNext 3** di Google
DeepMind tramite la **Google Weather API** (Google Maps Platform). La chiave NON
sta nel sito statico: la legge solo la GitHub Action, da un *secret*.

Da fare una volta sola:

1. **Google Cloud** — crea (o scegli) un progetto su
   `console.cloud.google.com` e attiva la **fatturazione** sul progetto
   (la Weather API la richiede; c'è un credito mensile gratuito).
2. **Abilita la Weather API** — in "APIs & Services → Library" cerca
   *Weather API* e premi **Enable**.
3. **Crea la chiave** — "APIs & Services → Credentials → Create credentials →
   API key". Consigliato limitarla alla sola Weather API (Restrict key →
   Restrict API → Weather API).
4. **Aggiungi il secret su GitHub** — nel repo `mugello_meteoeclima`:
   *Settings → Secrets and variables → Actions → New repository secret*,
   nome esatto **`GMAPS_WEATHER_KEY`**, valore = la chiave.
5. Lancia l'Action a mano (*Actions → Aggiorna dati → Run workflow*): scriverà
   `data/previsioni.json` con fonte "WeatherNext 3 (Google)".

Finché il secret non c'è, l'Action funziona lo stesso e scrive `previsioni.json`
con **Open-Meteo** (così il sito non resta mai senza previsioni). Anche il
browser, se `previsioni.json` mancasse, ripiega su Open-Meteo da solo.

## Banner allerta meteo

Il banner in cima alla home legge `data/allerta.json`, aggiornato
**automaticamente** dalla GitHub Action: `scripts/fetch_allerta.py` scarica il
Bollettino di Valutazione delle Criticità del CFR Toscana (PDF) e legge la
tabella ZONE DI ALLERTA / RISCHIO / TEMPI / CRITICITA' della sezione
"DESCRIZIONE DELLE CRITICITÀ PREVISTE", tenendo solo le righe che contengono
la zona **M - Mugello-Val di Sieve**: il livello (`verde` | `gialla` |
`arancione` | `rossa`) è il massimo fra quelle righe, con il relativo rischio
e la validità. Se M non compare in nessuna riga il livello è `verde`, anche con
allerte in altre zone della Toscana.

Se c'è una criticità ma la tabella non viene riconosciuta (formato del PDF
cambiato), lo script **non** usa il livello massimo regionale: scrive
`"livello": "avviso"` e un testo che rimanda al bollettino ufficiale (il banner
mostra "AVVISO").

Si può anche forzare a mano modificando `data/allerta.json` (matita "Edit" su
GitHub); alla successiva esecuzione dell'Action verrà rigenerato dal bollettino.

Test del parser (bollettino dell'11/11/2026): `python -m unittest discover -s tests`.
Per provare un PDF scaricato: `python scripts/fetch_allerta.py bollettino.pdf`.

## Pubblicare / aggiornare

Sito già su GitHub Pages (Settings → Pages → branch `main` / root).
Per aggiornare: sostituisci i file nel repo (upload web o `git push`).
URL: `https://lucavarlani-max.github.io/mugello_meteoeclima/`

## Note

- La API key di Weather Underground è dentro `index.html` (fetch diretto dal browser).
  Per nasconderla si può spostare la lettura WU in una GitHub Action con secret.

## Fonti dati

Stazione ISCARP2 (Weather Underground) · WeatherNext 3 / Google Weather API · Open-Meteo · INGV · SIR/CFR Toscana · Windy · elaborazioni L. Varlani.

## Aggiungere una stazione centenaria

1. Metti il CSV giornaliero in una cartella qualsiasi. Formati accettati: ARPA
   (`year,month,day,prec,tempMax,tempMin`, `-99.9` = mancante) oppure export NOAA
   GHCN-Daily in unità metriche (colonne `DATE, PRCP, TMAX, TMIN, SNOW`).
2. Esegui `python scripts/build_serie.py <file>.csv <slug>`: scrive
   `data/serie/<slug>.csv` (ripulito) e `data/serie/<slug>.json` (aggregati, record,
   normali e, se c'è, la neve per stagione).
3. Duplica `new-york-central-park.html` (o `milano-brera.html`) come `<slug>.html` e cambia
   titoli, testi e l'oggetto `window.SERIE` in fondo alla pagina (slug, nome, periodo
   iniziale per il confronto del riscaldamento, epoche della tabella, tacche delle strisce).
   Grafici e tabelle sono in `serie-storica.js` / `serie-storica.css`, condivisi da tutte
   le stazioni; la sezione neve compare da sola se i dati la contengono.
4. Aggiungi la scheda in `serie-storiche.html` (attributi `data-serie` e `data-early`),
   **con la foto della città in trasparenza** come le altre schede (classe `body ph`,
   `style="--foto:url('https://commons.wikimedia.org/wiki/Special:FilePath/<file>.jpg?width=800')"`,
   più la voce foto/autore/licenza nel paragrafo `.crediti` in fondo alla griglia — è una
   regola fissa, non va saltata) e il nome OMM della stazione in `links` nelle chiamate a
   `WMOCat.mount` (`serie-storiche.html` e `stazioni-centenarie.html`) per evidenziarla sulla
   mappa, solo se è davvero una delle stazioni centenarie riconosciute (vedi `data/serie/wmo-centenarie.json`).
5. **Aggiungi la stazione anche al grafico di confronto del riscaldamento** (anche questa è
   una regola fissa, non va saltata): nell'array `ST` in cima a `serie-confronto.js`
   (`{id:"<slug>",n:"<nome>",c:"<nome breve per etichette e legenda>"}`) e, se sono finiti
   i colori già definiti, una nuova coppia `--sN` (chiaro e scuro) nella regola `.rs` in
   `serie-storiche.html`. Tabella, legenda e testo si aggiornano da soli.
