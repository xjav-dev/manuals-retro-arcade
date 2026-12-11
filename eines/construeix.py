#!/usr/bin/env python3
"""Construeix la web i els PDF dels manuals.

Ús (des de l'arrel del repositori):
    pip install markdown playwright && playwright install chromium
    python3 eines/construeix.py          # HTML i PDF
    python3 eines/construeix.py --nomes-html

Fonts:
    src/jocs.json        dades de cada joc (títol, dificultat, llargada…)
    src/<id>.md          text del manual (exportat del document original)
    src/imatges.json     a quin fitxer de jocs/<id>/img/ correspon cada imatge
Resultat:
    index.html, jocs/<id>/index.html i jocs/<id>/manual.pdf
"""
import html
import json
import re
import sys
from pathlib import Path

import markdown

ARREL = Path(__file__).resolve().parent.parent
SRC = ARREL / "src"

PLACEHOLDER = re.compile(r"&#91;image: (.+?)\\\]")


def estrelles(n):
    return "★" * n + "☆" * (3 - n)


def peces(n):
    return "🧩" * n


def prepara_markdown(text, imatges):
    linies = text.splitlines()
    # Treu el títol (ja surt a la capçalera) i la línia de data i autor.
    if linies and linies[0].startswith("# "):
        linies = linies[1:]
    while linies and (not linies[0].strip() or re.match(r"^\w{3} \d{1,2}, \d{4}", linies[0])):
        linies = linies[1:]
    sortida = []
    for linia in linies:
        # Les llistes niades venen amb 3 espais per nivell; Markdown en vol 4.
        m = re.match(r"^( +)(\S.*)$", linia)
        if m and len(m.group(1)) % 3 == 0:
            linia = " " * (len(m.group(1)) // 3 * 4) + m.group(2)
        sortida.append(linia)
    text = "\n".join(sortida)

    def figura(m):
        alt = m.group(1)
        if alt not in imatges:
            raise SystemExit(f"Falta la imatge «{alt}» a src/imatges.json")
        return (f'<figure><img src="img/{imatges[alt]}" alt="{html.escape(alt)}">'
                f"</figure>")

    return PLACEHOLDER.sub(figura, text)


def pagina_manual(joc, cos_html, seccions):
    index = "\n".join(f'<li><a href="#{sid}">{html.escape(nom)}</a></li>' for sid, nom in seccions)
    return f"""<!doctype html>
<html lang="ca">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{joc['titol']} · Manual de l'alumne · RETRO Arcade</title>
<link rel="stylesheet" href="../../assets/estil.css">
</head>
<body class="manual">
<header class="cap">
  <a class="tornar" href="../../index.html">← Tots els jocs</a>
  <p class="avant">Manual de l'alumne · MakeCode Arcade i RETRO Arcade</p>
  <h1>{joc['titol']}</h1>
  <p class="xips"><span class="xip">Dificultat: <b>{estrelles(joc['estrelles'])} {joc['dificultat']}</b></span>
  <span class="xip">Llargada: <b>{peces(joc['peces'])} {joc['llargada']}</b></span></p>
  <a class="boto-pdf" href="manual.pdf" download>📄 Descarrega el manual en PDF</a>
</header>
<div class="cos">
<nav class="index" aria-label="Apartats del manual">
  <p><b>En aquest manual</b></p>
  <ol>
{index}
  </ol>
</nav>
<main class="contingut">
{cos_html}
</main>
</div>
<footer class="peu">
  <a href="../../index.html">← Tots els jocs</a> · <a href="manual.pdf" download>Manual en PDF</a>
</footer>
</body>
</html>
"""


def pagina_inici(jocs):
    targetes = []
    for j in jocs:
        targetes.append(f"""  <article class="targeta">
    <a class="imatge" href="jocs/{j['id']}/index.html"><img src="jocs/{j['id']}/img/joc.png" alt="Captura del joc {j['titol']}"></a>
    <div class="text">
      <h2><a href="jocs/{j['id']}/index.html">{j['titol']}</a></h2>
      <p>{j['resum']}</p>
      <p class="dificultat">Dificultat: {estrelles(j['estrelles'])} {j['dificultat']}</p>
      <p class="dificultat">Llargada: {peces(j['peces'])} {j['llargada']}</p>
      <p class="abans">Cal haver fet abans: {j['abans']}</p>
      <p class="enllacos"><a class="boto" href="jocs/{j['id']}/index.html">Obre el manual</a>
      <a href="jocs/{j['id']}/manual.pdf" download>📄 PDF</a></p>
    </div>
  </article>""")
    return f"""<!doctype html>
<html lang="ca">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Programem jocs per a la RETRO Arcade</title>
<link rel="stylesheet" href="assets/estil.css">
</head>
<body class="inici">
<header class="cap">
  <p class="avant">MakeCode Arcade i RETRO Arcade</p>
  <h1>Programem jocs per a la RETRO Arcade</h1>
  <p class="intro">Manuals pas a pas per crear els teus propis jocs amb blocs a MakeCode Arcade i jugar-hi a la consola RETRO Arcade. Comença pel primer i ves pujant de dificultat. Les estrelles ★ indiquen com és de difícil cada joc, i les peces 🧩, com és de llarg.</p>
</header>
<main class="graella">
{chr(10).join(targetes)}
</main>
<footer class="peu">
  <p>Necessites un ordinador amb Chrome o Edge i <a href="https://arcade.makecode.com">arcade.makecode.com</a>. Per passar el joc a la consola, una RETRO Arcade amb el seu cable USB.</p>
</footer>
</body>
</html>
"""


def construeix_html():
    jocs = json.loads((SRC / "jocs.json").read_text(encoding="utf8"))
    imatges = json.loads((SRC / "imatges.json").read_text(encoding="utf8"))
    for joc in jocs:
        text = (SRC / f"{joc['id']}.md").read_text(encoding="utf8")
        md = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists", "toc"],
                               extension_configs={"toc": {"toc_depth": "2"}})
        cos = md.convert(prepara_markdown(text, imatges[joc["id"]]))
        seccions = [(t["id"], t["name"]) for t in md.toc_tokens]
        desti = ARREL / "jocs" / joc["id"]
        desti.mkdir(parents=True, exist_ok=True)
        (desti / "index.html").write_text(pagina_manual(joc, cos, seccions), encoding="utf8")
        for img in set(imatges[joc["id"]].values()):
            if not (desti / "img" / img).exists():
                raise SystemExit(f"Falta jocs/{joc['id']}/img/{img}")
        print("HTML", desti / "index.html")
    (ARREL / "index.html").write_text(pagina_inici(jocs), encoding="utf8")
    print("HTML", ARREL / "index.html")
    return jocs


def construeix_pdf(jocs):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        nav = p.chromium.launch()
        pag = nav.new_page()
        for joc in jocs:
            desti = ARREL / "jocs" / joc["id"]
            pag.goto((desti / "index.html").as_uri(), wait_until="load")
            pag.emulate_media(media="print")
            peu = (f'<div style="font-size:8px;width:100%;padding:0 14mm;color:#666;'
                   f'display:flex;justify-content:space-between;font-family:sans-serif">'
                   f"<span>{joc['titol']} · Manual de l'alumne</span>"
                   f'<span>Pàgina <span class="pageNumber"></span> de <span class="totalPages"></span></span></div>')
            pag.pdf(path=str(desti / "manual.pdf"), format="A4", print_background=True,
                    display_header_footer=True, header_template="<div></div>", footer_template=peu,
                    margin={"top": "14mm", "bottom": "16mm", "left": "14mm", "right": "14mm"})
            print("PDF ", desti / "manual.pdf")
        nav.close()


if __name__ == "__main__":
    jocs = construeix_html()
    if "--nomes-html" not in sys.argv:
        construeix_pdf(jocs)
