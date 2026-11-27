# Farm Minerals site copy

This is a local, static copy of the public Farm Minerals website captured on November 26, 2026. It includes the `/promo` page, linked product and science pages, blog pages, and the publicly linked supporting pages. HTML, CSS, JavaScript, images, videos, and fonts are served from `dist/`.

The original Webflow code drives the scrolling, hover, menu, slider, and panel animations. Forms are a local demo: submitting displays a notice and sends no data. Connect a form service before using this as a live request channel.

The revised theme uses the supplied red, slate, gray, and white palette. `dist/theme.css` defines the palette and applies it across all pages; `dist/anton.ttf` supplies the heading font locally. Farm and product photography retains its original colors.

Preview with `python3 -m http.server 4173 --directory dist`, then open `http://localhost:4173/promo/`.
