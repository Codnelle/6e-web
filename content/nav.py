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
                      ('Meters','Energy, power quality and tenant meters','products.html#meters'),('Gateways and controllers','Connect and control equipment on site','products.html#gateways')]),
          ('Managed service',[('Command centre','People on watch, 24x7','command-centre.html')])]
SOLUTIONS=[('Energy &amp; fuel',[('Energy &amp; sustainability','energy-sustainability.html'),('Solar, BESS &amp; DG','solar-bess-dg.html'),('Smart mini grid','solutions.html#mini-grid'),
                             ('Battery &amp; UPS monitoring','battery-ups.html'),('Diesel accounting','solutions.html#diesel'),('Generator monitoring','solutions.html#generators'),('ATS monitoring','solutions.html#ats')]),
           ('Cooling &amp; safety',[('Buildings &amp; data centres','buildings-data-centres.html'),('Chiller plants','solutions.html#chillers'),('AC &amp; air handler control','solutions.html#ac-control'),
                             ('Temperature &amp; cold rooms','solutions.html#temperature'),('Fire safety','solutions.html#fire'),('Safety &amp; security','safety-security.html'),('Cabinet security','solutions.html#cabinets')]),
           ('Business systems',[('ERP, finance and sales','business-systems.html'),('Inventory and supply chain','business-systems.html'),('Reports and dashboards','business-systems.html'),('Forms and approvals','business-systems.html'),('Tenant energy billing','airport-energy-billing.html'),('PDU billing','solutions.html#pdu-billing')]),
           ('By site',[('Banking &amp; ATMs','banking.html'),('Data centres','data-centres.html'),('Multi-site retail','retail.html'),('Telecom tower sites','telecom.html'),('Enterprise buildings','enterprise-buildings.html'),
                       ('Airports','airport-energy-billing.html'),('Highway tolls','highway-generators.html'),('EV charging sites','solutions.html#ev-chargers'),('Textile mills','solutions.html#textile')])]

RACK=('<svg class="mdc-art" viewBox="0 0 120 150" aria-hidden="true"><rect x="22" y="6" width="76" height="138" rx="4"/>'
      +''.join(f'<rect x="30" y="{16+k*17}" width="60" height="11" rx="1.5" class="u"/><circle cx="84" cy="{21.5+k*17}" r="1.6" class="{"al" if k==4 else "ok"}"/>' for k in range(7))
      +'<path d="M8 40h12M8 75h12M100 58h12M100 110h12" class="w"/><circle cx="8" cy="40" r="2.4" class="s"/><circle cx="8" cy="75" r="2.4" class="s"/><circle cx="112" cy="58" r="2.4" class="s"/><circle cx="112" cy="110" r="2.4" class="s"/></svg>')

def _links(items,pre):
    # (name, line, page) or (name, page)
    return ''.join(f'<a href="{pre}{i[-1]}"><b>{i[0]}</b>'+(f'<span>{i[1]}</span>' if len(i)==3 else '')+'</a>' for i in items)
# Everything in a menu is on screen at once: no second level to hover through.
def _flat(cols,feat,pre,kind,all_link=None):
    # cols: list of columns, each a list of (heading, items)
    body=''.join('<div class="mflt-c">'+''.join(f'<div class="mflt-g"><h5>{g}</h5><div class="mflt-l">{_links(i,pre)}</div></div>' for g,i in c)+'</div>' for c in cols)
    foot=f'<a class="mflt-all" href="{pre}{all_link[1]}">{all_link[0]}</a>' if all_link else ''
    return f'<div class="mega"><div class="mcols mflt mflt-{kind}">{body}{feat}{foot}</div></div>'

def nav(pre=''):
    mdc=(f'<a href="{pre}micro-data-centres.html" class="feat mf-mdc"><em>Featured</em>{RACK}<b>Micro data centres</b>'
         '<span>Smart racks and container data centres. Power, cooling, fire, access and cameras, on one screen.</span>'
         '<span class="mdc-f">16 points in a smart rack · 15 in a container</span><ins>See micro data centres →</ins></a>')
    case=(f'<a href="{pre}case-studies/retail-ahu-scheduling.html" class="feat mf-case"><em>Live deployment · Retail</em><b>AC that follows store hours</b>'
          '<span class="mfc-q">AHU hours per day outside store hours</span><div class="mfc-bars"><div><i>Before</i><span><s style="width:100%"></s></span><u>19 h</u></div>'
          '<div class="on"><i>After</i><span><s style="width:6.6%"></s></span><u>1.25 h</u></div></div><div class="mfc-res"><strong>29.9%</strong><small>lower energy at the best store</small></div>'
          '<span class="mfc-ft">4 stores · 41 AHUs · <ins>Read the case study →</ins></span></a>')
    li=lambda label,body:f'<li class="has"><button class="nb" aria-expanded="false">{label} {CHEV}</button>\n      {body}</li>'
    narrow=lambda items:'<div class="mega narrow"><div class="mcols one">'+''.join(f'<a href="{pre}{h}"><b>{a}</b><span>{b}</span></a>' for a,b,h in items)+'</div></div>'
    # explainer film: the page's own lightbox script picks up .vph[data-explainer]
    vid=(f'<div class="feat mf-vid"><div class="vph sm" data-label="UNiLENZ in two minutes" data-src="{pre}videos/explainers/unilenz-explainer.mp4" data-poster="{pre}videos/explainers/unilenz-poster.jpg" data-explainer="1" data-dur="2:12"></div>'
         f'<b>UNiLENZ in two minutes</b><span>Banks, towers, stores, data centres, mills and solar.</span></div>')
    res=(f'<div class="mega mres"><div class="mcols"><div class="mres-l"><a href="{pre}insights/index.html"><b>Blog</b><span>Every article, newest first</span></a><a href="{pre}case-studies/index.html"><b>Case studies</b><span>One story per vertical</span></a></div>{vid}</div></div>')
    return ('<nav id="nav"><ul class="mn">\n    '
            +li('Products',_flat([[PRODUCTS[0]],[PRODUCTS[1],PRODUCTS[3]],[PRODUCTS[2]]],mdc,pre,'p',('All products →','products.html')))+'\n    '
            +li('Solutions',_flat([[SOLUTIONS[0]],[SOLUTIONS[1]],[SOLUTIONS[3]],[SOLUTIONS[2]]],case,pre,'s',('All solutions →','solutions.html')))+'\n    '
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
