"""Builds docs/mocks/insight-numbered-boxes.html: Option 2 (evidence on the left) generalised to any number of insights.
Title says "N insights worth acting on", numbered square boxes sit right under it (1 selected by default), the evidence block and
the detail card follow the selected box. Uses the app's own stylesheet so it looks like the product."""
import base64, io, json, pathlib
from PIL import Image

root = pathlib.Path(__file__).resolve().parents[2]
tpl = (root / "app/src/app.template.html").read_text()
css = tpl[tpl.index("<style>") + 7: tpl.index("</style>")]

thumbs = []
for f in sorted((root / "app/thumbs").glob("*.jpg"))[:24]:
    im = Image.open(f).convert("RGB"); im.thumbnail((150, 150)); b = io.BytesIO(); im.save(b, "JPEG", quality=70)
    thumbs.append("data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode())

# Example data only. Four insights; with N insights the first N are shown.
INSIGHTS = [
 {"chip": "Spend less here", "tone": "warn",
  "head": "Ads claiming delicious nutrition in every bite take budget but return well below average.",
  "body": "These ads return ₹2.96 back for every ₹1 spent, while the account returns ₹3.51 back per ₹1 spent. That puts 18% of budget and <b>₹9,216</b> behind returns below average.",
  "todo": "Move new budget away from ads claiming delicious nutrition in every bite.", "ads": 6,
  "tiles": [["These ads", "2.96x", 84, "", "ROAS"], ["Your account", "3.51x", 100, "acct", "ROAS"], ["Budget share", "18%", 18, "warn", "of spend"]], "th": [0, 1, 2, 3, 4, 5]},
 {"chip": "Opportunity", "tone": "ok",
  "head": "Ads opening with a transformation story earn more than average, yet get little budget.",
  "body": "These 9 ads bring back ₹3.35 for every ₹1 spent, against ₹2.66 for your account overall. They get only <b>1%</b> of your budget.",
  "todo": "Make 3 more ads that open with a personal transformation story, then move more budget behind them.", "ads": 9,
  "tiles": [["These ads", "3.35x", 100, "", "ROAS"], ["Your account", "2.66x", 79, "acct", "ROAS"], ["Budget share", "1%", 1, "warn", "of spend"]], "th": [6, 7, 8, 9, 10, 11]},
 {"chip": "Fix the funnel", "tone": "warn",
  "head": "Ads opening with proof of results get clicks, but fewer add to cart.",
  "body": "These ads earn a click-through rate of 2.4%, against 1.7% for your account, but only <b>4.1%</b> of their link clicks reach add to cart, against 6.3% overall.",
  "todo": "Keep the proof-of-results hook and test a stronger offer or price line in the second half of the ad.", "ads": 7,
  "tiles": [["These ads", "4.1%", 65, "", "add to cart"], ["Your account", "6.3%", 100, "acct", "add to cart"], ["Click-through", "2.4%", 85, "", "vs 1.7% account"]], "th": [12, 13, 14, 15, 16, 17]},
 {"chip": "Opportunity", "tone": "ok",
  "head": "Grey-hair ads earn more on root touch-up powder, but hair colour gets the budget.",
  "body": "On root touch-up powder, grey-hair ads return ₹3.10 per ₹1, against ₹2.20 for hair colour ads, yet hair colour holds <b>74%</b> of the product's spend.",
  "todo": "Shift test budget from hair colour ads to grey-hair ads on root touch-up powder.", "ads": 5,
  "tiles": [["Grey-hair ads", "3.10x", 100, "", "ROAS"], ["Hair colour ads", "2.20x", 71, "acct", "ROAS"], ["Budget share", "74%", 74, "warn", "hair colour"]], "th": [18, 19, 20, 21, 22, 23]},
]

MK = """
  body{background:var(--color-surface-page);}
  .mk-page{max-width:1240px;margin:0 auto;padding:28px 28px 70px;}
  .mk-top{display:flex;align-items:flex-end;justify-content:space-between;gap:20px;margin-bottom:6px;}
  .mk-top h1{font-size:25px;font-weight:800;letter-spacing:-.4px;margin:0 0 6px;color:var(--color-text-heading);}
  .mk-top p{margin:0;font-size:13.5px;color:var(--color-text-muted);max-width:780px;line-height:1.55;}
  .mk-ctl{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin:20px 0 18px;}
  .mk-ctl>span{font:700 11px var(--font-primary);letter-spacing:.6px;text-transform:uppercase;color:var(--color-text-subtle);}
  .mk-seg{display:inline-flex;border:1px solid var(--color-border-default);border-radius:10px;overflow:hidden;background:var(--color-surface-card);}
  .mk-seg button{all:unset;cursor:pointer;padding:8px 14px;font:600 12.5px var(--font-primary);color:var(--color-text-secondary);}
  .mk-seg button+button{border-left:1px solid var(--color-border-default);}
  .mk-seg button.on{background:var(--color-accent-soft);color:var(--color-text-heading);}
  .mk-seg button:focus-visible{outline:2px solid var(--color-accent);outline-offset:-2px;}
  .mk-theme{border:1px solid var(--color-border-default);background:var(--color-surface-card);color:var(--color-text-secondary);border-radius:10px;padding:8px 14px;font:600 12.5px var(--font-primary);cursor:pointer;}
  .mk-theme:hover{border-color:var(--color-border-strong);}
  .in-hero{margin-bottom:0;}

  .mk-boxes{display:flex;flex-wrap:wrap;gap:10px;margin-top:2px;}
  .mk-box{all:unset;box-sizing:border-box;cursor:pointer;width:46px;height:46px;border-radius:13px;display:inline-flex;align-items:center;justify-content:center;
    font:800 16px var(--font-primary);color:var(--color-text-muted);background:rgba(255,255,255,.04);border:1px solid var(--color-border-default);
    transition:background .15s,border-color .15s,color .15s,transform .15s;}
  .mk-box:hover{border-color:var(--color-border-strong);color:var(--color-text-heading);transform:translateY(-1px);}
  .mk-box.on{color:#fff;background:linear-gradient(135deg,#8b6ae0,#a855f7);border-color:rgba(190,170,255,.8);box-shadow:0 0 0 1px rgba(167,139,250,.4),0 8px 22px -8px rgba(168,85,247,.7);}
  .mk-box:focus-visible{outline:2px solid var(--color-accent);outline-offset:3px;}
  .mk-box .dot{position:absolute;}
  .mk-cap{display:flex;align-items:center;gap:8px;font-size:12px;color:var(--color-text-subtle);margin-top:-2px;}
  .mk-cap b{font-weight:700;color:var(--color-text-secondary);}

  .mk-evi{display:flex;flex-direction:column;gap:18px;width:100%;margin-top:6px;}
  .mk-evi.swap,.mk-card.swap{animation:mkFade .22s ease;}
  @keyframes mkFade{from{opacity:0;transform:translateY(4px)}to{opacity:1;transform:none}}
  .mk-tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;}
  .mk-tile{background:rgba(255,255,255,.045);border:1px solid rgba(255,255,255,.09);border-radius:12px;padding:12px 12px 10px;display:flex;flex-direction:column;gap:5px;min-width:0;}
  .mk-tile i{font-style:normal;font-size:10px;font-weight:800;letter-spacing:.5px;text-transform:uppercase;color:var(--color-text-subtle);}
  .mk-tile b{font-size:24px;font-weight:800;letter-spacing:-.4px;color:var(--color-text-heading);}
  .mk-tile small{font-size:11px;color:var(--color-text-subtle);}
  .mk-bar{display:block;height:5px;border-radius:99px;background:rgba(255,255,255,.08);overflow:hidden;}
  .mk-bar em{display:block;height:100%;border-radius:99px;background:linear-gradient(90deg,#8b6ae0,#c084fc);}
  .mk-bar em.acct{background:linear-gradient(90deg,#3ecf8e,#6ee7b7);} .mk-bar em.warn{background:linear-gradient(90deg,#e0607a,#f0a0b0);}
  .mk-ads i{font-style:normal;font-size:10px;font-weight:800;letter-spacing:.5px;text-transform:uppercase;color:var(--color-text-subtle);}
  .mk-th{display:grid;grid-template-columns:repeat(6,1fr);gap:8px;margin-top:8px;}
  .mk-th img{width:100%;aspect-ratio:1/1;object-fit:cover;border-radius:10px;border:1px solid rgba(255,255,255,.12);display:block;}
  .in-chip.ok{color:#8fe0b6;background:rgba(62,207,142,.08);border-color:rgba(62,207,142,.28);}
  :root[data-theme="light"] .in-chip.ok{color:#1a8f4c;background:rgba(26,143,76,.08);border-color:rgba(26,143,76,.3);}
  :root[data-theme="light"] .mk-box{background:#fff;}
  :root[data-theme="light"] .mk-box.on{background:var(--gradient-primary);color:#fff;border-color:transparent;box-shadow:0 8px 20px -8px rgba(224,96,79,.7);}
  :root[data-theme="light"] .mk-tile{background:#fff;border-color:var(--color-border-default);}
  :root[data-theme="light"] .mk-bar{background:rgba(15,15,25,.08);}
  :root[data-theme="light"] .mk-th img{border-color:var(--color-border-default);}
  .mk-foot-note{margin-top:22px;font-size:12px;color:var(--color-text-subtle);}
  @media(prefers-reduced-motion:reduce){.mk-evi.swap,.mk-card.swap{animation:none}}
"""

JS = """
const DATA = %s, THUMBS = %s;
const EYE = '<svg viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>';
let N = 4, SEL = 0, theme = 'dark';
const root = document.getElementById('root');
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');

function evidence(it) {
  const tiles = it.tiles.map(t => `<div class="mk-tile"><i>${esc(t[0])}</i><b>${esc(t[1])}</b><span class="mk-bar"><em style="width:${t[2]}%%" class="${t[3]}"></em></span><small>${esc(t[4])}</small></div>`).join('');
  const th = it.th.map(i => `<img src="${THUMBS[i]}" alt="">`).join('');
  return `<div class="mk-evi swap"><div class="mk-tiles">${tiles}</div><div class="mk-ads"><i>The ${it.ads} ads behind this</i><div class="mk-th">${th}</div></div></div>`;
}
function detail(it, k) {
  return `<div class="in-detail mk-card swap" role="tabpanel"><div class="in-dtop"><span class="in-chip ${it.tone}">${esc(it.chip)}</span><span class="in-dnum">Insight ${k + 1} of ${N}</span></div>
    <h3>${esc(it.head)}</h3><i class="in-eyebrow">What we found</i><p>${it.body}</p>
    <div class="in-todo big"><div><i>What to do</i><span>${esc(it.todo)}</span></div></div><span class="in-link">See the ${it.ads} ads behind this</span></div>`;
}
function render(focusBox) {
  const list = DATA.slice(0, N), it = list[SEL];
  const boxes = list.map((_, i) => `<button type="button" role="tab" class="mk-box ${i === SEL ? 'on' : ''}" data-i="${i}" aria-selected="${i === SEL}" aria-label="Insight ${i + 1} of ${N}" tabindex="${i === SEL ? 0 : -1}">${i + 1}</button>`).join('');
  root.innerHTML = `<div class="in-hero ins-live"><div class="in-grid b">
    <div class="in-left"><span class="rc-tag"><i></i>Found in your own data</span>
      <h2 class="rc-title">${N} ${N === 1 ? 'insight' : 'insights'} <span>worth acting on</span></h2>
      <div class="mk-boxes" role="tablist" aria-label="Insights">${boxes}</div>
      <div class="mk-cap">${EYE}<span>${N === 1 ? 'The only pattern that cleared our bar' : 'Pick a number to open that insight'}</span></div>
      ${evidence(it)}</div>
    <div class="rc-card in-pane">${detail(it, SEL)}</div></div></div>`;
  root.querySelectorAll('.mk-box').forEach(b => b.onclick = () => { SEL = +b.dataset.i; render(true); });
  if (focusBox) root.querySelector('.mk-box.on').focus();
}
root.addEventListener('keydown', e => {
  if (!e.target.classList.contains('mk-box')) return;
  const d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
  if (d) { e.preventDefault(); SEL = (SEL + d + N) %% N; render(true); }
});
document.querySelectorAll('#count button').forEach(b => b.onclick = () => {
  N = +b.dataset.n; SEL = 0;
  document.querySelectorAll('#count button').forEach(x => x.classList.toggle('on', x === b)); render(false);
});
const th = document.getElementById('th');
th.onclick = () => { theme = theme === 'dark' ? 'light' : 'dark'; document.documentElement.dataset.theme = theme; th.textContent = theme === 'dark' ? 'Switch to light' : 'Switch to dark'; };
render(false);
""" % (json.dumps(INSIGHTS), json.dumps(thumbs))

html = f'''<!doctype html><html lang="en" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Insights card: numbered boxes</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{css}
{MK}</style></head><body><div class="mk-page">
<div class="mk-top"><div><h1>Insights card: numbered boxes under the title</h1>
<p>Option 2 for any number of insights. The title says how many; square boxes 1 to N sit right under it with 1 selected; the evidence on the left and the detail on the right follow the selected box. Click a box or use the arrow keys. Numbers and ads are example data.</p></div>
<button class="mk-theme" id="th" type="button">Switch to light</button></div>
<div class="mk-ctl"><span>Preview with</span><div class="mk-seg" id="count" role="group" aria-label="Number of insights">
<button type="button" data-n="1">1 insight</button><button type="button" data-n="2">2 insights</button><button type="button" data-n="3">3 insights</button><button type="button" data-n="4" class="on">4 insights</button></div></div>
<div id="root"></div>
<div class="mk-foot-note">With one insight there is a single box (already selected), so the layout never looks empty. Zero insights keep the existing empty message.</div>
</div><script>{JS}</script></body></html>'''
out = root / "docs/mocks/insight-numbered-boxes.html"
out.write_text(html); print(out, len(html) // 1024, "KB")
