# micro-data-centres.html, smart-racks.html, container-data-centres.html
# Sources: deck v24 slides 34 (smart racks, 16 points), 35 (container, 15 points), 39 (buildings and edge) and 50 (rack monitoring).
# Point names and counts come from RKP and CTP in signature2.py, so they always match the data centres page.
from signature import cta,nxt,split_hero,head
from signature2 import sec,RKP,CTP
PEND='<!-- PENDING: whether the cabinet or container is our own product or one we fit out, sizes, capacity, photos [confirm] -->'

# ---------------------------------------------------------------- drawings
def rack_svg(cls=''):
    srv=''.join(f'<rect class="d" x="172" y="{78+k*22}" width="216" height="17" rx="2"/><circle class="g" cx="378" cy="{86.5+k*22}" r="2"/><circle class="{"a" if k==3 else "g"}" cx="370" cy="{86.5+k*22}" r="2"/><path class="l" d="M182 {86.5+k*22}h{120 if k%2 else 90}"/>' for k in range(6))
    return (f'<svg class="mdx-svg {cls}" viewBox="70 0 510 650" aria-hidden="true">'
     '<path class="l" d="M90 14h400"/><path class="b" d="M216 14h28l-5 14h-18z"/><circle class="h" cx="230" cy="24" r="2.5"/><path class="b" d="M318 14h28v7h-28z"/><path class="r" d="M320 21a12 13 0 0 0 24 0z"/>'
     '<path class="x" d="M328 34l-60 32h136z"/>'
     '<rect class="k" x="132" y="58" width="272" height="556" rx="5"/><rect class="i" x="142" y="68" width="252" height="536"/>'
     '<rect class="b" x="148" y="76" width="14" height="520" rx="3"/>'+''.join(f'<rect class="d" x="151" y="{86+k*26}" width="8" height="14" rx="1"/>' for k in range(19))
     +srv+
     '<rect class="b" x="172" y="220" width="216" height="50" rx="4"/><rect class="r" x="226" y="227" width="108" height="36" rx="3"/><text class="t" x="280" y="243">24.0°C</text><text class="t s" x="280" y="257">52% RH</text>'
     '<rect class="b" x="172" y="282" width="216" height="42" rx="3"/><circle class="g" cx="182" cy="292" r="2.2"/>'+''.join(f'<rect class="r" x="{188+k*39}" y="292" width="26" height="22" rx="2"/>' for k in range(5))+
     '<rect class="b" x="172" y="336" width="216" height="50" rx="3"/><path class="l" d="M184 346h120M184 354h120M184 362h120M184 370h120"/><path class="w" d="M320 372q-8-8 0-15t0-14M336 372q-8-8 0-15t0-14M352 372q-8-8 0-15t0-14"/>'
     '<rect class="d" x="172" y="396" width="216" height="42" rx="3"/><path class="w" d="M186 408h140v18H186z"/><circle class="b" cx="350" cy="417" r="11"/><path class="l" d="M344 417h12M350 411v12"/>'
     '<rect class="b" x="172" y="448" width="216" height="44" rx="3"/><rect class="r" x="184" y="457" width="50" height="26" rx="2"/><path class="w" d="M212 460l-8 11h9l-6 9"/><path class="l" d="M250 462h110M250 470h110M250 478h110"/>'
     '<rect class="d" x="172" y="500" width="216" height="42" rx="3"/>'+''.join(f'<rect class="b" x="{180+k*52}" y="510" width="44" height="26" rx="2"/><path class="l" d="M{188+k*52} 510v-4M{214+k*52} 510v-4"/>' for k in range(4))+
     '<rect class="hs" x="186" y="554" width="22" height="46" rx="8"/><rect class="hs" x="216" y="554" width="22" height="46" rx="8"/><path class="l" d="M197 554v-6h30v6M227 548h40"/><path class="d" d="M270 560h112v36H270z"/><path class="l" d="M280 570h92M280 578h92M280 586h92"/>'
     '<path class="k" d="M404 58l136 34v546l-136-24z"/><path class="m" d="M416 74l112 28v512l-112-20z"/>'
     '<path class="b" d="M434 214l56 12v86l-56-10z"/><path class="r" d="M439 222l46 10v72l-46-8z"/><path class="w" d="M446 272l10-14 9 10 13-22"/><path class="b" d="M512 330l14 3v52l-14-3z"/><circle class="g" cx="519" cy="345" r="3"/></svg>')
def cont_svg(cls=''):
    racks=''.join(f'<rect class="k" x="{330+k*64}" y="142" width="58" height="196" rx="2"/>'+''.join(f'<path class="l" d="M{337+k*64} {154+j*15}h{44 if (j+k)%3 else 30}"/>' for j in range(12))+f'<circle class="g" cx="{380+k*64}" cy="{154+(k*4%12)*15}" r="2.2"/>' for k in range(7))
    fan=lambda x,y:f'<circle class="r" cx="{x}" cy="{y}" r="34"/><circle class="l" cx="{x}" cy="{y}" r="24"/><path class="l" d="M{x} {y-24}v48M{x-24} {y}h48"/><circle class="b" cx="{x}" cy="{y}" r="6"/>'
    return (f'<svg class="mdx-svg {cls}" viewBox="40 40 1000 380" aria-hidden="true">'
     '<path class="i" d="M60 72h770v292H60z"/><path class="k" d="M52 58h786v16H52zM52 362h786v18H52z"/><path class="k" d="M52 58h12v322H52zM826 58h12v322h-12z"/>'
     '<path class="l" d="M212 74v288M312 74v288"/><path class="a2" d="M318 118h504M318 126h504"/>'
     '<rect class="b" x="78" y="92" width="118" height="60" rx="4"/><path class="d" d="M88 102h44v40H88z"/><path class="l" d="M88 111h44M88 120h44M88 129h44"/><rect class="d" x="144" y="104" width="38" height="16" rx="2"/><circle class="g" cx="150" cy="134" r="3"/><circle class="a" cx="162" cy="134" r="3"/><path class="l" d="M70 162h134"/>'
     '<rect class="d" x="78" y="180" width="54" height="94" rx="3"/><rect class="d" x="140" y="180" width="54" height="94" rx="3"/><path class="w" d="M108 200l-9 14h12l-9 14M170 200l-9 14h12l-9 14"/><path class="l" d="M86 246h38M86 256h38M148 246h38M148 256h38"/>'
     +''.join(f'<rect class="b" x="{78+k*30}" y="296" width="26" height="30" rx="2"/><path class="l" d="M{84+k*30} 296v-5M{98+k*30} 296v-5"/>' for k in range(4))+
     '<rect class="b" x="224" y="96" width="76" height="126" rx="3"/><rect class="r" x="234" y="106" width="56" height="26" rx="2"/><text class="t" x="262" y="124">PUE</text><path class="l" d="M236 146h52M236 158h52M236 170h52M236 182h52"/><circle class="g" cx="240" cy="206" r="3"/><circle class="g" cx="252" cy="206" r="3"/>'
     '<rect class="b" x="228" y="286" width="68" height="28" rx="3"/><circle class="r" cx="244" cy="300" r="7"/><path class="l" d="M260 296h28M260 304h28"/>'
     '<rect class="d" x="316" y="196" width="10" height="36" rx="2"/><circle class="g" cx="321" cy="204" r="2"/>'
     +racks+
     '<path class="b" d="M470 74h20v6h-20zM610 74h24v7h-24z"/><path class="b" d="M770 74h24v6h-24z"/><path class="r" d="M772 80a10 11 0 0 0 20 0z"/><path class="w" d="M336 350q8-6 16 0t16 0 16 0"/>'
     '<rect class="b" x="848" y="70" width="172" height="100" rx="4"/><path class="l" d="M862 88h144M862 100h144M862 112h144M862 124h144M862 136h144M862 148h144"/>'
     f'<rect class="b" x="848" y="182" width="172" height="190" rx="4"/>{fan(894,232)}{fan(974,232)}<path class="l" d="M862 288h144M862 302h144M862 316h144M862 330h144M862 344h144"/><path class="w" d="M838 130h10M838 200h10"/></svg>')

# ---------------------------------------------------------------- smart rack
RP=[(155,110),(360,470),(368,522),(312,361),(258,417),(230,24),(212,577),(362,245),(519,372),(332,24),(462,264),(201,303),(240,303),(279,303),(318,303),(357,303)]
RT=['Reads the power each outlet strip supplies, and the energy it uses.','Status, load and alarms from the UPS in the rack.','Health of each battery behind the UPS, so a weak one is found early.','Reads the rack’s air conditioner and changes its settings.','Watches the unit that carries coolant to the equipment.','Picks up smoke inside or above the rack.','Starts the fire suppression system through a relay.','Shows the air inside the rack, on the rack and on your screen.','Opens from the mobile app, so there is no key to pass around.','Watches the rack and the space around it.','The same readings and alarms, on a phone.','Shares readings with network tools that use SNMP.','Shares readings with controllers that use Modbus/TCP.','Lets your own software read the rack.','Sends the rack’s readings to your building system.','Connects the rack over a wired line or mobile data.']
def smart_racks():
    hero=split_hero('','Know what is happening inside every rack.','A smart rack reports its own power, cooling, air and fire safety, and knows who opened the door. You see it on one screen, on site or from far away.',
        '<div class="mdx-app"><div class="mdx-ph"><header><b>Rack 04</b><span>Locked</span></header><div class="mdx-dial"><b>24.0°C</b><span>52% humidity</span></div><ul><li><span>Outlet power</span><b>3.1 kW</b></li><li><span>UPS load</span><b>46%</b></li><li><span>Batteries</span><b>Healthy</b></li><li><span>Smoke</span><b>Clear</b></li></ul><div class="mdx-un">Unlock rack</div></div><em class="sg-note">Sample screen.</em></div>',
        [('16','points in one rack'),('Bluetooth','lock, opened from the app'),('5','ways to share its readings'),('Wired or 4G','connection')])
    pins=''.join(f'<button type="button" data-i="{n}" style="left:{(x-70)/510*100:.2f}%;top:{y/650*100:.2f}%" aria-label="{RKP[n][0]}" aria-pressed="{"true" if n==0 else "false"}">{n+1}</button>' for n,(x,y) in enumerate(RP))
    pan=''.join(f'<div class="mdx-p{" on" if n==0 else ""}" data-p="{n}"><span>{RKP[n][2]}</span><h3>{RKP[n][0]}</h3><p>{RT[n]}</p>{f"<em>{RKP[n][1]}</em>" if RKP[n][1] else ""}</div>' for n in range(16))
    lst=''.join(f'<button type="button" data-i="{n}" aria-pressed="{"true" if n==0 else "false"}"><i>{n+1}</i>{RKP[n][0]}</button>' for n in range(16))
    look=sec(head('','Open the door and look inside.','Pick a number, or a name from the list.'),f'<div class="mdx-rk" data-mdx><div class="mdx-draw">{rack_svg()}{pins}</div><div class="mdx-side"><div class="mdx-pan" aria-live="polite">{pan}</div><div class="mdx-list">{lst}</div></div></div>')
    door=sec(head('','Every opening leaves a record.'),'<ol class="mdx-door">'+''.join(f'<li><svg viewBox="0 0 80 60" aria-hidden="true">{s}</svg><b>{t}</b><span>{d}</span></li>' for s,t,d in [
        ('<rect class="b" x="26" y="4" width="28" height="52" rx="5"/><rect class="r" x="30" y="10" width="20" height="36" rx="1"/><path class="w" d="M36 24a4 4 0 0 1 8 0v4M34 28h12v9H34z"/>','Ask','An engineer asks to open the rack in the mobile app.'),
        ('<rect class="k" x="16" y="4" width="26" height="52" rx="2"/><path class="k" d="M42 4l20 7v44l-20 1z"/><path class="l" d="M21 14h16M21 22h16M21 30h16M21 38h16"/><circle class="g" cx="56" cy="32" r="3"/>','Open','The Bluetooth lock releases, and the door sensor reports it.'),
        ('<path class="b" d="M22 8h36v8H22z"/><path class="r" d="M25 16a15 17 0 0 0 30 0z"/><path class="x" d="M40 34L20 56h40z"/><circle class="l" cx="40" cy="22" r="5"/>','See','The camera takes a picture of who is at the rack.'),
        ('<rect class="b" x="14" y="6" width="52" height="48" rx="3"/><path class="l" d="M22 18h36M22 28h28M22 38h32"/><circle class="g" cx="58" cy="28" r="3"/>','Keep','The time, the person and the picture are kept in the log.')])+'</ol>')
    out=sec(head('','It fits the tools you already use.','The rack can report to UNiLENZ, to your own systems, or both.'),
        '<div class="mdx-out"><div class="mdx-src"><b>Smart rack</b><span>All readings and alarms</span></div><ul>'+''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in [('SNMP','Network management tools'),('Modbus/TCP','Controllers and panels'),('REST API','Your own software'),('BMS','Your building system'),('Mobile app','Your team on site')])+'</ul></div>')
    ex=sec(head('','Racks you already have.'),'<div class="sx-two reveal"><div><h4>What we read as it is</h4><p>Power strips, UPS, batteries and air conditioners that speak a protocol are connected directly.</p></div><div><h4>What we add</h4><p>Temperature and humidity, smoke, the lock and the camera, where the rack does not have them.</p></div></div>')
    return hero+PEND+look+door+out+ex+cta('Start with one rack.','We connect it, show you what it reports, and go on from there.')+\
        nxt([('Products','Container data centres','container-data-centres.html'),('Products','Micro data centres','micro-data-centres.html'),('Solutions','Battery &amp; UPS monitoring','battery-ups.html')])

# ---------------------------------------------------------------- container
CP=[(362,108),(105,232),(122,311),(262,190),(172,104),(934,120),(934,276),(480,92),(622,92),(420,350),(782,102),(746,300),(321,326),(321,214),(262,300)]
CG=['Power','Cooling','Environment','Security']
def container():
    hero=split_hero('','The whole container, inside and out, on one screen.','A container data centre often stands on its own, with nobody inside. UNiLENZ watches the racks, the cooling, the generator and the doors, so you know its state without driving there.',
        '<div class="mdx-fl"><header><b>Containers</b><span>4 sites</span></header>'+''.join(f'<div class="mdx-fr {c}"><i></i><b>{a}</b><span>{t}</span><span>{p}</span><em>{s}</em></div>' for a,t,p,s,c in [('Site A','23.6°C','PUE 1.42','All normal',''),('Site B','24.1°C','PUE 1.48','All normal',''),('Site C','27.9°C','PUE 1.61','Fan slow','wn'),('Site D','23.9°C','PUE 1.45','On generator','inf')])+'<em class="sg-note">Sample screen.</em></div>',
        [('15','points in one container'),('PUE','worked out as it runs'),('Inside and out','cameras, with local recording'),('24x7','command centre')])
    cnt={g:sum(p[2]==g for p in CTP) for g in CG}
    tog='<div class="mdx-tog" role="group" aria-label="Show"><button type="button" class="on" data-g="" aria-pressed="true">Everything · 15</button>'+''.join(f'<button type="button" data-g="{g}" aria-pressed="false">{g} · {cnt[g]}</button>' for g in CG)+'</div>'
    pins=''.join(f'<i class="c{CG.index(CTP[n][2])}" data-g="{CTP[n][2]}" style="left:{(x-40)/10:.2f}%;top:{(y-40)/380*100:.2f}%">{n+1}</i>' for n,(x,y) in enumerate(CP))
    lst=''.join(f'<li data-g="{p[2]}"><i class="c{CG.index(p[2])}">{n+1}</i><b>{p[0]}</b><span>{p[1]}</span></li>' for n,p in enumerate(CTP))
    cut=sec(head('','Seen from the side, with the wall taken off.','Show one system at a time.'),f'<div data-mdxg>{tog}<div class="mdx-scroll" tabindex="0" role="group" aria-label="Drawing of a container data centre"><div class="mdx-draw wide">{cont_svg()}{pins}</div></div><ol class="mdx-cl">{lst}</ol></div>')
    pue=sec(head('','What cooling does to your PUE.','PUE is all the power the container draws, divided by the power that reaches the IT equipment. Move the slider to change the cooling.'),
        '<div class="mdx-pue" data-pue><div class="mdx-pr"><b data-o="pue">1.48</b><span>PUE</span></div><div class="mdx-pb"><div class="mdx-bar"><i class="it"><span>IT equipment</span></i><i class="co"><span>Cooling</span></i><i class="ot"><span>Other</span></i></div>'
        '<label for="mdxc">Cooling power <b data-o="cool">36 kW</b></label><input id="mdxc" type="range" min="15" max="80" value="36"><p>For every 100 kW of IT load, the container draws <b data-o="tot">148 kW</b> in total.</p><em class="sg-note">Worked example with 100 kW of IT load and 12 kW for everything else.</em></div></div>')
    rep=sec(head('','What lands on your desk.'),'<div class="mdx-rep">'+''.join(f'<div><b>{a}</b><p>{b}</p></div>' for a,b in [('Energy report','What the container used, what the cooling took, and its PUE and carbon.'),('Uptime report','When each system was down, and for how long.'),('Service list','The units that need attention next, from how they have been running.')])+'</div>')
    return hero+PEND+cut+pue+rep+cta('Bring one container onto the screen.','We connect the equipment already inside and add what is missing.')+\
        nxt([('Products','Smart racks','smart-racks.html'),('Products','Micro data centres','micro-data-centres.html'),('Solutions','Generators and fuel','highway-generators.html')])

# ---------------------------------------------------------------- micro data centre
EV=[('t','The room gets warmer','29.5°C','The cooling is turned up. If the temperature keeps climbing, the team is alerted.'),
    ('d','Someone opens the door','Open','The lock reports who opened it, and the camera takes a picture.'),
    ('p','The mains supply fails','On UPS','You see the UPS load, the battery charge and whether the generator has started.'),
    ('b','A battery weakens','1 weak','The battery is named, so it can be changed before it is needed.'),
    ('s','Smoke is detected','Detected','The alarm goes out with the camera picture. In a smart rack, fire suppression starts through a relay.'),
    ('w','Water reaches the floor','Water','A leak from the cooling or the roof is reported from the first contact.')]
TL=[('t','Temperature','24.0°C'),('d','Door','Closed'),('p','Power','Mains'),('b','Batteries','Healthy'),('s','Smoke','Clear'),('w','Floor','Dry')]
def micro():
    vis=f'<div class="mdx-duo"><a href="smart-racks.html">{rack_svg()}<b>Smart rack</b></a><a href="container-data-centres.html">{cont_svg()}<b>Container data centre</b></a></div>'
    hero=split_hero('','A small data centre, watched as closely as a large one.','A micro data centre puts servers, power, cooling and security into one rack or one container, close to where the work is done. UNiLENZ runs the watch on it, with nobody on site.',vis,
        [('1 rack','or one container'),('16','points in a smart rack'),('15','points in a container'),('24x7','command centre')])
    ev=''.join(f'<button type="button" data-e="{k}" aria-pressed="{"true" if n==0 else "false"}"{" class=on" if n==0 else ""}>{t}</button>' for n,(k,t,v,d) in enumerate(EV))
    vals={k:v for k,_,v,_ in EV}
    ti=''.join(f'<div data-t="{k}" class="{"al" if n==0 else ""}"><span>{t}</span><b data-n="{v}" data-x="{vals[k]}">{vals[k] if n==0 else v}</b></div>' for n,(k,t,v) in enumerate(TL))
    msg=''.join(f'<p data-m="{k}"{" class=on" if n==0 else ""}>{d}</p>' for n,(k,t,v,d) in enumerate(EV))
    sim=sec(head('','What happens when nobody is there.','Pick an event and watch the screen.'),f'<div class="mdx-sim" data-mdsim><div class="mdx-ev" role="group" aria-label="Event">{ev}</div><div class="mdx-scr"><header><b>Micro data centre</b><span>Live</span></header><div class="mdx-ti">{ti}</div><div class="mdx-ms" aria-live="polite">{msg}</div><em class="sg-note">Sample screen.</em></div></div>')
    R=[('Power','Power strips, UPS and battery health','Power strips, UPS, battery health and a generator with its fuel'),('Cooling','Air conditioner control and coolant unit','Air conditioner and fan control'),('Fire','Smoke detection, and suppression through a relay','Smoke detection'),
       ('Air and water','Temperature and humidity','Temperature, humidity and water on the floor'),('Entry','Bluetooth lock with the mobile app','Door sensor and access control'),('Cameras','A camera on the rack','Cameras inside and outside, one of them hidden, with local recording'),('Efficiency','Energy per rack','Energy and PUE for the container')]
    cmp_=sec(head('','One rack or one container.','Both report to the same screen, so you can run a mix.'),'<div class="mdx-cmpw"><table class="mdx-cmp"><thead><tr><th scope="col"><span class="sr-only">What it covers</span></th><th scope="col">Smart rack</th><th scope="col">Container data centre</th></tr></thead><tbody>'+''.join(f'<tr><th scope="row">{a}</th><td data-l="Smart rack">{b}</td><td data-l="Container data centre">{c}</td></tr>' for a,b,c in R)+'<tr class="lk"><th scope="row"></th><td><a href="smart-racks.html">See smart racks →</a></td><td><a href="container-data-centres.html">See container data centres →</a></td></tr></tbody></table></div>')
    many=sec(head('','Many sites, run the same way.'),'<div class="sg-tiles c3 reveal">'+''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a,b in [('The same screen','Every rack and container, in every city, in one list.'),('The same rules','Set limits and alarms once, then apply them to every site.'),('The same team','Our command centre watches all of them, day and night.')])+'</div>')
    return hero+PEND+sim+cmp_+many+cta('Planning a micro data centre?','Tell us what it has to run and where it will stand.')+\
        nxt([('Products','Smart racks','smart-racks.html'),('Products','Container data centres','container-data-centres.html'),('Service','The 24x7 command centre','command-centre.html')])
