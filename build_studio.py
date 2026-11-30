# coding: utf-8
"""Build the Sai Paradise static homepage from its section templates."""
from pathlib import Path
from html import escape
from urllib.parse import quote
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
product_groups = json.loads(Path('source/product-families.json').read_text())
product_count = sum(len(group['families']) for group in product_groups)
family_number = 0
family_group_html = []
sitemap_family_html = []
for group_index, group in enumerate(product_groups, 1):
    rows = []
    sitemap_rows = []
    for slug, name in group['families']:
        family_number += 1
        number = f'{family_number:02d}'
        label = escape(name)
        rows.append(
            f'<a class="family-row" id="family-{escape(slug, quote=True)}" '
            f'href="/contact/?product={quote(name)}"><span>{number}</span>'
            f'<strong>{label}</strong><i aria-hidden="true">↗</i></a>'
        )
        sitemap_rows.append(
            f'<a href="/products/#family-{escape(slug, quote=True)}">{label} <span aria-hidden="true">↗</span></a>'
        )
    family_group_html.append(
        f'<div class="family-group"><div class="family-group-head"><span>{group_index:02d} / '
        f'{len(group["families"]):02d} FAMILIES</span><h3>{escape(group["title"])}</h3></div>'
        f'<div class="family-rows">{"".join(rows)}</div></div>'
    )
    sitemap_family_html.append(
        f'<div class="sitemap-family-group"><h3>{escape(group["title"])}</h3>{"".join(sitemap_rows)}</div>'
    )
product_directory = (
    '<section class="family-directory dark-section" id="all-families" aria-labelledby="families-heading">'
    f'<div class="section-kicker"><span>THE COMPLETE PRODUCT INDEX</span><span>{product_count:02d} PRODUCT FAMILIES</span></div>'
    '<div class="family-directory-heading"><h2 class="page-heading reveal-page" id="families-heading">'
    'Every part of the<br><em>production process.</em></h2>'
    '<p>Explore the full Sai Paradise range. Select a family to start an enquiry about the machines and models available for your line.</p></div>'
    f'<div class="family-groups">{"".join(family_group_html)}</div></section>'
)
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
    content = content.replace('<!-- PRODUCT_FAMILY_CATALOGUE -->', product_directory)
    content = content.replace('<!-- PRODUCT_FAMILY_LINKS -->', ''.join(sitemap_family_html))
    page = Path('source/inner-page-shell.html').read_text()
    for marker, value in {'PAGE_SLUG': slug, 'PAGE_TITLE': title, 'PAGE_DESCRIPTION': description,
                          'SITE_NAV': nav, 'PAGE_BODY': content, 'SITE_FOOTER': footer}.items():
        page = page.replace(f'<!-- {marker} -->', value)
    output = Path('dist') / slug / 'index.html'
    output.parent.mkdir(exist_ok=True)
    output.write_text(page)
print(f'Sai Paradise homepage, client gallery and five main pages built ({len(logos)} gallery marks).')
