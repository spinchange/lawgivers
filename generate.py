#!/usr/bin/env python3
"""
Generate the 23 Lawgivers of the House Chamber static website.

Run from the project directory:
    python generate.py

Reads:  sources/{slug}.md
Writes: index.html  +  lawgivers/{slug}.html
"""

import re
from pathlib import Path

PROJECT_DIR = Path(__file__).parent
SOURCES_DIR = PROJECT_DIR / "sources"
PAGES_DIR   = PROJECT_DIR / "lawgivers"

SITE_TITLE    = "The 23 Lawgivers"
SITE_SUBTITLE = "Relief Portrait Plaques · U.S. House of Representatives"

# ── Registry ─────────────────────────────────────────────────────────────────
# Alphabetical order; image filenames match C:\Users\executor\Documents\lawgivers\images\

LAWGIVERS = [
    dict(slug="alfonso-x",          name="Alfonso X",               image="alfonso-x.webp",
         dates="1221–1284",          role="King of Castile, León, and Galicia",
         tradition="Medieval Iberian Law"),
    dict(slug="edward-i",            name="Edward I",                image="edward-i.webp",
         dates="1239–1307",          role="King of England",
         tradition="English Common Law"),
    dict(slug="gaius",               name="Gaius",                   image="gaius.webp",
         dates="c. AD 130–180",      role="Roman jurist and legal teacher",
         tradition="Roman Jurisprudence"),
    dict(slug="george-mason",        name="George Mason",            image="george-mason.webp",
         dates="1725–1792",          role="American Founding Father; author of the Virginia Declaration of Rights",
         tradition="American Founding"),
    dict(slug="gregory-ix",          name="Gregory IX",              image="gregory-ix.webp",
         dates="c. 1145–1241",       role="Pope; codifier of medieval canon law",
         tradition="Canon Law"),
    dict(slug="hammurabi",           name="Hammurabi",               image="hammurabi.webp",
         dates="c. 1810–1750 BC",    role="King of Babylon; author of the Code of Hammurabi",
         tradition="Ancient Near East"),
    dict(slug="hugo-grotius",        name="Hugo Grotius",            image="hugo-grotius.webp",
         dates="1583–1645",          role="Dutch jurist; father of international law",
         tradition="Natural Law &amp; Nations"),
    dict(slug="innocent-iii",        name="Innocent III",            image="innocent-iii.webp",
         dates="1161–1216",          role="Pope; convener of the Fourth Lateran Council",
         tradition="Canon Law"),
    dict(slug="colbert",             name="Jean-Baptiste Colbert",   image="jean-baptiste-colbert.webp",
         dates="1619–1683",          role="First Minister of State of France under Louis XIV",
         tradition="French Codification"),
    dict(slug="justinian-i",         name="Justinian I",             image="justinian-i.webp",
         dates="482–565",            role="Eastern Roman Emperor; author of the Corpus Juris Civilis",
         tradition="Roman-Byzantine Law"),
    dict(slug="lycurgus",            name="Lycurgus",                image="lycurgus.webp",
         dates="c. 885–776 BC",      role="Legendary lawgiver of Sparta",
         tradition="Ancient Greek Law"),
    dict(slug="maimonides",          name="Maimonides",              image="maimonides.webp",
         dates="1135–1204",          role="Rabbi, philosopher, and author of the Mishneh Torah",
         tradition="Jewish Law"),
    dict(slug="moses",               name="Moses",                   image="moses.webp",
         dates="c. 1571–1271 BC",    role="Hebrew prophet and lawgiver; the central figure of the chamber",
         tradition="Biblical Law",
         featured_note="The only full-face portrait in the chamber, placed directly opposite the "
                       "Speaker&#8217;s rostrum — the central figure among all 23 lawgivers."),
    dict(slug="napoleon",            name="Napoleon I",              image="napoleon-i.webp",
         dates="1769–1821",          role="Emperor of the French; author of the Code Civil",
         tradition="French Civil Law"),
    dict(slug="papinian",            name="Papinian",                image="papinian.webp",
         dates="c. 142–212",         role="Roman jurist; Praetorian Prefect; regarded as the greatest Roman jurist",
         tradition="Roman Jurisprudence"),
    dict(slug="pothier",             name="Robert Joseph Pothier",   image="robert-joseph-pothier.webp",
         dates="1699–1772",          role="French jurist; principal intellectual source of the Napoleonic Code",
         tradition="French Civil Law"),
    dict(slug="saint-louis",         name="Saint Louis",             image="saint-louis.webp",
         dates="1214–1270",          role="King of France; canonized saint; judicial reformer",
         tradition="Medieval French Law"),
    dict(slug="simon-de-montfort",   name="Simon de Montfort",       image="simon-de-montfort.webp",
         dates="c. 1208–1265",       role="Earl of Leicester; convener of the first elected Parliament",
         tradition="Parliamentary Law"),
    dict(slug="solon",               name="Solon",                   image="solon.webp",
         dates="c. 630–560 BC",      role="Athenian statesman; author of the Solonian Constitution",
         tradition="Ancient Greek Law"),
    dict(slug="suleiman",            name="Suleiman the Magnificent", image="suleiman.webp",
         dates="1494–1566",          role="Ottoman Sultan; al-Kanuni (the Lawgiver)",
         tradition="Ottoman Law"),
    dict(slug="thomas-jefferson",    name="Thomas Jefferson",        image="thomas-jefferson.webp",
         dates="1743–1826",          role="American Founding Father; author of the Declaration of Independence",
         tradition="American Founding"),
    dict(slug="tribonian",           name="Tribonian",               image="tribonian.webp",
         dates="c. 485–542",         role="Byzantine jurist; director of the Corpus Juris Civilis commission",
         tradition="Roman-Byzantine Law"),
    dict(slug="william-blackstone",  name="Sir William Blackstone",  image="sir-william-blackstone.webp",
         dates="1723–1780",          role="English jurist; author of the Commentaries on the Laws of England",
         tradition="English Common Law"),
]

# ── Markdown helpers ──────────────────────────────────────────────────────────

def inline_md(text):
    """Convert inline markdown to HTML (bold, italic, links, bare URLs)."""
    text = text.strip().replace('\n', ' ')
    # Bold before italic to avoid mis-matching **
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    # Italic: single *, not adjacent to another *
    text = re.sub(r'(?<!\*)\*([^*]+?)\*(?!\*)', r'<em>\1</em>', text)
    # Markdown links [text](url)
    text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)',
                  r'<a href="\2" target="_blank" rel="noopener">\1</a>', text)
    # Bare URLs (not already inside href="")
    text = re.sub(r'(?<!["\(=])(https?://[^\s<>"]+)',
                  r'<a href="\1" target="_blank" rel="noopener">\1</a>', text)
    return text


def block_md(text):
    """Convert a markdown text block to HTML paragraphs, headings, and lists."""
    if not text.strip():
        return ''
    parts = []
    blocks = re.split(r'\n{2,}', text.strip())
    for block in blocks:
        block = block.strip()
        if not block:
            continue
        lines = block.splitlines()
        first = lines[0]
        # H3 heading
        if first.startswith('### '):
            parts.append(f'<h3>{inline_md(first[4:])}</h3>')
            rest = ' '.join(lines[1:]).strip()
            if rest:
                parts.append(f'<p>{inline_md(rest)}</p>')
        # List block (all lines start with "- ")
        elif all(ln.startswith('- ') for ln in lines if ln.strip()):
            items = [ln[2:].strip() for ln in lines if ln.startswith('- ')]
            lis = '\n'.join(f'    <li>{inline_md(item)}</li>' for item in items)
            parts.append(f'<ul>\n{lis}\n</ul>')
        # Mixed: some lines are list items
        elif any(ln.startswith('- ') for ln in lines):
            buf_p, buf_l = [], []
            def flush_p():
                if buf_p:
                    parts.append(f'<p>{inline_md(" ".join(buf_p))}</p>')
                    buf_p.clear()
            def flush_l():
                if buf_l:
                    lis = '\n'.join(f'    <li>{inline_md(i)}</li>' for i in buf_l)
                    parts.append(f'<ul>\n{lis}\n</ul>')
                    buf_l.clear()
            for ln in lines:
                if ln.startswith('- '):
                    flush_p()
                    buf_l.append(ln[2:].strip())
                else:
                    flush_l()
                    if ln.strip():
                        buf_p.append(ln.strip())
            flush_p(); flush_l()
        # Regular paragraph
        else:
            parts.append(f'<p>{inline_md(" ".join(lines))}</p>')
    return '\n'.join(parts)


def parse_source(path):
    """Return dict with keys: name, dates, role, sections (ordered dict by heading)."""
    text = path.read_text(encoding='utf-8')
    result = {'name': '', 'dates': '', 'role': '', 'sections': {}}
    current_h2 = None
    current_lines = []

    for line in text.splitlines():
        if line.startswith('# ') and not line.startswith('## '):
            result['name'] = line[2:].strip()
        elif line.startswith('**Dates:**'):
            result['dates'] = line.replace('**Dates:**', '').strip()
        elif line.startswith('**Role/Title:**'):
            result['role'] = line.replace('**Role/Title:**', '').strip()
        elif line.startswith('## '):
            if current_h2:
                result['sections'][current_h2] = '\n'.join(current_lines).strip()
            current_h2 = line[3:].strip()
            current_lines = []
        elif current_h2 is not None:
            current_lines.append(line)

    if current_h2:
        result['sections'][current_h2] = '\n'.join(current_lines).strip()
    return result

# ── Shared HTML components ────────────────────────────────────────────────────

def html_head(title, css_prefix=''):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} — {SITE_TITLE}</title>
<link rel="stylesheet" href="{css_prefix}css/style.css">
</head>'''


def site_header(home_href='index.html'):
    return f'''<header class="site-header">
  <div class="inner">
    <a href="{home_href}">
      <span class="site-title">{SITE_TITLE}</span>
      <span class="site-subtitle">{SITE_SUBTITLE}</span>
    </a>
  </div>
</header>'''


def site_footer():
    return '''<footer class="site-footer">
  <p>Relief portrait plaques installed in the U.S. House of Representatives chamber, 1950.</p>
  <p>Source content drawn from Wikipedia. Chamber context from the Architect of the Capitol.</p>
</footer>'''

# ── Index page ────────────────────────────────────────────────────────────────

def gen_index():
    moses = next(lg for lg in LAWGIVERS if lg['slug'] == 'moses')
    others = [lg for lg in LAWGIVERS if lg['slug'] != 'moses']

    cards = []
    for lg in others:
        cards.append(f'''  <a class="lawgiver-card" href="lawgivers/{lg['slug']}.html">
    <img src="images/{lg['image']}" alt="Relief portrait of {lg['name']}" loading="lazy">
    <div class="card-info">
      <span class="card-name">{lg['name']}</span>
      <span class="card-dates">{lg['dates']}</span>
      <span class="card-tradition">{lg['tradition']}</span>
    </div>
  </a>''')

    grid = '<div class="lawgiver-grid">\n' + '\n'.join(cards) + '\n</div>'

    return f'''{html_head("Home")}
<body>
{site_header()}
<nav class="top-nav"><div class="inner">Gallery</div></nav>

<main class="page-main">
  <div class="index-intro">
    <h1>The 23 Lawgivers of the House Chamber</h1>
    <p>
      Twenty-three marble relief portrait plaques of historical lawgivers line the upper walls
      of the U.S. House of Representatives chamber. Installed during the 1950 remodeling, they
      span more than three thousand years of legal history &#8212; from Hammurabi of Babylon
      to Napoleon Bonaparte &#8212; representing the major traditions that shaped American
      constitutional government.
    </p>
    <p>
      Twenty-two figures are shown in profile, each facing toward the center of the chamber.
      One exception: Moses, positioned directly above and behind the Speaker&#8217;s rostrum,
      gazes outward in full face &#8212; the only lawgiver to do so, and the central figure
      among all 23.
    </p>
  </div>

  <a class="moses-feature" href="lawgivers/moses.html">
    <img src="images/{moses['image']}" alt="Relief portrait of Moses">
    <div class="moses-body">
      <span class="moses-label">Central Figure</span>
      <h2>Moses</h2>
      <span class="f-dates">{moses['dates']}</span>
      <span class="f-role">{moses['role']}</span>
      <span class="f-note">
        The only full-face portrait in the chamber &#8212; positioned directly opposite
        the Speaker&#8217;s rostrum, with the other 22 lawgivers in profile facing toward him.
      </span>
    </div>
  </a>

  <p class="gallery-label">The 22 Lawgivers &mdash; in profile, facing Moses</p>
  {grid}
</main>

{site_footer()}
</body>
</html>'''

# ── Individual lawgiver page ──────────────────────────────────────────────────

SECTION_LABELS = {
    'Legal Legacy & Lawgiving Contribution': 'Legal Legacy &amp; Lawgiving Contribution',
    'Key Works or Texts':                    'Key Works &amp; Texts',
    'Context Among the Lawgivers':           'Context Among the Lawgivers',
    'Sources':                               'Sources',
}

def gen_page(lg, source, prev_lg, next_lg):
    slug  = lg['slug']
    name  = lg['name']
    image = lg['image']

    # Prev / Next nav
    prev_link = (f'<a class="nav-prev" href="{prev_lg["slug"]}.html">&larr; {prev_lg["name"]}</a>'
                 if prev_lg else '<span class="spacer"></span>')
    next_link = (f'<a class="nav-next" href="{next_lg["slug"]}.html">{next_lg["name"]} &rarr;</a>'
                 if next_lg else '<span class="spacer"></span>')

    # Hero callout (Moses gets special note; others get first sentence of Legal Legacy)
    if 'featured_note' in lg:
        callout = f'<div class="hero-callout">{lg["featured_note"]}</div>'
    else:
        legacy_text = source['sections'].get('Legal Legacy & Lawgiving Contribution', '')
        first_para = legacy_text.strip().split('\n\n')[0].replace('\n', ' ')
        if len(first_para) > 260:
            first_para = first_para[:260].rsplit(' ', 1)[0] + '&#8230;'
        callout = f'<div class="hero-callout">{inline_md(first_para)}</div>'

    # Content sections
    content_html = ''
    for heading, content in source['sections'].items():
        if heading == 'Sources':
            continue
        label = SECTION_LABELS.get(heading, heading)
        content_html += f'''<div class="content-section">
  <div class="section-label">{label}</div>
  {block_md(content)}
</div>\n'''

    # Sources section
    sources_content = source['sections'].get('Sources', '')
    sources_html = ''
    if sources_content:
        # Render each "- item" as a list entry with auto-linked URLs
        items = [ln[2:].strip() for ln in sources_content.splitlines() if ln.startswith('- ')]
        lis = '\n'.join(f'    <li>{inline_md(item)}</li>' for item in items)
        sources_html = f'''<div class="sources-section">
  <div class="section-label">Sources</div>
  <ul>
{lis}
  </ul>
</div>'''

    return f'''{html_head(name, css_prefix='../')}
<body>
{site_header(home_href='../index.html')}
<nav class="top-nav">
  <div class="inner">
    <a href="../index.html">All Lawgivers</a>
    <span class="sep">/</span>
    <span>{name}</span>
  </div>
</nav>

<main class="page-main">
  <nav class="page-nav">
    {prev_link}
    <a class="home-btn" href="../index.html">&#8962; All Lawgivers</a>
    {next_link}
  </nav>

  <div class="lawgiver-hero">
    <div class="hero-img-col">
      <img src="../images/{image}" alt="Relief portrait of {name}">
      <p class="portrait-credit">U.S. House of Representatives chamber</p>
    </div>
    <div class="hero-meta">
      <span class="tradition-tag">{lg['tradition']}</span>
      <h1>{name}</h1>
      <p class="hero-dates">{lg['dates']}</p>
      <p class="hero-role">{lg['role']}</p>
      {callout}
    </div>
  </div>

  <div class="content-col">
    {content_html}
    {sources_html}

    <nav class="bottom-nav">
      {prev_link}
      <a href="../index.html">All Lawgivers</a>
      {next_link}
    </nav>
  </div>
</main>

{site_footer()}
</body>
</html>'''

# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    PAGES_DIR.mkdir(exist_ok=True)

    # Index
    index_path = PROJECT_DIR / 'index.html'
    index_path.write_text(gen_index(), encoding='utf-8')
    print(f'  index.html')

    # Individual pages
    for i, lg in enumerate(LAWGIVERS):
        source_path = SOURCES_DIR / f"{lg['slug']}.md"
        if not source_path.exists():
            print(f'  MISSING source: {source_path.name}')
            continue
        source = parse_source(source_path)
        prev_lg = LAWGIVERS[i - 1] if i > 0 else None
        next_lg = LAWGIVERS[i + 1] if i < len(LAWGIVERS) - 1 else None
        html = gen_page(lg, source, prev_lg, next_lg)
        out = PAGES_DIR / f"{lg['slug']}.html"
        out.write_text(html, encoding='utf-8')
        print(f'  lawgivers/{out.name}')

    print(f'\nDone — {len(LAWGIVERS)} pages + index.')

if __name__ == '__main__':
    main()
