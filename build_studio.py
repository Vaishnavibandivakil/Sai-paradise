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
product_sections = json.loads(Path('source/product-models.json').read_text())
product_details = json.loads(Path('source/product-details.json').read_text())
product_count = sum(len(group['families']) for group in product_groups)
models_by_slug = {section['slug']: section for section in product_sections}
sitemap_family_html = []
family_nav_html = []
additional_family_html = []
family_number = 0
for group in product_groups:
    sitemap_rows = []
    for slug, name in group['families']:
        family_number += 1
        label = escape(name)
        target = f'family-{escape(slug, quote=True)}'
        model_count = len(models_by_slug[slug]['models']) if slug in models_by_slug else 0
        family_nav_html.append(
            f'<a href="#{target}" class="catalogue-family-link"><span>{family_number:02d}</span>'
            f'<strong>{label}</strong><i aria-hidden="true">{model_count or "↗"}</i></a>'
        )
        if not model_count:
            additional_family_html.append(
                f'<a class="catalogue-more-family" id="{target}" href="/contact/?product={quote(name)}">'
                f'<span>{family_number:02d} / PRODUCT FAMILY</span><strong>{label}</strong><i aria-hidden="true">↗</i></a>'
            )
        sitemap_rows.append(
            f'<a href="/products/#{target}">{label} <span aria-hidden="true">↗</span></a>'
        )
    sitemap_family_html.append(
        f'<div class="sitemap-family-group"><h3>{escape(group["title"])}</h3>{"".join(sitemap_rows)}</div>'
    )
catalogue_sections = []
model_count = 0
for index, section in enumerate(product_sections, 1):
    cards = []
    for name, image in section['models']:
        model_count += 1
        details = product_details.get(f'{image}#{name}', product_details.get(image))
        if not details:
            raise ValueError(f'Missing product details for {name}')
        specifications = ''.join(
            f'<div><dt>{escape(label)}</dt><dd>{escape(value)}</dd></div>'
            for label, value in details['specs'][:2]
        )
        specification_html = f'<dl class="catalogue-model-specs">{specifications}</dl>' if specifications else ''
        detail_url = f'https://www.saiparadise.com/{quote(details["url"])}'
        cards.append(
            f'<article class="catalogue-model">'
            f'<a class="catalogue-model-image" href="{escape(detail_url, quote=True)}" '
            f'target="_blank" rel="noopener noreferrer" aria-label="Full details for {escape(name, quote=True)}">'
            f'<img src="/sai-assets/products/{escape(image, quote=True)}" '
            f'alt="{escape(name, quote=True)}" loading="{"eager" if index == 1 else "lazy"}"></a>'
            f'<div class="catalogue-model-content"><h3>{escape(name)}</h3>'
            f'<p class="catalogue-model-feature">{escape(details["feature"])}</p>'
            f'{specification_html}</div>'
            f'<div class="catalogue-model-actions"><a href="{escape(detail_url, quote=True)}" '
            f'target="_blank" rel="noopener noreferrer">Full details <span aria-hidden="true">↗</span></a>'
            f'<a href="/contact/?product={quote(name)}">Enquire <span aria-hidden="true">↗</span></a></div></article>'
        )
    catalogue_sections.append(
        f'<section class="catalogue-section" id="family-{escape(section["slug"], quote=True)}" '
        f'aria-labelledby="heading-{escape(section["slug"], quote=True)}">'
        f'<div class="catalogue-section-heading"><span>{index:02d} / {len(cards):02d} MACHINES</span>'
        f'<h2 id="heading-{escape(section["slug"], quote=True)}">{escape(section["title"])}</h2>'
        f'<a href="/contact/?product={quote(section["title"])}">Ask about this family <i aria-hidden="true">↗</i></a></div>'
        f'<div class="catalogue-grid">{"".join(cards)}</div></section>'
    )
family_navigator = (
    '<section class="catalogue-navigator" id="all-families" aria-labelledby="catalogue-nav-heading">'
    f'<div class="catalogue-nav-intro"><span>EXPLORE THE RANGE</span><h2 id="catalogue-nav-heading">{product_count} product families.</h2>'
    '<p>Choose a family to see the machines or enquire about a specialist range.</p></div>'
    f'<div class="catalogue-family-grid">{"".join(family_nav_html)}</div></section>'
)
more_families = (
    '<section class="catalogue-more" aria-labelledby="more-families-heading">'
    '<div class="catalogue-more-intro"><span>THE EXTENDED RANGE</span><h2 id="more-families-heading">More ways to make the connection.</h2>'
    '<p>Tell us what your line needs, and we’ll help identify the right model in these specialist families.</p></div>'
    f'<div class="catalogue-more-grid">{"".join(additional_family_html)}</div></section>'
)
product_catalogue = (
    '<div class="catalogue-main"><div class="catalogue-lead-label"><span>FEATURED MACHINES</span>'
    f'<span>{model_count} MACHINES SHOWN / {product_count} PRODUCT FAMILIES</span></div>'
    + catalogue_sections[0] + family_navigator + ''.join(catalogue_sections[1:]) + more_families + '</div>'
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
    content = content.replace('<!-- PRODUCT_CATALOGUE -->', product_catalogue)
    content = content.replace('<!-- PRODUCT_FAMILY_LINKS -->', ''.join(sitemap_family_html))
    page = Path('source/inner-page-shell.html').read_text()
    for marker, value in {'PAGE_SLUG': slug, 'PAGE_TITLE': title, 'PAGE_DESCRIPTION': description,
                          'SITE_NAV': nav, 'PAGE_BODY': content, 'SITE_FOOTER': footer}.items():
        page = page.replace(f'<!-- {marker} -->', value)
    output = Path('dist') / slug / 'index.html'
    output.parent.mkdir(exist_ok=True)
    output.write_text(page)
print(f'Sai Paradise homepage, client gallery and five main pages built ({len(logos)} gallery marks).')
