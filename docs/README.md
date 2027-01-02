# Nutrisign clickable screen demo

A static, clickable demo of the consumer app and the admin web console, built from the screen designs.
No build step: open `index.html` through any static server, or let GitHub Pages serve it.

| Page | What it shows |
|---|---|
| `index.html` | Redirects to the consumer app |
| `app.html` | Consumer app in a phone frame, 26 screens plus eight demo paths, deep links like `app.html#/path-1` |
| `admin.html` | Admin console, 30 pages, deep links like `admin.html#/rules` |

Everything shown is fictional and marked "DEMO — NOT FOR USE". The assessment logic is a placeholder, not a nutrition or medical rule.
Shop, payment, order and activity screens are marked as future concepts, and the brand portal as Phase 2.

Screens live in `dc/*.dc.html`; `assets/dc-runtime.js` renders them with Preact (`assets/preact.min.js`, MIT).

After changing a screen, raise the `?v=` number in `app.html`, `admin.html` and `assets/dc-runtime.js` so browsers load the new files.

Run locally: `python3 -m http.server -d docs 8000`, then open http://localhost:8000.

Served by GitHub Pages from the `docs/` folder on `main`.
Set **Settings › Pages › Build and deployment** to **Deploy from a branch**, branch `main`, folder `/docs`.
