# Yeison Buitrago Vargas: instrumental website

Static site for yeisonbuitrago.com (concert music). No build tools needed: open `index.html` or host the folder as is (GitHub Pages, Netlify).

- Pages: `index.html`, `works.html`, `live.html`, `photos.html`, `events.html`, `bio.html`, `contact.html`
- Styles and scripts: `assets/site.css`, `assets/site.js`
- To change texts, dates or works: edit `_build.py` and run `python3 _build.py` to regenerate every page.
- Contact form: set `data-endpoint` on the form in `_build.py` (e.g. a Formspree URL) to make it send.
