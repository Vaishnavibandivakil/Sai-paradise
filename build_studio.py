# coding: utf-8
"""Build the Sai Paradise static homepage from its section templates."""
from pathlib import Path
from html import escape
import json

sections = Path('source/sections.html').read_text().replace(
    '<!-- FEATURE_SECTION -->', Path('source/feature-section.html').read_text()
)
html = Path('source/page-shell.html').read_text() + sections + Path('source/dialogs.html').read_text()
# Keep whitespace between visual lines when assistive tools read headings.
html = html.replace('<br>', ' <br>')
Path('source/studio.html').write_text(html)
Path('dist/index.html').write_text(html)
Path('dist/promo/index.html').write_text('<!doctype html><meta http-equiv="refresh" content="0;url=/"><title>Sai Paradise</title><a href="/">Open Sai Paradise</a>')
logos = json.loads(Path('source/client-logo-provenance.json').read_text())
logo_cells = '\n'.join(
    '<div class="client-cell" tabindex="0"><span class="client-glow" aria-hidden="true"></span>'
    f'<img src="{escape(logo["local"], quote=True)}" alt="{escape(logo["name"], quote=True)}" loading="lazy">'
    '<span class="client-corners" aria-hidden="true"><i></i><i></i><i></i><i></i></span></div>'
    for logo in logos
)
clients_page = Path('source/clients-page.html').read_text().replace('<!-- CLIENT_LOGOS -->', logo_cells)
Path('dist/clients').mkdir(exist_ok=True)
Path('dist/clients/index.html').write_text(clients_page)
print(f'Sai Paradise homepage and client page built ({len(logos)} gallery marks).')
