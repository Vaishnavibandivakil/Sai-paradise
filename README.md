# Sai Paradise Machine Tools

Terminal Industries inspired visual direction with a full width industrial hero, responsive typography, a sticky scroll machine showcase, process tabs, machine carousel, hover effects and enquiry dialog. Uses Sai Paradise imagery and the requested red/slate palette.

## Local preview

Run `python3 -m http.server 4173 --directory dist` and open http://localhost:4173/promo/. Use a normal browser window for the full desktop layout; a narrow side panel uses the mobile layout.

## Editing

`build_visual.py` generates both entrypoints from the page template and `source/process.html`. Run `python3 build_visual.py` after template changes. Styles: `dist/visual.css`; interactions: `dist/visual.js` and `dist/sai-promo.js`. `retarget_promo.py` is the archived earlier Farm markup adaptation.

The enquiry form prepares an email in the visitor’s mail app. No submission backend is configured. The original reference files remain in source for reference.
