# Sai Paradise — Terminal reference adaptation

The current site uses the reference's original Nuxt layout, Suisse typography, GSAP scroll timelines, section transitions, hover states, expandable carousel and responsive navigation. Content and brand colors are retargeted to Sai Paradise. The current visual direction blends the cinematic machinery scroll with Busybox-inspired technical grids, red atmospheric lighting, hairline panels and an interactive four-stage workflow.

## Preview

Run `python3 -m http.server 4173 --directory dist` and open http://localhost:4173/. `/promo/` redirects to the homepage.

## Editing

- `build_exact.py`: reproducible content, branding and asset retargeting.
- `source/terminal-original.html`, `source/terminal-data.json`, `source/terminal-cache/`: original reference snapshot and runtime.
- `source/menu-content.json`: Sai Paradise navigation content.
- `dist/sai-blend.css`, `dist/sai-blend.js`: combined visual direction, animated wiring diagram and accessible workflow tabs.
- `dist/sai-identity.css`: Sai Paradise visual refinements, independent of the animation runtime.
- `dist/sai-exact.css`, `dist/sai-exact.js`: branding, local enquiries, production requirement panel.
- `prepare_runway.py`: converts the generated machinery video into 410 desktop, 409 mobile and 272 feature frames. Original GSAP timelines scrub these sequences forward/backward with scrolling.
- `source/runway-media.json`: generated video provenance and frame counts, created after rendering.

Run `python3 build_exact.py` after editing content. The Runway video uses the real Sai Paradise machine photo as its visual reference. It is an artistic product animation, not a mechanical operating simulation.

Enquiries prepare an email to info@saiparadise.com. No visitor form submits to Terminal's CRM. The earlier prototypes remain in source for reference.
