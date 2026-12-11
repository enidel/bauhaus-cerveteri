# Crea le varianti del logo e i PNG del kit. Uso: python3 brand-guide/sorgente/asset.py
import re, shutil, subprocess, pathlib, tempfile
R = pathlib.Path(__file__).resolve().parents[2]
K = R/'brand-guide/kit-asset'
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

def png(svg, out, width):
    s = svg.read_text()
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', s).group(1).split()]
    h = round(width * vb[3] / vb[2])
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False) as f:
        f.write(f'<body style="margin:0"><img src="{svg.as_uri()}" style="display:block;width:{width}px;height:{h}px">')
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files',
        '--default-background-color=00000000', f'--window-size={width},{h}', f'--screenshot={out}', pathlib.Path(f.name).as_uri()],
        check=True, capture_output=True)

for name, src in [('bauhaus-cerveteri', R/'logo/logo-bauhaus.svg'), ('bauhaus-compatto', R/'assets/img/logo.svg')]:
    base = src.read_text().replace('preserveAspectRatio="none" ', '').replace('width="197" height="28.8672"', 'width="197" height="28.8672" preserveAspectRatio="xMidYMid meet"')
    variants = {
        'positivo': base,
        'negativo': base.replace('#1B2021', '#F7F8D0'),
        'mono-scuro': base.replace('#F60607', '#1B2021'),
        'mono-chiaro': base.replace('#1B2021', '#F7F8D0').replace('#F60607', '#F7F8D0'),
    }
    for v, s in variants.items():
        p = K/'logo'/f'{name}-{v}.svg'; p.write_text(s)
        png(p, K/'logo'/f'{name}-{v}.png', 2400)

# cane della hero: disegno dentro la pagina, occhi messi dal CSS (la y è riferita al riquadro visibile, 587 unità)
html = (R/'index.html').read_text()
dog = re.search(r'<svg class="hero__dog-art".*?</svg>', html, re.S).group(0)
W, H = 597.052, 887
eyes = ''.join(f'<circle cx="{float(x)*W/100:.2f}" cy="{float(y)*587/100:.2f}" r="{W*0.0566/2:.2f}" fill="#341F08"/>'
    for x, y in re.findall(r'--ex:([\d.]+)%;--ey:([\d.]+)%', html))
dog = dog.replace('<svg ', f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" ', 1).replace('</svg>', eyes + '</svg>')
(K/'illustrazioni/cane-hero.svg').write_text(dog)
png(K/'illustrazioni/cane-hero.svg', K/'illustrazioni/cane-hero.png', 1600)

for n in ['osso', 'impronta', 'timbro', 'onda', 'onda-salvia']:
    p = K/'illustrazioni'/f'{n}.svg'; shutil.copy(R/f'assets/img/{n}.svg', p)
    if not n.startswith('onda'):
        png(p, K/'illustrazioni'/f'{n}.png', 1600)
