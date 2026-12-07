# Fetakgomo Tubatse Business Chamber website

The complete website, with the logo, the tender-ready checklist PDF, the daily tender list, the Business hub and the Local spend tracker.

## Pages

| Page | What it is |
|---|---|
| `public/index.html` | Home |
| `public/tenders.html` | Open tenders (updated daily from eTenders), with search, filters and WhatsApp sharing |
| `public/hub.html` | Business hub: guides for small businesses and the funding finder |
| `public/awards.html` | Local spend tracker (reads `public/awards.csv`) |
| `public/join.html` | Membership application and "Report a concern" |

Shared look: `public/assets/site.css` and `public/assets/site.js`.

**Changing the menu, footer or page text:** edit the files in `scripts/site/` and run `python3 scripts/site/build_site.py`. It rebuilds all five pages with the same header and footer. Small text fixes can also be made directly in the HTML files.

## Local spend tracker

The national eTenders data does not include award results yet, so awards are added by hand in `public/awards.csv` (you can edit it on GitHub: open the file, click the pencil, add a line, commit). One line per award:

```
date,buyer,tender_ref,description,supplier,supplier_town,local,value_rands,source_url
2027-01-15,Fetakgomo Tubatse LM,FTM/T16/26/27,Panel of civil contractors,Example Builders (Pty) Ltd,Burgersfort,yes,1250000,https://link-to-the-published-award
```

`local` is `yes` or `no`. The page works out the totals and the local share itself. Only add awards that have been published, and always include the link to where it was published.

## Forms

The membership and "Report a concern" forms in `join.html` have `action="[FORM_ENDPOINT]"`. Replace it with the Chamber's form service address (for example Formspree, or a Google Form) so submissions are delivered. Until then the forms show a "not connected yet" message.

## Before going live
- Replace the bracketed placeholders: [Office address], [Phone], [Email] and the event [Date]s in the footer of each page, and the contact line in the checklist PDF.
- Membership form: in `public/join.html`, replace `[FORM_ENDPOINT]` with your form handler (for example a Formspree or Netlify Forms address, or your own email script) so applications reach the Chamber.
- Publish the `public` folder on your hosting, ideally at ftbc.org.za.

## Daily tender update

Every morning this pulls the open tenders from the National Treasury eTenders Portal, keeps the ones advertised by Limpopo buyers (Fetakgomo Tubatse, Sekhukhune District and neighbours first), and saves them to `public/tenders.json`. The website reads that file, so the tender list updates itself.

No database, no paid service, no API key. The eTenders data is public (Open Contracting format).

## What's in this folder

| File | What it does |
|---|---|
| `scripts/update-tenders.mjs` | Fetches eTenders, filters to open Limpopo tenders, writes `public/tenders.json`. Node 18 or newer, no packages. |
| `.github/workflows/update-tenders.yml` | Runs the script every day at 04:15 (SA time) on GitHub and saves the new file. |
| `public/tenders.json` | The tender data the site shows. Starts with a snapshot from 7 Dec 2026; the first run replaces it. |
| `public/ftbc-tenders.js` | Drop-in script that shows the tenders on any page, styled like the FTBC design. |
| `public/tenders-demo.html` | A test page showing both views. |

### Option A: GitHub (recommended, free)

This repository is already set up this way: one workflow updates the tenders every morning and publishes the `public` folder with GitHub Pages. In **Settings › Pages**, the source must be **GitHub Actions**.


1. Put these files in the website's GitHub repository (or a new one). Keep the folder structure.
2. In the repository go to **Settings › Actions › General › Workflow permissions**, choose **Read and write permissions**, and save.
3. Go to **Actions › Update tenders › Run workflow** to run it once now. After that it runs every day by itself.
4. Make sure the site publishes the `public` folder (GitHub Pages, Netlify, Vercel and Cloudflare Pages all redeploy automatically when the file changes). If your site's public folder has another name, change `TENDERS_OUT` in the workflow, for example `TENDERS_OUT: dist/tenders.json`.

### Option B: ordinary web hosting (cPanel)

If the site sits on normal hosting with Node available, add a daily cron job in cPanel:

```
15 4 * * * cd /home/USER/ftbc-tenders && TENDERS_OUT=/home/USER/public_html/tenders.json node scripts/update-tenders.mjs
```

Copy `public/ftbc-tenders.js` into `public_html` as well.

### Showing the tenders on the site

Homepage panel ("Closing soon near you"):

```html
<div data-ftbc-tenders="lead" data-count="6" data-link="/tenders"></div>
```

Full tenders page (filters by area and type of work):

```html
<div data-ftbc-tenders="full"></div>
```

Add this once on each page that uses either:

```html
<script src="/ftbc-tenders.js" defer></script>
```

To show the live count anywhere, for example "62 open tenders in Limpopo": `<span data-ftbc-tender-count></span>`.

### Good to know

- **If eTenders is down**, the script stops and keeps yesterday's file, so the site never goes blank. It also refuses to replace a good file with a much smaller one after a bad run.
- **Which tenders count as "local"**: buyers or places matching the `LOCAL` list at the top of the script (Fetakgomo, Tubatse, Burgersfort, Steelpoort, Sekhukhune, Makhuduthamaga, Elias Motsoaledi, Ephraim Mogale, Groblersdal, Jane Furse and others). Add names there to widen it.
- **Types of work** are worked out from the tender wording. Anything unclear is listed as "Other".
- **The "eTenders" link** goes to the eTenders opportunities page. Where eTenders supplies document links, a "Documents" link is shown as well.
- Show the source on the page: "Source: National Treasury eTenders Portal. FTBC is not the buyer on these tenders." Bidders must always check the official tender documents.

Run it yourself: `node scripts/update-tenders.mjs`
