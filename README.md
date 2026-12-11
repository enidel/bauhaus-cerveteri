# Bau-Haus Cerveteri · nuovo layout

Rifacimento del sito `Progetti/bau-haus-cerveteri/06-design/sito-figma/`.
**Si tengono**: contenuti, palette, font, immagini, logo, elementi grafici.
**Cambia**: il layout, nuovo layout (materiale di lavoro in `reference/`, fuori dal sito).

## Cartelle

| Cartella | Contenuto |
|---|---|
| `_originale/` | `index.html`, `style.css`, `main.js` del sito-figma (solo consultazione, non modificare) |
| `assets/img/` | Immagini e SVG usati dal sito (logo, onde, impronta, timbro, freccia, cane, vapore, foto) |
| `ds/` | Design system: `tokens.css`, `tokens.json`, `design-system.md`, regole, contrasti |
| `immagini-originali/` | Foto dimostrative in alta risoluzione |
| `logo/` | Logo sorgente (jpg/png) |
| `reference/` | Materiale di lavoro, non pubblicato |

## Elementi già presenti (brand)

- **Font**: Bowlby One SC (titoli), Google Sans Flex 400/600/700 (testi), caricati da Google Fonts; font di riserva calibrati sulle stesse misure, così il cambio non sposta il testo. L'ingresso della hero aspetta i font (al massimo 1 secondo)
- **Palette**: sage `#d9db9c` (fondo pagina), olive `#b5b777`, olive-dark `#51513d`, red `#c62f13` (titoli in evidenza), blue `#77abff` (bottoni) con testo `#1e2c43`, cream `#fcd89d`, ivory `#f7f8d0`, carbon `#1b2021`
- **Sezioni e contenuti** (in ordine): header con nav e switch IT/EN · hero «Una vacanza nel verde a misura di zampa» · numeri (1.000 mq, bau-piscina, tutte le taglie, vet H24) · Struttura (10 dotazioni + foto) · Servizi (4 voci numerate) · Taglie «Piccoli, medi, grandi» · Intorno a noi (4 luoghi con distanze) · Chi vi accoglie · Info utili e tariffe · Disponibilità con calendario · FAQ (6) · Footer contatti
- **CTA principale**: «Verifica disponibilità» → telefono / WhatsApp, nessun pagamento online
- **Segnaposto ancora aperti**: telefono, WhatsApp, orari, tariffe, CIN, testo «Chi vi accoglie», 3 risposte FAQ, numero massimo di cani e supplemento

## Nuovo layout · comportamento delle sezioni

| Sezione | Cosa fa |
|---|---|
| Hero | Titolo centrato su tre righe, cane illustrato che copre la base di «zampa» e segue il cursore con gli occhi (solo con mouse); quando il cursore si avvicina a «Verifica disponibilità», telefono o WhatsApp (o ci arriva la tastiera) muove le orecchie e socchiude gli occhi, contento. Il cane è un SVG dentro la pagina, con le orecchie in gruppi separati; sgabello con pianta, timbro rotante e ossa decorative; a destra testo, contatti tondi e bottone; la hero occupa tutta la prima schermata; sotto, l'onda ivory continua nella Struttura e la barra stats parte dalla piega sovrapponendosi all'onda. Su mobile e tablet: titolo, testo e bottoni, poi il cane. Ingresso con curve a molla: navbar → titolo una riga alla volta (0,6s) → cane (1,3s) → timbro, testo, bottoni e ossa (2s) → la coda scodinzola (2,4s) |
| Titoli di sezione | Entrano come quello della hero: una riga alla volta che sale da una maschera, con lo stesso leggero rimbalzo, quando arrivano nello schermo. Stesso ingresso per i testi con classe `text-lines` (riga per riga, più rapido) e per gli elenchi con classe `rise-list` (voce per voce, riga dopo riga). Usati in tutte le sezioni: occhielli, sottotitoli, paragrafi, domande delle FAQ, garanzie, colonne del footer; `data-delay` fa partire il testo dopo il titolo. Blocchi (foto, bottoni, calendario, tariffe) salgono e compaiono con lo stesso rimbalzo (`reveal`, ritardo con `--d`) |
| Passaggi tra sezioni | La sezione che esce sta sopra, con gli angoli bassi tondi, e scopre la successiva |
| Struttura | Titolo fermo al centro, le foto scorrono da destra sopra il titolo raddrizzandosi. In basso, ai lati di «Foto dimostrative», due pulsanti tondi portano al centro la foto precedente o successiva |
| Servizi | Sezione ferma, mazzo di 4 card: quella in cima vola via ruotando. Accanto al contatore (01 / 04) due pulsanti tondi, precedente e successivo, portano alla card voluta con uno scorrimento morbido; ai due estremi il pulsante si spegne |
| Taglie | Prima compare lo sfondo con ossi e linee, poi ogni parola porta con sé il suo cane: «Piccoli» il cane a sinistra, «medi» quello a destra, «grandi» quello al centro. Poi gli ossi oscillano piano e il cane grande muove la lingua, ansimando |
| Intorno a noi | Un "guinzaglio" rosso si disegna con lo scroll, accende le 4 tappe e fa comparire le impronte |
| Chi vi accoglie | Foto a sinistra (segnaposto) con il logo Inland Discovery sovrapposto in basso a destra, come un adesivo, a destra occhiello, titolo e due paragrafi; su mobile la foto sta sopra il testo |
| Info utili | Le 3 card partono impilate e ruotate e si aprono a ventaglio |

File: `index.html`, `assets/css/style.css`, `assets/js/main.js`. Con "riduci movimento" attivo le sezioni restano statiche.
Anteprima: `python3 -m http.server 8765` nella cartella, poi http://127.0.0.1:8765

Regole di tipografia e colori: `REGOLE-STILE.md` (una grandezza e un colore per ogni ruolo).
