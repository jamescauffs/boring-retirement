# Boring Retirement website

The `docs` folder is the live website for boringretirement.com. GitHub Pages serves it as it is.

- `docs/` has the pages, styles, script, fonts and images.
- `tools/` has the generator that writes the pages. Run `python3 tools/build.py` to rebuild `docs/` after a change.
  - `build.py` holds the layout and the home page.
  - `inner.py` holds the other pages.
  - `site.base.css` is the stylesheet source.
  - `legacy_content.py` holds the library articles and the legal text.

The contact form sends through Formspree. The form's address is set on the `<form>` tag in `tools/build.py`.
