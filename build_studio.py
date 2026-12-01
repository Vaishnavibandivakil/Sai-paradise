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

def render_expanded_detail(name, family, family_slug, details, related_html, next_name, next_path):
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
        f'<a class="detail-primary-button" href="/contact/?product={quote(name)}">Discuss this machine</a>'
        '<a class="detail-secondary-link" href="#technical-details">See technical details</a>'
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
        '<div class="expanded-section-intro"><span class="page-kicker">02 / FEATURES</span><h2 id="expanded-features-title">SL-100 features.</h2></div>'
        f'<ol>{features}</ol></section>'
        '<section class="expanded-applications" aria-labelledby="expanded-applications-title">'
        '<div class="expanded-section-intro"><span class="page-kicker">03 / APPLICATIONS</span><h2 id="expanded-applications-title">Materials and applications.</h2>'
        f'<p>{escape(details["applications"])}</p></div>'
        f'<ul aria-label="Supported material examples">{materials}</ul></section>'
        '<section class="expanded-technical" id="technical-details" aria-labelledby="expanded-technical-title">'
        '<div class="expanded-section-intro"><span class="page-kicker">04 / TECHNICAL DETAILS</span><h2 id="expanded-technical-title">Technical specifications.</h2>'
        '<p>Specifications below follow the manufacturer listing. Confirm material-specific performance and options with Sai Paradise.</p></div>'
        f'<div class="expanded-spec-table"><table><tbody>{specs}</tbody></table></div>'
        '<a class="expanded-source-link" href="/brochures/sai-paradise-sl-100.pdf" '
        'download="Sai-Paradise-SL-100-Brochure.pdf" type="application/pdf" '
        'aria-label="Download SL-100 brochure (PDF)">Download brochure</a>'
        '</section>'
        '<section class="expanded-cta"><span class="page-kicker">SL-100 / ENQUIRIES</span>'
        '<h2>Discuss your material<br>and cut length.</h2>'
        f'<a class="detail-primary-button" href="/contact/?product={quote(name)}">Enquire about SL-100</a></section>'
        f'<section class="detail-related" aria-labelledby="detail-related-title"><div><span class="page-kicker">MORE IN THIS FAMILY</span><h2 id="detail-related-title">{escape(family)}</h2></div>'
        f'<div class="detail-related-links">{related_html}</div></section>'
        '<section class="detail-next"><span class="page-kicker">NEXT MACHINE</span>'
        f'<a href="{next_path}">{escape(next_name)}</a></section>'
        '</div>'
    )
def render_product_profile(name, family, family_slug, details, position, total, related_html, next_name, next_path):
    gallery = details['gallery']
    highlights = ''.join(
        f'<div><strong>{escape(value)}</strong><span>{escape(label)}</span></div>'
        for value, label in details.get('highlights', [])
    )
    metrics = (
        f'<section class="expanded-metrics" style="--metric-count:{len(details["highlights"])}" '
        f'aria-label="{escape(name, quote=True)} at a glance">{highlights}</section>'
        if highlights else ''
    )
    features = ''.join(
        f'<li><span>{index:02d}</span><p>{escape(feature)}</p></li>'
        for index, feature in enumerate(details['features'], 1)
    )
    application_tags = ''.join(
        f'<li>{escape(tag)}</li>' for tag in details.get('application_tags', [])
    )
    gallery_cards = ''.join(
        f'<figure><img src="/sai-assets/products/{escape(photo, quote=True)}" '
        f'alt="{escape(name, quote=True)} — view {index}" loading="lazy">'
        f'<figcaption>{escape(name.upper())} / VIEW {index:02d}</figcaption></figure>'
        for index, photo in enumerate(gallery[1:], 2)
    )
    gallery_html = f'<div class="expanded-image-pair">{gallery_cards}</div>' if gallery_cards else ''
    specs = ''.join(
        f'<tr><th scope="row">{escape(label)}</th><td>{escape(value)}</td></tr>'
        for label, value in details['specs']
    )
    specification_html = (
        f'<div class="expanded-spec-table"><table><tbody>{specs}</tbody></table></div>'
        if specs else
        '<div class="expanded-spec-table"><p class="expanded-spec-unavailable">'
        'Model-specific technical specifications have not been published. '
        'Contact Sai Paradise to confirm the configuration for your application.</p></div>'
    )
    brochure_html = (
        f'<a class="expanded-source-link" href="{escape(details["brochure"], quote=True)}" '
        f'download="{escape(model_slug(name), quote=True)}-brochure.pdf" type="application/pdf">'
        'Download brochure</a>' if details.get('brochure') else ''
    )
    specs_note = details.get('specs_note') or (
        'Confirm material-specific performance and available options with Sai Paradise.'
        if specs else 'Ask Sai Paradise for the current model specification.'
    )
    feature_heading = 'Designed for the task.'
    return (
        '<div class="detail-page expanded-detail product-profile">'
        f'<nav class="detail-breadcrumb" aria-label="Breadcrumb"><a href="/products/">Products</a><span>/</span>'
        f'<a href="/products/#family-{escape(family_slug, quote=True)}">{escape(family)}</a><span>/</span>'
        f'<span aria-current="page">{escape(name)}</span></nav>'
        '<section class="expanded-hero" aria-labelledby="expanded-title">'
        f'<div class="expanded-hero-copy"><span class="page-kicker">{escape(family.upper())} / MACHINE {position:02d}</span>'
        f'<h1 id="expanded-title">{escape(name)}</h1>'
        f'<p>{escape(details["feature"])}</p>'
        '<div class="expanded-hero-actions">'
        f'<a class="detail-primary-button" href="/contact/?product={quote(name)}">Discuss this machine</a>'
        '<a class="detail-secondary-link" href="#technical-details">See technical details</a>'
        f'</div><div class="expanded-hero-foot">SAI PARADISE MACHINE TOOLS <span>{position:02d} / {total:02d}</span></div></div>'
        f'<figure class="expanded-hero-image"><img src="/sai-assets/products/{escape(gallery[0], quote=True)}" '
        f'alt="{escape(name, quote=True)}" loading="eager">'
        f'<figcaption>{escape(name.upper())} / SAI PARADISE</figcaption></figure></section>'
        f'{metrics}'
        '<section class="expanded-overview" aria-labelledby="expanded-overview-title">'
        '<div class="expanded-section-intro"><span class="page-kicker">01 / OVERVIEW</span>'
        '<h2 id="expanded-overview-title">The machine.</h2></div>'
        f'<div class="expanded-overview-copy"><p>{escape(details["overview"])}</p>{gallery_html}</div></section>'
        '<section class="expanded-features" aria-labelledby="expanded-features-title">'
        '<div class="expanded-section-intro"><span class="page-kicker">02 / FEATURES</span>'
        f'<h2 id="expanded-features-title">{feature_heading}</h2></div>'
        f'<ol>{features}</ol></section>'
        '<section class="expanded-applications" aria-labelledby="expanded-applications-title">'
        '<div class="expanded-section-intro"><span class="page-kicker">03 / APPLICATIONS</span>'
        '<h2 id="expanded-applications-title">Where it fits.</h2>'
        f'<p>{escape(details["applications"])}</p></div>'
        f'<ul aria-label="Applications">{application_tags}</ul></section>'
        '<section class="expanded-technical" id="technical-details" aria-labelledby="expanded-technical-title">'
        '<div class="expanded-section-intro"><span class="page-kicker">04 / TECHNICAL DETAILS</span>'
        '<h2 id="expanded-technical-title">Technical specifications.</h2>'
        f'<p>{escape(specs_note)}</p></div>'
        f'{specification_html}{brochure_html}</section>'
        f'<section class="expanded-cta"><span class="page-kicker">{escape(name.upper())} / ENQUIRIES</span>'
        '<h2>Find the right setup<br>for your line.</h2>'
        f'<a class="detail-primary-button" href="/contact/?product={quote(name)}">Enquire about this machine</a></section>'
        f'<section class="detail-related" aria-labelledby="detail-related-title"><div><span class="page-kicker">MORE IN THIS FAMILY</span><h2 id="detail-related-title">{escape(family)}</h2></div>'
        f'<div class="detail-related-links">{related_html}</div></section>'
        '<section class="detail-next"><span class="page-kicker">NEXT MACHINE</span>'
        f'<a href="{next_path}">{escape(next_name)}</a></section>'
        '</div>'
    )

product_count = sum(len(group['families']) for group in product_groups)
models_by_slug = {section['slug']: section for section in product_sections}
family_group_html = []
family_number = 0
for group_index, group in enumerate(product_groups, 1):
    family_nav_html = []
    for slug, name in group['families']:
        family_number += 1
        label = escape(name)
        target = f'family-{escape(slug, quote=True)}'
        model_count = len(models_by_slug[slug]['models']) if slug in models_by_slug else 0
        family_href = f'#{target}' if model_count else f'/contact/?product={quote(name)}'
        count_markup = f'{model_count} models' if model_count else 'Ask about this range'
        family_nav_html.append(
            f'<a href="{family_href}" class="catalogue-family-link"><span>{family_number:02d}</span>'
            f'<strong>{label}</strong><small>{count_markup}</small></a>'
        )
    family_group_html.append(
        f'<div class="catalogue-family-group"><div class="catalogue-family-group-heading">'
        f'<span>{group_index:02d} / {len(group["families"]):02d} FAMILIES</span>'
        f'<h3>{escape(group["title"])}</h3></div>'
        f'<div class="catalogue-family-list">{"".join(family_nav_html)}</div></div>'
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
        card_image = details.get('gallery', [image])[0]
        if not (Path('dist/sai-assets/products') / card_image).is_file():
            raise ValueError(f'Missing product photo for {name}: {card_image}')
        model_path = f'/product-details/{model_slug(name)}/'
        model_pages.append((name, image, section['title'], section['slug'], details, model_path))
        cards.append(
            f'<a class="catalogue-model" href="{model_path}" '
            f'aria-label="View details for {escape(name, quote=True)}">'
            f'<span class="catalogue-model-visual"><img src="/sai-assets/products/{escape(card_image, quote=True)}" '
            f'alt="{escape(name, quote=True)}" loading="lazy" decoding="async"></span>'
            f'<div class="catalogue-model-info"><span class="catalogue-model-index">MODEL {model_count:02d}</span>'
            f'<h3>{escape(name)}</h3>'
            f'<span class="catalogue-model-action">View machine</span></div></a>'
        )
    catalogue_sections.append(
        f'<section class="catalogue-section" id="family-{escape(section["slug"], quote=True)}" '
        f'aria-labelledby="heading-{escape(section["slug"], quote=True)}">'
        f'<div class="catalogue-section-heading"><span>{index:02d} / {len(cards):02d} MACHINES</span>'
        f'<h2 id="heading-{escape(section["slug"], quote=True)}">{escape(section["title"])}</h2></div>'
        f'<div class="catalogue-grid">{"".join(cards)}</div></section>'
    )
family_navigator = (
    '<section class="catalogue-navigator" id="all-families" aria-labelledby="catalogue-nav-heading">'
    f'<div class="catalogue-nav-intro"><span>{product_count} PRODUCT FAMILIES / {model_count} MACHINES</span>'
    f'<h2 id="catalogue-nav-heading">Browse by process.</h2>'
    f'<p>Select a family to view its models or enquire about the range.</p></div>'
    f'<div class="catalogue-family-grid">{"".join(family_group_html)}</div></section>'
)
product_catalogue = (
    family_navigator + '<div class="catalogue-main"><div class="catalogue-lead-label"><span>MACHINE LISTINGS</span>'
    f'<span>{model_count} MACHINES LISTED</span></div>'
    + ''.join(catalogue_sections) + '</div>'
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
    ('contact', 'Contact', 'Get in touch with Sai Paradise Machine Tools in Hyderabad.'),
]:
    content = Path(f'source/pages/{slug}.html').read_text()
    content = content.replace('<!-- PRODUCT_CATALOGUE -->', product_catalogue)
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
    '<a href="/products/">Back to product families</a></section>'
    '<div class="detail-directory-grid">'
    + ''.join(f'<a href="{path}"><span>{escape(family)}</span><strong>{escape(name)}</strong></a>'
              for name, image, family, family_slug, details, path in model_pages)
    + '</div>'
)
(detail_root / 'index.html').write_text(render_inner_page(
    'product-details', 'Product details', 'Browse Sai Paradise machines and their available details.', detail_index))

for position, (name, image, family, family_slug, details, path) in enumerate(model_pages):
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
        f'<a href="{item[5]}"><span>{escape(item[0])}</span></a>'
        for item in related[:3]
    )
    next_name, _, _, _, _, next_path = model_pages[(position + 1) % len(model_pages)]
    if details.get('overview'):
        detail_body = (
            render_expanded_detail(name, family, family_slug, details, related_html, next_name, next_path)
            if position == 0 else
            render_product_profile(name, family, family_slug, details, position + 1, len(model_pages),
                                   related_html, next_name, next_path)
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
        f'<div class="detail-hero-actions"><a class="detail-primary-button" href="/contact/?product={quote(name)}">Enquire about this machine</a></div></div>'
        f'<figure class="detail-hero-media"><img src="/sai-assets/products/{escape(image, quote=True)}" alt="{escape(name, quote=True)}" loading="eager"><figcaption>SAI PARADISE / {escape(family.upper())}</figcaption></figure>'
        '</section>'
        '<section class="detail-info" aria-labelledby="detail-info-title">'
        '<div class="detail-info-heading"><span class="page-kicker">MACHINE PROFILE</span><h2 id="detail-info-title">The details.</h2>'
        '<p>Review the available machine information, then contact Sai Paradise for a configuration matched to your line.</p></div>'
        '<div class="detail-info-main"><div class="detail-data-block"><span class="detail-block-label">01 / OVERVIEW</span>'
        f'<p>{escape(details["feature"])}</p></div>'
        '<div class="detail-data-block"><span class="detail-block-label">02 / TECHNICAL INFORMATION</span>'
        f'{specification_html}</div></div>'
        '</section>'
        f'<section class="detail-related" aria-labelledby="detail-related-title"><div><span class="page-kicker">MORE IN THIS FAMILY</span><h2 id="detail-related-title">{escape(family)}</h2></div>'
        f'<div class="detail-related-links">{related_html}</div></section>'
        '<section class="detail-next"><span class="page-kicker">NEXT MACHINE</span>'
        f'<a href="{next_path}">{escape(next_name)}</a></section>'
        '</div>'
    )
    output = Path('dist') / path.lstrip('/') / 'index.html'
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(render_inner_page('product-detail', name, f'{name}: Sai Paradise machine overview and technical information.', detail_body))

print(f'Sai Paradise homepage, client gallery, four main pages and {len(model_pages)} product detail pages built.')
