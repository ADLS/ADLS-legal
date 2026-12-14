#!/usr/bin/env python3
"""Génère conditions/index.html à partir de conditions/terms.json (source unique des conditions d'utilisation).
Usage : python3 tools/build_terms_page.py   (puis committer terms.json et index.html ensemble)"""
import html, json, pathlib

racine = pathlib.Path(__file__).resolve().parent.parent
t = json.loads((racine / "conditions" / "terms.json").read_text(encoding="utf-8"))
e = html.escape
page = f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t['fr']['title'])} / {e(t['en']['title'])} — ADLS</title>
<style>
  :root {{ color-scheme: light dark; --fg:#1b1f24; --bg:#ffffff; --muted:#59636e; --line:#d0d7de; --accent:#0b5cad; }}
  @media (prefers-color-scheme: dark) {{ :root {{ --fg:#e6edf3; --bg:#0d1117; --muted:#9da7b3; --line:#30363d; --accent:#6cb2ff; }} }}
  html {{ background: var(--bg); }}
  body {{ margin: 0; color: var(--fg); background: var(--bg); font: 16px/1.6 system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; }}
  main {{ max-width: 46rem; margin: 0 auto; padding: 1.5rem 16px 4rem; }}
  h1 {{ font-size: 1.6rem; line-height: 1.25; margin: 0 0 1rem; }}
  h2 {{ font-size: 1.2rem; margin: 2rem 0 .5rem; padding-top: 1rem; border-top: 1px solid var(--line); }}
  a {{ color: var(--accent); }}
</style>
</head>
<body>
<main>
<h1>{e(t['fr']['title'])}<br><span lang="en">{e(t['en']['title'])}</span></h1>
<p>Applications : WetAirProperties, SteamProperty. <span lang="en">Applications: WetAirProperties, SteamProperty.</span></p>
<h2 id="fr">Français</h2>
<p>{e(t['fr']['text'])}</p>
<h2 id="en">English</h2>
<p lang="en">{e(t['en']['text'])}</p>
<p>Contact : <a href="mailto:AD_LS@ymail.com">AD_LS@ymail.com</a></p>
</main>
</body>
</html>
"""
(racine / "conditions" / "index.html").write_text(page, encoding="utf-8")
print("conditions/index.html généré")
