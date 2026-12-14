# Programem jocs per a la RETRO Arcade

Manuals pas a pas per crear jocs amb blocs a [MakeCode Arcade](https://arcade.makecode.com) i jugar-hi a la consola **RETRO Arcade** d'Elecfreaks. Pensats per a alumnes de 5è i 6è de primària.

**Web dels manuals:** https://xjav-dev.github.io/manuals-retro-arcade/

| Joc | Dificultat | Llargada | Manual | PDF |
| --- | --- | --- | --- | --- |
| Pluja de fruita | ★☆☆ Fàcil | 🧩 Curt | [web](jocs/pluja-de-fruita/index.html) | [PDF](jocs/pluja-de-fruita/manual.pdf) |
| Batalla aèria | ★☆☆ Fàcil | 🧩 Curt | [web](jocs/batalla-aeria/index.html) | [PDF](jocs/batalla-aeria/manual.pdf) |
| Corre i salta | ★★☆ Mitjana | 🧩🧩 Mitjà | [web](jocs/corre-i-salta/index.html) | [PDF](jocs/corre-i-salta/manual.pdf) |
| Duel de pales | ★★☆ Mitjana | 🧩🧩 Mitjà | [web](jocs/duel-de-pales/index.html) | [PDF](jocs/duel-de-pales/manual.pdf) |
| Trenca-maons | ★★☆ Mitjana | 🧩🧩 Mitjà | [web](jocs/trenca-maons/index.html) | [PDF](jocs/trenca-maons/manual.pdf) |
| Bombes al laberint | ★★☆ Mitjana | 🧩🧩 Mitjà | [web](jocs/bombes-al-laberint/index.html) | [PDF](jocs/bombes-al-laberint/manual.pdf) |
| El ratolí golafre | ★★☆ Mitjana | 🧩🧩 Mitjà | [web](jocs/ratoli-golafre/index.html) | [PDF](jocs/ratoli-golafre/manual.pdf) |
| Salta plataformes | ★★☆ Mitjana | 🧩🧩 Mitjà | [web](jocs/salta-plataformes/index.html) | [PDF](jocs/salta-plataformes/manual.pdf) |
| La serp | ★★★ Difícil | 🧩🧩 Mitjà | [web](jocs/la-serp/index.html) | [PDF](jocs/la-serp/manual.pdf) |
| Tetris | ★★★ Difícil | 🧩🧩🧩 Llarg | [web](jocs/tetris/index.html) | [PDF](jocs/tetris/manual.pdf) |

Per saber per quin joc començar, mireu el **[full de ruta](ruta/index.html)** ([PDF](ruta/full-de-ruta.pdf)): un diagrama que mostra quins jocs cal haver fet abans de cadascun i què s'hi aprèn.

## Què hi ha al repositori

- `index.html` i `jocs/<joc>/index.html`: la web que veu l'alumnat.
- `ruta/`: el full de ruta (diagrama de dependències) en web i en PDF. Es genera a partir dels camps `depen`, `aprens` i `ruta` de `src/jocs.json`.
- `jocs/<joc>/manual.pdf`: el mateix manual en PDF, que es pot descarregar des de cada pàgina.
- `jocs/<joc>/img/`: captures del joc i dels blocs.
- `src/`: el text de cada manual en Markdown i les dades dels jocs.
- `eines/construeix.py`: torna a generar la web i els PDF a partir de `src/`.

## Com actualitzar un manual

```bash
pip install markdown playwright
playwright install chromium
python3 eines/construeix.py
```

Edita `src/<joc>.md` (o `src/jocs.json` per a la portada) i torna a executar l'script: regenera els HTML i els PDF.
