# Signature bodies for the remaining stand-alone pages. Same rules as signature.py:
# content from the 6th Energy deck (v23/v24, no partner slides), nothing reused from the homepage,
# and anything simulated is labelled as illustrative or sample.
import math,random
from signature import esc,cta,nxt,split_hero,head

def proof(case,tag=None):
    tag=tag or ('Live deployment' if case.get('real') else 'Illustrative deployment')
    st=''.join(f'<div><b>{v}</b><span>{l}</span></div>' for v,l in case['stats'][:3])
    return (f'<section class="sg-sec"><a class="sg-proof reveal" href="case-studies/{case["slug"]}.html"><div><em>{tag}</em>'
            f'<h3>{esc(case["title"])}</h3><span>{esc(case["who"])}</span></div><div class="sg-proof-s">{st}</div><i>Read it →</i></a></section>')
def sec(h,body,cls=''):return f'<section class="sg-sec {cls}">{h}{body}</section>'
def tiles(items,cols=3,num=True):
    it=''.join(f'<div>{f"<i>{n+1:02d}</i>" if num else ""}<b>{a}</b>{f"<span>{b}</span>" if b else ""}</div>' for n,(a,b) in enumerate(items))
    return f'<div class="sg-tiles c{cols} reveal">{it}</div>'
def steps(items):
    return '<ol class="sg-steps reveal">'+''.join(f'<li><i>{n+1:02d}</i><b>{a}</b><span>{b}</span></li>' for n,(a,b) in enumerate(items))+'</ol>'
def pipe(st):
    return ('<div class="pipe reveal">'+''.join(f'<div><i>{n+1:02d}</i><h4>{t}</h4><ul>'+''.join(f'<li>{x}</li>' for x in xs)+'</ul></div>' for n,(t,xs) in enumerate(st))+'</div>')
def tl(items,note):
    return ('<ol class="tl reveal">'+''.join(f'<li class="{k}"><time>{t}</time><div><b>{a}</b><p>{p}</p></div></li>' for t,a,p,k in items)+'</ol>'
            f'<em class="sg-note">{note}</em>')
def tabs(name,items):
    """items: (key,label,html). Generic tab set handled by sub.js [data-tabs]."""
    b=''.join(f'<button data-t="{k}"{" class=on" if n==0 else ""}>{l}</button>' for n,(k,l,h) in enumerate(items))
    p=''.join(f'<div class="tb-p{" on" if n==0 else ""}" data-p="{k}">{h}</div>' for n,(k,l,h) in enumerate(items))
    return f'<div class="tb reveal" data-tabs="{name}"><div class="tb-b">{b}</div>{p}</div>'
def plain_hero(h1,lead,facts=None):
    f=''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a,b in facts) if facts else ''
    return (f'<section class="sg-hero sg-hero1"><div class="sg-hc"><h1>{h1}</h1><p>{lead}</p><a href="contact.html" class="btn">Book a free demo</a></div>'
            f'{f"<div class=sg-facts>{f}</div>" if f else ""}</section>')

# ---- floor-plan engine (shared with the banking page's styles and JS)
def _psvg(key,rooms,extra,pins):
    r=''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}"/><text x="{x+14}" y="{y+24}">{t}</text>' for x,y,w,h,t in rooms)
    p=''.join(f'<g class="bk-pin" data-i="{n}" transform="translate({x} {y})" tabindex="0"><circle r="13"/><text y="4">{n+1}</text></g>' for n,(a,b,c,x,y) in enumerate(pins))
    return f'<svg viewBox="-4 -4 808 488" class="bk-svg" data-plan="{key}" role="img" aria-label="Plan with monitored points"><g class="rm">{r}</g><g class="fxg">{extra}</g>{p}</svg>'
def _plist(key,pins):
    cats={}
    for n,(a,b,c,x,y) in enumerate(pins):cats.setdefault(c,[]).append((n,a,b))
    out=''.join(f'<div class="bk-cat"><h4>{c}</h4><ul>'+''.join(f'<li data-i="{n}"><i>{n+1}</i><b>{a}</b>{f"<span>{b}</span>" if b else ""}</li>' for n,a,b in it)+'</ul></div>' for c,it in cats.items())
    return f'<div class="bk-list" data-plan="{key}">{out}</div>'
def plans(tabs_):
    tog=''
    if len(tabs_)>1:
        tog='<div class="bk-tog reveal" role="tablist">'+''.join(f'<button{" class=on" if n==0 else ""} data-k="{k}" role="tab">{l}</button>' for n,(k,l,*_) in enumerate(tabs_))+'</div>'
    svgs=''.join(_psvg(k,r,e,p) for k,l,r,e,p in tabs_);lists=''.join(_plist(k,p) for k,l,r,e,p in tabs_)
    return f'<div class="bk">{tog}<div class="bk-wrap reveal" data-bk data-k="{tabs_[0][0]}"><div class="bk-plan">{svgs}</div>{lists}</div></div>'
def fx(*rects,cls='fx'):return ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" class="{cls}"/>' for x,y,w,h in rects)

# ================================================================ PLATFORM
STACK=[('05','Execute','Command centre, alerts &amp; work orders'),('04','Learn','Rules &amp; AI'),('03','Analyse','ScaleData platform'),('02','Collect','SCALE X intelligent edge'),('01','Sense','6E devices + your equipment')]
def platform():
    stack=''.join(f'<div class="stk-l" style="--d:{k}"><i>{n}</i><b>{t}</b><span>{d}</span></div>' for k,(n,t,d) in enumerate(STACK))
    hero=('<section class="pf-hero"><div class="pf-copy"><h1>One platform, from the machine to the fix.</h1>'
          '<p>Our own devices, edge gateway, data platform and applications, with a 24x7 command centre on top. Built to work as one, so nothing gets lost between vendors.</p>'
          '<div class="pf-cta"><a href="contact.html" class="btn">Book a free demo</a><a href="#explore" class="pf-link">Explore the platform ↓</a></div></div>'
          f'<div class="pf-stack" aria-hidden="true">{stack}</div></section><span id="explore"></span>')
    IT=['Finance','Sales &amp; CRM','HR','Procurement','Operations','IT &amp; helpdesk','Documents']
    OT=['Buildings','Data centres','Manufacturing','Energy &amp; utilities','Airports &amp; transport','Warehouses','Multi-site operations']
    col=lambda xs,s:''.join(f'<li data-w="{s}">{x}</li>' for x in xs)
    worlds=sec(head('','Business systems on one side. Machines on the other.','Most companies run these as two separate worlds. UNiLENZ sits in the middle and reads both.'),
        '<div class="sx-wire pf-w reveal" data-wire><svg class="sx-svg" aria-hidden="true"></svg>'
        f'<div class="sx-g sx-l"><h4>Enterprise IT</h4><ul>{col(IT,"l")}</ul></div>'
        '<div class="sx-core"><div class="sx-dev pf-core"><b>UNiLENZ</b><ul><li>ScaleData · unified data</li><li>Tryxi · AI engine, in development</li><li>SCALE X · intelligent edge</li><li>Devices · sensors, cameras, meters</li></ul></div></div>'
        f'<div class="sx-g sx-r"><h4>Physical infrastructure</h4><ul>{col(OT,"r")}</ul></div></div>')
    rows=[('Siloed devices that each run on their own','Enterprise and physical systems unified: sensors, meters, controllers'),
          ('Data that is not integrated or trusted','Unified intelligence: analytics, AI, rules and workflows together'),
          ('Too many applications: BMS, DCIM, EMS and unused features','Enterprise systems connected: ERP, CRM, finance, billing'),
          ('Reports first. Outcomes come last.','Outcomes and KPIs first. The business decides what matters.')]
    vs=sec(head('','Start from the outcome, not the technology.'),
        '<div class="vs reveal"><div class="vs-h"><span>The old way · technology-led</span><span>The UNiLENZ way · outcome-led</span></div>'+
        ''.join(f'<div class="vs-r"><p>{a}</p><i>→</i><p>{b}</p></div>' for a,b in rows)+'</div>')
    i2i=sec(head('','Intent to intelligence, in four steps.','A working solution without a traditional software project.'),
        steps([('Define','The business problem, or the outcome you want.'),('Connect','The enterprise and infrastructure data that matters.'),
               ('Configure','Applications, rules, intelligence and workflows.'),('Execute','Measurable outcomes, tracked on the same platform.')]))
    caps=sec(head('','Six things the platform does.'),tiles([('Data ingestion &amp; integration','Structured, unstructured and real-time data.'),('Contextualisation','Business, operational and asset context on every value.'),
        ('AI &amp; analytics','Predict, optimise and recommend.'),('Application development','Apps and workflows without traditional coding.'),
        ('Workflow automation','Orchestrated across enterprise and physical systems.'),('Governance &amp; security','Trusted, compliant, role-based access.')]))
    hw=sec(head('','On our own hardware, edge to cloud.'),
        '<div class="hw reveal">'+''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a,b in [('20+','sensor types'),('8','camera types, including thermal'),('7','gateway variants'),('1U','SCALE X intelligent edge'),('Meters','for power quality'),('Wi-Fi · 4G/5G · Ethernet · LoRa · Bluetooth','connectivity')])+'</div>')
    G=[('Buildings &amp; facilities',['BMS','IWMS','Lighting controls','Water &amp; utility','Asset management','Ticketing &amp; service'],'buildings-data-centres.html'),
       ('Energy &amp; power',['EMS','Power quality','Solar','BESS','DG monitoring','EV charging','LV panel','ESG'],'energy-sustainability.html'),
       ('Critical infrastructure',['DCIM','HVAC &amp; cooling AI','Battery health','Predictive maintenance'],'data-centres.html'),
       ('Safety &amp; security',['Fire &amp; life safety','Access control','CCTV &amp; video analytics','Thermal cameras'],'safety-security.html')]
    apps=sec(head('','Applications that share one data layer.','Switch them on as you need them. One dashboard, one mobile app.'),
        '<div class="apps4 reveal">'+''.join(f'<a href="{h}"><b>{t}</b><div>'+''.join(f'<span>{x}</span>' for x in xs)+'</div><i>Explore →</i></a>' for t,xs,h in G)+'</div>')
    bg=tabs('bg',[('b','Brownfield: an existing site','<div class="bg2"><div><h3>Make what you already have intelligent.</h3><ul><li>Legacy and new systems connected together</li><li>No rip-and-replace: keep existing equipment</li><li>Multi-vendor, multi-protocol, any OEM</li><li>Rapid deployment, outcomes early</li></ul></div></div>'),
                  ('g','Greenfield: a new site','<div class="bg2"><div><h3>Intelligent from day one.</h3><ul><li>Integrated design and deployment</li><li>Edge, sensors and applications from 6th Energy and partner OEMs</li><li>One architecture across sites and regions</li><li>Ready for AI and sustainability goals</li></ul></div></div>')])
    bgs=sec(head('','New building or old one, it works the same way.'),bg)
    why=sec(head('','Why teams choose UNiLENZ.'),tiles([('22 years of domain expertise','Physical infrastructure and enterprise operations.'),('Vendor-neutral','140+ protocols, multiple OEMs, no single-vendor lock-in.'),
        ('Your data, your control','Cloud, on-premises or your own cloud.'),('Lower technology cost','One platform replaces point solutions and integration work.'),
        ('Start anywhere','One function, asset or site, then expand at your pace.'),('Enterprise-grade security','Role-based access and audit trails, deployed in BFSI and government.')]))
    return hero+worlds+vs+i2i+caps+hw+apps+bgs+why+cta('See the whole stack on one of your sites.','A 30-minute call with an engineer. Bring one site and the systems on it.')+\
        nxt([('Platform','SCALE X, the intelligent edge','scale-x.html'),('Platform','ScaleData, the data platform','scaledata.html'),('Company','The 24x7 command centre','command-centre.html')])

# ================================================================ SCALEDATA
def scaledata():
    src=[('Physical infrastructure',['Meters','Sensors','BMS','EMS','HVAC','DG','Solar','BESS']),('Enterprise systems',['ERP','CRM','HR','Finance','Procurement','Facilities']),('Unstructured',['Utility bills','Contracts','Reports','Images','Documents'])]
    vis=('<div class="cv">'+''.join(f'<div class="cv-s" style="--k:{n}"><h4>{t}</h4><div>'+''.join(f'<span>{x}</span>' for x in xs)+'</div></div>' for n,(t,xs) in enumerate(src))+
         '<div class="cv-core"><b>ScaleData</b><span>One trusted source</span></div></div>')
    hero=split_hero('','Every reading and every record, in one place you own.',
        'ScaleData brings machine data, business systems and documents together, cleans them, and tags every value with the site, asset and business context it belongs to.',
        vis,[('3','kinds of data, one foundation'),('3','ways to deploy it'),('Live + history','in the same place'),('0','mandatory third-party cloud')])
    J=[('Unify data','One trusted foundation across IT, physical infrastructure, functions and locations.',['Connect','Standardise','Govern','Reconcile'],''),
       ('Business intelligence','Define the requirement, then configure dashboards, rules and workflows. Real value, even before any AI.',['Dashboards','KPI tracking','Exception alerts','Workflows'],''),
       ('AI and plain-language questions','Ask what is driving a cost or which plant is at risk. Explain, predict, recommend, simulate.',['Explain','Predict','Recommend','Simulate'],'Tryxi, in development'),
       ('Collaborate, decide, act','Alerts, approvals, tasks and discussions in one mobile app.',['Approvals','Tasks','Alerts','Integrations'],'')]
    Q=['','','<div class="ask"><span>“Why did energy cost go up at the Pune site last month?”</span><span>“Which plant is most at risk of a cooling failure this week?”</span><em>Example questions</em></div>','']
    stp=('<div class="stp reveal" data-stp><div class="stp-n">'+''.join(f'<button{" class=on" if n==0 else ""} data-s="{n}"><i>{n+1:02d}</i>{a}</button>' for n,(a,*_) in enumerate(J))+'</div><div class="stp-ps">'+
         ''.join(f'<div class="stp-p{" on" if n==0 else ""}" data-s="{n}"><h3>{a}</h3><p>{b}</p><div class="chips2">'+''.join(f'<span>{t}</span>' for t in tg)+f'</div>{Q[n]}{f"<em class=stp-st>{st}</em>" if st else ""}</div>' for n,(a,b,tg,st) in enumerate(J))+
         '</div><div class="stp-bar"><i></i></div></div>')
    jour=sec(head('','Value at every stage, not only at the end.','A progressive journey. Each stage pays for itself before the next one starts.'),stp)
    dep=sec(head('','Deploy it where your IT team wants it.'),
        '<div class="dep reveal"><div><b>Private cloud</b><span>Your own tenancy.</span></div><div><b>Public cloud</b><span>Managed for you.</span></div><div><b>On-premises</b><span>Inside your data centre.</span></div></div>'
        '<div class="sx-two reveal"><div><h4>Security built for regulated industries</h4><p>Role-based access, audit trails and governance. Secure ingestion and storage of every reading.</p></div>'
        '<div><h4>Real-time and historical</h4><p>Stream analytics on live data, with the full history behind it, across every site, entity and geography.</p></div></div>')
    return hero+jour+dep+cta('Bring one data source. Leave with one view.','Tell us which systems you run. We will show you what they look like together.')+\
        nxt([('Platform','SCALE X, the intelligent edge','scale-x.html'),('Platform','How UNiLENZ works','platform.html'),('Insight','BMS vs DCIM vs EMS','insights/bms-vs-dcim-vs-ems.html')])

# ================================================================ ENERGY & SUSTAINABILITY
def _heat():
    D=['Mon','Tue','Wed','Thu','Fri','Sat','Sun'];out='';r=random.Random(3)
    for d,dn in enumerate(D):
        row=f'<b>{dn}</b>'
        for h in range(24):
            open_=(9<=h<21) if d<6 else False
            v=.75+r.random()*.25 if open_ else .12+r.random()*.08
            if d<5 and h in (6,7,8,21,22): v=.45+r.random()*.1    # AC on before opening / after closing
            if d==5 and h>=21: v=.6+r.random()*.1                 # left on Saturday night
            if d==6 and h<6: v=.55+r.random()*.1
            k=' x' if (d==5 and h==23) else ''
            row+=f'<i class="{k.strip()}" style="--v:{v:.2f}"></i>'
        out+=f'<div class="hm-r">{row}</div>'
    ax='<div class="hm-r hm-ax"><b></b>'+''.join(f'<span>{h:02d}</span>' if h%3==0 else '<span></span>' for h in range(24))+'</div>'
    return f'<div class="hm reveal">{out}{ax}<div class="hm-c c1">AC starts 3 hours before opening</div><div class="hm-c c2">Left running Saturday night into Sunday</div></div>'
def energy():
    loop=('<div class="loop"><svg viewBox="0 0 300 300" aria-hidden="true"><circle cx="150" cy="150" r="118"/><circle class="lp" cx="150" cy="150" r="118"/></svg>'
          '<span style="--a:0">Monitor</span><span style="--a:1">Analyse</span><span style="--a:2">Optimise</span><span style="--a:3">Report</span><b>24x7</b></div>')
    hero=split_hero('','Energy audits happen once a year. Your bills come every month.',
        'UNiLENZ monitors every energy source and system around the clock, finds the waste, fixes what it can automatically, and produces audit-ready ESG reports from the same data.',
        loop,[('24x7','monitoring, not an annual audit'),('Scope 1, 2, 3','emissions tracked'),('Multi-entity','group-wide reporting'),('Audit-ready','ESG reports')])
    week=sec(head('','Where the waste hides: the hours nobody is there.','A week of energy in one building, hour by hour. The brighter the cell, the more power drawn.'),
        _heat()+'<em class="sg-note">Illustrative week. This is the pattern we look for first on any site.</em>')
    F=[('Monitor','24x7 data from every source and system.',['Grid','Solar','BESS','DG','HVAC','Chillers','Lighting','Meters']),
       ('Analyse','Inefficiencies, trends, anomalies and opportunities.',['Usage &amp; trends','Anomaly detection','Benchmarking','Emissions']),
       ('Optimise','Rules, recommendations and automated controls.',['Demand management','Solar-BESS-DG','HVAC &amp; lighting','Tariff optimisation']),
       ('Report','Automated, accurate, audit-ready.',['Scope 1, 2 &amp; 3','ESG disclosures','Multi-entity','Audit-ready reports'])]
    four=sec(head('','The loop that runs every day.'),'<div class="four reveal">'+''.join(f'<div><i>{n+1:02d}</i><h4>{a}</h4><p>{b}</p><div class="chips2">'+''.join(f'<span>{t}</span>' for t in tg)+'</div></div>' for n,(a,b,tg) in enumerate(F))+'</div>')
    esg=sec(head('','ESG numbers from meters, not estimates.','Reports are built from the same readings the operations team uses, so they hold up to an auditor.'),
        '<div class="scope reveal"><div><i>Scope 1</i><b>Fuel you burn</b><span>Diesel in generators, tracked from fuel sensors and run hours.</span></div>'
        '<div><i>Scope 2</i><b>Electricity you buy</b><span>Grid consumption from energy meters, site by site.</span></div>'
        '<div><i>Scope 3</i><b>Your value chain</b><span>Brought in from utility bills, contracts and reports through ScaleData.</span></div></div>')
    ch=sec(head('','What changes.'),tiles([('Lower energy costs','Optimise consumption and cut peak demand.'),('Lower emissions','Track, reduce and report Scope 1, 2 and 3.'),
        ('Better use of resources','Electricity, fuel, water and assets.'),('Automated ESG reporting','Audit-ready and investor-ready.'),('Group-wide visibility','Across entities, sites and geographies.')],cols=5,num=False))
    return hero+week+four+esg+ch+cta('Find the hours you are paying for and not using.','Share one site’s bills. We will show you where we would look first.')+\
        nxt([('Use case','Solar, BESS &amp; DG optimisation','solar-bess-dg.html'),('Industry','Multi-site retail','retail.html'),('Insight','Cutting after-hours energy in retail stores','insights/cut-after-hours-energy-retail-stores.html')])

# ================================================================ BUILDINGS & DATA CENTRES
APPS=[('BMS','Building management','AHU-3 running · 22.5°C'),('DCIM','Data centre infrastructure','Rack load 64%'),('EMS','Energy management','Today 4,812 kWh'),
      ('HVAC &amp; cooling AI','Cooling that follows load','Setpoint +1°C, load matched'),('Battery health','VRLA and lithium-ion','1 string needs attention'),
      ('Power quality','Sags, swells, harmonics','2 voltage sags today'),('Water ingress','Leaks and flooding','All zones dry'),('PUE &amp; carbon','Efficiency and footprint','PUE 1.48')]
def bdc():
    silo=('<div class="silo">'+''.join(f'<span style="--k:{n}">{a}</span>' for n,(a,b,c) in enumerate(APPS))+'<b>One data layer · one screen</b></div>')
    hero=split_hero('','BMS, DCIM and cooling AI, on one screen.',
        'Buildings and data centres usually run a separate system for every job. UNiLENZ puts them on one data layer, so the cooling knows what the racks are doing and the energy team sees both.',
        silo,[('8','applications, one data layer'),('24x7','real-time monitoring'),('PUE','and carbon tracked'),('Multi-site','central control')])
    sw=('<div class="sw reveal" data-sw><div class="sw-b">'+''.join(f'<button data-a="{n}"{" class=on" if n<2 else ""}><b>{a}</b><span>{b}</span></button>' for n,(a,b,c) in enumerate(APPS))+'</div>'
        '<div class="sw-d"><div class="sw-top"><span>One dashboard</span><em data-c>2 applications on</em></div><div class="sw-g">'+
        ''.join(f'<div data-a="{n}"{" class=on" if n<2 else ""}><i>{a}</i><b>{c}</b></div>' for n,(a,b,c) in enumerate(APPS))+'</div><em class="sw-n">Sample screen</em></div></div>')
    swb=sec(head('','Switch on what you need. It all lands in one place.','Turn applications on and off to see how they share one dashboard.'),sw)
    W=[('Temperature &amp; humidity',''),('Energy and PUE',''),('Door access',''),('DG and fuel',''),('UPS and battery',''),('Water ingress',''),('HVAC',''),('Smoke, as part of the fire alarm system',''),('Access control, CCTV and motion','')]
    watch=sec(head('','What it watches, all the time.'),tiles(W,cols=3,num=True))
    gets=sec(head('','What teams get.'),steps([('Less unexpected downtime','Predictive alerts before a fault stops the site.'),('Cost-efficient operation','Power use tracked continuously.'),
        ('Reports that write themselves','Energy audits, uptime analysis and predictive maintenance insights.'),('Multi-site management','Every building and hall, centrally.')]))
    return hero+swb+watch+gets+cta('Put your BMS and DCIM on one screen.','We connect the systems you already have. No rip-and-replace.')+\
        nxt([('Industry','Data centres','data-centres.html'),('Industry','Enterprise buildings','enterprise-buildings.html'),('Insight','BMS vs DCIM vs EMS','insights/bms-vs-dcim-vs-ems.html')])

# ================================================================ SAFETY & SECURITY
def _frame(after=False):
    bats=''.join(f'<rect x="{150+k*62}" y="{150 if r==0 else 220}" width="52" height="56" rx="3" class="bt{" gone" if after and r==0 and k==2 else ""}"/>' for r in range(2) for k in range(4))
    box='<rect x="268" y="142" width="68" height="72" class="det"/><text x="268" y="134" class="dt">Object removed</text>' if after else ''
    return (f'<svg viewBox="0 0 560 360" class="cam{" aft" if after else ""}" role="img" aria-label="Camera view of a battery rack {"after" if after else "before"}">'
            '<rect x="0" y="0" width="560" height="360" class="bg"/><path d="M0 300 L560 300" class="fl"/>'
            f'<rect x="130" y="130" width="270" height="170" class="rk"/>{bats}{box}'
            f'<text x="16" y="26" class="ov">CAM 05 · ELECTRICAL ROOM</text><text x="544" y="26" class="ov r">{"AFTER" if after else "BEFORE"} · ARMED</text></svg>')
def safety():
    hero=split_hero('','Cameras that notice what people miss.',
        'UNiLENZ adds AI to the CCTV you already have and links it to fire, access and intrusion signals. Only confirmed risks raise an alarm, with the picture attached.',
        '<div class="fuse"><div style="--k:0"><i></i><b>Smoke sensor</b><span>Electrical room · smoke detected</span></div><div style="--k:1"><i></i><b>Thermal camera</b><span>Hotspot on panel 2</span></div><div style="--k:2"><i></i><b>CCTV analytics</b><span>Haze visible in frame</span></div>'
        '<div class="fuse-o"><em>Confirmed</em><b>Fire risk · Electrical room</b><span>Three signals agree. Alarm raised with images.</span></div><em class="sw-n">Sample incident</em></div>',
        [('AI','on existing CCTV'),('Armed-hours','alerts with images'),('1','incident view for fire, access and video'),('Edge','detection on site')])
    test=sec(head('','We tested it: a battery removed during armed hours.','Nothing should leave the electrical room while it is armed. We ran this at our own office: first a battery was taken from the rack, then the rack itself was moved.'),
        '<div class="ba reveal"><div><span>Before</span>'+_frame(False)+'</div><div><span>After</span>'+_frame(True)+'</div></div>'
        '<div class="sx-two reveal"><div><h4>What happened</h4><p>Edge AI on the camera detected both changes.</p></div><div><h4>What the command centre got</h4><p>The before and after images, stitched together, so the engineer could see exactly what was removed or moved.</p></div></div>'
        '<em class="sg-note">Field test at the 6th Energy office. Camera views redrawn for this page.</em>','sg-test')
    DET=[('Object removed','Something taken from a watched zone.'),('Object added','Something left behind.'),('Face cover','Masked faces at sensitive points.'),
         ('Access during armed hours','Entry while the site is armed.'),('Door open during armed hours','A door left or forced open.'),('Crowd','Unusual numbers in a zone.'),
         ('Camera tampering','Masking or a changed camera angle.'),('People detection','Presence where nobody should be.')]
    det=sec(head('','What the AI looks for.'),'<div class="det8 reveal">'+''.join(f'<div><i>DETECT</i><b>{a}</b><span>{b}</span></div>' for a,b in DET)+'</div>'
        '<div class="sx-conn reveal"><h4>Where it runs</h4><div><span>Diesel generators</span><span>Bank vaults</span><span>Bank branches</span><span>ATM vestibules</span><span>Off-site ATM rooms</span></div></div>')
    TH=[('Detect','Thermal image and hotspot detection.','Available now','now'),('Correlate','Thermal combined with current, voltage, vibration and usage.','Next phase','next'),
        ('Predict','Potential failure conditions, asset health and remaining life.','To be validated','val'),('Act','Recommended or automated corrective action.','Future','fut')]
    th=sec(head('','Thermal: from a hotspot to an intervention.','A hotspot on its own tells you little. Combined with electrical and operational data, it tells you what is about to fail. Here is where each step stands today.'),
        '<div class="road reveal">'+''.join(f'<div class="{k}"><em>{s}</em><b>{a}</b><span>{b}</span></div>' for a,b,s,k in TH)+'</div>')
    return hero+test+det+th+cta('Point it at one of your cameras.','We start with the CCTV you already have, on one site.')+\
        nxt([('Industry','Banking &amp; ATMs','banking.html'),('Insight','The bank branch monitoring checklist','insights/bank-branch-monitoring-checklist.html'),('Company','The 24x7 command centre','command-centre.html')])

# ================================================================ DATA CENTRES
DCP=[('DG controller for legacy gensets','','Power',80,370),('Smart DG integration','','Power',190,370),('Fuel sensor','','Power',390,380),('AC energy meter for legacy DG','','Power',130,440),
     ('3-phase AC energy meter','','Power',560,210),('Distribution panel integration','','Power',660,210),('UPS integration','','Power',740,110),('DC energy meter','','Power',740,60),
     ('Li-ion controller integration','','Power',560,60),('BHMS','Battery health monitoring','Power',650,60),('HVAC and AHU integration','','Cooling',100,70),
     ('Temperature and humidity','','Environment',250,70),('Smoke sensors','','Environment',360,70),('Water ingress','','Environment',420,260),
     ('Surveillance cameras','','Security',40,250),('Door access and touch keypads','','Security',560,350),('Attendance keypad','','Security',660,350),
     ('Smart cabinets over protocol','','Integration',250,180),('Any protocol-based smart device','','Integration',740,260)]
CTP=[('PDU monitoring','Power distribution and load','Power',200,150),('UPS monitoring','Status, load and alarms','Power',720,320),('Battery health','VRLA and Li-ion, voltage and life','Power',620,320),
     ('Energy and PUE','Usage and PUE insights','Power',640,200),('DG / diesel','Fuel, runtime and performance','Power',150,440),('Aircon control','Precision cooling','Cooling',640,110),
     ('Fan control','Speed and performance','Cooling',730,110),('Temperature and humidity','Optimal environment','Environment',330,110),('Fire and smoke','Early detection and alerts','Environment',450,110),
     ('Water ingress','Leaks and flooding','Environment',300,370),('Cameras','Inside and outside','Security',40,100),('Hidden camera','Discreet extra security','Security',520,370),
     ('Door open / close','Real-time status','Security',560,440),('Access control','Secure entry','Security',640,440),('Local recording (NVR)','On-site video storage','Security',700,250)]
RKP=[('PDU and energy','Over protocol','Power',290,400),('UPS','Over protocol','Power',510,420),('Battery health','Over protocol','Power',510,370),('Air-conditioner control','Over protocol','Cooling',660,90),
     ('Coolant distribution unit','','Cooling',660,420),('Fire and smoke','','Safety',290,50),('Fire suppression','Through relay','Safety',510,50),('Temperature and humidity','','Safety',290,130),
     ('Bluetooth lock','With the mobile app','Access',375,250),('External IP camera','','Access',740,50),('Rack monitoring in the app','','Software',130,200),
     ('SNMP agent','','Software',130,260),('Modbus/TCP agent','','Software',130,320),('REST API','','Software',130,380),('BMS integration','','Software',130,440),('Broadband / 4G','','Software',660,200)]
def _rack(mini=False):
    u=''.join(f'<rect x="{x+10}" y="{40+k*26}" width="160" height="20" rx="2" class="ru{" hot" if (x==200 and k==9) else ""}" style="--k:{k+(0 if x==200 else 3)}"/>' for x in (200,420) for k in range(15))
    return f'<rect x="200" y="20" width="180" height="440" class="rkf"/><rect x="420" y="20" width="180" height="440" class="rkf"/>{u}'
def datacentres():
    rk=f'<svg viewBox="180 0 440 480" class="rk-h" aria-hidden="true">{_rack(True)}</svg>'
    hero=split_hero('','Uptime you can see, from the generator to the rack.',
        'Large data centres, edge containers and single smart racks all fail in the same places: power, cooling, fire and access. UNiLENZ watches each one, over the protocols your equipment already speaks.',
        rk,[('19','integrations in a data centre or exchange'),('15','points in a container data centre'),('16','points in a smart rack'),('24x7','command centre')])
    dc_rooms=[(0,0,500,300,'Data hall'),(500,0,300,160,'UPS &amp; battery room'),(500,160,300,140,'Electrical panels'),(0,300,330,180,'DG yard'),(330,300,170,180,'Fuel'),(500,300,300,180,'Entry &amp; NOC')]
    dc_fx=fx((60,120,380,30),(60,180,380,30),(60,240,380,30))
    ct_rooms=[(0,60,560,340,'IT space · racks'),(560,60,240,340,'Power &amp; cooling bay'),(0,400,800,80,'Outside the container')]
    ct_fx=fx((120,180,380,40),(120,260,380,40))
    rk_rooms=[(200,20,180,440,'Rack A'),(420,20,180,440,'Rack B')]
    pl=plans([('dc','Data centres, MSCs &amp; exchanges · 19',dc_rooms,dc_fx,DCP),('ct','Container data centre · 15',ct_rooms,ct_fx,CTP),('rk','Smart rack · 16',rk_rooms,_rack(),RKP)])
    walk=sec(head('','Three kinds of site. The same four risks.','Pick a site type. Hover a point to see what it covers.'),pl)
    vals=sec(head('','What changes.'),tiles([('Centralised visibility','One platform for every site, device and system.'),('Real-time alerts','Instant notifications, faster response.'),
        ('Operational efficiency','Less downtime, less manual effort.'),('Energy and cost savings','Better efficiency, lower OPEX.'),('Secure and compliant','Enterprise-grade security, audit-ready logs.')],cols=5,num=False))
    return hero+walk+vals+cta('Watch one hall, one container or one rack first.','We integrate what is there over SNMP, Modbus and the rest, then expand.')+\
        nxt([('Applications','Buildings &amp; data centres','buildings-data-centres.html'),('Use case','Battery &amp; UPS monitoring','battery-ups.html'),('Insight','UPS battery health monitoring','insights/ups-battery-health-monitoring.html')])

# ================================================================ RETAIL
STORE_WATCH=['Energy','HVAC control','Temperature and humidity','Door and shutter','Motion and occupancy','Smoke','Intrusion','Cameras and analytics','Signage control','UPS, battery and generator','3-in-1 vibration','Third-party devices']
def retail(case):
    st=case['stats']
    big=(f'<a class="bigc" href="case-studies/{case["slug"]}.html"><b>{st[0][0]}</b><span>{st[0][1]}</span><div class="bigc-r"><div><b>{st[1][0]}</b><span>{st[1][1]}</span></div><div><b>{st[2][0]}</b><span>{st[2][1]}</span></div></div>'
         f'<em>Live deployment · {esc(case["who"])} · Read the case study →</em></a>')
    hero=split_hero('','Store energy that follows opening hours, not habits.',
        'In most stores the air handlers start early, finish late and run the same on a quiet Tuesday as on a busy Saturday. UNiLENZ schedules them to the store’s real hours and traffic.',big,
        [('4','stores in the live deployment'),('41','Voltas AHUs on a schedule'),('3','inputs: hours, occupancy, weather'),('1','screen for every store')])
    rows=[('Store hours',(10,22),(10,22),'s')]+[(f'AHU {n}',a,b,'') for n,a,b in [(1,(6.5,23.5),(9.5,22)),(2,(7,24),(9.5,21.5)),(3,(6,23),(10,22)),(4,(7.5,23.5),(9.75,22))]]
    pc=lambda a:f'{a[0]/24*100:.2f}%,{(a[1]-a[0])/24*100:.2f}%'
    g=''.join(f'<div class="gt-r {k}"><b>{n}</b><div class="gt-t"><i data-a="{pc(a)}" data-b="{pc(b)}" style="left:{a[0]/24*100:.2f}%;width:{(a[1]-a[0])/24*100:.2f}%"></i></div></div>' for n,a,b,k in rows)
    ax='<div class="gt-r gt-ax"><b></b><div class="gt-t">'+''.join(f'<span style="left:{h/24*100}%">{h:02d}:00</span>' for h in range(0,25,6))+'</div></div>'
    gant=sec(head('','Hours the AC runs with nobody to cool.','One store, one day. Compare when the store is open with when the air handlers run.'),
        '<div class="sl-box reveal" data-ab><div class="sl-tog"><button class="on" data-m="a">Fixed timers</button><button data-m="b">Scheduled by UNiLENZ</button></div>'
        f'<div class="gt">{g}{ax}</div><div class="sl-read"><div><span>AHU hours outside store hours</span><b data-a="19 h" data-b="1.25 h">19 h</b></div><div><span>Comfort when customers arrive</span><b data-a="Cool" data-b="Cool">Cool</b></div><div><span>Set by</span><b data-a="A timer, once" data-b="Hours, occupancy and weather">A timer, once</b></div></div>'
        '<em class="sg-note">Illustrative day. The live deployment above scheduled 41 Voltas AHUs across four stores.</em></div>')
    p=sec(head('','How it decides.'),pipe([('What it reads',['HVAC and lighting','Energy meters','Occupancy','Store operations','Sales','Weather','Facility tickets']),
        ('What it works out',['Consumption by store, zone and equipment','Links to occupancy, sales, weather and hours','Inefficient patterns and setpoint drift','Demand forecast and the best schedule']),
        ('What it does',['Adjusts HVAC and lighting schedules and setpoints','Turns off non-critical equipment when the store is quiet','Raises a work order for abnormal consumption','Gives store managers clear recommendations'])]))
    mon=sec(head('','What else we watch in a store.'),'<div class="sx-conn reveal" style="margin-top:0;border:0;padding:0"><div>'+''.join(f'<span>{x}</span>' for x in STORE_WATCH)+'</div></div>')
    return hero+gant+p+mon+cta('Find the AC hours your stores are paying for.','Start with a handful of stores. We schedule them and report the difference.')+\
        nxt([('Insight','Cutting after-hours energy in retail stores','insights/cut-after-hours-energy-retail-stores.html'),('Applications','Energy &amp; sustainability','energy-sustainability.html'),('Industry','Banking &amp; ATMs','banking.html')])

# ================================================================ TELECOM
def _fuel():
    W,H=640,300;pts=[];lvl=820.0;ev=None
    for i in range(97):
        h=i/2
        run=(18<=h<22) or (40<=h<44)
        if run: lvl-=9
        if abs(h-26.5)<.01: ev=(h,lvl);lvl-=140
        if abs(h-31)<.01: lvl=900
        pts.append((h,lvl))
    X=lambda h:20+h/48*600;Y=lambda v:H-34-(v-300)/700*(H-70)
    d='M'+' L'.join(f'{X(h):.1f},{Y(v):.1f}' for h,v in pts)
    ax=''.join(f'<text x="{X(h):.0f}" y="{H-8}">{"Day 2 · " if h>=24 else "Day 1 · "}{int(h%24):02d}:00</text>' for h in (2,12,24,36,46))
    ex,ey=X(ev[0]),Y(ev[1])
    return (f'<svg viewBox="0 0 {W} {H}" class="fuel" role="img" aria-label="Diesel level over two days with a sudden drop flagged"><g class="ax">{ax}</g>'
            f'<rect x="{X(18):.0f}" y="20" width="{X(22)-X(18):.0f}" height="{H-50}" class="run"/><rect x="{X(40):.0f}" y="20" width="{X(44)-X(40):.0f}" height="{H-50}" class="run"/>'
            f'<path d="{d}" class="ln"/><circle cx="{ex:.0f}" cy="{ey+30:.0f}" r="7" class="al"/>'
            f'<text x="{ex+14:.0f}" y="{ey+60:.0f}" class="alt">02:30 · 140 L gone, DG off</text><text x="{ex+14:.0f}" y="{ey+80:.0f}" class="alt2">Flagged as possible theft</text>'
            f'<text x="{X(18)+4:.0f}" y="34" class="rt">DG running</text></svg>')
TWP=[('HVAC control','Temperature and cooling, remotely','Power &amp; cooling',190,120),('Energy monitoring','Real-time site consumption','Power &amp; cooling',300,210),
     ('Power and battery','Inputs, battery health, backup status, alarms','Power &amp; cooling',210,370),('Generator monitoring','Performance, runtime, alarms','Fuel &amp; DG',520,130),
     ('Fuel tank monitoring','Level, leakage and refills','Fuel &amp; DG',720,130),('Access control','Secure entry with activity logs','Security',400,466),
     ('Cameras and intrusion alerts','Video analytics and intrusion detection','Security',760,440)]
def telecom(case):
    hero=split_hero('','Unmanned towers that tell you what is wrong before anyone drives out.',
        'A tower site is a shelter, a battery bank, a generator and a fuel tank, miles from the nearest engineer. UNiLENZ watches all of it, so a visit happens only when it is needed.',
        '<div class="fu-w">'+_fuel()+'</div>',[('7','systems watched per site'),('Fuel','level, leaks and refills'),('Remote','HVAC and site control'),('24x7','command centre')])
    rooms=[(0,0,800,480,'Site perimeter'),(60,60,300,200,'Equipment shelter'),(420,60,200,140,'DG enclosure'),(660,60,120,140,'Fuel tank'),(420,250,200,180,'Tower base'),(60,290,300,150,'Battery bank')]
    site=sec(head('','One tower site, end to end.','Hover a point to see what it covers.'),plans([('tw','Tower site',rooms,fx((470,290,100,100)),TWP)]))
    fuel=sec(head('','Diesel does not disappear on its own.','The fuel sensor knows when the generator is running. A drop while it is off is not consumption.'),
        '<div class="sx-two reveal"><div><h4>Consumption</h4><p>Fuel falls steadily while the generator runs, at a rate the platform learns for each site.</p></div><div><h4>Pilferage</h4><p>A sharp drop with the generator off raises an alert with the time and the amount, while there is still time to act.</p></div></div>')
    ch=sec(head('','What changes.'),tiles([('Centralised visibility','One platform for every site, device and system.'),('Real-time alerts','Faster response and resolution.'),
        ('Operational efficiency','Higher uptime, fewer manual checks.'),('Energy and cost savings','Lower energy use and operating cost.'),('Secure and compliant','Audit trails and compliance support.')],cols=5,num=False))
    return hero+site+fuel+ch+proof(case)+cta('Start with your worst hundred sites.','We connect what is there and show you the first fuel and power alerts.')+\
        nxt([('Insight','Diesel theft at telecom tower sites','insights/diesel-theft-telecom-tower-sites.html'),('Use case','Generators across highway tolls','highway-generators.html'),('Use case','Battery &amp; UPS monitoring','battery-ups.html')])

# ================================================================ ENTERPRISE BUILDINGS
FLOORS=[('roof','Roof','Chillers and cooling plant',['HVAC plant','Energy meters']),
        ('f3','Floors 1–3','Offices',['HVAC zones','Lighting','Temperature and humidity','Energy meters','CCTV']),
        ('gf','Ground','Lobby and entrances',['Access control','Fire alarms','CCTV','Lighting']),
        ('b1','Basement','Pumps, electrical and DG',['Water ingress','Energy meters','Fire and safety','Ambient temperature'])]
def buildings(case):
    fl=''.join(f'<g class="flr" data-f="{k}"><rect x="60" y="{30+n*90}" width="440" height="80" rx="2"/><text x="80" y="{78+n*90}">{t}</text></g>' for n,(k,t,d,xs) in enumerate(FLOORS))
    svg=f'<svg viewBox="0 0 560 400" class="bld" aria-hidden="true">{fl}<path d="M20 {30+3*90} L540 {30+3*90}" class="gl"/></svg>'
    hero=plain_hero('A building that warns you before something fails.',
        'HVAC, lighting, meters, water, fire, access and CCTV usually report to different screens, if they report at all. UNiLENZ brings every floor of every building into one view, with an AI engine watching for faults.',
        [('24x7','real-time monitoring'),('1','data layer for every system'),('Early','fault detection'),('Multi-site','every building, one view')])
    t=tabs('fl',[(k,t,f'<div class="fl-p"><h3>{t}</h3><p>{d}</p><div class="chips2">'+''.join(f'<span>{x}</span>' for x in xs)+'</div></div>') for k,t,d,xs in FLOORS])
    floors=sec(head('','Floor by floor, what it watches.','Pick a floor.'),f'<div class="fl2"><div class="bld-w reveal">{svg}</div>{t}</div>')
    gets=sec(head('','What teams get.'),steps([('Lower power use','Across every building system.'),('Comfort and security','An ideal indoor environment, kept that way.'),
        ('Early fault detection','Problems found before they become downtime.'),('Reports and predictions','Insights from the AI/ML engine, on schedule.')]))
    return hero+floors+gets+proof(case)+cta('Bring every floor onto one screen.','We start with the systems you already have in one building.')+\
        nxt([('Insight','Basement water ingress in buildings','insights/basement-water-ingress-buildings.html'),('Applications','Buildings &amp; data centres','buildings-data-centres.html'),('Applications','Safety &amp; security','safety-security.html')])

# ================================================================ AIRPORT ENERGY BILLING
def airport():
    card=('<div class="acard"><div class="tn-h"><b>Tenant 14 · Café, Terminal 1</b><span>Prepaid</span></div><div class="tn-bal"><span>Balance</span><b>₹ 2,340</b></div>'
          '<div class="tn-bar"><i></i></div><div class="tn-r"><span>Today</span><b>86 kWh</b></div><div class="tn-r"><span>Grace period</span><b>48 h</b></div><div class="tn-r"><span>Holiday rule</span><b>On</b></div><em>Sample tenant</em></div>')
    hero=split_hero('','Every tenant metered, billed and settled, without the spreadsheets.',
        'Airports supply power to dozens of shops, lounges and counters. UNiLENZ meters each one, applies the tariff from the airport’s ERP, bills them prepaid or postpaid and tracks every payment. Supply is only ever cut after an authorised person at the airport approves it.',
        card,[('Prepaid','and postpaid billing'),('ERP','tariffs and contract terms'),('Per tenant','metering and invoicing'),('Approval','before any disconnection')])
    pend='<!-- PENDING: whether this is live, at which airport, and any results [confirm with Dan] -->'
    # (step, copy, balance %, status text)
    S=[('Measure','Each tenant’s own meter records what they use.',100,'Supply on'),
       ('Apply the tariff','The tenant’s rate and contract terms come from the airport’s ERP.',100,'Supply on'),
       ('Invoice','Charges are calculated and the invoice is generated.',70,'Supply on'),
       ('Check payment','Prepaid balances and unpaid invoices are tracked.',22,'Supply on'),
       ('Warn','The tenant gets an email or SMS. Grace periods and holiday rules apply.',6,'Supply on · grace period'),
       ('Approve','An authorised person at the airport reviews and approves any disconnection.',6,'Supply on · awaiting approval'),
       ('Continue or cut off','If the tenant pays, supply continues. If not, power is cut remotely, with safety checks, and restored once dues are paid.',0,'Off until dues are paid')]
    stp=('<div class="stp ap reveal" data-stp><div class="stp-n">'+''.join(f'<button{" class=on" if n==0 else ""} data-s="{n}"><i>{n+1:02d}</i>{a}</button>' for n,(a,b,v,t) in enumerate(S))+'</div><div class="stp-ps">'+
         ''.join(f'<div class="stp-p{" on" if n==0 else ""}" data-s="{n}"><h3>{a}</h3><p>{b}</p><div class="apb"><span>Account balance</span><div><i style="width:{v}%" class="{"z" if v==0 else "l" if v<25 else ""}"></i></div><b>{t}</b></div></div>' for n,(a,b,v,t) in enumerate(S))+
         '</div><div class="stp-bar"><i></i></div></div>')
    life=sec(head('','From the meter to the money.','Seven steps, from a tenant’s reading to a paid invoice. Nothing is disconnected without a person’s approval.')+pend,stp)
    # sample dashboard (figures from the illustrative dashboard in the 6E deck)
    T=[('Retail',74),('Food and beverage',100),('Duty free',62),('Airlines',41),('Lounges',33),('Offices',22)]
    bars=''.join(f'<div class="apd-b"><span>{a}</span><div><i style="--w:{w}%"></i></div></div>' for a,w in T)
    P=[('Paid',72,'p'),('Pending',34,'n'),('Overdue',14,'o'),('Up for disconnection review',8,'x')]
    tot=sum(v for _,v,_ in P);acc=0;arcs=''
    for lab,v,k in P:
        arcs+=f'<circle class="apd-{k}" r="15.9" cx="20" cy="20" pathLength="100" stroke-dasharray="{v/tot*100:.2f} {100-v/tot*100:.2f}" stroke-dashoffset="{-acc/tot*100:.2f}"/>';acc+=v
    leg=''.join(f'<li><i class="apd-{k}"></i>{a}<b>{v}</b></li>' for a,v,k in P)
    K=[('Tenants','128'),('Consumption this month','245,320 kWh'),('Invoices generated','128'),('Collected','₹ 1.24 Cr')]
    kp=''.join(f'<div><span>{a}</span><b>{b}</b></div>' for a,b in K)
    dash=('<div class="apd reveal"><div class="apd-h"><b>Tenant billing</b><span>Illustrative</span></div>'
          f'<div class="apd-k">{kp}</div><div class="apd-g"><div><h4>Consumption by tenant type</h4>{bars}</div>'
          f'<div><h4>Payment status</h4><div class="apd-d"><svg viewBox="0 0 40 40" aria-hidden="true"><circle class="apd-tr" r="15.9" cx="20" cy="20"/>{arcs}</svg><div><b>{tot}</b><span>tenants</span></div></div><ul class="apd-l">{leg}</ul></div></div></div>')
    db=sec(head('','One screen for operations and finance.','Who uses what, what has been billed and who has paid, across every tenant type.'),dash)
    pp=sec(head('','Prepaid or postpaid. Both on the same platform.'),
        '<div class="sx-two reveal"><div><h4>Prepaid</h4><p>Tenants top up. The balance runs down with use. A low balance sends a warning, with grace periods and holiday rules. Any cut-off waits for an authorised person to approve it.</p></div>'
        '<div><h4>Postpaid</h4><p>Consumption is billed at the end of the cycle from the tenant’s own meter, at the tariff in the airport’s ERP, and reconciled against what the airport bought.</p></div></div>')
    rec=sec(head('','Every unit the airport buys, accounted for.'),steps([('Real-time monitoring','Live consumption per tenant.'),('Tenant-wise allocation','Energy distributed and charged correctly.'),
        ('Reconciliation','Supply matched against billing.'),('Existing submeters','Integrated alongside ours, on one platform.')]))
    return hero+life+db+pp+rec+cta('Stop chasing tenants for power bills.','Tell us how many tenants and meters you have. We will map the workflow.')+\
        nxt([('Platform','Business systems','business-systems.html'),('Applications','Energy &amp; sustainability','energy-sustainability.html'),('Platform','ScaleData, the data platform','scaledata.html')])

# ================================================================ HIGHWAY GENERATORS
PLZ=[('Toll plaza 1','ok',72,214,'14 days',''),('Toll plaza 2','ok',55,188,'9 days',''),('Toll plaza 3','alert',31,240,'Now','140 L dropped with the DG off. Possible theft.'),
     ('Toll plaza 4','ok',88,96,'21 days',''),('Toll plaza 5','warn',64,498,'12 days','Service due: 500 run hours reached.'),('Toll plaza 6','off',47,0,'—','Not running when the grid failed. Engineer sent.'),
     ('Toll plaza 7','ok',79,152,'17 days',''),('Toll plaza 8','ok',60,201,'11 days','')]
def highway():
    xs=[60+n*97 for n in range(8)];ys=[150+40*math.sin(n*1.1) for n in range(8)]
    road='M20,'+f'{ys[0]:.0f} '+' '.join(f'L{x},{y:.0f}' for x,y in zip(xs,ys))+f' L790,{ys[-1]:.0f}'
    nodes=''.join(f'<g class="pz {k}" data-z="{n}" transform="translate({x} {y:.0f})" tabindex="0"><circle r="11"/><text y="-20">{n+1}</text></g>' for n,(x,y,(a,k,*_)) in enumerate(zip(xs,ys,PLZ)))
    svg=f'<svg viewBox="0 0 800 300" class="rt-svg" role="img" aria-label="Toll plazas along a highway with generator status"><path d="{road}" class="rd"/><path d="{road}" class="rd2"/>{nodes}</svg>'
    det=''.join(f'<div class="pz-d{" on" if n==2 else ""}" data-z="{n}"><h4>{a}</h4><div class="pz-g"><div><span>Fuel</span><b>{f}%</b></div><div><span>Run hours since service</span><b>{rh}</b></div><div><span>Next fuel fill</span><b>{nf}</b></div></div>{f"<p class={k}>{note}</p>" if note else "<p>All normal.</p>"}</div>' for n,(a,k,f,rh,nf,note) in enumerate(PLZ))
    hero=split_hero('','Every generator on the highway, fuelled and serviced on time.',
        'Toll plazas sit kilometres apart, each with its own diesel generator. UNiLENZ watches every one from a single platform, predicts when it needs fuel or service, and flags fuel that goes missing.',
        ('<div class="acard"><div class="tn-h"><b>Toll plaza 5 · DG</b><span class="wn">Service due</span></div><div class="tn-bal"><span>Next fuel fill</span><b>in 12 days</b></div>'
         '<div class="tn-bar"><i style="width:64%;animation:none"></i></div><div class="tn-r"><span>Fuel</span><b>64%</b></div><div class="tn-r"><span>Run hours since service</span><b>498 of 500</b></div><div class="tn-r"><span>Grid available today</span><b>91%</b></div><em>Sample generator</em></div>'),[('1','platform for scattered DGs'),('24x7','status of every generator'),('Predictive','fuel fills and maintenance'),('Remote','control and configuration')])
    route=sec(head('','Click a plaza.','Status, fuel, run hours and the next fill, for each generator on the route.'),
        f'<div class="rt reveal" data-route>{svg}<div class="pz-ds">{det}</div><em class="sg-note">Illustrative route and readings.</em></div>')
    three=sec(head('','Three things it predicts.'),'<div class="dep reveal"><div><b>Fuel fill dates</b><span>For every DG, from its consumption pattern.</span></div><div><b>Maintenance</b><span>Alerts based on run hours, before the service is overdue.</span></div><div><b>Pilferage</b><span>Potential fuel theft identified, alerted and escalated at the site.</span></div></div>')
    more=sec(head('','And the rest.'),steps([('Usage and grid insights','Usage patterns and grid availability statistics.'),('Non-operational DGs found','Automatically, with no manual checks.'),
        ('Prepaid and postpaid billing','Accurate settlements for tenants on the same supply.'),('Remote cut-off and reinstatement','Based on account balance.')]))
    return hero+route+three+more+cta('Put every generator on one map.','Send us the list of sites. We will show you what the platform sees on day one.')+\
        nxt([('Industry','Telecom tower sites','telecom.html'),('Use case','Solar, BESS &amp; DG optimisation','solar-bess-dg.html'),('Insight','Diesel theft at telecom tower sites','insights/diesel-theft-telecom-tower-sites.html')])

# ================================================================ BATTERY & UPS
def battery():
    r=random.Random(11);cells=''
    for n in range(24):
        if n==16:v,z,t,k=12.08,7.9,34.1,'bad'
        elif n==5:v,z,t,k=12.41,5.6,30.2,'mid'
        else:v,z,t,k=12.6+r.random()*.18,4.0+r.random()*.6,26+r.random()*2.4,''
        cells+=f'<button class="cl {k}" data-v="{v:.2f}" data-z="{z:.1f}" data-t="{t:.1f}" data-n="{n+1}"><i style="--h:{min(100,(v-11.8)/1.1*100):.0f}%"></i><span>{n+1}</span></button>'
    hero=split_hero('','Know which battery fails next, before it does.',
        'UPS batteries rarely fail all at once. One cell weakens and takes the string with it. UNiLENZ measures every battery and gives each one a health score, so you replace the weak one, not the whole bank on a calendar.',
        ('<div class="acard bh"><div class="tn-h"><b>UPS 2 · String A · Battery 17</b><span class="bd">Replace soon</span></div><div class="bh-g"><div><span>Health score</span><b>38</b><i>/100</i></div><div><span>String average</span><b>91</b><i>/100</i></div></div>'
         '<div class="tn-r"><span>Internal impedance</span><b>7.9 mΩ · string 4.3</b></div><div class="tn-r"><span>Temperature</span><b>34.1 °C · string 27.2</b></div><div class="tn-r"><span>Other 23 batteries</span><b>Healthy, keep in service</b></div><em>Sample reading</em></div>'),
        [('Every','battery measured'),('Wireless','non-intrusive sensors'),('Cloud, on-prem','or edge'),('Deferred','capex')])
    string=sec(head('','One UPS string, battery by battery.','Hover or tap a battery. Voltage, internal impedance and temperature are read at the negative lead of each one.'),
        f'<div class="bstr reveal" data-cells><div class="cells">{cells}</div><div class="cr"><h4 data-o="n">Battery 17</h4><div><span>Voltage</span><b data-o="v">12.08 V</b></div><div><span>Internal impedance</span><b data-o="z">7.9 mΩ</b></div><div><span>Temperature</span><b data-o="t">34.1 °C</b></div><p data-o="s" class="bad">Replace soon. Impedance is nearly double the string average.</p></div></div>'
        '<em class="sg-note">Sample string and readings.</em>')
    sc=sec(head('','What goes into the health score.'),'<div class="hs reveal">'+''.join(f'<span style="--w:{w}">{a}</span>' for a,w in [('Cycle count',14),('Depth of discharge',14),('Charge / discharge current',16),('State of charge',12),('Internal impedance',18),('Voltage',14),('Temperature',12)])+'</div>')
    cap=sec(head('','Replace batteries when they need it, not when the calendar says.'),
        '<div class="sx-two reveal"><div><h4>By the calendar</h4><p>Whole banks are swapped every few years, healthy batteries included, while a weak one can still fail early and take the UPS down.</p></div>'
        '<div><h4>By the data</h4><p>Each battery is replaced when its score says so. Capex is deferred, uptime is backed by real-time data, and battery life goes up.</p></div></div>')
    dep=sec(head('','Deploy it your way.'),'<div class="dep reveal"><div><b>Cloud</b><span>Managed, across every site.</span></div><div><b>On-premises</b><span>Inside your network.</span></div><div><b>Edge</b><span>On the SCALE X gateway at the site.</span></div></div>')
    return hero+string+sc+cap+dep+cta('Find the weak battery in your next UPS.','Start with one UPS room. We fit the sensors and show you the first scores.')+\
        nxt([('Insight','UPS battery health monitoring','insights/ups-battery-health-monitoring.html'),('Industry','Data centres','data-centres.html'),('Industry','Banking &amp; ATMs','banking.html')])

# ================================================================ COMMAND CENTRE
def command():
    Q=[('Branch 214','UPS on battery','ack 0:38','warn'),('Tower site 5,018','Fuel drop, DG off','ack 0:21','alert'),('DC Hall B','Return air 29°C','ack 0:44','warn'),
       ('Store 31','AHU running after close','auto-fixed','ok'),('Toll plaza 6','DG did not start','engineer sent','alert')]
    q=('<div class="aq"><div class="aq-h"><b>Live queue</b><span>Sample</span></div>'+''.join(f'<div class="aq-r {k}" style="--k:{n}"><i></i><b>{a}</b><span>{b}</span><em>{c}</em></div>' for n,(a,b,c,k) in enumerate(Q))+'</div>')
    hero=split_hero('','People on watch, around the clock, for every site.',
        'The 6th Energy command centre watches your sites 24x7. Engineers work from runbooks and remote diagnostics, so most problems are fixed before anyone has to drive out.',
        q,[('24x7','continuous monitoring'),('&lt;1 min','average alert acknowledgement'),('30–50%','faster resolution'),('99%+','infrastructure uptime')])
    L=[('00:00','Detected','A sensor, meter or camera trips a rule. Duplicate and nuisance alarms are filtered out.',''),
       ('00:40','Acknowledged','An engineer picks it up. On average in under a minute.','warn'),
       ('02:00','Triaged','The runbook for that alert opens with live readings, recent history and camera images.',''),
       ('06:00','Fixed remotely, or dispatched','Many faults are cleared remotely: a restart, a setpoint, a schedule. If not, a technician goes with the diagnosis already done.','alert'),
       ('—','Closed and reported','SLA time recorded. The incident is in the next report, with the root cause.','')]
    life=sec('<div>'+head('','The life of one alert.','What happens between a reading going wrong and the problem being closed.')+'</div>',
        '<div>'+tl(L,'Illustrative timings for one alert. The under-one-minute acknowledgement is our average.')+'</div>','sg-2c')
    P=[('Always on','Round-the-clock monitoring by experienced engineers.'),('Proactive and predictive','Issues detected early, failures prevented.'),
       ('Rapid response','Standard processes and escalation for fast resolution.'),('Operational excellence','Real-time dashboards, SLA tracking, continuous improvement.'),('Customer first','Reliable service and an exceptional experience.')]
    how=sec(head('','How the team works.'),tiles(P,cols=5,num=False))
    V=[('Higher uptime','Failures caught before they hit operations.'),('Fewer site visits','Remote diagnostics and automation.'),('10–20% lower operating cost','Energy optimisation and proactive maintenance.'),
       ('Risk and compliance','Continuous monitoring with audit trails.'),('Sustainability','Energy insights and ESG reporting.'),('Scales with you','A managed model that grows with your sites.')]
    val=sec(head('','What it is worth.'),tiles(V,cols=3))
    return hero+life+how+val+cta('Hand the night shift to us.','Tell us how many sites you run. We will show you how the command centre would cover them.')+\
        nxt([('Platform','How UNiLENZ works','platform.html'),('Industry','Banking &amp; ATMs','banking.html'),('Company','Customers','customers.html')])

# ================================================================ CUSTOMERS / ABOUT
def customers(cases_html):
    hero=plain_hero('What changes after UNiLENZ is switched on.','Less energy, fewer site visits, faster fixes. One deployment per industry, with what changed and how.')
    return hero+cases_html+cta('Want to see these numbers on your sites?','A 30-minute call with an engineer. We will tell you honestly what to expect.')+\
        nxt([('Platform','How UNiLENZ works','platform.html'),('Company','The 24x7 command centre','command-centre.html'),('Company','About 6th Energy','about.html')])
def about():
    hero=plain_hero('We build the systems that keep physical infrastructure running.','6th Energy makes UNiLENZ: our own sensors, edge gateway, data platform and applications, run by a 24x7 command centre. Engineered in India, working in 18 countries.',
        [('22+','years of domain expertise'),('400+','end customers'),('18','countries, 4 continents'),('24x7','command centre')])
    own=sec(head('','We own the whole stack.','Hardware, firmware, edge intelligence, software and analytics. When something goes wrong, there is one team to call.'),
        '<div class="own reveal">'+''.join(f'<div><i>{a}</i><b>{b}</b><span>{c}</span></div>' for a,b,c in [('Hardware','Sensors, cameras, meters, gateways','20+ sensor types, 8 camera types, 7 gateway variants.'),
        ('Edge','SCALE X','Local intelligence and 140+ protocols.'),('Data','ScaleData','Unified data platform for enterprise IT and physical infrastructure.'),('AI','Tryxi','AI engine, in development.'),('Operations','24x7 command centre','Governed actions and continuous optimisation.')])+'</div>')
    pr=sec(head('','How we work.'),tiles([('Vendor-neutral','Hardware-agnostic. We integrate with any OEM.'),('15+ years in mission-critical operations','Banks, towers, data centres and government.'),
        ('Engineered in India','Proven in mission-critical environments, ready for the world.')],cols=3,num=False))
    return hero+own+pr+cta('Talk to the team.','Whether you run ten sites or ten thousand.','Get in touch')+\
        nxt([('Company','Careers','careers.html'),('Company','Customers','customers.html'),('Platform','How UNiLENZ works','platform.html')])
