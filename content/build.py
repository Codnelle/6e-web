# Builds insights/ (blog) and case-studies/ from content.py, plus sitemap.xml. Run: python3 content/build.py
import re,json,os,html,sys
sys.path.insert(0,os.path.dirname(__file__));from content import POSTS,CASES
R=os.path.join(os.path.dirname(__file__),'..');BASE='https://codnelle.github.io/6e-web/'
import pages as _pg
for _f in ('index.html','resources.html','discovery-call.html'):
    _p=os.path.join(R,_f);_t=_pg.fix_links(open(_p).read());open(_p,'w').write(_t)
src=open(os.path.join(R,'resources.html')).read()
HEAD_END=src.index('<section class="sub-hero">');HEADER=src[src.index('<div id="bar">'):HEAD_END]
FOOT=src[src.index('<footer>'):src.index('</footer>')+9]
def up(s):  # pages live one folder down
    return re.sub(r'(href|src|data-poster)="(?!https?:|#|mailto:|/)([^"]*)"',lambda m:f'{m.group(1)}="../{m.group(2)}"',s)
def esc(s):return html.escape(s,quote=True)
def page(path,title,desc,body,ld,noindex=False,ver='hw121'):
    canon=BASE+path
    return f'''<!doctype html>
<html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{canon}">{'<meta name="robots" content="noindex">' if noindex else ''}
<meta property="og:type" content="article"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{canon}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Titillium+Web:wght@200;300;400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../styles.css?v={ver}">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script></head><body>
{up(HEADER)}{body}
{up(FOOT)}
<script src="../leads.js"></script><script src="../page.js?v=p2"></script>
</body></html>'''
ORG={"@type":"Organization","name":"6th Energy","url":BASE,"logo":BASE+"brand/unilenz.svg"}
def fmt(d):
    import datetime;return datetime.date.fromisoformat(d).strftime('%d %b %Y').lstrip('0')
os.makedirs(os.path.join(R,'insights'),exist_ok=True);os.makedirs(os.path.join(R,'case-studies'),exist_ok=True)
urls=[]
# ---- articles
for i,p in enumerate(POSTS):
    path=f'insights/{p["slug"]}.html';urls.append((path,p['date']))
    toc=''.join(f'<li><a href="#s{k}">{esc(h)}</a></li>' for k,(h,_) in enumerate(p['body']))+f'<li><a href="#cost">{esc(p["cost"][0])}</a></li><li><a href="#fit">Where UNiLENZ fits</a></li>'
    mid='<div class="pmid"><span>Not sure how many of your sites this affects?</span><a href="../discovery-call.html">We will check with you on a 30-minute call →</a></div>'
    secs=''.join(f'<h2 id="s{k}">{esc(h)}</h2>{b}'+(mid if k==1 else '') for k,(h,b) in enumerate(p['body']))
    signs='<div class="signs"><b>Is this happening at your sites?</b><ul>'+''.join(f'<li>{esc(x)}</li>' for x in p['signs'])+'</ul><span>If two or more sound familiar, the rest of this guide is for you.</span></div>'
    secs+=f'<h2 id="cost">{esc(p["cost"][0])}</h2>{p["cost"][1]}<h2 id="fit">Where UNiLENZ fits</h2><div class="fit">{p["fit"]}</div>'
    faq=''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in p['faq'])
    rel=[q for q in POSTS if q is not p][:3]
    relh=''.join(f'<a class="pcard" href="{q["slug"]}.html"><i>{esc(q["tag"])}</i><b>{esc(q["title"])}</b><span>{q["mins"]} min read</span></a>' for q in rel)
    body=f'''<section class="post-hero"><nav class="crumb"><a href="../index.html">Home</a> / <a href="index.html">Blog</a> / <span>{esc(p["tag"])}</span></nav>
<span class="eyebrow">{esc(p["tag"])}</span><h1>{esc(p["title"])}</h1><p class="meta">By the 6th Energy team · {fmt(p["date"])} · {p["mins"]} min read</p></section>
<article class="post"><div class="answer"><b>The short answer</b><p>{esc(p["answer"])}</p></div>
{signs}
<aside class="toc"><b>In this article</b><ol>{toc}</ol></aside>
{secs}
<h2 id="faq">Frequently asked questions</h2><div class="faq">{faq}</div>
<div class="post-cta"><div><b>{esc(p["cta"][0])}</b><span>{esc(p["cta"][1])}</span></div><a href="../discovery-call.html" class="btn">{esc(p["cta"][2])}</a></div>
</article>
<section class="prel"><h3>Keep reading</h3><div class="pgrid">{relh}</div></section>'''
    ld={"@context":"https://schema.org","@graph":[
      {"@type":"Article","headline":p['title'],"description":p['desc'],"datePublished":p['date'],"dateModified":p['date'],"author":ORG,"publisher":ORG,"mainEntityOfPage":BASE+path,"articleSection":p['tag'],"inLanguage":"en-IN"},
      {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in p['faq']]},
      {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE},{"@type":"ListItem","position":2,"name":"Blog","item":BASE+"insights/"},{"@type":"ListItem","position":3,"name":p['title']}]}]}
    open(os.path.join(R,path),'w').write(page(path,p['title']+' | UNiLENZ Blog',p['desc'],body,ld))
# ---- insights index
tags=sorted({p['tag'] for p in POSTS})
f=POSTS[0]
cards=''.join(f'<a class="pcard" href="{p["slug"]}.html" data-tag="{esc(p["tag"])}"><i>{esc(p["tag"])}</i><b>{esc(p["title"])}</b><p>{esc(p["desc"])}</p><span>{fmt(p["date"])} · {p["mins"]} min read</span></a>' for p in POSTS[1:])
chips='<button class="on" data-f="">All</button>'+''.join(f'<button data-f="{esc(t)}">{esc(t)}</button>' for t in tags)
body=f'''<section class="post-hero list"><span class="eyebrow">Blog</span><h1>The UNiLENZ blog.</h1><p class="meta">Practical guides on energy, uptime, safety and security across branches, stores, towers, buildings and data centres.</p></section>
<section class="plist"><a class="pfeat" href="{f["slug"]}.html"><i>{esc(f["tag"])} · Featured</i><b>{esc(f["title"])}</b><p>{esc(f["desc"])}</p><span>Read the guide →</span></a>
<div class="pchips">{chips}</div><div class="pgrid">{cards}</div></section>
<script>document.querySelectorAll('.pchips button').forEach(b=>b.onclick=()=>{{document.querySelectorAll('.pchips button').forEach(x=>x.classList.toggle('on',x===b));document.querySelectorAll('.plist .pgrid .pcard').forEach(c=>c.hidden=b.dataset.f&&c.dataset.tag!==b.dataset.f)}})</script>'''
ld={"@context":"https://schema.org","@type":"Blog","name":"UNiLENZ Blog","url":BASE+"insights/","publisher":ORG,"blogPost":[{"@type":"BlogPosting","headline":p['title'],"url":BASE+f'insights/{p["slug"]}.html',"datePublished":p['date']} for p in POSTS]}
open(os.path.join(R,'insights/index.html'),'w').write(page('insights/','Blog: energy, uptime and safety across every site | UNiLENZ','Practical guides for multi-site operators: energy waste, fuel theft, water ingress, battery health, BMS vs DCIM vs EMS and more.',body,ld))
urls.insert(0,('insights/',POSTS[0]['date']))
# ---- case studies (real ones indexed; illustrative ones noindex and labelled)
def _ctable(c):
    if not c.get('table'):return ''
    h,*rows=c['table']
    th=''.join(f'<th>{esc(x)}</th>' for x in h)
    tr=''.join('<tr'+(' class="tot"' if r[0].startswith('All') else '')+'>'+''.join(f'<td>{esc(x)}</td>' for x in r)+'</tr>' for r in rows)
    return f'<h2>Store by store</h2><div class="ctable"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div><p class="cmethod">{esc(c["method"])}</p>'
NOTE='<div class="illus"><b>Illustrative example.</b> The organisation, figures and story on this page are placeholders that show how a case study will look. Approved case studies will replace them.</div>'
for c in CASES:
    path=f'case-studies/{c["slug"]}.html'
    stats=''.join(f'<div><b>{esc(a)}</b><span>{esc(b)}</span></div>' for a,b in c['stats'])
    body=f'''<section class="post-hero"><nav class="crumb"><a href="../index.html">Home</a> / <a href="index.html">Case studies</a> / <span>{esc(c["v"])}</span></nav>
<span class="eyebrow">{esc(c["v"])} · Case study</span><h1>{esc(c["title"])}</h1><p class="meta">{esc(c["who"])}</p></section>
<article class="post">{'' if c.get('real') else NOTE}<div class="cstats">{stats}</div>
<h2>The challenge</h2><p>{esc(c["challenge"])}</p><h2>What we did</h2><p>{esc(c["solution"])}</p><h2>The result</h2><p>{esc(c["result"])}</p>{_ctable(c)}
<div class="post-cta"><div><b>Running something similar?</b><span>Start with a proof of concept on a handful of your sites.</span></div><a href="../discovery-call.html" class="btn">Book a free demo →</a></div></article>'''
    open(os.path.join(R,path),'w').write(page(path,c['title']+' | UNiLENZ case study',c['who'],body,{"@context":"https://schema.org","@type":"Article","headline":c['title'],"author":ORG,"publisher":ORG},noindex=not c.get('real')))
cards=''.join(f'<a class="pcard cs" href="{c["slug"]}.html"><i>{esc(c["v"])}{' · Live deployment' if c.get('real') else ' · Illustrative'}</i><b>{esc(c["title"])}</b><div class="cmini">{"".join(f"<span><em>{esc(a)}</em>{esc(b)}</span>" for a,b in c["stats"][:2])}</div><span>Read the case study →</span></a>' for c in CASES)
body=f'''<section class="post-hero list"><span class="eyebrow">Case studies</span><h1>What changes when every site reports in.</h1><p class="meta">One story per vertical: the problem, what we installed and what it changed.</p></section>
<section class="plist"><div class="pgrid">{cards}</div></section>'''
open(os.path.join(R,'case-studies/index.html'),'w').write(page('case-studies/','Case studies | UNiLENZ by 6th Energy','How banks, data centres, retailers, tower companies and building owners run their sites on UNiLENZ.',body,{"@context":"https://schema.org","@type":"CollectionPage","name":"Case studies"},noindex=True))
# ---- sitemap + robots
import pages as _pg
urls+=[(f,None) for f in _pg.NAV.values() if (f,None) not in urls]
core=[('',None),('resources.html',None),('discovery-call.html',None)]
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{BASE}{u}</loc>{f"<lastmod>{d}</lastmod>" if d else ""}</url>\n' for u,d in core+urls)+'</urlset>\n'
open(os.path.join(R,'sitemap.xml'),'w').write(sm)
open(os.path.join(R,'robots.txt'),'w').write(f'User-agent: *\nAllow: /\nDisallow: /case-studies/\nSitemap: {BASE}sitemap.xml\n')
print('built',len(POSTS),'posts',len(CASES),'cases')

# ---- homepage blog block (index.html, between HBLOG markers)
def _hblog():
    f,rest=POSTS[0],POSTS[1:4]
    feat=f'<a class="hb-feat reveal" href="insights/{f["slug"]}.html"><i>{esc(f["tag"])}</i><b>{esc(f["title"])}</b><p>{esc(f["desc"])}</p><span>{fmt(f["date"])} · {f["mins"]} min read <em>Read →</em></span></a>'
    lst=''.join(f'<a class="hb-item reveal" href="insights/{q["slug"]}.html"><i>{esc(q["tag"])}</i><b>{esc(q["title"])}</b><span>{fmt(q["date"])} · {q["mins"]} min read</span></a>' for q in rest)
    return f'<div class="hb-grid">{feat}<div class="hb-list">{lst}</div></div>'
_ip=os.path.join(R,'index.html')
_s=open(_ip).read()
_s=re.sub(r'(<!-- HBLOG:START[^>]*-->).*?(\s*<!-- HBLOG:END -->)',lambda m:m.group(1)+'\n  '+_hblog()+m.group(2),_s,flags=re.S)
open(_ip,'w').write(_s)

# ---- homepage business-systems block (index.html, between BIZHOME markers)
import signature3 as _s3
_s=open(_ip).read()
_s=re.sub(r'(<!-- BIZHOME:START[^>]*-->).*?(\s*<!-- BIZHOME:END -->)',lambda m:m.group(1)+'\n  '+_s3.biz_home()+m.group(2),_s,flags=re.S)
open(_ip,'w').write(_s)

# ---- chat knowledge bank -> knowledge.js (for the site chat) + KNOWLEDGE-BANK.md (for review / HubSpot)
import importlib.util as _iu
_sp=_iu.spec_from_file_location('kbmod',os.path.join(R,'content','knowledge.py'));_kb=_iu.module_from_spec(_sp);_sp.loader.exec_module(_kb)
_ids={e['id'] for e in _kb.KB}
for e in _kb.KB:
    for n in e['next']: assert n in _ids,(e['id'],n)
open(os.path.join(R,'knowledge.js'),'w').write('// Generated from content/knowledge.py by content/build.py. Edit that file, not this one.\nwindow.KNOWLEDGE='+json.dumps([{k:e[k] for k in ('id','topic','q','alt','kw','a','next')} for e in _kb.KB],ensure_ascii=False)+';\nwindow.KNOWLEDGE_FALLBACK='+json.dumps(_kb.FALLBACK,ensure_ascii=False)+';\n')
_md=['# UNiLENZ chat knowledge bank','','Generated from `content/knowledge.py`. Edit that file and run `python3 content/build.py`.','Each answer lists its source. Nothing here is a price or a customer name.','']
_byid={e['id']:e for e in _kb.KB}
for t in dict.fromkeys(e['topic'] for e in _kb.KB):
    _md+=['## '+t,'']
    for e in [x for x in _kb.KB if x['topic']==t]:
        _md+=['### '+e['q'],'',re.sub(r'<[^>]+>','',e['a']),'','- Also asked as: '+'; '.join(e['alt']),'- Follow-ups: '+'; '.join(_byid[n]['q'] for n in e['next']),'- Source: '+e['src'],'']
open(os.path.join(R,'KNOWLEDGE-BANK.md'),'w').write('\n'.join(_md))
print('knowledge bank:',len(_kb.KB),'entries')
import hashlib as _hl
_h=_hl.md5(open(os.path.join(R,'knowledge.js'),'rb').read()).hexdigest()[:8]
_s=open(_ip).read();_s=re.sub(r'knowledge\.js\?v=[\w]+','knowledge.js?v='+_h,_s);open(_ip,'w').write(_s)

# ---- stand-alone menu pages
print('pages:',len(_pg.build()))
