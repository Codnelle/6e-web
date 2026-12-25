# Builds the stand-alone menu pages (platform, products, industries, use cases, company) from index.html,
# and points the menu and footer on every page at them. Called by content/build.py.
import re,os,html,importlib.util as iu
R=os.path.join(os.path.dirname(__file__),'..')
_sp=iu.spec_from_file_location('kbm',os.path.join(R,'content','knowledge.py'));_kb=iu.module_from_spec(_sp);_sp.loader.exec_module(_kb)
KB={e['id']:e for e in _kb.KB}
from content import POSTS,CASES
from deckdata import D as DECK
import signature as SG, signature2 as S2, signature3 as S3, products as PR, solutions as SL, microdc as MD
POST={p['slug']:p for p in POSTS};CASE={c['slug']:c for c in CASES}
esc=lambda s:html.escape(s,quote=True)

# menu label -> page
NAV={'How it works':'platform.html','Products':'products.html','Micro data centres':'micro-data-centres.html','Smart racks':'smart-racks.html','Container data centres':'container-data-centres.html','All solutions →':'solutions.html','Business systems':'business-systems.html','SCALE X':'scale-x.html','ScaleData':'scaledata.html',
 'Energy &amp; sustainability':'energy-sustainability.html','Buildings &amp; data centres':'buildings-data-centres.html',
 'Safety &amp; security':'safety-security.html','Take the portfolio tour':'platform.html',
 'Banking &amp; ATMs':'banking.html','Data centres':'data-centres.html','Multi-site retail':'retail.html',
 'Telecom tower sites':'telecom.html','Enterprise buildings':'enterprise-buildings.html',
 'Solar, BESS &amp; DG optimisation':'solar-bess-dg.html','Prepaid &amp; postpaid energy at airports':'airport-energy-billing.html',
 'Generators across highway tolls':'highway-generators.html','Battery &amp; UPS monitoring':'battery-ups.html',
 'Command centre':'command-centre.html','Customers':'customers.html',
 'About 6th Energy':'about.html','Careers':'careers.html','Contact':'contact.html'}
FOOTNAV={'How it works':'platform.html','Business systems':'business-systems.html','Portfolio':'platform.html','Solutions':'banking.html','Command centre':'command-centre.html',
 'About 6th Energy':'about.html','Careers':'careers.html','Request a demo':'contact.html'}

def fix_links(s):
    """Point menu, footer and logo links at the stand-alone pages."""
    def nav(m):
        blk=m.group(0)
        blk=re.sub(r'<a href="[^"]*"((?: class="[^"]*")?)>(<div class="vph[^>]*></div>)?<b>(.*?)</b>',
                   lambda a:(f'<a href="{NAV[a.group(3)]}"{a.group(1)}>{a.group(2) or ""}<b>{a.group(3)}</b>' if a.group(3) in NAV else a.group(0)),blk)
        blk=re.sub(r'<li><a href="[^"]*">(Command centre|Customers)</a></li>',lambda a:f'<li><a href="{NAV[a.group(1)]}">{a.group(1)}</a></li>',blk)
        return blk
    s=re.sub(r'<nav id="nav">.*?</nav>',nav,s,flags=re.S)
    def foot(m):
        return re.sub(r'<a href="[^"]*">([^<]+)</a>',lambda a:(f'<a href="{FOOTNAV[a.group(1)]}">{a.group(1)}</a>' if a.group(1) in FOOTNAV else a.group(0)),m.group(0))
    s=re.sub(r'<footer>.*?</footer>',foot,s,flags=re.S)
    s=s.replace('<a href="#home" class="logo">','<a href="index.html" class="logo">')
    return s

def section(src,sid):
    i=src.index(f'id="{sid}"');a=src.rindex('<section',0,i);b=src.index('</section>',i)+10
    return src[a:b]
def block(src,start,end_tag):
    a=src.index(start);d=0;i=a
    for m in re.finditer(r'<(/?)'+end_tag+r'\b',src[a:]):
        d+=-1 if m.group(1) else 1
        if d==0:return src[a:a+m.end()+src[a+m.end():].index('>')+1]
def qa(ids,title='Questions people ask'):
    items=''.join(f'<div class="pg-q reveal"><h3>{esc(KB[i]["q"])}</h3><p>{KB[i]["a"]}</p></div>' for i in ids)
    return f'<section class="pg-sec"><h2 class="pg-h reveal">{title}</h2><div class="pg-qa">{items}</div></section>'
def related(links):
    li=''.join(f'<a class="pg-rel-i reveal" href="{h}"><i>{esc(k)}</i><b>{esc(html.unescape(t))}</b><span>Read →</span></a>' for k,t,h in links)
    return f'<section class="pg-sec"><h2 class="pg-h reveal">Keep reading</h2><div class="pg-rel">{li}</div></section>'
def hero(eyebrow,h1,lead):
    return f'<section class="sub-hero pg-hero"><span class="eyebrow">{eyebrow}</span><h1>{h1}</h1><p>{lead}</p><a href="contact.html" class="btn">Book a free demo</a></section>'
def media(inner,chips=None):
    c=''.join(f'<span>{x}</span>' for x in chips) if chips else ''
    return f'<section class="pg-media reveal"><div class="vwrap active pg-w">{inner}</div>{f"<div class=chips2>{c}</div>" if c else ""}</section>'
img=lambda path,label:f'<div class="vph pg-vis" data-label="{esc(label)}" data-img="{path}" data-ambient="1"></div>'
cs=lambda slug:('Case study',CASE[slug]['title'],f'case-studies/{slug}.html')
po=lambda slug:('Insight',POST[slug]['title'],f'insights/{slug}.html')
pg=lambda label,href:('UNiLENZ',label,href)

ROLES=[dict(slug='careers-embedded-systems-engineer',title='Embedded Systems Engineer, Yocto Linux &amp; kernel',team='Hardware &amp; edge',exp='1–3 years',
  summary='Build and maintain the custom Linux that runs on our edge devices: Yocto images, BitBake recipes, and kernel patches from silicon vendors and our own hardware team.',
  sections=[('What you will do',['<b>Yocto BSP development.</b> Design, configure and maintain custom Yocto/OpenEmbedded layers, recipes and configuration.',
    '<b>Kernel and driver integration.</b> Apply, test and debug kernel patches, device trees and drivers from chip vendors (NXP, TI, ST) and our hardware team.',
    '<b>Security and maintenance.</b> Track security patches (CVEs) and software updates and bring them into the OS image.',
    '<b>Tooling and automation.</b> Build CI/CD pipelines that generate, test and deploy OS images.']),
   ('What you bring',['B.Tech or M.Tech in Electronics &amp; Communication, Computer Science, Embedded Systems, Electrical Engineering or a related field.',
    '1–3 years in software engineering focused on embedded Linux or firmware.',
    'Hands-on experience shipping and supporting production embedded Linux products.',
    'Deep Yocto knowledge: BitBake, metadata, writing .bb and .bbappend recipes, task overrides and layer management.',
    'Strong C and Python, solid operating-system fundamentals, and shell scripting for automation.']),
   ('Nice to have',['OTA update frameworks such as Mender, RAUC or SWUpdate.',
    'Embedded Linux security: Secure Boot, DM-Verity, LUKS encryption.',
    'Hardware-in-the-loop test rigs with Jenkins or GitLab CI.',
    'Open-source contributions to the Linux kernel or Yocto layers.',
    'Containers at the edge: Docker, Balena or Podman.',
    'Renesas RZ-series devices.'])])]

APPLY_TO='kashish.sharma@6thenergy.com'
# Address of our own mailer (api/apply.mjs) once it is deployed, e.g. 'https://<project>.vercel.app/api/apply'.
# While this is empty the form still posts to FormSubmit.
APPLY_API=''
def own_form(plain):
    form=(f'<form class="apf" id="apf" action="{APPLY_API}" method="POST" enctype="multipart/form-data">'
      f'<input type="hidden" name="role" value="{esc(plain)}">'
      '<input type="text" name="website" class="aphp" tabindex="-1" autocomplete="off" aria-hidden="true">'
      '<label>Full name<input name="name" required maxlength="100" autocomplete="name"></label>'
      '<label>Email<input name="email" type="email" required maxlength="200" autocomplete="email"></label>'
      '<label>Phone<input name="phone" type="tel" required maxlength="40" autocomplete="tel"></label>'
      '<label><span>LinkedIn or GitHub <small>optional</small></span><input name="profile" type="url" maxlength="300" placeholder="https://"></label>'
      '<label>Notice period<select name="notice" required><option value="">Select</option><option>Immediate</option><option>Up to 30 days</option><option>31–60 days</option><option>61–90 days</option><option>More than 90 days</option></select></label>'
      '<label><span>Why this role <small>optional</small></span><textarea name="note" rows="3" maxlength="1500"></textarea></label>'
      '<label class="apfile"><span class="apl">CV / resume</span><input type="file" name="cv" id="apcv" accept=".pdf,.doc,.docx" required>'
      '<span class="apdrop"><b id="apfn">Drop your CV here or click to upload</b><small>PDF or Word, up to 4 MB</small></span></label>'
      '<label class="chk"><input type="checkbox" name="consent" value="yes" required> I agree that 6th Energy may store my details and contact me about this and future roles.</label>'
      '<p class="aperr" id="aperr" role="alert"></p>'
      '<button class="btn" id="apbtn">Submit application</button></form>'
      '<div class="apdone" id="apdone" tabindex="-1" hidden><h3>Thanks, your application is in.</h3><p>Our hiring team will read it and get back to you by email.</p><a class="btn ghost" href="careers.html">See other roles</a></div>')
    js=("<script>(()=>{const f=document.getElementById('apf');if(!f)return;const $=i=>document.getElementById(i),cv=$('apcv'),fn=$('apfn'),er=$('aperr'),b=$('apbtn'),done=$('apdone'),hint=fn.textContent;"
      "cv.addEventListener('change',()=>{const x=cv.files[0];er.textContent='';if(x&&x.size>4*1024*1024){er.textContent='That file is over 4 MB. Please upload a smaller one.';cv.value=''}"
      "fn.textContent=cv.files[0]?cv.files[0].name:hint});"
      "f.addEventListener('submit',async e=>{e.preventDefault();if(b.disabled)return;er.textContent='';b.disabled=true;b.textContent='Sending…';let m='We could not reach our server. Please check your connection and try again.';"
      "try{const r=await fetch(f.action,{method:'POST',body:new FormData(f)}),d=await r.json();if(d.ok){f.hidden=true;done.hidden=false;done.focus();return}m=d.error||m}catch(_){}"
      "er.textContent=m;b.disabled=false;b.textContent='Submit application'})})()</script>")
    return form,js
def role_page(r):
    sec=''.join(f'<div class="job-s"><h4>{h}</h4><ul>'+''.join(f'<li>{x}</li>' for x in items)+'</ul></div>' for h,items in r['sections'])
    plain=html.unescape(r['title'])
    form=(f'<form class="apf" id="apf" action="https://formsubmit.co/{APPLY_TO}" method="POST" enctype="multipart/form-data">'
      f'<input type="hidden" name="_subject" value="Job application: {esc(plain)}">'
      f'<input type="hidden" name="Role" value="{esc(plain)}">'
      '<input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false"><input type="hidden" name="_next" id="apnext" value="">'
      '<input type="text" name="_honey" class="aphp" tabindex="-1" autocomplete="off" aria-hidden="true">'
      '<label>Full name<input name="Name" required autocomplete="name"></label>'
      '<label>Email<input name="email" type="email" required autocomplete="email"></label>'
      '<label>Phone<input name="Phone" type="tel" required autocomplete="tel"></label>'
      '<label><span>LinkedIn or GitHub <small>optional</small></span><input name="Profile" type="url" placeholder="https://"></label>'
      '<label>Notice period<select name="Notice period" required><option value="">Select</option><option>Immediate</option><option>Up to 30 days</option><option>31–60 days</option><option>61–90 days</option><option>More than 90 days</option></select></label>'
      '<label><span>Why this role <small>optional</small></span><textarea name="Note" rows="3" maxlength="1500"></textarea></label>'
      '<label class="apfile"><span class="apl">CV / resume</span><input type="file" name="attachment" id="apcv" accept=".pdf,.doc,.docx" required>'
      '<span class="apdrop"><b id="apfn">Drop your CV here or click to upload</b><small>PDF or Word, up to 5 MB</small></span></label>'
      '<label class="chk"><input type="checkbox" required> I agree that 6th Energy may store my details and contact me about this and future roles.</label>'
      '<p class="aperr" id="aperr" role="alert"></p>'
      '<button class="btn" id="apbtn">Submit application</button></form>'
      '<div class="apdone" id="apdone" hidden><h3>Thanks, your application is in.</h3><p>Our hiring team will read it and get back to you by email.</p><a class="btn ghost" href="careers.html">See other roles</a></div>')
    js=("<script>(()=>{const f=document.getElementById('apf');if(!f)return;"
      "if(new URLSearchParams(location.search).has('sent')){f.hidden=true;document.getElementById('apdone').hidden=false}"
      "const cv=document.getElementById('apcv'),fn=document.getElementById('apfn'),er=document.getElementById('aperr');"
      "cv.addEventListener('change',()=>{const x=cv.files[0];er.textContent='';if(!x){fn.textContent='Drop your CV here or click to upload';return}"
      "if(x.size>5*1024*1024){er.textContent='That file is over 5 MB. Please upload a smaller PDF.';cv.value='';fn.textContent='Drop your CV here or click to upload';return}"
      "fn.textContent=x.name});"
      "f.addEventListener('submit',e=>{if(f._honey&&f._honey.value){e.preventDefault();return}"
      "document.getElementById('apnext').value=location.origin+location.pathname+'?sent=1#apply';"
      "const b=document.getElementById('apbtn');b.disabled=true;b.textContent='Sending…'})})()</script>")
    if APPLY_API: form,js=own_form(plain)
    hero_=(f'<section class="sub-hero pg-hero role-hero"><a class="role-back" href="careers.html">← All open roles</a>'
      f'<h1>{r["title"]}</h1><div class="role-meta"><span>{r["team"]}</span><span>{r["exp"]}</span><span>Full-time</span>{f'<span>{r["loc"]}</span>' if r.get('loc') else ''}</div>'
      f'<p>{r["summary"]}</p><a href="#apply" class="btn">Apply now</a></section>')
    body=(hero_+f'<section class="role-wrap"><div class="role-desc">{sec}</div>'
      f'<aside class="role-apply" id="apply"><h2>Apply for this role</h2><p class="apsub">Takes about two minutes. Your CV goes straight to our hiring team.</p>{form}</aside></section>'+js)
    return body
def careers():
    out=''
    for r in ROLES:
        sec=''.join(f'<div class="job-s"><h4>{h}</h4><ul>'+''.join(f'<li>{x}</li>' for x in items)+'</ul></div>' for h,items in r['sections'])
        out+=(f'<details class="job reveal"><summary><div class="job-t"><b>{r["title"]}</b><span>{r["team"]} · {r["exp"]} · Full-time</span></div><i aria-hidden="true">+</i></summary>'
              f'<div class="job-b"><p class="job-sum">{r["summary"]}</p>{sec}<a class="btn" href="{r['slug']}.html#apply">Apply for this role</a> <a class="job-more" href="{r['slug']}.html">Open the role page →</a></div></details>')
    return f'<section class="pg-sec" id="roles"><h2 class="pg-h reveal">Open roles</h2><div class="jobs">{out}</div></section>'
def _li(items):return ''.join(f'<li><b>{a}</b>{f"<span>{b}</span>" if b else ""}</li>' for a,b in items)
def deck(f):
    out=''
    for b in DECK.get(f,[]):
        k=b[0]
        if k=='feat':
            out+=f'<section class="pg-sec dk-feat"><div class="dk-col reveal"><h2 class="pg-h">Key features</h2><ul class="dk-list">{_li(b[1])}</ul></div><div class="dk-col reveal"><h2 class="pg-h">What you get</h2><ul class="dk-list dk-ben">{_li(b[2])}</ul></div></section>'
        elif k=='cover':
            it=''.join(f'<div class="dk-c"><i>{n+1:02d}</i><b>{a}</b>{f"<span>{c}</span>" if c else ""}</div>' for n,(a,c) in enumerate(b[3]))
            out+=f'<section class="pg-sec"><h2 class="pg-h reveal">{b[1]}</h2><p class="dk-intro reveal">{b[2]}</p><div class="dk-cover reveal">{it}</div></section>'
        elif k=='groups':
            it=''.join(f'<div class="dk-g reveal"><b>{a}</b>{f"<p>{c}</p>" if c else ""}<div class="chips2">{"".join(f"<span>{t}</span>" for t in tags)}</div></div>' for a,c,tags in b[3])
            out+=f'<section class="pg-sec"><h2 class="pg-h reveal">{b[1]}</h2><p class="dk-intro reveal">{b[2]}</p><div class="dk-groups n{len(b[3])}">{it}</div></section>'
        elif k=='flow':
            it=''.join(f'<div class="dk-f reveal"><i>{n}</i><b>{a}</b><p>{c}</p><div class="chips2">{"".join(f"<span>{t}</span>" for t in tags)}</div>{f"<em>{st}</em>" if st else ""}</div>' for n,a,c,tags,st in b[3])
            out+=f'<section class="pg-sec"><h2 class="pg-h reveal">{b[1]}</h2><p class="dk-intro reveal">{b[2]}</p><div class="dk-flow">{it}</div></section>'
        elif k=='case':
            _,t,q,data,intel,act,outc=b
            ol=''.join(f'<div><b>{v}</b><span>{l}</span></div>' for v,l in outc)
            out+=(f'<section class="pg-sec"><h2 class="pg-h reveal">{t}</h2><p class="dk-q reveal">{q}</p><div class="dk-case reveal">'
                  f'<div><h4>Data it uses</h4><div class="chips2">{"".join(f"<span>{x}</span>" for x in data)}</div></div>'
                  f'<div><h4>Intelligence applied</h4><ul>{"".join(f"<li>{x}</li>" for x in intel)}</ul></div>'
                  f'<div><h4>Actions taken</h4><ul>{"".join(f"<li>{x}</li>" for x in act)}</ul></div></div>'
                  f'<div class="dk-out reveal"><em>Outcomes (illustrative)</em>{ol}</div></section>')
        elif k=='case2':
            out+=f'<section class="pg-sec"><div class="dk-test reveal"><em>Field test</em><h2 class="pg-h">{b[1]}</h2><div class="dk-tc"><div><h4>Scenario</h4><p>{b[2]}</p></div><div><h4>Result</h4><p>{b[3]}</p></div></div></div></section>'
        elif k=='stats':
            it=''.join(f'<div><b>{v}</b><span>{l}</span></div>' for v,l in b[2])
            out+=f'<section class="pg-sec"><h2 class="pg-h reveal">{b[1]}</h2><div class="dk-stats reveal">{it}</div></section>'
        elif k=='cols':
            cs=''
            for t,sub,kind,items in b[3]:
                cs+=f'<div class="dk-col2 {kind} reveal"><h3>{t}</h3><p>{sub}</p><ul>{_li(items)}</ul></div>'
            out+=f'<section class="pg-sec"><h2 class="pg-h reveal">{b[1]}</h2>{f"<p class=dk-intro>{b[2]}</p>" if b[2] else ""}<div class="dk-cols n{len(b[3])}">{cs}</div></section>'
        elif k=='grid':
            it=''.join(f'<div class="dk-gi"><b>{a}</b>{f"<span>{c}</span>" if c else ""}</div>' for a,c in b[3])
            out+=f'<section class="pg-sec"><h2 class="pg-h reveal">{b[1]}</h2>{f"<p class=dk-intro>{b[2]}</p>" if b[2] else ""}<div class="dk-grid reveal">{it}</div></section>'
    return out
def cases():
    it=''
    for c in CASES:
        st=''.join(f'<div><b>{v}</b><span>{l}</span></div>' for v,l in c['stats'][:2])
        tag='Live deployment' if c.get('real') else 'Illustrative'
        it+=f'<a class="cs-card reveal" href="case-studies/{c["slug"]}.html"><i>{esc(c["v"])}<em>{tag}</em></i><b>{esc(c["title"])}</b><span class="cs-who">{esc(c["who"])}</span><div class="cs-st">{st}</div><span class="cs-go">Read the case study →</span></a>'
    return f'<section class="pg-sec"><h2 class="pg-h reveal">Deployments, one per industry</h2><div class="cs-grid">{it}</div></section>'
def build():
    src=open(os.path.join(R,'index.html')).read()
    head_end=src.index('<section class="hero"');HEAD=src[:head_end]
    HEAD=re.sub(r'<div id="loader">[^\n]*\n','',HEAD,count=1)
    TAIL=src[src.index('<footer>'):]
    BOOK=section(src,'book')
    tour=section(src,'portfolio')
    def chap(k):  # the old tour visuals; no published page uses them now
        return ''
    def scard(sid):
        a=block(src,f'<article class="scard reveal" id="{sid}"','article')
        vid=re.search(r'<div class="vph sm"[^>]*></div>',a).group(0).replace('class="vph sm"','class="vph pg-vis"')
        p=re.search(r'<p>(.*?)</p>',a).group(1);tags=re.findall(r'<li>(.*?)</li>',a)
        return vid,p,tags
    def smore(n):
        m=re.findall(r'<b>([^<]*)</b><span>([^<]*)</span></(?:div|a)>',section(src,'solutions'))
        return m[n]
    P={}
    STACK=[('05','Execute','Command centre, alerts &amp; work orders'),('04','Learn','Rules &amp; AI'),('03','Analyse','ScaleData platform'),('02','Collect','SCALE X intelligent edge'),('01','Sense','6E devices + your equipment')]
    stack=''.join(f'<div class="stk-l" style="--d:{k}"><i>{n}</i><b>{t}</b><span>{d}</span></div>' for k,(n,t,d) in enumerate(STACK))
    phero=('<section class="pf-hero"><div class="pf-copy"><span class="eyebrow">Platform</span><h1>One platform, from the machine to the fix.</h1>'
           '<p>Our own devices, edge gateway, data platform and applications, with a 24x7 command centre on top. Built to work as one, so nothing gets lost between vendors.</p>'
           '<div class="pf-cta"><a href="contact.html" class="btn">Book a free demo</a><a href="#explore" class="pf-link">Explore the platform ↓</a></div></div>'
           f'<div class="pf-stack" aria-hidden="true">{stack}</div></section>')
    P['platform.html']=('How UNiLENZ works | UNiLENZ','How UNiLENZ senses, collects, analyses, learns and acts across every site, on one platform.',
        phero+qa(['what','ai','bmsdiff','integrate'])+related([pg('SCALE X, the intelligent edge','scale-x.html'),pg('ScaleData, the data platform','scaledata.html'),po('what-is-unified-intelligence')]))
    P['scale-x.html']=('SCALE X intelligent edge | UNiLENZ','SCALE X is the UNiLENZ edge gateway: local decisions, 140+ protocols, keeps working when the link drops.',
        hero('Platform · Edge','SCALE X keeps every site thinking for itself.',KB['scalex']['a'])+media(chap(2))+qa(['hardware','products','integrate','security'])+related([pg('ScaleData, the data platform','scaledata.html'),pg('How UNiLENZ works','platform.html'),po('what-is-unified-intelligence')]))
    P['scaledata.html']=('ScaleData platform | UNiLENZ','ScaleData collects machine data in any format, removes faulty readings and tags every value with its site and asset.',
        hero('Platform · Data','ScaleData turns machine noise into plain answers.',KB['scaledata']['a'])+media(chap(3))+qa(['security','ai','integrate','apps'])+related([pg('SCALE X, the intelligent edge','scale-x.html'),pg('Energy &amp; sustainability','energy-sustainability.html'),po('bms-vs-dcim-vs-ems')]))
    P['energy-sustainability.html']=('Energy & sustainability | UNiLENZ','EMS, solar, BESS and ESG reporting on one platform, read against opening hours, weather and tariffs.',
        hero('Applications','See where the energy goes. Then stop paying for it.',KB['energy']['a'])+media(img('videos/hero-frames/02-solar-rooftop.jpg','Solar rooftop and energy monitoring'),['EMS','Solar','BESS','DG','ESG reporting'])+qa(['esg','solar','results','apps'])+related([cs('retail-ahu-scheduling'),po('cut-after-hours-energy-retail-stores'),pg('Solar, BESS &amp; DG optimisation','solar-bess-dg.html')]))
    P['buildings-data-centres.html']=('Buildings & data centres | UNiLENZ','BMS, DCIM, HVAC and cooling AI for buildings and data centres, on one dashboard.',
        hero('Applications','BMS, DCIM and cooling AI on one screen.',KB['bmsdiff']['a'])+media(chap(4))+qa(['datacentre','buildings','apps','integrate'])+related([cs('colocation-data-centres'),po('bms-vs-dcim-vs-ems'),cs('tech-park-buildings')]))
    P['safety-security.html']=('Safety & security | UNiLENZ','Fire and life safety, access control and AI video analytics, linked on one platform.',
        hero('Applications','Fire, access and cameras that work together.',KB['fire']['a'])+media(img('videos/hero-frames/05-banking.jpg','Bank branch security and safety monitoring'),['Fire &amp; life safety','Access control','CCTV analytics','Intrusion'])+qa(['cameras','banking','visits'])+related([po('bank-branch-monitoring-checklist'),cs('private-bank-branches'),pg('Banking &amp; ATMs','banking.html')]))
    IND=[('banking.html','sol-banking','Banking &amp; ATMs','Every branch and ATM, watched from one place.',['banking','cameras','fire','deploy'],[cs('private-bank-branches'),po('bank-branch-monitoring-checklist'),pg('Safety &amp; security','safety-security.html')]),
         ('data-centres.html','sol-datacentres','Data centres','Uptime you can see, from the generator to the rack.',['datacentre','battery','generators','deploy'],[cs('colocation-data-centres'),po('ups-battery-health-monitoring'),pg('Buildings &amp; data centres','buildings-data-centres.html')]),
         ('retail.html','sol-retail','Multi-site retail','Store energy that follows opening hours, not habits.',['retail','energy','esg','deploy'],[cs('retail-ahu-scheduling'),po('cut-after-hours-energy-retail-stores'),pg('Energy &amp; sustainability','energy-sustainability.html')]),
         ('telecom.html','sol-telecom','Telecom tower sites','Unmanned towers that tell you what is wrong before anyone drives out.',['telecom','generators','battery','visits'],[cs('tower-company-fuel'),po('diesel-theft-telecom-tower-sites'),pg('Generators across highway tolls','highway-generators.html')]),
         ('enterprise-buildings.html','sol-buildings','Enterprise buildings','A building system that warns you before something fails.',['buildings','bmsdiff','fire','deploy'],[cs('tech-park-buildings'),po('basement-water-ingress-buildings'),pg('Buildings &amp; data centres','buildings-data-centres.html')])]
    for f,sid,name,h1,ids,rel in IND:
        vid,p,tags=scard(sid);t=re.sub('<[^>]+>','',html.unescape(name))
        P[f]=(f'{t} | UNiLENZ',re.sub('<[^>]+>','',html.unescape(p))[:155],hero('Solutions · '+name,h1,p)+media(vid,tags)+qa(ids)+related(rel))
    USE=[('solar-bess-dg.html',0,'videos/hero-frames/02-solar-rooftop.jpg','Solar, batteries and generators, scheduled against cost.',['solar','energy','esg'],[pg('Energy &amp; sustainability','energy-sustainability.html'),cs('retail-ahu-scheduling')]),
         ('airport-energy-billing.html',1,'videos/hero-frames/08-airport.jpg','Tenant-wise metering and billing, without the spreadsheets.',['airports','energy','deploy'],[pg('Energy &amp; sustainability','energy-sustainability.html'),pg('ScaleData, the data platform','scaledata.html')]),
         ('highway-generators.html',2,'videos/hero-frames/09-city-dusk.jpg','Every generator on the highway, fuelled and serviced on time.',['generators','visits','deploy'],[po('diesel-theft-telecom-tower-sites'),cs('tower-company-fuel')]),
         ('battery-ups.html',3,'videos/hero-frames/07-data-centre.jpg','Know which battery fails next, before it does.',['battery','datacentre','visits'],[po('ups-battery-health-monitoring'),cs('colocation-data-centres')])]
    for f,n,im,h1,ids,rel in USE:
        name,line=smore(n);t=html.unescape(name)
        P[f]=(f'{t} | UNiLENZ',html.unescape(line),hero('Use case · '+name,h1,line)+media(img(im,t))+qa(ids)+related(rel))
    P['command-centre.html']=('24x7 command centre | UNiLENZ','24×7 expert-led operations with runbooks and remote diagnostics: faster triage, fewer site visits.',
        hero('Command centre','A 24x7 command centre watching your sites.',KB['commandcentre']['a'])+media(img('videos/portfolio/05-command.jpg','The 6th Energy 24x7 command centre'),['Always on','Proactive and predictive','Rapid response','SLA tracking','Customer first'])+qa(['response','visits','deploy'])+related([po('ups-battery-health-monitoring'),cs('tech-park-buildings'),pg('How UNiLENZ works','platform.html')]))
    P['customers.html']=('Customers | UNiLENZ','What changes at sites after UNiLENZ is switched on: less energy, fewer site visits, faster fixes.',
        hero('Customers','What changes after UNiLENZ is switched on.',KB['results']['a'])+cases()+qa(['cases','scale','who']))
    P['about.html']=('About 6th Energy | UNiLENZ','6th Energy builds UNiLENZ: its own hardware, data platform and applications for physical infrastructure.',
        hero('Company','About 6th Energy.',KB['company']['a'])+qa(['scale','where','security'],'More about us'))
    P['careers.html']=('Careers | 6th Energy','Open roles at 6th Energy, the team behind UNiLENZ: hardware, edge software, data platform and 24x7 operations.',
        hero('Company','Build the systems that run real sites.','We make our own sensors, gateways, data platform and applications, and we run the 24x7 command centre that watches them. Your work ships to equipment in banks, towers, stores and data centres.').replace('<a href="contact.html" class="btn">Book a free demo</a>','<a href="#roles" class="btn">See open roles</a>')+careers())
    for r in ROLES:
        P[r['slug']+'.html']=(html.unescape(r['title'])+' | Careers at 6th Energy',html.unescape(r['summary']),role_page(r))
    P['contact.html']=('Contact | UNiLENZ','Book a free 30-minute call with UNiLENZ engineers, or email sales@6thenergy.com.',
        hero('Company','Talk to an engineer.','A free 30-minute call about your locations and systems. Or write to <a href="mailto:sales@6thenergy.com">sales@6thenergy.com</a>.').replace('<a href="contact.html" class="btn">Book a free demo</a>','')+BOOK+qa(['callwhat','deploy','price'],'Before the call'))
    SIG={'scale-x.html':('SCALE X intelligent edge | UNiLENZ','SCALE X is the UNiLENZ edge gateway: 140+ protocols, local rules, and control that keeps running when the connection drops.',SG.scalex()),
         'banking.html':('Banking & ATM monitoring | UNiLENZ','What UNiLENZ watches in a bank branch and at an ATM, room by room: 18 points in a branch, 16 at an ATM, on one screen.',SG.banking(CASE['private-bank-branches'])),
         'solar-bess-dg.html':('Solar, BESS & DG optimisation | UNiLENZ','UNiLENZ runs solar, batteries and generators in the cheapest order that keeps the site up.',SG.solar())}
    T=lambda t,d,b:(t,d,b)
    SIG.update({
     'platform.html':T('How UNiLENZ works | UNiLENZ','How UNiLENZ connects enterprise IT and physical infrastructure: devices, SCALE X edge, ScaleData and applications, on one platform.',S2.platform()),
     'scaledata.html':T('ScaleData platform | UNiLENZ','ScaleData brings infrastructure, enterprise and unstructured data together, tags it with context and runs on private cloud, public cloud or on-premises.',S2.scaledata()),
     'energy-sustainability.html':T('Energy & sustainability | UNiLENZ','24x7 energy monitoring, optimisation and audit-ready ESG reporting for Scope 1, 2 and 3.',S2.energy()),
     'buildings-data-centres.html':T('Buildings & data centres | UNiLENZ','BMS, DCIM, EMS, cooling AI and battery health on one data layer and one screen.',S2.bdc()),
     'safety-security.html':T('Safety & security | UNiLENZ','AI on your existing CCTV, linked to fire, access and intrusion signals. Field-tested on armed-hours battery removal.',S2.safety()),
     'data-centres.html':T('Data centre monitoring | UNiLENZ','Monitoring for data centres, MSCs, container data centres and smart racks: power, cooling, fire and access.',S2.datacentres()),
     'retail.html':T('Multi-site retail energy | UNiLENZ','AHU scheduling that follows store hours: 29.9% lower energy at the best store in a live four-store deployment.',S2.retail(CASE['retail-ahu-scheduling'])),
     'telecom.html':T('Telecom tower monitoring | UNiLENZ','Remote monitoring for tower sites: HVAC, DG, fuel, battery, access and cameras, with fuel theft alerts.',S2.telecom(CASE['tower-company-fuel'])),
     'enterprise-buildings.html':T('Enterprise building monitoring | UNiLENZ','HVAC, lighting, meters, water, fire, access and CCTV from every floor of every building on one view.',S2.buildings(CASE['tech-park-buildings'])),
     'airport-energy-billing.html':T('Airport tenant energy billing | UNiLENZ','Prepaid and postpaid tenant metering for airports: ERP tariffs, invoices, payment tracking, and remote cut-off only after a person approves it.',S2.airport()),
     'highway-generators.html':T('Highway generator monitoring | UNiLENZ','Every DG across highway toll plazas on one platform: predictive fuel fills, maintenance and pilferage alerts.',S2.highway()),
     'battery-ups.html':T('Battery & UPS monitoring | UNiLENZ','Battery-by-battery health scores for every UPS: voltage, impedance and temperature, so you replace only what needs it.',S2.battery()),
     'command-centre.html':T('24x7 command centre | UNiLENZ','24×7 expert-led operations with runbooks and remote diagnostics. Under one minute average alert acknowledgement.',S2.command()),
     'customers.html':T('Customers | UNiLENZ','What changes at sites after UNiLENZ is switched on: less energy, fewer site visits, faster fixes.',S2.customers(cases())),
     'micro-data-centres.html':T('Micro data centres: racks and containers on one screen | UNiLENZ','A small data centre in one rack or one container, with power, cooling, fire, access and cameras watched day and night.',MD.micro()),
     'smart-racks.html':T('Smart racks: power, cooling, fire and access in one rack | UNiLENZ','Sixteen points in one rack on one screen: power, UPS, batteries, cooling, smoke, a Bluetooth lock and a camera.',MD.smart_racks()),
     'container-data-centres.html':T('Container data centres: monitoring, cooling and PUE | UNiLENZ','Fifteen points in one container on one screen: power, generator, cooling, PUE, smoke, water, doors and cameras.',MD.container()),
     'solutions.html':T('All solutions: energy, fuel, cooling, safety and business systems | UNiLENZ','Every UNiLENZ solution in one place: energy, solar, diesel, chillers, fire, security, EV chargers and business systems, by type of site.',SL.solutions()),
     'products.html':T('Products: sensors, cameras, meters and gateways | UNiLENZ','The sensors, cameras, meters, gateways and software behind UNiLENZ. Browse by product, or by type of location.',PR.products()),
     'business-systems.html':T('Business systems | UNiLENZ','Connect ERP, CRM, HR, finance and procurement to the equipment at every location, so questions about cost, stock or cash get one answer.',S3.business()),
     'about.html':T('About 6th Energy | UNiLENZ','6th Energy builds UNiLENZ: its own hardware, edge, data platform and applications, run by a 24x7 command centre.',S2.about())})
    P.update(SIG)
    TAIL=TAIL.replace('</body>','<script src="sub.js?v=s10"></script>\n</body>',1)
    out=[]
    for f,(title,desc,body) in P.items():
        h=re.sub(r'<title>.*?</title>',f'<title>{esc(title)}</title>',HEAD,count=1,flags=re.S)
        h=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{esc(desc)}">',h,count=1)
        h=h.replace('<body>','<body class="subpage">',1)
        dk=deck(f) if f not in SIG else ''
        if dk:
            dk='<span id="explore"></span>'+dk
            m='<section class="pg-sec"><h2 class="pg-h reveal">'
            q=body.find('<div class="pg-qa">');i=body.rfind('<section',0,q) if q>=0 else body.find(m+'Keep reading')
            body=body[:i]+dk+body[i:] if i>=0 else body+dk
        end=BOOK if f not in ('contact.html','careers.html') and f not in SIG and not f.startswith('careers-') else ''
        open(os.path.join(R,f),'w').write(h+'<main>'+body+'</main>\n'+end+'\n'+TAIL)
        out.append(f)
    return out
