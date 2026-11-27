# Sai Paradise landing page

The `/` and `/promo/` routes serve a responsive landing page for Sai Paradise Machine Tools (India) Pvt. Ltd. It uses the requested red and slate palette, Sai Paradise company and machine content, and locally stored photographs from the public company site.

The page includes a changing hero, scroll reveals, a mobile menu, machine category filters, enquiry shortcuts, and a quote form that opens the visitor's email application with a prepared message to `info@saiparadise.com`. It has no form backend.

`dist/sai.css` contains the layout and palette. `dist/sai.js` contains the interactions. The original Farm Minerals mirror remains in the source tree at its older paths, but the active landing routes and navigation now show Sai Paradise content.

Preview with `python3 -m http.server 4173 --directory dist`, then open `http://localhost:4173/promo/`.
