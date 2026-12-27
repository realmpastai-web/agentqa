import json,html,os,re
R=os.path.dirname(os.path.abspath(__file__));D=json.load(open(f'{R}/data/tools.json'))
ch=json.load(open(f'{R}/data/changes.json')) if os.path.exists(f'{R}/data/changes.json') else []
e=lambda s:html.escape(str(s))
CSS="body{font:15px system-ui;max-width:1100px;margin:auto;padding:1em}table{border-collapse:collapse;width:100%}td,th{border-bottom:1px solid #ddd;padding:6px;text-align:left}nav a{margin-right:1em}.note{background:#f6f6f6;padding:.6em}"
SITE='https://agentqa.sanfire.in/'
DESC='Independent directory of AI test-automation tools and agents: pricing, free tiers, open-source status and integrations from vendor pages.'
CONTACT='https://sanfire.in/contact.html';PROOFGATE='https://sanfire.in/proofgate'
def ld(o):return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')+'</script>'
def page(t,b,p='',d='',path='',schema=None):
  desc=d or DESC;url=SITE+path;title=f"{t} | AgentQA"
  og=(f"<meta property='og:title' content=\"{e(title)}\"><meta property='og:description' content=\"{e(desc)}\"><meta property='og:url' content=\"{e(url)}\">"
      f"<meta property='og:type' content='website'><meta property='og:site_name' content='AgentQA'><meta name='twitter:card' content='summary'><meta name='twitter:title' content=\"{e(title)}\"><meta name='twitter:description' content=\"{e(desc)}\">")
  nav=(f"<nav><a href={p}index.html><b>AgentQA</b></a><a href={p}compare.html>Compare</a><a href={p}guides.html>Guides</a><a href={p}changes.html>What changed</a>"
       f"<a href={p}about.html>About & disclosure</a><a href={p}sponsor.html>Sponsor & Submit</a></nav>")
  foot=(f"<hr><p class=note>Weekly AI-testing tool changes: see <a href={p}changes.html>What changed</a>. "
        f"Want a tool added or updated, or to sponsor a clearly labelled placement? <a href={p}sponsor.html>Sponsor / Submit a tool</a>.</p>"
        f"<p><small>Facts from vendors' public pages; check source links. <a href={p}sponsor.html>Sponsor / Submit a tool</a></small></p>")
  return (f"<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content='width=device-width'><title>{e(title)}</title>"
          f"<meta name=description content=\"{e(desc)}\"><link rel=canonical href=\"{e(url)}\">{og}{ld(schema) if schema else ''}<style>{CSS}</style>{nav}{b}{foot}")
yn=lambda v:'yes' if v else ('no' if v is False else '?')
rows=''.join(f"<tr data-cat='{e(t['category'])}' data-os='{yn(t['open_source'])}' data-free='{yn(t['free_tier'])}'><td><input type=checkbox value={t['slug']}></td><td><a href=tools/{t['slug']}.html>{e(t['name'])}</a></td><td>{e(t['category'])}</td><td>{e(', '.join(t['tests']))}</td><td>{yn(t['free_tier'])}</td><td>{yn(t['open_source'])}</td><td>{t['last_checked']}</td></tr>" for t in D)
idx=f"""<h1>AI test-automation tools & agents</h1><p>{len(D)} tools tracked.</p><input id=q placeholder='Search…'> <select id=os><option value=''>Open source: any<option>yes<option>no</select> <select id=fr><option value=''>Free tier: any<option>yes<option>no<option>?</select> <button onclick="location='compare.html#'+[...document.querySelectorAll('input:checked')].map(c=>c.value).join(',')">Compare selected</button>
<table><thead><tr><th></th><th>Tool</th><th>Category</th><th>Tests</th><th>Free tier</th><th>Open source</th><th>Checked</th></tr></thead><tbody id=tb>{rows}</tbody></table>
<script>function f(){{let q=document.getElementById('q').value.toLowerCase(),o=document.getElementById('os').value,r=document.getElementById('fr').value;for(const t of document.querySelectorAll('#tb tr'))t.hidden=!(t.textContent.toLowerCase().includes(q)&&(!o||t.dataset.os==o)&&(!r||t.dataset.free==r))}}['q','os','fr'].forEach(i=>document.getElementById(i).oninput=f)</script>"""
os.makedirs(f'{R}/site/tools',exist_ok=True);w=lambda p,s:open(f'{R}/site/{p}','w').write(s)
HOME_LD={"@context":"https://schema.org","@graph":[
 {"@type":"WebSite","@id":SITE+"#website","name":"AgentQA","url":SITE,"description":DESC},
 {"@type":"ItemList","name":"AI test-automation tools and agents tracked by AgentQA","numberOfItems":len(D),
  "itemListElement":[{"@type":"ListItem","position":i+1,"name":t['name'],"url":f"{SITE}tools/{t['slug']}.html"} for i,t in enumerate(D)]}]}
w('index.html',page('AI test-automation tools & agents directory',idx,schema=HOME_LD))
for t in D:
  b=f"<h1>{e(t['name'])}</h1><table>"+''.join(f"<tr><th>{k}</th><td>{e(', '.join(v) if isinstance(v,list) else yn(v) if v in (True,False,None) else v)}</td></tr>" for k,v in t.items() if k!='slug')+f"</table><p><a href='{e(t['url'])}' rel=nofollow>Visit site</a> · <a href='{e(t['source'])}'>Source</a></p>"
  w(f"tools/{t['slug']}.html",page(t['name']+': pricing, free tier & features',b,'../',f"{t['name']} ({t['category']}): pricing, free tier, open-source status and integrations, from the vendor's own page.",f"tools/{t['slug']}.html",
    schema={"@context":"https://schema.org","@type":"SoftwareApplication","name":t['name'],"description":t['category'],"url":t['url'],
            "applicationCategory":"DeveloperApplication","applicationSubCategory":t['category'],"mainEntityOfPage":f"{SITE}tools/{t['slug']}.html"}))
w('data.json',json.dumps(D))
w('compare.html',page('Compare AI testing tools side by side',"<h1>Side-by-side compare</h1><p>Pick tools on the home page, or edit the URL hash (slugs, comma-separated).</p><div id=c></div><script>fetch('data.json').then(r=>r.json()).then(d=>{let s=location.hash.slice(1).split(',').filter(Boolean);let t=d.filter(x=>s.includes(x.slug));if(!t.length)t=d.slice(0,3);let k=['category','tests','pricing','free_tier','open_source','integrations','last_checked','source'];document.getElementById('c').innerHTML='<table><tr><th></th>'+t.map(x=>'<th>'+x.name+'</th>').join('')+'</tr>'+k.map(f=>'<tr><th>'+f+'</th>'+t.map(x=>'<td>'+(Array.isArray(x[f])?x[f].join(', '):x[f])+'</td>').join('')+'</tr>').join('')+'</table>'})</script>",'','Side-by-side comparison of AI test-automation tools: category, pricing, free tier, open-source status and integrations.','compare.html'))
w('changes.html',page('What changed: AI testing tool pricing & page changes',"<h1>What changed this week</h1>"+("<ul>"+''.join(f"<li>{e(c['date'])} — <b>{e(c['name'])}</b>: {e(c['what'])} (<a href='{e(c['url'])}'>page</a>)</li>" for c in ch[::-1][:50])+"</ul>" if ch else "<p>No changes detected yet. Baseline captured 2026-10-16.</p>"),'','Pricing and page changes detected on AI test-automation tool vendor pages, re-checked automatically.','changes.html'))
w('about.html',page('About & disclosure',"<h1>About & sponsor disclosure</h1><p>AgentQA is an independent directory of AI test-automation tools. Data comes from each vendor's public pages and is re-checked automatically.</p><p class=note><b>Disclosure (placeholder):</b> We currently have no sponsors and no affiliate links. If that changes, sponsored listings will be clearly labeled 'Sponsored' and will never change factual data or ordering of non-sponsored entries.</p><p>Sponsorship and tool submissions: <a href=sponsor.html>Sponsor &amp; Submit</a>.</p>",'','About AgentQA, an independent directory of AI test-automation tools, and its sponsor disclosure.','about.html'))
# --- guide pages: category lists + X vs Y, generated only from data/tools.json ---
B={t['slug']:t for t in D}
def tbl(L):return "<table><tr><th>Tool</th><th>Category</th><th>Tests</th><th>Pricing</th><th>Free tier</th><th>Open source</th><th>Checked</th></tr>"+''.join(f"<tr><td><a href=tools/{t['slug']}.html>{e(t['name'])}</a></td><td>{e(t['category'])}</td><td>{e(', '.join(t['tests']))}</td><td>{e(t['pricing'])}</td><td>{yn(t['free_tier'])}</td><td>{yn(t['open_source'])}</td><td>{t['last_checked']}</td></tr>" for t in L)+"</table>"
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
F=['category','tests','pricing','free_tier','open_source','integrations','last_checked']
def vs(a,b):
  r=''.join(f"<tr><th>{k.replace('_',' ')}</th>"+''.join(f"<td>{e(', '.join(x[k]) if isinstance(x[k],list) else yn(x[k]) if x[k] in (True,False,None) else x[k])}</td>" for x in (a,b))+"</tr>" for k in F)
  r+="<tr><th>source</th>"+''.join(f"<td><a href='{e(x['source'])}' rel=nofollow>{e(x['source'])}</a></td>" for x in (a,b))+"</tr>"
  return f"<h1>{e(a['name'])} vs {e(b['name'])}</h1><p>Side-by-side facts taken only from each vendor's or project's own page (last checked dates shown). No ratings or reviews; '?' means not verified.</p><table><tr><th></th><th><a href=tools/{a['slug']}.html>{e(a['name'])}</a></th><th><a href=tools/{b['slug']}.html>{e(b['name'])}</a></th></tr>{r}</table>"
G=[]
for fn,t,f,d in CATS:
  L=[x for x in D if f(x)];G.append((fn,t));w(fn,page(t,f"<h1>{e(t)} ({len(L)})</h1><p>{e(d)}</p>"+tbl(L),'',f"{len(L)} {d if d[:2]=='AI' else d[0].lower()+d[1:]}",fn))
for a,b in VS:
  fn=f"{a}-vs-{b}.html";t=f"{B[a]['name']} vs {B[b]['name']}";G.append((fn,t))
  VS_LD={"@context":"https://schema.org","@type":"WebPage","name":t,"url":SITE+fn,
   "description":f"{t}: category, pricing, free tier, open-source status and integrations compared side by side, from official pages.",
   "mainEntity":{"@type":"ItemList","numberOfItems":2,"itemListElement":[
     {"@type":"ListItem","position":i+1,"item":{"@type":"SoftwareApplication","name":x['name'],"url":x['url'],"applicationCategory":"DeveloperApplication",
      "sameAs":f"{SITE}tools/{x['slug']}.html"}} for i,x in enumerate((B[a],B[b]))]}}
  w(fn,page(t+': pricing, features & open source compared',vs(B[a],B[b]),'',f"{t}: category, pricing, free tier, open-source status and integrations compared side by side, from official pages.",fn,schema=VS_LD))
w('guides.html',page('Guides: AI testing tool categories & comparisons',"<h1>Guides</h1><ul>"+''.join(f"<li><a href={fn}>{e(t)}</a></li>" for fn,t in G)+"</ul>",'','Category lists and X vs Y comparisons of AI test-automation tools, generated from verified vendor data.','guides.html'))
SPONSOR_LD={"@context":"https://schema.org","@type":"WebPage","name":"Sponsor & Submit","url":SITE+"sponsor.html",
  "description":"Sponsored and featured listing options on AgentQA, and how to submit or update a tool."}
sponsor=f"""<h1>Sponsor &amp; Submit</h1>
<p>AgentQA is an independent directory of {len(D)} AI test-automation tools and agents. The sponsored slots below are <b>open for sponsorship</b>; none is booked yet. Every paid placement will be clearly labelled <b>Sponsored</b>.</p>
<h2>Sponsored / Featured Listing options</h2>
<table><tr><th>Option</th><th>What it is</th><th>Status</th><th></th></tr>
<tr><td><b>Featured Tool Placement</b> (Sponsored / Featured Listing)</td><td>A labelled sponsored block highlighting one tool, shown separately from the directory table.</td><td>Open for sponsorship</td><td><a href="{CONTACT}" rel=nofollow>Enquire to book</a></td></tr>
<tr><td><b>Category Sponsor</b> (Sponsored / Featured Listing)</td><td>A labelled sponsor credit on one category guide page.</td><td>Open for sponsorship</td><td><a href="{CONTACT}" rel=nofollow>Enquire to book</a></td></tr>
<tr><td><b>Weekly Digest Sponsor</b> (Sponsored / Featured Listing)</td><td>A labelled sponsor slot in a future weekly digest of tool changes, once a newsletter is running.</td><td>Open for sponsorship</td><td><a href="{CONTACT}" rel=nofollow>Enquire to book</a></td></tr>
</table>
<p class=note><b>Editorial independence:</b> sponsorship never changes the factual data on any listing, and never changes the ordering of non-sponsored entries. Sponsored placements are always labelled. See <a href=about.html>About &amp; disclosure</a>.</p>
<h2>Submit or Update a Tool</h2>
<p>Building an AI testing tool or agent that is not listed, or spotted an out-of-date fact? Send the tool name and its official page. Listings are added or corrected only from the vendor's or project's own public pages. <a href="{CONTACT}" rel=nofollow>Submit or update a tool</a>.</p>
<h2>Need help testing AI agents?</h2>
<p>AgentQA is maintained by SanFire Engineering. SanFire (OPC) Private Limited builds QA and release checks for AI agents; <a href="{PROOFGATE}">ProofGate</a> is its evidence-gate project for agent work. To discuss a QA engagement, use the <a href="{CONTACT}" rel=nofollow>SanFire contact page</a>.</p>"""
w('sponsor.html',page('Sponsor & Submit',sponsor,'',"Sponsor or feature a listing on AgentQA, or submit or update an AI testing tool. Sponsored placements are clearly labelled and never change directory data.",'sponsor.html',schema=SPONSOR_LD))
U=['','compare.html','changes.html','about.html','guides.html','sponsor.html']+[fn for fn,_ in G]+[f"tools/{t['slug']}.html" for t in D]
import datetime;td=datetime.date.today().isoformat()
w('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f"<url><loc>{SITE}{u}</loc><lastmod>{td}</lastmod></url>\n" for u in U)+'</urlset>\n')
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
