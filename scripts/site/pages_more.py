"""Business hub, Local spend tracker and Join pages."""

GUIDES = [
 ('register', 'Registering your business', '#14333F', '''
<p>Most businesses that tender register a <strong>private company (Pty) Ltd</strong> with the CIPC. You can do it yourself online at <a href="https://www.bizportal.gov.za">bizportal.gov.za</a> with your ID number.</p>
<ul><li>Registration fee: <strong>R125</strong>, or <strong>R175</strong> if you reserve a name first (R50 for the name).</li>
<li>You need at least one director and certified copies of directors' IDs.</li>
<li>A sole proprietor doesn't register with the CIPC, only with SARS, but the owner is personally liable for the business's debts.</li>
<li>Once registered, file your <strong>annual return</strong> with the CIPC every year. Buyers check that your company is in good standing.</li></ul>
<p class="src">Fees as listed on BizPortal; confirm before paying.</p>'''),
 ('tax', 'Tax basics for small businesses', '#0B6888', '''
<p>From <strong>1 April 2026</strong>, two changes help small businesses:</p>
<ul><li><strong>VAT</strong> is compulsory only once your taxable sales are above <strong>R2.3 million</strong> a year (up from R1 million). You may register voluntarily from R120 000.</li>
<li><strong>Turnover tax</strong>, a simpler tax that replaces income tax and other taxes for micro businesses, is now open to businesses with turnover of <strong>R2.3 million or less</strong>. The first R600 000 of turnover is tax-free.</li></ul>
<p>For tenders you need a valid <strong>tax compliance status PIN</strong> from SARS eFiling. Keep your returns up to date, because buyers check it on the closing date.</p>
<p class="src">Source: SARS, Budget 2026 changes. Ask a tax practitioner which system suits you.</p>'''),
 ('staff', 'Employing staff: UIF and COIDA', '#41804C', '''
<ul><li><strong>UIF:</strong> anyone you employ for more than 24 hours a month must be registered with the Unemployment Insurance Fund. The contribution is 2% of gross salary: 1% from the worker and 1% from you. Register on uFiling, or through SARS if you're registered for PAYE.</li>
<li><strong>COIDA:</strong> register with the Compensation Fund online (ROE Online) to cover workplace injuries. You'll need a letter of good standing for most tenders.</li>
<li>Both registrations can be started on <a href="https://www.bizportal.gov.za">BizPortal</a> at no cost once you have employees.</li></ul>'''),
 ('bbbee', 'B-BBEE: certificate or affidavit?', '#F69819', '''
<ul><li><strong>Exempted micro enterprises</strong> (turnover of R10 million or less) can use a sworn affidavit. Private companies and close corporations can also get a free B-BBEE certificate on BizPortal.</li>
<li><strong>Qualifying small enterprises</strong> (turnover up to R50 million) that are at least 51% black-owned can also use a sworn affidavit.</li>
<li>Larger businesses need a certificate from an accredited verification agency.</li></ul>
<p>Under the 2022 procurement regulations, buyers award their 20 (or 10) preference points for "specific goals" they choose, often linked to ownership. Read the SBD 6.1 form in each tender to see what proof they want.</p>'''),
 ('csd', 'Getting onto the Central Supplier Database', '#14333F', '''
<p>Every supplier to government must be on the <a href="https://secure.csd.gov.za">CSD</a>. Registration is free and gives you a supplier number starting with <strong>MAAA</strong>.</p>
<ul><li>Keep your banking details, directors and contact details up to date. Buyers print your CSD report before awarding.</li>
<li>Your tax status shows on the CSD. If it says non-compliant, you can't be awarded.</li>
<li>Put your MAAA number on every bid's SBD 1 form.</li></ul>'''),
 ('pricing', 'Pricing a tender without losing money', '#0B6888', '''
<ul><li>Build your price from real costs: materials, labour, transport, equipment hire, insurance, admin and your profit margin.</li>
<li>Check whether prices must include VAT, and whether they are fixed for the whole contract or can be adjusted.</li>
<li>Don't underquote to win. A price that is abnormally low can be questioned, and a contract that loses money can sink a small business.</li>
<li>Fill in the pricing schedule exactly as given. Don't change quantities or wording, and initial any correction.</li>
<li>Plan for cash flow: you may need to buy stock or pay staff before the first payment arrives.</li></ul>'''),
 ('paid', 'Getting paid by government', '#41804C', '''
<p>The law requires municipalities to take all reasonable steps to pay suppliers <strong>within 30 days</strong> of receiving the invoice (Municipal Finance Management Act, section 65). National and provincial departments have the same 30-day rule.</p>
<ul><li>Invoice correctly: the official order number, the right entity name, your VAT number if registered, and proof of delivery or a signed completion certificate.</li>
<li>Keep copies of everything and note the date your invoice was received.</li>
<li>If payment is late, follow up in writing with the supply chain or finance office, then the CFO. The Chamber can help escalate.</li></ul>'''),
 ('mining', 'Becoming a supplier to the mines', '#F69819', '''
<ul><li>Each mining company has its own <strong>vendor registration</strong> or supplier portal. Register with every mine you want to supply.</li>
<li>Mines' <strong>Social and Labour Plans</strong> include commitments to local procurement and enterprise development. Ask about their enterprise and supplier development (ESD) programmes.</li>
<li>Expect safety, health and quality requirements: a safety file, proof of COIDA, insurance and, for some work, specific certifications.</li>
<li>Start small: many mines use local suppliers for smaller orders first, then grow the relationship.</li></ul>'''),
 ('popia', 'Protecting customer data (POPIA)', '#14333F', '''
<ul><li>The Protection of Personal Information Act applies to any business that keeps information about people: customers, staff or suppliers.</li>
<li>Collect only what you need, keep it secure, and use it only for the reason you collected it.</li>
<li>Every business has an Information Officer (by default the owner or CEO), who should be registered with the Information Regulator.</li>
<li>Get consent before sending marketing messages.</li></ul>'''),
]

FUNDERS = [
 ('SEDFA', 'Loans and business support for small businesses and co-ops. Formed in 2024 from Seda, sefa and the CBDA.', 'sedfa.org.za', 'https://www.sedfa.org.za', ['any', 'coop', 'women', 'youth', 'manufacturing']),
 ('NYDA', 'Grants, training and mentorship for entrepreneurs aged 18 to 35.', 'nyda.gov.za', 'https://www.nyda.gov.za', ['youth']),
 ('National Empowerment Fund', 'Finance for black-owned and black-managed businesses.', 'nefcorp.co.za', 'https://www.nefcorp.co.za', ['any', 'women', 'youth', 'manufacturing']),
 ('Industrial Development Corporation', 'Finance for manufacturing, industry and larger projects.', 'idc.co.za', 'https://www.idc.co.za', ['manufacturing']),
 ('Limpopo Economic Development Agency', 'Provincial business finance and enterprise support in Limpopo.', 'lieda.co.za', 'https://www.lieda.co.za', ['any', 'coop', 'women', 'youth', 'manufacturing']),
]


def hub(I, wave):
    toc = ''.join(f'<a class="chip" style="background:#fff;color:#14333F;text-decoration:none" href="#{k}">{t}</a>' for k, t, c, b in GUIDES)
    guides = ''.join(f'''
<details class="guide reveal" id="{k}" style="--c:{c}">
<summary><span class="gdot"></span><span>{t}</span><span class="plus" aria-hidden="true">+</span></summary>
<div class="gbody">{b}</div>
</details>''' for k, t, c, b in GUIDES)
    funders = ''.join(f'''
<a class="card fund" data-tags="{' '.join(tags)}" href="{url}" style="padding:22px;text-decoration:none;color:#14333F;display:flex;flex-direction:column;gap:8px">
<strong style="font:800 21px/1.15 Manrope,sans-serif">{n}</strong><span style="font-size:14px;color:#44555C">{w}</span><span style="margin-top:auto;color:#2F6A3A;font-weight:700;font-size:14px">{site} ↗</span></a>''' for n, w, site, url, tags in FUNDERS)
    filt = [('all', 'Show all'), ('youth', 'Youth-owned (18–35)'), ('women', 'Women-owned'), ('coop', 'Co-operative'), ('manufacturing', 'Manufacturing or industry')]
    fbtn = ''.join(f'<button type="button" class="fbtn" data-f="{k}" aria-pressed="{"true" if k=="all" else "false"}">{t}</button>' for k, t in filt)
    return f'''
<style>
.guides{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,520px),1fr));gap:14px;align-items:start}}
.guide{{background:#fff;border-radius:18px;box-shadow:0 1px 0 #E6E0D4,0 10px 30px rgba(20,51,63,.06);border-top:5px solid var(--c)}}
.guide summary{{list-style:none;cursor:pointer;display:flex;align-items:center;gap:14px;padding:20px 22px;font:800 20px/1.2 Manrope,sans-serif}}
.guide summary::-webkit-details-marker{{display:none}}
.gdot{{width:12px;height:12px;border-radius:50%;background:var(--c);flex:none}}
.plus{{margin-left:auto;width:34px;height:34px;border-radius:50%;background:#F4EFE6;display:flex;align-items:center;justify-content:center;font-size:22px;flex:none;transition:transform .2s}}
.guide[open] .plus{{transform:rotate(45deg)}}
.gbody{{padding:0 22px 20px;color:#33454C}}.gbody ul{{padding-left:20px;margin:8px 0}}.gbody li{{margin:6px 0}}.gbody p{{margin:8px 0}}
.src{{font-size:13px;color:#5C6A70}}
.fbtn{{min-height:44px;padding:0 16px;border-radius:999px;border:1px solid rgba(255,255,255,.5);background:transparent;color:#fff;font:600 15px Inter,sans-serif;cursor:pointer}}
.fbtn[aria-pressed=true]{{background:#fff;color:#2F6A3A;border-color:#fff}}
</style>
<section class="page-hero">
{wave(300)}
<div class="wrap">
<span class="pill">Free for every business</span>
<h1>Business hub</h1>
<p class="lead" style="color:#DCE7EA">Plain-language answers for small businesses in Fetakgomo Tubatse: registering, tax, staff, B-BBEE, tenders, getting paid, and funding.</p>
</div>
</section>
<section class="band sand" style="padding-top:36px">
<div class="wrap">
<div style="display:flex;flex-wrap:wrap;gap:8px;margin-bottom:28px">{toc}<a class="chip" style="background:#41804C;color:#fff;text-decoration:none" href="#funding">Funding finder</a></div>
<div class="guides">{guides}</div>
<p class="note" style="margin-top:20px">General information, checked in December 2026. Rules and fees change: confirm with the official source before you act, and get professional advice for your situation.</p>
</div>
</section>
<section class="band green" id="funding">
<div class="wrap">
<h2 class="title">Funding finder</h2>
<p class="lead" style="margin:0 0 22px">Choose what describes your business to see which public agencies to approach first.</p>
<div role="group" aria-label="Filter funders" style="display:flex;flex-wrap:wrap;gap:8px;margin-bottom:24px">{fbtn}</div>
<div class="grid" style="--min:220px;gap:14px" id="funders">{funders}</div>
<p class="note" style="margin-top:18px;color:#E3F1E5">Check each agency's current criteria before applying. The Chamber can help members prepare applications.</p>
</div>
</section>
<section class="wrap" style="padding:64px 24px 80px">
<div class="reveal" style="background:#14333F;color:#fff;border-radius:24px;padding:clamp(28px,4vw,44px);display:flex;flex-wrap:wrap;gap:20px;align-items:center;justify-content:space-between">
<div style="flex:1 1 460px"><h2 style="font-size:clamp(26px,3vw,34px);margin-bottom:8px">Ready to bid?</h2><p style="margin:0;color:#DCE7EA">Download the tender-ready checklist and see which local tenders are open now.</p></div>
<div style="display:flex;flex-wrap:wrap;gap:12px"><a class="btn btn-amber" href="assets/FTBC-Tender-Ready-Checklist.pdf" download>Checklist (PDF)</a><a class="btn btn-white" href="tenders.html">Open tenders</a></div>
</div>
</section>
''', '''<script>
(function(){var b=document.querySelectorAll('.fbtn'),c=document.querySelectorAll('.fund');
b.forEach(function(x){x.addEventListener('click',function(){var f=x.getAttribute('data-f');b.forEach(function(y){y.setAttribute('aria-pressed',y===x?'true':'false')});
c.forEach(function(card){var t=card.getAttribute('data-tags').split(' ');card.style.display=(f==='all'||t.indexOf(f)>-1)?'':'none'});});});
if(location.hash){var d=document.querySelector(location.hash+'.guide');if(d)d.open=true;}
document.querySelectorAll('a[href^="#"]').forEach(function(a){a.addEventListener('click',function(){var d=document.querySelector(a.getAttribute('href')+'.guide');if(d)d.open=true;});});})();
</script>'''


def awards(I, wave):
    return f'''
<section class="page-hero">
{wave(300)}
<div class="wrap">
<span class="pill">Local procurement watch</span>
<h1>Local spend tracker</h1>
<p class="lead" style="color:#DCE7EA">How much of the money spent by buyers in Fetakgomo Tubatse goes to local businesses? The Chamber records published contract awards here so that members, the municipality and the mines can all see the same numbers.</p>
</div>
</section>
<section class="wrap" style="padding-top:36px;padding-bottom:24px">
<div class="stats" style="margin-top:0" id="aw-stats">
<div class="stat" style="background:#14333F;color:#fff"><b id="aw-n">0</b><span>awards recorded</span></div>
<div class="stat" style="background:#0B6888;color:#fff"><b id="aw-v">R0</b><span>total value recorded</span></div>
<div class="stat" style="background:#F69819"><b id="aw-share">–</b><span>of value won by local businesses</span></div>
<div class="stat" style="background:#41804C;color:#fff"><b id="aw-local">0</b><span>awards won by local businesses</span></div>
</div>
</section>
<section class="wrap" style="padding-bottom:40px">
<div id="aw-table"></div>
</section>
<section class="band sand">
<div class="wrap" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:32px">
<div class="reveal"><h2 class="title" style="font-size:clamp(28px,3vw,36px)">How we track it</h2>
<ul style="padding-left:20px;color:#33454C;margin:0"><li>We record contract awards published by buyers in the area: the municipality, Sekhukhune District, provincial departments and SOEs.</li>
<li>A supplier counts as <strong>local</strong> if it is based or operating in Fetakgomo Tubatse.</li>
<li>Every entry links to its published source, so anyone can check it.</li>
<li>The national eTenders data does not yet include award results, so entries are added by the Chamber.</li></ul></div>
<div class="reveal"><h2 class="title" style="font-size:clamp(28px,3vw,36px)">Seen an award notice?</h2>
<p style="color:#33454C;margin:0 0 18px">Send the Chamber a link or photo of any published award in the area, and whether the winner is local. It helps everyone see where the money goes.</p>
<a class="btn btn-deep" href="join.html#concern">Send it to the Chamber</a></div>
</div>
</section>
''', '''<script>
(function(){
function parse(t){var rows=[],r=[],f='',q=false;for(var i=0;i<t.length;i++){var ch=t[i];if(q){if(ch=='"'&&t[i+1]=='"'){f+='"';i++}else if(ch=='"'){q=false}else f+=ch}else if(ch=='"')q=true;else if(ch==','){r.push(f);f=''}else if(ch=='\\n'||ch=='\\r'){if(ch=='\\r'&&t[i+1]=='\\n')i++;r.push(f);rows.push(r);r=[];f=''}else f+=ch}if(f||r.length){r.push(f);rows.push(r)}return rows.filter(function(x){return x.join('').trim()})}
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function rand(n){return 'R'+Math.round(n).toLocaleString('en-ZA')}
fetch('awards.csv',{cache:'no-cache'}).then(function(r){return r.text()}).then(function(t){
var rows=parse(t),h=rows.shift()||[],ix={};h.forEach(function(k,i){ix[k.trim()]=i});
var a=rows.map(function(r){return{date:r[ix.date],buyer:r[ix.buyer],ref:r[ix.tender_ref],what:r[ix.description],sup:r[ix.supplier],town:r[ix.supplier_town],local:/^y/i.test(r[ix.local]||''),val:parseFloat((r[ix.value_rands]||'0').replace(/[^0-9.]/g,''))||0,src:r[ix.source_url]}});
var tot=a.reduce(function(s,x){return s+x.val},0),loc=a.filter(function(x){return x.local}),lv=loc.reduce(function(s,x){return s+x.val},0);
document.getElementById('aw-n').textContent=a.length;document.getElementById('aw-v').textContent=rand(tot);
document.getElementById('aw-share').textContent=tot?Math.round(lv/tot*100)+'%':'–';document.getElementById('aw-local').textContent=loc.length;
var box=document.getElementById('aw-table');
if(!a.length){box.innerHTML='<div class="card" style="padding:28px"><h2 style="font-size:24px;margin-bottom:8px">The tracker starts here</h2><p style="margin:0;color:#44555C">No awards have been recorded yet. As the Chamber logs published awards, this page will show who is winning local contracts and how much stays in Fetakgomo Tubatse.</p></div>';return}
a.sort(function(x,y){return(y.date||'').localeCompare(x.date||'')});
box.innerHTML='<div style="overflow-x:auto"><table class="stack" style="width:100%;border-collapse:collapse;font-size:15px"><thead><tr style="text-align:left;border-bottom:2px solid #14333F"><th style="padding:12px">Date</th><th style="padding:12px">Contract</th><th style="padding:12px">Buyer</th><th style="padding:12px">Winner</th><th style="padding:12px;text-align:right">Value</th></tr></thead><tbody>'+a.map(function(x){return '<tr style="border-bottom:1px solid #DDD3C3;vertical-align:top"><td style="padding:14px 12px;white-space:nowrap">'+esc(x.date)+'</td><td style="padding:14px 12px"><strong style="font-weight:600">'+esc(x.what)+'</strong><span style="display:block;font-size:13px;color:#4A5A61">'+esc(x.ref)+(x.src&&/^https:/.test(x.src)?' · <a href="'+esc(x.src)+'" target="_blank" rel="noopener">source ↗</a>':'')+'</span></td><td style="padding:14px 12px">'+esc(x.buyer)+'</td><td style="padding:14px 12px">'+esc(x.sup)+'<span style="display:block;font-size:13px;font-weight:700;color:'+(x.local?'#2F6A3A':'#8A4B00')+'">'+(x.local?'Local':'Not local')+(x.town?' · '+esc(x.town):'')+'</span></td><td style="padding:14px 12px;text-align:right;white-space:nowrap">'+(x.val?rand(x.val):'–')+'</td></tr>'}).join('')+'</tbody></table></div>';
}).catch(function(){document.getElementById('aw-table').innerHTML='<p>The award list could not be loaded right now.</p>'});
})();
</script>'''


def join(I, wave):
    cats = [('SMME', 'Small, medium and micro enterprises in any sector.'), ('Cooperative', 'Registered cooperatives, including agricultural and community co-ops.'),
            ('Emerging enterprise', 'Newer businesses building their first contracts and track record.'), ('Established enterprise', 'Businesses with an established track record and capacity.')]
    cb = ''.join(f'''<label class="cat"><input type="radio" name="category" value="{n}"{' checked' if i==0 else ''}><span><strong>{n}</strong><span>{d}</span><em>[FEE] / year</em></span></label>''' for i, (n, d) in enumerate(cats))
    ben = [('voice', '#14333F', 'A voice that counts', 'Represented with government, mines, SOEs and industry in procurement and local economic development engagements.'),
           ('door', '#0B6888', 'Access to opportunities', 'Tender alerts by WhatsApp or email, introductions to buyers, and the local supplier directory.'),
           ('hat', '#41804C', 'Skills to compete', 'Workshops, compliance help and business support to get tender-ready.'),
           ('grow', '#F69819', 'A verified badge', 'A yearly "Proud FTBC Member · Ethical · Local · Verified" badge that buyers can check.')]
    bh = ''.join(f'<div class="card reveal" style="padding:24px;display:flex;flex-direction:column;gap:10px"><span class="ico" style="background:{c};color:{"#14333F" if c=="#F69819" else "#fff"}">{I[ic]}</span><h3 style="font-size:20px">{t}</h3><p style="margin:0;color:#44555C">{d}</p></div>' for ic, c, t, d in ben)
    secs = ''.join(f'<option>{s}</option>' for s in ['Construction & Engineering', 'Mining & Supply Chain', 'Manufacturing & Industrial Services', 'Agriculture & Agro-processing', 'ICT & Technical Services', 'Transport & Logistics', 'Professional Services', 'Retail & Informal Sector'])
    return f'''
<style>
.fld{{display:flex;flex-direction:column;gap:6px;font-size:14px;font-weight:600}}
.fld input,.fld select,.fld textarea{{min-height:50px;border:1px solid #C9BFAE;border-radius:12px;padding:0 14px;font:400 16px Inter,sans-serif;color:#14333F;background:#fff}}
.fld textarea{{padding:12px 14px;min-height:120px}}
.cats{{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px}}
.cat{{cursor:pointer}}.cat input{{position:absolute;opacity:0}}
.cat>span{{display:flex;flex-direction:column;gap:6px;height:100%;padding:20px;border-radius:18px;background:#F4EFE6;border:2px solid #F4EFE6;transition:all .15s}}
.cat strong{{font:800 20px/1.2 Manrope,sans-serif}}.cat em{{font-style:normal;font-weight:700;font-size:13px;margin-top:4px}}
.cat input:checked+span{{background:#14333F;color:#fff;border-color:#F69819}}
.cat input:focus-visible+span{{outline:3px solid #F69819;outline-offset:3px}}
.formmsg{{font-weight:700;color:#2F6A3A}}
</style>
<section class="page-hero">
{wave(420, sun=False)}
<div class="wrap" style="display:flex;flex-wrap:wrap;gap:40px;align-items:center;justify-content:space-between">
<div style="flex:1 1 520px"><span class="pill">Membership</span><h1>Become a <span style="color:#F69819">member.</span></h1>
<p class="lead" style="color:#DCE7EA">Members elect the Executive Committee and help set the Chamber's priorities. Membership is open to every legally registered business based or operating in Fetakgomo Tubatse.</p></div>
<div style="width:250px;height:250px;border-radius:50%;background:#0B6888;border:8px solid #F69819;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;text-align:center;box-shadow:0 20px 50px rgba(0,0,0,.3);flex:none">
<span style="width:76px;height:76px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center"><img src="assets/ftbc-emblem.png" alt="" width="62" height="63"></span>
<span style="font:800 18px/1.15 Manrope,sans-serif">PROUD FTBC<br>MEMBER</span><span style="font-weight:700;font-size:11px;letter-spacing:.08em;color:#F69819">ETHICAL · LOCAL · VERIFIED</span></div>
</div>
</section>
<section class="band">
<div class="wrap">
<h2 class="title" style="font-size:clamp(28px,3.4vw,40px)">What members get</h2>
<div class="grid" style="--min:250px;margin-top:20px">{bh}</div>
</div>
</section>
<section class="band sand">
<div class="wrap" style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.8fr);gap:32px;align-items:start">
<div class="reveal" style="background:#14333F;color:#fff;border-radius:22px;padding:32px">
<span class="kicker" style="color:#FFD49A">The member pledge</span>
<h2 style="font-size:28px;margin-bottom:16px">We ask for fair treatment. We offer honest dealing.</h2>
<ul style="padding-left:20px;margin:0;color:#DCE7EA"><li>No corruption, fronting, collusion or unethical conduct.</li><li>Transparency and accountability in every business dealing.</li><li>Conduct that builds the reputation of the Chamber.</li></ul>
<p class="note" style="margin-top:18px">Members who break the pledge lose membership and their verified badge.</p></div>
<form class="card ftbc-form" action="[FORM_ENDPOINT]" method="post" style="padding:clamp(22px,3vw,34px);display:flex;flex-direction:column;gap:20px">
<h2 style="font-size:30px">Apply to join</h2>
<div class="cats" role="radiogroup" aria-label="Membership category">{cb}</div>
<div class="grid" style="--min:240px;gap:16px">
<label class="fld">Registered business name<input type="text" name="business" required></label>
<label class="fld">CIPC registration number<input type="text" name="cipc"></label>
<label class="fld">CSD supplier number (MAAA…)<input type="text" name="csd"></label>
<label class="fld">Main sector<select name="sector">{secs}</select></label>
<label class="fld">Contact person<input type="text" name="name" required></label>
<label class="fld">Mobile / WhatsApp<input type="tel" name="phone" required></label>
<label class="fld">Email<input type="email" name="email"></label>
<label class="fld">Business location (town / ward)<input type="text" name="location"></label>
</div>
<label style="display:flex;gap:12px;align-items:flex-start;background:#F4EFE6;border-radius:12px;padding:16px;cursor:pointer"><input type="checkbox" name="pledge" required style="width:20px;height:20px;margin-top:2px;accent-color:#41804C;flex:none"><span>I commit to the FTBC member pledge: no corruption, fronting or collusion, and transparent, accountable business dealings.</span></label>
<div style="display:flex;flex-wrap:wrap;gap:16px;align-items:center"><button class="btn btn-amber" type="submit">Submit application</button><span class="formmsg" role="status"></span></div>
</form>
</div>
</section>
<section class="band" id="concern">
<div class="wrap" style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.4fr);gap:32px;align-items:start">
<div class="reveal"><span class="kicker">For any local business</span><h2 class="title" style="font-size:clamp(28px,3.4vw,40px)">Report a concern</h2>
<p style="color:#33454C">Left out of a local tender, not paid on time, or seen an award notice the Chamber should know about? Tell us. The Chamber mediates and escalates where local businesses are unfairly excluded.</p></div>
<form class="card ftbc-form" action="[FORM_ENDPOINT]" method="post" style="padding:clamp(22px,3vw,34px);display:flex;flex-direction:column;gap:16px">
<div class="grid" style="--min:220px;gap:16px">
<label class="fld">Your name<input type="text" name="name" required></label>
<label class="fld">Business name<input type="text" name="business"></label>
<label class="fld">Mobile / WhatsApp<input type="tel" name="phone" required></label>
<label class="fld">Tender or order number (if any)<input type="text" name="reference"></label>
</div>
<label class="fld">What happened?<textarea name="details" required></textarea></label>
<div style="display:flex;flex-wrap:wrap;gap:16px;align-items:center"><button class="btn btn-deep" type="submit">Send to the Chamber</button><span class="formmsg" role="status"></span></div>
</form>
</div>
</section>
''', '''<script>
document.querySelectorAll('.ftbc-form').forEach(function(f){f.addEventListener('submit',function(e){if(f.getAttribute('action').indexOf('[')===0){e.preventDefault();f.querySelector('.formmsg').textContent='Thank you. (This form is not connected yet: the Chamber will set up where it sends.)';}});});
</script>'''


def build(page, wave, I, write):
    b, s = hub(I, wave)
    write('hub.html', page('hub.html', 'Business hub · Fetakgomo Tubatse Business Chamber', 'Plain-language guides for small businesses: registering, tax, staff, B-BBEE, tenders, getting paid, mining suppliers and a funding finder.', b, s))
    b, s = awards(I, wave)
    write('awards.html', page('awards.html', 'Local spend tracker · Fetakgomo Tubatse Business Chamber', 'How much of the money spent by buyers in Fetakgomo Tubatse goes to local businesses: published contract awards recorded by the Chamber.', b, s))
    b, s = join(I, wave)
    write('join.html', page('join.html', 'Become a member · Fetakgomo Tubatse Business Chamber', 'Join the Fetakgomo Tubatse Business Chamber: representation, tender access, skills and a verified member badge.', b, s))
