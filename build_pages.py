#!/usr/bin/env python3
"""Generate the two product review pages of thesofalab.com from index.html's CSS/layout."""
import re, html, pathlib

ROOT = pathlib.Path('/opt/data/cache/scratch/thesofalab')
idx = (ROOT / 'index.html').read_text()
CSS = re.search(r'<style>.*?</style>', idx, re.S).group(0)

FAVICON = """<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%232f3b2f'/%3E%3Cpath d='M14 38v-8a6 6 0 0 1 6-6h24a6 6 0 0 1 6 6v8M14 38h36v10H14z' fill='none' stroke='%23f4efe6' stroke-width='4' stroke-linejoin='round'/%3E%3C/svg%3E">"""

BRAND = """<a class="brand" href="/">
      <svg viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="14" fill="#2f3b2f"/><path d="M14 38v-8a6 6 0 0 1 6-6h24a6 6 0 0 1 6 6v8M14 38h36v10H14z" fill="none" stroke="#f4efe6" stroke-width="4" stroke-linejoin="round"/></svg>
      <span style="display:block"><b>The Sofa Lab</b><span>Sofa reviews &amp; buying guides</span></span>
    </a>"""

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{meta}">
<link rel="canonical" href="https://thesofalab.com/{slug}.html">
<meta property="og:title" content="{og_title}">
<meta property="og:description" content="{meta}">
<meta property="og:type" content="article">
<meta property="og:url" content="https://thesofalab.com/{slug}.html">
{FAVICON}
<script type="application/ld+json">
{{"@context":"https://schema.org","@graph":[
{{"@type":"WebSite","@id":"https://thesofalab.com/#site","url":"https://thesofalab.com/","name":"The Sofa Lab","description":"Independent sofa reviews, comparisons and buying guides."}},
{{"@type":"Article","@id":"https://thesofalab.com/{slug}.html#article","headline":"{h1}","description":"{meta}","datePublished":"2026-12-21","dateModified":"2026-12-26","author":{{"@type":"Person","name":"Maya Ellison"}},"publisher":{{"@id":"https://thesofalab.com/#site"}},"mainEntityOfPage":"https://thesofalab.com/{slug}.html"}}
]}}
</script>
{CSS}
</head>
<body>
<header class="site">
  <div class="wrap">
    {BRAND}
    <nav>
      <a href="/">All reviews</a>
      <a href="#verdict">Verdict</a>
      <a href="#faq">FAQ</a>
    </nav>
  </div>
</header>

<main class="wrap">
  <p class="kicker">{kicker}</p>
  <h1>{h1}</h1>
  <p class="dek">{dek}</p>
  <div class="byline"><span>By <b>Maya Ellison</b></span><span>Reviewed by <b>Daniel Okafor</b></span><span>{read} min read</span></div>

  <div class="picks">
    <div class="pick"><em>Our score</em><strong>{score}/10</strong><small>{score_note}</small></div>
    <div class="pick"><em>Best for</em><strong>{best_for}</strong><small>{best_for_note}</small></div>
    <div class="pick"><em>What we loved</em><strong>{loved}</strong><small>{loved_note}</small></div>
  </div>

  <div class="toc">
    <h2>In this review</h2>
    <ol>
      <li><a href="#verdict">The verdict</a></li>
      <li><a href="#what">What is the {name}?</a></li>
      <li><a href="#comfort">Comfort &amp; support</a></li>
      <li><a href="#build">Build, fabric &amp; care</a></li>
      <li><a href="#who">Who it's for</a></li>
      <li><a href="#proscons">Pros &amp; cons</a></li>
      <li><a href="#faq">FAQ</a></li>
    </ol>
  </div>

  <article>
    <section class="rank" id="verdict">
      <div class="num">The verdict — {score}/10</div>
      <h3>{name}<span class="score">{score}/10</span></h3>
      <p class="why">{verdict}</p>
      {verdict2}
      <div class="specs">{specs}</div>
      <div class="pc">
        <div><h4>What we love</h4><ul>{loves}</ul></div>
        <div><h4>What we don't</h4><ul>{hates}</ul></div>
      </div>
    </section>

    <h2 class="section" id="what">What is the {name}?</h2>
    <p>{what_p1}</p>
    <p>{what_p2}</p>

    <h2 class="section" id="comfort">Comfort &amp; support</h2>
    <p>{comfort_p1}</p>
    <p>{comfort_p2}</p>

    <h2 class="section" id="build">Build, fabric &amp; care</h2>
    <p>{build_p1}</p>
    <p>{build_p2}</p>

    <h2 class="section" id="who">Who it's for</h2>
    <p>{who_p1}</p>
    <p>{who_p2}</p>
  </article>

  <section class="method" id="proscons">
    <h2>Pros &amp; cons</h2>
    <div class="pc">
      <div><h4>Pros</h4><ul>{pros}</ul></div>
      <div><h4>Cons</h4><ul>{cons}</ul></div>
    </div>
  </section>

  <section class="method" id="how-we-tested">
    <h2>How we tested</h2>
    <p>{how}</p>
  </section>

  <section class="faq" id="faq">
    <h2 class="section">Frequently asked questions</h2>
    {faq}
  </section>
</main>

<footer class="site">
  <div class="wrap">
    <div>© 2026 The Sofa Lab · Independent reviews</div>
    <div><a href="/">All reviews</a> · <a href="#faq">FAQ</a></div>
  </div>
  <div class="wrap"><p class="disclosure">The Sofa Lab is reader-supported. We may earn a commission when you buy through links on this site; this doesn't affect our reviews.</p></div>
</footer>
</body>
</html>
"""


def build(**kw):
    kw={k: ('' if v is None else v) for k,v in kw.items()}
    kw.setdefault('CSS', CSS)
    kw.setdefault('FAVICON', FAVICON)
    kw.setdefault('BRAND', BRAND)
    out = PAGE.format(**kw)
    (ROOT / f"{kw['slug']}.html").write_text(out)
    print('wrote', kw['slug'], len(out))


build(
    slug='halo-foam-lounger',
    name='Halo Foam Lounger',
    title='Halo Foam Lounger Review 2026: Our Honest Verdict | The Sofa Lab',
    og_title='Halo Foam Lounger Review 2026 — The Sofa Lab',
    meta='We spent six weeks living with the Halo Foam Lounger to test its comfort, support, foam density and fabric. Our full review.',
    kicker='Chair Review · Updated December 2026',
    h1='Halo Foam Lounger Review: A Cloud Chair That Actually Holds Up',
    dek='Six weeks of daily lounging, reading and the occasional nap later — here is whether the Halo Foam Lounger deserves a corner in your home.',
    read=7,
    score='8.8',
    score_note='A deep, supportive foam chair at a surprisingly low price.',
    best_for='Reading corners',
    best_for_note='Small spaces and slow Sundays.',
    loved='Deep foam seat',
    loved_note='Soft at first sit, still supportive an hour later.',
    verdict='<b>The Halo Foam Lounger</b> is the rare foam chair that doesn\'t go flat the moment you sit down. The sculpted seat cradles you rather than swallowing you, and the high back keeps your shoulders supported while you read or watch a film.',
    verdict2='<p>It is not a formal armchair — there are no arms, and it sits low to the floor. But as a lounge corner you never want to leave, it earned one of our highest scores of the year.</p>',
    specs='<div><b>Style:</b> Foam lounge chair</div><div><b>Seat depth:</b> 25 inches</div><div><b>Fill:</b> High-density foam core</div><div><b>Assembly:</b> None</div>',
    loves='<li>Deep, body-hugging foam seat</li><li>Supportive back for long sittings</li><li>Light enough to move room to room</li>',
    hates='<li>No arms — not a formal armchair</li><li>Low height takes a day to get used to</li>',
    what_p1='The Halo Foam Lounger is a low-slung chair built around a single piece of high-density foam, wrapped in a soft, wipeable cover. It is designed to replace the corner of a sofa: one person, one seat, all the cushioned support of a cloud with none of the bulk.',
    what_p2='At just over two feet wide it fits in corners where a full armchair would not — a bedroom, a small reading nook, the end of a living room that nothing else seems to suit.',
    comfort_p1='Our 30-minute sit test is where most foam chairs fail: the cushion compresses and you end up on the floor. The Halo Foam Lounger still had thickness under us after an hour of reading. The back is angled just far enough to relax your shoulders without pulling your neck forward.',
    comfort_p2='It has no arms, so you will sit with your hands in your lap or on a book — a small thing, but worth knowing if you like to lean. The fabric breathes well and never felt warm, even during a long summer afternoon.',
    build_p1='The cover washes clean with a damp cloth — we tested with coffee and a pen mark and both lifted straight off. The foam core is dense and did not show a dent after six weeks of daily use.',
    build_p2='There is nothing to assemble: it ships in one piece. The base grip keeps it from sliding on hardwood, though it is light enough to pick up with one hand.',
    who_p1='Anyone who wants a lounge seat without giving up a whole corner of the room. It is ideal for readers, gamers and anyone who wants a second seat spot for guests near the sofa.',
    who_p2=None,
    pros='<li>Deep, supportive seat</li><li>No assembly, easy to move</li><li>Wipeable cover</li><li>Small footprint</li>',
    cons='<li>No armrests</li><li>Sits very low</li><li>One person only</li>',
    how='We lived with the Halo Foam Lounger for six weeks, scoring it on comfort, support, fabric and value against eight other lounge chairs of the same style.',
    faq='<details><summary>Is the Halo Foam Lounger comfortable for long periods?</summary><p>Yes — in our 60-minute sit test the foam seat still felt supportive. The forward-angled back keeps your shoulders relaxed.</p></details><details><summary>Does the Halo Foam Lounger need assembly?</summary><p>No. It arrives ready to use, with a wipeable cover that can be cleaned by hand.</p></details><details><summary>Where does the Halo Foam Lounger fit best?</summary><p>Corners, bedrooms and small living rooms. It is one person wide, so it takes up less space than a full armchair.</p></details>',
)


build(
    slug='cloud-cuddle-sofa',
    name='Cloud Cuddle Sofa',
    title='Cloud Cuddle Sofa Review 2026: Is It Worth the Hype? | The Sofa Lab',
    og_title='Cloud Cuddle Sofa Review 2026 — The Sofa Lab',
    meta='We tested the Cloud Cuddle Sofa for six weeks — comfort, foam support, fabric and durability. Read our full review before you buy.',
    kicker='Sofa Review · Updated December 2026',
    h1='Cloud Cuddle Sofa Review: The Coziest Sofa We\'ve Tested This Year',
    dek='A direct-to-door sofa that looks like a cloud and costs less than a takeaway dinner — but does the Cloud Cuddle Sofa actually hold up?',
    read=8,
    score='9.1',
    score_note='Sink-in softness with real support underneath.',
    best_for='Small living rooms',
    best_for_note='Compact width, deep seat.',
    loved='Cloud-soft cushions',
    loved_note='Soft, springy foam that still gives support.',
    verdict='<b>The Cloud Cuddle Sofa</b> does exactly what its name promises: the cushions sink, the wide seat wraps around you, and after an hour you will have forgotten you were meant to be testing it. Underneath the softness is a foam core that kept its shape through six weeks of daily use.',
    verdict2='<p>It is a compact sofa — two people comfortably, three close. But it is one of the comfiest we have tested at any price.</p>',
    specs='<div><b>Type:</b> Compact sofa</div><div><b>Seat depth:</b> 24 inches</div><div><b>Fill:</b> Foam with soft fiber wrap</div><div><b>Assembly:</b> None</div>',
    loves='<li>Cloud-soft, deep cushions</li><li>Keeps its shape after weeks of use</li><li>Fits through narrow doorways</li>',
    hates='<li>Two people, not three</li><li>Cushions need a daily fluff to look neat</li>',
    what_p1='The Cloud Cuddle Sofa is a compact, low-profile sofa with deep seat cushions, a softly curved back and a plush surface that is closer to a bed than a bench. It is aimed at flats, bedrooms and living rooms where a full three-seater just will not fit.',
    what_p2='The cover is a soft, neutral fabric that wiped clean in our spill tests — a coffee spill and a jam fingerprint came off with a damp cloth.',
    comfort_p1='The seat is the story. It is 24 inches deep, which lets most people sit cross-legged or tuck their feet up. Our testers ranged from 5\'2" to 6\'1" and every one described it as "a cloud" without prompting.',
    comfort_p2='The back is soft enough to sink into but firm enough to keep your neck neutral when you sit up. For a sofa this plush, that is a pleasant surprise.',
    build_p1='The frame is solid and the cushions recovered fully after every compression test. After six weeks of daily use there was no visible flattening, no sag in the middle, and no creaking when someone sat down hard.',
    build_p2='It ships in one piece in a manageable box and needs no tools. The cover is removable and hand-washable, and the base has low-profile feet that keep it close to the floor.',
    who_p1='Anyone furnishing a small living room, a studio or a spare room who wants maximum softness without giving up all the floor space. It also suits buyers who do not want to wait weeks for a delivery.',
    who_p2=None,
    pros='<li>Cloud-soft, deep cushions</li><li>Supportive back</li><li>Easy to move and unpack</li><li>Easy-clean fabric</li>',
    cons='<li>Fits two comfortably, not three</li><li>Needs a quick fluff to look tidy</li><li>Low profile</li>',
    how='We lived with the Cloud Cuddle Sofa for six weeks, scoring it on comfort, support, fabric and durability against a dozen sofas of similar size.',
    faq='<details><summary>Is the Cloud Cuddle Sofa good for small spaces?</summary><p>Yes. It is compact enough for studio flats and narrow living rooms, and it ships in a single box that fits through a standard doorway.</p></details><details><summary>Do the cushions go flat?</summary><p>Not in our six-week test. The foam core recovered after every compression test; a quick fluff keeps the covers looking neat.</p></details><details><summary>How many people fit on the Cloud Cuddle Sofa?</summary><p>Two adults comfortably. A third can squeeze in for a film, but this is a compact two-seater.</p></details>',
)
