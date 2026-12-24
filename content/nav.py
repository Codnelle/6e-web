# The site menu. Run: python3 content/nav.py  (rewrites <nav id="nav"> on every page, then run content/build.py)
# Products = things a customer can buy on their own (horizontal). Solutions = a whole problem solved (vertical).
import glob,os,re
R=os.path.join(os.path.dirname(__file__),'..')
CHEV='<svg viewBox="0 0 10 6"><path d="M1 1l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'

PRODUCTS=[('Complete systems',[('Micro data centres','Racks and containers, on one screen','micro-data-centres.html'),
                               ('Smart racks','Power, cooling, fire and access in one rack','smart-racks.html'),
                               ('Container data centres','The whole container on one screen','container-data-centres.html')]),
          ('Edge &amp; software',[('SCALE X','Edge gateway, 140+ protocols','scale-x.html'),
                                  ('ScaleData','Data platform and app builder','scaledata.html'),
                                  ('UNiLENZ apps','Web and mobile app','platform.html')]),
          ('Devices',[('Sensors','20+ types','products.html#sensors'),('Cameras','AI and thermal cameras','products.html#cameras'),
                      ('Meters','Energy, power quality and tenant meters','products.html#meters'),('Gateways and controllers','Connect and control equipment on site','products.html#gateways')])]
# Laid out like a solutions menu split in two: industries with a line each on the left, needs as a short list in the tinted panel.
INDUSTRIES=[('Banking &amp; ATMs','Branches and ATMs on one screen','banking.html'),('Data centres','Halls, power and cooling','data-centres.html'),('Multi-site retail','AC that follows store hours','retail.html'),
            ('Telecom tower sites','Fuel, batteries and doors at every tower','telecom.html'),('Enterprise buildings','Every floor on one screen','enterprise-buildings.html'),('Airports','Energy bills for every tenant','airport-energy-billing.html'),
            ('Highway tolls','Generators and fuel at each plaza','highway-generators.html'),('EV charging sites','Know which charger is down','solutions.html#ev-chargers'),('Textile mills','Machines, compressors and chillers','solutions.html#textile')]
NEEDS=[('Energy &amp; sustainability','energy-sustainability.html'),('Solar, BESS &amp; DG','solar-bess-dg.html'),('Smart mini grid','solutions.html#mini-grid'),('Battery &amp; UPS monitoring','battery-ups.html'),
       ('Generators and diesel','solutions.html#generators'),('ATS monitoring','solutions.html#ats'),('AC &amp; air handler control','solutions.html#ac-control'),
       ('Chiller plants','solutions.html#chillers'),('Temperature &amp; cold rooms','solutions.html#temperature'),('Safety &amp; security','safety-security.html'),('Fire safety','solutions.html#fire'),
       ('Tenant energy billing','airport-energy-billing.html'),('PDU billing','solutions.html#pdu-billing'),('Business systems','business-systems.html')]

RACK=('<svg class="mdc-art" viewBox="0 0 120 150" aria-hidden="true"><rect x="22" y="6" width="76" height="138" rx="4"/>'
      +''.join(f'<rect x="30" y="{16+k*17}" width="60" height="11" rx="1.5" class="u"/><circle cx="84" cy="{21.5+k*17}" r="1.6" class="{"al" if k==4 else "ok"}"/>' for k in range(7))
      +'<path d="M8 40h12M8 75h12M100 58h12M100 110h12" class="w"/><circle cx="8" cy="40" r="2.4" class="s"/><circle cx="8" cy="75" r="2.4" class="s"/><circle cx="112" cy="58" r="2.4" class="s"/><circle cx="112" cy="110" r="2.4" class="s"/></svg>')

def _links(items,pre):
    # (name, line, page) or (name, page)
    return ''.join(f'<a href="{pre}{i[-1]}"><b>{i[0]}</b>'+(f'<span>{i[1]}</span>' if len(i)==3 else '')+'</a>' for i in items)
# Everything in a menu is on screen at once: no second level to hover through.
def _products(feat,pre):
    cols=''.join(f'<div><h5>{g}</h5>{_links(i,pre)}</div>' for g,i in PRODUCTS)
    strip=_links([('Command centre','24×7 expert-led operations','command-centre.html'),('How it works','From the equipment to your screen','platform.html'),('All products →','By product or by type of site','products.html')],pre)
    return f'<div class="mega mgx"><div class="mcols mgx-in"><div class="mgx-m"><div class="mgx-c">{cols}</div><div class="mgx-s">{strip}</div></div><div class="mgx-p">{feat}</div></div></div>'
def _solutions(pre):
    return (f'<div class="mega mgx mgx-sol"><div class="mcols mgx-in"><div class="mgx-m"><h5>By industry</h5><div class="mgx-g">{_links(INDUSTRIES,pre)}</div>'
            f'<div class="mgx-s">{_links([("All solutions →","Everything we watch and connect, by type of site","solutions.html")],pre)}</div></div>'
            f'<div class="mgx-p"><h5>By need</h5><div class="mgx-n">{_links(NEEDS,pre)}</div></div></div></div>')

def nav(pre=''):
    mdc=(f'<a href="{pre}micro-data-centres.html" class="feat mf-mdc"><em>Featured</em>{RACK}<b>Micro data centres</b>'
         '<span>Smart racks and container data centres. Power, cooling, fire, access and cameras, on one screen.</span>'
         '<span class="mdc-f">16 points in a smart rack · 15 in a container</span><ins>See micro data centres →</ins></a>')
    li=lambda label,body:f'<li class="has"><button class="nb" aria-expanded="false">{label} {CHEV}</button>\n      {body}</li>'
    narrow=lambda items:'<div class="mega narrow"><div class="mcols one">'+''.join(f'<a href="{pre}{h}"><b>{a}</b><span>{b}</span></a>' for a,b,h in items)+'</div></div>'
    # explainer film: the page's own lightbox script picks up .vph[data-explainer]
    vid=(f'<div class="feat mf-vid"><div class="vph sm" data-label="UNiLENZ in two minutes" data-src="{pre}videos/explainers/unilenz-explainer.mp4" data-poster="{pre}videos/explainers/unilenz-poster.jpg" data-explainer="1" data-dur="2:12"></div>'
         f'<b>UNiLENZ in two minutes</b><span>Banks, towers, stores, data centres, mills and solar.</span></div>')
    res=(f'<div class="mega mres"><div class="mcols"><div class="mres-l"><a href="{pre}insights/index.html"><b>Blog</b><span>Every article, newest first</span></a><a href="{pre}case-studies/index.html"><b>Case studies</b><span>One story per vertical</span></a></div>{vid}</div></div>')
    return ('<nav id="nav"><ul class="mn">\n    '
            +li('Products',_products(mdc,pre))+'\n    '
            +li('Solutions',_solutions(pre))+'\n    '
            +f'<li><a href="{pre}platform.html">How it works</a></li>\n    '
            +li('Resources',res)+'\n    '
            +li('Company',narrow([('About 6th Energy','22+ years, 18 countries','about.html'),('Careers','Join the team','careers.html'),('Contact','Talk to a human','contact.html')]))
            +'\n  </ul></nav>')

if __name__=='__main__':
    n=0
    for f in glob.glob(os.path.join(R,'*.html'))+glob.glob(os.path.join(R,'*','*.html')):
        s=open(f).read()
        if '<nav id="nav">' not in s: continue
        pre='../' if os.path.dirname(os.path.abspath(f))!=os.path.abspath(R) else ''
        s=re.sub(r'<nav id="nav">.*?</nav>',lambda m:nav(pre),s,count=1,flags=re.S)
        open(f,'w').write(s);n+=1
    print('menu written to',n,'pages')
