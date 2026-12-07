"""Page bodies for the FTBC website."""

PILLARS = [
    ('voice', 'We advocate', 'When the municipality, mines or SOEs make decisions that affect local business, FTBC is in the room.', '#14333F', '#FFFFFF', '#F69819', '#14333F'),
    ('door', 'We open doors', 'We push for local content, share tenders and leads, and check that local procurement promises are kept.', '#0B6888', '#FFFFFF', 'rgba(255,255,255,.16)', '#FFFFFF'),
    ('hat', 'We build capacity', 'Workshops, compliance help and business support, so members are ready to win and deliver.', '#41804C', '#FFFFFF', 'rgba(255,255,255,.16)', '#FFFFFF'),
    ('grow', 'We grow the economy', 'More manufacturing and industry here, so a bigger share of the value chain stays local.', '#F69819', '#14333F', '#FFFFFF', '#14333F'),
]
SECTORS = [('hat', 'Construction & Engineering'), ('pick', 'Mining & Supply Chain'), ('factory', 'Manufacturing & Industrial'),
           ('sprout', 'Agriculture & Agro-processing'), ('chip', 'ICT & Technical Services'), ('truck', 'Transport & Logistics'),
           ('brief', 'Professional Services'), ('shop', 'Retail & Informal Sector')]
SECTOR_TINT = [('#E7ECEE', '#14333F'), ('#DCEEF4', '#0B6888'), ('#E2F0E4', '#2F6A3A'), ('#FDE3BE', '#8A4B00')]
DOCS = [
    ('CSD registration', "You're on government's Central Supplier Database.", 'csd.gov.za · free'),
    ('Tax compliance status PIN', 'SARS confirms your tax affairs are in order.', 'SARS eFiling · free'),
    ('CIPC company documents', 'Registration and up-to-date annual returns.', 'cipc.co.za'),
    ('B-BBEE certificate or affidavit', 'Small businesses can often use a sworn affidavit.', 'Commissioner of oaths'),
    ('CIDB grading', 'For construction: the size and class of work you may bid on.', 'cidb.org.za'),
    ('COIDA letter of good standing', 'Registered and paid up with the Compensation Fund.', 'Dept of Employment and Labour'),
    ('Municipal account in good standing', 'Rates and services not in arrears.', 'Your municipal statement'),
    ('Bank letter and company profile', 'Confirmed banking details and your track record.', 'Your bank · your own documents'),
]
DOT = ['#14333F', '#0B6888', '#41804C', '#F69819']


def home(I, wave):
    pill = ''.join(f'''
<div class="tile reveal" style="background:{bg};color:{fg}">
<span class="ico" style="background:{chip};color:{ic}">{I[icon]}</span>
<h3>{t}</h3><p>{b}</p></div>''' for icon, t, b, bg, fg, chip, ic in PILLARS)
    sectors = ''.join(f'<span class="chip" style="background:{SECTOR_TINT[i%4][0]};color:{SECTOR_TINT[i%4][1]}">{I[ic]}{n}</span>' for i, (ic, n) in enumerate(SECTORS))
    docs = ''.join(f'''
<div class="card" style="padding:18px 20px;display:grid;grid-template-columns:40px minmax(0,1fr);gap:14px">
<span style="width:40px;height:40px;border-radius:50%;background:{DOT[i%4]};color:{'#14333F' if i%4==3 else '#fff'};display:flex;align-items:center;justify-content:center;font-weight:800">✓</span>
<span><strong style="display:block">{n}</strong><span style="display:block;font-size:14px;color:#44555C;line-height:1.5;margin-top:3px">{w}</span><span style="display:block;font-size:13px;color:#0B6888;font-weight:600;margin-top:6px">{g}</span></span></div>''' for i, (n, w, g) in enumerate(DOCS))
    return f'''
<section class="hero">
<svg class="hero-art" aria-hidden="true" viewBox="0 0 1440 640" preserveAspectRatio="xMidYMax slice">
<g class="rings"><circle cx="1180" cy="250" r="205" fill="none" stroke="#F69819" stroke-width="2" opacity=".35"></circle><circle cx="1180" cy="250" r="265" fill="none" stroke="#F69819" stroke-width="2" opacity=".18"></circle></g>
<g class="sun"><circle cx="1180" cy="250" r="150" fill="#F69819"></circle></g>
<path d="M700 520 L930 330 L1010 390 L1160 250 L1440 470 L1440 640 L700 640 Z" fill="#41804C"></path>
<path d="M560 560 L760 430 L860 480 L960 410 L1120 520 L1440 520 L1440 640 L560 640 Z" fill="#2F6A3A"></path>
<path d="M0 575 C 200 545, 380 600, 600 572 S 980 540, 1180 568 S 1360 590, 1440 572 L1440 640 L0 640 Z" fill="#0B6888"></path>
<path d="M0 612 C 220 592, 420 630, 640 610 S 1020 590, 1220 610 S 1380 624, 1440 612" fill="none" stroke="#FFFFFF" stroke-width="5" opacity=".75"></path>
</svg>
<div class="wrap">
<div>
<span class="pill">Rooted. Connected. Rising.</span>
<h1>Local means <em>business.</em></h1>
<p class="lead" style="margin:24px 0 0;color:#DCE7EA">The voice of local business in Fetakgomo Tubatse. We connect our members to tenders, partners and skills, and speak for them with the municipality, mines and SOEs.</p>
<div style="display:flex;flex-wrap:wrap;gap:14px;margin-top:32px">
<a class="btn btn-amber" href="join.html">Become a member</a>
<a class="btn btn-white" href="tenders.html">Find tenders</a>
</div>
</div>
<div class="panel" style="max-width:520px;width:100%;justify-self:end">
<div class="panel-head"><h2>Closing soon near you</h2><span class="live">Live from eTenders</span></div>
<div data-ftbc-tenders="lead" data-count="5" data-link="tenders.html" data-src="tenders.json"><p style="padding:16px 22px;margin:0;color:#44555C">Loading local tenders…</p></div>
<a class="panel-foot" href="tenders.html">See all <span data-ftbc-tender-count>open</span> open tenders →</a>
</div>
</div>
</section>

<div class="wrap">
<div class="stats">
<div class="stat" style="background:#F69819"><b data-ftbc-tender-count>–</b><span>open tenders in Limpopo</span></div>
<div class="stat" style="background:#0B6888;color:#fff"><b data-ftbc-local-count>–</b><span>from Fetakgomo Tubatse and Sekhukhune buyers</span></div>
<div class="stat" style="background:#41804C;color:#fff"><b>8</b><span>sectors, one chamber</span></div>
<div class="stat" style="background:#fff;box-shadow:inset 0 0 0 2px #14333F"><b>0</b><span>tolerance for fronting or collusion</span></div>
</div>
</div>

<section class="band" id="about">
<div class="wrap">
<div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:16px;margin-bottom:32px">
<h2 class="title" style="max-width:640px">One chamber. Four jobs. <span style="color:#0B6888">One clean-business rule.</span></h2>
<p class="lead" style="max-width:420px;margin:0">Formed by local business owners to make sure the value created in Fetakgomo Tubatse builds the businesses of Fetakgomo Tubatse.</p>
</div>
<div class="grid">{pill}</div>
<div class="reveal" style="margin-top:18px;background:#F4EFE6;border-radius:20px;padding:24px 28px;display:flex;flex-wrap:wrap;gap:12px 24px;align-items:center">
<span class="btn btn-deep" style="min-height:36px;padding:0 16px;font-size:14px;pointer-events:none">Our rule</span>
<p style="margin:0;flex:1 1 480px;font-size:18px"><strong>No fronting. No collusion. No corruption.</strong> Members who break the pledge lose their membership, so buyers can trust local.</p>
</div>
</div>
</section>

<section class="band sand" id="ready">
<div class="wrap" style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.7fr);gap:48px;align-items:start">
<div class="reveal">
<span class="kicker">Free for every business</span>
<h2 class="title">Get tender-ready before the tender comes out.</h2>
<p class="lead" style="margin:0 0 24px">Most small-business bids fail on paperwork, not price. Get these in order now and you only have to price and write when a tender opens.</p>
<div style="display:flex;flex-wrap:wrap;gap:12px"><a class="btn btn-deep" href="assets/FTBC-Tender-Ready-Checklist.pdf" download>Download the checklist (PDF)</a><a class="btn btn-ghost" href="hub.html">Read the guides</a></div>
</div>
<div class="grid reveal" style="--min:250px;gap:14px">{docs}</div>
</div>
</section>

<section class="band dark">
<div class="wrap">
<h2 class="title">How a government tender is scored</h2>
<p class="lead" style="margin:0 0 32px">Most public tenders are judged in three stages. Miss a stage and the rest of your bid is never read.</p>
<div class="grid" style="--min:280px">
<div class="reveal" style="background:#1E4553;border-radius:20px;padding:28px;border-top:6px solid #F69819"><div style="font:800 52px/1 Manrope,sans-serif;color:#F69819">1</div><h3 style="margin:12px 0 8px;font-size:23px">Compliance</h3><p style="margin:0;color:#DCE7EA">Every form signed, CSD and tax status valid, compulsory briefing attended. One missing page can disqualify you.</p></div>
<div class="reveal" style="background:#1E4553;border-radius:20px;padding:28px;border-top:6px solid #5FB7D6"><div style="font:800 52px/1 Manrope,sans-serif;color:#5FB7D6">2</div><h3 style="margin:12px 0 8px;font-size:23px">Functionality</h3><p style="margin:0;color:#DCE7EA">Where used, your experience, references and method are scored against a minimum set in the tender.</p></div>
<div class="reveal" style="background:#1E4553;border-radius:20px;padding:28px;border-top:6px solid #7CC489"><div style="font:800 52px/1 Manrope,sans-serif;color:#7CC489">3</div><h3 style="margin:12px 0 8px;font-size:23px">Price + specific goals</h3><p style="margin:0 0 14px;color:#DCE7EA">Up to R50 million: 80 points price, 20 for goals the buyer sets. Above R50 million: 90 and 10.</p><div aria-hidden="true" style="display:flex;height:34px;border-radius:999px;overflow:hidden;font-size:13px;font-weight:800"><span style="flex:80;background:#fff;color:#14333F;display:flex;align-items:center;padding-left:14px">80 price</span><span style="flex:20;background:#F69819;color:#14333F;display:flex;align-items:center;padding-left:8px">20</span></div></div>
</div>
<p class="note" style="margin:22px 0 0">Based on the Preferential Procurement Regulations, 2022. Each tender sets its own rules: always read it in full.</p>
</div>
</section>

<section class="band">
<div class="wrap" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,440px),1fr));gap:48px">
<div class="reveal">
<span class="kicker">Business hub</span>
<h2 class="title">Plain answers for growing businesses</h2>
<p class="lead" style="margin:0 0 20px">Registering your company, tax, staff, B-BBEE, pricing a tender, getting paid by government, and getting onto mines' supplier lists. Plus a funding finder.</p>
<a class="btn btn-deep" href="hub.html">Open the Business hub →</a>
</div>
<div class="reveal">
<span class="kicker">Every sector has a seat</span>
<div style="display:flex;flex-wrap:wrap;gap:10px;margin-top:6px">{sectors}</div>
<p style="margin:20px 0 0;color:#44555C">Open to every legally registered business based or operating in Fetakgomo Tubatse: SMMEs, cooperatives, emerging and established enterprises.</p>
</div>
</div>
</section>

<section class="wrap" style="padding-bottom:80px">
<div class="reveal" style="position:relative;overflow:hidden;background:#F69819;border-radius:28px;padding:clamp(32px,5vw,56px);display:flex;flex-wrap:wrap;gap:28px;align-items:center;justify-content:space-between">
<svg aria-hidden="true" viewBox="0 0 400 400" style="position:absolute;right:-90px;top:-110px;width:400px;height:400px"><circle cx="200" cy="200" r="120" fill="#FFB547"></circle><circle cx="200" cy="200" r="170" fill="none" stroke="#fff" stroke-width="3" opacity=".5"></circle></svg>
<div style="position:relative;flex:1 1 480px">
<h2 class="title" style="font-size:clamp(32px,4.4vw,50px)">Your business belongs in the conversation.</h2>
<p style="margin:0;font-size:18px;max-width:560px">Registered and operating in Fetakgomo Tubatse? You qualify. Join now and help elect the Chamber's leadership and set its priorities.</p>
</div>
<a class="btn btn-deep" style="position:relative;min-height:56px;font-size:17px" href="join.html">Become a member →</a>
</div>
</section>
'''


def tenders(I, wave):
    return f'''
<section class="page-hero">
{wave(300)}
<div class="wrap">
<span class="live">Live from National Treasury eTenders</span>
<h1>Open tenders</h1>
<p class="lead" style="color:#DCE7EA">Every tender advertised by a Limpopo buyer, with Fetakgomo Tubatse and Sekhukhune first. Updated every morning. Always confirm details and documents on eTenders.</p>
</div>
</section>
<section class="wrap" style="padding-top:28px;padding-bottom:48px">
<div data-ftbc-tenders="full" data-src="tenders.json"><p>Loading tenders…</p></div>
</section>
<section class="wrap" style="padding-bottom:72px;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:20px">
<div class="reveal" style="background:#F69819;padding:32px;border-radius:20px"><h2 style="font-size:24px;margin-bottom:8px">Get these on WhatsApp</h2><p style="margin:0 0 18px">Members choose their sectors and get new local tenders and RFQs the day they are advertised.</p><a class="btn btn-deep" href="join.html">Join to get alerts</a></div>
<div class="reveal" style="background:#E6F2F6;padding:32px;border-radius:20px"><h2 style="font-size:24px;margin-bottom:8px">Not sure you can bid?</h2><p style="margin:0 0 18px;color:#33454C">Many of these are panels: you apply once and get work as it comes up, often for three years. Check the tender-ready list, then ask us before the closing date.</p><a class="btn btn-ghost" href="index.html#ready" style="color:#14333F">Tender-ready checklist</a></div>
</section>
'''


def build(page, wave, I, write):
    write('index.html', page('index.html', 'Fetakgomo Tubatse Business Chamber · Local means business',
                             'The voice of local business in Fetakgomo Tubatse: open tenders, tender-readiness help, funding and membership.', home(I, wave)))
    write('tenders.html', page('tenders.html', 'Open tenders · Fetakgomo Tubatse Business Chamber',
                               'Open government tenders from Limpopo buyers, with Fetakgomo Tubatse and Sekhukhune first. Updated daily from National Treasury eTenders.', tenders(I, wave)))
    import pages_more
    pages_more.build(page, wave, I, write)
