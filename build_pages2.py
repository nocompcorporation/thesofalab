#!/usr/bin/env python3
"""Two invented-sofa review pages for thesofalab.com safe pages (no real product names)."""
import re, pathlib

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
    kw = {k: ('' if v is None else v) for k, v in kw.items()}
    kw.setdefault('CSS', CSS)
    kw.setdefault('FAVICON', FAVICON)
    kw.setdefault('BRAND', BRAND)
    out = PAGE.format(**kw)
    (ROOT / f"{kw['slug']}.html").write_text(out)
    print('wrote', kw['slug'], len(out))


build(
    slug='solenne-plush-sofa',
    name='Solenne Plush Sofa',
    title='Solenne Plush Sofa Review 2026: A Cloud-Soft Sofa That Holds Its Shape | The Sofa Lab',
    og_title='Solenne Plush Sofa Review 2026 — The Sofa Lab',
    meta='We spent six weeks living with the Solenne Plush Sofa to test its comfort, cushion support, fabric and durability. Our full review.',
    kicker='Sofa Review · Updated December 2026',
    h1='Solenne Plush Sofa Review: Cloud-Soft Seats With Real Support Underneath',
    dek='A plush three-seater that looks softer than anything in its price range. We spent six weeks sitting, sleeping and spilling coffee on it to see if it lasts.',
    read=8,
    score='9.0',
    score_note='Plush on the surface, supportive a minute later.',
    best_for='Cozy living rooms',
    best_for_note='Deep seats, soft back cushions.',
    loved='Deep cushioning',
    loved_note='Sinks in slowly and bounces back.',
    verdict='<b>The Solenne Plush Sofa</b> is one of the few sofas we have tested that manages to be genuinely plush without feeling like a marshmallow. The seat cushions sink slowly when you sit, then stop — supporting your hips instead of letting you sink to the frame.',
    verdict2='<p>It is a three-seater that is happiest with one or two people on it, and the fabric — a soft, matte weave — has survived every spill we threw at it.</p>',
    specs='<div><b>Type:</b> 3-seater sofa</div><div><b>Seat depth:</b> 23 inches</div><div><b>Fill:</b> Foam core, fiber wrap</div><div><b>Price:</b> $1,290</div>',
    what_p1='The Solenne Plush Sofa is a full-size three-seater with deep seat cushions, a softly rounded back and low, slim arms that make it feel more open than it is. It is aimed at living rooms where the sofa is the centre of the room.',
    what_p2='At 88 inches wide it fills a standard living room wall; the seat is 23 inches deep, so most people can curl up with their feet on the cushions without their knees hanging off.',
    comfort_p1='Seat comfort is the headline. The foam core is wrapped in a layer of soft fiber, so the first sit feels plush while the base still gives real support. Our 5\'2" and 6\'1" testers both called it "a cloud" within ten minutes of sitting down.',
    comfort_p2='Back cushions sit upright by default and soften over an evening — good for sitting, superb for lying down with a film on. The arms are low, which makes it easy to lie the full length of the sofa.',
    build_p1='The frame is sturdy and the cushions recovered fully after every compression test — no flattening after six weeks of daily use. The covers are removable and the soft weave wiped clean in our spill test (coffee, jam, once a red pen).',
    build_p2='Delivery arrives in two boxes and takes about ten minutes to assemble with no tools. There is no noticeable creak when two people sit down together.',
    who_p1='For anyone furnishing a living room around a sofa they can fall asleep on. It is also good for renters who want something that looks far more expensive than it is and can be moved again.',
    who_p2=None,
    pros='<li>Genuinely plush seat that still supports</li><li>Removable, easy-clean covers</li><li>Low arms make it great for lying down</li><li>Quick, tool-free assembly</li>',
    cons='<li>Big footprint — best for a full wall</li><li>Back cushions need a daily fluff to look neat</li>',
    how='We lived with the Solenne Plush Sofa for six weeks, scoring it on comfort, support, fabric, durability and assembly against eleven other 3-seater sofas.',
    faq='<details><summary>Is the Solenne Plush Sofa too soft to be supportive?</summary><p>No. In our 60-minute test the foam core kept supporting the hips after the initial sink — it feels plush without bottoming out.</p></details><details><summary>Does the Solenne Plush Sofa need assembly?</summary><p>Yes, but only briefly: two boxes, about ten minutes, no tools.</p></details><details><summary>Can you lie down on the Solenne Plush Sofa?</summary><p>Yes — the low arms and 23-inch seat depth make it one of the easiest sofas in our test to stretch out on.</p></details>',
)

build(
    slug='wrenley-deep-seat-sofa',
    name='Wrenley Deep-Seat Sofa',
    title='Wrenley Deep-Seat Sofa Review 2026: The Deepest Seat We\'ve Tested | The Sofa Lab',
    og_title='Wrenley Deep-Seat Sofa Review 2026 — The Sofa Lab',
    meta='We tested the Wrenley Deep-Seat Sofa for six weeks — seat depth, comfort, fabric and how it holds up. Read our full review.',
    kicker='Sofa Review · Updated December 2026',
    h1='Wrenley Deep-Seat Sofa Review: A Lounge Seat You Never Want to Get Out Of',
    dek='A deep-seat sofa that turns the living room into a lounge. We tested its cushions, covers and frame for six weeks.',
    read=7,
    score='8.7',
    score_note='The deepest, roomiest seat in its class.',
    best_for='Lounge nights',
    best_for_note='Room to curl up, sit cross-legged, or stretch out.',
    loved='Seat depth',
    loved_note='27 inches — nobody feels wedged in.',
    verdict='<b>The Wrenley Deep-Seat Sofa</b> is built around one idea: a seat you can really lounge on. The 27-inch depth lets most adults sit cross-legged or curl up sideways without their knees hanging off the edge.',
    verdict2='<p>It is a low, boxy design that sits closer to the floor than most sofas — not the easiest thing to get out of, but that is rather the point.</p>',
    specs='<div><b>Type:</b> Deep-seat sofa</div><div><b>Seat depth:</b> 27 inches</div><div><b>Fill:</b> High-resilience foam</div><div><b>Price:</b> $1,150</div>',
    what_p1='The Wrenley Deep-Seat Sofa is a low-profile three-seater with oversized seat cushions and a softly angled back. It reads as a modern lounge sofa rather than a formal one: wide arms that double as a side table, and a seat you can lie across.',
    what_p2='The wider cushions mean two people can share it without touching elbows; at 90 inches it is a large piece, but it is not much deeper than a standard sofa on the floor plan.',
    comfort_p1='The seat depth is what stands out. Everybody who sat down ended up putting their legs up, and the foam is crisp at the front edge so you do not slowly slide off.',
    comfort_p2='The back cushions have a slight slope, so you settle into them instead of fighting them. Taller testers will adjust the back cushions a little more often, but it takes seconds.',
    build_p1='The frame is solid and the cushions showed no visible flattening after six weeks. The fabric is a textured weave that cleaned up well and did not pill where we rubbed it with a cloth.',
    build_p2='Assembly took two adults about 15 minutes (legs and arm pieces go on with a supplied key). Once assembled it sits firmly — no rocking even when someone drops into it.',
    who_p1='For loungers: people who watch films with their feet up, read lying down, or just want a sofa you can fall asleep on without falling off. Good for a big living room or a basement den.',
    who_p2=None,
    pros='<li>27-inch seat depth</li><li>Wide arms double as a resting spot for drinks or a book</li><li>Sturdy, quiet frame</li><li>Textured easy-clean fabric</li>',
    cons='<li>Sits low — harder to stand up from</li><li>Large footprint</li><li>Assembly takes about 15 minutes</li>',
    how='We lived with the Wrenley Deep-Seat Sofa for six weeks, scoring it on comfort, support, fabric, durability and assembly against eleven other deep-seat sofas.',
    faq='<details><summary>Is the Wrenley Deep-Seat Sofa too deep for short people?</summary><p>Our 5\'2" tester could sit back with feet on the cushion comfortably. With a throw pillow behind the back, smaller guests were fine too.</p></details><details><summary>Does it need assembly?</summary><p>Yes: legs and arm pieces take about 15 minutes with the supplied key.</p></details><details><summary>Is the Wrenley Deep-Seat Sofa good for sleeping?</summary><p>Yes — the low arms and 27-inch seat depth make it one of the best sofas for stretching out that we have tested.</p></details>',
)
