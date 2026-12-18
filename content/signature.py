# Bespoke page bodies: every stand-alone page gets its own signature module, built from its own deck slide.
# Nothing here reuses a homepage section or visual. Interactivity lives in sub.js.
import math,html
esc=lambda s:html.escape(s,quote=True)

def cta(h,p,btn='Book a free demo'):
    return (f'<section class="sg-cta"><div class="reveal"><h2>{h}</h2><p>{p}</p></div>'
            f'<div class="sg-cta-a reveal"><a class="btn" href="contact.html">{btn}</a><a class="sg-mail" href="mailto:sales@6thenergy.com">sales@6thenergy.com</a></div></section>')

def nxt(links):
    it=''.join(f'<a href="{h}"><i>{k}</i><b>{t}</b><span>→</span></a>' for k,t,h in links)
    return f'<section class="sg-next"><span class="eyebrow">Keep going</span><div class="sg-next-r">{it}</div></section>'

def split_hero(eyebrow,h1,lead,visual,facts):
    f=''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a,b in facts)
    return (f'<section class="sg-hero"><div class="sg-hc"><span class="eyebrow">{eyebrow}</span><h1>{h1}</h1><p>{lead}</p>'
            f'<a href="contact.html" class="btn">Book a free demo</a></div><div class="sg-hv">{visual}</div>'
            f'<div class="sg-facts">{f}</div></section>')

def head(eyebrow,h,p=''):
    return f'<div class="sg-head reveal"><span class="eyebrow">{eyebrow}</span><h2>{h}</h2>{f"<p>{p}</p>" if p else ""}</div>'

# ---------------------------------------------------------------- SCALE X
def scalex():
    hero=split_hero('Platform · SCALE X intelligent edge','The site keeps working when the network doesn’t.',
        'SCALE X is the gateway that sits on site. It reads every machine in the building, makes decisions right there, '
        'and sends clean data to ScaleData. If the connection drops, control carries on and nothing is lost.',
        '<img src="img/pages/scale-x.jpg" alt="SCALE X edge gateway, rear connection panel" loading="eager">',
        [('140+','protocols read'),('1U','edge gateway'),('5','ways to connect'),('0','dependence on the cloud for control')])
    # signature: link-down simulation
    sim=('<section class="sg-sec sx-sim">'+head('Try it','Cut the connection. Watch what happens.',
        'This is a simulation of one site running on SCALE X. Rules run on the gateway itself, so they keep firing while the link is down. Readings wait on the device and sync when it comes back.')+
        '<div class="sx-box reveal" data-sim><div class="sx-top"><div class="sx-link"><i></i><span>Cloud link</span><b data-st>Connected</b></div>'
        '<div class="sx-buf"><span>Readings held on SCALE X</span><b data-buf>0</b></div>'
        '<button class="sx-btn" type="button" data-cut>Cut the connection</button></div>'
        '<div class="sx-kpi"><div><span>Rules fired on site</span><b data-k="fired">0</b></div><div><span>Average time to act</span><b data-k="ms">0.00 s</b></div>'
        '<div><span>Readings sent to ScaleData</span><b data-k="sent">0</b></div><div><span>Control during outage</span><b>Uninterrupted</b></div></div>'
        '<ol class="sx-log" data-log></ol><em class="sx-note">Simulation. Rules shown are examples of what teams set up.</em></div></section>')
    # signature: wiring map
    L=['Mains supply','Backup genset','Diesel tank','Switchgear','Temperature','Humidity','Smoke','Intrusion']
    Rr=['UPS','PDU','Remote power panel','Rack power strip','Cameras','Chiller','Precision AC','Solar plant']
    B=['Lead-acid battery','Lithium-ion battery','Rectifier','AHU','Cabinet','Coolant distribution unit']
    col=lambda xs,s:''.join(f'<li data-w="{s}">{x}</li>' for x in xs)
    wire=('<section class="sg-sec">'+head('What plugs in','One gateway. Everything on the site.',
        'These are the machines SCALE X reads on a typical site, old and new, from any brand.')+
        '<div class="sx-wire reveal" data-wire><svg class="sx-svg" aria-hidden="true"></svg>'
        f'<div class="sx-g sx-l"><h4>Site &amp; environment</h4><ul>{col(L,"l")}</ul></div>'
        '<div class="sx-core"><div class="sx-dev"><b>SCALE X</b><span>Local rules · Protocol translation · Secure upload</span></div></div>'
        f'<div class="sx-g sx-r"><h4>Power &amp; electrical</h4><ul>{col(Rr,"r")}</ul></div>'
        f'<div class="sx-g sx-b"><h4>Energy storage &amp; cooling</h4><ul>{col(B,"b")}</ul></div></div></section>')
    proto=('<section class="sg-sec sx-proto">'+head('Languages it speaks','If a machine can talk, SCALE X can read it.')+
        '<div class="sx-pl reveal"><span>BACnet</span><span>Modbus</span><span>OPC UA</span><span>SNMP</span><span>MQTT</span><em>+ 135 more</em></div>'
        '<div class="sx-conn reveal"><h4>How it connects out</h4><div><span>Ethernet</span><span>Wi-Fi</span><span>4G / 5G</span><span>LoRa</span><span>Bluetooth</span></div></div></section>')
    where=('<section class="sg-sec">'+head('Where it sits','The middle of the stack.')+
        '<div class="sx-where reveal"><div><i>Below</i><b>Sensors, meters, cameras, controllers</b><span>Ours and any other brand’s.</span></div>'
        '<div class="on"><i>SCALE X</i><b>Reads, decides, acts on site</b><span>Works offline. Real-time actions.</span></div>'
        '<div><i>Above</i><b>ScaleData</b><span>Cleans, tags and stores every reading.</span><a href="scaledata.html">See ScaleData →</a></div></div>'
        '<div class="sx-two reveal"><div><h4>Old site?</h4><p>SCALE X connects the equipment you already have. No rip-and-replace.</p></div>'
        '<div><h4>New site?</h4><p>Design it in from day one, with our sensors or your preferred brands.</p></div></div></section>')
    return hero+sim+wire+proto+where+cta('Put SCALE X on one of your sites.','Start with one location. We connect what is already there and show you the first readings.')+\
        nxt([('Platform','ScaleData, the data platform','scaledata.html'),('Platform','How UNiLENZ works','platform.html'),('Use case','Battery &amp; UPS monitoring','battery-ups.html')])

# ---------------------------------------------------------------- Banking
# pins: (label, line, category, x, y)
BR=[('Energy monitoring','Track and cut energy use','Power','704','214'),('UPS, battery &amp; generator','Power availability and health','Power','744','262'),
    ('3-in-1 vibration sensor','Health of ACs, pumps and gensets','Power','650','420'),('HVAC control','Automate and optimise the AC','Comfort','170','70'),
    ('Temperature','Ambient temperature','Comfort','300','70'),('Humidity','Indoor air quality','Comfort','400','150'),
    ('Smoke sensor','Early smoke detection','Safety','590','70'),('Panic switch','Emergency alert at the counter','Safety','230','220'),
    ('Shutter sensor','Shutter open or closed','Security','360','462'),('Door sensor','Door open and close','Security','484','120'),
    ('Intrusion','Unauthorised entry','Security','510','272'),('Motion sensor','Movement after hours','Security','610','272'),
    ('Cameras','Video surveillance and analytics','Security','80','160'),('Surveillance monitoring','Live video watched centrally','Security','560','236'),
    ('Two-way audio','Talk to the branch remotely','Security','430','260'),('Attendance keypad','Staff access and attendance','Access','700','90'),
    ('Signage control','Digital signage and messaging','Control','300','400'),('Third-party devices','Existing systems connected','Control','620','140')]
ATM=[('Camera','Surveillance and recording','Security','120','90'),('Motion sensor','Movement and activity','Security','300','80'),
     ('Door sensor','Door open and close','Security','400','452'),('Removal sensor','Tampering or removal of the machine','Security','250','230'),
     ('3-in-1 vibration','Vibration, tilt and shock','Security','340','230'),('Siren / hooter','Deterrence and audio alerts','Security','520','100'),
     ('Two-way audio','Live talk-down and announcements','Security','180','300'),('Panic switch','Instant emergency alert','Safety','90','380'),
     ('Smoke sensor','Early detection and alerting','Safety','420','160'),('Water ingress','Leaks and flooding','Safety','650','420'),
     ('Temperature &amp; humidity','Levels and trends','Comfort','470','300'),('Energy monitoring','Consumption and anomalies','Power','660','160'),
     ('UPS monitoring','UPS health, battery and alarms','Power','720','260'),('Reboot switch','Restart the ATM remotely','Control','620','300'),
     ('Signage control','Remote control of LED signage','Control','300','452'),('Attendance keypad','Access logs for service staff','Access','600','80')]
def _plan(kind):
    if kind=='branch':
        rooms=[('0','0','480','300','Banking hall'),('480','0','320','180','Back office'),('480','180','160','120','Strongroom'),
               ('640','180','160','120','Electrical &amp; UPS'),('0','300','240','180','ATM lobby'),('240','300','240','180','Entrance'),('480','300','320','180','Plant: AC &amp; genset')]
        extra='<rect x="160" y="200" width="200" height="14" class="fx"/><rect x="720" y="320" width="56" height="40" class="fx"/><rect x="600" y="380" width="80" height="60" class="fx"/>'
    else:
        rooms=[('0','0','560','420','ATM vestibule'),('560','0','240','420','Back room (machine access)'),('0','420','800','60','Street frontage')]
        extra='<rect x="200" y="200" width="70" height="50" class="fx"/><rect x="290" y="200" width="70" height="50" class="fx"/><rect x="560" y="200" width="20" height="100" class="fx"/><rect x="700" y="230" width="60" height="60" class="fx"/>'
    r=''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}"/><text x="{int(x)+14}" y="{int(y)+24}">{t}</text>' for x,y,w,h,t in rooms)
    pins=BR if kind=='branch' else ATM
    p=''.join(f'<g class="bk-pin" data-i="{n}" transform="translate({x} {y})" tabindex="0"><circle r="13"/><text y="4">{n+1}</text></g>' for n,(a,b,c,x,y) in enumerate(pins))
    return f'<svg viewBox="-4 -4 808 488" class="bk-svg" data-plan="{kind}" role="img" aria-label="{kind} floor plan with monitored points"><g class="rm">{r}</g><g class="fxg">{extra}</g>{p}</svg>'
def _plist(kind):
    pins=BR if kind=='branch' else ATM;cats={}
    for n,(a,b,c,x,y) in enumerate(pins):cats.setdefault(c,[]).append((n,a,b))
    out=''
    for c,items in cats.items():
        out+=f'<div class="bk-cat"><h4>{c}</h4><ul>'+''.join(f'<li data-i="{n}"><i>{n+1}</i><b>{a}</b><span>{b}</span></li>' for n,a,b in items)+'</ul></div>'
    return f'<div class="bk-list" data-plan="{kind}">{out}</div>'
def _wall():
    import random;r=random.Random(7);t=''
    for n in range(96):
        k='a' if n==37 else 'w' if n in (12,70) else 'm' if n%9==4 else ''
        t+=f'<i class="{k}" style="--d:{r.randint(0,2400)}"></i>'
    return ('<div class="bk-wallw"><div class="bk-wall">'+t+'</div><div class="bk-wl"><span><i></i>Normal</span><span><i class="w"></i>Warning</span><span><i class="a"></i>Alarm</span><span><i class="m"></i>ATM</span></div>'
            '<div class="bk-pop"><b>Branch 38 · ATM lobby</b><span>Vibration on cash machine · 23:08</span></div></div>')
def banking(case):
    hero=split_hero('Industry · Banking &amp; ATMs','Every branch and ATM, watched from one place.',
        'A branch has the AC, the UPS, the strongroom, the shutter and the ATM lobby, each with its own alarm panel. '
        'UNiLENZ reads them all, so one team can see every location and act without driving out.',
        _wall(),
        [('18','points watched in a branch'),('16','points watched at an ATM'),('1','screen for every location'),('24x7','command centre')])
    plan=('<section class="sg-sec bk">'+head('Walk the site','What we watch, room by room.',
        'Switch between a branch and an ATM. Hover a point on the plan, or a line in the list, to see what it does.')+
        '<div class="bk-tog reveal" role="tablist"><button class="on" data-k="branch" role="tab" aria-selected="true">Branch · 18 points</button><button data-k="atm" role="tab" aria-selected="false">ATM · 16 points</button></div>'
        f'<div class="bk-wrap reveal" data-bk><div class="bk-plan">{_plan("branch")}{_plan("atm")}</div>{_plist("branch")}{_plist("atm")}</div></section>')
    N=[('19:42','Branch armed','Shutter down. Motion and intrusion sensors switch to armed mode.',''),
       ('20:05','AC and signage off','The schedule turns off HVAC and dims the signage. Nobody has to remember.',''),
       ('23:08','Someone tampers with the ATM','Vibration and removal sensors trip. The camera clip reaches the command centre, the siren sounds and an operator talks down through two-way audio.','alert'),
       ('02:31','Power cut','The UPS takes over. Battery health and expected runtime go to the team before anything goes dark.','warn'),
       ('05:50','Water in the ATM room','Water ingress detected. A ticket goes to the facility vendor with the location and the time.','warn'),
       ('09:30','Branch opens','First staff log in on the attendance keypad. The night report is already waiting.','')]
    night=('<section class="sg-sec sg-2c"><div>'+head('One night, one branch','What the command centre sees while the branch is closed.','Six things that happen at a closed branch, and who hears about them.')+'</div><div>'
        '<ol class="tl reveal">'+''.join(f'<li class="{k}"><time>{t}</time><div><b>{a}</b><p>{p}</p></div></li>' for t,a,p,k in N)+'</ol>'
        '<em class="sg-note">An illustrative night. Every sensor in it is part of the standard branch and ATM kit.</em></div></section>')
    st=''.join(f'<div><b>{v}</b><span>{l}</span></div>' for v,l in case['stats'][:3])
    proof=(f'<section class="sg-sec"><a class="sg-proof reveal" href="case-studies/{case["slug"]}.html"><div><em>Illustrative deployment</em>'
           f'<h3>{esc(case["title"])}</h3><span>{esc(case["who"])}</span></div><div class="sg-proof-s">{st}</div><i>Read it →</i></a></section>')
    return hero+plan+night+proof+cta('See it on one of your branches.','We start with a pilot branch and an ATM, then roll out on your schedule.')+\
        nxt([('Insight','The bank branch monitoring checklist','insights/bank-branch-monitoring-checklist.html'),('Applications','Safety &amp; security','safety-security.html'),('Use case','Battery &amp; UPS monitoring','battery-ups.html')])

# ---------------------------------------------------------------- Solar, BESS & DG
def _curves():
    T=[i/2 for i in range(49)]
    load=[(42 if (t<8 or t>21) else 95 if 9<=t<=19 else 42+53*((t-8) if t<9 else (21-t)/2)) for t in T]
    sol=[max(0,142*math.sin(math.pi*(t-6.5)/12)) if 6.5<t<18.5 else 0 for t in T]
    out=lambda t:18<=t<23
    def mix(opt):
        S,Bd,G,D,Bc,Sp=[],[],[],[],[],[]
        soc=0
        for t,l,s in zip(T,load,sol):
            su=min(s,l);sur=s-su;need=l-su;bd=bc=sp=0
            if opt:
                if sur>0:bc=sur;soc+=sur*.5
                if out(t) and soc>0:bd=min(need,soc/.5,need);soc-=bd*.5;need-=bd
            else: sp=sur
            g=0 if out(t) else need;d=need if out(t) else 0
            S.append(su);Bd.append(bd);G.append(g);D.append(d);Bc.append(bc);Sp.append(sp)
        return S,Bd,G,D,Bc,Sp
    return T,load,sol,mix(False),mix(True)
def solar_chart():
    T,load,sol,a,b=_curves()
    W,H,top=800,300,165;X=lambda t:40+t/24*740;Y=lambda v:H-40-v/top*(H-80);Z=Y(0)
    def area(lo,hi):
        pts=[f'{X(t):.1f},{Y(v):.1f}' for t,v in zip(T,hi)]+[f'{X(t):.1f},{Y(v):.1f}' for t,v in reversed(list(zip(T,lo)))]
        return 'M'+' L'.join(pts)+'Z'
    def stack(m):
        S,Bd,G,D,Bc,Sp=m;acc=[0]*len(T);d={}
        for k,arr in (('s',S),('b',Bd),('g',G),('d',D)):
            nx=[x+y for x,y in zip(acc,arr)];d[k]=area(acc,nx);acc=nx
        d['sp']=area(acc,[x+y for x,y in zip(acc,Sp)])
        d['bc']=area([0]*len(T),[-x*.6 for x in Bc])
        return d
    da,db=stack(a),stack(b)
    hrs=lambda m:sum(1 for v in m[3] if v>0.5)/2
    ln='M'+' L'.join(f'{X(t):.1f},{Y(v):.1f}' for t,v in zip(T,load))
    ax=''.join(f'<text x="{X(h):.0f}" y="{H-14}">{h:02d}:00</text><line x1="{X(h):.0f}" x2="{X(h):.0f}" y1="30" y2="{Z:.0f}"/>' for h in range(0,25,6))
    paths=''.join(f'<path class="c-{k}" d="{da[k]}" data-a="{da[k]}" data-b="{db[k]}"/>' for k in ('s','b','g','d','sp','bc'))
    out_band=f'<rect class="c-out" x="{X(18):.1f}" y="30" width="{X(23)-X(18):.1f}" height="{Z-30:.1f}"/><text class="c-outt" x="{X(18)+8:.0f}" y="46">Grid outage</text>'
    svg=(f'<svg viewBox="0 0 {W} {H}" class="sl-svg" role="img" aria-label="A day of energy at one site, by source"><g class="ax">{ax}<line x1="40" x2="780" y1="{Z:.0f}" y2="{Z:.0f}"/></g>{out_band}{paths}<path class="c-load" d="{ln}"/></svg>')
    return svg,hrs(a),hrs(b)
def gen_chart():
    T=[i/2 for i in range(13,38)];W,H=800,240
    X=lambda t:40+(t-6.5)/12*740;Y=lambda v:H-30-v*1.6
    th=[max(0,118*math.sin(math.pi*(t-6.5)/12)) for t in T]
    ac=[v*(.86 if 10<=t<=15 else .93) for t,v in zip(T,th)]
    p=lambda a:'M'+' L'.join(f'{X(t):.1f},{Y(v):.1f}' for t,v in zip(T,a))
    gap=p(th)+' L'+' L'.join(f'{X(t):.1f},{Y(v):.1f}' for t,v in reversed(list(zip(T,ac))))+'Z'
    return (f'<svg viewBox="0 0 {W} {H}" class="gn-svg" role="img" aria-label="Expected versus actual solar generation"><path class="gn-gap" d="{gap}"/>'
            f'<path class="gn-th" d="{p(th)}"/><path class="gn-ac" d="{p(ac)}"/><text x="{X(12.5):.0f}" y="{Y(118)-12:.0f}" class="gn-l">What the panels should make</text>'
            f'<text x="{X(12.5):.0f}" y="{Y(85):.0f}" class="gn-l2">What they actually made</text></svg>')
def solar():
    hero=split_hero('Use case · Solar, BESS &amp; DG','Solar first. Battery next. Diesel last.',
        'Most sites have solar panels, a battery bank and a generator, each with its own controller and nobody deciding between them. '
        'UNiLENZ watches all three against load, tariff and fuel cost, and runs them in the cheapest order that keeps the site up.',
        '<div class="sl-order"><div><i>1</i><b>Solar</b><span>Free once installed</span></div><div><i>2</i><b>Battery</b><span>Charged from the surplus</span></div><div><i>3</i><b>Grid</b><span>At the right tariff</span></div><div><i>4</i><b>Diesel</b><span>Only when it must</span></div></div>',
        [('15–30%','lower energy cost*'),('20–40%','lower DG runtime*'),('&gt;99.5%','power availability*'),('20–40%','lower emissions*')])
    svg,ha,hb=solar_chart()
    day=('<section class="sg-sec sl">'+head('One day at one site','Same site, same day. Two ways to run it.',
        'Midday solar is more than the site can use. In the evening the grid goes down for five hours. Watch where the energy comes from.')+
        '<div class="sl-box reveal" data-sl><div class="sl-tog"><button class="on" data-m="a">Each system on its own</button><button data-m="b">Run by UNiLENZ</button></div>'
        f'<div class="sl-chart">{svg}</div><div class="sl-leg"><span class="k-s">Solar</span><span class="k-b">Battery</span><span class="k-g">Grid</span><span class="k-d">Diesel</span><span class="k-sp">Solar wasted</span><span class="k-bc">Charging the battery</span></div>'
        f'<div class="sl-read"><div><span>Generator runtime</span><b data-a="{ha:g} h" data-b="{hb:g} h">{ha:g} h</b></div>'
        '<div><span>Spare solar</span><b data-a="Wasted" data-b="Stored in the battery">Wasted</b></div>'
        '<div><span>Who decided</span><b data-a="Each controller, alone" data-b="One set of rules, all sources">Each controller, alone</b></div></div>'
        '<em class="sg-note">Illustrative site and day. Real schedules depend on your load, tariffs and equipment.</em></div></section>')
    gen=('<section class="sg-sec">'+head('Is the solar doing its job?','We compare what the panels should make with what they make.',
        'Expected output comes from the weather and the panel layout. The gap points to dust, shading or a panel angle that needs fixing.')+
        f'<div class="gn reveal">{gen_chart()}<ul><li><b>Dust</b><span>Output drops slowly, day after day, until the panels are cleaned.</span></li><li><b>Shading</b><span>The same dip at the same hour every day.</span></li><li><b>Panel angle</b><span>A steady shortfall across the whole day.</span></li></ul></div>'
        '<em class="sg-note">Illustrative curves.</em></section>')
    steps=[('What it reads',['Energy meters','Solar inverters and BESS','DG and UPS','Weather','Tariffs','Production and load','Maintenance history']),
           ('What it works out',['Demand and generation, from history and live data','When to charge the battery and when to run the DG','Tariff, fuel cost, reliability and emission targets','Equipment that is underperforming']),
           ('What it does',['Schedules battery charging and discharging','Starts and stops DGs on load, tariff and fuel cost','Sends setpoints to the controllers','Raises a work order for weak assets'])]
    pipe=('<section class="sg-sec">'+head('Under the hood','From readings to a decision, every few minutes.')+
        '<div class="pipe reveal">'+''.join(f'<div><i>{n+1:02d}</i><h4>{t}</h4><ul>'+''.join(f'<li>{x}</li>' for x in xs)+'</ul></div>' for n,(t,xs) in enumerate(steps))+'</div>'
        '<p class="sg-note">* Figures in the hero are the ranges we design for on solar, BESS and DG sites. They are targets, not results from a specific customer.</p></section>')
    return hero+day+gen+pipe+cta('Find out what your generators really cost.','Send us one site’s solar, battery and DG setup. We will show you how we would run it.')+\
        nxt([('Applications','Energy &amp; sustainability','energy-sustainability.html'),('Use case','Generators across highway tolls','highway-generators.html'),('Use case','Battery &amp; UPS monitoring','battery-ups.html')])
