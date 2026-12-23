# Sai Paradise Machine Tools

The Runway metal-to-wireframe hero video has a brighter natural blue grade. The sections below it follow the selected Terminal and Busybox references, adapted to Sai Paradise in charcoal and silver with subtle red accents.

The homepage includes eight verified client marks in a grid with a soft red glow inside the hovered cell and illuminated edges and corners, a link to a dedicated client gallery, three machine cards and detail dialogs, a pinned production-video-to-technical-drawing sequence, a scroll-responsive harness diagram, numbered capability rows, a five-step pinned process sequence with a vertical line timeline, and the closing CTA and footer. The machine cards have light blue surrounds, and the workshop video uses a poster taken from its own footage.

The official Sai Paradise logo appears in a shared glass navigation bar and footer. The navigation links to locally built About, Infrastructure, Products, Clientele, Sitemap, and Contact pages. These pages use the homepage palette, type, imagery, and transitions. Product enquiry links prefill the Contact page.

## Local preview

Run `python3 -m http.server 4173 --directory dist` and open http://localhost:4173/. The page routes are `/about/`, `/infrastructure/`, `/products/`, `/clients/`, `/sitemap/`, and `/contact/`; `/promo/` redirects to the homepage.

## Vercel

Import the repository root. `vercel.json` selects the Other framework preset and publishes the committed `dist/` directory, which contains `index.html` and all page assets. No build command is needed. When editing a template in `source/`, run `python3 build_studio.py` before committing so `dist/` stays current.

## Current source

- `build_studio.py` assembles the homepage and client gallery, injects `source/site-nav.html` and `source/site-footer.html`, and builds the five additional pages from `source/pages/` using `source/inner-page-shell.html`.
- `dist/studio.css` retains the approved hero and dialog styles. `dist/reference-sections.css` and `dist/reference-motion.css` implement the selected section references.
- `dist/client-hover.css` implements the supplied logo-grid hover reference: monochrome stationary logos, a fading colour bloom, and highlighted cell edges and corner marks. Keyboard focus receives the same effect. `dist/client-gallery.css` styles the gallery page and homepage link.
- `dist/studio.js` provides homepage interactions. `dist/journey-busybox.css` styles the process timeline and `dist/site-pages.css` and `dist/site-pages.js` style and operate the shared navigation and inner pages. The production video is scrubbed with native video seeking; the technical illustrations are SVG, not new generated footage.
- `dist/sai-assets/original-motion.json` references the 410 desktop and 409 phone hero frames regenerated from the graded video. The image cache is bounded for memory efficiency.
- `source/studio-media.json` records media provenance.
- `source/client-logo-provenance.json` records the 24 client logos selected from Sai Paradise's official clientele page; eight appear on the homepage.
- `source/design-references/2026-11-27-selected-sections/` preserves the supplied screenshots and interaction notes.

The earlier prototypes and runtime are retained under source. The unused replacement hero from the abandoned direction is preserved outside this site at `../work/unused-studio-hero/`.

Product enquiries prepare an email to info@saiparadise.com; no submission backend is configured. Reduced-motion settings show the process steps in a readable static sequence and disable video scrubbing and diagram animation.
