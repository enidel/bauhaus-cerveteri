#!/usr/bin/env python3
"""
Bau-Haus Cerveteri · genera le pagine italiane e inglesi.

Uso (dalla cartella del progetto):   python3 sorgente/genera.py

Legge i modelli (modello-index.html, modello-privacy.html) e i testi
(it.json, en.json) in questa cartella, e scrive in ../site/:
  index.html, privacy.html            italiano
  en/index.html, en/privacy.html      inglese

I testi si cambiano SOLO in it.json / en.json, mai nelle pagine in site/:
alla generazione successiva verrebbero sovrascritte.
"""
import json, re, sys
from pathlib import Path

QUI = Path(__file__).resolve().parent
SITO = QUI.parent / 'site'
DOMINIO = 'https://www.bauhauscerveteri.it'
LINGUE = {'it': '', 'en': 'en/'}                 # lingua -> sottocartella
PAGINE = {'index': '', 'privacy': 'privacy.html'}  # pagina -> indirizzo


def url(lingua, pagina):
    return '/' + LINGUE[lingua] + PAGINE[pagina]


def testo_semplice(html):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', html)).replace(' :', ':').strip()


def dati_strutturati(t, lingua):
    base = DOMINIO + url(lingua, 'index')
    attivita = {
        '@type': 'LodgingBusiness',
        '@id': DOMINIO + '/#bauhaus',
        'name': 'Bau-Haus Cerveteri',
        'description': t['index']['meta.description'],
        'url': base,
        'logo': DOMINIO + '/assets/img/logo.svg',
        'image': DOMINIO + '/assets/img/favicon/android-chrome-512x512.png',
        'telephone': '+39 342 761 9815',
        'email': 'info@bauhauscerveteri.it',
        'address': {'@type': 'PostalAddress', 'streetAddress': 'Via del Sasso 80', 'postalCode': '00052',
                    'addressLocality': 'Cerveteri', 'addressRegion': 'RM', 'addressCountry': 'IT'},
        'petsAllowed': True,
        'checkinTime': '12:00',
        'checkoutTime': '10:00',
        'numberOfRooms': 1,
        'amenityFeature': [{'@type': 'LocationFeatureSpecification', 'name': s, 'value': True}
                           for s in t['_dati_strutturati']['servizi']],
        'containsPlace': {'@type': 'Apartment', 'name': t['_dati_strutturati']['appartamento'],
                          'floorSize': {'@type': 'QuantitativeValue', 'value': 70, 'unitCode': 'MTK'},
                          'occupancy': {'@type': 'QuantitativeValue', 'maxValue': 4}, 'petsAllowed': True},
        'identifier': [{'@type': 'PropertyValue', 'name': 'CIN', 'value': 'IT058029C22U3I2QUU'},
                       {'@type': 'PropertyValue', 'name': 'CIR', 'value': '058029-LOC-00091'}],
    }
    p = t['index']
    domande = sorted((k for k in p if re.fullmatch(r'faq\.text-lines(-\d+)?', k)), key=lambda k: int(k.split('-')[-1]) if k[-1].isdigit() else 1)
    faq = {'@type': 'FAQPage', '@id': base + '#faq', 'inLanguage': lingua, 'about': {'@id': attivita['@id']},
           'mainEntity': [{'@type': 'Question', 'name': testo_semplice(p[k]),
                           'acceptedAnswer': {'@type': 'Answer',
                                              'text': testo_semplice(p[k.replace('text-lines', 'p')])}}
                          for k in domande]}
    js = json.dumps({'@context': 'https://schema.org', '@graph': [attivita, faq]}, ensure_ascii=False, indent=2)
    return '<script type="application/ld+json">\n  ' + js.replace('\n', '\n  ') + '\n  </script>'


def lingue_pulsanti(t, lingua, pagina):
    link = ''.join(f'<a href="{url(l, pagina)}" hreflang="{l}" lang="{l}"' + (' aria-current="page"' if l == lingua else '')
                   + f'>{l.upper()}</a>' for l in LINGUE)
    return f'<div class="lang" role="group" aria-label="{t["_comuni"]["lingua"]}">{link}</div>'


def head_lingue(lingua, pagina):
    righe = [f'<link rel="canonical" href="{DOMINIO + url(lingua, pagina)}">']
    righe += [f'<link rel="alternate" hreflang="{l}" href="{DOMINIO + url(l, pagina)}">' for l in LINGUE]
    righe.append(f'<link rel="alternate" hreflang="x-default" href="{DOMINIO + url("it", pagina)}">')
    return '\n  '.join(righe)


def genera():
    testi = {l: json.loads((QUI / f'{l}.json').read_text(encoding='utf-8')) for l in LINGUE}
    errori = []
    for lingua, cartella in LINGUE.items():
        t = testi[lingua]
        for pagina in PAGINE:
            modello = (QUI / f'modello-{pagina}.html').read_text(encoding='utf-8')
            speciali = {'_lang': lingua, '_lingue': lingue_pulsanti(t, lingua, pagina),
                        '_head_lingue': head_lingue(lingua, pagina),
                        '_jsonld': dati_strutturati(t, lingua) if pagina == 'index' else ''}

            def metti(m):
                k = m.group(1)
                if k in speciali: return speciali[k]
                if k not in t.get(pagina, {}):
                    errori.append(f'{lingua}.json · {pagina} · manca «{k}»'); return ''
                return t[pagina][k]
            html = re.sub(r'\{\{([^}]+)\}\}', metti, modello)
            if cartella:  # le pagine nella sottocartella risalgono di un livello per i file comuni
                html = re.sub(r'((?:src|href)=")(assets/)', r'\1../\2', html)
                html = html.replace('data-source="api/', 'data-source="../api/')
            dest = SITO / cartella / f'{pagina}.html'
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(html, encoding='utf-8')
            print('scritto', dest.relative_to(SITO.parent))
    for l in LINGUE:
        for pagina in PAGINE:
            in_piu = set(testi[l].get(pagina, {})) - set(re.findall(r'\{\{([^}]+)\}\}', (QUI / f'modello-{pagina}.html').read_text(encoding='utf-8')))
            errori += [f'{l}.json · {pagina} · «{k}» non è usato nel modello' for k in sorted(in_piu)]
    if errori:
        print('\nATTENZIONE:\n  ' + '\n  '.join(errori)); sys.exit(1)


if __name__ == '__main__':
    genera()
