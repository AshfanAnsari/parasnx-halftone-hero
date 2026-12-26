import re, pathlib
src = pathlib.Path.home()/"workspace/nicecrate-carousel-site/index.html"
out = pathlib.Path(__file__).parent/"index.html"
s = src.read_text()

s = s.replace("<title>NiceCrate — Templates Carousel</title>",
              "<title>Paras NX × Hi Gold — 1 Gram Gold Jewellery, Begum Bazar</title>")

# --- Swap carousel data: Paras categories + real photos, no invented prices ---
cats = [
 ("bridal","Bridal Sets","Bridal","p0.jpg",["1 Gram Gold","Temple Work","WhatsApp Order"]),
 ("necklaces","Necklaces","Necklaces","p1.jpg",["1 Gram Gold","Anti-Tarnish","WhatsApp Order"]),
 ("temple","Temple Classic","Temple","p2.jpg",["1 Gram Gold","Heritage","WhatsApp Order"]),
 ("festive","Festive Ready","Festive","p3.jpg",["1 Gram Gold","Stone Work","WhatsApp Order"]),
 ("earrings","Earrings & Jhumkas","Earrings","p4.jpg",["1 Gram Gold","Daily Wear","WhatsApp Order"]),
 ("kada","Kada & Bangles","Kada","p5.jpg",["1 Gram Gold","Stone Rim","WhatsApp Order"]),
]
entries = ",\n".join(
 f'{{ id:"{i}", title:"{t}", category:"{c}", price:0, compareAt:0, stack:{st!r}, img:"{img}", summary:"{t} from Paras NX \\u00d7 Hi Gold, Begum Bazar. 1 gram gold \\u0026 imitation fashion jewellery \\u2014 order on WhatsApp." }}'.replace("'",'"')
 for i,t,c,img,st in cats)
s = re.sub(r'TEMPLATES = \[.*?\n    \];', lambda m: f'TEMPLATES = [\n{entries}\n    ];', s, count=1, flags=re.S)
assert 'Bridal Sets' in s and 'Westhouse' not in s

# --- Smaller tiles: card width 0.46 -> 0.34 of canvas (desktop), 0.62 phone ---
s = s.replace("const metrics = () => { const h = sz.w / 2, W = 0.46 * sz.w,",
              "const metrics = () => { const W = (window.innerWidth < 640 ? 0.58 : 0.26) * sz.w, gap = 0.032 * sz.w;")
s = s.replace("gap = h - W; ", "")

# --- Hero layout: nav + gold halftone panel, carousel top, text below ---
hero_css = """
<style id="paras-hero">
  html,body{height:100%}body{background:#f4f1ea;margin:0;overflow:hidden}
  .pnav{display:flex;align-items:center;justify-content:space-between;gap:1rem;padding:.35rem 1.4rem;background:#fff;border-radius:1.4rem 1.4rem 0 0;max-width:1500px;margin:0 auto;height:46px;box-sizing:border-box}
  .pnav .brand{display:flex;align-items:center;gap:.55rem;font-family:Georgia,serif;letter-spacing:.14em;font-weight:700;color:#3a2a08}
  .pnav .brand img{width:30px;height:30px}
  .pnav nav{display:flex;gap:2rem;font-size:.82rem;color:#444}
  .pnav .cta{background:#161006;color:#f5c518;padding:.55rem 1.1rem;border-radius:999px;font-size:.8rem;font-weight:600;text-decoration:none}
  @media(max-width:820px){.pnav nav{display:none}}
  #templates{max-width:1500px;margin:0 auto;height:calc(100dvh - 46px);display:flex;flex-direction:column;padding:0!important;border-radius:0 0 1.4rem 1.4rem;overflow:hidden;position:relative;
    background:
      radial-gradient(90% 120% at 78% 0%, #fdf6df 0%, rgba(253,246,223,0) 55%),
      linear-gradient(105deg,#a87408 0%,#c9930f 34%,#e3b83c 58%,#f3df9e 82%,#faf0d2 100%)}
  /* halftone dots (Sybiosme-style): denser/brighter toward the light, top-right */
  #templates::before{content:"";position:absolute;inset:0;pointer-events:none;z-index:1;
    background-image:radial-gradient(circle,rgba(255,252,235,.85) .9px,transparent 1.4px);
    background-size:7px 7px;
    -webkit-mask-image:radial-gradient(75% 90% at 72% 18%,#000 0%,rgba(0,0,0,.55) 45%,transparent 78%);
            mask-image:radial-gradient(75% 90% at 72% 18%,#000 0%,rgba(0,0,0,.55) 45%,transparent 78%)}
  /* specular reflection slash + dotted arc */
  .spec{position:absolute;z-index:1;pointer-events:none;left:41%;top:34%;width:54px;height:230px;transform:rotate(38deg);
    background:linear-gradient(180deg,transparent,#fff 30%,#fff 70%,transparent);filter:blur(14px);opacity:.95;border-radius:50%}
  .spec-arc{position:absolute;z-index:1;pointer-events:none;left:16%;top:-6%;width:560px;height:560px;border-radius:50%;
    border:3px dotted rgba(255,255,255,.9);border-color:transparent rgba(255,255,255,.95) transparent transparent;transform:rotate(-24deg);filter:blur(.4px)}
  /* faint necklace line-art, right — vague presence only */
  .necklace{position:absolute;z-index:1;right:-70px;top:-40px;width:min(560px,58vw);opacity:.5;pointer-events:none}
  .templates-stage{position:relative;z-index:2;margin-top:.4rem!important}
  .templates-canvas{aspect-ratio:auto!important;height:min(40dvh,330px)!important}
  @media(max-width:639px){.templates-canvas{height:min(34dvh,300px)!important}.spec{left:60%;height:170px}.spec-arc{width:320px;height:320px}}
  .templates-meta{margin-top:.2rem!important;align-items:flex-end!important;padding-right:2rem}
  #tpl-title{color:#fff;font-weight:600;text-shadow:0 1px 8px rgba(120,80,0,.45)}
  .templates-tag{color:#fff!important;border-color:rgba(255,255,255,.55)!important;background:rgba(120,80,0,.18)}
  .hero-text{position:relative;z-index:2;padding:.5rem 2.6rem 1rem;margin-top:auto;max-width:640px;color:#fff}
  .hero-text .badge{display:inline-block;background:rgba(255,255,255,.22);border:1px solid rgba(255,255,255,.35);padding:.3rem .8rem;border-radius:999px;font-size:.72rem;letter-spacing:.04em}
  .hero-text h1{font-size:clamp(1.7rem,3.4vw,2.7rem);line-height:1.02;font-weight:500;margin:.55rem 0 .45rem;letter-spacing:-.01em}
  .hero-text h1 em{font-family:Georgia,serif;font-style:italic;font-weight:400}
  .hero-text p{font-size:.86rem;line-height:1.4;color:rgba(255,255,255,.92);max-width:430px}
  .hero-text .btns{display:flex;gap:.7rem;margin-top:.8rem;flex-wrap:wrap}
  .hero-text .b1{background:#7a5200;color:#fff;padding:.55rem 1.2rem;border-radius:999px;text-decoration:none;font-size:.85rem;font-weight:600}
  .hero-text .b2{background:rgba(255,255,255,.28);color:#fff;padding:.55rem 1.2rem;border-radius:999px;text-decoration:none;font-size:.85rem;border:1px solid rgba(255,255,255,.4)}
  @media(max-width:639px){.hero-text{padding:.4rem 1.3rem .9rem}.hero-text h1{font-size:1.65rem}.templates-meta{padding-right:1.2rem}.templates-tags{display:none!important}.spec{opacity:.55}}
  #modal-tpl-price,#modal-tpl-compare{display:none}
</style>
"""
s = s.replace("</head>", hero_css + "</head>")

necklace_svg = """<svg class="necklace" viewBox="0 0 500 500" fill="none" stroke="#9a6d14" stroke-width="1.6" aria-hidden="true">
<circle cx="500" cy="0" r="180" stroke-dasharray="0.1 9" stroke-linecap="round" stroke-width="5"/>
<circle cx="500" cy="0" r="225" stroke-dasharray="0.1 11" stroke-linecap="round" stroke-width="6"/>
<circle cx="500" cy="0" r="272"/>
<circle cx="500" cy="0" r="318" stroke-dasharray="0.1 13" stroke-linecap="round" stroke-width="7"/>
<circle cx="500" cy="0" r="368"/>
<g fill="none"><path d="M205 255 q10 22 0 34 q-10 -12 0 -34"/><path d="M268 300 q10 22 0 34 q-10 -12 0 -34"/><path d="M345 330 q10 22 0 34 q-10 -12 0 -34"/><path d="M150 205 q9 20 0 30 q-9 -10 0 -30"/><path d="M425 345 q10 22 0 34 q-10 -12 0 -34"/></g>
</svg>"""

old_section = re.search(r'<section id="templates".*?</section>', s, flags=re.S).group(0)
stage = re.search(r'<div class="templates-stage">.*?</div>\s*</section>', old_section, flags=re.S).group(0)
stage = stage.replace("</section>", "")
new_section = f"""<header class="pnav">
  <div class="brand"><img src="logo.svg" alt="Paras NX logo">PARAS NX</div>
  <nav><span>Collections</span><span>Bridal</span><span>Temple</span><span>Bestsellers</span><span>Visit Us</span></nav>
  <a class="cta" href="https://wa.me/919515232063">Shop Now</a>
</header>
<section id="templates" class="templates-section">
  <div class="spec-arc" aria-hidden="true"></div><div class="spec" aria-hidden="true"></div>
  {necklace_svg}
  {stage}
  <div class="hero-text">
    <span class="badge">✦ 1 Gram Gold &amp; Imitation Fashion Jewellery</span>
    <h1>Adorn Every Occasion<br>with <em>Timeless Jewellery.</em></h1>
    <p>Bridal sets, temple classics and festive pieces from Begum Bazar, Hyderabad — drag the tiles above, pick your look, order on WhatsApp.</p>
    <div class="btns"><a class="b1" href="https://wa.me/919515232063">Order on WhatsApp</a><a class="b2" href="#templates">Explore Collection ▸</a></div>
  </div>
</section>"""
s = s.replace(old_section, new_section)
s = s.replace('<span class="ink-label">Add to cart</span>', '<span class="ink-label">Order on WhatsApp</span>')
out.write_text(s)
print("ok", len(s))
