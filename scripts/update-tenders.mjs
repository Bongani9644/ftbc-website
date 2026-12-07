#!/usr/bin/env node
// FTBC daily tender update
// Pulls open tenders from the National Treasury eTenders Portal (public OCDS API),
// keeps the ones from Limpopo buyers, and writes public/tenders.json for the website.
// Node 18+ only, no packages needed. Run: node scripts/update-tenders.mjs

import { writeFile, readFile, mkdir } from 'node:fs/promises';
import { dirname, resolve } from 'node:path';

const API = process.env.ETENDERS_API || 'https://ocds-api.etenders.gov.za/api/OCDSReleases';
const OUT = resolve(process.env.TENDERS_OUT || 'public/tenders.json');
const LOOKBACK_DAYS = Number(process.env.LOOKBACK_DAYS || 60); // tenders published in the last N days
const PAGE_SIZE = 50;        // larger pages tend to time out on the eTenders API
const MAX_PAGES = 400;       // safety stop
const CONCURRENCY = 3;       // be polite to a public government server
const TIMEOUT_MS = 30000;

// Buyers and places in Fetakgomo Tubatse, Sekhukhune District and neighbours
const LOCAL = /fetakgomo|tubatse|burgersfort|steelpoort|sekhukhune|makhuduthamaga|elias motsoaledi|ephraim mogale|marble hall|groblersdal|jane furse|apel|mecklenburg|ohrigstad|atok|driekop|praktiseer/i;
// Anything in Limpopo
const LIMPOPO = /limpopo|polokwane|capricorn|waterberg|vhembe|mopani|lepelle|tzaneen|thohoyandou|lephalale|thabazimbi|mokopane|modimolle|bela.bela|musina|makhado|giyani|phalaborwa|ba-phalaborwa|lebowakgomo|mogalakwena|molemole|blouberg|polokwane|lepelle-nkumpi|maruleng|thulamela|collins chabane|letaba/i;

const CATEGORIES = [
  ['Waste & cleaning', /\bwaste\b|\brefuse\b|\bcleaning\b|landfill|hygiene|grass cutting|open spaces?\b/i],
  ['Construction', /\bconstruct|\bcivil\b|\broads?\b|stormwater|\bbuilding\b|\bfenc|palisade|paving|\bbridges?\b|\bcidb\b|reservoir|reticulation|electrification|\bstructural\b/i],
  ['Fleet & machinery', /\bfleet\b|\bvehicles?\b|machinery|\btrucks?\b|\bbakkies?\b|\bbus(es)?\b|\btyres?\b|plant hire|yellow machinery/i],
  ['ICT', /ict|computer|laptop|software|network|telecom|it equipment|vending system|cctv|server/i],
  ['Training', /training|learnership|apprentice|skills development|accredited/i],
  ['Professional services', /consult|panel of experts|audit|advisory|legal|attorney|engineer|project manage|valuation|rezoning|screening|actuar|travel|medical|assistance program/i],
  ['Supplies', /supply|delivery|furniture|stationery|uniform|ppe|protective|equipment|container|bins|sensors/i],
];

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const ymd = (d) => d.toISOString().slice(0, 10);

async function getPage(page, from, to) {
  const url = `${API}?PageNumber=${page}&PageSize=${PAGE_SIZE}&dateFrom=${from}&dateTo=${to}`;
  for (let attempt = 1; attempt <= 4; attempt++) {
    try {
      const ctrl = new AbortController();
      const t = setTimeout(() => ctrl.abort(), TIMEOUT_MS);
      const res = await fetch(url, { signal: ctrl.signal, headers: { accept: 'application/json' } });
      clearTimeout(t);
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const json = JSON.parse(await res.text());
      return json.releases || [];
    } catch (err) {
      if (attempt === 4) { console.warn(`page ${page} failed: ${err.message}`); return null; }
      await sleep(1500 * attempt);
    }
  }
}

function categorise(text) {
  for (const [name, re] of CATEGORIES) if (re.test(text)) return name;
  return 'Other';
}

function shorten(s, n) {
  s = (s || '').replace(/\s+/g, ' ').trim();
  return s.length > n ? s.slice(0, n - 1).replace(/[ ,;:.-]+\S*$/, '') + '…' : s;
}

function tidyBuyer(name) {
  return (name || '').replace(/^Limpopo\s*-\s*/i, 'Limpopo ').replace(/Local Municipality/i, 'LM').replace(/District Municipality/i, 'DM').trim();
}

function toTender(rel) {
  const t = rel.tender || {};
  const buyer = (rel.buyer && rel.buyer.name) || (t.procuringEntity && t.procuringEntity.name) || '';
  const places = JSON.stringify((rel.parties || []).map((p) => p.address || {}));
  const hay = [buyer, t.title, t.description, places].join(' ');
  const area = LOCAL.test(hay) ? 'local' : LIMPOPO.test(hay) ? 'limpopo' : null;
  if (!area) return null;
  const closes = t.tenderPeriod && t.tenderPeriod.endDate;
  if (!closes) return null;
  return {
    id: rel.ocid || rel.id,
    ref: (t.title || '').trim(),
    title: shorten(t.description || t.title, 180),
    buyer: tidyBuyer(buyer),
    category: categorise([t.description, t.title, t.mainProcurementCategory].join(' ')),
    area,
    published: rel.date || (t.tenderPeriod && t.tenderPeriod.startDate) || null,
    closes,
    documents: (t.documents || []).filter((d) => d && /^https:\/\//i.test(d.url || '')).slice(0, 6).map((d) => ({ title: shorten((d.title || 'Tender document').replace(/\.pdf$/i, ''), 80), url: d.url })),
    tenderId: t.id || null,
  };
}

async function main() {
  const now = new Date();
  const from = ymd(new Date(now.getTime() - LOOKBACK_DAYS * 86400000));
  const to = ymd(new Date(now.getTime() + 86400000));
  console.log(`Fetching eTenders releases ${from} → ${to}`);

  const byId = new Map();
  let scanned = 0, failed = 0, failRun = 0, page = 1, done = false;
  while (!done && page <= MAX_PAGES) {
    const batch = Array.from({ length: CONCURRENCY }, (_, i) => page + i);
    const results = await Promise.all(batch.map((p) => getPage(p, from, to)));
    for (const rels of results) {
      if (rels === null) { failed++; failRun++; continue; }
      failRun = 0;
      if (rels.length === 0) { done = true; continue; }
      scanned += rels.length;
      for (const rel of rels) {
        const tender = toTender(rel);
        if (!tender) continue;
        const prev = byId.get(tender.id);
        if (!prev || (tender.published || '') >= (prev.published || '')) byId.set(tender.id, tender);
      }
    }
    if (failRun >= 9) { console.error('eTenders is not responding. Stopping.'); break; }
    page += CONCURRENCY;
    await sleep(400);
  }

  if (scanned === 0) {
    console.error('No releases received from eTenders. Keeping the existing tenders.json.');
    process.exit(1);
  }

  for (const t of byId.values()) {
    // Link straight to this tender's own documents on eTenders; fall back to the opportunities page
    t.url = t.documents.length ? t.documents[0].url : 'https://www.etenders.gov.za/Home/opportunities?id=1';
  }
  const open = [...byId.values()]
    .filter((t) => new Date(t.closes) > now)
    .filter((t, i, all) => all.findIndex((x) => x.ref.replace(/\s/g, '') === t.ref.replace(/\s/g, '') && x.buyer === t.buyer) === i)
    .sort((a, b) => (a.area === b.area ? 0 : a.area === 'local' ? -1 : 1) || a.closes.localeCompare(b.closes));

  // Don't replace a good file with a much smaller one if the API had a bad day
  try {
    const old = JSON.parse(await readFile(OUT, 'utf8'));
    if (failed > 5 && old.tenders && open.length < old.tenders.length * 0.5) {
      console.error(`Only ${open.length} tenders after ${failed} failed pages (was ${old.tenders.length}). Keeping the existing file.`);
      process.exit(1);
    }
  } catch { /* no existing file yet */ }

  const out = {
    source: 'National Treasury eTenders Portal (public OCDS data)',
    sourceUrl: 'https://www.etenders.gov.za',
    fetchedAt: now.toISOString(),
    publishedFrom: from,
    scannedReleases: scanned,
    failedPages: failed,
    counts: { local: open.filter((t) => t.area === 'local').length, limpopo: open.length },
    tenders: open,
  };
  await mkdir(dirname(OUT), { recursive: true });
  await writeFile(OUT, JSON.stringify(out, null, 1));
  console.log(`Saved ${open.length} open Limpopo tenders (${out.counts.local} local) from ${scanned} releases; ${failed} pages failed.`);
}

main().catch((e) => { console.error(e); process.exit(1); });
