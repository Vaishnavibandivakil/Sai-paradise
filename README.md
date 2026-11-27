# Sai Paradise Machine Tools

The original Runway metal-to-wireframe hero video is retained. The sections below it follow the seven selected Terminal and Busybox references, adapted to Sai Paradise in charcoal and silver with subtle red accents.

The page includes the restored dark industry grid with six line icons, a pointer-following highlight and restrained red hover effects, three machine cards and detail dialogs, a pinned production-video-to-technical-drawing sequence, a scroll-responsive harness diagram, numbered capability rows, a five-step pinned process sequence, and the closing CTA and footer.

## Local preview

Run `python3 -m http.server 4173 --directory dist` and open http://localhost:4173/. `/promo/` redirects to the homepage.

## Current source

- `build_studio.py` assembles `source/page-shell.html`, `source/sections.html`, `source/industry-section.html`, `source/feature-section.html`, and `source/dialogs.html` into `dist/index.html` and `source/studio.html`.
- `dist/studio.css` retains the approved hero and dialog styles. `dist/reference-sections.css` and `dist/reference-motion.css` implement the selected section references.
- `dist/industry-section.css` styles the restored dark industry section requested after reviewing the client-logo recording.
- `dist/studio.js` provides the interactions. The production video is scrubbed with native video seeking; the technical illustrations are SVG, not new generated footage.
- `dist/sai-assets/original-motion.json` references the unchanged 410 desktop and 409 phone hero frames. The image cache is bounded for memory efficiency.
- `source/studio-media.json` records media provenance.
- `source/client-logo-provenance.json` records the four client logos linked from Sai Paradise's official homepage.
- `source/design-references/2026-11-27-selected-sections/` preserves the supplied screenshots and interaction notes.

The earlier prototypes and runtime are retained under source. The unused replacement hero from the abandoned direction is preserved outside this site at `../work/unused-studio-hero/`.

Product enquiries prepare an email to info@saiparadise.com; no submission backend is configured. Reduced-motion settings show the process steps in a readable static sequence and disable video scrubbing and diagram animation.
