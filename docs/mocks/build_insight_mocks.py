"""Builds docs/mocks/insight-single-options.html: layout options for the Insights card when only one insight is found.
Uses the app's own stylesheet (copied from app/src/app.template.html) so the mocks look like the product."""
import base64, io, pathlib, re
from PIL import Image

root = pathlib.Path(__file__).resolve().parents[2]
tpl = (root / "app/src/app.template.html").read_text()
css = tpl[tpl.index("<style>") + 7: tpl.index("</style>")]

thumbs = []
for f in sorted((root / "app/thumbs").glob("*.jpg"))[:6]:
    im = Image.open(f).convert("RGB"); im.thumbnail((150, 150)); b = io.BytesIO(); im.save(b, "JPEG", quality=70)
    thumbs.append("data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode())

EYE = '<svg viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>'

HEAD = "Ads claiming delicious nutrition in every bite take budget but return well below average."
BODY = "These ads return ₹2.96 back for every ₹1 spent, while the account returns ₹3.51 back per ₹1 spent. That puts 18% of budget and <b>₹9,216</b> behind returns below average."
TODO = "Move new budget away from ads claiming delicious nutrition in every bite."
LINK = "See the 6 ads behind this"

def detail(n=1, total=1, extra=""):
    return f'''<div class="in-detail"><div class="in-dtop"><span class="in-chip warn">Spend less here</span><span class="in-dnum">Insight {n} of {total}</span></div>
      <h3>{HEAD}</h3><i class="in-eyebrow">What we found</i><p>{BODY}</p>
      <div class="in-todo big"><div><i>What to do</i><span>{TODO}</span></div></div><span class="in-link">{LINK}</span>{extra}</div>'''

def tab(i, text, on=False):
    return f'<button type="button" class="in-tab {"on" if on else ""}"><span class="in-num">{i}</span><span>{text}</span></button>'

def tag(text="Found in your own data"): return f'<span class="rc-tag"><i></i>{text}</span>'

FOUR = [HEAD, "Ads opening with proof of results get clicks, but fewer add to cart.",
        "Grey-hair ads earn more on root touch-up powder, but hair colour gets the budget.",
        "Night-time skincare ads with Shark Tank proof earn more than either idea alone."]

def current(n):
    tabs = "".join(tab(i + 1, FOUR[i], i == 0) for i in range(n))
    word = "insight" if n == 1 else "insights"
    return f'''<div class="in-hero ins-live"><div class="in-grid b">
      <div class="in-left">{tag()}<h2 class="rc-title">{n} {word} <span>worth acting on</span></h2>
        <div class="in-tabs">{tabs}</div><div class="in-hint">{EYE}Click any insight to open its details</div></div>
      <div class="rc-card in-pane">{detail(1, n)}</div></div></div>'''

def strip(right="Based on your last 2 months (Oct 9 to Dec 7)"):
    return f'''<div class="mk-strip"><div>{tag()}<h2 class="rc-title sm">1 insight <span>worth acting on</span></h2></div><div class="mk-note">{right}</div></div>'''

def wide_card(left_extra=""):
    return f'''<div class="rc-card in-pane mk-wide"><div class="in-detail mk-text"><div class="in-dtop"><span class="in-chip warn">Spend less here</span></div>
      <h3>{HEAD}</h3><i class="in-eyebrow">What we found</i><p>{BODY}</p></div>
      <div class="mk-side"><div class="in-todo big"><div><i>What to do</i><span>{TODO}</span></div></div><span class="in-link">{LINK}</span></div></div>'''

def evidence():
    th = "".join(f'<img src="{t}" alt="">' for t in thumbs)
    return f'''<div class="mk-evi"><div class="mk-tiles">
        <div class="mk-tile"><i>These ads</i><b>2.96x</b><span class="mk-bar"><em style="width:84%"></em></span><small>ROAS</small></div>
        <div class="mk-tile"><i>Your account</i><b>3.51x</b><span class="mk-bar"><em style="width:100%" class="acct"></em></span><small>ROAS</small></div>
        <div class="mk-tile"><i>Budget share</i><b>18%</b><span class="mk-bar"><em style="width:18%" class="warn"></em></span><small>of spend</small></div></div>
      <div class="mk-ads"><i>The 6 ads behind this</i><div class="mk-th">{th}</div></div></div>'''

def why():
    return '''<div class="mk-why"><div class="mk-funnel"><div><b>34</b><span>patterns checked</span></div><div class="ar">→</div><div><b>188</b><span>ads analysed, last 2 months</span></div><div class="ar">→</div><div class="hit"><b>1</b><span>cleared the bar</span></div></div>
      <p>We never pad the list. If only one pattern is strong enough to act on, you see one.</p></div>'''

def foot(): return '<div class="mk-foot">Based on your last 2 months (Oct 9 to Dec 7) · 188 ads analysed · 1 of 34 patterns cleared the bar</div>'

OPTS = [
 ("Today", "The problem", "With one insight the left half is a title and one tab, then empty space.", current(1), "today"),
 ("Reference", "Today with 4 insights", "What we are comparing against: the layout that looks right.", current(4), "ref"),
 ("Option 1", "Single-insight layout", "No list when there is nothing to choose between. A slim header strip, then one full-width card with text left and the action right. Smallest change, no new data.",
  f'<div class="in-hero ins-live mk-solo">{strip()}{wide_card()}</div>', "o1"),
 ("Option 2", "Evidence on the left", "Keep two columns, but fill the left with proof for the one insight: ROAS against the account, budget share, and thumbnails of the ads behind it. Needs a few numbers and the ad ids passed to the page.",
  f'''<div class="in-hero ins-live"><div class="in-grid b"><div class="in-left">{tag()}<h2 class="rc-title">1 insight <span>worth acting on</span></h2>{evidence()}</div>
     <div class="rc-card in-pane">{detail()}</div></div></div>''', "o2"),
 ("Option 3", "Single layout plus \"why only one\"", "Option 1, and under the card a short panel that explains the empty list: how many patterns were checked and that we never pad. Turns the gap into a trust signal. Needs the candidate count passed through.",
  f'<div class="in-hero ins-live mk-solo">{strip()}{wide_card()}{why()}</div>', "o3"),
 ("Option 4", "Footer line only", "Keep today's layout and add one line under the card with the window and counts. Cheapest, but it only softens the gap; the left side still looks sparse.",
  current(1).replace('</div></div></div>', '</div></div>' + foot() + '</div>', 1) if False else f'''<div class="in-hero ins-live"><div class="in-grid b">
      <div class="in-left">{tag()}<h2 class="rc-title">1 insight <span>worth acting on</span></h2><div class="in-tabs">{tab(1, HEAD, True)}</div><div class="in-hint">{EYE}Click any insight to open its details</div></div>
      <div class="rc-card in-pane">{detail()}</div></div>{foot()}</div>''', "o4"),
 ("Option 5", "Centre the left content", "Same layout with the left column vertically centred and a soft glow behind the tab. Lowest effort and the weakest: it hides the gap more than it fills it.",
  f'''<div class="in-hero ins-live mk-center"><div class="in-grid b">
      <div class="in-left">{tag()}<h2 class="rc-title">1 insight <span>worth acting on</span></h2><div class="in-tabs">{tab(1, HEAD, True)}</div><div class="in-hint">{EYE}Click any insight to open its details</div></div>
      <div class="rc-card in-pane">{detail()}</div></div></div>''', "o5"),
 ("Combo", "Option 1 + 2 + 3: the richest", "Full-width card with evidence inside it, the \"why only one\" line below. Most informative; also the most to build.",
  f'''<div class="in-hero ins-live mk-solo">{strip()}<div class="rc-card in-pane mk-wide mk-rich"><div class="mk-evcol">{evidence()}</div>
      <div class="in-detail mk-text"><div class="in-dtop"><span class="in-chip warn">Spend less here</span></div><h3>{HEAD}</h3><i class="in-eyebrow">What we found</i><p>{BODY}</p>
      <div class="in-todo big"><div><i>What to do</i><span>{TODO}</span></div></div><span class="in-link">{LINK}</span></div></div>{foot()}</div>''', "o6"),
]

MK = """
  body{background:var(--color-surface-page);}
  .mk-page{max-width:1240px;margin:0 auto;padding:28px 28px 80px;}
  .mk-top{display:flex;align-items:flex-end;justify-content:space-between;gap:20px;margin-bottom:8px;}
  .mk-top h1{font-size:26px;font-weight:800;letter-spacing:-.4px;margin:0 0 6px;color:var(--color-text-heading);}
  .mk-top p{margin:0;font-size:13.5px;color:var(--color-text-muted);max-width:760px;line-height:1.55;}
  .mk-theme{border:1px solid var(--color-border-default);background:var(--color-surface-card);color:var(--color-text-secondary);border-radius:10px;padding:8px 14px;font:600 12.5px var(--font-primary);cursor:pointer;}
  .mk-theme:hover{border-color:var(--color-border-strong);}
  .mk-nav{display:flex;flex-wrap:wrap;gap:8px;margin:22px 0 6px;}
  .mk-nav a{font:600 12px var(--font-primary);color:var(--color-text-secondary);text-decoration:none;border:1px solid var(--color-border-default);border-radius:99px;padding:6px 12px;}
  .mk-nav a:hover{border-color:var(--color-border-purple);color:var(--color-text-heading);}
  .mk-opt{margin-top:46px;scroll-margin-top:18px;}
  .mk-lab{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;margin-bottom:6px;}
  .mk-pill{font:800 10.5px var(--font-primary);letter-spacing:.8px;text-transform:uppercase;color:var(--color-text-accent);border:1px solid var(--color-border-purple);border-radius:99px;padding:3px 10px;}
  .mk-lab h2{margin:0;font-size:19px;font-weight:800;color:var(--color-text-heading);}
  .mk-opt>p{margin:0 0 14px;font-size:13.5px;line-height:1.55;color:var(--color-text-muted);max-width:880px;}
  .mk-opt .in-hero{margin-bottom:0;}
  .mk-strip{display:flex;align-items:flex-end;justify-content:space-between;gap:20px;margin-bottom:18px;}
  .mk-strip .rc-title.sm{margin-top:10px;}
  .mk-note{font-size:12px;color:var(--color-text-subtle);padding-bottom:6px;}
  .mk-wide.in-pane{min-height:0;padding:26px 30px;}
  .mk-wide{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr);gap:34px;align-items:stretch;}
  .mk-wide .mk-side{display:flex;flex-direction:column;justify-content:center;gap:14px;}
  .mk-wide .in-todo.big{margin-top:0;}
  .mk-rich{grid-template-columns:minmax(0,.95fr) minmax(0,1.05fr);}
  .mk-rich .mk-evcol{display:flex;align-items:center;}
  .mk-evi{display:flex;flex-direction:column;gap:18px;width:100%;}
  .mk-tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;}
  .mk-tile{background:rgba(255,255,255,.045);border:1px solid rgba(255,255,255,.09);border-radius:12px;padding:12px 12px 10px;display:flex;flex-direction:column;gap:5px;}
  .mk-tile i{font-style:normal;font-size:10px;font-weight:800;letter-spacing:.5px;text-transform:uppercase;color:var(--color-text-subtle);}
  .mk-tile b{font-size:24px;font-weight:800;letter-spacing:-.4px;color:var(--color-text-heading);}
  .mk-tile small{font-size:11px;color:var(--color-text-subtle);}
  .mk-bar{display:block;height:5px;border-radius:99px;background:rgba(255,255,255,.08);overflow:hidden;}
  .mk-bar em{display:block;height:100%;border-radius:99px;background:linear-gradient(90deg,#8b6ae0,#c084fc);}
  .mk-bar em.acct{background:linear-gradient(90deg,#3ecf8e,#6ee7b7);} .mk-bar em.warn{background:linear-gradient(90deg,#e0607a,#f0a0b0);}
  .mk-ads i{font-style:normal;font-size:10px;font-weight:800;letter-spacing:.5px;text-transform:uppercase;color:var(--color-text-subtle);}
  .mk-th{display:grid;grid-template-columns:repeat(6,1fr);gap:8px;margin-top:8px;}
  .mk-th img{width:100%;aspect-ratio:1/1;object-fit:cover;border-radius:10px;border:1px solid rgba(255,255,255,.12);display:block;}
  .mk-why{margin-top:16px;border:1px dashed rgba(167,139,250,.35);border-radius:14px;padding:16px 20px;display:flex;align-items:center;gap:28px;flex-wrap:wrap;}
  .mk-why p{margin:0;font-size:13px;line-height:1.55;color:var(--color-text-muted);flex:1;min-width:240px;}
  .mk-funnel{display:flex;align-items:center;gap:14px;}
  .mk-funnel>div{display:flex;flex-direction:column;align-items:flex-start;}
  .mk-funnel b{font-size:26px;font-weight:800;letter-spacing:-.5px;color:var(--color-text-heading);line-height:1;}
  .mk-funnel span{font-size:11px;color:var(--color-text-subtle);margin-top:4px;max-width:120px;}
  .mk-funnel .ar{color:var(--color-text-faint);font-size:18px;align-self:center;}
  .mk-funnel .hit b{background:var(--gradient-primary);-webkit-background-clip:text;background-clip:text;color:transparent;}
  .mk-foot{margin-top:16px;font-size:12px;color:var(--color-text-subtle);text-align:center;}
  .mk-center .in-left{justify-content:center;align-self:stretch;position:relative;}
  .mk-center .in-left:before{content:"";position:absolute;left:-30px;top:50%;width:280px;height:280px;transform:translateY(-50%);background:radial-gradient(closest-side,rgba(167,139,250,.22),transparent);pointer-events:none;}
  .mk-center .in-left>*{position:relative;}
  .mk-foot-note{margin-top:60px;font-size:12px;color:var(--color-text-subtle);}
  :root[data-theme="light"] .mk-tile{background:#fff;border-color:var(--color-border-default);}
  :root[data-theme="light"] .mk-bar{background:rgba(15,15,25,.08);}
  :root[data-theme="light"] .mk-th img{border-color:var(--color-border-default);}
  :root[data-theme="light"] .mk-why{border-color:rgba(236,124,111,.45);}
  @media(max-width:960px){.mk-wide,.mk-rich{grid-template-columns:1fr;}.mk-strip{flex-direction:column;align-items:flex-start;}}
"""

nav = "".join(f'<a href="#{k}">{a}: {b}</a>' for a, b, c, d, k in OPTS)
sections = "".join(f'<section class="mk-opt" id="{k}"><div class="mk-lab"><span class="mk-pill">{a}</span><h2>{b}</h2></div><p>{c}</p>{d}</section>' for a, b, c, d, k in OPTS)

html = f'''<!doctype html><html lang="en" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Insights card: single-insight layout options</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{css}
{MK}</style></head><body><div class="mk-page">
<div class="mk-top"><div><h1>Insights card: what to show when there is only one insight</h1>
<p>Layout options for the Insights &amp; Actionables hero card. All use the app's real styles. Numbers and ads are example data. Use the button to flip between dark and light.</p></div>
<button class="mk-theme" id="th" type="button">Switch to light</button></div>
<nav class="mk-nav">{nav}</nav>
{sections}
<div class="mk-foot-note">Two or more insights keep today's layout (list left, detail right). Zero insights keep the existing empty message.</div>
</div>
<script>
  const b=document.getElementById('th'), r=document.documentElement;
  b.onclick=()=>{{ const l=r.dataset.theme==='light'; r.dataset.theme=l?'dark':'light'; b.textContent=l?'Switch to light':'Switch to dark'; }};
</script></body></html>'''
out = root / "docs/mocks/insight-single-options.html"
out.write_text(html); print(out, len(html)//1024, "KB")
