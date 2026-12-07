"""Builds the FTBC website pages with a shared header, menu and footer."""
import os, json, html
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'public')

# ---------- icons (24px line icons, brand amber sun dot) ----------
def ico(paths, dot=(19, 5)):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true">' + paths +
            (f'<circle cx="{dot[0]}" cy="{dot[1]}" r="2.2" fill="#F69819" stroke="none"></circle>' if dot else '') + '</svg>')

I = {
 'voice': ico('<path d="M3 10v4h3l6 4V6L6 10H3z"/><path d="M15 9a4 4 0 0 1 0 6"/>', (20, 5)),
 'door': ico('<path d="M5 21V4h10v17"/><path d="M15 6h4v15"/><path d="M3 21h18"/><circle cx="12" cy="13" r=".8" fill="currentColor"/>', (20, 4)),
 'grow': ico('<path d="M4 20h16"/><path d="M6 16l4-4 3 3 6-7"/><path d="M15 8h4v4"/>', (5, 5)),
 'factory': ico('<path d="M3 21V11l5 3V11l5 3V7l8 4v10z"/><path d="M7 18h2M12 18h2M17 18h2"/>', (19, 4)),
 'hat': ico('<path d="M4 16a8 8 0 0 1 16 0"/><path d="M2 16h20v3H2z"/><path d="M12 8V5"/>', (19, 4)),
 'pick': ico('<path d="M4 20l9-9"/><path d="M8 6c4-2 8-1 11 2-3-1-6 0-8 2"/>', (5, 5)),
 'gear': ico('<circle cx="12" cy="13" r="3"/><path d="M12 6v2M12 18v2M5 13h2M17 13h2M7 8l1.5 1.5M15.5 16.5 17 18M7 18l1.5-1.5M15.5 9.5 17 8"/>', (20, 4)),
 'sprout': ico('<path d="M12 21v-8"/><path d="M12 13c0-4 3-6 7-6 0 4-3 6-7 6z"/><path d="M12 15c0-3-2-5-6-5 0 3 2 5 6 5z"/>', (5, 4)),
 'chip': ico('<rect x="4" y="5" width="16" height="11" rx="2"/><path d="M8 20h8M12 16v4"/>', (20, 3)),
 'truck': ico('<path d="M2 7h11v9H2z"/><path d="M13 10h4l3 3v3h-7z"/><circle cx="6" cy="18" r="1.6"/><circle cx="17" cy="18" r="1.6"/>', (20, 5)),
 'brief': ico('<rect x="3" y="8" width="18" height="12" rx="2"/><path d="M9 8V5h6v3"/><path d="M3 13h18"/>', (20, 4)),
 'shop': ico('<path d="M4 10v10h16V10"/><path d="M3 10l2-5h14l2 5z"/><path d="M10 20v-5h4v5"/>', (20, 3)),
 'menu': '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
 'close': '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>',
}

NAV = [('index.html', 'Home'), ('tenders.html', 'Tenders'), ('hub.html', 'Business hub'), ('awards.html', 'Local spend'), ('index.html#about', 'About us')]
LOGO = '<picture><source srcset="assets/ftbc-logo.webp" type="image/webp"><img src="assets/ftbc-logo.png" alt="Fetakgomo Tubatse Business Chamber" width="392" height="345"></picture>'

def page(fname, title, desc, body, scripts=''):
    links = ''.join(f'<a href="{h}"' + (' aria-current="page"' if h == fname else '') + f'>{t}</a>' for h, t in NAV)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#14333F">
<link rel="icon" href="assets/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@600;700;800&amp;family=Inter:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css?v=20261208">
</head>
<body>
<a href="#main" style="position:absolute;left:-9999px;top:0" onfocus="this.style.left='8px'" onblur="this.style.left='-9999px'">Skip to content</a>
<div class="topbar"><div class="wrap"><span data-today>Fetakgomo Tubatse</span><a href="tenders.html">● Open tenders in Limpopo today: <span data-ftbc-tender-count>see list</span> →</a></div></div>
<header class="site-header">
<div class="wrap">
<a class="brand" href="index.html" aria-label="Fetakgomo Tubatse Business Chamber home">{LOGO}</a>
<button class="menu-btn" type="button" aria-controls="site-nav" aria-expanded="false" aria-label="Open menu">{I['menu']}</button>
<nav class="nav" id="site-nav" aria-label="Main">
<button class="nav-close" type="button" aria-label="Close menu">{I['close']}</button>
{links}
<a class="btn btn-amber" href="join.html"{' aria-current="page"' if fname == 'join.html' else ''}>Become a member</a>
</nav>
</div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer" id="contact">
<div class="wrap">
<div><span class="foot-logo">{LOGO}</span></div>
<div><strong>Contact</strong><span>[Office address], Burgersfort</span><br><span>[Phone]</span><br><span>[Email]</span></div>
<div><strong>Left out of a local tender?</strong><span>Tell us. The Chamber mediates and escalates where local businesses are unfairly excluded.</span><a href="join.html#concern" style="color:#F69819;font-weight:700;margin-top:6px">Report a concern →</a></div>
<div><strong>Explore</strong><a href="tenders.html">Open tenders</a><a href="hub.html">Business hub</a><a href="hub.html#funding">Funding finder</a><a href="awards.html">Local spend tracker</a><a href="join.html">Membership</a></div>
</div>
<div class="foot-base"><div class="wrap"><span>© <span data-year>2026</span> Fetakgomo Tubatse Business Chamber · Local means business.</span><span>Tender data: National Treasury eTenders Portal (public OCDS data)</span></div></div>
</footer>
<script src="assets/site.js?v=20261208" defer></script>
<script src="ftbc-tenders.js?v=20261208" defer></script>
{scripts}
</body>
</html>
'''

def wave(h=300, sun=True):
    s = f'<svg class="hero-art" aria-hidden="true" viewBox="0 0 1440 {h}" preserveAspectRatio="xMidYMax slice">'
    if sun:
        s += f'<g class="sun"><circle cx="1230" cy="{int(h*.38)}" r="{int(h*.27)}" fill="#F69819"></circle></g>'
    s += (f'<path d="M880 {h} L1050 {int(h*.62)} L1130 {int(h*.75)} L1250 {int(h*.5)} L1440 {int(h*.85)} L1440 {h} Z" fill="#41804C"></path>'
          f'<path d="M0 {int(h*.92)} C 300 {int(h*.86)}, 600 {h}, 900 {int(h*.93)} S 1300 {int(h*.88)}, 1440 {int(h*.93)} L1440 {h} L0 {h} Z" fill="#0B6888"></path></svg>')
    return s

def write(name, content):
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, name), 'w').write(content)
    print('wrote', name, len(content))

if __name__ == '__main__':
    import pages
    pages.build(page, wave, I, write)
