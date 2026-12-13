"""Genera docs/font-preview/fuentes.html con las cuatro combinaciones tipográficas.

Descarga la CSS de Google Fonts (solo el subconjunto latino), guarda los
archivos woff2 junto al HTML y reescribe las URL para que funcione sin internet.
"""

import pathlib
import re
import urllib.request

OUT = pathlib.Path("docs/font-preview")
OUT.mkdir(parents=True, exist_ok=True)

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0 Safari/537.36"
)

FAMILIES = [
    "Fraunces:opsz,wght@9..144,100..900",
    "Manrope:wght@200..800",
    "IBM+Plex+Mono:wght@400;500",
    "Newsreader:opsz,wght@6..72,200..800",
    "Inter:opsz,wght@14..32,100..900",
    "JetBrains+Mono:wght@400;500",
    "Lora:wght@400..700",
    "Work+Sans:wght@100..900",
    "Space+Mono:wght@400;700",
    "Literata:opsz,wght@7..72,200..900",
    "Instrument+Sans:wdth,wght@75..100,400..700",
]

url = "https://fonts.googleapis.com/css2?" + "&".join(f"family={f}" for f in FAMILIES) + "&display=swap"

request = urllib.request.Request(url, headers={"User-Agent": UA})
css = urllib.request.urlopen(request, timeout=60).read().decode("utf-8")

# La CSS viene en bloques precedidos por un comentario con el subconjunto.
parts = re.split(r"(/\* [a-z0-9-]+ \*/)", css)
kept_blocks = []
font_index = 0
for i in range(1, len(parts), 2):
    comment = parts[i]
    block = parts[i + 1]
    if comment not in ("/* latin */",):
        continue
    match = re.search(r"url\((https://[^)]+)\)", block)
    if not match:
        continue
    font_url = match.group(1)
    font_index += 1
    name = f"font-{font_index:02d}.woff2"
    font_request = urllib.request.Request(font_url, headers={"User-Agent": UA})
    data = urllib.request.urlopen(font_request, timeout=60).read()
    (OUT / name).write_bytes(data)
    block = block.replace(font_url, name)
    kept_blocks.append(comment + block)

local_css = "\n".join(kept_blocks)
(OUT / "fonts.css").write_text(local_css, encoding="utf-8")

OPTIONS = [
    {
        "id": "A",
        "name": "Quaderno clásico",
        "title": "Fraunces",
        "body": "Manrope",
        "mono": "IBM Plex Mono",
        "vibe": "Librería italiana antigua: elegante, literaria, con carácter.",
    },
    {
        "id": "B",
        "name": "Editorial moderna",
        "title": "Newsreader",
        "body": "Inter",
        "mono": "JetBrains Mono",
        "vibe": "Revista de diseño: limpia, muy legible, un poco más fría.",
    },
    {
        "id": "C",
        "name": "Cálida y personal",
        "title": "Lora",
        "body": "Work Sans",
        "mono": "Space Mono",
        "vibe": "Cercana y humana, como un cuaderno escrito a mano.",
    },
    {
        "id": "D",
        "name": "Máxima legibilidad",
        "title": "Literata",
        "body": "Instrument Sans",
        "mono": "IBM Plex Mono",
        "vibe": "Pensada para leer mucho: la más cómoda en pantalla pequeña.",
    },
]

SPECIMEN = [
    "Fraunces", "Manrope", "IBM Plex Mono", "Newsreader", "Inter",
    "JetBrains Mono", "Lora", "Work Sans", "Space Mono", "Literata",
    "Instrument Sans",
]


def panel(option, dark):
    title, body, mono = option["title"], option["body"], option["mono"]
    if dark:
        bg, ink, soft, accent, line = "#0E1A12", "#F3EEE1", "#A7B5A7", "#C4643B", "#2A3A2E"
        chip_bg, chip_ink = "#C4643B", "#12100C"
    else:
        bg, ink, soft, accent, line = "#F3EEE1", "#1D241E", "#5C665C", "#A94E2B", "#D8D0BE"
        chip_bg, chip_ink = "#1D241E", "#F3EEE1"
    return f"""
    <div class="panel {'dark' if dark else 'light'}" style="background:{bg};color:{ink};border-color:{line}">
      <div class="eyebrow" style="font-family:'{mono}';color:{accent}">CAPITOLO I · A1 · 12 MIN</div>
      <h3 style="font-family:'{title}';color:{ink}">Ciao al mondo!</h3>
      <p style="font-family:'{body}';color:{ink}">
        Buongiorno! Mi chiamo Giulia e sono la tua insegnante. Oggi impariamo a presentarci:
        <em>come ti chiami?</em> e <em>di dove sei?</em>
      </p>
      <p class="note" style="font-family:'{body}';color:{soft}">
        <strong style="color:{accent}">Nota:</strong> si dice «mi chiamo», non «mi sono chiamo».
      </p>
      <div class="numbers" style="font-family:'{mono}';color:{soft}">
        <span><b style="font-family:'{title}';color:{ink}">41</b> blocchi</span>
        <span><b style="font-family:'{title}';color:{ink}">18</b> esercizi</span>
        <span><b style="font-family:'{title}';color:{ink}">105′</b> totali</span>
      </div>
      <div class="buttons">
        <button style="font-family:'{mono}';background:{chip_bg};color:{chip_ink};border-color:{chip_bg}">CONTINUA</button>
        <button class="ghost" style="font-family:'{mono}';background:transparent;color:{ink};border-color:{ink}">RIPASSO</button>
      </div>
    </div>
    """


cards = []
for option in OPTIONS:
    cards.append(
        f"""
    <section class="option">
      <header>
        <span class="badge" style="font-family:'{option['mono']}'">{option['id']}</span>
        <h2 style="font-family:'{option['title']}'">{option['name']}</h2>
        <span class="combo" style="font-family:'{option['mono']}'">{option['title']} · {option['body']} · {option['mono']}</span>
      </header>
      <p class="vibe">{option['vibe']}</p>
      {panel(option, dark=False)}
      {panel(option, dark=True)}
    </section>
    """
    )

specimens = []
for family in SPECIMEN:
    specimens.append(
        f"""
    <div class="specimen">
      <div class="specimen-name" style="font-family:'{family}'">{family}</div>
      <div class="specimen-line" style="font-family:'{family}';font-weight:400">Aa Bb Cc Dd Ee Ff Gg · 0123456789 · ¿¡ «»</div>
      <div class="specimen-line" style="font-family:'{family}';font-weight:700">Aa Bb Cc Dd Ee Ff Gg · 0123456789 · ¿¡ «»</div>
    </div>
    """
    )

html = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>LINGUVERO · Muestras de tipografía</title>
<style>
{local_css}

:root {{ color-scheme: light; }}
body {{
  margin: 0; padding: 32px; background: #E9E2D2; color: #1D241E;
  font-family: 'Manrope', system-ui, sans-serif;
}}
.doc-header {{ max-width: 980px; margin: 0 auto 28px; }}
.doc-header h1 {{ font-family: 'Fraunces', serif; font-size: 42px; margin: 0 0 6px; }}
.doc-header p {{ margin: 0; color: #4C564C; max-width: 70ch; line-height: 1.5; }}
.option {{
  max-width: 980px; margin: 0 auto 40px; background: #F7F2E7;
  border: 1px solid #D8D0BE; padding: 22px 24px 26px;
}}
.option header {{ display: flex; align-items: baseline; gap: 12px; flex-wrap: wrap; }}
.option h2 {{ margin: 0; font-size: 30px; font-weight: 700; }}
.badge {{
  display: inline-block; background: #1D241E; color: #F3EEE1; padding: 2px 8px;
  font-size: 12px; letter-spacing: .08em;
}}
.combo {{ margin-left: auto; font-size: 12px; color: #6A736A; }}
.vibe {{ margin: 6px 0 16px; color: #4C564C; font-size: 14px; }}
.panel {{ border: 1px solid; padding: 20px 22px; margin-top: 14px; }}
.panel .eyebrow {{ font-size: 11px; letter-spacing: .12em; text-transform: uppercase; }}
.panel h3 {{ font-size: 32px; margin: 8px 0 10px; font-weight: 700; }}
.panel p {{ line-height: 1.55; margin: 0 0 10px; font-size: 15px; }}
.panel .note {{ font-size: 13px; }}
.numbers {{ display: flex; gap: 22px; font-size: 12px; margin: 14px 0 16px; flex-wrap: wrap; }}
.numbers b {{ font-size: 24px; font-weight: 700; margin-right: 4px; }}
.buttons {{ display: flex; gap: 10px; flex-wrap: wrap; }}
.buttons button {{
  border: 1px solid; padding: 10px 18px; font-size: 12px; letter-spacing: .1em;
  text-transform: uppercase; cursor: pointer;
}}
.specimen {{ max-width: 980px; margin: 0 auto 18px; border-bottom: 1px solid #D8D0BE; padding-bottom: 12px; }}
.specimen-name {{ font-size: 13px; color: #6A736A; margin-bottom: 4px; }}
.specimen-line {{ font-size: 22px; margin: 2px 0; }}
</style>
</head>
<body>
  <div class="doc-header">
    <h1>LINGUVERO · Opciones de tipografía</h1>
    <p>Cada opción se muestra sobre papel claro y sobre el verde muy oscuro propuesto.
       Elige una letra (A, B, C o D) o mezcla: por ejemplo «títulos de A con texto de D».</p>
  </div>
  {''.join(cards)}
  <div class="doc-header"><h1>Muestrario de cada fuente</h1></div>
  {''.join(specimens)}
</body>
</html>
"""

(OUT / "fuentes.html").write_text(html, encoding="utf-8")
print(f"Generado {OUT / 'fuentes.html'} con {font_index} archivos de fuente")
