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
    index.html, ruta/index.html, ruta/full-de-ruta.pdf,
    jocs/<id>/index.html i jocs/<id>/manual.pdf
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
  <a class="tornar" href="../../index.html">← Tots els jocs</a> <a class="tornar" href="../../ruta/index.html">· 🗺️ Full de ruta</a>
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
  <p class="accions-cap"><a class="boto boto-ruta" href="ruta/index.html">🗺️ Full de ruta: per quin joc començo?</a></p>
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


# --- Full de ruta -----------------------------------------------------------
# Graella del diagrama: cada joc té "ruta": [columna, fila] a src/jocs.json.
NODE_W, NODE_H = 260, 132
PAS_X, PAS_Y = 350, 220
MARGE = 40


def _caixa(col, fila):
    x = MARGE + col * PAS_X
    y = MARGE + 24 + fila * PAS_Y
    return x, y


def _etiqueta(x, y, text, recomanat=False):
    amplada = 8 * len(text) + 18
    classe = "etiq recomanat" if recomanat else "etiq"
    return (f'<g class="{classe}"><rect x="{x - amplada / 2:.0f}" y="{y - 13}" width="{amplada}" height="26" rx="13"/>'
            f'<text x="{x}" y="{y + 5}" text-anchor="middle">{html.escape(text)}</text></g>')


def _fletxa(origen, desti, text, recomanat=False, desp=None):
    """Camí en angle recte d'un joc a un altre, amb la seva etiqueta."""
    ox, oy = _caixa(*origen["ruta"])
    dx, dy = _caixa(*desti["ruta"])
    ocx, dcx = ox + NODE_W / 2, dx + NODE_W / 2
    fo, fd = origen["ruta"][1], desti["ruta"][1]
    if fo == fd:  # mateixa fila: de costat a costat
        x1, x2 = (ox + NODE_W, dx) if dx > ox else (ox, dx + NODE_W)
        y = oy + NODE_H / 2
        cami = f"M{x1},{y} H{x2 - (8 if dx > ox else -8)}"
        lx, ly = (x1 + x2) / 2, y - 22
    elif fd == fo + 1:  # fila següent: baixa, gira i torna a baixar
        mig = oy + NODE_H + (PAS_Y - NODE_H) / 2
        cami = f"M{ocx},{oy + NODE_H} V{mig} H{dcx} V{dy - 8}"
        if ocx != dcx:  # etiqueta al tram horitzontal, lluny de la punta
            lx, ly = (ocx + dcx) / 2, mig
        else:
            lx, ly = dcx, (oy + NODE_H + dy) / 2 - 4
    else:  # salta files: surt pel costat, baixa pel passadís entre columnes i entra per dalt
        dreta = dcx > ocx
        x1 = ox + NODE_W if dreta else ox
        y1 = oy + NODE_H / 2
        gx = x1 + (PAS_X - NODE_W) / 2 if dreta else x1 - (PAS_X - NODE_W) / 2
        mig = dy - (PAS_Y - NODE_H) / 2
        cami = f"M{x1},{y1} H{gx} V{mig} H{dcx} V{dy - 8}"
        lx, ly = (gx + dcx) / 2, mig
    if desp:  # ajust a mà de l'etiqueta quan en toca una altra
        lx, ly = lx + desp[0], ly + desp[1]
    classe = "aresta recomanat" if recomanat else "aresta"
    return (f'<path class="{classe}" d="{cami}" marker-end="url(#{"punta-r" if recomanat else "punta"})"/>',
            _etiqueta(lx, ly, text, recomanat))


def _node(j, prefix):
    x, y = _caixa(*j["ruta"])
    extra = ""
    if not j["depen"]:
        extra = (f'<g class="insignia"><rect x="{x + NODE_W / 2 - 62}" y="{y - 30}" width="124" height="26" rx="13"/>'
                 f'<text x="{x + NODE_W / 2}" y="{y - 12}" text-anchor="middle">Comença aquí</text></g>')
    linia3 = "👥 2 jugadors" if j.get("parella") else f"{peces(j['peces'])} {j['llargada']}"
    linia4 = f"{peces(j['peces'])} {j['llargada']}" if j.get("parella") else ""
    return f"""<a href="{prefix}jocs/{j['id']}/index.html" class="node">
  {extra}<rect class="fons" x="{x}" y="{y}" width="{NODE_W}" height="{NODE_H}" rx="14"/>
  <text class="nom" x="{x + 14}" y="{y + 30}">{html.escape(j['titol'])}</text>
  <image href="{prefix}jocs/{j['id']}/img/joc.png" x="{x + 14}" y="{y + 46}" width="88" height="66" preserveAspectRatio="xMidYMid slice"/>
  <rect class="marc" x="{x + 14}" y="{y + 46}" width="88" height="66" rx="4"/>
  <text class="estrelles" x="{x + 114}" y="{y + 66}">{estrelles(j['estrelles'])}</text>
  <text class="dada" x="{x + 114}" y="{y + 86}">{j['dificultat']}</text>
  <text class="dada" x="{x + 114}" y="{y + 106}">{linia3}</text>
  <text class="dada" x="{x + 114}" y="{y + 124}">{linia4}</text>
</a>"""


def diagrama_ruta(jocs, prefix):
    per_id = {j["id"]: j for j in jocs}
    camins, etiquetes = [], []
    for j in jocs:
        for d in j["depen"]:
            c, e = _fletxa(per_id[d["id"]], j, d["porta"], d.get("tipus") == "recomanat", d.get("desp_etiqueta"))
            camins.append(c)
            etiquetes.append(e)
    cols = max(j["ruta"][0] for j in jocs) + 1
    files = max(j["ruta"][1] for j in jocs) + 1
    w = 2 * MARGE + (cols - 1) * PAS_X + NODE_W
    h = 2 * MARGE + 24 + (files - 1) * PAS_Y + NODE_H
    nodes = "\n".join(_node(j, prefix) for j in jocs)
    return f"""<svg class="diagrama-svg" viewBox="0 0 {w} {h}" role="img" aria-label="Diagrama de dependències entre els jocs">
<defs>
  <marker id="punta" viewBox="0 0 10 10" refX="2" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4b2fa8"/></marker>
  <marker id="punta-r" viewBox="0 0 10 10" refX="2" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#1f8a8a"/></marker>
</defs>
{chr(10).join(camins)}
{nodes}
{chr(10).join(etiquetes)}
</svg>"""


def pagina_ruta(jocs):
    per_id = {j["id"]: j for j in jocs}
    files = []
    for j in jocs:
        cal = [per_id[d["id"]]["titol"] for d in j["depen"] if d.get("tipus") != "recomanat"]
        rec = [per_id[d["id"]]["titol"] for d in j["depen"] if d.get("tipus") == "recomanat"]
        abans = j["abans"].rstrip(".")
        abans = abans[0].upper() + abans[1:]
        if rec:
            abans += f'<br><span class="rec">Recomanat: {" i ".join(rec)}</span>'
        xips = "".join(f'<span class="concepte">{html.escape(a)}</span>' for a in j["aprens"])
        parella = "<br><span class='parella'>👥 2 jugadors</span>" if j.get("parella") else ""
        files.append(f"""<tr>
  <td><a href="../jocs/{j['id']}/index.html"><b>{html.escape(j['titol'])}</b></a>{parella}</td>
  <td class="nowrap"><span class="est">{estrelles(j['estrelles'])}</span> {j['dificultat']}</td>
  <td class="nowrap">{peces(j['peces'])} {j['llargada']}</td>
  <td>{abans}</td>
  <td>{xips}</td>
</tr>""")
    return f"""<!doctype html>
<html lang="ca">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Full de ruta · Programem jocs per a la RETRO Arcade</title>
<link rel="stylesheet" href="../assets/estil.css">
</head>
<body class="ruta">
<header class="cap">
  <a class="tornar" href="../index.html">← Tots els jocs</a>
  <p class="avant">MakeCode Arcade i RETRO Arcade</p>
  <h1>Full de ruta</h1>
  <p class="intro">Cada joc t'ensenya coses que faràs servir en els següents. Segueix les fletxes: abans de començar un joc, fes els jocs d'on surten les seves fletxes.</p>
  <p class="accions-cap"><a class="boto-pdf" href="full-de-ruta.pdf" download>📄 Descarrega el full de ruta en PDF</a></p>
</header>
<main class="cos-ruta">
<section class="caixa">
  <h2>Mapa dels jocs</h2>
  <ul class="llegenda">
    <li><span class="mostra-fletxa"></span> Cal haver fet aquest joc abans</li>
    <li><span class="mostra-fletxa recomanat"></span> Recomanat abans, però no imprescindible</li>
    <li><span class="est">★☆☆</span> Dificultat &nbsp; 🧩 Llargada</li>
    <li>Damunt de cada fletxa: què hi aprens que et servirà després</li>
  </ul>
  <div class="diagrama">
{diagrama_ruta(jocs, "../")}
  </div>
  <p class="nota-mobil">Al mòbil, pots lliscar el mapa cap als costats.</p>
</section>
<section class="caixa">
  <h2>Camí recomanat</h2>
  <ol class="cami">
    <li><b>Batalla aèria.</b> És el primer per a tothom: hi aprens a fer sprites, moure'ls i fer que xoquin.</li>
    <li><b>Corre i salta.</b> Gravetat, coses a l'atzar i accions que es repeteixen cada pocs mil·lisegons.</li>
    <li><b>Bombes al laberint.</b> El primer mapa de rajoles i les primeres funcions pròpies.</li>
    <li><b>El ratolí golafre.</b> Torna a fer servir el mapa de rajoles i et presenta les llistes.</li>
    <li><b>La serp.</b> Tot el cos de la serp és una llista: hi afegeixes el cap i en treus la cua a cada salt.</li>
    <li><b>Tetris.</b> El repte final: tot el joc funciona amb una llista de 200 caselles.</li>
  </ol>
  <p class="apart">Si és la primera vegada que programes, pots fer abans <b>Pluja de fruita</b>: és curt i només fa servir blocs bàsics. També va bé per repassar abans de començar els altres.</p>
  <p class="apart"><b>Duel de pales</b> el pots fer quan vulguis després de Batalla aèria. És per jugar <b>dues persones amb una sola consola</b>: un mou la pala amb la creu i l'altre amb els botons A i B. Busca un company per provar-lo! Després, amb el que hi has après dels rebots, pots fer <b>Trenca-maons</b>.</p>
  <p class="apart">Quan hagis fet <b>Corre i salta</b> i <b>Bombes al laberint</b>, pots fer <b>Salta plataformes</b>: hi ajuntes la gravetat i el mapa de rajoles per crear tres nivells amb una granota que camina animada.</p>
</section>
<section class="caixa">
  <h2>Què aprens a cada joc</h2>
  <div class="taula-ruta">
  <table>
    <thead><tr><th>Joc</th><th>Dificultat</th><th>Llargada</th><th>Cal haver fet abans</th><th>Què hi aprens</th></tr></thead>
    <tbody>
{chr(10).join(files)}
    </tbody>
  </table>
  </div>
</section>
<section class="caixa consells">
  <h2>Abans de començar qualsevol joc</h2>
  <ul>
    <li>Necessites un ordinador amb <b>Chrome</b> o <b>Edge</b> i entrar a <a href="https://arcade.makecode.com">arcade.makecode.com</a>.</li>
    <li>Per jugar a la consola, una <b>RETRO Arcade</b> amb el seu cable USB. A l'últim pas de cada manual hi ha com passar-hi el joc.</li>
    <li>Prova el joc al simulador cada vegada que el manual diu <b>«Prova-ho»</b>. Si alguna cosa no va, mira la taula <b>«Si alguna cosa no funciona»</b> del final del manual.</li>
    <li>Quan acabis un joc, prova els <b>reptes</b> del final del manual abans de passar al següent.</li>
    <li>No hi ha pressa: cada persona va al seu ritme.</li>
  </ul>
</section>
</main>
<footer class="peu">
  <a href="../index.html">← Tots els jocs</a> · <a href="full-de-ruta.pdf" download>Full de ruta en PDF</a>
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
    (ARREL / "ruta").mkdir(exist_ok=True)
    (ARREL / "ruta" / "index.html").write_text(pagina_ruta(jocs), encoding="utf8")
    print("HTML", ARREL / "ruta" / "index.html")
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
        pag.goto((ARREL / "ruta" / "index.html").as_uri(), wait_until="load")
        pag.emulate_media(media="print")
        peu = ('<div style="font-size:8px;width:100%;padding:0 14mm;color:#666;'
               'display:flex;justify-content:space-between;font-family:sans-serif">'
               "<span>Full de ruta · Programem jocs per a la RETRO Arcade</span>"
               '<span>Pàgina <span class="pageNumber"></span> de <span class="totalPages"></span></span></div>')
        pag.pdf(path=str(ARREL / "ruta" / "full-de-ruta.pdf"), format="A4", print_background=True,
                display_header_footer=True, header_template="<div></div>", footer_template=peu,
                margin={"top": "12mm", "bottom": "16mm", "left": "12mm", "right": "12mm"})
        print("PDF ", ARREL / "ruta" / "full-de-ruta.pdf")
        nav.close()


if __name__ == "__main__":
    jocs = construeix_html()
    if "--nomes-html" not in sys.argv:
        construeix_pdf(jocs)
