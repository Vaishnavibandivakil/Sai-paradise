"""Retarget the original animated promo page to Sai Paradise content."""
from pathlib import Path
import re

path = Path('dist/promo/index.html')
html = Path('source/farm-promo.html').read_text()

replacements = [
    ('CropTab™ – High-Efficiency NPK Fertilizer | Farm Minerals', 'Sai Paradise Machine Tools | Wire Harness Machinery'),
    ('Explore the science behind CropTab™: carbon-encapsulated NPK for direct nutrient uptake, improved soil reserves, and measurable yield gains backed by real data.', 'Explore wire harness processing machines from Sai Paradise Machine Tools, Hyderabad.'),
    ('Request Products for Your Farm', 'Request a Machine Quote'),
    ('Products are available upon request. Tell us about your farm and we’ll reply with availability and next steps.', 'Tell us about your wire processing requirements and our team will help you find the right machine.'),
    ('Fertilizer, Reinvented.', 'Wire Processing, Refined.'),
    ('100 kg of fertilizer — reimagined as a 13 g tablet.', 'Practical machines for every step of production.'),
    ('For Your Crops. For the Planet.', 'For Your Process. For Your Output.'),
    ('Carbon-capsule technology that delivers nutrients with less waste and lower emissions.', 'Cutting, stripping, twisting, crimping and testing equipment built for dependable production.'),
    ('Most fertilizers never make it to your plants', 'Manual steps can slow down your production'),
    ('Most fertilizers', 'Manual steps'),
    ('never make it to your plants', 'can slow down your production'),
    ('Most of what you apply never reaches your crops. It evaporates, washes away, or gets locked in the soil — leaving you with lower yields, more spraying, and higher costs.', 'Every wire needs the right preparation. Inconsistent cutting, stripping or crimping can slow a line and make quality harder to control.'),
    ('Up to 70% of nitrogen is lost', 'Every connection counts'),
    ('before crops can use it', 'from first cut to final test'),
    ('How much could you grow — if nothing was wasted?', 'What could you build with a better process?'),
    ('We found a better way', 'We build a better way'),
    ('We found a better way', 'We build a better way'),
    ('Meet CropTab™. Powered by precision-engineered carbon capsules, it marks the first major innovation in fertilizers in over 35 years.', 'Meet Sai Paradise. Since 1991, our machines have helped manufacturers prepare wires and harnesses with accuracy and confidence.'),
    ('Smaller than a plant cell', 'Built for precision'),
    ('Engineered to pass through the surface and deliver nutrients from within.', 'Machine options designed for repeatable wire preparation.'),
    ('Effortlessly integrative', 'Ready for your workflow'),
    ('No new tools. No learning curve. Just a smarter way to get the same job done — with less waste and lower emissions.', 'Choose machinery that fits your application, production pace and working space.'),
    ('Low-emission manufacturing', 'Purpose-built machinery'),
    ('We bypass the Haber-Bosch process — and cut the CO₂ and NOₓ that come with it.', 'From wire cutting to harness testing, we focus on practical engineering.'),
    ('No new equipment needed. Just drop it into water — it dissolves evenly on its own.', 'The right machine makes each production step more consistent.'),
    ('Just drop it', 'Built to work'),
    ('Reinventing delivery', 'Refining production'),
    ('1.000 tablets (2.500 acres) - just 29 lb / 13 kg. Fits in a courier box. Ships with FedEx, DHL, even Amazon. Thousands of acres, delivered overnight.', 'From a single workbench to a busy production line, Sai Paradise offers machines for the task at hand.'),
    ('Lower emissions', 'Higher consistency'),
    ('0 run-off', 'Precise process'),
    ('events recorded in 12 months of monitoring. Far less waste.', 'Processes designed for repeatable quality from one harness to the next.'),
    ('We skip energy-intensive processes entirely, cutting CO, at the source. Cleaner to make, better for the planet', 'Cut, strip, twist, crimp and test with equipment selected for your application.'),
    ('Field-Tested &amp; <br/>Farmer-Approved', 'Built for <br/>Production'),
    ('continents tested', 'industrial sectors'),
    ('lower transport cost', 'years of experience'),
    ('CO₂ saved per acre – at no extra cost', 'product families and machine options'),
    ('return* on every dollar invested', 'Hyderabad manufacturing base'),
    ('*Equal to or better than the ROI published for leading NPK programs; based on side-by-side trial economics and lower freight + low-emission practices.', 'Machines and equipment for wire harness processing across a wide range of applications.'),
    ('Cleaner for the Planet — Without the Carbon Cost', 'Built Around the Work — From Start to Finish'),
    ('Most ag companies pay to offset their emissions.', 'Manufacturing demands repeatable quality at every step.'),
    ('With Farm Minerals, you don’t have to. Our fertilizers are made clean from the start. Using less of them can lower your farm’s emissions and may help you qualify for carbon programs.', 'Sai Paradise brings wire harness equipment under one roof, with machine options and customization for different production needs.'),
    ('For Better Plants. For Healthier Animals.', 'For Better Wires. For Better Harnesses.'),
    ('Less in, same out — precision uptake and mobilized soil-air reserves cut the nutrient demand per acre without cutting yield', 'The right equipment helps your team prepare, assemble and test every connection with confidence.'),
    ('1000x lighter logistics', 'Cutting & stripping'),
    ('One 13 kg box replaces 25 tons of fertilizer — courier-shippable, pallet-free.', 'Sleeve cutting and coaxial stripping machines for accurate wire preparation.'),
    ('½ ton of CO₂e saved per acre', 'Twisting & crimping'),
    ('Life-cycle analysis shows ~500–600 lb CO₂e savings per acre.', 'Machines and applicators for dependable connection work.'),
    ('99% uptake path', 'Taping & testing'),
    ('Every gram applied is absorbed — no leaching, no volatilization.', 'Harness taping and test equipment to complete the process.'),
    ('Field Trials in Progress', 'Industries We Serve'),
    ('Next update', 'Our focus'),
    ('october 2025 — full-season biomass and ROI data.', 'Machine options for six industries and many wire processing applications.'),
    ('AUGUST 2026 — full-season biomass and ROI data.', 'Machine options for six industries and many wire processing applications.'),
    ('Why we share this', 'Why it matters'),
    ('Why we share this', 'Why it matters'),
    ('Real data beats marketing claims. Follow the results as they come in.', 'Practical engineering helps production teams work with consistency.'),
    ('Currently testing', 'Serving industry'),
    ('Our technology is in the field today, across multiple continents. The goal — a single fertilizer platform farmers can trust, anywhere in the world.', 'Our equipment supports wire processing for automotive, aerospace, railways, appliances, electronics and other industries.'),
    ('Be first to try CropTab™.', 'Find the right machine.'),
    ('Available upon request.', 'Talk to our team.'),
    ('Check Eligibility', 'Request a Quote'),
    ('See the Difference for Yourself', 'See Precision at Work'),
    ('Try it on your field. No commitment, no risk — just a chance to see how much better your fertilizer can work.', 'Tell us about your application and we will help you choose equipment for your process.'),
    ('It seems that a plant needs a little help.', 'A good process starts with the right machine.'),
    ('Add more water', 'Explore machines'),
    ('Formats &amp; Availability', 'Machines &amp; Capabilities'),
    ('Available upon request for growers, distributors and agronomy partners.', 'Machine options for manufacturers, integrators and harness teams.'),
    ('PERFECT FOR COMPLETE NUTRIENT REPLACEMENT', 'WIRE END PREPARATION'),
    ('perfect for crops demanding micronutrients', 'TWISTING FOR HARNESS ASSEMBLY'),
    ('PERFECT FOR POTASSIUM-DEMANDING CROPS', 'HARNESS WRAPPING & FINISHING'),
    ('PERFECT FOR NITROGEN-RESPONSIVE CROPS', 'PRECISE WIRE STRIPPING'),
    ('PERFECT FOR ROOT & EARLY SEASON DEVELOPMENT', 'ELECTRICAL CRIMPING'),
    ('PERFECT FOR HIGH-PERFORMANCE CROP SYSTEMS', 'HARNESS CONTINUITY TESTING'),
    ('You don’t get many chances to be early', 'Every production line can work better'),
    ('To lead, not follow', 'To build with confidence'),
    ('To shape what farming becomes — not just adapt to it.', 'To make every connection count.'),
    ('CropTab™ is already in the hands of progressive growers rewriting the rules. If you’re ready, we’ll make room for you.', 'Explore Sai Paradise machines and tell us what your team needs to make. We will help you choose the right equipment.'),
    ('request a sample', 'request a quote'),
    ('farm the leap', 'build the future'),
    ('Macronutrient Fertilizers', 'Cutting Machines'),
    ('Micronutrient Fertilizers', 'Stripping Machines'),
    ('Feed Additives', 'Crimping Machines'),
    ('Food Safety', 'Testing Equipment'),
    ('CropTab™ NPK+', 'Harness Tester CT-32'),
    ('CropTab™ NPK', 'End Twisting Machine'),
    ('NutriPeak™ Base', 'Parallel Twisting Machine'),
    ('Nutripeak™ Base', 'Parallel Twisting Machine'),
    ('CropTab™ K', 'Harness Taping HT-10'),
    ('CropTab™ N', 'Coaxial Stripper COAX-648'),
    ('CropTab™ P', 'Electrical Crimping EC-2000'),
    ('ElevateFeed™', 'Harness Taping HT-10'),
    ('Meet CropTab™', 'Meet Sai Paradise'),
    ('CropTab™', 'Sai Paradise'),
    ('Approach', 'Capabilities'),
    ('Sustainability', 'Industries'),
    ('request product', 'request a quote'),
    ('Request Product', 'Request a Quote'),
    ('HELLO@FARMMINERALS.COM', 'INFO@SAIPARADISE.COM'),
    ('hello@farmminerals.com', 'info@saiparadise.com'),
    ('© 2025. FARM MINERALS INC.', '© 2026. SAI PARADISE MACHINE TOOLS.'),
    ('Farm Minerals home', 'Sai Paradise home'),
    ('Farm Minerals', 'Sai Paradise Machine Tools'),
    ('<div class="heading-77">Science</div>', '<div class="heading-77">Process</div>'),
    ('<div class="heading-77">Blog</div>', '<div class="heading-77">Machine Finder</div>'),
    ('class="text-14-caps green opacity-60">science<', 'class="text-14-caps green opacity-60">process<'),
    ('class="text-14-caps green">terms of use<', 'class="text-14-caps green">machine catalogue<'),
    ('>website by<', '>company site<'),
    ('>linkedin<', '>company site<'),
]

for old, new in replacements:
    html = html.replace(old, new)

# Match the original numeric layout while using supported company facts.
for old, new in [
    ('class="text-80-regular">4</div>', 'class="text-80-regular">6</div>'),
    ('class="text-80-regular">100x</div>', 'class="text-80-regular">30+</div>'),
    ('class="text-80-regular">0.5 ton</div>', 'class="text-80-regular">20+</div>'),
    ('class="text-80-regular">≥5×</div>', 'class="text-80-regular">1</div>'),
    ('0.13KG / 1.3 KG', 'BUILT FOR PRODUCTION'),
    ('shelf life – 2 years', 'SAI PARADISE MACHINE TOOLS'),
    ('SHELF LIFE – 2 YEARS', 'SAI PARADISE MACHINE TOOLS'),
    ('x 10/100 tablets', 'MADE IN HYDERABAD'),
    ('X 10/100 TABLETS', 'MADE IN HYDERABAD'),
    ('PERFECT FOR ROOT &amp; EARLY SEASON DEVELOPMENT', 'ELECTRICAL CRIMPING'),
    ('Wheat, Cotton', 'Automotive harnesses'),
    ('Wheat, Ryegrass', 'Railway systems'),
    ('Wheat, Sunflower, Sorghum', 'Electrical assemblies'),
    ('corn, soybeans', 'Industrial equipment'),
    ('>Wheat<', '>Aerospace<'),
]:
    html = html.replace(old, new)

for image_class in ('potato-img-new', 'preloader-layer-1-img'):
    html = re.sub(r'(<img[^>]*class="' + image_class + r'"[^>]*>)', lambda m: re.sub(r'\s+srcset="[^"]*"', '', m.group(1)), html, count=1)

# Replace the six product photos in the existing Splide carousel.
old_photos = re.findall(r'(?<=src=")(/assets/[^" ]+Croprab[^" ]+\.avif)', html)
new_photos = [
    '/sai-assets/images/shop/p1.jpg',
    '/sai-assets/images/shop/p2.jpg',
    '/sai-assets/images/shop/p3.jpg',
    '/sai-assets/images/gallery/03-1.jpg',
    '/sai-assets/images/gallery/c1-1.jpg',
    '/sai-assets/images/gallery/h1-1.jpg',
]
for old, new in zip(dict.fromkeys(old_photos), new_photos):
    html = html.replace('src="' + old + '"', 'src="' + new + '"')

# Responsive srcset would otherwise override the newly assigned machine images.
carousel_start = html.index('<div class="splide__list splide--products">')
carousel_end = html.index('<div class="splide__arrows splide--products">', carousel_start)
carousel = html[carousel_start:carousel_end]
machine_images = [
    ('/sai-assets/images/shop/p1.jpg', 'End Twisting Machine'),
    ('/sai-assets/images/shop/p2.jpg', 'Parallel Twisting Machine'),
    ('/sai-assets/images/shop/p3.jpg', 'Harness Taping Machine HT-10'),
    ('/sai-assets/images/gallery/03-1.jpg', 'Coaxial Stripper COAX-648'),
    ('/sai-assets/images/gallery/c1-1.jpg', 'Electrical Crimping EC-2000'),
    ('/sai-assets/images/gallery/h1-1.jpg', 'Harness Tester CT-32'),
]
photo_pattern = re.compile(r'<img [^>]*class="package_img-new[^\"]*"/>')
assert len(photo_pattern.findall(carousel)) == len(machine_images)
index = 0
def machine_photo(match):
    global index
    src, alt = machine_images[index]
    hidden_class = ' hidden-on-web' if 'hidden-on-web' in match.group() else ''
    index += 1
    return f'<img src="{src}" loading="lazy" alt="{alt}" class="package_img-new{hidden_class}"/>'
carousel = photo_pattern.sub(machine_photo, carousel)
html = html[:carousel_start] + carousel + html[carousel_end:]

for old, new in [
    ('/assets/farm-minerals.b-cdn.net/corn.mp4', '/sai-assets/images/video.mp4'),
    ('/assets/farm-minerals.b-cdn.net/tab.mp4', '/sai-assets/images/video2.mp4'),
    ('/assets/farm-minerals.b-cdn.net/farm_main_video.mp4', '/sai-assets/images/video3.mp4'),
    ('/assets/cdn.prod.website-files.com/68b5b8542c5c0a63b1d91b3b/68b9d175a8fa0fb2e5f942da_carbon.avif', '/sai-assets/images/slide03.jpg'),
    ('/assets/cdn.prod.website-files.com/68b5b8542c5c0a63b1d91b3b/68bde951d1540878fee978bc_capusta.jpg', '/sai-assets/images/slide02.jpg'),
    ('/assets/cdn.prod.website-files.com/68b5b8542c5c0a63b1d91b3b/69271f09c85e1d1bee5d34ce_bg%20new%20croptab.avif', '/sai-assets/images/slide03.jpg'),
    ('/assets/cdn.prod.website-files.com/68b5b8542c5c0a63b1d91b3b/6948eb668a34ed2594944684_corn%20filled%202.svg', '/sai-wire.svg'),
    ('/assets/cdn.prod.website-files.com/68b5b8542c5c0a63b1d91b3b/6945279271bb80eb43d3f5a5_leaf.svg', '/sai-connection.svg'),
    ('/assets/cdn.prod.website-files.com/68b5b8542c5c0a63b1d91b3b/694827723549065f8eb9e509_bg%202.avif', '/sai-assets/images/slide02.jpg'),
    ('/assets/cdn.prod.website-files.com/68b5b8542c5c0a63b1d91b3b/6945279271bb80eb43d3f5aa_bg%20preloader.avif', '/sai-assets/images/slide03.jpg'),
    ('/assets/cdn.prod.website-files.com/68b5b8542c5c0a63b1d91b3b/6945279271bb80eb43d3f59b_freepik__enhance__48574%20copy.avif', '/sai-assets/images/slide02.jpg'),
]:
    html = html.replace(old, new)

# Keep the original menu, layout and transitions, but point its links into this page.
for old, new in [
    ('href="/products/croptab"', 'href="/promo/#s-products"'),
    ('href="/products/nutripeak"', 'href="/promo/#s-products"'),
    ('href="/products/elevate-feed"', 'href="/promo/#s-products"'),
    ('href="/science/croptab"', 'href="/promo/#s-texts-animation"'),
    ('href="/science/nutripeak"', 'href="/promo/#s-texts-animation"'),
    ('href="/science/elevate-feed"', 'href="/promo/#s-texts-animation"'),
    ('href="/science/food-safety"', 'href="/promo/#s-texts-animation"'),
    ('href="/approach"', 'href="/promo/#s-carbon"'),
    ('href="/sustainability"', 'href="/promo/#s-trials"'),
    ('href="/contact-us"', 'href="mailto:info@saiparadise.com"'),
    ('href="/blog"', 'href="/promo/#machine-finder"'),
    ('href="/" class="logo-header', 'href="/promo/" class="logo-header'),
    ('href="https://www.linkedin.com/company/farm-minerals/"', 'href="https://www.saiparadise.com/"'),
    ('href="https://adelt.io/"', 'href="https://www.saiparadise.com/"'),
    ('href="#" class="footer-link w-inline-block"><div class="text-14-caps green">machine catalogue', 'href="/promo/#s-products" class="footer-link w-inline-block"><div class="text-14-caps green">machine catalogue'),
]:
    html = html.replace(old, new)

# Replace embedded Farm Minerals wordmarks without disturbing their wrappers.
wordmark = '<span class="sai-wordmark">SAI PARADISE<small>MACHINE TOOLS</small></span>'
html, logo_count = re.subn(r'(<div class="logo-header[^\"]* w-embed">)<svg.*?</svg>', lambda m: m.group(1) + wordmark, html, flags=re.S)
html = html.replace('/assets/cdn.prod.website-files.com/68b5b8542c5c0a63b1d91b3b/68cd43c95cb5c230c9ed54a2_Farm%20Minerals%20Logo%20White.svg', '/sai-wordmark.svg')
html = html.replace('/assets/cdn.prod.website-files.com/68b5b8542c5c0a63b1d91b3b/6945279271bb80eb43d3f590_logo%20new.avif', '/sai-assets/images/logo.png')
html = html.replace('/assets/cdn.prod.website-files.com/68b5b8542c5c0a63b1d91b3b/68fa912fb93b03f32d9e7f45_farm%20badge.png', '/sai-assets/images/slide03.jpg')
html = html.replace('/assets/cdn.prod.website-files.com/693293123c1384ae5e258a60/6943d66db5b29167fd22f34a_logo%20icon.svg', '/sai-connection.svg')

# Keep the canvas and ScrollTrigger timelines while preventing obsolete crop
# frames from loading. The canvas elements use Sai Paradise photo backgrounds.
for variable, photo in [('frameUrls', '/sai-assets/images/slide02.jpg'), ('frameUrlsPlant', '/sai-assets/images/slide03.jpg')]:
    pattern = re.compile(r'(const ' + variable + r' = \[).*?(\];)', re.S)
    match = pattern.search(html)
    assert match, variable
    count = len(re.findall(r'"/assets/', match.group()))
    frames = ',\n'.join('"' + photo + '"' for _ in range(count))
    html = html[:match.start()] + match.group(1) + '\n' + frames + '\n' + match.group(2) + html[match.end():]

quote = '''<div class="sai-quote-wrap"><form id="sai-quote-form"><label>Your name<input name="name" autocomplete="name" required placeholder="Full name"></label><label>Email address<input name="email" type="email" autocomplete="email" required placeholder="you@company.com"></label><label>Product or process<input name="product" required placeholder="Machine or application"></label><label>Tell us what you need<textarea name="message" rows="4" required placeholder="Your requirements"></textarea></label><button type="submit">COMPOSE ENQUIRY ↗</button><p class="sai-form-status" role="status" aria-live="polite"></p></form><div class="sai-quote-contact"><a href="tel:+917287000222">+91 72870 00222</a><a href="mailto:info@saiparadise.com">info@saiparadise.com</a></div></div>'''
html = html.replace('<div class="apply-form-item w-form">', quote + '<div class="apply-form-item w-form">', 1)

industries = '''<div class="sai-industries"><div><span>01</span><strong>AEROSPACE</strong></div><div><span>02</span><strong>RAILWAYS</strong></div><div><span>03</span><strong>AUTOMOTIVE</strong></div><div><span>04</span><strong>APPLIANCES</strong></div><div><span>05</span><strong>ELECTRICAL &amp; ELECTRONICS</strong></div><div><span>06</span><strong>MINING &amp; EXPLOSIVES</strong></div></div>'''
html = html.replace('<div class="field-trials-map">', '<div class="field-trials-map">' + industries, 1)

# Terminal-inspired process module joins the original cinematic scroll flow.
process = '''<section class="sai-process" id="machine-finder" aria-labelledby="process-heading"><div class="sai-process-inner"><div class="sai-process-head sai-reveal"><div class="sai-kicker"><span class="sai-kicker-dot"></span> PROCESS MAP / SAI PARADISE</div><h2 id="process-heading">ONE PRODUCTION LINE.<br/><span>MORE POSSIBILITIES.</span></h2><p>Explore the equipment behind each connection. Select a process to see a machine from the Sai Paradise range.</p></div><div class="sai-process-tabs sai-reveal" role="tablist" aria-label="Wire processing stages"><button type="button" role="tab" id="process-tab-cut" aria-controls="process-panel" aria-selected="true" tabindex="0" data-process="cut">01 / CUT &amp; STRIP</button><button type="button" role="tab" id="process-tab-twist" aria-controls="process-panel" aria-selected="false" tabindex="-1" data-process="twist">02 / TWIST</button><button type="button" role="tab" id="process-tab-crimp" aria-controls="process-panel" aria-selected="false" tabindex="-1" data-process="crimp">03 / CRIMP</button><button type="button" role="tab" id="process-tab-test" aria-controls="process-panel" aria-selected="false" tabindex="-1" data-process="test">04 / TEST</button></div><div class="sai-process-panel sai-reveal" id="process-panel" role="tabpanel" aria-labelledby="process-tab-cut"><div class="sai-process-copy"><span class="sai-process-index">01 / 04</span><h3>SLEEVE CUTTING<br/>SL-300</h3><p>Start with accurate sleeve preparation. A dependable cut sets up every connection that follows.</p><button type="button" class="sai-process-cta">ASK ABOUT THIS MACHINE <span>↗</span></button></div><div class="sai-process-visual"><div class="sai-scan"></div><img src="/sai-assets/images/gallery/01-1.jpg" alt="Sleeve Cutting SL-300 machine" loading="lazy"/><span class="sai-process-tag">WIRE HARNESS EQUIPMENT · HYDERABAD</span></div></div></div></section>'''
html = html.replace('<section id="s-products"', process + '<section id="s-products"', 1)
html = html.replace('<a href="/promo/#s-products" class="nav-link">End Twisting Machine</a>', '<a href="/promo/#machine-finder" class="nav-link">Process Map</a><a href="/promo/#s-products" class="nav-link">End Twisting Machine</a>', 1)
html = html.replace('</head>', '<link rel="stylesheet" href="/sai-promo.css"/></head>', 1)
html = html.replace('</body>', '<script src="/sai-promo.js" defer></script></body>', 1)

path.write_text(html)
Path('dist/index.html').write_text(html)
print(f'Retargeted promo page; replaced {logo_count} embedded wordmarks and {len(set(old_photos))} product photos.')
