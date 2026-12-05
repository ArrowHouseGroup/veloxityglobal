# Veloxity Global website

Sports business consulting and research: www.veloxityglobal.com

## What's in here

| Path | What it is |
| --- | --- |
| `site/` | The finished website. Each page is `page.html`, served at `/page` (the same URLs as the original site), plus the new `/strategic-research` page and a `404.html`. |
| `site/reports/` | The 13 white paper PDFs readers download after registering. |
| `worker/index.js` | A small Cloudflare Worker: saves form submissions to the database, and serves `site/` for everything else. |
| `wrangler.jsonc` | Cloudflare configuration: the Worker, the `site/` folder, and the `veloxityglobal-submissions` D1 database. |
| `tools/build.py` | Generates every page in `site/` from the content at the top of the file (services, research articles, results). |
| `tools/reports.py` | Generates the white paper PDFs in `site/reports/`. |
| `tools/brand/` | The VX favicon in every size; copied into `site/` on each build. |

## Hosting (Cloudflare Workers)

The repository is connected to the Cloudflare Worker named `veloxityglobal`. Every push to `main` redeploys it.

On the first deploy that includes `wrangler.jsonc`, Cloudflare creates the D1 database `veloxityglobal-submissions` automatically and keeps it linked.

## Seeing sign-ups and messages

Every site form saves to one table, `submissions`:

| Column | Holds |
| --- | --- |
| `form` | `research-access` (research sign-up), `Work with us`, `Research idea` or `Bespoke research brief` |
| `name`, `email`, `organization` | From the form |
| `report` | Which research page the sign-up came from |
| `details` | Every other field (role, message, research type, timing…) as JSON |
| `country`, `created_at` | Where and when (UTC) |

In the Cloudflare dashboard: **Storage & databases → D1 → veloxityglobal-submissions → Console**, then run for example:

```sql
SELECT created_at, form, name, email, organization, report FROM submissions ORDER BY id DESC;
```

The table is created by the first submission, so it won't appear until someone has submitted a form.

## Editing content

1. Change the text in `tools/build.py` (for example the `SERVICES` list or the `R` list of research articles).
2. Rebuild the site, then the PDFs:

```bash
python3 tools/build.py      # rebuilds site/ (and preview/preview.html, a one-file preview that is not committed)
python3 tools/reports.py    # rebuilds site/reports/*.pdf (needs Playwright with Chromium)
```

3. Commit the changes to `tools/` and `site/` together.

`build.py` deletes and recreates the whole `site/` folder, so run `reports.py` after it to put the PDFs back.
