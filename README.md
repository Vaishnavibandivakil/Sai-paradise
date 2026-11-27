# Sai Paradise hybrid site

The `/` and `/promo/` routes present Sai Paradise Machine Tools content in a hybrid of the Farm Minerals promo layout and Terminal Industries' industrial UI cues. The original Webflow page structure, scroll timelines, hover interactions, request panel and Splide product carousel remain in place. The page adds a floating translucent navigation bar, subtle technical grid, and an interactive machine process module.

`retarget_promo.py` creates both active entrypoints from the retained Farm Minerals promo markup. It replaces copy and imagery with Sai Paradise machine content and points navigation links to relevant sections. `dist/theme.css` keeps the requested red and slate palette; `dist/sai-promo.css` and `dist/sai-promo.js` apply the hybrid details and interactions. Public Sai Paradise photos and videos are stored under `dist/sai-assets/`.

The quote panel opens the visitor's email application with a prepared message to `info@saiparadise.com`; there is no form backend. Other archived Farm Minerals pages remain in the source tree but are not linked from the active Sai Paradise landing page.

Preview with `python3 -m http.server 4173 --directory dist`, then open `http://localhost:4173/promo/`.
