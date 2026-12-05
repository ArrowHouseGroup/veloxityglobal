# Veloxity Global website

Sports business consulting and research: www.veloxityglobal.com

## What's in here

| Folder | What it is |
| --- | --- |
| `site/` | The finished website, ready to host. One folder per page, at the same URLs as the original site (`/information`, `/all-research`, `/contact`, each research article, and so on), plus the new `/strategic-research` page. |
| `site/reports/` | The 13 white paper PDFs that readers download after registering. |
| `tools/build.py` | Generates every page in `site/` from the content at the top of the file (services, research articles, results). |
| `tools/reports.py` | Generates the white paper PDFs in `site/reports/`. |

## Hosting

`netlify.toml` tells Netlify to publish the `site/` folder. Connect this repository in Netlify (**Add new site → Import an existing project → GitHub**) and every push to `main` redeploys the site.

The research sign-up form uses Netlify Forms. Registrations appear in the Netlify dashboard under **Forms → research-access**, and Netlify can email you each one.

Old addresses `/Research` and `/cart` redirect to `/all-research` and `/` (see `site/_redirects`).

## Editing content

1. Change the text in `tools/build.py` (for example the `SERVICES` list or the `R` list of research articles).
2. Rebuild the site, then the PDFs:

```bash
python3 tools/build.py      # rebuilds site/ (and preview/preview.html, a one-file preview that is not committed)
python3 tools/reports.py    # rebuilds site/reports/*.pdf (needs Playwright with Chromium)
```

3. Commit the changes to `tools/` and `site/` together.

`build.py` deletes and recreates the whole `site/` folder, so run `reports.py` after it to put the PDFs back.
