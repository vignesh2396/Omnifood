# Omnifood

Omnifood is a static marketing site for a fictional healthy meal-delivery
service. It presents the service's value proposition, how it works, sample
meals, customer testimonials, supported cities, and app download links.

## Tech stack

- Plain HTML, CSS and JavaScript (no build step or package manager)
- [jQuery](https://jquery.com/) and [Waypoints](http://imakewebthings.com/waypoints/) for scroll animations
- [normalize.css](https://necolas.github.io/normalize.css/), [Grid.css](https://github.com/vedranio/grid.css), [Animate.css](https://animate.style/) and [Ionicons](https://ionic.io/ionicons) (vendored under `vendors/`)

## Project structure

```
index.html              Main (single) page
resources/
  css/                  Site styles (style.css) and media queries (queries.css)
  js/script.js          Scroll and navigation interactions
  img/                  Images used on the page
  favicons/             Favicons and web app manifest
vendors/
  css/, js/, fonts/     Third-party CSS, scripts and icon fonts
```

## Running locally

Because the site is purely static, any local web server can serve the
repository root. For example, with Python:

```bash
python -m http.server 8000
```

Then open <http://localhost:8000> in a browser.

Alternatively, open `index.html` directly in a browser. Some external
resources (jQuery, Google Fonts) are loaded from CDNs and require an
internet connection.
