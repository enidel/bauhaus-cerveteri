# Impagina la brand guide e la stampa in PDF. Uso: python3 brand-guide/sorgente/guida.py
import pathlib, subprocess
R = pathlib.Path(__file__).resolve().parents[2]
S = R/'brand-guide/sorgente'
OUT = R/'brand-guide/Bau-Haus-Cerveteri_Brand-Guide.pdf'
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
u = lambda p: (R/p).as_uri()
LOGO = lambda v, base='bauhaus-cerveteri': u(f'brand-guide/kit-asset/logo/{base}-{v}.svg')
ART = lambda n: u(f'brand-guide/kit-asset/illustrazioni/{n}')
IMG = lambda n: u(f'assets/img/{n}')

C = dict(ivory='#F7F8D0', sage='#D9DB9C', olive='#B5B777', olived='#51513D', red='#C62F13',
         blue='#77ABFF', cream='#FCD89D', carbon='#1B2021', white='#FFFFFF', heart='#F60607')

pages = []
def page(section, title, body, theme='ivory', intro=''):
    pages.append((section, title, body, theme, intro))

def table(head, rows, cls=''):
    return f'<table class="{cls}"><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>' + \
        ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table>'
def ul(items, cls=''): return f'<ul class="{cls}">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
def box(title, content, cls=''): return f'<div class="box {cls}"><h3>{title}</h3>{content}</div>'
def cols(*c, tpl=None):
    return f'<div class="cols" style="grid-template-columns:{tpl or "repeat(%d,1fr)" % len(c)}">' + ''.join(f'<div class="col">{x}</div>' for x in c) + '</div>'

# 01 ── come usare la guida
page('00 · Per Magnific', 'Come usare questa guida', cols(
    box('L’incarico', '<p>Sviluppare il <b>visual brand</b> di Bau-Haus Cerveteri partendo da un’identità già definita. Il lavoro è di <b>estensione</b>: direzione fotografica, sistema illustrativo, pattern e applicazioni.</p>')
    + box('In caso di dubbio, l’ordine di precedenza è', '<ol><li>Verità sul prodotto (pagine 3 e 21)</li><li>File originali del logo nel kit</li><li>Codici colore e font di questa guida</li><li>Stile illustrativo master</li><li>Interpretazione creativa</li></ol>'),
    box('Fisso: non si modifica', ul(['Logo: disegno, proporzioni, cuore rosso', 'Palette e codici HEX', 'Font: Bowlby One SC e Google Sans Flex', 'Nome, dati del prodotto, tono di voce']), 'sage')
    + box('Aperto: da sviluppare', ul(['Art direction fotografica', 'Famiglia di illustrazioni di cani', 'Pattern e texture grafiche', 'Icone', 'Applicazioni digitali, stampa, ospitalità']), 'cream'),
    box('File da caricare insieme al PDF', '<p>Cartella <b>kit-asset/</b>:</p>' + ul(['<b>logo/</b> SVG e PNG trasparenti, 2 formati × 4 versioni', '<b>illustrazioni/</b> cane master, osso, impronta, timbro, onde', '<b>palette.txt</b> con i codici colore']) + '<p>Il logo va sempre <b>importato dal file</b>, mai rigenerato da un prompt.</p>')))

page('01 · Prodotto', 'Che cos’è Bau-Haus', cols(
    '<p class="lead">Una casa per vacanze nella campagna cerite, a Cerveteri (Roma), pensata attorno a chi viaggia con il proprio cane.</p>'
    + '<div class="stats"><div><strong>70 mq</strong><span>appartamento</span></div><div><strong>≈1.000 mq</strong><span>giardino recintato, uso esclusivo</span></div><div><strong>Tutte</strong><span>le taglie e le età, senza supplemento</span></div><div><strong>H24</strong><span>clinica veterinaria a pochi minuti</span></div></div>',
    box('La casa', ul(['Camera matrimoniale e divano letto doppio', 'Veranda privata arredata, con lo sguardo fino al mare', 'Barbecue in muratura e parcheggio coperto', 'Bau-piscina da giardino, a uso riservato e stagionale', 'Aria condizionata, TV, Wi-Fi, caffè a cialde, microonde, phon', 'Biancheria da letto e bagno']))
    + box('Per il cane', ul(['Corredo incluso: ciotole, cuscini, spazzole, salviette, bustine igieniche, biancheria dedicata', 'Dog sitting su prenotazione, con supplemento e secondo disponibilità'])),
    box('Intorno', table(['Luogo', 'Distanza'], [['Mare, con Baubeach libera', '15 min'], ['Stazione di Marina di Cerveteri (treno per Roma)', '15 min'], ['Necropoli della Banditaccia, UNESCO', '10 min'], ['Trekking e dog trekking tra i colli', 'sul posto']]))
    + box('Come si prenota', '<p>Per telefono, con pagamento in loco. <b>Nessuna prenotazione o pagamento online.</b></p>'), tpl='1fr 1.15fr 1.15fr'))

page('02 · Strategia', 'Posizionamento e personalità', 
    '<div class="statement">Non solo un posto per dormire:<br>una casa totalmente <em>dog oriented</em>, non solo pet friendly.</div>' + cols(
    box('Cosa deve comunicare', ul(['<b>Libertà</b>: spazio recintato, tutto per loro', '<b>Natura</b>: prato, colli, mare', '<b>Relax</b>: rallentare, insieme', '<b>Cura</b>: per il cane e per chi lo accompagna']), 'sage'),
    box('Percezione da ottenere', '<p>Un posto accogliente e perfetto per chi ha cani. Giocoso, ma <b>pulito e professionale</b>.</p><p><b>Il protagonista è il B&amp;B.</b> I cani sono il motivo della scelta e il carattere del brand, non un tema che copre la casa e il territorio.</p>'),
    box('Equilibrio', table(['Sì', 'Non'], [['Giocoso', 'infantile'], ['Caldo', 'sdolcinato'], ['Deciso', 'urlato'], ['Di campagna', 'rustico nostalgico'], ['Curato', 'lussuoso e distante']]))),
    theme='ivory')

page('02 · Strategia', 'Nome e pubblico', cols(
    box('Come si scrive', table(['Contesto', 'Forma'], [['Logo', '<b>BAUHAUS</b> + <b>CERVETERI</b>, solo da file'], ['Testi correnti', '<b>Bau-Haus Cerveteri</b>'], ['Forma breve', '<b>Bau-Haus</b>']]))
    + box('Attenzione: non è il Bauhaus', '<p>Il nome è un gioco di parole: <b>“bau”</b>, il verso del cane in italiano, + <b>“Haus”</b>, casa in tedesco. <b>Non ha alcun legame con la scuola di design Bauhaus.</b></p><p>Escludere: geometrie costruttiviste, cerchio-quadrato-triangolo, griglie moderniste, poster anni ’20, palette a colori primari.</p>', 'redbox'),
    box('Chi è l’ospite', '<p>Chi viaggia con il cane, di ogni taglia ed età, e vuole una vacanza <b>insieme a lui</b>.</p>')
    + box('Di cosa ha bisogno', ul(['Vacanza insieme al cane senza rinunce', 'Spazi sicuri e recintati', 'Corredo del cane già pronto', 'Poter visitare Roma lasciando il cane al sicuro']))
    + box('Ipotesi ancora da validare', '<p>Peso di portarsi tutto il necessario; dove lasciare il cane durante le visite; desiderio di unire mare, natura, trekking e cultura. Età e contesto degli ospiti non sono definiti: <b>non costruire stereotipi</b>.</p>'),
    box('Chi accoglie', '<p>Un progetto al femminile, nato dall’esperienza di viaggiare con i cani. <b>Elisa</b> accoglie in struttura e vive nella stessa proprietà. <b>Veronica</b> segue le prenotazioni ed è Guida Ambientale Escursionistica. <b>Betty e J</b> accolgono scodinzolando.</p><p>Non generare ritratti o sembianze di queste persone e dei loro cani.</p>', 'sage')))

page('03 · Voce', 'Tono di voce', cols(
    box('Caratteri', '<p><b>Caldo, accogliente, rilassato.</b> La struttura parla con il “noi”, agli ospiti con il “voi”, in modo colloquiale. Frasi brevi, fatti concreti, un sorriso senza forzature.</p>')
    + box('Parole del brand', '<p class="chips">' + ''.join(f'<span>{w}</span>' for w in ['dog oriented', 'a misura di zampa', 'a prova di zampa', 'peloso', 'compagno di viaggio', 'bau-piscina', 'Baubeach', 'rallentare', 'nuovi ricordi']) + '</p>'),
    box('Frasi di riferimento', ul(['«Una vacanza nel verde a misura di zampa»', '«Non solo un posto per dormire»', '«Voi portate il vostro amico fidato, al resto pensiamo noi»', '«Piccoli, medi, grandi. Benvenuti.»', '«La valigia del vostro cane è già qua.»', '«La vostra vacanza comincia da una telefonata»', '«Parliamone a voce»'], 'quotes'), 'cream'),
    box('Sì e no', table(['Scrivere', 'Evitare'], [['«1.000 mq di prato recintato, solo per voi»', '«Un’oasi esclusiva da sogno»'], ['«Tutte le taglie, senza supplemento»', '«I pet sono i benvenuti!!!»'], ['«Verifica disponibilità»', '«Prenota online ora»'], ['«Il vostro cane»', '«Il tuo bimbo peloso»']]))
    + box('Lingue', '<p>Italiano e inglese. La versione inglese è da produrre: nei visual in inglese non inventare slogan definitivi.</p>')))

page('04 · Logo', 'Il logo', 
    f'<div class="logohero"><img src="{LOGO("positivo")}"></div>' + cols(
    box('Anatomia', '<p>Lettering pieno e compatto, dai bordi morbidi. Nella prima <b>A</b> una <b>zampa in negativo</b> con un <b>cuore rosso</b>. Sotto, CERVETERI in maiuscolo molto spaziato.</p>'),
    box('Colori del logo', '<p><b>Carbon #1B2021</b> e <b>rosso cuore #F60607</b>. Il rosso del cuore vive <b>solo nel logo</b>: non è il rosso della palette (#C62F13). La zampa lascia vedere il fondo.</p>'),
    box('Versione compatta', f'<img style="width:62%;margin:2mm 0 3mm" src="{LOGO("positivo","bauhaus-compatto")}"><p>Senza CERVETERI: intestazioni e spazi bassi, quando il nome completo compare già nello stesso materiale.</p>'),
    box('Cosa non esiste', '<p>Non c’è un simbolo autonomo: zampa e cuore non si estraggono. Versioni precedenti (multicolore con contorno verde) e il marchio “Inland Discovery” <b>non fanno parte</b> di questa identità.</p>')))

def lt(v, bg, name, note, base='bauhaus-cerveteri'):
    return f'<figure class="ltile"><div style="background:{bg}"><img src="{LOGO(v, base)}"></div><figcaption><b>{name}</b> {note}</figcaption></figure>'
page('04 · Logo', 'Versioni di colore', '<div class="g3">' +
    lt('positivo', C['ivory'], 'Positivo', 'Versione principale. Su avorio, bianco, salvia, crema.') +
    lt('positivo', C['sage'], 'Positivo su salvia', 'Come nell’apertura del sito.') +
    lt('negativo', C['carbon'], 'Negativo', 'Su carbon e oliva scuro. <i>Proposta.</i>') +
    lt('mono-scuro', C['white'], 'Monocromatico scuro', 'Stampa a un colore, timbro, incisione. <i>Proposta.</i>') +
    lt('mono-chiaro', C['olived'], 'Monocromatico chiaro', 'Un colore su fondo scuro. <i>Proposta.</i>') +
    lt('negativo', C['olived'], 'Compatto negativo', 'Spazi bassi su fondo scuro. <i>Proposta.</i>', 'bauhaus-compatto') + '</div>')

page('04 · Logo', 'Regole d’uso del logo', cols(
    box('Area di rispetto <i>(proposta)</i>', f'<div class="clear"><div><img src="{LOGO("positivo")}"></div></div><p>Spazio libero su ogni lato pari ad almeno <b>metà dell’altezza delle lettere di BAUHAUS</b>.</p>')
    + box('Dimensioni minime <i>(proposta)</i>', table(['Versione', 'Digitale', 'Stampa'], [['Con CERVETERI', '160 px', '35 mm'], ['Compatta', '120 px', '25 mm']]) + '<p>Larghezze minime. Sotto i 160 px usare la compatta. Da provare in stampa prima di produrre.</p>'),
    box('Sulle fotografie', '<p>Solo su zone calme e uniformi. Positivo su aree chiare, negativo su aree scure. Se la foto è mossa, mettere il logo su un pannello pieno della palette.</p>')
    + box('Non fare', ul(['Ridisegnare, “migliorare” o ricomporre il lettering con un font', 'Deformare, ruotare, inclinare', 'Cambiare colore alle singole lettere', 'Togliere o spostare zampa e cuore', 'Aggiungere contorni, ombre, rilievi, 3D, gradienti', 'Farlo generare o ritoccare da un modello AI'], 'no'), 'redbox')))

SW = [('ivory','Avorio','Fondo principale chiaro'),('sage','Salvia','Colore guida: apertura e sezioni'),('cream','Crema','Fondo caldo; titoli su scuro'),
      ('olive','Oliva','Superfici piccole, dettagli, divisori'),('olived','Oliva scuro','Testi su chiaro; fondo scuro'),('carbon','Carbon','Titoli, logo, fondo scuro'),
      ('red','Rosso mattone','Titolo d’apertura, accenti, percorso'),('blue','Azzurro','Bottone principale (hover #9BC0FF)')]
def sw(k, n, d):
    h = C[k]; r,g,b = (int(h[i:i+2],16) for i in (1,3,5))
    fg = C['ivory'] if k in ('olived','carbon','red') else C['carbon']
    return f'<div class="sw" style="background:{h};color:{fg}"><h3>{n}</h3><p><b>{h}</b><br>RGB {r} {g} {b}</p><small>{d}</small></div>'
page('05 · Colore', 'Palette', '<div class="g4">' + ''.join(sw(*s) for s in SW) + '</div><p class="note">Bianco #FFFFFF solo come supporto. Pantone e CMYK <b>non sono ancora definiti</b>: vanno scelti con prova colore, non convertiti in automatico.</p>')

def bar(parts): return '<div class="bar">' + ''.join(f'<div style="flex:{w};background:{C[k]};color:{C["ivory"] if k in ("olived","carbon","red") else C["carbon"]}">{lab}</div>' for k,w,lab in parts) + '</div>'
def pair(bg, fg, r, use):
    return [f'<span class="pair" style="background:{C[bg]};color:{C[fg]}">Aa Zampa</span>', f'{C[fg]} su {C[bg]}', r, use]
page('05 · Colore', 'Proporzioni e abbinamenti', 
    '<h3>Peso indicativo in una composizione <i>(proposta)</i></h3>' + bar([('ivory',35,'Avorio 35%'),('sage',27,'Salvia 27%'),('carbon',12,'Carbon 12%'),('olived',10,'Oliva sc. 10%'),('cream',7,'Crema'),('red',5,'Rosso'),('blue',2,''),('olive',2,'')]) +
    '<p class="note">Un solo fondo dominante per ogni composizione. L’azzurro segnala l’azione: non usarlo come decorazione.</p>' + cols(
    table(['Esempio','Coppia','Contrasto','Uso consentito'], [pair('ivory','carbon','15,1 : 1','tutto'), pair('sage','carbon','11,4 : 1','tutto'), pair('cream','carbon','12,1 : 1','tutto'), pair('blue','carbon','7,1 : 1','bottoni'), pair('ivory','olived','7,4 : 1','tutto'), pair('sage','olived','5,6 : 1','tutto')], 'pairs'),
    table(['Esempio','Coppia','Contrasto','Uso consentito'], [pair('carbon','cream','12,1 : 1','tutto'), pair('olived','cream','6,0 : 1','tutto'), pair('olived','sage','5,6 : 1','tutto'), pair('ivory','red','5,1 : 1','tutto'), pair('red','ivory','5,1 : 1','tutto'), pair('sage','red','3,8 : 1','<b>solo titoli grandi</b>')], 'pairs'))
    + '<p class="note">Vietati per testi piccoli: oliva scuro su oliva o azzurro, salvia su rosso, rosso su crema. Soglia: 4,5 : 1 (testo normale), 3 : 1 (testo grande).</p>')

page('06 · Tipografia', 'Due famiglie', cols(
    '<div class="spec"><small>Titoli · Bowlby One SC 400 · sempre maiuscolo</small><div class="big">Una vacanza<br>nel verde</div><div class="abc">ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>0123456789 ÀÈÉÌÒÙ &amp;?!</div></div>',
    '<div class="spec text"><small>Testi · Google Sans Flex 400 / 600 / 700</small><div class="bigt">Voi portate il vostro amico fidato, al resto pensiamo noi.</div><div class="abct">ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz<br>0123456789 àèéìòù €&amp;?!</div></div>')
    + '<p class="note">Entrambe sono disponibili su Google Fonts. Nessun font sostitutivo, script o calligrafico. Il lettering del logo non è un testo da ricomporre.</p>')

page('06 · Tipografia', 'Gerarchia', table(['Ruolo','Font e peso','Desktop 1440','Regole'], [
    ['Apertura (hero)','Bowlby One SC','≈ 91 px (fluido)','Una sola per pagina o composizione'],
    ['Frase manifesto','Bowlby One SC','fino a 152 px','«Non solo un posto per dormire»'],
    ['Titolo di sezione','Bowlby One SC','72 px (max 80)','Interlinea 0,92'],
    ['Titolo di card','Bowlby One SC','36 px','Interlinea 1'],
    ['Etichetta forte','Bowlby One SC','21 px','Numeri, distanze, nomi foto'],
    ['Bottone','Bowlby One SC','18 px','Verbo, massimo 2-3 parole'],
    ['Sottotitolo','Google Sans Flex 400','22 px','Interlinea 1,45'],
    ['Paragrafo','Google Sans Flex 400','16 px','Interlinea 1,5 · voci forti 600'],
    ['Nota','Google Sans Flex 400','14 px','Orari, note, legale'],
    ['Occhiello','Google Sans Flex 700','13 px','Maiuscolo, spaziatura +8%']], 'wide') +
    '<p class="note">Stampa e social: mantenere i rapporti tra i ruoli, non i pixel. Titoli brevi, grandi, spesso centrati; paragrafi allineati a sinistra, mai giustificati.</p>')

page('07 · Linguaggio grafico', 'Forme e composizione', cols(
    box('Angoli sempre smussati', '<div class="radii"><div style="border-radius:3mm">16 px<br><small>card piccole</small></div><div style="border-radius:5mm">24 px<br><small>foto, card</small></div><div style="border-radius:10mm">56 px<br><small>pannelli</small></div></div>')
    + box('Bottoni a pillola', '<p><span class="btn">Verifica disponibilità</span> <span class="btn outline">Chiama</span></p>')
    + box('Ombre', '<p>Quasi piatto. Solo un’ombra larga e leggerissima per separare i pannelli.</p>'),
    box('Principi di composizione', ul(['Titoli grandi e decisi, molto respiro attorno', 'Pochi fondi a tinta piena, uno per area', 'Sovrapposizione giocosa: il cane che copre la base del titolo, senza togliere leggibilità', 'Elementi leggermente ruotati o impilati a ventaglio', 'Bordo a <b>onda</b> morbida e irregolare tra due fondi', 'Pochi elementi decorativi, sparsi, mai in griglia rigida'])),
    box('Da evitare', ul(['Gradienti generici', 'Glassmorphism e sfocature decorative', 'Ombre pesanti, effetti 3D', 'File di card tutte uguali', 'Estetica corporate o tecnologica', 'Collage affollati di zampe e ossi'], 'no'), 'redbox')))

def art(f, name, note, bg): return f'<figure class="art"><div style="background:{bg}"><img src="{f}"></div><figcaption><b>{name}</b><br>{note}</figcaption></figure>'
page('07 · Linguaggio grafico', 'Elementi del brand', '<div class="g3 short">' +
    art(ART('timbro.svg'),'Timbro','Nome in cerchio e impronta. Può ruotare lentamente.',C['sage']) +
    art(ART('osso.svg'),'Osso','Bianco, pieno. Da 2 a 6 per composizione, inclinati.',C['olive']) +
    art(ART('impronta.svg'),'Impronta','Oliva, piena. Segna tappe e percorsi.',C['ivory']) +
    art(ART('onda.svg'),'Onda','Passaggio morbido tra due campiture.',C['olived']) +
    '<figure class="art"><div style="background:#F7F8D0"><svg viewBox="0 0 300 120" style="width:90%"><path d="M10 90C60 10 120 20 150 62S240 120 290 28" fill="none" stroke="#C62F13" stroke-width="9" stroke-linecap="round"/><g fill="#1B2021"><circle cx="10" cy="90" r="9"/><circle cx="150" cy="62" r="9"/><circle cx="290" cy="28" r="9"/></g></svg></div><figcaption><b>Il guinzaglio</b><br>Linea rossa continua che collega i luoghi. (Qui: schema.)</figcaption></figure>' +
    f'<figure class="art"><div style="background:#FCD89D" class="icons">' + ''.join(f'<svg viewBox="0 0 48 48">{p}</svg>' for p in ['<path d="M6 22 24 8l18 14M11 19v21h26V19M20 40V28h8v12"/>','<path d="M6 18c6-6 12 6 18 0s12 6 18 0M6 30c6-6 12 6 18 0s12 6 18 0"/>','<path d="M24 6 12 24h6L9 36h30l-9-12h6zM24 36v7"/>','<circle cx="24" cy="24" r="17"/><path d="M24 15v18M15 24h18"/>']) + '</svg></div><figcaption><b>Icone</b> <i>(direzione proposta)</i><br>A linea, tratto uniforme, estremità tonde, un colore.</figcaption></figure></div>')

page('08 · Illustrazione', 'Lo stile master', cols(
    f'<div class="master"><img src="{ART("cane-hero.png")}"></div>',
    box('È questo il riferimento', '<p>Il cane dell’apertura del sito definisce lo stile di tutte le nuove illustrazioni.</p>'
    + ul(['Campiture <b>piatte</b>, senza gradienti né volumi', 'Tratto <b>marrone scuro, spesso, a pennello</b>, con estremità tonde', 'Linee aperte e interrotte: il contorno non chiude tutta la figura', 'Pochi segni per pelo, dita, baffi', 'Occhi a punto pieno, espressione serena', 'Proporzioni morbide, posa naturale, personalità senza caricatura', 'Figura isolata su un fondo pieno']))
    + box('Colori del disegno', '<p class="dots">' + ''.join(f'<span><i style="background:{h}"></i>{h}</span>' for h in ['#341F08','#C7653B','#F1EAE3','#DE9D8F']) + '</p><p>Riservati alle illustrazioni dei cani.</p>'),
    box('Coerenza', '<p>Nel materiale attuale convivono <b>altri stili</b> (cani a linea sottile nella sezione taglie, sgabello con texture dipinta). <b>Non usarli come riferimento</b>: i soggetti vanno ricondotti allo stile master.</p>', 'redbox')
    + box('Serie da sviluppare <i>(proposta)</i>', ul(['Piccolo, medio, grande, anche anziano e cucciolo', 'Razze e meticci diversi, nessuna “mascotte” unica', 'Pose: seduto, che dorme, che nuota, in cammino, che aspetta', 'Oggetti: ciotola, cuccia, guinzaglio, asciugamano, pianta, sgabello'])), tpl='.85fr 1fr 1fr'))

def ph(f, cap): return f'<figure class="ph"><img src="{IMG(f)}"><figcaption>{cap}</figcaption></figure>'
page('09 · Fotografia', 'Direzione fotografica', 
    '<div class="g4 photos">' + ph('casa-prato.jpg','Verde pieno, casa immersa') + ph('veranda.jpg','Luoghi vissuti, materiali caldi') + ph('colline.jpg','Territorio riconoscibile') + ph('bau-piscina.jpg','Energia e gioco in acqua') + '</div>'
    '<p class="note"><b>Immagini dimostrative:</b> servono solo a indicare l’atmosfera. Non mostrano Bau-Haus, la sua piscina o i suoi dintorni e non vanno presentate come tali.</p>' + cols(
    box('Luce e colore', ul(['Luce naturale, mattino o tardo pomeriggio', 'Toni caldi, verdi credibili, ombre morbide', 'Nessun HDR, filtro pesante o saturazione artificiale'])),
    box('Soggetti', ul(['Prima la casa, il giardino, la veranda', 'Cani a proprio agio, in gesti spontanei', 'Persone di spalle o in secondo piano, in momenti lenti', 'Taglie ed età diverse']) ),
    box('Inquadratura', ul(['Ariosa, con spazio libero per il titolo', 'Anche ad altezza di cane', 'Foto a tutta area con angoli arrotondati', 'Ritagli per 16:9, 4:5, 1:1, 9:16'])),
    box('Mai', ul(['Cani travestiti o in pose umane', 'Interni di lusso o da catalogo', 'Paesaggi non mediterranei', 'Recinzioni assenti dove si promette sicurezza'], 'no'), 'redbox')))

page('10 · Il brand in uso', 'Riferimento: apertura del sito', f'<figure class="shot"><img src="{(S/"hero.png").as_uri()}"></figure><p class="note">Salvia a tutto campo, titolo rosso in Bowlby One SC, cane master che si sovrappone al titolo, timbro, ossi sparsi, un solo bottone azzurro, onda verso la sezione successiva. Il sito è in lavorazione: vale come riferimento di atmosfera e gerarchia.</p>')

page('10 · Il brand in uso', 'Movimento', cols(
    box('Carattere', '<p>Morbido, con un leggero rimbalzo. Il movimento accoglie e fa sorridere, non distrae.</p>'),
    box('Gesti del brand', ul(['Titoli che salgono una riga alla volta', 'Cane che entra dal basso, orecchie e coda che si muovono', 'Timbro in lenta rotazione, ossi che oscillano piano', 'Guinzaglio rosso che si disegna e accende le tappe', 'Card che si aprono a ventaglio'])),
    box('Valori', table(['Uso','Valore'], [['Microinterazioni','0,2–0,3 s'],['Comparse','0,8–1,1 s'],['Curva','cubic-bezier(.22,1,.36,1) oppure a molla'],['Video social','tagli calmi, 6–15 s <i>(proposta)</i>']]) + '<p>Prevedere sempre una versione statica.</p>')))

page('11 · Sviluppo', 'Cosa deve produrre Magnific', '<p class="note top">Elenco proposto, in ordine di priorità. Per ogni punto: prima 2-3 varianti di direzione, poi la serie completa.</p>' + table(['#','Deliverable','Contenuto','Formati'], [
    ['1','Moodboard e art direction','Luce, inquadrature, texture, esempi sì / no','Tavole 16:9'],
    ['2','Sistema illustrativo','8-12 cani e 8-10 oggetti nello stile master','Vettoriale o PNG trasparente ad alta risoluzione'],
    ['3','Pattern e grafiche','2-3 pattern con osso, impronta, onda; sfondi','Ripetibili, in 3 fondi della palette'],
    ['4','Set di icone','Casa, piscina, veranda, parcheggio, clima, Wi-Fi, ciotola, cuccia, vet, treno, mare, trekking','SVG, tratto uniforme'],
    ['5','Social kit','Profilo, post, storie, copertine; foto, citazione, servizio, territorio','1:1, 4:5, 9:16'],
    ['6','Ospitalità','Targa di ingresso, segnaletica, “Decalogo del buon vivere”, scheda di benvenuto con numeri utili, etichette del corredo','Mockup + impaginati A4 / A5'],
    ['7','Merchandising di benvenuto','Bandana, ciotola, asciugamano, shopper, portachiavi','Mockup'],
    ['8','Promozione','Biglietto da visita, cartolina, volantino','85×55 mm, A6, A5']], 'wide deliv') +
    '<p class="note">Nei mockup lasciare segnaposto tra parentesi quadre: [TELEFONO], [WHATSAPP], [TARIFFA], [CIN]. Il “Decalogo” non ha ancora un testo approvato: usare [TESTO DECALOGO].</p>')

page('11 · Sviluppo', 'Regola di verità', '<div class="statement">È una struttura vera: nessun’immagine generata può far credere all’ospite di trovare qualcosa che non c’è.</div>' + cols(
    box('L’AI può', ul(['Creare illustrazioni, pattern, icone, grafiche', 'Produrre moodboard <b>dichiarate come ispirazione</b>', 'Ambientare il brand in mockup di oggetti', 'Correggere con misura luce e colore di foto reali']), 'sage'),
    box('L’AI non può', ul(['Inventare casa, stanze, giardino, piscina, veranda o vista', 'Aggiungere o togliere elementi dalle foto reali (spazi, recinzioni, mare)', 'Ingrandire gli ambienti', 'Mostrare come dotazione oggetti non inclusi', 'Creare recensioni, ospiti o testimonianze finte'], 'no'), 'redbox'),
    box('Fatti da non alterare', ul(['La bau-piscina è una <b>piccola piscina da giardino</b>, stagionale, per cani', 'Il mare è a circa 15 minuti: la casa non è sulla spiaggia', 'Il dog sitting è su prenotazione, con supplemento', 'Nessuna prenotazione online']), 'cream')))

def prompt(t, p): return box(t, f'<p class="prompt">{p}</p>')
page('12 · Prompt', 'Kit di prompt', '<p class="note top">In inglese, da usare come base insieme ai file di riferimento. Le parti tra [parentesi] sono variabili. Controllare ogni risultato con la checklist: un prompt non garantisce colori esatti.</p>' + cols(
    prompt('Blocco base (anteporre sempre)', 'Visual identity for Bau-Haus Cerveteri, a dog-oriented holiday home in the countryside near Rome, Italy. Warm, relaxed, welcoming; playful but clean and professional. Palette: ivory #F7F8D0, sage #D9DB9C, olive #B5B777, dark olive #51513D, cream #FCD89D, brick red #C62F13, soft blue #77ABFF, charcoal #1B2021. Rounded shapes, generous space, solid flat backgrounds. No relation to the Bauhaus design school.')
    + prompt('Illustrazione (allegare cane-hero.png)', 'Flat illustration of a [size, breed or mixed breed] dog, [pose], matching the attached reference. Solid colour fills, thick dark brown #341F08 brush strokes with rounded ends, open broken outlines, few detail marks, solid dot eyes, calm friendly expression. Isolated on a solid [background HEX]. No gradients, no shading, no texture, no text.'),
    prompt('Moodboard fotografico (solo ispirazione)', 'Natural-light lifestyle photography, Lazio countryside near Rome, [subject: relaxed dog on grass / morning on a wooden veranda / walk on a hillside trail]. Late afternoon, warm tones, believable greens, soft shadows, candid unposed moment, airy composition with copy space. Documentary and understated, not luxury, no people facing the camera.')
    + prompt('Pattern', 'Seamless repeating pattern with simple solid dog bones, paw prints and soft hand-drawn wavy lines, sparse and irregular, two or three flat colours from the palette, plenty of negative space, no outlines, no text.'),
    prompt('Mockup (logo aggiunto dal file)', 'Product mockup of a [bandana / ceramic dog bowl / welcome card / entrance sign], solid [palette colour], matte finish, soft natural light, simple warm background. Leave a clean blank area for the logo. No text, no logos, no lettering.')
    + prompt('Negative prompt', 'gradients, glassmorphism, heavy drop shadows, 3D render, glossy plastic, neon, anime, chibi, dogs in clothes, humanised dogs, extra limbs, distorted paws, luxury resort, tropical scenery, Bauhaus school style, constructivist geometry, primary-colour geometric poster, invented text, fake logo, watermark.')))

page('13 · Controllo', 'Checklist di approvazione', cols(
    box('Brand', ul(['Il logo viene dal file originale ed è integro', 'Colori verificati sui codici HEX', 'Solo Bowlby One SC e Google Sans Flex', 'Illustrazioni coerenti con il cane master', 'Nessun riferimento alla scuola Bauhaus', 'Testi corretti in ogni lettera, accenti compresi'], 'check')),
    box('Contenuto', ul(['Nessun ambiente o dotazione inventati', 'Immagini generate non presentate come la struttura', 'Dati uguali a quelli di pagina 3', 'Segnaposto lasciati dove il dato manca', 'La casa resta protagonista, il cane dà carattere', 'Zampe, occhi e anatomia corretti'], 'check')),
    box('Resa e consegna', ul(['Contrasti rispettati', 'Leggibile anche da telefono', 'Sorgenti modificabili o vettoriali dove richiesto', 'PNG trasparenti per le figure isolate', 'Licenza d’uso commerciale chiara per ogni asset', 'Elenco di strumenti e riferimenti usati'], 'check'))) +
    cols(box('Ancora da definire (non inventare)', '<p>Telefono e WhatsApp · tariffe e periodi · CIN · foto reali della struttura e delle persone · versione inglese · testo del decalogo · numero massimo di cani · valori Pantone e CMYK.</p>', 'cream')))

# ── impaginazione ──
CSS = f'''
@font-face{{font-family:Bowlby;src:url("{u('assets/fonts/bowlby-one-sc-latin.woff2')}")}}
@font-face{{font-family:GSans;src:url("{u('assets/fonts/google-sans-flex-latin.woff2')}");font-weight:100 900}}
@page{{size:297mm 210mm;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
body{{font-family:GSans;color:#1B2021;font-size:11pt;line-height:1.42}}
.page{{width:297mm;height:209.8mm;overflow:hidden;position:relative;padding:12mm 14mm 14mm;page-break-after:always;background:#F7F8D0;display:flex;flex-direction:column;gap:4.5mm}}
.kicker{{font-size:8pt;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#51513D}}
h1,h2,h3{{font-family:Bowlby;font-weight:400}} h2{{font-size:25pt;line-height:1;margin-top:1.5mm}} h3{{font-size:12.2pt;line-height:1.15;margin-bottom:2mm}}
h3 i{{font-family:GSans;font-size:8pt}}
.body{{flex:1;display:flex;flex-direction:column;gap:4mm;min-height:0}}
.cols{{display:grid;gap:4.5mm;align-items:start}} .col{{display:flex;flex-direction:column;gap:4mm;min-width:0}}
.box{{background:#fff;border-radius:4.5mm;padding:4.5mm}} .box p+p,.box table+p,.box ul+p,.box p+ul{{margin-top:2mm}}
.sage{{background:#D9DB9C}} .cream{{background:#FCD89D}} .redbox{{border:.8mm solid #C62F13}}
ul,ol{{padding-left:4.2mm}} li{{margin-bottom:1.1mm}} ul.no{{list-style:"✕  "}} ul.check{{list-style:"☐  "}} ul.check li{{margin-bottom:2.2mm}} ul.quotes{{list-style:none;padding:0}} ul.quotes li{{font-weight:600;margin-bottom:2.2mm}}
table{{border-collapse:collapse;width:100%;font-size:10pt}} th{{text-align:left;font-size:8pt;text-transform:uppercase;letter-spacing:.08em;color:#51513D}}
th,td{{padding:1.6mm 1.8mm 1.6mm 0;border-bottom:.25mm solid #B5B777;vertical-align:top}}
.wide{{background:#fff;border-radius:4mm;font-size:10pt}} .wide th,.wide td{{padding:2.7mm 4mm}} .deliv td{{padding:2.5mm 4mm;font-size:9.4pt}}
.note{{font-size:10pt;color:#51513D}} .lead{{font-size:16pt;line-height:1.35}}
.stats{{display:grid;grid-template-columns:1fr 1fr;gap:2.5mm}} .stats div{{background:#51513D;color:#D9DB9C;border-radius:4mm;padding:4mm;min-height:31mm}} .stats strong{{display:block;font-family:Bowlby;font-weight:400;font-size:15pt;color:#FCD89D;margin-bottom:1.5mm}}
.statement{{font-family:Bowlby;font-size:21pt;line-height:1.18;text-transform:uppercase;background:#C62F13;color:#F7F8D0;border-radius:6mm;padding:8mm 9mm}} .statement em{{font-style:normal;color:#FCD89D}}
.chips span{{display:inline-block;background:#D9DB9C;border-radius:99px;padding:1mm 3mm;margin:0 1mm 1.6mm 0;font-weight:600}}
.logohero{{background:#D9DB9C;border-radius:6mm;height:78mm;display:grid;place-items:center}} .logohero img{{width:155mm}}
.g3{{display:grid;grid-template-columns:repeat(3,1fr);gap:4.5mm}} .g4{{display:grid;grid-template-columns:repeat(4,1fr);gap:4mm}}
.ltile div{{height:60mm;border-radius:5mm;display:grid;place-items:center;border:.25mm solid #B5B777}} .ltile img{{width:68mm}} figcaption{{font-size:9.6pt;margin-top:1.5mm}}
.clear{{border:.4mm dashed #C62F13;padding:7mm;margin-bottom:3mm;background:#F7F8D0}} .clear div{{border:.25mm dashed #51513D}} .clear img{{width:100%;display:block}}
.sw{{height:68mm;border-radius:5mm;padding:5mm;display:flex;flex-direction:column;gap:3mm;border:.25mm solid #B5B777}} .sw small{{margin-top:auto;font-size:8.8pt}} .sw p{{font-size:10.5pt}}
.bar{{display:flex;height:17mm;border-radius:4mm;overflow:hidden}} .bar div{{padding:2mm 2.5mm;font-size:8pt;font-weight:700;white-space:nowrap}}
.pairs{{background:#fff}} .pairs th,.pairs td{{padding:2.3mm 2mm;vertical-align:middle}} .pair{{display:inline-block;border-radius:2mm;padding:1.5mm 3mm;font-family:Bowlby;white-space:nowrap;border:.25mm solid #ccc}}
.spec{{background:#D9DB9C;border-radius:6mm;padding:8mm;height:135mm;display:flex;flex-direction:column;justify-content:space-between}} .spec.text{{background:#fff}}
.big{{font-family:Bowlby;font-size:35pt;line-height:.98;color:#C62F13;text-transform:uppercase}} .abc{{font-family:Bowlby;font-size:12.5pt;line-height:1.6}} .bigt{{font-size:25pt;line-height:1.2}} .abct{{font-size:13pt;line-height:1.7}}
.radii{{display:flex;gap:3mm}} .radii div{{flex:1;background:#D9DB9C;height:28mm;padding:6mm 2mm;text-align:center;font-weight:700}}
.btn{{display:inline-block;font-family:Bowlby;background:#77ABFF;border:.6mm solid #77ABFF;border-radius:99px;padding:2.2mm 4.5mm;font-size:9pt;text-transform:uppercase;margin:0 1mm 1mm 0}} .btn.outline{{background:none;border-color:#1B2021}}
.art div{{height:56mm;border-radius:5mm;display:flex;align-items:center;justify-content:center;gap:4mm;padding:6mm}} .art img{{max-width:100%;max-height:100%;height:44mm;width:100%;object-fit:contain}}
.icons svg{{width:15mm;height:15mm;fill:none;stroke:#1B2021;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}}
.master{{background:#D9DB9C;border-radius:6mm;height:162mm;display:grid;place-items:center;padding:5mm}} .master img{{max-width:100%;height:150mm;object-fit:contain}}
.dots span{{display:inline-block;margin-right:3mm;font-size:8.4pt}} .dots i{{display:inline-block;width:3.6mm;height:3.6mm;border-radius:50%;margin-right:1mm;vertical-align:-.6mm;border:.2mm solid #999}}
.ph img{{width:100%;height:68mm;object-fit:cover;border-radius:5mm;display:block}}
.shot img{{display:block;width:100%;border-radius:6mm}} .shot{{width:232mm;margin:0 auto}}
.prompt{{font-size:10.2pt;line-height:1.45}}
.foot{{position:absolute;left:14mm;right:14mm;bottom:6mm;display:flex;justify-content:space-between;font-size:7.5pt;color:#51513D}}
.cover{{background:#D9DB9C;align-items:center;text-align:center;padding-top:18mm}} .cover .logo{{width:175mm}} .cover h1{{font-size:31pt;color:#C62F13;text-transform:uppercase;line-height:1;margin-top:5mm}} .cover .dog{{position:absolute;bottom:-23mm;height:112mm;left:50%;transform:translateX(-50%)}}
.cover .stamp{{position:absolute;left:30mm;bottom:35mm;width:40mm}} .cover .meta{{position:absolute;right:20mm;bottom:20mm;text-align:right;font-weight:600;font-size:10pt}}
'''
html = [f'<!doctype html><html lang="it"><meta charset="utf-8"><title>Bau-Haus Cerveteri · Brand Guide</title><style>{CSS}</style><body>',
    f'<section class="page cover"><img class="logo" src="{LOGO("positivo")}"><h1>Brand guide</h1><p class="lead">Identità visiva e indicazioni di sviluppo</p><img class="dog" src="{ART("cane-hero.png")}"><img class="stamp" src="{ART("timbro.svg")}"><div class="meta">Documento per Magnific<br>Versione 1.0 · 27 novembre 2026</div></section>']
for i, (sec, title, body, theme, intro) in enumerate(pages, start=2):
    html.append(f'<section class="page"><header><div class="kicker">{sec}</div><h2>{title}</h2></header><div class="body">{body}</div><div class="foot"><span>Bau-Haus Cerveteri · Brand guide 1.0</span><span>{i}</span></div></section>')
(S/'guida.html').write_text('\n'.join(html) + '</body></html>')
subprocess.run([CHROME,'--headless=new','--disable-gpu','--allow-file-access-from-files','--no-pdf-header-footer','--virtual-time-budget=8000',f'--print-to-pdf={OUT}',(S/'guida.html').as_uri()], check=True, capture_output=True)
print(len(pages)+1, 'pagine →', OUT)
