#!/usr/bin/env python3
"""applis.json -> public/index.html. Ajouter une appli : une entrée dans applis.json, ses captures dans public/vues/."""
import json, re
from html import escape
from pathlib import Path

ICI = Path(__file__).parent
PUB = ICI / 'public'
applis = json.loads((ICI / 'applis.json').read_text())
NOMBRES = ['zéro', 'une', 'deux', 'trois', 'quatre', 'cinq', 'six', 'sept', 'huit', 'neuf', 'dix', 'onze', 'douze', 'treize', 'quatorze', 'quinze']
combien = NOMBRES[len(applis)]


def typo(t):
    t = re.sub(r' ([:;?!»])', '\u00a0\\1', t).replace('« ', '«\u00a0')
    return escape(re.sub(r'(\d) (Ko|Mo|bits)', '\\1\u00a0\\2', t))


def texte(t):  # x86-64, IA-32, CHIP-8 : jamais coupés en fin de ligne
    return re.sub(r'([A-Za-z]\w*-\d+)', r'<span class="bloc">\1</span>', typo(t))


def fiche(a, i):
    vue = lambda f, alt, l, h, c='': f'<img class="vue{c}" src="vues/{a["id"]}-{f}.avif" width="{l}" height="{h}" alt="{typo(alt)}"{"" if i == 0 and f == "a" else " loading=lazy"}>'
    for f in 'ab':
        assert (PUB / f'vues/{a["id"]}-{f}.avif').exists(), f'capture manquante : {a["id"]}-{f}'
    vues = [vue('a', a['vues'][0], 1600, 1000), vue('b', a['vues'][1], 1600, 1000)]
    if (PUB / f'vues/{a["id"]}-tel.avif').exists():
        vues.append(vue('tel', f'{a["nom"]} sur un téléphone', 585, 1266, ' tel'))
    nl = '\n          '
    return f'''    <details name="appli" id="{a["id"]}"{" open" if i == 0 else ""}>
      <summary><h2 class="nom">{typo(a["nom"])}</h2><span class="sujet">{typo(a["sujet"])}</span><img class="mini" src="vues/{a["id"]}-mini.avif" width="240" height="150" alt="" loading="lazy"></summary>
      <div class="fiche">
        <div class="cadre">
          <div class="vues" tabindex="0" role="group" aria-label="Aperçus de {typo(a["nom"])}">
          {nl.join(vues)}
          </div>
          <button class="suivante" type="button">Vue suivante</button>
        </div>
        <div class="texte">
          <div>
            <p class="phrase">{texte(a["phrase"])}</p>
            <a class="tester" href="{a["lien"]}" target="_blank" rel="noopener">Tester {typo(a["nom"])}</a>
          </div>
          <dl>
            <div><dt>À essayer</dt><dd>{texte(a["essayer"])}</dd></div>
            <div><dt>Sous le capot</dt><dd>{texte(a["capot"])}</dd></div>
          </dl>
        </div>
      </div>
    </details>'''


titre = f'Evripidis K., {combien} applis web à essayer'
desc = f'{combien.capitalize()} applis web en ligne : Linux, réseau, assembleur, Rust, SQL, langues. Un aperçu de chacune et un bouton pour la tester.'
jetons = ' '.join(f'--{a["id"]}-fond: {a["fond"]}; --{a["id"]}-encre: {a["encre"]};' for a in applis)
porte = lambda a: f'--fond: var(--{a["id"]}-fond); --encre: var(--{a["id"]}-encre);'
couleurs = '\n'.join(f'#{a["id"]} {{ {porte(a)} view-transition-name: {a["id"]}; }}\nbody:has(#{a["id"]}[open]) {{ {porte(a)} }}\n::view-transition-group({a["id"]}) {{ background: var(--{a["id"]}-fond); }}' for a in applis)
p = applis[0]
css = (PUB / 'style.css').read_text()
debut, fin = '/*COULEURS*/', '/*FIN COULEURS*/'
bloc = f'{debut}\n:root {{ {jetons} }}\nbody {{ {porte(p)} }}\n{couleurs}\n{fin}'
css = re.sub(re.escape(debut) + r'(.*?' + re.escape(fin) + ')?', lambda m: bloc, css, count=1, flags=re.S)
(PUB / 'style.css').write_text(css)

(PUB / 'index.html').write_text(f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titre}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="{p["fond"]}">
<meta property="og:type" content="website">
<meta property="og:title" content="{titre}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://evripidis-k.vercel.app/partage.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="icone.svg" type="image/svg+xml">
<link rel="preload" href="police/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
</head>
<body>
  <header class="tete">
    <h1>{titre}</h1>
    <p>Sans compte ni installation.</p>
  </header>
  <main class="mur">
{chr(10).join(fiche(a, i) for i, a in enumerate(applis))}
  </main>
<script src="mur.js"></script>
</body>
</html>
''')
(PUB / 'icone.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">' + ''.join(f'<path fill="{a["fond"]}" d="M{i*64/5:.1f} 0h13v64h-13z"/>' for i, a in enumerate([applis[k] for k in (0, 3, 5, 7, 10)])) + '</svg>\n')
print(len(applis), 'applis')
