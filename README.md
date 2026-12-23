# Corey Hanley portfolio

Static site for GitHub Pages. No framework and nothing to install beyond Python 3.

- Words and project details: `_src/content.py`
- Page template: `_src/build.py`
- Styles: `assets/site.css` (rules in `DESIGN.md`)

After an edit, rebuild and commit the result:

    CONTACT_EMAIL=<your address> python3 _src/build.py

Without `CONTACT_EMAIL`, contact buttons go to LinkedIn. The PDF at `assets/corey-hanley-resume.pdf` is a print of the résumé page (Letter, margins about half an inch); print it again after changing the résumé.

To add your photo, save it as `assets/img/portrait.jpg` and rebuild. It appears on the About page in a 4:5 frame, so a portrait shape works best. Until then a CH monogram holds the space.

To move to a custom domain, change `SITE` and `SITE_PATH` in `_src/content.py`, rebuild, then add the domain in the repository's Pages settings.
