# coding: utf-8
"""Build the Sai Paradise static homepage from its section templates."""
from pathlib import Path

sections = Path('source/sections.html').read_text().replace(
    '<!-- FEATURE_SECTION -->', Path('source/feature-section.html').read_text()
)
sections = sections.replace('<!-- INDUSTRY_SECTION -->', Path('source/industry-section.html').read_text())
html = Path('source/page-shell.html').read_text() + sections + Path('source/dialogs.html').read_text()
# Keep whitespace between visual lines when assistive tools read headings.
html = html.replace('<br>', ' <br>')
Path('source/studio.html').write_text(html)
Path('dist/index.html').write_text(html)
Path('dist/promo/index.html').write_text('<!doctype html><meta http-equiv="refresh" content="0;url=/"><title>Sai Paradise</title><a href="/">Open Sai Paradise</a>')
print('Sai Paradise homepage built.')
