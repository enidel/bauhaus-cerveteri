# Bau-Haus Cerveteri — Design System

Design system del sito vetrina di Bau-Haus Cerveteri, B&B pet-friendly nella campagna cerite. Versione 2.0 del 7 novembre 2026, livello di accessibilità WCAG 2.2 AAA.

Sorgenti nel progetto: `06-design/ds/design-system.md` (decisioni), `tokens.json` e `tokens.css` (valori), `base.css` (stili e bottoni), `report-contrasti.md` (verifiche). Vista visiva: canvas Design «Bau-Haus · Design System».

## Principi

- **Giocoso ma pulito.** Titoli grandi e decisi in BBH Hegarty, testo sobrio in Google Sans, pochi fondi colorati.
- **Il B&B al centro.** Gli animali compaiono solo nelle sezioni dedicate (taglie ammesse, servizi per loro).
- **AAA per scelta.** Testo normale ≥ 7:1, testo grande ≥ 4,5:1, bordi, icone e focus ≥ 3:1. Gli stati non si affidano mai al solo colore.
- **Solo token.** Nessun colore, font, spazio o raggio fuori da questo sistema.

## Come si usano i token

Tre livelli: **primitivi** (`brand-300`, `grey-900`), **semantici** (`text-heading`, `bg-surface-warm`), **componenti** (`.btn--primary`). Nei componenti e nelle pagine si usano i semantici; i primitivi solo dove un semantico non esiste ancora (va segnalato e aggiunto).

## Accessibilità

| Regola | Valore |
|---|---|
| Testo normale | ≥ 7:1 |
| Testo grande (≥ 24px, o ≥ 19px in grassetto) | ≥ 4,5:1 |
| Bordi di controlli, icone, focus | ≥ 3:1 |
| Focus | anello 2px, offset 2px: `focus` (brand-900) su chiaro, `focus-inverse` (bianco) su scuro |
| Target touch | ≥ 44 × 44px (bottone md 56px, sm 48px) |
| Interlinea paragrafi | ≥ 1,5 |
| Larghezza paragrafi | max 70 caratteri |
| Disabilitati | esenti dal contrasto (WCAG 1.4.6) |
| Movimento | rispettare `prefers-reduced-motion`: animazioni disattivate |

## Colori

### Palette

Ogni famiglia ha 10 valori, da 50 a 900.

| Famiglia | Ruolo | Base |
|---|---|---|
| Brand | identità, azioni | brand-500 `#00AFE8` |
| Accent | rosso pieno; uso principale accent-50 per superfici e fondi | accent-500 `#F60607` |
| Grey | testi e neutri | grey-500 `#626262` |
| Yellow, Green, Red | solo colori di servizio (avviso, successo, errore) | 500 |

### Testo

| Token | Valore | Dove |
|---|---|---|
| `text-heading` | grey-900 | Titoli, su ogni fondo chiaro |
| `text-body` | grey-600 | Paragrafi, **solo su bianco** (7,00:1, al limite) |
| `text-body-on-tint` | grey-700 | Paragrafi su fondi 50 (accent, brand, grey) |
| `text-inverse` | white | Testo su fondi scuri |
| `text-accent` | accent-700 | Testo in evidenza, solo su bianco |
| `text-disabled` | grey-500 | Elementi disabilitati |

### Fondi

| Token | Valore | Testo da usare sopra |
|---|---|---|
| `bg-page` | white | text-heading, text-body |
| `bg-surface-warm` | accent-50 | text-heading, text-body-on-tint |
| `bg-surface-cool` | brand-50 | text-heading, text-body-on-tint |
| `bg-surface-neutral` | grey-50 | text-heading, text-body-on-tint |
| `bg-inverse` | grey-900 | text-inverse |
| `bg-inverse-brand` | brand-900 | text-inverse |

Fondi scuri ammessi per testo bianco e componenti alternativi: grey-800, grey-900, brand-900, accent-800. brand-800 (7,04:1) è al limite: non usarlo come fondo.

### Bordi, link, stati

| Token | Valore | Uso |
|---|---|---|
| `border-subtle` | grey-100 | Divisori decorativi |
| `border-default` | grey-400 | Bordi di input e controlli (3,90:1) |
| `border-strong` | grey-900 | Bordo del bottone secondario |
| `link` / `link-hover` | brand-800 / brand-900 | Link su bianco |
| `link-on-tint` / `-hover` | brand-900 / grey-900 | Link su fondi 50 |
| `link-inverse` / `-hover` | white / brand-100 | Link su fondi scuri |
| `error-*` | red-50 · red-500 · red-800 | fondo · bordo e icona · testo |
| `success-*` | green-50 · green-700 · green-900 | fondo · bordo e icona · testo |
| `warning-*` | yellow-50 · yellow-800 · grey-900 | fondo · bordo e icona · testo |
| `info-*` | brand-50 · brand-800 · brand-900 | fondo · bordo e icona · testo |

### Non fare

- Testo bianco su brand-500 o più chiari (2,53:1).
- Testo grey-600 su fondi colorati: usare grey-700.
- Accent-500 come colore di testo o di stato: il rosso di errore è la famiglia red.
- Il colore come unico segnale di uno stato: aggiungere icona o testo.

## Tipografia

| Font | Pesi | Uso |
|---|---|---|
| BBH Hegarty | 400 | Display-1, Display-2, H1, H2, H3. **Mai sotto 24px.** |
| Google Sans | 400, 600 | H4, body, small, xs, bottoni |

Scala Major Third (1,25), base 16px, arrotondata al pixel. I titoli sono fluidi: crescono con `clamp()` dal valore mobile (schermo 390px) al valore desktop (1440px). Il testo non cambia.

| Stile | Mobile px | Desktop px | Interlinea | Uso |
|---|---|---|---|---|
| Display-1 | 48 | 61 | 1,1 | **Solo hero**, una volta per pagina |
| Display-2 | 40 | 49 | 1,1 | Titoli forti in pagina (fasce, aperture di sezione) |
| H1 | 33 | 39 | 1,2 | Titolo di sezione |
| H2 | 28 | 31 | 1,2 | Sottosezione |
| H3 | 24 | 25 | 1,2 | Titoli di card e servizi |
| H4 | 19 | 20 | 1,3 | Google Sans 600: etichette forti, titoletti |
| Body | 16 | 16 | 1,5 | Paragrafi, max 70 caratteri |
| Small | 13 | 13 | 1,5 | Note, didascalie, bottone sm |
| XS | 10 | 10 | 1,5 | **Solo testi non essenziali** (es. «Foto dimostrativa») |

In Figma si disegnano i due estremi: frame 390px e 1440px.

Regole: un solo Display-1 per pagina; non saltare livelli di titolo nell'HTML (la gerarchia semantica resta h1 → h2 → h3 anche se lo stile visivo è Display); niente testo giustificato.

## Spacing

Solo multipli di 8. Token primitivi `space-N` = N × 8px.

| Token | px | Token | px |
|---|---|---|---|
| space-1 | 8 | space-6 | 48 |
| space-2 | 16 | space-8 | 64 |
| space-3 | 24 | space-10 | 80 |
| space-4 | 32 | space-12 | 96 |
| space-5 | 40 | space-16 | 128 |

### Regole d'uso

Breakpoint: tablet da 768px, desktop da 1024px. Le distanze crescono man mano che gli elementi sono meno legati tra loro.

| Relazione | Token | Mobile | Tablet | Desktop |
|---|---|---|---|---|
| Spazio verticale di sezione (sopra e sotto) | `space-section-y` | 64 | 64 | 96 |
| Intestazione di sezione → contenuto | `space-section-head` | 32 | 32 | 48 |
| Occhiello → titolo | `space-eyebrow` | 8 | 8 | 8 |
| Titolo → paragrafo | `space-title-text` | 16 | 16 | 16 |
| Display → paragrafo | `space-title-text-display` | 24 | 24 | 24 |
| Paragrafo → paragrafo | `space-paragraph` | 24 | 24 | 24 |
| Testo → bottoni | `space-text-actions` | 32 | 32 | 32 |
| Display → bottoni | `space-text-actions-display` | 40 | 40 | 40 |
| Bottone ↔ bottone | `space-actions-gap` | 16 | 16 | 16 |
| Padding interno card | `space-card-padding` | 24 | 24 | 32 |
| Gap tra card in griglia | `space-grid-gap` | 16 | 16 | 24 |
| Margini laterali pagina | `page-margin` | 16 | 32 | 64 |
| Larghezza massima contenuto | `content-max` | — | — | 1312 |

Regole: il padding di una card resta sempre maggiore del gap tra le card; lo spazio tra sezioni è il doppio di quello tra intestazione e contenuto.

## Raggi

| Token | px | Uso |
|---|---|---|
| radius-none | 0 | — |
| radius-xs | 4 | dettagli piccoli |
| radius-sm | 8 | input |
| radius-md | 16 | card |
| radius-lg | 24 | immagini e hero |
| radius-pill | 999 | bottoni e tag |

## Movimento

Poche animazioni, coerenti, leggere: CSS e un solo IntersectionObserver, nessuna libreria.

| Regola | Valore |
|---|---|
| Proprietà animate | solo `opacity` e `transform` |
| Durate | 200ms (microinterazioni) · 400ms (aperture, header) · 700ms (comparse) |
| Curva | una sola: `cubic-bezier(.22, 1, .36, 1)` |
| Comparse | una volta sola, alla prima entrata nello schermo |
| Movimento automatico oltre 5 secondi | serve un modo per fermarlo (WCAG 2.2.2) |
| Riduci movimento | tutto compare subito, nessuna animazione |

| Animazione | Dove | Effetto |
|---|---|---|
| Bottoni | tutti | freccia +4px nella sua direzione in hover · scala 0,98 alla pressione |
| FAQ | accordion | risposta con dissolvenza dall'alto · «+» ruota in «×» |
| Scroll alle ancore | menu e CTA | scroll morbido |
| Hover foto | foto e galleria | scala 1,03 dentro la cornice |
| Comparsa | titoli, testi, card | dissolvenza + 16px dal basso, in sequenza ogni 80ms |
| Entrata foto | foto e galleria | zoom da 1,08 a 1 con dissolvenza |
| Titolo hero | hero | righe che salgono da una maschera, al caricamento |
| Coda | ultima «A» del titolo hero | bianca come il titolo; scodinzola dopo la comparsa del titolo, ogni 6 secondi, per 3 volte; di nuovo al passaggio del mouse |
| Header | header fisso | dopo 80px di scroll passa da 96 a 72px e compare un'ombra leggera |
| Contatore | «1.000 mq» | da 0 a 1.000 in 1 secondo, alla prima comparsa |

Da non usare: librerie di animazione (GSAP, Lenis), parallasse forte, cursore personalizzato, nuovi loop continui.

## Componenti

Per ora un solo componente, **Button**, in sei livelli da richiamare per numero (dettagli nella sua scheda):

| N. | Livello | Classe | Fondo |
|---|---|---|---|
| 1 | Primario | `.btn--primary` | chiaro |
| 2 | Primario alternativo | `.btn--primary-alt` | scuro |
| 3 | Secondario | `.btn--secondary` | chiaro |
| 4 | Secondario alternativo | `.btn--secondary-alt` | scuro |
| 5 | Text-link | `.btn--link` | chiaro |
| 6 | Text-link alternativo | `.btn--link-alt` | scuro |

Da aggiungere man mano: card, input e form, badge e tag, FAQ (accordion), header e menu, footer, calendario.

## Come si aggiorna il sistema

**Nuovo componente o modifica a un componente**

1. Canvas Design: nuova tavola con livelli, stati e dimensioni.
2. Convalida di Gabriele. Se la riscrive, vale la sua versione.
3. Docs (artifact Design System): scheda del componente con regole, anteprima e CSS.
4. Questo file.

**Regole testuali** (uso, divieti, processi): niente canvas. Si scrivono nel Docs, poi qui.

## Contenuti mancanti

Dove un testo non è ancora disponibile si usa un segnaposto tra parentesi quadre, es. `[TELEFONO]`, `[TARIFFA PERIODO]`, `[CHI SONO]`. Mai testo inventato.

## Da decidere

- Da confermare: interlinee, raggi semantici, stati dei bottoni, colori di stato, regole d'uso dei bottoni.

---

## Componente · Button

Bottone in sei livelli di gerarchia, da richiamare per numero, in tre dimensioni (md 16px, sm 13px, xs 13px compatta), forma pill.

### Gerarchia

| N. | Livello | Classe | Fondo | Default | Hover | Pressed | Disabled |
|---|---|---|---|---|---|---|---|
| 1 | Primario | `.btn--primary` | chiaro | brand-300 + grey-900 (9,56:1) | brand-200 | brand-100 | grey-100 + grey-500 |
| 2 | Primario alternativo | `.btn--primary-alt` | scuro | white + brand-900 (9,76:1) | brand-50 | brand-100 | grey-800 + grey-400 |
| 3 | Secondario | `.btn--secondary` | chiaro | trasparente, bordo 2px e testo grey-900 | fondo grey-50 | fondo grey-100 | bordo grey-300, testo grey-500 |
| 4 | Secondario alternativo | `.btn--secondary-alt` | scuro | trasparente, bordo 2px e testo bianco | fondo white, testo grey-900 | fondo brand-100, testo grey-900 | bordo grey-500, testo grey-400 |
| 5 | Text-link | `.btn--link` | chiaro (bianco) | brand-800 sottolineato (7,04:1) | brand-900, sottolineatura 2px | grey-900 | grey-500 |
| 6 | Text-link alternativo | `.btn--link-alt` | scuro | bianco sottolineato | brand-100, sottolineatura 2px | brand-200 | grey-400 |

Fondi scuri ammessi per i livelli 2, 4 e 6: grey-800, grey-900, brand-900, accent-800.

### Dimensioni

| Dimensione | Classe | Testo | Altezza | Padding |
|---|---|---|---|---|
| md | `.btn` | Google Sans 600, 16/24px | 56px | 16px / 32px |
| sm | `.btn .btn--sm` | Google Sans 600, 13/16px | 48px | 16px / 24px |
| xs | `.btn .btn--xs` | Google Sans 600, 13/16px | 36px visibile, area di tocco 44px | 8px / 16px |

I text-link hanno altezza minima 44px e nessun padding orizzontale.

La xs si usa solo in header e spazi stretti. CTA dell'header: sm su desktop e tablet, xs su mobile (sotto 768px). L'area di tocco resta 44px con uno pseudo-elemento invisibile (4px sopra e sotto): non rimuoverlo.

### Regole

- Un solo bottone di livello 1 per area visibile: è l'azione principale (nel sito: «Chiama», «Verifica le disponibilità»).
- Il livello 3 accompagna il livello 1 come alternativa; mai due primari affiancati.
- Su fondi scuri usare solo i livelli 2, 4 e 6.
- Etichette: verbo all'infinito o imperativo, massimo 3 parole.
- Elemento HTML: `<button>` per le azioni, `<a href>` per la navigazione (stesse classi).
- Focus: anello 2px con offset 2px, `focus` (brand-900) su chiaro, `focus-inverse` (bianco) sui livelli 2, 4 e 6.
- Icone: 24px in md, 16px in sm e xs, distanza 8px dal testo; un bottone solo icona ha sempre `aria-label`.

### Non fare

- Testo bianco su brand-500: 2,53:1, non arriva neanche all'AA.
- Bottoni accent o rossi: il rosso è riservato agli errori.
- Aree di tocco sotto i 44px (la xs è più bassa solo visivamente).
