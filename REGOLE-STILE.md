# Regole di stile · Bau-Haus Cerveteri

Ogni elemento comune ha **una sola grandezza e un solo colore** in tutto il sito.
I valori stanno in `assets/css/style.css`, blocchi `TOKEN`, `COLORI` e `TIPOGRAFIA`. Nei componenti non si scrivono mai `font-size` o `color` a mano: si aggiunge la classe al gruppo giusto in `TIPOGRAFIA`.

## 1. Scala tipografica

| Ruolo | Token | Desktop (1440) | Font | Dove |
|---|---|---|---|---|
| H2 · titolo di sezione | `--fs-h2` | 72px (max 80) | Bowlby One SC | Servizi, Intorno a noi, Chi vi accoglie, Info utili, Disponibilità, FAQ, Footer |
| H3 · titolo di card | `--fs-h3` | 36px | Bowlby One SC | card servizi, card info, Tariffe, mese del calendario |
| H4 · etichetta forte | `--fs-h4` | 21px (max 22) | Bowlby One SC | valori delle stats, nome delle foto, distanze («15 MIN»), contatore 01 / 04 |
| Lead · sottotitolo | `--fs-lead` | 22px | Google Sans Flex 400 | testo della hero, sottotitoli delle sezioni, domande FAQ (700) |
| Body · paragrafo | `--fs-body` | 16px | Google Sans Flex 400 | testi delle card, paragrafi di «Chi vi accoglie», risposte FAQ, descrizioni delle tappe, voci di elenco (600) |
| Small · nota | `--fs-small` | 14px | Google Sans Flex 400 | note, orari, legenda, legale, numeri (01), voci del menu |
| Label · occhiello | `--fs-label` | 13px | Google Sans Flex 700, maiuscolo | occhielli, tag delle foto, giorni della settimana, lingua |
| Bottone | `--fs-button` | 18px | Bowlby One SC | bottoni (il bottone piccolo usa `--fs-body`) |

Pesi: paragrafi 400 · voci forti, link ed elenchi 600 · etichette e domande 700.

**Testi speciali** (classe ad hoc, fuori scala, consentiti solo questi):
- titolo hero «Una vacanza nel verde a misura di zampa» → `--fs-hero`
- «Non solo un posto per dormire» → `--fs-display`
- «Piccoli / medi / grandi» → tre grandezze crescenti (`.sizes__word--s/m/l`)
- nomi delle tappe in «Intorno a noi» → legati alla geometria della linea

## 2. Colori del testo

Ogni sezione o card dichiara il suo sfondo con **una** classe; i testi prendono i colori dal ruolo, mai da un esadecimale.

| Classe | Sfondi | Titolo `--c-title` | Testo `--c-text` | Forte `--c-strong` | Etichetta `--c-label` | Accento `--c-accent` |
|---|---|---|---|---|---|---|
| `theme-light` | ivory, sage, cream | carbon | olive-dark | carbon | olive-dark | red |
| `theme-dark` | carbon, olive-dark | cream | sage | ivory | sage | cream |
| `surface-olive` / `surface-blue` | olive, blue (solo card e piccole superfici) | carbon | carbon | carbon | carbon | carbon |
| `surface-red` | red (solo card) | ivory | ivory | ivory | ivory | ivory |

Perché olive, blue e red solo come superfici: olive-dark su olive (3,9:1) e su blue (3,5:1), e sage su red (3,8:1) non arrivano al contrasto minimo 4,5:1 per i testi piccoli. Per questo la sezione «Taglie» ha sfondo cream.

Sfondi delle sezioni: `theme-light` per hero (sage), Struttura (ivory), Servizi (sage), Taglie (cream), Intorno a noi (ivory), Info utili (sage) e FAQ (ivory); `theme-dark` per Chi vi accoglie (carbon), Disponibilità (olive-dark) e Footer (carbon). Nel testo della hero «dog oriented» è in grassetto carbon (`--c-strong`), come le altre parole in evidenza nei testi.

L'accento (red sugli sfondi chiari, cream sugli scuri) si usa solo per: titolo hero, distanze delle tappe, seconda riga di «Non solo un posto per dormire», icone delle dotazioni.

Contorno del focus (navigazione da tastiera): carbon sui temi chiari, ivory su `theme-dark`, sempre 3px con 3px di distanza.

## 3. Come aggiungere un elemento

1. Scegli il ruolo (H2, H3, H4, lead, body, small, label) e aggiungi la classe al gruppo corrispondente in `TIPOGRAFIA`.
2. Metti la sezione o la card in uno dei quattro temi (`theme-light`, `theme-dark`, `surface-olive/blue`, `surface-red`).
3. Se serve una grandezza o un colore che non c'è, non si crea una variante: si sceglie il ruolo più vicino. Un nuovo testo speciale va concordato e aggiunto all'elenco sopra.
