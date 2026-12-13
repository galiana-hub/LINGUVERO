"""Descarga las fuentes elegidas (OFL) como TTF y las deja en res/font."""

import pathlib
import re
import urllib.request

OUT = pathlib.Path("app/src/main/res/font")
OUT.mkdir(parents=True, exist_ok=True)

FAMILIES = {
    "Lora": {
        "query": "Lora:wght@400;600;700",
        "prefix": "lora",
        "weights": {400: "regular", 600: "semibold", 700: "bold"},
    },
    "Inter": {
        "query": "Inter:wght@400;500;600;700",
        "prefix": "inter",
        "weights": {400: "regular", 500: "medium", 600: "semibold", 700: "bold"},
    },
    "JetBrains Mono": {
        "query": "JetBrains+Mono:wght@400;500;700",
        "prefix": "jetbrains_mono",
        "weights": {400: "regular", 500: "medium", 700: "bold"},
    },
}

for family, config in FAMILIES.items():
    url = f"https://fonts.googleapis.com/css2?family={config['query']}"
    css = urllib.request.urlopen(url, timeout=60).read().decode("utf-8")
    blocks = re.findall(
        r"@font-face\s*\{[^}]*font-weight:\s*(\d+);[^}]*src:\s*url\((https://[^)]+)\)[^}]*\}",
        css,
    )
    for weight, font_url in blocks:
        weight = int(weight)
        suffix = config["weights"].get(weight)
        if suffix is None:
            continue
        target = OUT / f"{config['prefix']}_{suffix}.ttf"
        data = urllib.request.urlopen(font_url, timeout=60).read()
        target.write_bytes(data)
        print(f"{family} {weight}: {target} ({len(data) // 1024} KB)")
