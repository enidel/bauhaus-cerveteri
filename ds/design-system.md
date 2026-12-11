# Design system — Bau-Haus Cerveteri

Versione 2.0 · 2026-11-07 · sostituisce la v1 del 31/10.
File generati: `tokens.json`, `tokens.css`, `base.css`, `report-contrasti.md`. Vista visiva: canvas Design «Bau-Haus · Design System».

## Progetto
nome_progetto: Bau-Haus Cerveteri
brief: 01-brief/brief-sito.md
reference: 06-design/reference/references.md (Woonpact, Peri, PiFi, Voldog, Barkly)
base_sito: 06-design/sito/home (la versione in ds/pagine non si usa)

## Direzione visiva
direzione_visiva: giocoso ma pulito e professionale; titoli grandi e decisi; focus sul B&B; hero foto a tutto campo con angoli arrotondati in stile PiFi; pochi sfondi colorati

## Accessibilità
livello: WCAG 2.2 AAA
testo_normale: ≥ 7:1
testo_grande: ≥ 4.5:1 (≥ 24px, o ≥ 19px grassetto)
componenti_icone_focus: ≥ 3:1
touch_target: ≥ 44×44px (bottoni md 56px, sm 48px)
focus: anello 2px, offset 2px, brand-900 su chiaro, bianco su scuro
disabled: esenti dal contrasto

## Colori · primitivi
fonte: Palette.jpg (10 valori per famiglia, 50–900)
brand: 50 #E6F7FD · 100 #B0E6F8 · 200 #8ADAF4 · 300 #54C9F0 · 400 #33BFED · 500 #00AFE8 · 600 #009FD3 · 700 #007CA5 · 800 #006080 · 900 #004A61
accent: 50 #FEE6E6 · 100 #FCB2B2 · 200 #FB8C8D · 300 #F95859 · 400 #F83839 · 500 #F60607 · 600 #E00506 · 700 #AF0405 · 800 #870304 · 900 #670303
grey: 50 #EFEFEF · 100 #CECECE · 200 #B7B7B7 · 300 #969696 · 400 #818181 · 500 #626262 · 600 #595959 · 700 #464646 · 800 #363636 · 900 #151515
servizio (base 500): yellow #FED501 · green #61BD44 · red #BD4446 (scale complete in tokens.json)
white: #FFFFFF
nota_accent: rosso pieno, uso principale accent-50 per superfici e fondi

## Colori · semantici
text-heading: grey-900
text-body: grey-600 (solo su bianco: 7.00:1, al limite)
text-body-on-tint: grey-700 (su fondi 50)
text-inverse: white
text-accent: accent-700 (solo su bianco)
bg-page: white
bg-surface-warm: accent-50 · bg-surface-cool: brand-50 · bg-surface-neutral: grey-50
bg-inverse: grey-900 · bg-inverse-brand: brand-900
border-subtle: grey-100 · border-default: grey-400 · border-strong: grey-900
link: brand-800 su bianco · brand-900 su fondi 50 · white su scuro
stati: error red-50/red-500/red-800 · success green-50/green-700/green-900 · warning yellow-50/yellow-800/grey-900 · info brand-50/brand-800/brand-900 (fondo/bordo-icona/testo)

## Bottoni
dimensioni: md 16px (altezza 56, padding 16/32) · sm 13px (altezza 48, padding 16/24) · xs 13px (altezza visibile 36, padding 8/16, area di tocco 44; solo header e spazi stretti)
forma: pill
1_primario: fondi chiari · brand-300 + grey-900 · hover brand-200 · pressed brand-100
2_primario_alternativo: fondi scuri · white + brand-900 · hover brand-50 · pressed brand-100
3_secondario: fondi chiari · trasparente, bordo 2px e testo grey-900 · hover grey-50 · pressed grey-100
4_secondario_alternativo: fondi scuri · trasparente, bordo 2px e testo white · hover white + grey-900 · pressed brand-100 + grey-900
5_text_link: fondi chiari · brand-800 sottolineato · hover brand-900 · pressed grey-900
6_text_link_alternativo: fondi scuri · white sottolineato · hover brand-100 · pressed brand-200
disabled: grey-100 + grey-500 (chiari) · grey-800 + grey-400 (scuri)
fondi_scuri_ammessi: grey-800, grey-900, brand-900, accent-800

## Tipografia
font_titoli: BBH Hegarty 400 (Display, H1–H3; mai sotto 24px)
font_testo: Google Sans 400, 600 (H4, body, small, xs)
base_px: 16
rapporto: 1.25 (Major Third)
scala: display-1 61 (solo hero) · display-2 49 · h1 39 · h2 31 · h3 25 · h4 20 · body 16 · small 13 · xs 10 (solo testi non essenziali)
scala_mobile (390px): display-1 48 · display-2 40 · h1 33 · h2 28 · h3 24 · h4 19 · testo invariato
passaggio: fluido con clamp() tra 390 e 1440px
interlinea: display 1.1 · h1–h3 1.2 · h4 1.3 · body/small/xs 1.5
larghezza_paragrafo: max 70ch
arrotonda: pixel intero

## Spazi e raggi
spazi: 8, 16, 24, 32, 40, 48, 64, 80, 96, 128 (token space-1 … space-16 = multiplo × 8)
breakpoint: tablet 768 · desktop 1024
sezione_verticale: 64 mobile · 96 desktop
intestazione_contenuto: 32 mobile · 48 desktop
occhiello_titolo: 8
titolo_paragrafo: 16 (24 sotto i Display)
paragrafo_paragrafo: 24
testo_bottoni: 32 (40 sotto i Display)
bottone_bottone: 16
padding_card: 24 mobile · 32 desktop
gap_griglia: 16 mobile · 24 desktop
margini_laterali: 16 mobile · 32 tablet · 64 desktop
larghezza_contenuto: 1312px
raggi: 0, 4, 8, 16, 24, pill
raggio_bottoni: pill · raggio_card: 16 · raggio_immagini: 24 · raggio_input: 8

## Da decidere
- Interlinee, raggi semantici, stati dei bottoni, colori di stato, regole d'uso dei bottoni: proposti da Claude, da confermare.

## Cosa non fare
- Nessun colore, font, spazio o raggio fuori dai token.
- Nessun testo grey-600 su fondi colorati: usare grey-700.
- Nessun testo bianco su brand-500 o più chiari.
- Accent-500 mai come colore di testo o di stato: il rosso di errore è red.
- Il focus è il B&B, gli animali solo in sezioni dedicate (es. taglie ammesse).
