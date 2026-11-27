# coding: utf-8
"""Build the Sai Paradise static homepage from its section templates."""
from pathlib import Path
from html import escape
import json

sections = Path('source/sections.html').read_text().replace(
    '<!-- FEATURE_SECTION -->', Path('source/feature-section.html').read_text()
)
nav = Path('source/site-nav.html').read_text()
footer = Path('source/site-footer.html').read_text()
sections = sections.replace('<!-- SITE_FOOTER -->', footer)
html = Path('source/page-shell.html').read_text().replace('<!-- SITE_NAV -->', nav) + sections + Path('source/dialogs.html').read_text()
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
clients_page = Path('source/clients-page.html').read_text().replace('<!-- CLIENT_LOGOS -->', logo_cells).replace('<!-- SITE_NAV -->', nav).replace('<!-- SITE_FOOTER -->', footer)
Path('dist/clients').mkdir(exist_ok=True)
Path('dist/clients/index.html').write_text(clients_page)
for slug, title, description in [
    ('about', 'About', 'The Sai Paradise story, engineering approach and manufacturing legacy.'),
    ('infrastructure', 'Infrastructure', 'Explore the Sai Paradise manufacturing and design facility in Hyderabad.'),
    ('products', 'Products', 'Wire harness machines and equipment from Sai Paradise.'),
    ('sitemap', 'Sitemap', 'Explore the pages and product categories of Sai Paradise Machine Tools.'),
    ('contact', 'Contact', 'Get in touch with Sai Paradise Machine Tools in Hyderabad.'),
]:
    content = Path(f'source/pages/{slug}.html').read_text()
    page = Path('source/inner-page-shell.html').read_text()
    for marker, value in {'PAGE_SLUG': slug, 'PAGE_TITLE': title, 'PAGE_DESCRIPTION': description,
                          'SITE_NAV': nav, 'PAGE_BODY': content, 'SITE_FOOTER': footer}.items():
        page = page.replace(f'<!-- {marker} -->', value)
    output = Path('dist') / slug / 'index.html'
    output.parent.mkdir(exist_ok=True)
    output.write_text(page)
print(f'Sai Paradise homepage, client gallery and five main pages built ({len(logos)} gallery marks).')
