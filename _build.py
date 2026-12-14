import json, html, os, re
OUT = os.path.dirname(os.path.abspath(__file__))
DOMAIN = 'https://yeisonbuitrago.com'
e = html.escape

ARROW = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
PLAY = '<svg width="20" height="20" viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>'
PLAY_S = '<svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>'

NAV = [('works.html', 'Works'), ('live.html', 'Live & projects'), ('photos.html', 'Photos'),
       ('events.html', 'Events'), ('bio.html', 'Bio'), ('contact.html', 'Contact')]

SC = {
    'dgw': 'https://api.soundcloud.com/tracks/2242279601?secret_token=s-j62dQqXvmSZ',
    'marimba': 'https://api.soundcloud.com/tracks/1429591327',
    'inaudita': 'https://api.soundcloud.com/tracks/2242268663?secret_token=s-PLZ3hX7qYHT',
    'begeg3': 'https://api.soundcloud.com/tracks/2242282214?secret_token=s-uF26oaAxuJi',
    'nolde': 'https://api.soundcloud.com/tracks/1871643324?secret_token=s-xu1m3XLWxNl',
    'haus': 'https://api.soundcloud.com/tracks/1606792719',
    'hyaden': 'https://api.soundcloud.com/tracks/2456634081?secret_token=s-yOQIMAfKbLe',
    'extravio': 'https://api.soundcloud.com/tracks/1332298261',
    'begeg': 'https://api.soundcloud.com/playlists/2219559002',
}

TOUR = [('2027-02-19', '19 Feb', 'Konzerthaus Dortmund', 'Germany'),
        ('2027-02-20', '20 Feb', 'Philharmonie Köln', 'Germany'),
        ('2027-02-22', '22 Feb', 'Wiener Konzerthaus', 'Austria'),
        ('2027-02-24', '24 Feb', 'Elbphilharmonie Hamburg', 'Germany'),
        ('2027-02-25', '25 Feb', 'Tonhalle Düsseldorf', 'Germany'),
        ('2027-02-26', '26 Feb', 'Konzerthaus Freiburg', 'Germany'),
        ('2027-02-28', '28 Feb', 'Alte Oper Frankfurt', 'Germany'),
        ('2027-03-01', '1 Mar', 'Tonhalle Zürich', 'Switzerland'),
        ('2027-03-02', '2 Mar', 'Philharmonie de Paris', 'France'),
        ('2027-03-03', '3 Mar', 'Auditorio Nacional, Madrid', 'Spain'),
        ('2027-03-04', '4 Mar', 'Palau de la Música Catalana, Barcelona', 'Spain')]

CIM_DESC = 'A new work on the cimarrón resistance and Benkos Biohó, drawing on the music of San Basilio de Palenque.'
CIM_CREDIT = 'Commissioned by the Filarmónica Joven de Colombia and Fundación Bolívar Davivienda for their 2027 European tour, conducted by Andrés Orozco-Estrada.'

SOCIAL = [('https://soundcloud.com/yeisonbuitrago', 'SoundCloud', 'Recordings'),
          ('https://open.spotify.com/artist/6BuP5AiBtkoEdSJSj36M3f', 'Spotify', 'Releases'),
          ('https://www.youtube.com/@YeisonBuitragoV', 'YouTube', 'Concert videos'),
          ('https://www.instagram.com/yfbuitragov/', 'Instagram', '@yfbuitragov'),
          ('https://www.linkedin.com/in/yeisonbuitragov', 'LinkedIn', 'yeisonbuitragov')]

# Brand icons from Simple Icons (CC0-1.0), simpleicons.org
ICONS = {
    'soundcloud': 'M23.999 14.165c-.052 1.796-1.612 3.169-3.4 3.169h-8.18a.68.68 0 0 1-.675-.683V7.862a.747.747 0 0 1 .452-.724s.75-.513 2.333-.513a5.364 5.364 0 0 1 2.763.755 5.433 5.433 0 0 1 2.57 3.54c.282-.08.574-.121.868-.12.884 0 1.73.358 2.347.992s.948 1.49.922 2.373ZM10.721 8.421c.247 2.98.427 5.697 0 8.672a.264.264 0 0 1-.53 0c-.395-2.946-.22-5.718 0-8.672a.264.264 0 0 1 .53 0ZM9.072 9.448c.285 2.659.37 4.986-.006 7.655a.277.277 0 0 1-.55 0c-.331-2.63-.256-5.02 0-7.655a.277.277 0 0 1 .556 0Zm-1.663-.257c.27 2.726.39 5.171 0 7.904a.266.266 0 0 1-.532 0c-.38-2.69-.257-5.21 0-7.904a.266.266 0 0 1 .532 0Zm-1.647.77a26.108 26.108 0 0 1-.008 7.147.272.272 0 0 1-.542 0 27.955 27.955 0 0 1 0-7.147.275.275 0 0 1 .55 0Zm-1.67 1.769c.421 1.865.228 3.5-.029 5.388a.257.257 0 0 1-.514 0c-.21-1.858-.398-3.549 0-5.389a.272.272 0 0 1 .543 0Zm-1.655-.273c.388 1.897.26 3.508-.01 5.412-.026.28-.514.283-.54 0-.244-1.878-.347-3.54-.01-5.412a.283.283 0 0 1 .56 0Zm-1.668.911c.4 1.268.257 2.292-.026 3.572a.257.257 0 0 1-.514 0c-.241-1.262-.354-2.312-.023-3.572a.283.283 0 0 1 .563 0Z',
    'spotify': 'M12 0C5.4 0 0 5.4 0 12s5.4 12 12 12 12-5.4 12-12S18.66 0 12 0zm5.521 17.34c-.24.359-.66.48-1.021.24-2.82-1.74-6.36-2.101-10.561-1.141-.418.122-.779-.179-.899-.539-.12-.421.18-.78.54-.9 4.56-1.021 8.52-.6 11.64 1.32.42.18.479.659.301 1.02zm1.44-3.3c-.301.42-.841.6-1.262.3-3.239-1.98-8.159-2.58-11.939-1.38-.479.12-1.02-.12-1.14-.6-.12-.48.12-1.021.6-1.141C9.6 9.9 15 10.561 18.72 12.84c.361.181.54.78.241 1.2zm.12-3.36C15.24 8.4 8.82 8.16 5.16 9.301c-.6.179-1.2-.181-1.38-.721-.18-.601.18-1.2.72-1.381 4.26-1.26 11.28-1.02 15.721 1.621.539.3.719 1.02.419 1.56-.299.421-1.02.599-1.559.3z',
    'youtube': 'M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z',
    'instagram': 'M7.0301.084c-1.2768.0602-2.1487.264-2.911.5634-.7888.3075-1.4575.72-2.1228 1.3877-.6652.6677-1.075 1.3368-1.3802 2.127-.2954.7638-.4956 1.6365-.552 2.914-.0564 1.2775-.0689 1.6882-.0626 4.947.0062 3.2586.0206 3.6671.0825 4.9473.061 1.2765.264 2.1482.5635 2.9107.308.7889.72 1.4573 1.388 2.1228.6679.6655 1.3365 1.0743 2.1285 1.38.7632.295 1.6361.4961 2.9134.552 1.2773.056 1.6884.069 4.9462.0627 3.2578-.0062 3.668-.0207 4.9478-.0814 1.28-.0607 2.147-.2652 2.9098-.5633.7889-.3086 1.4578-.72 2.1228-1.3881.665-.6682 1.0745-1.3378 1.3795-2.1284.2957-.7632.4966-1.636.552-2.9124.056-1.2809.0692-1.6898.063-4.948-.0063-3.2583-.021-3.6668-.0817-4.9465-.0607-1.2797-.264-2.1487-.5633-2.9117-.3084-.7889-.72-1.4568-1.3876-2.1228C21.2982 1.33 20.628.9208 19.8378.6165 19.074.321 18.2017.1197 16.9244.0645 15.6471.0093 15.236-.005 11.977.0014 8.718.0076 8.31.0215 7.0301.0839m.1402 21.6932c-1.17-.0509-1.8053-.2453-2.2287-.408-.5606-.216-.96-.4771-1.3819-.895-.422-.4178-.6811-.8186-.9-1.378-.1644-.4234-.3624-1.058-.4171-2.228-.0595-1.2645-.072-1.6442-.079-4.848-.007-3.2037.0053-3.583.0607-4.848.05-1.169.2456-1.805.408-2.2282.216-.5613.4762-.96.895-1.3816.4188-.4217.8184-.6814 1.3783-.9003.423-.1651 1.0575-.3614 2.227-.4171 1.2655-.06 1.6447-.072 4.848-.079 3.2033-.007 3.5835.005 4.8495.0608 1.169.0508 1.8053.2445 2.228.408.5608.216.96.4754 1.3816.895.4217.4194.6816.8176.9005 1.3787.1653.4217.3617 1.056.4169 2.2263.0602 1.2655.0739 1.645.0796 4.848.0058 3.203-.0055 3.5834-.061 4.848-.051 1.17-.245 1.8055-.408 2.2294-.216.5604-.4763.96-.8954 1.3814-.419.4215-.8181.6811-1.3783.9-.4224.1649-1.0577.3617-2.2262.4174-1.2656.0595-1.6448.072-4.8493.079-3.2045.007-3.5825-.006-4.848-.0608M16.953 5.5864A1.44 1.44 0 1 0 18.39 4.144a1.44 1.44 0 0 0-1.437 1.4424M5.8385 12.012c.0067 3.4032 2.7706 6.1557 6.173 6.1493 3.4026-.0065 6.157-2.7701 6.1506-6.1733-.0065-3.4032-2.771-6.1565-6.174-6.1498-3.403.0067-6.156 2.771-6.1496 6.1738M8 12.0077a4 4 0 1 1 4.008 3.9921A3.9996 3.9996 0 0 1 8 12.0077',
    'linkedin': 'M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z',
}
BRAND = {'SoundCloud': ('soundcloud', '#ff5500'), 'Spotify': ('spotify', '#1ed760'), 'YouTube': ('youtube', '#ff0000'),
         'Instagram': ('instagram', '#ff0069'), 'LinkedIn': ('linkedin', '#0a66c2')}


def icon(name, size=20):
    k, _ = BRAND[name]
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="{ICONS[k]}"/></svg>'


def icon_links(names, cls='si'):
    return ''.join(f'<a class="{cls}" href="{u}" rel="noopener" aria-label="{n}" title="{n}" style="--c:{BRAND[n][1]}">{icon(n)}</a>' for u, n, _ in SOCIAL if n in names)


HEAD_SOC = ['SoundCloud', 'Spotify', 'YouTube', 'Instagram']
ALL_SOC = HEAD_SOC + ['LinkedIn']

FAVICON = "data:image/svg+xml," + "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Cdefs%3E%3ClinearGradient id='g' x1='0' y1='0' x2='1' y2='1'%3E%3Cstop offset='0' stop-color='%238e1b2e'/%3E%3Cstop offset='1' stop-color='%232a0610'/%3E%3C/linearGradient%3E%3C/defs%3E%3Crect width='64' height='64' rx='14' fill='url(%23g)'/%3E%3Ctext x='32' y='44' font-family='Georgia,serif' font-size='34' text-anchor='middle' fill='%23f3ece4'%3EYB%3C/text%3E%3C/svg%3E"


def next_concert():
    # Footer line: the next tour date, kept current in the browser by site.js
    data = json.dumps([[d, f"{dd} {d[:4]}", hall] for d, dd, hall, _ in TOUR], ensure_ascii=False)
    d, dd, hall, _ = TOUR[0]
    return (f'<a class="nextc" href="events.html" data-dates="{e(data)}"><span class="lbl">Next concert</span>'
            f'<span class="nc">{dd} {d[:4]}: Cimarrones at {e(hall)}</span><span class="go">{ARROW}</span></a>')


# ---------- KEEP NAMES FROM BEING MACHINE-TRANSLATED ----------
# Browser translation (Chrome, Safari) may translate the page text, but work titles
# and proper names stay as written: they are wrapped in translate="no".
NO_TRANSLATE = [
    'Yeison Buitrago Vargas', 'Yeison Buitrago',
    'Filarmónica Joven de Colombia', 'Orquesta Sinfónica Nacional de Colombia', 'Fundación Bolívar Davivienda',
    'Ehrphilharmonie Wien', 'Ensemble Konstellationen',
    'Konzerthaus Dortmund', 'Philharmonie Köln', 'Wiener Konzerthaus', 'Elbphilharmonie Hamburg', 'Elbphilharmonie',
    'Tonhalle Düsseldorf', 'Konzerthaus Freiburg', 'Alte Oper Frankfurt', 'Tonhalle Zürich', 'Philharmonie de Paris',
    'Auditorio Nacional', 'Palau de la Música Catalana', 'Ehrbar Saal', 'Ehrbarsaal', 'Klangtheater', 'Joseph Haydn Saal',
    'Teatro Municipal Enrique Buenaventura', 'Teatro Municipal Santiago Londoño', 'Teatro Los Fundadores',
    'Teatro Metropolitano José Gutiérrez Gómez', 'Teatro Mayor Julio Mario Santo Domingo',
    'Auditorio León de Greiff', 'Auditorio Fabio Lozano', 'Robert Schumann Hochschule Düsseldorf',
    'Zürcher Hochschule der Künste', 'Universidad de Antioquia',
    'KlangBildKlang', 'aNOther Festival', 'Suena Festival', 'Festival MedeSax', 'Colisionantes',
    'Start-Stipendium für Musik', 'Planet Zauberflöte', 'NEST Wien', 'Klingende Zeitgeschichte', 'Sin Fronteras',
    'Andrés Orozco-Estrada', 'Paolo Bortolameolli', 'Daniel Ruda Blanco', 'Andrea Götsch', 'Jaime Wolfson',
    'Doina-Cezara Procopciuc', 'Wiñay Mallki', 'Fredy Chikangana', 'Benkos Biohó', 'Annja Krautgasser',
    'Emil Nolde', 'Guillermo Velásquez Forero', 'Hanna Abril', 'San Basilio de Palenque',
    'Erinnerungen der Wassergeister', 'Wege ohne Rückkehr', 'Eisiges Flüstern', 'Im Stillen Suchen',
    'Impromptu para marimba',
]
_GENERIC = {'Impromptu', 'Sonata'}


def _names():
    try:
        titles = [w['title'] for w in json.load(open(os.path.join(OUT, '_data', 'catalogue.json'), encoding='utf-8'))]
    except FileNotFoundError:
        titles = []
    titles += ['Das Haus und das Feuer', 'Obertura Concertante', 'Noldes Mondnacht']
    names = {n for n in NO_TRANSLATE + titles if n not in _GENERIC and len(n) > 3}
    return sorted(names, key=len, reverse=True)


_NT_RE = None


def keep_names(doc):
    """Wrap names in page text (never in tags, attributes, scripts or the title) with translate="no"."""
    global _NT_RE
    if _NT_RE is None:
        _NT_RE = re.compile('|'.join(re.escape(n) for n in _names()))
    out, skip = [], 0
    for part in re.split(r'(<[^>]+>)', doc):
        if part.startswith('<'):
            tag = part[1:].split()[0].rstrip('>').lower() if len(part) > 1 else ''
            if tag in ('script', 'style', 'title', 'textarea', 'option', 'select'):
                skip += 1
            elif tag in ('/script', '/style', '/title', '/textarea', '/option', '/select'):
                skip = max(0, skip - 1)
            out.append(part)
        elif skip or not part.strip():
            out.append(part)
        else:
            out.append(_NT_RE.sub(lambda m: f'<span translate="no">{m.group(0)}</span>', part))
    return ''.join(out)


def external_new_tab(doc):
    """Links that leave the site open in a new tab, so the page stays open."""
    def fix(m):
        tag = m.group(0)
        if 'target=' in tag:
            return tag
        rel = '' if 'rel=' in tag else ' rel="noopener"'
        return tag[:-1] + f' target="_blank"{rel}>'
    return re.sub(r'<a\s[^>]*href="(?:https?:)?//[^"]*"[^>]*>', fix, doc)


def page(fname, title, desc, body, ld=None, og_img='img/hero.webp'):
    url = DOMAIN + '/' + ('' if fname == 'index.html' else fname)
    nav = ''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == fname else ""}>{t}</a></li>' for h, t in NAV)
    lds = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ''
    full_title = title if fname == 'index.html' else f'{title} | Yeison Buitrago Vargas'
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0b0809">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Yeison Buitrago Vargas">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/{og_img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Ancizar+Sans:ital,wght@0,300..700;1,400&family=Ancizar+Serif:ital,wght@0,300..600;1,300..600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css">
{lds}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="hdr">
  <div class="in">
    <a class="logo" href="index.html">Yeison Buitrago Vargas</a>
    <nav aria-label="Main">
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav-list" aria-label="Open menu"><span></span></button>
      <ul class="nav" id="nav-list">{nav}<li class="nav-soc">{icon_links(HEAD_SOC)}</li></ul>
    </nav>
    <div class="soc" aria-label="Social media">{icon_links(HEAD_SOC)}</div>
  </div>
</header>
<main id="main">
{body}
</main>
<footer>
  <div class="wrap">
    <div class="fgrid">
      <div><a class="logo" href="index.html">Yeison Buitrago Vargas</a>{next_concert()}<div class="fsoc">{icon_links(ALL_SOC)}</div></div>
      <div><h4>Explore</h4><ul>{''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV[:1] + [('arrangements.html', 'Arrangements')] + NAV[1:])}</ul></div>
      <div><h4>Contact</h4><p class="fcta">Commissions, performances and score requests.</p><a class="link" href="contact.html">Get in touch {ARROW}</a></div>
    </div>
    <div class="legal"><span>© 2026 Yeison Buitrago Vargas. All rights reserved.</span><a href="#main">Back to top ↑</a></div>
  </div>
</footer>
<script src="assets/site.js" defer></script>
</body>
</html>
'''
    with open(os.path.join(OUT, fname), 'w', encoding='utf-8') as f:
        f.write(external_new_tab(keep_names(doc)))


# Cimarrones section style. 'still' = wine glow, nothing moving (current).
# 'marquee' = ribbon of tour cities above it (option B).
# 'aurora' = the original moving wine light. Other designs (map, pinned title,
# tickets) are kept in _variants/cimarrones-muestras.html.
TOUR_STYLE = 'still'


TOUR_CITIES = ['Dortmund', 'Köln', 'Wien', 'Hamburg', 'Düsseldorf', 'Freiburg',
               'Frankfurt', 'Zürich', 'Paris', 'Madrid', 'Barcelona']


def marquee():
    run = ''.join(f'<span{" class=\"vie\"" if c == "Wien" else ""}>{c}</span><i>·</i>' for c in TOUR_CITIES)
    return f'<div class="marq" aria-hidden="true"><div class="row">{run}{run}</div></div>'


def tour_block(h='h2', kicker='European tour 2027', show_count=True):
    rows = ''.join(f'<li{" class=\"home\"" if "Wiener" in hall else ""}><time datetime="{d}">{dd}</time><span class="hall">{e(hall)}</span><span class="city">{c}</span></li>' for d, dd, hall, c in TOUR)
    count = '<div class="count"><b data-until="2027-02-19">76</b><span>days to the premiere in Dortmund</span></div>' if show_count else ''
    if TOUR_STYLE == 'aurora':
        cls, deco, top = 'aurora-band', '<div class="aurora" aria-hidden="true"><i></i><i></i><i></i><i></i></div>', ''
    elif TOUR_STYLE == 'marquee':
        cls, deco, top = 'marq-band', '', marquee()
    else:  # 'still': same wine glow, no moving parts
        cls, deco, top = 'still-band', '', ''
    return f'''<section class="band {cls} tour" id="tour" aria-labelledby="tour-h">
  {top}{deco}
  <div class="wrap grid">
    <div>
      <p class="kicker" style="color:#f6c9d1">{kicker}</p>
      <{h} id="tour-h">Cimarrones</{h}>
      <p class="forces">Overture for symphony orchestra, 2026</p>
      <p class="desc">{e(CIM_DESC)}</p>
      <p class="credit">{e(CIM_CREDIT)}</p>
      {count}
    </div>
    <div>
      <p class="dates yr">Filarmónica Joven de Colombia, February and March 2027</p>
      <ol class="dates">{rows}</ol>
    </div>
  </div>
</section>'''


def track(title, forces, key, lst=False):
    lattr = ' data-list' if lst else ''
    return f'''<article class="track"><h3>{e(title)}</h3><p>{e(forces)}</p>
  <button class="play" type="button" data-sc="{SC[key]}"{lattr}><span class="dot">{PLAY}</span><span>Play recording<small>Opens the SoundCloud player</small></span></button>
  <div class="embed"></div></article>'''


PAUSE_I = '<svg class="pause" width="18" height="18" viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path d="M7 5h3.5v14H7zM13.5 5H17v14h-3.5z"/></svg>'

def wrow(i, title, forces, key, lst=False):
    """A recording that plays on its own waveform (SoundCloud widget, loaded on the first press)."""
    lattr = ' data-list' if lst else ''
    return f'''<li class="trk" data-track="{SC[key]}"{lattr}>
  <button class="dot" type="button" aria-label="Play {e(title)}" data-label="{e(title)}"><svg class="play-i" width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>{PAUSE_I}<span class="spin" aria-hidden="true"></span></button>
  <div class="ti"><span class="tt">{e(title)}</span><span class="ff" data-ff="{e(forces)}">{e(forces)}</span></div>
  <div class="wave" data-seed="{e(title)}" role="slider" tabindex="-1" aria-label="Position in {e(title)}" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0" aria-valuetext="0:00"><i class="hov" aria-hidden="true"></i></div>
  <span class="tm" aria-hidden="true"><b>0:00</b><span></span><em>SoundCloud</em></span>
  <div class="embed" id="wv-{i}"></div></li>'''


def vid(yid, title, text, img=None):
    return f'''<article class="vid" id="v-{yid}"><div class="vbox"><button type="button" data-yt="{yid}" aria-label="Play video: {e(title)}"><img src="img/yt/{img or yid}.webp" alt="" loading="lazy" width="960" height="540"><span class="pb">{PLAY}</span><span class="note">Plays from YouTube</span></button></div>
  <h3>{e(title)}</h3><p>{e(text)}</p></article>'''


# ---------- HOME ----------
home_ld = {"@context": "https://schema.org", "@type": "Person", "name": "Yeison Buitrago Vargas",
           "jobTitle": ["Composer", "Conductor", "Educator"], "url": DOMAIN, "image": DOMAIN + "/img/portrait.webp",
           "homeLocation": {"@type": "Place", "name": "Vienna, Austria"}, "nationality": "Colombian",
           "alumniOf": ["University of Music and Performing Arts Vienna", "National University of Colombia"],
           "sameAs": [u for u, _, _ in SOCIAL]}
home = f'''<section class="hero" aria-labelledby="hero-h">
  <img src="img/hero.webp" alt="An orchestra on stage under a large projection of flames, in a concert hall lit in deep blue" fetchpriority="high" width="1920" height="1440">
  <div class="wrap" data-enter>
    <h1 id="hero-h">Yeison Buitrago Vargas</h1>
    <p class="role">Composer · Conductor · Educator</p>
    <p class="sub">Music for orchestra, ensembles, voices and live electronics, where texture, energy and the rhythms and colours of Latin America meet the concert hall.</p>
    <div class="acts"><a class="btn primary" href="#listen">Listen now <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 5v14M6 13l6 6 6-6"/></svg></a></div>
    <a class="next" href="#tour"><b>On tour 2027</b><span>Cimarrones with the Filarmónica Joven de Colombia: 11 concerts, Dortmund to Barcelona</span></a>
  </div>
</section>
{tour_block()}
<section class="band glow" id="listen" aria-labelledby="listen-h">
  <div class="wrap">
    <p class="kicker">Recordings</p>
    <h2 id="listen-h">Listen now</h2>
    <p class="lede">Five recordings to start with. Press a title to play it here.</p>
    <ol class="wlist">
      {wrow(0, 'Das grüne Wunder', 'For orchestra · Live at the Konzerthaus, Vienna', 'dgw')}
      {wrow(1, 'Memoria del Extravío', 'For ensemble · Recorded in Düsseldorf', 'extravio')}
      {wrow(2, 'Inaudita Tempora', 'For ensemble · Live at the Joseph Haydn Saal, Vienna', 'inaudita')}
      {wrow(3, 'Impromptu', 'For solo marimba · Recorded in Bogotá D.C.', 'marimba')}
      {wrow(4, 'Die Hyaden', 'For 12 violins · Live at the Klangtheater, mdw Vienna', 'hyaden')}
    </ol>
    <p style="margin-top:30px"><a class="link" href="works.html">See all works {ARROW}</a></p>
  </div>
</section>
<section class="band" aria-labelledby="explore-h">
  <div class="wrap">
    <p class="kicker">Explore</p>
    <h2 id="explore-h">Music, stage and image</h2>
    <div class="tiles" style="margin-top:44px">
      <a class="tile" href="works.html"><img src="img/a3.webp" alt="Yeison Buitrago Vargas conducting a string orchestra in rehearsal, seen from above" loading="lazy" style="object-position:72% 50%"><span class="arr">{ARROW}</span><div class="t"><h3>Concert music</h3><p>Catalogue, recordings and videos</p></div></a>
      <a class="tile" href="live.html"><img src="img/a15.webp" alt="Performers taking a bow in front of a colourful video projection" loading="lazy"><span class="arr">{ARROW}</span><div class="t"><h3>Live performances and projects</h3><p>Premieres and new concert formats</p></div></a>
      <a class="tile" href="photos.html"><img src="img/a2.webp" alt="An ensemble with piano performing under a projection screen" loading="lazy"><span class="arr">{ARROW}</span><div class="t"><h3>Photos</h3><p>On stage, in rehearsal, in the studio</p></div></a>
    </div>
  </div>
</section>
<section class="band glow" aria-labelledby="about-h">
  <div class="wrap bio mid">
    <div class="pic"><img src="img/portrait.webp" alt="Portrait of Yeison Buitrago Vargas" loading="lazy" width="1200" height="1800"></div>
    <div class="txt">
      <p class="kicker">About</p>
      <h2 id="about-h" style="margin-bottom:26px">Texture, energy and the stories behind the music</h2>
      <p>Yeison Buitrago is a Colombian composer, conductor, and music educator based in Vienna. His catalogue spans orchestral, chamber, and ensemble music as well as works with live electronics, music for film, and multimedia projects.</p>
      <p>His music has been performed in nine countries across Europe and the Americas. Recent recognitions include the KlangBildKlang competition, with a premiere at the Wiener Konzerthaus (2024), Austria's Start-Stipendium für Musik (2025) and the National Composition Prize of the Orquesta Sinfónica Nacional de Colombia (2023).</p>
      <p style="margin-top:26px"><a class="link" href="bio.html">Read the full biography {ARROW}</a></p>
    </div>
  </div>
</section>
<section class="band close" aria-labelledby="close-h">
  <div class="wrap">
    <h2 id="close-h">Commissions, performances and score requests</h2>
    <p class="lede">For new works, programming a piece or perusal scores, write and I will reply personally.</p>
    <div class="acts"><a class="btn primary" href="contact.html">Get in touch {ARROW}</a></div>
  </div>
</section>'''
page('index.html', 'Yeison Buitrago Vargas, composer, conductor and educator',
     'Colombian composer, conductor and educator based in Vienna. Cimarrones, a new overture, tours Europe with the Filarmónica Joven de Colombia in 2027.',
     home, home_ld)

# ---------- WORKS ----------
# Full catalogue, taken from the catalogue PDF (_data/catalogue.json).
CAT = json.load(open(os.path.join(OUT, '_data', 'catalogue.json'), encoding='utf-8'))
CATS = [('orch', 'Orchestra', 'Orchestral works'), ('chamber', 'Chamber', 'Chamber music'),
        ('band', 'Band', 'Music for band'), ('vocal', 'Vocal and choral', 'Vocal and choral music'),
        ('electro', 'Electroacoustic and multimedia', 'Electroacoustic and multimedia')]
CAT_PDF = 'catalogue/Catalogue_of_works_Yeison_Buitrago.pdf'
EXT = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>'
EYE = '<svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>'


def yt_id(u):
    import urllib.parse as up
    q = up.urlparse(u)
    vid = up.parse_qs(q.query).get('v', [''])[0] if 'youtube.com' in q.netloc else q.path.strip('/')
    t = up.parse_qs(q.query).get('t', [''])[0]
    return vid, t


def embed_url(u):
    """Player address for videos hosted outside YouTube, so they play inside the page."""
    import urllib.parse as up
    m = re.search(r'drive\.google\.com/file/d/([\w-]+)', u)
    if m:
        return f'https://drive.google.com/file/d/{m.group(1)}/preview'
    if 'adobe.io' in u and '/embed' in u:
        return u
    if 'facebook.com' in u and '/videos/' in u:
        return 'https://www.facebook.com/plugins/video.php?show_text=false&href=' + up.quote(u, safe='')
    return ''


def work_actions(w, i):
    acts = []
    for k, l in enumerate(w['links']):
        u = l['u']
        if l['k'] == 'audio':
            if 'api.soundcloud.com' in u or u.startswith('https://soundcloud.com/'):
                acts.append(f'<button class="mini" type="button" data-sc="{e(u)}" data-target="slot-{i}" aria-expanded="false"{" data-list" if l.get("list") else ""}>{PLAY_S} Listen</button>')
            else:
                acts.append(f'<a class="mini" href="{e(u)}" rel="noopener" target="_blank">Listen {EXT}</a>')
        elif l['k'] == 'video':
            if 'youtube.com' in u or 'youtu.be' in u:
                vid, t = yt_id(u)
                acts.append(f'<button class="mini" type="button" data-ytslot="{vid}" data-start="{e(t)}" data-target="slot-{i}" aria-expanded="false" aria-label="Watch {e(w["title"])}">{EYE} Watch</button>')
            elif embed_url(u):
                acts.append(f'<button class="mini" type="button" data-frame="{e(embed_url(u))}" data-target="slot-{i}" aria-expanded="false" aria-label="Watch {e(w["title"])}">{EYE} Watch</button>')
            else:
                acts.append(f'<a class="mini" href="{e(u)}" rel="noopener" target="_blank">Watch {EXT}</a>')
        elif l['k'] == 'score' and w['score_public']:
            acts.append(f'<a class="mini" href="{e(u)}" rel="noopener" target="_blank">Score {EXT}</a>')
    if w['title'] == 'Cimarrones':
        acts.append(f'<a class="mini" href="events.html">Tour dates {ARROW}</a>')
    elif w['cat'] != 'arr' and not (w['score_public'] and any(l['k'] == 'score' for l in w['links'])):
        acts.append(f'<a class="req" href="contact.html?work={up_quote(w["title"])}">Request score</a>')
    return ''.join(acts)


def up_quote(t):
    import urllib.parse as up
    return e(up.quote(t))


def work_li(w, i):
    meta = ' · '.join(x for x in [w['forces'], w['dur']] if x)
    notes = ''.join(f'<li>{e(n)}</li>' for n in w['notes'])
    feat = bool(w['desc'])
    body = (f'<p class="ins">{e(w["instr"])}</p>' if w['instr'] and feat else '') + \
           (f'<ul class="notes">{notes}</ul>' if notes else '') + \
           (f'<ul class="perf">{"".join(f"<li><b>{e(k)}</b>{e(t)}</li>" for k, t in w.get("perf", []))}</ul>' if w.get('perf') else '') + \
           (f'<p class="d">{e(w["desc"])}</p>' if feat else '')
    return f'''<li class="{"feat" if feat else "cmp"}"><div class="hd"><h3><em>{e(w["title"])}</em> <span class="yr">{e(w["year"])}</span></h3><p class="f">{e(meta)}</p></div>
  <div class="bd">{body}</div><div class="acts2">{work_actions(w, i)}</div><div class="slot embed" id="slot-{i}"></div></li>'''


def catalogue(keys):
    out, n = [], 0
    for key, short, long in keys:
        ws = [w for w in CAT if w['cat'] == key]
        items = ''
        for w in ws:
            items += work_li(w, f'{key}-{n}'); n += 1
        out.append(f'<section class="catgrp" data-grp="{key}" aria-labelledby="g-{key}"><h3 class="gh" id="g-{key}">{long} <span>{len(ws)}</span></h3><ul class="cat">{items}</ul></section>')
    return ''.join(out)


n_works = sum(1 for w in CAT if w['cat'] != 'arr')
chips = f'<button class="chip" type="button" data-f="all" aria-pressed="true">All works <span>{n_works}</span></button>' + \
        ''.join(f'<button class="chip" type="button" data-f="{k}" aria-pressed="false">{s} <span>{sum(1 for w in CAT if w["cat"] == k)}</span></button>' for k, s, _ in CATS)
n_arr = sum(1 for w in CAT if w['cat'] == 'arr')

works = f'''<section class="phero" aria-labelledby="w-h">
  <img src="img/a3.webp" alt="" width="1200" height="800">
  <div class="wrap" data-enter>
    <p class="kicker">Concert music</p>
    <h1 id="w-h">Works</h1>
    <p class="lede">Orchestral, chamber, band, vocal and electroacoustic music, with recordings, videos and scores.</p>
  </div>
</section>
<section class="band" aria-labelledby="cat-h">
  <div class="wrap">
    <div class="cathead">
      <h2 id="cat-h">Catalogue</h2>
      <a class="btn ghost" href="{CAT_PDF}" download>Download the catalogue (PDF) <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v12M6 11l6 6 6-6M5 20h14"/></svg></a>
    </div>
    <p class="lede" style="margin:0 0 30px">{n_works} works from 2010 to today. Press Listen or Watch to play a recording here. Perusal scores of the other works are sent on request.</p>
    <div class="filters" role="group" aria-label="Filter works">{chips}</div>
    {catalogue(CATS)}
    <a class="arrcard" href="arrangements.html"><span><b>Arrangements</b><span>{n_arr} arrangements for band and chamber ensembles, three of them winners of Best Arrangement at Colombia's National Band Competition.</span></span>{ARROW}</a>
  </div>
</section>
<section class="band glow" aria-labelledby="vid-h">
  <div class="wrap">
    <p class="kicker">Concert videos</p>
    <h2 id="vid-h">Watch</h2>
    <div class="vids" style="margin-top:44px">
      {vid('sFlo7YuvIF8', 'Memorias de los espíritus del agua', 'Ehrphilharmonie Wien, Ehrbar Saal, 2026')}
      {vid('mZysn36KGlA', 'Das grüne Wunder', 'For orchestra, Wiener Konzerthaus')}
      {vid('66taEZgO-TY', 'Inaudita Tempora', 'Joseph Haydn Saal, Vienna, 2025')}
      {vid('h-Kncfiw7ho', 'Die Hyaden', 'Live audio with scrolling score. Ensemble Konstellationen')}
      {vid('FP4L63chdyY', 'Amazonía Sonora', 'Live at aNOther Festival, Klangtheater, mdw Vienna')}
      {vid('W318MInAsiA', 'Im Stillen Suchen', 'Second movement')}
      {vid('vFrbo3OHrfU', 'Memoria del Extravío', 'Robert Schumann Hochschule Düsseldorf')}
      {vid('4IAwv5u4Vc0', 'Vislumbrando la Llanura', 'Auditorio Fabio Lozano, Bogotá')}
      {vid('-bx35iN0rEw', 'Scrollapse', 'Piano automaton, live video and electronics. ZHdK Zurich, 2026')}
    </div>
  </div>
</section>'''
page('works.html', 'Works', 'Complete catalogue of works by Yeison Buitrago Vargas: orchestral, band, chamber, vocal and electroacoustic music, with recordings, videos and scores.', works, og_img='img/a3.webp')

arr_body = f'''<section class="band glow" style="padding-top:clamp(130px,14vw,180px)" aria-labelledby="a-h">
  <div class="wrap">
    <p class="kicker"><a href="works.html" style="text-decoration:none">Works</a> / Arrangements</p>
    <h1 id="a-h" style="font-size:clamp(46px,6vw,84px)">Arrangements</h1>
    <p class="lede" style="margin-bottom:40px">Arrangements of Colombian and Latin American music for symphonic band, children's band and chamber ensembles. Three of them won Best Arrangement at Colombia's National Band Competition.</p>
    {catalogue([('arr', 'Arrangements', 'Arrangements')])}
    <p style="margin-top:34px"><a class="link" href="works.html">Back to the catalogue of works {ARROW}</a></p>
  </div>
</section>'''
page('arrangements.html', 'Arrangements', 'Arrangements by Yeison Buitrago Vargas for symphonic band, children\'s band and chamber ensembles, including three Best Arrangement winners at Colombia\'s National Band Competition.', arr_body, og_img='img/a3.webp')

# ---------- LIVE ----------
def row(media, meta, title, text, acts=''):
    return f'<article class="row"><div class="media">{media}</div><div class="tx"><p class="meta">{meta}</p><h2 style="font-size:clamp(32px,3.8vw,48px)">{e(title)}</h2><p>{e(text)}</p>{acts}</div></article>'

def vbox(yid, title):
    return f'<div class="vbox"><button type="button" data-yt="{yid}" aria-label="Play video: {e(title)}"><img src="img/yt/{yid}.webp" alt="" loading="lazy" width="960" height="540"><span class="pb">{PLAY}</span><span class="note">Plays from YouTube</span></button></div>'

def listen_btn(key, lst=False):
    return f'<div class="acts"><button class="btn ghost" type="button" data-sc="{SC[key]}" data-target="ls-{key}" aria-expanded="false"{" data-list" if lst else ""}>{PLAY_S} Listen to the recording</button></div><div class="embed" id="ls-{key}"></div>'

live = f'''<section class="phero" aria-labelledby="l-h">
  <img src="img/a15.webp" alt="" width="1200" height="900">
  <div class="wrap" data-enter>
    <p class="kicker">Stage</p>
    <h1 id="l-h">Live performances and projects</h1>
    <p class="lede">Premieres, festival projects and new concert formats that bring together music, visuals, space and theatre.</p>
  </div>
</section>
<section class="band" aria-label="Projects">
  <div class="wrap rows">
    {row(vbox('FP4L63chdyY', 'Amazonía Sonora'), 'aNOther Festival, Vienna, March 2026', 'Amazonía Sonora', 'A live performance at the Klangtheater of the University of Music and Performing Arts Vienna.')}
    {row(vbox('mZysn36KGlA', 'Das grüne Wunder'), 'Wiener Konzerthaus, June 2024', 'Das grüne Wunder', 'Premiered at the Wiener Konzerthaus and taken on a national tour of Colombia in August 2026 by the Youth Philharmonic of Colombia under Paolo Bortolameolli.', listen_btn('dgw'))}
    {row(vbox('sFlo7YuvIF8', 'Memorias de los espíritus del agua'), 'Ehrbar Saal, Vienna, April 2026', 'Memorias de los espíritus del agua', 'Erinnerungen der Wassergeister, for chamber orchestra and choir, on texts by Wiñay Mallki (Fredy Chikangana) from Espíritu de pájaro en pozos del ensueño. Ehrphilharmonie Wien, conducted by Andrea Götsch.')}
    {row(vbox('-bx35iN0rEw', 'Scrollapse'), 'ZHdK Zurich, May 2026', 'Scrollapse', 'A piece for piano automaton, live video and live electronics, conceived and composed with Doina-Cezara Procopciuc and premiered at the Zürcher Hochschule der Künste.')}
    {row(vbox('66taEZgO-TY', 'Inaudita Tempora'), 'Joseph Haydn Saal, Vienna, January 2025', 'Inaudita Tempora', 'A live performance at the University of Music and Performing Arts Vienna.', listen_btn('inaudita'))}
    {row(vbox('vFrbo3OHrfU', 'Memoria del Extravío'), 'Düsseldorf, Germany', 'Memoria del Extravío', 'Performed at the Robert Schumann Hochschule Düsseldorf.')}
    {row(vbox('4IAwv5u4Vc0', 'Vislumbrando la Llanura'), 'Bogotá, Colombia', 'Vislumbrando la Llanura', 'Performed at the Auditorio Fabio Lozano in Bogotá.')}
  </div>
</section>
<section class="band glow close" aria-labelledby="lc-h">
  <div class="wrap">
    <h2 id="lc-h">Bring a project to your stage</h2>
    <p class="lede">Concerts that combine music, video, space and theatre, planned with your venue and ensemble.</p>
    <div class="acts"><a class="btn primary" href="contact.html">Start a conversation {ARROW}</a><a class="btn ghost" href="photos.html">See the photos</a></div>
  </div>
</section>'''
page('live.html', 'Live performances and projects', 'Premieres, festival projects and new concert formats by composer Yeison Buitrago Vargas, from Vienna to Zurich, Düsseldorf and Bogotá.', live, og_img='img/a15.webp')

# ---------- PHOTOS ----------
PHOTOS = [('hero', 'An orchestra under a projection of flames, in a hall lit in blue', 1920, 1440),
          ('a9', 'An orchestra in a hall lit in blue, with abstract graphics projected above', 1200, 675),
          ('a2', 'An ensemble with piano performing under a projection screen', 1200, 900),
          ('a12', 'An orchestra rehearsal, with the score of Das grüne Wunder on a music stand', 1200, 675),
          ('a3', 'Rehearsal with a string orchestra, seen from above', 1200, 800),
          ('a4', 'Portrait of Yeison Buitrago Vargas against a dark background', 1200, 1679),
          ('a15', 'Performers taking a bow in front of a colourful video projection', 1200, 900),
          ('a5', 'An ensemble on a dark stage in front of a glowing projection', 1123, 1124),
          ('a16', 'Two performers at a DJ table during a staged concert', 1200, 800),
          ('a14', 'A performer at a decorated table on a dark stage', 1200, 800),
          ('a7', 'Musicians posing with their instruments on stage', 1200, 1200),
          ('a10', 'Group photo in a concert hall lit in blue', 1200, 900),
          ('a11', 'Rehearsal with a youth orchestra in a colonial courtyard', 1200, 900),
          ('a13', 'A chamber ensemble with piano in a wood-panelled studio', 1200, 568),
          ('a6', 'An ensemble acknowledging applause in a recital hall', 1200, 900),
          ('a1', 'A violin and piano duo on a concert stage', 1200, 674),
          ('cover1', 'At the mixing console during a recording session', 1400, 1050)]
gal = ''.join(f'<button type="button" aria-label="Enlarge photo: {e(a)}"><img src="img/{f}.webp" alt="{e(a)}" width="{w}" height="{h}" loading="{"eager" if i < 4 else "lazy"}"></button>' for i, (f, a, w, h) in enumerate(PHOTOS))
photos = f'''<section class="phero" aria-labelledby="p-h">
  <img src="img/a2.webp" alt="" width="1200" height="900">
  <div class="wrap" data-enter>
    <p class="kicker">Gallery</p>
    <h1 id="p-h">Photos</h1>
    <p class="lede">On stage, in rehearsal and in the studio, from Vienna to Bogotá. Select a photo to see it larger.</p>
  </div>
</section>
<section class="band" aria-label="Photo gallery">
  <div class="wrap gal">{gal}</div>
</section>
<dialog class="lb" aria-label="Photo viewer">
  <div class="stage"><img src="" alt=""></div>
  <button class="x" type="button" aria-label="Close"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
  <button class="pv" type="button" aria-label="Previous photo"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg></button>
  <button class="nx" type="button" aria-label="Next photo"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg></button>
  <p class="n"></p>
</dialog>'''
page('photos.html', 'Photos', 'Photographs of Yeison Buitrago Vargas and his music on stage, in rehearsal and in the studio.', photos, og_img='img/a2.webp')

# ---------- EVENTS ----------
PAST = [('6–13 Aug', 'Colombia', 'National tour', 'Colisionantes: Das grüne Wunder',
         "Youth Philharmonic of Colombia, conducted by Paolo Bortolameolli, with Mahler's Symphony No. 5. Teatro Municipal Enrique Buenaventura, Cali; Teatro Municipal Santiago Londoño, Pereira; Teatro Los Fundadores, Manizales; Teatro Metropolitano José Gutiérrez Gómez, Medellín; Teatro Mayor Julio Mario Santo Domingo, Bogotá.",
         [('Press', 'https://www.publimetro.co/cultura/2026/08/05/filarmonica-joven-de-colombia-llevara-la-gira-colisionantes-a-cinco-ciudades-con-musica-y-bienestar-emocional/')]),
        ('16 Jul', 'Medellín', 'Festival MedeSax', 'Obertura Concertante', 'EAFIT Symphony Orchestra, conducted by Daniel Ruda Blanco. Universidad de Antioquia.', []),
        ('8 May', 'Vienna', 'Premiere, Suena Festival', 'Die Hyaden', 'Ensemble Konstellationen, conducted by Jaime Wolfson. Klangtheater, mdw.', [('Festival', 'https://www.suenafestival.com/programa-2026')]),
        ('8 May', 'Zurich', 'Premiere', 'Scrollapse', 'Piano automaton, live video and live electronics, with Doina-Cezara Procopciuc. ZHdK.', []),
        ('19 Apr', 'Vienna', 'Premiere', 'Memorias de los espíritus del agua', 'Ehrphilharmonie Wien, conducted by Andrea Götsch. Ehrbar Saal.', [('Programme', 'https://ehrbarsaal.at/en/konzerte/ehrphilharmonie-wien-chopin-vargas-schubert/')]),
        ('14 Mar', 'Vienna', 'aNOther Festival', 'Amazonía Sonora', 'Klangtheater, University of Music and Performing Arts Vienna.', [('Festival', 'https://www.anotherfestival.org')])]
past = ''.join(f'''<li><time>{d}<small>{e(w)}</small></time><div><span class="tag">{e(tag)}</span><h3>{e(t)}</h3><p>{e(x)}</p></div><div>{"".join(f'<a class="link" href="{u}" rel="noopener">{n}</a>' for n, u in L)}</div></li>''' for d, w, tag, t, x, L in PAST)
ev_ld = [{"@context": "https://schema.org", "@type": "MusicEvent", "name": "Cimarrones: Filarmónica Joven de Colombia, conducted by Andrés Orozco-Estrada",
          "startDate": d, "eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
          "location": {"@type": "Place", "name": hall, "address": {"@type": "PostalAddress", "addressCountry": c}},
          "performer": {"@type": "MusicGroup", "name": "Filarmónica Joven de Colombia"},
          "workPerformed": {"@type": "MusicComposition", "name": "Cimarrones", "composer": {"@type": "Person", "name": "Yeison Buitrago Vargas"}}}
         for d, _, hall, c in TOUR]
events = f'''<section class="phero" aria-labelledby="e-h">
  <img src="img/a9.webp" alt="" width="1200" height="675">
  <div class="wrap" data-enter>
    <p class="kicker">Concerts</p>
    <h1 id="e-h">Events</h1>
    <p class="lede">Next: Cimarrones on a European tour with the Filarmónica Joven de Colombia, 19 February to 4 March 2027.</p>
  </div>
</section>
{tour_block(kicker='Upcoming')}
<section class="band" aria-labelledby="past-h">
  <div class="wrap">
    <p class="kicker">2026 season</p>
    <h2 id="past-h" style="margin-bottom:36px">Recent premieres and concerts</h2>
    <ol class="past">{past}</ol>
  </div>
</section>'''
page('events.html', 'Events', 'Upcoming concerts: Cimarrones on tour with the Filarmónica Joven de Colombia in Dortmund, Cologne, Vienna, Hamburg, Paris, Madrid, Barcelona and more, February and March 2027.', events, ev_ld, og_img='img/a9.webp')

# ---------- BIO ----------
HIGHLIGHTS = [
    ('2027', 'Commission', 'Cimarrones',
     'For the Filarmónica Joven de Colombia and the Fundación Bolívar Davivienda. European tour with concerts at the Elbphilharmonie Hamburg, the Wiener Konzerthaus and the Philharmonie de Paris, among other venues.',
     ('events.html', 'See the tour dates')),
    ('2025', 'Grant', 'Start-Stipendium für Musik',
     'Awarded by the Austrian Federal Ministry for Arts and Culture.', None),
    ('2024', 'KlangBildKlang winner', 'Das grüne Wunder',
     'The prize was its premiere at the Wiener Konzerthaus. The Filarmónica Joven de Colombia later performed it on its 2026 Colisionantes tour.', None),
    ('2023', 'National Composition Prize', 'Obertura concertante',
     'Awarded by the Orquesta Sinfónica Nacional de Colombia. Set piece of the country\'s first National Conducting Competition.', None),
]
AWARDS = [
    ('2026', 'Selected', 'aNOther Festival, Vienna'),
    ('2025', 'Grant', 'Start-Stipendium für Musik, Austrian Federal Ministry for Arts and Culture'),
    ('2025', 'Winner', 'Planet Zauberflöte project competition, NEST Wien'),
    ('2024', 'Winner', 'KlangBildKlang competition. The prize: the premiere of Das grüne Wunder at the Wiener Konzerthaus'),
    ('2023', 'First prize', 'National Composition Prize, Orquesta Sinfónica Nacional de Colombia, for Obertura concertante'),
    ('2021', 'Prize', 'Bogotá Composition Prize'),
    ('2021', 'Prize', 'International composition competition, Franz Schubert Konservatorium, Vienna'),
    ('3×', 'Best Arrangement', 'National Band Competition, Colombia'),
    ('', 'Support', 'Ernst von Siemens Music Foundation'),
]
COUNTRIES = ['Austria', 'Germany', 'Switzerland', 'Spain', 'Hungary', 'Czech Republic', 'Argentina', 'Dominican Republic', 'Colombia']

hl = ''.join(f'''<article class="hl"><span class="yr">{y}</span><p class="what">{e(what)}</p><h3>{e(t)}</h3><p>{e(txt)}</p>{f'<a class="link" href="{l[0]}">{l[1]} {ARROW}</a>' if l else ''}</article>''' for y, what, t, txt, l in HIGHLIGHTS)
aw = ''.join(f'<li><span class="y">{e(y)}</span><span class="k">{e(k)}</span><span class="t">{e(t)}</span></li>' for y, k, t in AWARDS)
ctry = ''.join(f'<li>{c}</li>' for c in COUNTRIES)

bio = f'''<section class="band glow" style="padding-top:clamp(130px,14vw,180px)" aria-labelledby="b-h">
  <div class="wrap bio">
    <div class="pic"><img src="img/portrait.webp" alt="Portrait of Yeison Buitrago Vargas" width="1200" height="1800"></div>
    <div class="txt" data-enter>
      <p class="kicker">Biography</p>
      <h1 id="b-h" style="font-size:clamp(46px,6vw,84px);margin-bottom:30px">Yeison Buitrago Vargas</h1>
      <p class="big">Yeison Buitrago is a Colombian composer, conductor, and music educator based in Vienna.</p>
      <p>His catalogue spans orchestral, chamber, and ensemble music as well as works with live electronics, music for film, and multimedia projects. At the core of his writing are three recurring concerns: texture as musical substance, energy as a structural force, and the dialogue between music and extra-musical ideas, from nature and memory to history and social experience. Drawing on sources as diverse as spectromorphological thinking, the energetic conception of musical form, and the rhythms and colors of Latin American music, he builds a personal language in which acoustic and electronic sound, tradition and experimentation, meet on equal terms.</p>
      <p>As a conductor, he brings the same attention to color, gesture, and structure that shapes his writing.</p>
      <p>Alongside his concert work, Yeison explores electroacoustic and experimental music, approaching sound as a narrative and dramaturgical element. A recurring thread in his practice is the search for new concert formats: projects that bring together music, visuals, space, and theatrical elements to create performances that are accessible and engaging for diverse audiences.</p>
      <p>Teaching has been part of his path from the start. Before moving to Vienna, he taught music in Colombia, and music education remains an essential part of how he understands his role as a musician.</p>
      <p>Yeison holds a Master's degree (Mag. art.) in Composition and Music Theory from the University of Music and Performing Arts Vienna (mdw) and a Bachelor's degree in Composition (summa cum laude) from the National University of Colombia. At mdw, he works as a student assistant and project manager, organizing recording sessions and concerts and contributing to artistic production.</p>
      <p>His work is driven by a commitment to creating meaningful musical experiences that connect tradition and experimentation, and resonate with audiences in and beyond the concert hall.</p>
    </div>
  </div>
</section>
<section class="band hl-band" aria-labelledby="hl-h">
  <div class="wrap">
    <p class="kicker">Highlights</p>
    <h2 id="hl-h">Recent milestones</h2>
    <div class="hls">{hl}</div>
  </div>
</section>
<section class="band" aria-labelledby="aw-h">
  <div class="wrap aw-grid">
    <div>
      <p class="kicker">Recognition</p>
      <h2 id="aw-h">Awards, grants and selections</h2>
    </div>
    <ol class="awards">{aw}</ol>
  </div>
</section>
<section class="band strip" aria-labelledby="pf-h">
  <div class="wrap strip-grid">
    <div>
      <h2 id="pf-h" class="sm">Performed in nine countries</h2>
      <ul class="ctry">{ctry}</ul>
    </div>
    <div>
      <h2 class="sm">Education</h2>
      <div class="facts">
        <div><b>Mag. art. Composition and Music Theory</b><span>University of Music and Performing Arts Vienna (mdw)</span></div>
        <div><b>Bachelor in Composition, summa cum laude</b><span>National University of Colombia</span></div>
      </div>
    </div>
  </div>
</section>
<section class="band close" aria-labelledby="bc-h">
  <div class="wrap">
    <h2 id="bc-h">Press, programmes and score requests</h2>
    <p class="lede">For a short biography, photographs in print quality or perusal scores, send a message.</p>
    <div class="acts"><a class="btn primary" href="contact.html">Contact {ARROW}</a></div>
  </div>
</section>'''
page('bio.html', 'Biography', 'Biography of Yeison Buitrago Vargas, Colombian composer, conductor and music educator based in Vienna, graduate of mdw Vienna and the National University of Colombia.', bio, og_img='img/portrait.webp')

# ---------- CONTACT ----------
soc = ''.join(f'<li><a href="{u}" rel="noopener" style="--c:{BRAND[n][1]}"><span class="sn">{icon(n, 22)}{n}</span> <span>{h}</span></a></li>' for u, n, h in SOCIAL)
contact = f'''<section class="band glow" style="padding-top:clamp(130px,14vw,180px)" aria-labelledby="c-h">
  <div class="wrap split">
    <div data-enter>
      <p class="kicker">Contact</p>
      <h1 id="c-h" style="font-size:clamp(46px,6vw,84px)">Let's talk about music</h1>
      <p class="lede">Commissions, performances, collaborations, press and perusal scores. I reply personally, usually within a few days.</p>
      <ul class="social">{soc}</ul>
    </div>
    <form id="contact-form" name="contact" method="POST" action="/contact.html?sent=1" data-netlify="true" netlify-honeypot="bot-field" data-endpoint="/" novalidate>
      <input type="hidden" name="form-name" value="contact">
      <p hidden><label>Leave this empty<input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
      <label for="c-name">Name<input id="c-name" name="name" autocomplete="name" required><span class="err" id="c-name-err" aria-live="polite"></span></label>
      <label for="c-email">Email address<input id="c-email" name="email" type="email" autocomplete="email" required><span class="err" id="c-email-err" aria-live="polite"></span></label>
      <label for="c-topic">Topic<select id="c-topic" name="topic"><option>Commission</option><option>Performance of a work</option><option>Score request</option><option>Press</option><option>Something else</option></select></label>
      <label for="c-msg">Message<textarea id="c-msg" name="message" required></textarea><span class="err" id="c-msg-err" aria-live="polite"></span></label>
      <button class="btn primary" type="submit" style="justify-self:start">Send message {ARROW}</button>
      <p class="status" id="form-status" role="status"></p>
    </form>
  </div>
</section>'''
page('contact.html', 'Contact', 'Contact Yeison Buitrago Vargas for commissions, performances, collaborations, press and perusal scores.', contact)

# ---------- SEO files ----------
with open(os.path.join(OUT, 'sitemap.xml'), 'w') as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
            ''.join(f'  <url><loc>{DOMAIN}/{"" if p == "index.html" else p}</loc></url>\n' for p in ['index.html'] + [h for h, _ in NAV] + ['arrangements.html']) + '</urlset>\n')
with open(os.path.join(OUT, 'robots.txt'), 'w') as f:
    f.write(f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n')
print('built', sorted(os.listdir(OUT)))
