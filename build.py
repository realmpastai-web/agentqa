import json,html,os,re,shutil
R=os.path.dirname(os.path.abspath(__file__));D=json.load(open(f'{R}/data/tools.json'))
ch=json.load(open(f'{R}/data/changes.json')) if os.path.exists(f'{R}/data/changes.json') else []
e=lambda s:html.escape(str(s))
SITE='https://agentqa.sanfire.in/'
DESC='Independent directory of AI test-automation tools and agents: pricing, free tiers, open-source status and integrations from vendor pages.'
CONTACT='https://sanfire.in/contact.html';PROOFGATE='https://sanfire.in/proofgate'
CSS=r"""
:root{--bg:#f6f7f9;--surface:#fff;--ink:#0b1220;--muted:#55627a;--line:#e3e7ee;--line-2:#cfd6e2;--accent:#1d4ed8;--accent-ink:#1e40af;--accent-soft:#eef3ff;--dark:#0b1220;--ok:#0f7a4d;--ok-soft:#e8f6ef;--warn:#8a5a00;--warn-soft:#fff5e0;--mono:ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace;--sans:Inter,ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;--shadow:0 1px 2px rgba(11,18,32,.05),0 4px 14px rgba(11,18,32,.04)}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;font:16px/1.6 var(--sans);color:var(--ink);background:var(--bg);-webkit-font-smoothing:antialiased}
a{color:var(--accent-ink);text-decoration:none}a:hover{text-decoration:underline}
img{max-width:100%}
.wrap{max-width:1180px;margin:0 auto;padding:0 24px}
.top{position:sticky;top:0;z-index:50;background:rgba(255,255,255,.88);backdrop-filter:saturate(180%) blur(10px);-webkit-backdrop-filter:saturate(180%) blur(10px);border-bottom:1px solid var(--line)}
.top-in{max-width:1180px;margin:0 auto;padding:0 24px;height:64px;display:flex;align-items:center;gap:28px}
.brand{display:flex;align-items:center;gap:10px;color:var(--ink);font-weight:700;font-size:18px;letter-spacing:-.01em}
.brand:hover{text-decoration:none}
.mark{width:32px;height:32px;border-radius:9px;background:var(--dark);color:#fff;display:grid;place-items:center;font:700 12px/1 var(--mono);letter-spacing:-.02em;box-shadow:inset 0 0 0 1px rgba(255,255,255,.12)}
.mark i{font-style:normal;color:#7dd3fc}
.links{display:flex;gap:4px;margin-left:auto}
.links a{color:#334155;font-size:15px;font-weight:500;padding:8px 12px;border-radius:8px}
.links a:hover{background:#f1f4f9;text-decoration:none;color:var(--ink)}
.links a[aria-current=page]{color:var(--ink);background:#eef1f6}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;padding:10px 16px;border-radius:10px;font-weight:600;font-size:15px;border:1px solid transparent;cursor:pointer;line-height:1.2;white-space:nowrap}
.btn:hover{text-decoration:none}
.btn-dark{background:var(--dark);color:#fff}.btn-dark:hover{background:#1e293b;color:#fff}
.btn-primary{background:var(--accent);color:#fff}.btn-primary:hover{background:var(--accent-ink);color:#fff}
.btn-ghost{background:#fff;color:var(--ink);border-color:var(--line-2)}.btn-ghost:hover{border-color:#94a3b8}
.btn-light{background:#fff;color:var(--dark)}.btn-light:hover{background:#e2e8f0;color:var(--dark)}
.btn-outline-light{background:transparent;color:#fff;border-color:rgba(255,255,255,.35)}.btn-outline-light:hover{border-color:#fff;color:#fff}
.btn-sm{padding:8px 12px;font-size:14px;border-radius:8px}
main{display:block}
.hero{background:radial-gradient(900px 380px at 85% -10%,rgba(56,189,248,.22),transparent 60%),radial-gradient(700px 360px at 0% 110%,rgba(99,102,241,.22),transparent 60%),var(--dark);color:#fff;padding:72px 0 64px}
.eyebrow{display:inline-flex;align-items:center;gap:8px;font:600 12px/1 var(--mono);letter-spacing:.08em;text-transform:uppercase;color:#7dd3fc;margin:0 0 18px}
.eyebrow::before{content:"";width:8px;height:8px;border-radius:50%;background:#34d399;box-shadow:0 0 0 4px rgba(52,211,153,.18)}
.hero h1{font-size:clamp(34px,5vw,56px);line-height:1.06;letter-spacing:-.03em;margin:0 0 18px;max-width:820px;font-weight:750}
.hero h1 em{font-style:normal;color:#7dd3fc}
.hero .lede{font-size:19px;line-height:1.55;color:#cbd5e1;max-width:680px;margin:0 0 28px}
.hero-cta{display:flex;gap:12px;flex-wrap:wrap;margin-bottom:40px}
.stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;max-width:900px}
.stat{border:1px solid rgba(255,255,255,.12);background:rgba(255,255,255,.04);border-radius:14px;padding:16px 18px}
.stat b{display:block;font-size:28px;letter-spacing:-.02em;line-height:1.1}
.stat span{display:block;color:#aeb9cc;font-size:13.5px;margin-top:4px}
.finder{margin-top:-34px;position:relative;z-index:5}
.finder-box{background:var(--surface);border:1px solid var(--line);border-radius:16px;box-shadow:0 10px 30px rgba(11,18,32,.10);padding:16px}
.search-row{display:flex;gap:10px;align-items:center}
.search{flex:1;position:relative}
.search svg{position:absolute;left:14px;top:50%;transform:translateY(-50%);color:#64748b}
.search input{width:100%;height:48px;border:1px solid var(--line-2);border-radius:11px;padding:0 14px 0 44px;font:16px var(--sans);color:var(--ink);background:#fbfcfe}
.search input:focus,.sel select:focus{outline:3px solid rgba(29,78,216,.18);border-color:var(--accent)}
.sel select{height:48px;border:1px solid var(--line-2);border-radius:11px;padding:0 34px 0 12px;font:15px var(--sans);background:#fbfcfe;color:var(--ink)}
.chips{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}
.chip{border:1px solid var(--line-2);background:#fff;color:#334155;border-radius:999px;padding:6px 12px;font:500 13.5px var(--sans);cursor:pointer}
.chip:hover{border-color:#94a3b8}
.chip[aria-pressed=true]{background:var(--dark);border-color:var(--dark);color:#fff}
.chip small{font:500 12px var(--mono);opacity:.7;margin-left:4px}
.sponsor-strip{display:flex;align-items:center;gap:16px;margin:22px 0 0;padding:14px 18px;border:1px dashed #b9c4d6;border-radius:14px;background:#fbfcfe}
.sponsor-strip p{margin:0;color:#3b475c;font-size:15px;flex:1}
.sponsor-strip a.more{font-weight:600;white-space:nowrap}
.tag{display:inline-flex;align-items:center;font:600 11px/1 var(--mono);letter-spacing:.06em;text-transform:uppercase;padding:5px 8px;border-radius:6px;background:#eef1f6;color:#475569;white-space:nowrap}
.tag-sponsor{background:var(--warn-soft);color:var(--warn)}
.tag-ok{background:var(--ok-soft);color:var(--ok)}
.tag-accent{background:var(--accent-soft);color:var(--accent-ink)}
.section{padding:40px 0 8px}
.section-head{display:flex;align-items:baseline;justify-content:space-between;gap:16px;flex-wrap:wrap;margin-bottom:18px}
.section-head h2{margin:0;font-size:24px;letter-spacing:-.02em}
.muted{color:var(--muted)}
.count{font:500 14px var(--mono);color:var(--muted)}
.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.card{position:relative;display:flex;flex-direction:column;background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:18px 18px 14px;box-shadow:var(--shadow);transition:border-color .15s,transform .15s,box-shadow .15s}
.card:hover{border-color:#b6c2d6;transform:translateY(-2px);box-shadow:0 8px 24px rgba(11,18,32,.08)}
.card[hidden]{display:none}
.card-top{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:12px}
.avatar{width:38px;height:38px;border-radius:10px;display:grid;place-items:center;font:700 14px var(--mono);color:#fff;background:hsl(var(--h) 55% 38%)}
.cmp{display:inline-flex;align-items:center;gap:6px;font-size:13px;color:var(--muted);cursor:pointer;user-select:none;position:relative;z-index:2}
.cmp input{width:16px;height:16px;accent-color:var(--accent);margin:0}
.card h3{margin:0 0 6px;font-size:18px;letter-spacing:-.01em;line-height:1.3}
.card h3 a{color:var(--ink)}
.card h3 a::after{content:"";position:absolute;inset:0;border-radius:16px}
.card h3 a:hover{text-decoration:none}
.card .cat{margin:0 0 12px;color:var(--muted);font-size:14.5px;line-height:1.45;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.badges{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:12px}
.price{margin:0 0 12px;font-size:13.5px;color:#334155;background:#f7f8fb;border:1px solid var(--line);border-radius:10px;padding:8px 10px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.card-foot{margin-top:auto;display:flex;justify-content:space-between;align-items:center;border-top:1px solid var(--line);padding-top:10px;font-size:13px;color:var(--muted)}
.card-foot .mono,.mono{font-family:var(--mono);font-size:12.5px}
.card-foot .go{color:var(--accent-ink);font-weight:600}
.empty{display:none;text-align:center;padding:48px 20px;border:1px dashed var(--line-2);border-radius:16px;color:var(--muted);background:#fff}
.tray{position:fixed;left:50%;bottom:20px;transform:translateX(-50%);z-index:60;display:flex;align-items:center;gap:14px;background:var(--dark);color:#fff;border-radius:14px;padding:10px 12px 10px 18px;box-shadow:0 12px 30px rgba(11,18,32,.3)}
.tray[hidden]{display:none}
.tray .btn{background:#fff;color:var(--dark)}
.tray button.link{background:none;border:0;color:#cbd5e1;cursor:pointer;font:500 14px var(--sans)}
.guides-row{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;padding:36px 0 56px}
.panel{background:#fff;border:1px solid var(--line);border-radius:16px;padding:22px}
.panel h2{margin:0 0 12px;font-size:19px;letter-spacing:-.01em}
.linklist{list-style:none;margin:0;padding:0;display:grid;gap:6px}
.linklist a{display:flex;justify-content:space-between;gap:10px;padding:8px 10px;border-radius:9px;color:#1f2a3d}
.linklist a:hover{background:#f3f5f9;text-decoration:none}
.linklist a span{color:#94a3b8}
.page-head{background:#fff;border-bottom:1px solid var(--line);padding:40px 0 32px}
.crumbs{font-size:14px;color:var(--muted);margin:0 0 14px;display:flex;gap:8px;flex-wrap:wrap}
.crumbs a{color:var(--muted)}
.page-head h1{margin:0 0 10px;font-size:clamp(28px,4vw,42px);letter-spacing:-.03em;line-height:1.12}
.page-head .lede{margin:0;color:var(--muted);font-size:18px;max-width:760px}
.content{padding:32px 0 56px}
.content h2{font-size:22px;letter-spacing:-.015em;margin:36px 0 14px}
.content h2:first-child{margin-top:0}
.prose{max-width:780px}
.note{background:#f1f5fb;border:1px solid #dbe4f2;border-left:4px solid var(--accent);padding:14px 16px;border-radius:10px;color:#2b3a52}
.table-wrap{overflow-x:auto;background:#fff;border:1px solid var(--line);border-radius:16px;box-shadow:var(--shadow)}
table{border-collapse:collapse;width:100%;font-size:14.5px}
th,td{padding:12px 14px;text-align:left;vertical-align:top;border-bottom:1px solid var(--line)}
thead th,tr:first-child th{background:#f7f8fb;font-size:12.5px;text-transform:uppercase;letter-spacing:.05em;color:#475569;font-family:var(--mono);font-weight:600}
tbody tr:last-child td,tbody tr:last-child th,tr:last-child td,tr:last-child th{border-bottom:0}
tbody tr:hover td{background:#fafbfe}
td a{font-weight:500}
.vs td{width:40%}
.vs th[scope=row],.kv th{width:20%;color:#475569;font-weight:600;background:#fafbfd}
.kv th{text-transform:none;letter-spacing:0;font-family:var(--sans);font-size:14.5px}
.tool-hero{display:flex;gap:20px;align-items:flex-start}
.tool-hero .avatar{width:60px;height:60px;border-radius:16px;font-size:22px;flex:none}
.tool-actions{display:flex;gap:10px;flex-wrap:wrap;margin-top:18px}
.layout{display:grid;grid-template-columns:minmax(0,1fr) 320px;gap:24px;align-items:start}
.side .panel{margin-bottom:16px}
.side h2{font-size:16px;margin:0 0 10px}
.timeline{list-style:none;margin:0;padding:0;display:grid;gap:18px}
.day{background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden;box-shadow:var(--shadow)}
.day h2{margin:0;padding:12px 18px;background:#f7f8fb;border-bottom:1px solid var(--line);font:600 13px var(--mono);color:#334155;letter-spacing:.03em;display:flex;justify-content:space-between}
.day ul{list-style:none;margin:0;padding:0}
.day li{display:flex;gap:12px;justify-content:space-between;align-items:baseline;padding:11px 18px;border-bottom:1px solid var(--line);flex-wrap:wrap}
.day li:last-child{border-bottom:0}
.day li .what{color:var(--muted);font-size:14.5px}
.pkgs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin:8px 0 8px}
.pkg{display:flex;flex-direction:column;background:#fff;border:1px solid var(--line);border-radius:18px;padding:24px;box-shadow:var(--shadow)}
.pkg.feature{border-color:var(--dark);box-shadow:0 0 0 1px var(--dark),0 12px 30px rgba(11,18,32,.10)}
.pkg h3{margin:14px 0 4px;font-size:20px;letter-spacing:-.01em}
.pkg .kind{font:500 12.5px var(--mono);color:var(--muted)}
.pkg p{color:#3b475c;margin:10px 0 18px}
.pkg .status{display:inline-flex;align-items:center;gap:7px;font-weight:600;font-size:14px;color:var(--ok);margin-bottom:14px}
.pkg .status::before{content:"";width:8px;height:8px;border-radius:50%;background:#22c55e}
.pkg .btn{margin-top:auto}
.two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;margin-top:18px}
.cta-dark{background:var(--dark);color:#fff;border-radius:18px;padding:28px;display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap}
.cta-dark h2{margin:0 0 6px;color:#fff}
.cta-dark p{margin:0;color:#cbd5e1;max-width:640px}
.cta-dark a:not(.btn){color:#7dd3fc}
.steps{counter-reset:s;list-style:none;padding:0;margin:0;display:grid;gap:10px}
.steps li{counter-increment:s;display:flex;gap:12px;align-items:flex-start;color:#334155}
.steps li>span{flex:1;min-width:0}
.steps li::before{content:counter(s);flex:none;width:26px;height:26px;border-radius:50%;background:var(--accent-soft);color:var(--accent-ink);display:grid;place-items:center;font:700 13px var(--mono)}
.guide-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.guide-grid a{display:block;background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px 18px;color:var(--ink);font-weight:600;box-shadow:var(--shadow)}
.guide-grid a:hover{border-color:#b6c2d6;text-decoration:none;transform:translateY(-1px)}
.guide-grid a small{display:block;font:500 12.5px var(--mono);color:var(--muted);margin-top:4px}
footer.site{background:#fff;border-top:1px solid var(--line);margin-top:24px;padding:40px 0 28px;color:#475569;font-size:14.5px}
.foot-grid{display:grid;grid-template-columns:2fr 1fr 1fr 1fr;gap:28px}
footer.site h3{font-size:13px;text-transform:uppercase;letter-spacing:.06em;color:#64748b;margin:0 0 10px;font-family:var(--mono)}
footer.site ul{list-style:none;margin:0;padding:0;display:grid;gap:6px}
footer.site a{color:#334155}
.foot-bottom{border-top:1px solid var(--line);margin-top:28px;padding-top:18px;display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;font-size:13.5px}
@media (max-width:980px){.grid,.pkgs,.guide-grid{grid-template-columns:repeat(2,minmax(0,1fr))}.layout{grid-template-columns:1fr}.stats{grid-template-columns:repeat(2,minmax(0,1fr))}.foot-grid{grid-template-columns:1fr 1fr}}
@media (max-width:720px){
 #spstats{grid-template-columns:repeat(2,minmax(0,1fr))!important;margin-top:-40px!important}
 .top-in{height:auto;flex-wrap:wrap;padding:10px 16px;gap:8px 12px}
 .links{order:3;width:100%;margin-left:0;overflow-x:auto;gap:0}
 .links a{padding:6px 10px;font-size:14px}
 .top .btn{margin-left:auto;padding:8px 12px;font-size:13.5px}
 .wrap{padding:0 16px}
 .hero{padding:48px 0 60px}
 .search-row{flex-wrap:wrap}.search{flex-basis:100%}.sel{flex:1}.sel select{width:100%}
 .grid,.pkgs,.guide-grid,.guides-row,.two{grid-template-columns:1fr}
 .sponsor-strip{flex-wrap:wrap}
 .tool-hero{flex-direction:column;gap:12px}
 .foot-grid{grid-template-columns:1fr}
}
"""
def ld(o):return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')+'</script>'
MARK='<span class="mark" aria-hidden="true">A<i>Q</i></span>'
def page(t,b,p='',d='',path='',schema=None,nav=''):
  desc=d or DESC;url=SITE+path;title=f"{t} | AgentQA"
  og=(f"<meta property='og:title' content=\"{e(title)}\"><meta property='og:description' content=\"{e(desc)}\"><meta property='og:url' content=\"{e(url)}\">"
      f"<meta property='og:type' content='website'><meta property='og:site_name' content='AgentQA'><meta property='og:image' content='https://agentqa.sanfire.in/og-card.png'><meta property='og:image:width' content='1200'><meta property='og:image:height' content='630'><meta property='og:image:alt' content='AgentQA: AI testing tools and agents directory, re-checked weekly'><meta name='twitter:card' content='summary_large_image'><meta name='twitter:image' content='https://agentqa.sanfire.in/og-card.png'><meta name='twitter:title' content=\"{e(title)}\"><meta name='twitter:description' content=\"{e(desc)}\">")
  cur=lambda k:' aria-current=page' if nav==k else ''
  header=(f"<header class=top><div class=top-in><a class=brand href={p}index.html>{MARK}<span>AgentQA</span></a>"
       f"<nav class=links aria-label=Main><a href={p}index.html{cur('dir')}>Directory</a><a href={p}compare.html{cur('cmp')}>Compare</a><a href={p}guides.html{cur('guides')}>Guides</a>"
       f"<a href={p}changes.html{cur('chg')}>Changes</a><a href={p}about.html{cur('about')}>About</a></nav>"
       f"<a class='btn btn-dark btn-sm' href={p}sponsor.html>Sponsor / Feature a Tool</a></div></header>")
  foot=(f"<footer class=site><div class=wrap><div class=foot-grid><div><a class=brand href={p}index.html>{MARK}<span>AgentQA</span></a>"
        f"<p>Independent directory of AI test-automation tools and agents. Facts from vendors' public pages; check source links.</p></div>"
        f"<div><h3>Directory</h3><ul><li><a href={p}index.html>All tools</a></li><li><a href={p}compare.html>Compare</a></li><li><a href={p}guides.html>Guides</a></li></ul></div>"
        f"<div><h3>Updates</h3><ul><li><a href={p}changes.html>What changed</a></li><li><a href={p}about.html>About &amp; disclosure</a></li><li><a href={p}llms.txt>llms.txt</a></li></ul></div>"
        f"<div><h3>Sponsors</h3><ul><li><a href={p}sponsor.html>Sponsor / Submit a tool</a></li><li><a href=\"{CONTACT}\" rel=nofollow>Contact SanFire</a></li><li><a href=\"{PROOFGATE}\">ProofGate</a></li></ul></div></div>"
        f"<div class=foot-bottom><span>Weekly AI-testing tool changes: see <a href={p}changes.html>What changed</a>. "
        f"Want a tool added or updated, or to sponsor a clearly labelled placement? <a href={p}sponsor.html>Sponsor / Submit a tool</a>.</span>"
        f"<span>Maintained by SanFire Engineering</span></div></div></footer>")
  return (f"<!doctype html><html lang=en><head><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><meta name=theme-color content='#0b1220'><title>{e(title)}</title>"
          f"<meta name=description content=\"{e(desc)}\"><link rel=canonical href=\"{e(url)}\">{og}{ld(schema) if schema else ''}<style>{CSS}</style></head><body>{header}<main>{b}</main>{foot}</body></html>")
yn=lambda v:'yes' if v else ('no' if v is False else '?')
def hue(s):return sum(ord(c) for c in s)%360
def initials(n):
  w=[x for x in re.split(r'[^A-Za-z0-9]+',n) if x]
  return e(((w[0][0]+w[1][0]) if len(w)>1 else w[0][:2]).upper() if w else '?')
def avatar(t,cls=''):return f"<span class='avatar {cls}' style='--h:{hue(t['slug'])}' aria-hidden=true>{initials(t['name'])}</span>"
def yn_badge(label,v,good=True):
  cls='tag-ok' if v is True and good else ('tag-accent' if v is True else '')
  return f"<span class='tag {cls}'>{label}: {yn(v)}</span>"
def head_block(h1,lede='',crumbs=None,extra=''):
  c=''
  if crumbs:c="<nav class=crumbs aria-label=Breadcrumb>"+'<span>/</span>'.join(f"<a href={h}>{e(n)}</a>" if h else f"<span>{e(n)}</span>" for n,h in crumbs)+"</nav>"
  return f"<section class=page-head><div class=wrap>{c}<h1>{h1}</h1>"+(f"<p class=lede>{lede}</p>" if lede else '')+extra+"</div></section>"
os.makedirs(f'{R}/site/tools',exist_ok=True);shutil.copyfile(f'{R}/assets/og-card.png',f'{R}/site/og-card.png');w=lambda p,s:open(f'{R}/site/{p}','w').write(s)
B={t['slug']:t for t in D}
CATS=[('open-source-ai-testing-tools.html','Open-source AI testing tools',lambda t:t['open_source'] is True,'Open-source AI test-automation tools and browser agents, with licenses and pricing as stated on each project page.'),
 ('free-ai-testing-tools.html','AI testing tools with a free plan',lambda t:t['free_tier'] is True,'AI test-automation tools that offer a free plan or are free to use, per each vendor\'s pricing page.'),
 ('playwright-ai-testing-tools.html','AI testing tools that work with Playwright',lambda t:any('playwright' in i.lower() for i in t['integrations']),'AI testing tools and agents built on or integrating with Playwright, from vendor and project pages.'),
 ('mobile-ai-testing-tools.html','AI testing tools for mobile apps',lambda t:any(k in ' '.join(t['tests']).lower() for k in ('mobile','android','ios')),'AI test-automation tools that list mobile, Android or iOS testing, per vendor pages.'),
 ('mcp-ai-testing-tools.html','AI testing tools with an MCP server',lambda t:any('mcp' in i.lower() for i in t['integrations']),'AI test-automation tools that ship or integrate an MCP server so coding agents can drive tests, per vendor and project pages.'),
 ('desktop-ai-testing-tools.html','AI testing tools for desktop apps',lambda t:any('desktop' in x.lower() for x in t['tests']),'AI test-automation tools that list desktop app testing (Windows, macOS or desktop apps), per vendor and project pages.'),
 ('api-ai-testing-tools.html','AI tools for API testing',lambda t:any('api' in x.lower() for x in t['tests']),'AI testing tools that list API testing, with pricing and open-source status from vendor and project pages.'),
 ('ai-unit-test-generation-tools.html','AI unit test generation tools',lambda t:any('unit' in x.lower() for x in t['tests']),'AI tools that generate unit tests from your code, with languages, pricing and open-source status from vendor and project pages.'),
 ('ai-pull-request-testing-tools.html','AI testing tools that test pull requests',lambda t:any(re.search(r'\bPRs?\b|pull request',i,re.I) for i in t['integrations']+t['tests']+[t['category'],t['pricing']]),'AI test-automation tools that run tests on pull requests (PR testing, PR previews or PR checks), per vendor and project pages.'),
 ('ai-testing-tools-with-public-pricing.html','AI testing tools with public pricing',lambda t:'$' in t['pricing'],'AI test-automation tools that publish dollar prices on their own pricing page (no sales call needed to see a number), as last checked.')]
VS=[('robonito','bugbrain'),('diffie','kifas'),('xtest','testgrid'),('verity','validate-qa'),('testifly','devassure'),('selora','autotesting'),('testwatch','testchimp'),('decipher','askui'),('optestra','sanitycheck'),('autosana','spur'),('thunders','rainforest-qa'),('bugshunter','contextqa'),('anytest','testoptim'),('tusk','diffblue'),('stagehand','browser-use'),('midscene','stagehand'),('playwright-mcp','stagehand'),('shortest','midscene'),('momentic','qa-tech'),('testrigor','testsigma'),('alumnium','midscene'),('testzeus-hercules','shortest'),('arbigent','midscene'),('maestro','arbigent'),('testerarmy-e2e','midscene'),('bug0','qa-wolf'),('donobu','momentic'),('ranger','testdriver'),('magnitude','stagehand'),('meticulous','checksum'),('optics-framework','maestro'),('agent-qa','testerarmy-e2e'),('autify-aximo','qa-tech'),('diffblue','keploy'),('testsprite','momentic')]
CHIP_LABEL={'open-source-ai-testing-tools.html':'Open source','free-ai-testing-tools.html':'Free plan','playwright-ai-testing-tools.html':'Playwright','mobile-ai-testing-tools.html':'Mobile','mcp-ai-testing-tools.html':'MCP server','desktop-ai-testing-tools.html':'Desktop','api-ai-testing-tools.html':'API','ai-unit-test-generation-tools.html':'Unit tests','ai-pull-request-testing-tools.html':'Pull requests','ai-testing-tools-with-public-pricing.html':'Public pricing'}
N=len(D);N_FREE=sum(t['free_tier'] is True for t in D);N_OS=sum(t['open_source'] is True for t in D)
LAST=max(t['last_checked'] for t in D)
def fmt_date(s):
  import datetime
  try:return datetime.date.fromisoformat(s).strftime('%-d %b %Y')
  except Exception:return s
def card(t):
  flags=' '.join(f"data-c{i}={1 if f(t) else 0}" for i,(_,_,f,_) in enumerate(CATS))
  tests=''.join(f"<span class=tag>{e(x)}</span>" for x in t['tests'][:3])
  search=' '.join([t['name'],t['slug'],t['category'],' '.join(t['tests']),t['pricing']]).lower()
  return (f"<article class=card data-os='{yn(t['open_source'])}' data-free='{yn(t['free_tier'])}' {flags} data-search=\"{e(search)}\">"
    f"<div class=card-top>{avatar(t)}<label class=cmp><input type=checkbox value={t['slug']} aria-label=\"Compare {e(t['name'])}\">Compare</label></div>"
    f"<h3><a href=tools/{t['slug']}.html>{e(t['name'])}</a></h3><p class=cat>{e(t['category'])}</p>"
    f"<div class=badges>{yn_badge('Free tier',t['free_tier'])}{yn_badge('Open source',t['open_source'])}{tests}</div>"
    f"<p class=price title=\"{e(t['pricing'])}\">{e(t['pricing'])}</p>"
    f"<div class=card-foot><span class=mono>Checked {e(t['last_checked'])}</span><span class=go>View details →</span></div></article>")
chips=''.join(f"<button type=button class=chip data-c={i} aria-pressed=false>{e(CHIP_LABEL[fn])}<small>{sum(1 for t in D if f(t))}</small></button>" for i,(fn,_,f,_) in enumerate(CATS))
SEARCH_ICON="<svg width=18 height=18 viewBox='0 0 24 24' fill=none stroke=currentColor stroke-width=2 stroke-linecap=round aria-hidden=true><circle cx=11 cy=11 r=7></circle><path d='m20 20-3.5-3.5'></path></svg>"
HOME_JS=r"""<script>(function(){
var cards=[].slice.call(document.querySelectorAll('#grid .card')),chips=[].slice.call(document.querySelectorAll('.chip'));
var q=document.getElementById('q'),os=document.getElementById('os'),fr=document.getElementById('fr'),cnt=document.getElementById('count'),empty=document.getElementById('empty'),active=null;
function f(){var s=q.value.trim().toLowerCase(),o=os.value,r=fr.value,n=0;cards.forEach(function(c){var ok=(!s||c.dataset.search.indexOf(s)>-1)&&(!o||c.dataset.os===o)&&(!r||c.dataset.free===r)&&(active===null||c.getAttribute('data-c'+active)==='1');c.hidden=!ok;if(ok)n++});cnt.textContent=n+' of '+cards.length+' tools';empty.style.display=n?'none':'block'}
chips.forEach(function(ch){ch.addEventListener('click',function(){var i=+ch.dataset.c;active=(active===i)?null:i;chips.forEach(function(x){x.setAttribute('aria-pressed',(+x.dataset.c===active)?'true':'false')});f()})});
[q,os,fr].forEach(function(el){el.addEventListener('input',f)});
var tray=document.getElementById('tray'),tn=document.getElementById('trayn');
function sel(){return [].slice.call(document.querySelectorAll('#grid input:checked')).map(function(c){return c.value})}
function upd(){var s=sel();tray.hidden=!s.length;tn.textContent=s.length+' selected'}
document.getElementById('grid').addEventListener('change',upd);
document.getElementById('cmpbtn').addEventListener('click',function(){location='compare.html#'+sel().join(',')});
document.getElementById('trayclear').addEventListener('click',function(){[].forEach.call(document.querySelectorAll('#grid input:checked'),function(c){c.checked=false});upd()});
f();
})()</script>"""
idx=f"""<section class=hero><div class=wrap>
<p class=eyebrow>Independent AI testing tool directory</p>
<h1>Find the right AI testing tool, <em>with the facts side by side.</em></h1>
<p class=lede>Pricing, free tiers, open-source status and integrations for {N} AI test-automation tools and agents, taken from each vendor's or project's own public page and re-checked automatically every week.</p>
<div class=hero-cta><a class='btn btn-light' href=#directory>Browse {N} tools</a><a class='btn btn-outline-light' href=compare.html>Compare side by side</a></div>
<div class=stats><div class=stat><b>{N}</b><span>tools tracked</span></div><div class=stat><b>{N_FREE}</b><span>with a free tier</span></div><div class=stat><b>{N_OS}</b><span>open source</span></div><div class=stat><b>Weekly</b><span>automated vendor checks · last {e(fmt_date(LAST))}</span></div></div>
</div></section>
<div class=wrap>
<div class=finder id=directory><div class=finder-box>
<div class=search-row><div class=search>{SEARCH_ICON}<input id=q type=search placeholder="Search tools, categories, test types, pricing…" aria-label="Search tools"></div>
<label class=sel><select id=os aria-label="Open source filter"><option value=''>Open source: any</option><option>yes</option><option>no</option></select></label>
<label class=sel><select id=fr aria-label="Free tier filter"><option value=''>Free tier: any</option><option>yes</option><option>no</option><option>?</option></select></label></div>
<div class=chips role=group aria-label="Filter by category">{chips}</div>
</div></div>
<aside class=sponsor-strip aria-label="Sponsorship"><span class='tag tag-sponsor'>Sponsored / Featured</span><p><b>Featured placement is open for sponsorship.</b> Sponsored listings are always labelled and never change directory data or ordering.</p><a class=more href=sponsor.html>See sponsor options →</a></aside>
<section class=section><div class=section-head><h2>All tools</h2><span class=count id=count>{N} of {N} tools</span></div>
<div class=grid id=grid>{''.join(card(t) for t in D)}</div>
<p class=empty id=empty>No tools match these filters. Try a different search or clear a filter.</p></section>
<div class=guides-row><div class=panel><h2>Browse by category</h2><ul class=linklist>{''.join(f"<li><a href={fn}>{e(t)}<span>→</span></a></li>" for fn,t,_,_ in CATS)}</ul></div>
<div class=panel><h2>Popular comparisons</h2><ul class=linklist>{''.join(f"<li><a href={a}-vs-{b}.html>{e(B[a]['name'])} vs {e(B[b]['name'])}<span>→</span></a></li>" for a,b in VS[:10])}</ul><p style="margin:12px 0 0"><a href=guides.html>All guides and comparisons →</a></p></div></div>
</div>
<div class=tray id=tray hidden><span id=trayn>0 selected</span><button type=button class='btn btn-sm' id=cmpbtn>Compare selected</button><button type=button class=link id=trayclear>Clear</button></div>
{HOME_JS}"""
HOME_LD={"@context":"https://schema.org","@graph":[
 {"@type":"WebSite","@id":SITE+"#website","name":"AgentQA","url":SITE,"description":DESC},
 {"@type":"ItemList","name":"AI test-automation tools and agents tracked by AgentQA","numberOfItems":len(D),
  "itemListElement":[{"@type":"ListItem","position":i+1,"name":t['name'],"url":f"{SITE}tools/{t['slug']}.html"} for i,t in enumerate(D)]}]}
w('index.html',page('AI test-automation tools & agents directory',idx,schema=HOME_LD,nav='dir'))
LABELS={'name':'Name','url':'Website','category':'Category','tests':'Tests','pricing':'Pricing','free_tier':'Free tier','open_source':'Open source','integrations':'Integrations','source':'Source','last_checked':'Last checked','license':'License'}
def val(k,v):
  if isinstance(v,list):return e(', '.join(v))
  if v in (True,False,None) and not isinstance(v,str):return yn(v)
  if k in ('url','source') and str(v).startswith('http'):return f"<a href='{e(v)}' rel=nofollow>{e(v)}</a>"
  return e(v)
for t in D:
  rel=[(a,b) for a,b in VS if t['slug'] in (a,b)]
  kv=''.join(f"<tr><th scope=row>{LABELS.get(k,k.replace('_',' '))}</th><td>{val(k,v)}</td></tr>" for k,v in t.items() if k!='slug')
  side=(f"<div class=panel><h2>At a glance</h2><div class=badges>{yn_badge('Free tier',t['free_tier'])}{yn_badge('Open source',t['open_source'])}</div>"
        f"<p class=muted style='font-size:14px;margin:0'>Last checked <span class=mono>{e(t['last_checked'])}</span>. '?' means a fact was not verified.</p></div>")
  if rel:
    side+=("<div class=panel><h2>Comparisons</h2><ul class=linklist>"+''.join(f"<li><a href=../{a}-vs-{b}.html>{e(B[a]['name'])} vs {e(B[b]['name'])}<span>→</span></a></li>" for a,b in rel)+"</ul></div>")
  side+=f"<div class=panel><h2>Guides</h2><ul class=linklist><li><a href=../guides.html>All category guides<span>→</span></a></li><li><a href=../compare.html#{t['slug']}>Compare with other tools<span>→</span></a></li></ul></div>"
  hero_extra=(f"<div class=badges style='margin-top:14px'>{yn_badge('Free tier',t['free_tier'])}{yn_badge('Open source',t['open_source'])}</div>"
    f"<div class=tool-actions><a class='btn btn-primary' href='{e(t['url'])}' rel=nofollow>Visit site ↗</a><a class='btn btn-ghost' href='{e(t['source'])}' rel=nofollow>Source page ↗</a><a class='btn btn-ghost' href='../compare.html#{t['slug']}'>Compare</a></div>")
  b=(f"<section class=page-head><div class=wrap><nav class=crumbs aria-label=Breadcrumb><a href=../index.html>Directory</a><span>/</span><span>{e(t['name'])}</span></nav>"
     f"<div class=tool-hero>{avatar(t)}<div><h1>{e(t['name'])}</h1><p class=lede>{e(t['category'])}</p>{hero_extra}</div></div></div></section>"
     f"<div class=wrap><div class='content layout'><div class=table-wrap><table class=kv>{kv}</table></div><aside class=side>{side}</aside></div></div>")
  w(f"tools/{t['slug']}.html",page(t['name']+': pricing, free tier & features',b,'../',f"{t['name']} ({t['category']}): pricing, free tier, open-source status and integrations, from the vendor's own page.",f"tools/{t['slug']}.html",
    schema={"@context":"https://schema.org","@type":"SoftwareApplication","name":t['name'],"description":t['category'],"url":t['url'],
            "applicationCategory":"DeveloperApplication","applicationSubCategory":t['category'],"mainEntityOfPage":f"{SITE}tools/{t['slug']}.html"}))
w('data.json',json.dumps(D))
CMP_JS=r"""<script>fetch('data.json').then(r=>r.json()).then(d=>{
var esc=function(s){return String(s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})};
var yn=function(v){return v===true?'yes':(v===false?'no':'?')};
var s=location.hash.slice(1).split(',').filter(Boolean);var t=d.filter(x=>s.includes(x.slug));if(!t.length)t=d.slice(0,3);
var k=['category','tests','pricing','free_tier','open_source','integrations','last_checked','source'];
var lab={free_tier:'free tier',open_source:'open source',last_checked:'last checked'};
document.getElementById('c').innerHTML="<div class='table-wrap'><table class=vs><tr><th></th>"+t.map(x=>"<th><a href='tools/"+encodeURIComponent(x.slug)+".html'>"+esc(x.name)+"</a></th>").join('')+"</tr>"+k.map(f=>"<tr><th scope=row>"+(lab[f]||f)+"</th>"+t.map(x=>"<td>"+(Array.isArray(x[f])?esc(x[f].join(', ')):(f==='source'?"<a href='"+esc(x[f])+"' rel=nofollow>"+esc(x[f])+"</a>":((x[f]===true||x[f]===false||x[f]==null)?yn(x[f]):esc(x[f]))))+"</td>").join('')+"</tr>").join('')+"</table></div>";
var pick=document.getElementById('pick');if(pick){pick.innerHTML=d.map(x=>"<option value='"+esc(x.slug)+"'>"+esc(x.name)+"</option>").join('');
document.getElementById('addbtn').onclick=function(){var v=pick.value;var cur=location.hash.slice(1).split(',').filter(Boolean);if(!cur.length)cur=t.map(x=>x.slug);if(cur.indexOf(v)<0)cur.push(v);location.hash=cur.join(',')};
document.getElementById('resetbtn').onclick=function(){location.hash=d.slice(0,3).map(x=>x.slug).join(',')};}
}).catch(function(){document.getElementById('c').innerHTML='<p class=note>Comparison data could not be loaded.</p>'});
window.addEventListener('hashchange',function(){location.reload()});</script>"""
cmp_body=(head_block('Side-by-side compare','Compare AI test-automation tools on category, pricing, free tier, open-source status and integrations. Pick tools on the <a href=index.html#directory>directory</a>, or add one below.',[('Directory','index.html'),('Compare',None)],
  "<div class=tool-actions><label class=sel><select id=pick aria-label='Add a tool to compare'></select></label><button type=button class='btn btn-dark' id=addbtn>Add to comparison</button><button type=button class='btn btn-ghost' id=resetbtn>Reset</button></div>")
  +f"<div class=wrap><div class=content><div id=c></div><p class=muted style='margin-top:14px;font-size:14px'>Facts come only from each vendor's or project's own page. No ratings or reviews; '?' means not verified. See also the <a href=guides.html>X vs Y comparison pages</a>.</p></div></div>{CMP_JS}")
w('compare.html',page('Compare AI testing tools side by side',cmp_body,'','Side-by-side comparison of AI test-automation tools: category, pricing, free tier, open-source status and integrations.','compare.html',nav='cmp'))
if ch:
  days={}
  for c in ch[::-1][:50]:days.setdefault(c['date'],[]).append(c)
  slug_by_name={t['name']:t['slug'] for t in D}
  chg=''.join(f"<section class=day><h2><span>{e(fmt_date(d))}</span><span>{len(L)} change{'s' if len(L)!=1 else ''}</span></h2><ul>"+''.join(
     "<li><span>"+(f"<a href=tools/{slug_by_name[c['name']]}.html><b>{e(c['name'])}</b></a>" if c['name'] in slug_by_name else f"<b>{e(c['name'])}</b>")+f" <span class=what>— {e(c['what'])}</span></span><a class=mono href='{e(c['url'])}' rel=nofollow>source page ↗</a></li>" for c in L)+"</ul></section>" for d,L in days.items())
  chg=f"<div class=timeline>{chg}</div>"
else:chg="<p class=note>No changes detected yet. Baseline captured 2026-10-16.</p>"
w('changes.html',page('What changed: AI testing tool pricing & page changes',head_block('What changed','Pricing and page changes detected on AI test-automation tool vendor pages by the weekly automated re-check. Showing the 50 most recent.',[('Directory','index.html'),('Changes',None)])+f"<div class=wrap><div class=content>{chg}</div></div>",'','Pricing and page changes detected on AI test-automation tool vendor pages, re-checked automatically.','changes.html',nav='chg'))
about_body=(head_block('About &amp; sponsor disclosure','An independent directory of AI test-automation tools and agents.',[('Directory','index.html'),('About',None)])
 +f"""<div class=wrap><div class='content prose'><p>AgentQA is an independent directory of AI test-automation tools. Data comes from each vendor's public pages and is re-checked automatically.</p>
<p class=note><b>Disclosure (placeholder):</b> We currently have no sponsors and no affiliate links. If that changes, sponsored listings will be clearly labeled 'Sponsored' and will never change factual data or ordering of non-sponsored entries.</p>
<div class=two><div class=panel><h2>How the data is kept current</h2><ol class=steps><li><span>Each listing records facts from the vendor's or project's own public page.</span></li><li><span>Source pages are re-checked automatically every week and changes are logged on <a href=changes.html>What changed</a>.</span></li><li><span>'?' means a fact was not verified. There are no ratings or reviews.</span></li></ol></div>
<div class=panel><h2>Machine-readable</h2><ul class=linklist><li><a href=data.json>data.json<span>→</span></a></li><li><a href=llms.txt>llms.txt<span>→</span></a></li><li><a href=sitemap.xml>sitemap.xml<span>→</span></a></li></ul></div></div>
<p style='margin-top:24px'>Sponsorship and tool submissions: <a href=sponsor.html>Sponsor &amp; Submit</a>. AgentQA is maintained by SanFire Engineering.</p></div></div>""")
w('about.html',page('About & disclosure',about_body,'','About AgentQA, an independent directory of AI test-automation tools, and its sponsor disclosure.','about.html',nav='about'))
def tbl(L):return "<div class=table-wrap><table><tr><th>Tool</th><th>Category</th><th>Tests</th><th>Pricing</th><th>Free tier</th><th>Open source</th><th>Checked</th></tr>"+''.join(f"<tr><td><a href=tools/{t['slug']}.html>{e(t['name'])}</a></td><td>{e(t['category'])}</td><td>{e(', '.join(t['tests']))}</td><td>{e(t['pricing'])}</td><td>{yn(t['free_tier'])}</td><td>{yn(t['open_source'])}</td><td><span class=mono>{t['last_checked']}</span></td></tr>" for t in L)+"</table></div>"
F=['category','tests','pricing','free_tier','open_source','integrations','last_checked']
def vs(a,b):
  r=''.join(f"<tr><th scope=row>{k.replace('_',' ')}</th>"+''.join(f"<td>{e(', '.join(x[k]) if isinstance(x[k],list) else yn(x[k]) if x[k] in (True,False,None) else x[k])}</td>" for x in (a,b))+"</tr>" for k in F)
  r+="<tr><th scope=row>source</th>"+''.join(f"<td><a href='{e(x['source'])}' rel=nofollow>{e(x['source'])}</a></td>" for x in (a,b))+"</tr>"
  cols=''.join(f"<div class=panel style='display:flex;gap:14px;align-items:center'>{avatar(x)}<div><b style='font-size:18px'><a href=tools/{x['slug']}.html style='color:inherit'>{e(x['name'])}</a></b><div class=badges style='margin:6px 0 0'>{yn_badge('Free tier',x['free_tier'])}{yn_badge('Open source',x['open_source'])}</div></div></div>" for x in (a,b))
  return (head_block(f"{e(a['name'])} vs {e(b['name'])}","Side-by-side facts taken only from each vendor's or project's own page (last checked dates shown). No ratings or reviews; '?' means not verified.",[('Directory','index.html'),('Guides','guides.html'),(f"{a['name']} vs {b['name']}",None)])
    +f"<div class=wrap><div class=content><div class=two style='margin:0 0 18px'>{cols}</div><div class=table-wrap><table class=vs><tr><th></th><th><a href=tools/{a['slug']}.html>{e(a['name'])}</a></th><th><a href=tools/{b['slug']}.html>{e(b['name'])}</a></th></tr>{r}</table></div>"
    +f"<aside class=sponsor-strip><span class='tag tag-sponsor'>Sponsored / Featured</span><p>Want your tool featured next to comparisons like this? Placements are labelled and never change the facts.</p><a class=more href=sponsor.html>Sponsor options →</a></aside></div></div>")
G=[]
for fn,t,f,d in CATS:
  L=[x for x in D if f(x)];G.append((fn,t));w(fn,page(t,head_block(f"{e(t)} <span class=muted style='font-weight:500'>({len(L)})</span>",e(d),[('Directory','index.html'),('Guides','guides.html'),(t,None)])+f"<div class=wrap><div class=content>{tbl(L)}</div></div>",'',f"{len(L)} {d if d[:2]=='AI' else d[0].lower()+d[1:]}",fn,nav='guides'))
for a,b in VS:
  fn=f"{a}-vs-{b}.html";t=f"{B[a]['name']} vs {B[b]['name']}";G.append((fn,t))
  VS_LD={"@context":"https://schema.org","@type":"WebPage","name":t,"url":SITE+fn,
   "description":f"{t}: category, pricing, free tier, open-source status and integrations compared side by side, from official pages.",
   "mainEntity":{"@type":"ItemList","numberOfItems":2,"itemListElement":[
     {"@type":"ListItem","position":i+1,"item":{"@type":"SoftwareApplication","name":x['name'],"url":x['url'],"applicationCategory":"DeveloperApplication",
      "sameAs":f"{SITE}tools/{x['slug']}.html"}} for i,x in enumerate((B[a],B[b]))]}}
  w(fn,page(t+': pricing, features & open source compared',vs(B[a],B[b]),'',f"{t}: category, pricing, free tier, open-source status and integrations compared side by side, from official pages.",fn,schema=VS_LD,nav='guides'))
guides_body=(head_block('Guides','Category lists and X vs Y comparisons of AI test-automation tools, generated from verified vendor data.',[('Directory','index.html'),('Guides',None)])
 +"<div class=wrap><div class=content><h2>Category guides</h2><div class=guide-grid>"+''.join(f"<a href={fn}>{e(t)}<small>{sum(1 for x in D if f(x))} tools</small></a>" for fn,t,f,_ in CATS)+"</div>"
 +"<h2>Comparisons</h2><div class=guide-grid>"+''.join(f"<a href={a}-vs-{b}.html>{e(B[a]['name'])} vs {e(B[b]['name'])}<small>Side-by-side facts</small></a>" for a,b in VS)+"</div></div></div>")
w('guides.html',page('Guides: AI testing tool categories & comparisons',guides_body,'','Category lists and X vs Y comparisons of AI test-automation tools, generated from verified vendor data.','guides.html',nav='guides'))
SPONSOR_LD={"@context":"https://schema.org","@type":"WebPage","name":"Sponsor & Submit","url":SITE+"sponsor.html",
  "description":"Sponsored and featured listing options on AgentQA, and how to submit or update a tool."}
PKGS=[('Featured Tool Placement','A labelled sponsored block highlighting one tool, shown separately from the directory table.',True),
      ('Category Sponsor','A labelled sponsor credit on one category guide page.',False),
      ('Weekly Digest Sponsor','A labelled sponsor slot in a future weekly digest of tool changes, once a newsletter is running.',False)]
pkgs=''.join(f"<div class='pkg{' feature' if feat else ''}'><div><span class='tag tag-sponsor'>Sponsored / Featured Listing</span></div><h3>{n}</h3><span class=kind>Clearly labelled placement</span><p>{d}</p><span class=status>Open for sponsorship</span><a class='btn {'btn-primary' if feat else 'btn-dark'}' href=\"{CONTACT}\" rel=nofollow>Enquire to book</a></div>" for n,d,feat in PKGS)
sponsor=(f"""<section class=hero style='padding:60px 0 56px'><div class=wrap><p class=eyebrow>Sponsor &amp; Submit</p><h1>Feature your AI testing tool <em>on AgentQA.</em></h1>
<p class=lede>AgentQA is an independent directory of {N} AI test-automation tools and agents. The sponsored slots below are <b>open for sponsorship</b>; none is booked yet. Every paid placement will be clearly labelled <b>Sponsored</b>.</p>
<div class=hero-cta style='margin-bottom:0'><a class='btn btn-light' href="{CONTACT}" rel=nofollow>Enquire to book</a><a class='btn btn-outline-light' href="#submit">Submit or update a tool</a></div></div></section>
<div class=wrap><div class=content>
<div class=stats style='max-width:none;margin:-76px 0 36px;position:relative;grid-template-columns:repeat(4,minmax(0,1fr))' id=spstats>
<div class=panel style='padding:16px 18px'><b style='display:block;font-size:28px;letter-spacing:-.02em'>{N}</b><span class=muted style='font-size:13.5px'>tools tracked</span></div>
<div class=panel style='padding:16px 18px'><b style='display:block;font-size:28px;letter-spacing:-.02em'>{len(CATS)}</b><span class=muted style='font-size:13.5px'>category guides</span></div>
<div class=panel style='padding:16px 18px'><b style='display:block;font-size:28px;letter-spacing:-.02em'>{len(VS)}</b><span class=muted style='font-size:13.5px'>X vs Y comparison pages</span></div>
<div class=panel style='padding:16px 18px'><b style='display:block;font-size:28px;letter-spacing:-.02em'>Weekly</b><span class=muted style='font-size:13.5px'>automated vendor checks</span></div></div>
<h2 id=options>Sponsored / Featured Listing options</h2>
<div class=pkgs>{pkgs}</div>
<p class=note style='margin-top:22px'><b>Editorial independence:</b> sponsorship never changes the factual data on any listing, and never changes the ordering of non-sponsored entries. Sponsored placements are always labelled. See <a href=about.html>About &amp; disclosure</a>.</p>
<div class=two>
<div class=panel id=submit><h2 style='margin-top:0'>Submit or Update a Tool</h2>
<p>Building an AI testing tool or agent that is not listed, or spotted an out-of-date fact? Send the tool name and its official page. Listings are added or corrected only from the vendor's or project's own public pages.</p>
<ol class=steps><li><span>Send the tool name and its official page.</span></li><li><span>Facts are recorded only from the vendor's or project's own public pages.</span></li><li><span>The listing joins the weekly automated re-check.</span></li></ol>
<p style='margin-bottom:0;margin-top:16px'><a class='btn btn-ghost' href="{CONTACT}" rel=nofollow>Submit or update a tool</a></p></div>
<div class=panel><h2 style='margin-top:0'>How booking works</h2>
<ol class=steps><li><span>Enquire via the <a href="{CONTACT}" rel=nofollow>SanFire contact page</a> and name the placement.</span></li><li><span>We confirm availability and details by reply.</span></li><li><span>Your placement goes live clearly labelled <b>Sponsored</b>.</span></li></ol></div></div>
<div class=cta-dark style='margin-top:36px'><div><h2>Need help testing AI agents?</h2><p>AgentQA is maintained by SanFire Engineering. SanFire (OPC) Private Limited builds QA and release checks for AI agents; <a href="{PROOFGATE}">ProofGate</a> is its evidence-gate project for agent work. To discuss a QA engagement, use the <a href="{CONTACT}" rel=nofollow>SanFire contact page</a>.</p></div>
<div style='display:flex;gap:10px;flex-wrap:wrap'><a class='btn btn-light' href="{PROOFGATE}">See ProofGate</a><a class='btn btn-outline-light' href="{CONTACT}" rel=nofollow>Contact SanFire</a></div></div>
</div></div>""")
w('sponsor.html',page('Sponsor & Submit',sponsor,'',"Sponsor or feature a listing on AgentQA, or submit or update an AI testing tool. Sponsored placements are clearly labelled and never change directory data.",'sponsor.html',schema=SPONSOR_LD))
L=["# AgentQA","",f"> {DESC}","",
 f"AgentQA tracks {len(D)} AI test-automation tools and agents. Each listing records category, test types, pricing, free tier, open-source status, integrations and the date the vendor or project page was last checked. '?' means a fact was not verified. There are no ratings or reviews.",
 "","## Key pages","",
 f"- [Home: all tracked tools]({SITE})",
 f"- [Compare tools side by side]({SITE}compare.html)",
 f"- [Guides: categories and comparisons]({SITE}guides.html)",
 f"- [What changed]({SITE}changes.html)",
 f"- [About & disclosure]({SITE}about.html)",
 f"- [Sponsor & Submit]({SITE}sponsor.html)",
 "","## Category guides",""]
L+= [f"- [{t}]({SITE}{fn})" for fn,t,_,_ in CATS]
L+=["","## Comparison pages",""]
L+=[f"- [{B[a]['name']} vs {B[b]['name']}]({SITE}{a}-vs-{b}.html)" for a,b in VS]
L+=["","## Tracked tools",""]
L+=[f"- [{t['name']}]({SITE}tools/{t['slug']}.html)" for t in D]
L+=["","## Sponsor, submissions and contact","",
 f"- Sponsored / Featured Listing options are open for sponsorship and are always labelled: [Sponsor & Submit]({SITE}sponsor.html)",
 f"- Submit or update a tool, or enquire about sponsorship: {CONTACT}",
 f"- AgentQA is maintained by SanFire Engineering. Agent QA and release checks: {PROOFGATE}",
 "","## Machine-readable data","",
 f"- [data.json]({SITE}data.json)",f"- [sitemap.xml]({SITE}sitemap.xml)",""]
w('llms.txt','\n'.join(L))
w('googled5324eca40acbf99.html','google-site-verification: googled5324eca40acbf99.html')  # Search Console
w('robots.txt',f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n")
w('CNAME','agentqa.sanfire.in\n')
print('built',len(D),'tools,',len(G),'guide pages + sitemap')
