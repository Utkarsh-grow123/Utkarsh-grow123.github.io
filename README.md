# Utkarsh Grover — academic portfolio

Website address: https://utkarsh-grow123.github.io/
Repository: https://github.com/Utkarsh-grow123/Utkarsh-grow123.github.io

The site is published from `main` in the `/docs` folder with GitHub Pages.

## Updating the portfolio

- Edit `site-template.html` for the introduction, news, research interests, experience, teaching and contact details.
- Edit `publications.json` for paper titles, author lists, venues, links and summaries. The four most recent arXiv submissions appear first. Readers can expand the remaining papers.
- Run `python3 build.py` from the repository root to regenerate `docs/index.html`. Include the source edits and generated page in the same commit. Direct changes to that page will be overwritten by the next build.
- Edit `docs/styles.css` for layout and typography, and `docs/script.js` for navigation and citation controls. Run `python3 build.py` after changing either file. The build embeds both in the page so visitors always get matching versions.
- Keep the portrait, résumé and fonts in `docs/assets/`. The font license is in `docs/assets/fonts/Lato-OFL.txt`.

## Publishing

Push the updated files to `main` and check the **pages build and deployment** run in GitHub Actions. The legacy Ruby/Jekyll workflow is disabled. The public URL does not include `/docs`.

## GitHub documentation

- Choosing a publishing branch and folder: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site
- Disabling the old workflow: https://docs.github.com/en/actions/how-tos/manage-workflow-runs/disable-and-enable-workflows
- Publishing and expected timing: https://docs.github.com/en/pages/quickstart
