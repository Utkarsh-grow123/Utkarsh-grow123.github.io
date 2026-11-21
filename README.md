# Utkarsh Grover — academic portfolio

Website address: https://utkarsh-grow123.github.io/
Repository: https://github.com/Utkarsh-grow123/Utkarsh-grow123.github.io

This package contains the updated beige and black website, including FIU in Experience between USF and Emonics; five news entries including the Interspeech oral presentation; the refined typography; the uploaded portrait; all five TA entries; and the publication list with four visible papers and seven expandable papers.

## Publish using GitHub's website

### 1. Extract the ZIP

Extract `Utkarsh_Grover_GitHub_Pages.zip` and open the resulting folder. Inside it are four items: `docs/`, `build.py`, `publications.json`, and `README.md`.

The website files are in `docs/`. Keep that folder and its internal structure intact. The ZIP must be extracted before uploading.

### 2. Disable the previous website builder

Open the repository, choose **Actions**, and select **Automatic build** in the left sidebar. Open the three-dot menu and choose **Disable workflow**. This stops the previous Ruby/Jekyll workflow from running when you upload the new site. If it is already disabled, continue.

Only disable **Automatic build**. Keep GitHub's **pages build and deployment** workflow enabled; GitHub uses it to publish the site.

### 3. Upload the updated files

Go to the repository's **Code** tab and make sure the selected branch is **main**. Select **Add file → Upload files**.

Open the extracted package folder and drag these four items onto GitHub: the complete `docs` folder, `build.py`, `publications.json`, and `README.md`.

Enter the commit message `Update academic portfolio` and select **Commit directly to the main branch**, then **Commit changes**. If GitHub shows only a commit button, use that button.

After committing, confirm the repository contains `docs/index.html`. The containing package folder should not become another directory above `docs` in the repository.

### 4. Select the publishing folder

In the repository, choose **Settings → Pages**. Under **Build and deployment**, select:

| Setting | Value |
| --- | --- |
| Source | Deploy from a branch |
| Branch | main |
| Folder | /docs |

Click **Save**. The website will still be served at https://utkarsh-grow123.github.io/; `/docs` is the source folder, not part of the public URL.

### 5. Check the website

Allow up to 10 minutes for GitHub Pages to publish. You can watch **Actions → pages build and deployment** for a successful run. Open https://utkarsh-grow123.github.io/ .

If the older design is still showing, refresh with **Command+Shift+R** on a Mac or **Ctrl+Shift+R** on Windows/Linux. The package also includes a small migration worker that retires the old Chirpy website's cache.

No command-line setup, Ruby installation, or paid hosting is needed for these upload steps.

## Editing later

`build.py` contains the biography, news, publications, research interests, experience, teaching, and contact content. Running `python3 build.py` regenerates `docs/index.html` and `publications.json`.

`docs/styles.css` controls typography and layout. `docs/script.js` controls navigation. `docs/assets/` contains the portrait, original résumé, and bundled fonts. Keep the assets alongside the website files when uploading.

The font is a renamed Latin-character subset of Lato, called UG Sans. Its copyright and SIL Open Font License are retained in each font and `docs/assets/fonts/Lato-OFL.txt`.

## GitHub documentation

- Choosing a publishing branch and folder: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site
- Disabling the old workflow: https://docs.github.com/en/actions/how-tos/manage-workflow-runs/disable-and-enable-workflows
- Publishing and expected timing: https://docs.github.com/en/pages/quickstart
