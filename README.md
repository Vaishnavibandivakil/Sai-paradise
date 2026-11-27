# Sai Paradise Machine Tools

The original Runway metal-to-wireframe hero video is retained. The sections below it use a quieter charcoal-and-silver layout: company introduction, product carousel, machinery details, process accordion with actual production footage, and contact enquiries.

## Local preview

Run `python3 -m http.server 4173 --directory dist` and open http://localhost:4173/. `/promo/` redirects to the homepage.

## Current source

- `build_studio.py` generates `dist/index.html` and `source/studio.html`.
- `dist/studio.css` and `dist/studio.js` provide styling and interactions.
- `dist/sai-assets/original-motion.json` references the unchanged 410 desktop and 409 phone hero frames. The image cache is bounded for memory efficiency.
- `source/studio-media.json` records media provenance.

The earlier prototypes and runtime are retained under source. The unused replacement hero from the abandoned direction is preserved outside this site at `../work/unused-studio-hero/`.

Product enquiries prepare an email to info@saiparadise.com; no submission backend is configured. Hero scrubbing and reveal motion respect reduced-motion settings.
