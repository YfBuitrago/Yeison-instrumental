import json, html, os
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

FAVICON = "data:image/svg+xml," + "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Cdefs%3E%3ClinearGradient id='g' x1='0' y1='0' x2='1' y2='1'%3E%3Cstop offset='0' stop-color='%238e1b2e'/%3E%3Cstop offset='1' stop-color='%232a0610'/%3E%3C/linearGradient%3E%3C/defs%3E%3Crect width='64' height='64' rx='14' fill='url(%23g)'/%3E%3Ctext x='32' y='44' font-family='Georgia,serif' font-size='34' text-anchor='middle' fill='%23f3ece4'%3EYB%3C/text%3E%3C/svg%3E"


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
      <ul class="nav" id="nav-list">{nav}</ul>
    </nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer>
  <div class="wrap">
    <div class="fgrid">
      <div><a class="logo" href="index.html">Yeison Buitrago Vargas</a><p>Colombian composer and conductor based in Vienna. Concert music for orchestra, ensembles, voices and live electronics.</p></div>
      <div><h4>Explore</h4><ul>{''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul></div>
      <div><h4>Listen and follow</h4><ul>{''.join(f'<li><a href="{u}" rel="noopener">{n}</a></li>' for u, n, _ in SOCIAL)}</ul></div>
    </div>
    <div class="legal"><span>© 2026 Yeison Buitrago Vargas</span><a href="#main">Back to top</a></div>
  </div>
</footer>
<script src="assets/site.js" defer></script>
</body>
</html>
'''
    with open(os.path.join(OUT, fname), 'w', encoding='utf-8') as f:
        f.write(doc)


def tour_block(h='h2', kicker='European tour 2027', show_count=True):
    rows = ''.join(f'<li{" class=\"home\"" if "Wiener" in hall else ""}><time datetime="{d}">{dd}</time><span class="hall">{e(hall)}</span><span class="city">{c}</span></li>' for d, dd, hall, c in TOUR)
    count = '<div class="count"><b data-until="2027-02-19">76</b><span>days to the premiere in Dortmund</span></div>' if show_count else ''
    return f'''<section class="band aurora-band tour" id="tour" aria-labelledby="tour-h">
  <div class="aurora" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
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
    lattr = ' data-list' if lst else ''
    return f'''<li><button class="wrow" type="button" data-sc="{SC[key]}" data-target="wv-{i}" aria-expanded="false"{lattr}>
  <span class="dot"><svg class="play-i" width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>{PAUSE_I}</span>
  <span><span class="tt">{e(title)}</span><span class="ff">{e(forces)}</span></span>
  <span class="wave" data-seed="{e(title)}" aria-hidden="true"></span>
  <span class="src">SoundCloud</span></button><div class="embed" id="wv-{i}"></div></li>'''


def vid(yid, title, text, img=None):
    return f'''<article class="vid" id="v-{yid}"><div class="vbox"><button type="button" data-yt="{yid}" aria-label="Play video: {e(title)}"><img src="img/yt/{img or yid}.webp" alt="" loading="lazy" width="960" height="540"><span class="pb">{PLAY}</span><span class="note">Plays from YouTube</span></button></div>
  <h3>{e(title)}</h3><p>{e(text)}</p></article>'''


# ---------- HOME ----------
home_ld = {"@context": "https://schema.org", "@type": "Person", "name": "Yeison Buitrago Vargas",
           "jobTitle": "Composer and conductor", "url": DOMAIN, "image": DOMAIN + "/img/portrait.webp",
           "homeLocation": {"@type": "Place", "name": "Vienna, Austria"}, "nationality": "Colombian",
           "alumniOf": ["University of Music and Performing Arts Vienna", "National University of Colombia"],
           "sameAs": [u for u, _, _ in SOCIAL]}
home = f'''<section class="hero" aria-labelledby="hero-h">
  <img src="img/hero.webp" alt="An orchestra on stage under a large projection of flames, in a concert hall lit in deep blue" fetchpriority="high" width="1920" height="1440">
  <div class="wrap" data-enter>
    <h1 id="hero-h">Yeison Buitrago Vargas</h1>
    <p class="role">Composer and conductor, Vienna</p>
    <p class="sub">Music for orchestra, ensembles, voices and live electronics, where texture, energy and the rhythms and colours of Latin America meet the concert hall.</p>
    <div class="acts"><a class="btn primary" href="works.html">Listen to the works {ARROW}</a><a class="btn ghost" href="#tour">See the 2027 tour</a></div>
    <a class="next" href="#tour"><b>On tour 2027</b><span>Cimarrones with the Filarmónica Joven de Colombia: 11 concerts, Dortmund to Barcelona</span></a>
  </div>
</section>
{tour_block()}
<section class="band glow" aria-labelledby="listen-h">
  <div class="wrap">
    <p class="kicker">Recordings</p>
    <h2 id="listen-h">Listen now</h2>
    <p class="lede">Five recordings to start with. Press a title to play it here.</p>
    <ol class="wlist">
      {wrow(0, 'Das grüne Wunder', 'For orchestra', 'dgw')}
      {wrow(1, 'Inaudita Tempora', 'Live at the Joseph Haydn Saal, Vienna', 'inaudita')}
      {wrow(2, 'Begegnungen mit dem Krieg', 'For saxophone quartet', 'begeg', True)}
      {wrow(3, 'Memoria del Extravío', 'Live in Düsseldorf', 'extravio')}
      {wrow(4, 'Das Haus und das Feuer', 'For recitation and ensemble', 'haus')}
    </ol>
    <p style="margin-top:30px"><a class="link" href="works.html">See all works {ARROW}</a></p>
  </div>
</section>
<section class="band" aria-labelledby="explore-h">
  <div class="wrap">
    <p class="kicker">Explore</p>
    <h2 id="explore-h">Music, stage and image</h2>
    <div class="tiles" style="margin-top:44px">
      <a class="tile" href="works.html"><img src="img/a3.webp" alt="A string orchestra in rehearsal, seen from above" loading="lazy"><span class="arr">{ARROW}</span><div class="t"><h3>Concert music</h3><p>Catalogue, recordings and videos</p></div></a>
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
      <p>His music has been performed in Austria, Germany, Spain, Argentina, the Dominican Republic, and Colombia, and has received multiple national and international awards.</p>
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
page('index.html', 'Yeison Buitrago Vargas, composer and conductor',
     'Colombian composer and conductor based in Vienna. Cimarrones, a new overture, tours Europe with the Filarmónica Joven de Colombia in 2027.',
     home, home_ld)

# ---------- WORKS ----------
WORKS = [
    dict(t='Cimarrones', new=True, f='Overture for symphony orchestra, 2026', cat='orch',
         p='Commissioned by the Filarmónica Joven de Colombia and Fundación Bolívar Davivienda. European tour, February and March 2027, conducted by Andrés Orozco-Estrada.', tour=True),
    dict(t='Das grüne Wunder', f='For orchestra', cat='orch', sc='dgw',
         p="Wiener Konzerthaus, June 2024. National tour of Colombia with the Youth Philharmonic of Colombia, conducted by Paolo Bortolameolli, August 2026."),
    dict(t='Obertura Concertante', f='Concert overture', cat='orch',
         p='EAFIT Symphony Orchestra, conducted by Daniel Ruda Blanco. Festival MedeSax, Medellín, July 2026.'),
    dict(t='Memorias de los espíritus del agua', f='For chamber orchestra and choir. Texts by Wiñay Mallki (Fredy Chikangana)', cat='orch voice', yt='sFlo7YuvIF8',
         p='Ehrphilharmonie Wien, conducted by Andrea Götsch. Premiere at the Ehrbar Saal, Vienna, 19 April 2026.'),
    dict(t='Die Hyaden', f='For 12 violins', cat='ens', yt='h-Kncfiw7ho',
         p='Ensemble Konstellationen, conducted by Jaime Wolfson. Premiere at Suena Festival, Klangtheater, mdw Vienna, May 2026.'),
    dict(t='Begegnungen mit dem Krieg', f='For saxophone quartet', cat='ens', sc='begeg', lst=True, p='Complete recording in three movements.'),
    dict(t='Das Haus und das Feuer', f='For recitation and ensemble', cat='ens voice', sc='haus', p=''),
    dict(t='Impromptu para marimba', f='For solo marimba', cat='solo', sc='marimba', p=''),
    dict(t='Inaudita Tempora', f='', cat='', sc='inaudita', p='Joseph Haydn Saal, University of Music and Performing Arts Vienna, January 2025.'),
    dict(t='Memoria del Extravío', f='', cat='', sc='extravio', yt='vFrbo3OHrfU', p='Robert Schumann Hochschule Düsseldorf, Germany.'),
    dict(t='Vislumbrando la Llanura', f='', cat='', yt='4IAwv5u4Vc0', p='Auditorio Fabio Lozano, Bogotá, Colombia.'),
    dict(t='Noldes Mondacht', f='', cat='', sc='nolde', p=''),
]
rows = []
for i, w in enumerate(WORKS):
    acts = []
    if w.get('sc'):
        acts.append(f'<button class="mini" type="button" data-sc="{SC[w["sc"]]}" data-target="slot-{i}" aria-expanded="false"{" data-list" if w.get("lst") else ""}>{PLAY_S} Listen</button>')
    if w.get('yt'):
        acts.append(f'<a class="mini" href="#v-{w["yt"]}">Watch</a>')
    if w.get('tour'):
        acts.append(f'<a class="mini" href="events.html">Tour dates</a>')
    new = '<span class="new">New</span>' if w.get('new') else ''
    rows.append(f'''<li data-cat="{w["cat"]}"><div><h3><em>{e(w["t"])}</em>{new}</h3>{f'<p class="f">{e(w["f"])}</p>' if w["f"] else ''}</div>
  <p class="p">{e(w["p"])}</p><div class="acts2">{"".join(acts)}</div><div class="slot embed" id="slot-{i}"></div></li>''')

works = f'''<section class="phero" aria-labelledby="w-h">
  <img src="img/a3.webp" alt="" width="1200" height="800">
  <div class="wrap" data-enter>
    <p class="kicker">Concert music</p>
    <h1 id="w-h">Works</h1>
    <p class="lede">Orchestral, chamber, choral and solo music. Press Listen to hear a recording without leaving the page.</p>
  </div>
</section>
<section class="band" aria-labelledby="cat-h">
  <div class="wrap">
    <h2 id="cat-h" style="margin-bottom:30px">Catalogue</h2>
    <div class="filters" role="group" aria-label="Filter works">
      <button class="chip" type="button" data-f="all" aria-pressed="true">All works</button>
      <button class="chip" type="button" data-f="orch" aria-pressed="false">Orchestra</button>
      <button class="chip" type="button" data-f="ens" aria-pressed="false">Ensemble</button>
      <button class="chip" type="button" data-f="voice" aria-pressed="false">With voice</button>
      <button class="chip" type="button" data-f="solo" aria-pressed="false">Solo</button>
    </div>
    <ul class="cat">{''.join(rows)}</ul>
    <p style="margin-top:30px"><a class="link" href="https://soundcloud.com/yeisonbuitrago" rel="noopener">All recordings on SoundCloud {ARROW}</a></p>
  </div>
</section>
<section class="band glow" aria-labelledby="vid-h">
  <div class="wrap">
    <p class="kicker">Concert videos</p>
    <h2 id="vid-h">Watch</h2>
    <div class="vids" style="margin-top:44px">
      {vid('sFlo7YuvIF8', 'Memorias de los espíritus del agua', 'Ehrphilharmonie Wien, Ehrbar Saal, 2026')}
      {vid('h-Kncfiw7ho', 'Die Hyaden', 'Live audio with scrolling score. Ensemble Konstellationen')}
      {vid('FP4L63chdyY', 'Amazonía Sonora', 'Live at aNOther Festival, Klangtheater, mdw Vienna')}
      {vid('W318MInAsiA', 'Im Stillen Suchen', 'Second movement')}
      {vid('vFrbo3OHrfU', 'Memoria del Extravío', 'Robert Schumann Hochschule Düsseldorf')}
      {vid('4IAwv5u4Vc0', 'Vislumbrando la Llanura', 'Auditorio Fabio Lozano, Bogotá')}
    </div>
  </div>
</section>'''
page('works.html', 'Works', 'Catalogue of concert works by Yeison Buitrago Vargas: orchestral, chamber, choral and solo music, with recordings and concert videos.', works, og_img='img/a3.webp')

# ---------- LIVE ----------
def row(media, meta, title, text, acts=''):
    return f'<article class="row"><div class="media">{media}</div><div><p class="meta">{meta}</p><h2 style="font-size:clamp(32px,3.8vw,48px)">{e(title)}</h2><p>{e(text)}</p>{acts}</div></article>'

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
    {row('<img src="img/a12.webp" alt="An orchestra rehearsal, with the score of Das grüne Wunder on a music stand" loading="lazy" width="1200" height="675">', 'Wiener Konzerthaus, June 2024', 'Das grüne Wunder', 'Premiered at the Wiener Konzerthaus and taken on a national tour of Colombia in August 2026 by the Youth Philharmonic of Colombia under Paolo Bortolameolli.', listen_btn('dgw'))}
    {row(vbox('sFlo7YuvIF8', 'Memorias de los espíritus del agua'), 'Ehrbar Saal, Vienna, April 2026', 'Memorias de los espíritus del agua', 'Erinnerungen der Wassergeister, for chamber orchestra and choir, on texts by Wiñay Mallki (Fredy Chikangana) from Espíritu de pájaro en pozos del ensueño. Ehrphilharmonie Wien, conducted by Andrea Götsch.')}
    {row('<div class="plain wineband"><span>Scrollapse</span></div>', 'ZHdK Zurich, May 2026', 'Scrollapse', 'A piece for piano automaton, live video and live electronics, conceived and composed with Doina-Cezara Procopciuc and premiered at the Zürcher Hochschule der Künste.')}
    {row('<img src="img/a9.webp" alt="An orchestra in a hall lit in blue, with abstract graphics projected above the stage" loading="lazy" width="1200" height="675">', 'Joseph Haydn Saal, Vienna, January 2025', 'Inaudita Tempora', 'A live performance at the University of Music and Performing Arts Vienna.', listen_btn('inaudita'))}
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
         "Youth Philharmonic of Colombia, conducted by Paolo Bortolameolli, with Mahler's Symphony No. 5. Cali, Pereira, Manizales, Medellín and Bogotá.",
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
bio = f'''<section class="band glow" style="padding-top:clamp(130px,14vw,180px)" aria-labelledby="b-h">
  <div class="wrap bio">
    <div class="pic"><img src="img/portrait.webp" alt="Portrait of Yeison Buitrago Vargas" width="1200" height="1800"></div>
    <div class="txt" data-enter>
      <p class="kicker">Biography</p>
      <h1 id="b-h" style="font-size:clamp(46px,6vw,84px);margin-bottom:30px">Yeison Buitrago Vargas</h1>
      <p class="big">Yeison Buitrago is a Colombian composer, conductor, and music educator based in Vienna.</p>
      <p>His catalogue spans orchestral, chamber, and ensemble music as well as works with live electronics, music for film, and multimedia projects. At the core of his writing are three recurring concerns: texture as musical substance, energy as a structural force, and the dialogue between music and extra-musical ideas, from nature and memory to history and social experience. Drawing on sources as diverse as spectromorphological thinking, the energetic conception of musical form, and the rhythms and colors of Latin American music, he builds a personal language in which acoustic and electronic sound, tradition and experimentation, meet on equal terms.</p>
      <p>His music has been performed in Austria, Germany, Spain, Argentina, the Dominican Republic, and Colombia, and has received multiple national and international awards. As a conductor, he brings the same attention to color, gesture, and structure that shapes his writing.</p>
      <p>Alongside his concert work, Yeison explores electroacoustic and experimental music, approaching sound as a narrative and dramaturgical element. A recurring thread in his practice is the search for new concert formats: projects that bring together music, visuals, space, and theatrical elements to create performances that are accessible and engaging for diverse audiences.</p>
      <p>Teaching has been part of his path from the start. Before moving to Vienna, he taught music in Colombia, and music education remains an essential part of how he understands his role as a musician.</p>
      <p>Yeison holds a Master's degree (Mag. art.) in Composition and Music Theory from the University of Music and Performing Arts Vienna (mdw) and a Bachelor's degree in Composition (summa cum laude) from the National University of Colombia. At mdw, he works as a student assistant and project manager, organizing recording sessions and concerts and contributing to artistic production.</p>
      <p>His work is driven by a commitment to creating meaningful musical experiences that connect tradition and experimentation, and resonate with audiences in and beyond the concert hall.</p>
      <div class="facts">
        <div><b>Mag. art. Composition and Music Theory</b><span>University of Music and Performing Arts Vienna (mdw)</span></div>
        <div><b>Bachelor in Composition, summa cum laude</b><span>National University of Colombia</span></div>
        <div><b>Performed in six countries</b><span>Austria, Germany, Spain, Argentina, Dominican Republic, Colombia</span></div>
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
soc = ''.join(f'<li><a href="{u}" rel="noopener">{n} <span>{h}</span></a></li>' for u, n, h in SOCIAL)
contact = f'''<section class="band glow" style="padding-top:clamp(130px,14vw,180px)" aria-labelledby="c-h">
  <div class="wrap split">
    <div data-enter>
      <p class="kicker">Contact</p>
      <h1 id="c-h" style="font-size:clamp(46px,6vw,84px)">Let's talk about music</h1>
      <p class="lede">Commissions, performances, collaborations, press and perusal scores. I reply personally, usually within a few days.</p>
      <ul class="social">{soc}</ul>
    </div>
    <form id="contact-form" data-endpoint="" novalidate>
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
            ''.join(f'  <url><loc>{DOMAIN}/{"" if p == "index.html" else p}</loc></url>\n' for p in ['index.html'] + [h for h, _ in NAV]) + '</urlset>\n')
with open(os.path.join(OUT, 'robots.txt'), 'w') as f:
    f.write(f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n')
print('built', sorted(os.listdir(OUT)))
