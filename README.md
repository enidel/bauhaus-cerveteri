# Bau-Haus Cerveteri

Sito della casa vacanze Bau-Haus Cerveteri, in italiano e inglese.
Online: https://www.bauhauscerveteri.it (italiano) e https://www.bauhauscerveteri.it/en/ (inglese).

## Com'è fatto

```
sorgente/   dove si lavora (non va online)
  it.json, en.json          i testi del sito, uno per lingua
  modello-index.html        la struttura della home
  modello-privacy.html      la struttura della pagina privacy
  genera.py                 lo script che crea le pagine
site/       il sito pronto, da caricare su Aruba
  index.html, privacy.html          italiano
  en/index.html, en/privacy.html    inglese
  assets/                           CSS, JavaScript, immagini, font
  api/disponibilita.php             legge il calendario Google delle date occupate
```

Le quattro pagine in `site/` sono **generate**: non vanno modificate a mano,
perché vengono riscritte ogni volta che si lancia `genera.py`.

## Cambiare un testo

1. Apri `sorgente/it.json` e `sorgente/en.json`. Ogni riga è
   `"nome": "testo"`: cambia solo il testo a destra, nelle due lingue.
2. Dalla cartella principale del progetto lancia:

   ```bash
   python3 sorgente/genera.py
   ```

   Scrive le quattro pagine in `site/` e segnala i testi mancanti in una
   delle due lingue. Serve solo Python 3, già presente su macOS.
3. Carica su Aruba le pagine cambiate (vedi sotto).

Le modifiche di struttura (sezioni, classi, immagini) vanno nei due modelli
`sorgente/modello-*.html`, poi si rigenera.

I testi del JavaScript (menu, mesi e messaggi del calendario) non sono nei
JSON: sono nell'oggetto `T` in cima a `site/assets/js/main.js`.

## Pubblicare su Aruba

Hosting Aruba, accesso via FTP (per esempio con Cyberduck). Si carica il
**contenuto** di `site/` nella cartella principale del dominio, mai la
cartella `sorgente/`.

- Dopo un cambio di testi: `index.html` ed `en/index.html`
  (e `privacy.html`, `en/privacy.html` se è cambiata la privacy).
- Dopo un cambio di stile o di script: i file cambiati in `assets/`.

Sul server, e solo lì, esiste `api/config.php` con l'indirizzo segreto del
calendario (modello: `site/api/config.esempio.php`). Non va mai messo nel repo.

## Anteprima su Vercel

Ogni push su GitHub crea un'anteprima su Vercel, che pubblica la cartella
`site/` (impostato in `vercel.json`). Su Vercel il calendario non mostra le
date, perché il PHP gira solo su Aruba.

## Prima del lancio definitivo

Le pagine hanno `noindex` (non indicizzate da Google): va tolto nei modelli
quando il sito è pronto, poi si rigenera e si ricarica.
