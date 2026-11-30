# coding: utf-8
"""Build the Sai Paradise static homepage from its section templates."""
from pathlib import Path
from html import escape
from urllib.parse import quote
import json
import re
import shutil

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

def model_slug(name):
    return re.sub(r'[^a-z0-9]+', '-', name.lower().replace('+', ' plus ')).strip('-')

def render_inner_page(slug, title, description, content):
    page = Path('source/inner-page-shell.html').read_text()
    for marker, value in {'PAGE_SLUG': slug, 'PAGE_TITLE': title, 'PAGE_DESCRIPTION': description,
                          'SITE_NAV': nav, 'PAGE_BODY': content, 'SITE_FOOTER': footer}.items():
        page = page.replace(f'<!-- {marker} -->', value)
    return page

def render_expanded_detail(name, family, family_slug, details, source_url, related_html, next_name, next_path):
    gallery = details['gallery']
    highlights = ''.join(
        f'<div><strong>{escape(value)}</strong><span>{escape(label)}</span></div>'
        for value, label in details['highlights']
    )
    features = ''.join(
        f'<li><span>{index:02d}</span><p>{escape(feature)}</p></li>'
        for index, feature in enumerate(details['features'], 1)
    )
    materials = ''.join(f'<li>{escape(material)}</li>' for material in details['materials'])
    specs = ''.join(
        f'<tr><th scope="row">{escape(label)}</th><td>{escape(value)}</td></tr>'
        for label, value in details['specs']
    )
    return (
        '<div class="detail-page expanded-detail">'
        f'<nav class="detail-breadcrumb" aria-label="Breadcrumb"><a href="/products/">Products</a><span>/</span>'
        f'<a href="/products/#family-{escape(family_slug, quote=True)}">{escape(family)}</a><span>/</span>'
        f'<span aria-current="page">{escape(name)}</span></nav>'
        '<section class="expanded-hero" aria-labelledby="expanded-title">'
        '<div class="expanded-hero-copy"><span class="page-kicker">CUT SERIES / SL-100</span>'
        '<h1 id="expanded-title">Sleeve Cutting<br>Machine <em>SL-100</em></h1>'
        f'<p>{escape(details["feature"])}</p>'
        '<div class="expanded-hero-actions">'
        f'<a class="detail-primary-button" href="/contact/?product={quote(name)}">Discuss this machine <span aria-hidden="true">↗</span></a>'
        '<a class="detail-secondary-link" href="#technical-details">See technical details <span aria-hidden="true">↓</span></a>'
        '</div><div class="expanded-hero-foot">AUTOMATIC MEASURING &amp; CUTTING <span>01 / 46</span></div></div>'
        f'<figure class="expanded-hero-image"><img src="/sai-assets/products/{escape(gallery[0], quote=True)}" alt="SL-100 sleeve cutting machine" loading="eager">'
        '<figcaption>SL-100 / SAI PARADISE MACHINE TOOLS</figcaption></figure></section>'
        f'<section class="expanded-metrics" aria-label="SL-100 at a glance">{highlights}</section>'
        '<p class="expanded-metrics-note">*Approximate output at 100 mm cut length with single-line feed. Actual output depends on the material.</p>'
        '<section class="expanded-overview" aria-labelledby="expanded-overview-title">'
        '<div class="expanded-section-intro"><span class="page-kicker">01 / OVERVIEW</span><h2 id="expanded-overview-title">Built for repeatable cuts.</h2></div>'
        f'<div class="expanded-overview-copy"><p>{escape(details["overview"])}</p>'
        '<div class="expanded-image-pair">'
        f'<figure><img src="/sai-assets/products/{escape(gallery[1], quote=True)}" alt="SL-100 adjustable material guides and roller feed" loading="lazy"><figcaption>ADJUSTABLE GUIDE &amp; FEED</figcaption></figure>'
        f'<figure><img src="/sai-assets/products/{escape(gallery[2], quote=True)}" alt="Close-up of the SL-100 cutting feed mechanism" loading="lazy"><figcaption>ROLLER FEED DETAIL</figcaption></figure>'
        '</div></div></section>'
        '<section class="expanded-features" aria-labelledby="expanded-features-title">'
        '<div class="expanded-section-intro"><span class="page-kicker">02 / FEATURES</span><h2 id="expanded-features-title">Designed around the line.</h2>'
        '<p>Easy setup, steady feeding and accurate cutting are the focus of this machine.</p></div>'
        f'<ol>{features}</ol></section>'
        '<section class="expanded-applications" aria-labelledby="expanded-applications-title">'
        '<div class="expanded-section-intro"><span class="page-kicker">03 / APPLICATIONS</span><h2 id="expanded-applications-title">One cutter. Many materials.</h2>'
        f'<p>{escape(details["applications"])}</p></div>'
        f'<ul aria-label="Supported material examples">{materials}</ul></section>'
        '<section class="expanded-technical" id="technical-details" aria-labelledby="expanded-technical-title">'
        '<div class="expanded-section-intro"><span class="page-kicker">04 / TECHNICAL DETAILS</span><h2 id="expanded-technical-title">The numbers behind the cut.</h2>'
        '<p>Specifications below follow the manufacturer listing. Confirm material-specific performance and options with Sai Paradise.</p></div>'
        f'<div class="expanded-spec-table"><table><tbody>{specs}</tbody></table></div>'
        f'<a class="expanded-source-link" href="{escape(source_url, quote=True)}" target="_blank" rel="noopener noreferrer">View the original Sai Paradise listing <span aria-hidden="true">↗</span></a>'
        '</section>'
        '<section class="expanded-cta"><span class="page-kicker">READY TO SPECIFY YOUR MACHINE?</span>'
        '<h2>Start with your material.<br>We’ll talk through the cut.</h2>'
        f'<a class="detail-primary-button" href="/contact/?product={quote(name)}">Enquire about SL-100 <span aria-hidden="true">↗</span></a></section>'
        f'<section class="detail-related" aria-labelledby="detail-related-title"><div><span class="page-kicker">MORE IN THIS FAMILY</span><h2 id="detail-related-title">{escape(family)}</h2></div>'
        f'<div class="detail-related-links">{related_html}</div></section>'
        '<section class="detail-next"><span class="page-kicker">NEXT MACHINE</span>'
        f'<a href="{next_path}">{escape(next_name)} <span aria-hidden="true">↗</span></a></section>'
        '</div>'
    )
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
model_pages = []
for index, section in enumerate(product_sections, 1):
    cards = []
    for name, image in section['models']:
        model_count += 1
        details = product_details.get(f'{image}#{name}', product_details.get(image))
        if not details:
            raise ValueError(f'Missing product details for {name}')
        model_path = f'/product-details/{model_slug(name)}/'
        model_pages.append((name, image, section['title'], section['slug'], details, model_path))
        cards.append(
            f'<article class="catalogue-model">'
            f'<span class="catalogue-model-index">MODEL {model_count:02d}</span>'
            f'<h3>{escape(name)}</h3>'
            f'<a class="catalogue-model-link" href="{model_path}" '
            f'aria-label="View details for {escape(name, quote=True)}">View details <span aria-hidden="true">↗</span></a>'
            f'</article>'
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
    page = render_inner_page(slug, title, description, content)
    output = Path('dist') / slug / 'index.html'
    output.parent.mkdir(exist_ok=True)
    output.write_text(page)

detail_root = Path('dist/product-details')
if detail_root.exists():
    shutil.rmtree(detail_root)
detail_root.mkdir(exist_ok=True)
if len({entry[5] for entry in model_pages}) != len(model_pages):
    raise ValueError('Product detail page paths must be unique')
detail_index = (
    '<section class="detail-directory-hero"><span class="page-kicker">PRODUCT DETAILS / SAI PARADISE</span>'
    '<h1>Explore every machine.</h1><p>Select a model for its image, overview and available technical information.</p>'
    '<a href="/products/">← Back to product families</a></section>'
    '<div class="detail-directory-grid">'
    + ''.join(f'<a href="{path}"><span>{escape(family)}</span><strong>{escape(name)}</strong><i aria-hidden="true">↗</i></a>'
              for name, image, family, family_slug, details, path in model_pages)
    + '</div>'
)
(detail_root / 'index.html').write_text(render_inner_page(
    'product-details', 'Product details', 'Browse Sai Paradise machines and their available details.', detail_index))

for position, (name, image, family, family_slug, details, path) in enumerate(model_pages):
    source_url = f'https://www.saiparadise.com/{quote(details["url"])}'
    specifications = ''.join(
        f'<div><dt>{escape(label)}</dt><dd>{escape(value)}</dd></div>'
        for label, value in details['specs']
    )
    specification_html = (
        f'<dl class="detail-spec-list">{specifications}</dl>' if specifications else
        '<p class="detail-spec-empty">Technical specifications for this model are available from Sai Paradise. '
        'Share your application to confirm the right configuration.</p>'
    )
    related = [entry for entry in model_pages if entry[3] == family_slug and entry[0] != name]
    related_html = ''.join(
        f'<a href="{item[5]}"><span>{escape(item[0])}</span><i aria-hidden="true">↗</i></a>'
        for item in related[:3]
    )
    next_name, _, _, _, _, next_path = model_pages[(position + 1) % len(model_pages)]
    if details.get('overview'):
        detail_body = render_expanded_detail(
            name, family, family_slug, details, source_url, related_html, next_name, next_path
        )
        output = Path('dist') / path.lstrip('/') / 'index.html'
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(render_inner_page(
            'product-detail', name, f'{name}: features, applications and technical specifications.', detail_body
        ))
        continue
    detail_body = (
        '<div class="detail-page">'
        f'<nav class="detail-breadcrumb" aria-label="Breadcrumb"><a href="/products/">Products</a><span>/</span>'
        f'<a href="/products/#family-{escape(family_slug, quote=True)}">{escape(family)}</a><span>/</span>'
        f'<span aria-current="page">{escape(name)}</span></nav>'
        f'<section class="detail-hero"><div class="detail-hero-copy"><span class="page-kicker">{escape(family.upper())} / MODEL {position + 1:02d}</span>'
        f'<h1>{escape(name)}</h1><p>{escape(details["feature"])}</p>'
        f'<div class="detail-hero-actions"><a class="detail-primary-button" href="/contact/?product={quote(name)}">Enquire about this machine <span aria-hidden="true">↗</span></a>'
        f'<a class="detail-secondary-link" href="/products/#family-{escape(family_slug, quote=True)}">Back to {escape(family)} <span aria-hidden="true">↗</span></a></div></div>'
        f'<figure class="detail-hero-media"><img src="/sai-assets/products/{escape(image, quote=True)}" alt="{escape(name, quote=True)}" loading="eager"><figcaption>SAI PARADISE / {escape(family.upper())}</figcaption></figure>'
        '</section>'
        '<section class="detail-info" aria-labelledby="detail-info-title">'
        '<div class="detail-info-heading"><span class="page-kicker">MACHINE PROFILE</span><h2 id="detail-info-title">The details.</h2>'
        '<p>Review the available machine information, then contact Sai Paradise for a configuration matched to your line.</p></div>'
        '<div class="detail-info-main"><div class="detail-data-block"><span class="detail-block-label">01 / OVERVIEW</span>'
        f'<p>{escape(details["feature"])}</p></div>'
        '<div class="detail-data-block"><span class="detail-block-label">02 / TECHNICAL INFORMATION</span>'
        f'{specification_html}</div>'
        '<div class="detail-source"><span class="detail-block-label">MANUFACTURER REFERENCE</span>'
        '<p>For the complete current specification and any configuration options, consult the original Sai Paradise listing.</p>'
        f'<a href="{escape(source_url, quote=True)}" target="_blank" rel="noopener noreferrer">View original product listing <span aria-hidden="true">↗</span></a></div></div>'
        '</section>'
        f'<section class="detail-related" aria-labelledby="detail-related-title"><div><span class="page-kicker">MORE IN THIS FAMILY</span><h2 id="detail-related-title">{escape(family)}</h2></div>'
        f'<div class="detail-related-links">{related_html}</div></section>'
        '<section class="detail-next"><span class="page-kicker">NEXT MACHINE</span>'
        f'<a href="{next_path}">{escape(next_name)} <span aria-hidden="true">↗</span></a></section>'
        '</div>'
    )
    output = Path('dist') / path.lstrip('/') / 'index.html'
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(render_inner_page('product-detail', name, f'{name}: Sai Paradise machine overview and technical information.', detail_body))

print(f'Sai Paradise homepage, client gallery, five main pages and {len(model_pages)} product detail pages built.')
