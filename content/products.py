# products.html. Copy from the 23 Dec 2026 brief or facts already on the site. Drawings are made in code.
# Location lists are read from the industry pages' own data, so the counts always match those pages.
from signature import esc,cta,nxt,split_hero,head,BR,ATM
from signature2 import sec,DCP,TWP,FLOORS,STORE_WATCH
from nav import RACK

# ---- drawings (viewBox 0 0 160 100). Classes: b body, d dark face, l line, g green light, r lens, h heat
def _s(x):return f'<svg class="pd-art" viewBox="0 0 160 100" aria-hidden="true">{x}</svg>'
_rows=lambda x,y,w,n,gap:''.join(f'<path class="l" d="M{x} {y+k*gap}h{w}"/>' for k in range(n))
ART={
 'env':_s('<ellipse class="d" cx="80" cy="70" rx="38" ry="10"/><path class="b" d="M42 40v30a38 10 0 0 0 76 0V40z"/><ellipse class="b" cx="80" cy="40" rx="38" ry="10"/><path class="l" d="M50 57a38 10 0 0 0 60 0M50 64a38 10 0 0 0 60 0"/><circle class="g" cx="80" cy="40" r="2.5"/>'),
 'heat':_s('<rect class="b" x="34" y="26" width="46" height="48" rx="8"/><circle class="r" cx="57" cy="50" r="13"/><circle class="h" cx="57" cy="50" r="5"/><path class="w" d="M92 38q8 6 0 12t0 12M106 34q10 8 0 16t0 16M120 30q12 10 0 20t0 20"/>'),
 'elec':_s('<path class="b" fill-rule="evenodd" d="M80 16a32 32 0 1 1 0 64 32 32 0 0 1 0-64zm0 16a16 16 0 1 0 0 32 16 16 0 0 0 0-32z"/><path class="c" d="M80 4v88"/><path class="l" d="M48 48h16M96 48h16"/><path class="w" d="M112 60q18 4 18 28"/><circle class="g" cx="103" cy="30" r="2.5"/>'),
 'batt':_s('<rect class="d" x="36" y="42" width="88" height="46" rx="4"/><rect class="d" x="48" y="35" width="14" height="7"/><rect class="d" x="98" y="35" width="14" height="7"/><path class="l" d="M36 56h88"/><rect class="b" x="66" y="24" width="28" height="22" rx="4"/><path class="w" d="M66 36H55v-1M72 16q8-7 16 0M67 11q13-11 26 0"/><circle class="g" cx="80" cy="35" r="2.5"/>'),
 'sec':_s('<rect class="b" x="40" y="22" width="30" height="56" rx="6"/><path class="r" d="M46 34q9-7 18 0v14H46z"/><circle class="g" cx="55" cy="66" r="2.5"/><path class="w" d="M78 34q12 12 0 24M88 28q18 18 0 36"/><rect class="b" x="108" y="24" width="14" height="50" rx="3"/><rect class="d" x="126" y="36" width="8" height="26" rx="2"/>'),
 'fuel':_s('<rect class="d" x="30" y="44" width="100" height="44" rx="18"/><path class="f" d="M31 68h98a18 18 0 0 1-17 20H48a18 18 0 0 1-17-20z"/><rect class="b" x="68" y="16" width="24" height="24" rx="4"/><path class="l" d="M74 40h12"/><path class="c" d="M80 44v36"/><circle class="g" cx="80" cy="28" r="2.5"/>'),
 'cam':_s('<path class="d" d="M52 24h56v12H52z"/><path class="b" d="M44 36h72v8H44z"/><path class="r" d="M48 44a32 34 0 0 0 64 0z"/><circle class="d" cx="80" cy="56" r="11"/><circle class="l" cx="80" cy="56" r="5"/><circle class="g" cx="107" cy="40" r="2"/>'),
 'tcam':_s('<path class="b" d="M34 26h72l12 8v30H34z"/><path class="d" d="M106 26l12 8v30h-12z"/><circle class="r" cx="58" cy="46" r="12"/><circle class="h" cx="58" cy="46" r="5"/><circle class="r" cx="86" cy="46" r="8"/><path class="b" d="M70 64h14v10H70z"/><path class="d" d="M58 74h38v8H58z"/><circle class="g" cx="99" cy="58" r="2"/>'),
 'vid':_s('<rect class="b" x="24" y="20" width="112" height="62" rx="5"/><rect class="d" x="31" y="27" width="98" height="48" rx="2"/><path class="l" d="M80 27v48M31 51h98"/><rect class="w" x="44" y="33" width="14" height="13"/><rect class="hs" x="96" y="55" width="16" height="15"/><circle class="g" cx="126" cy="79" r="1.8"/>'),
 'meter':_s('<rect class="b" x="46" y="12" width="68" height="76" rx="6"/><rect class="d" x="54" y="22" width="52" height="26" rx="2"/><text class="t" x="60" y="40">kWh</text><path class="w" d="M56 62q6-12 12 0t12 0 12 0 12 0"/><circle class="g" cx="60" cy="78" r="2.4"/><path class="l" d="M74 78h30"/>'),
 'tmeter':_s('<rect class="b" x="26" y="14" width="56" height="72" rx="6"/><rect class="d" x="33" y="23" width="42" height="22" rx="2"/><text class="t" x="37" y="38">kWh</text>'+_rows(35,58,38,3,8)+'<path class="w" d="M82 50h16"/><rect class="b" x="98" y="28" width="38" height="44" rx="5"/><circle class="l" cx="117" cy="50" r="10"/><path class="w" d="M117 38v12"/>'),
 'gw':_s('<path class="c" d="M48 14v36M80 8v42M112 14v36"/><path class="b" d="M30 50h100l8 14H22z"/><rect class="d" x="22" y="64" width="116" height="18" rx="2"/><circle class="g" cx="34" cy="73" r="2.2"/><circle class="g" cx="44" cy="73" r="2.2"/><circle class="a" cx="54" cy="73" r="2.2"/><path class="l" d="M84 69h10v8H84zM100 69h10v8h-10zM116 69h10v8h-10z"/>'),
 'bc':_s('<rect class="b" x="28" y="16" width="104" height="68" rx="4"/><path class="d" d="M28 28h104v12H28zM28 62h104v12H28z"/>'+''.join(f'<circle class="l" cx="{38+k*12}" cy="34" r="3"/><circle class="l" cx="{38+k*12}" cy="68" r="3"/>' for k in range(8))+'<circle class="g" cx="40" cy="51" r="2.4"/><circle class="g" cx="50" cy="51" r="2.4"/><path class="l" d="M70 51h50"/>'),
 'ir':_s('<rect class="b" x="24" y="14" width="112" height="28" rx="6"/><path class="l" d="M34 34h92"/><rect class="b" x="64" y="70" width="32" height="20" rx="6"/><circle class="r" cx="80" cy="80" r="5"/><path class="w" d="M72 64q8-7 16 0M66 57q14-11 28 0M60 50q20-14 40 0"/>'),
 'ev':_s('<rect class="b" x="92" y="14" width="36" height="74" rx="6"/><rect class="d" x="99" y="22" width="22" height="16" rx="2"/><path class="w" d="M111 46l-7 13h11l-7 13"/><path class="c" d="M36 34v26M60 34v26"/><rect class="d" x="24" y="60" width="50" height="16" rx="3"/><circle class="g" cx="33" cy="68" r="2.2"/><circle class="g" cx="42" cy="68" r="2.2"/><path class="w" d="M74 68h18"/>'),
 'sx':'<svg class="pd-art" viewBox="0 0 320 100" aria-hidden="true"><path class="b" d="M34 34h252l18 16H16z"/><rect class="d" x="16" y="50" width="288" height="30" rx="2"/><path class="c" d="M250 6v30M268 6v30"/><text class="tb" x="32" y="70">SCALE X</text>'+''.join(f'<rect class="l" x="{122+k*22}" y="58" width="16" height="13" rx="1"/>' for k in range(6))+'<circle class="g" cx="268" cy="65" r="2.6"/><circle class="g" cx="280" cy="65" r="2.6"/><circle class="a" cx="292" cy="65" r="2.6"/></svg>',
 'sd':_s('<path class="d" d="M50 24v52a30 9 0 0 0 60 0V24z"/><ellipse class="b" cx="80" cy="24" rx="30" ry="9"/><path class="l" d="M50 42a30 9 0 0 0 60 0M50 59a30 9 0 0 0 60 0"/><path class="w" d="M20 34h22M20 50h22M20 66h22M118 50h22"/><circle class="g" cx="80" cy="76" r="2.4"/>'),
 'app':_s('<rect class="b" x="26" y="14" width="108" height="66" rx="4"/><rect class="d" x="32" y="20" width="96" height="54" rx="1"/><path class="l" d="M32 32h96M56 32v42"/><path class="w" d="M64 64l14-12 12 6 28-20"/><path class="l" d="M66 88h28"/><circle class="g" cx="40" cy="26" r="2"/>'),
 'mob':_s('<rect class="b" x="58" y="6" width="44" height="88" rx="7"/><rect class="d" x="62" y="14" width="36" height="70" rx="2"/><rect class="hs" x="66" y="20" width="28" height="13" rx="2"/><path class="l" d="M66 42h28M66 50h20M66 58h28"/><rect class="gb" x="66" y="68" width="28" height="10" rx="2"/>'),
 'cc':'<svg class="pd-art" viewBox="0 0 320 100" aria-hidden="true">'+''.join(f'<rect class="{"hs" if (r,c)==(0,3) else "d"}" x="{28+c*54}" y="{10+r*32}" width="48" height="27" rx="2"/>' for r in range(2) for c in range(5))+'<path class="w" d="M34 28l10-7 10 4 14-9M196 60l10-7 10 4 14-9"/><path class="l" d="M88 20h36M88 27h24M142 52h36M142 59h24"/><path class="b" d="M20 84h280l8 10H12z"/></svg>',
}
# id: (name, what it does, connects to, page or '')
P={
 'env':('Environmental sensors','Read temperature, humidity, smoke and water leaks.','Site gateways and SCALE X',''),
 'heat':('Thermal sensors','Read heat on panels and equipment.','Site gateways and SCALE X',''),
 'elec':('Electrical sensors','Read power on supplies, panels and machines.','Site gateways and SCALE X',''),
 'batt':('Wireless battery sensor','Reads the voltage, internal impedance and temperature of each battery.','VRLA and lithium-ion banks','battery-ups.html'),
 'sec':('Door, motion and vibration sensors','Show when a door or shutter opens, or a machine is moved.','Site gateways and the command centre',''),
 'fuel':('Fuel sensor','Reads the tank level and shows every refill and drop.','Generators and site gateways',''),
 'cam':('AI cameras','Spot movement and tampering, and send the image with the alert.','The video analytics appliance and the command centre','safety-security.html'),
 'tcam':('Thermal cameras','Find hotspots on electrical panels and equipment.','ScaleData and the command centre','safety-security.html'),
 'vid':('Video analytics appliance','Runs video analytics on site, including on cameras you already have.','Your existing CCTV',''),
 'meter':('Energy and power-quality meters','Measure use, and the quality of the supply.','Mains, solar, generators and panels','energy-sustainability.html'),
 'tmeter':('Tenant meters with remote cut-off','Meter each tenant. Supply is cut only after a person approves it.','The billing workflow and your ERP','airport-energy-billing.html'),
 'gw':('Site gateways','Bring the readings on a site together and send them on.','Sensors, meters and generators',''),
 'bc':('Building controllers','Switch and schedule building equipment.','Air handlers, lighting and access control','enterprise-buildings.html'),
 'ir':('Infrared AC controller','Runs air conditioners that have no data connection.','Split ACs, cassette units and air handlers','retail.html'),
 'ev':('Router for EV chargers','Keeps chargers online over mobile data, with site Wi-Fi as backup.','EV chargers',''),
 'sx':('SCALE X','Our 1U edge gateway. It reads the equipment on site, applies your rules there, and keeps working when the connection drops.','140+ protocols, including BACnet, Modbus, OPC UA, SNMP and MQTT','scale-x.html'),
 'sd':('ScaleData','Brings equipment and business data together, and is where apps are built.','SCALE X, ERP and CRM','scaledata.html'),
 'app':('UNiLENZ applications','Energy, buildings, data centres, safety and business systems.','ScaleData','platform.html'),
 'mob':('Mobile app','Alerts, approvals and tasks on a phone.','UNiLENZ applications',''),
 'cc':('24x7 command centre','Our team watches alarms, checks readings and cameras, fixes what it can remotely and sends a technician when it can’t.','Every device and system above','command-centre.html'),
}
G=[('sensors','Sensors','20+ types','Temperature, humidity, smoke, water, power and battery health.',['env','heat','elec','batt','sec','fuel']),
   ('cameras','Cameras','8 types','Movement, tampering and hotspots.',['cam','tcam','vid']),
   ('meters','Meters','','How much is used, and how clean the supply is.',['meter','tmeter']),
   ('gateways','Gateways and controllers','7 gateway types','Connect and control the equipment on site.',['gw','bc','ir','ev']),
   ('edge','Edge','1U','One box that reads everything on the site.',['sx']),
   ('software','Software','','Where the readings become reports and actions.',['sd','app','mob']),
   ('service','Service','24x7','People on watch, day and night.',['cc'])]

# ---- which product covers each point on the industry pages
MAP={
 'branch':{'Energy monitoring':'meter','UPS, battery &amp; generator':'batt','3-in-1 vibration sensor':'sec','HVAC control':'bc','Temperature':'env','Humidity':'env','Smoke sensor':'env','Panic switch':'sec','Shutter sensor':'sec','Door sensor':'sec','Intrusion':'sec','Motion sensor':'sec','Cameras':'cam','Surveillance monitoring':'cam','Two-way audio':'gw','Attendance keypad':'bc','Signage control':'gw','Third-party devices':'sx'},
 'atm':{'Camera':'cam','Motion sensor':'sec','Door sensor':'sec','Removal sensor':'sec','3-in-1 vibration':'sec','Siren / hooter':'gw','Two-way audio':'gw','Panic switch':'sec','Smoke sensor':'env','Water ingress':'env','Temperature &amp; humidity':'env','Energy monitoring':'meter','UPS monitoring':'batt','Reboot switch':'gw','Signage control':'gw','Attendance keypad':'bc'},
 'tower':{'HVAC control':'bc','Energy monitoring':'meter','Power and battery':'batt','Generator monitoring':'gw','Fuel tank monitoring':'fuel','Access control':'bc','Cameras and intrusion alerts':'cam'},
 'store':{'Energy':'meter','HVAC control':'ir','Temperature and humidity':'env','Door and shutter':'sec','Motion and occupancy':'sec','Smoke':'env','Intrusion':'sec','Cameras and analytics':'cam','Signage control':'gw','UPS, battery and generator':'batt','3-in-1 vibration':'sec','Third-party devices':'sx'},
 'dc':{'DG controller for legacy gensets':'gw','Smart DG integration':'sx','Fuel sensor':'fuel','AC energy meter for legacy DG':'meter','3-phase AC energy meter':'meter','Distribution panel integration':'sx','UPS integration':'sx','DC energy meter':'meter','Li-ion controller integration':'sx','BHMS':'batt','HVAC and AHU integration':'bc','Temperature and humidity':'env','Smoke sensors':'env','Water ingress':'env','Surveillance cameras':'cam','Door access and touch keypads':'bc','Attendance keypad':'bc','Smart cabinets over protocol':'sx','Any protocol-based smart device':'sx'},
 'building':{'HVAC plant':'bc','Energy meters':'meter','HVAC zones':'bc','Lighting':'bc','Temperature and humidity':'env','CCTV':'cam','Access control':'bc','Fire alarms':'sx','Water ingress':'env','Fire and safety':'env','Ambient temperature':'env'}}
LOC=[('branch','Bank branch',[p[0] for p in BR],'banking.html','Banking and ATMs'),('atm','ATM',[p[0] for p in ATM],'banking.html','Banking and ATMs'),
     ('tower','Telecom tower',[p[0] for p in TWP],'telecom.html','Telecom tower sites'),('store','Store',STORE_WATCH,'retail.html','Multi-site retail'),
     ('dc','Data centre',[p[0] for p in DCP],'data-centres.html','Data centres'),('building','Building',list(dict.fromkeys(x for f in FLOORS for x in f[3])),'enterprise-buildings.html','Enterprise buildings')]
for k,_,pts,_,_ in LOC: assert set(pts)==set(MAP[k]) and len(pts)==len(MAP[k]),(k,set(pts)^set(MAP[k]))

def _card(i,wide):
    n,l,c,h=P[i];use=''
    for k,_,pts,_,_ in LOC:
        got=[x for x in pts if MAP[k][x]==i]
        t=', '.join(got) if got else ('Available at every location' if i in ('sd','app','mob','cc') else '')
        if t: use+=f'<p class="pd-u" data-l="{k}"><span>Used here for</span>{t}</p>' if got else f'<p class="pd-u" data-l="{k}">{t}</p>'
    more=f'<a href="{h}">See more →</a>' if h else ''
    return (f'<article class="pd-c{" wide" if wide else ""}">{ART[i]}<div class="pd-x"><h4>{n}</h4><p>{l}</p>{use}<dl><dt>Connects to</dt><dd>{c}</dd></dl>'
            f'<div class="pd-a"><a href="contact.html" aria-label="Ask about this product: {n}">Ask about this product</a>{more}</div><!-- PENDING: spec sheet link, product name and photo [confirm with Shanmugam] --></div></article>')
def products():
    fam='<div class="pd-fam" aria-hidden="true">'+''.join(f'<div>{ART[k]}</div>' for k in ('tcam','env','meter','gw'))+f'<div class="w">{ART["sx"]}</div></div>'
    hero=split_hero('','The devices behind UNiLENZ, designed and built by us.','Use our sensors, cameras, meters and gateways, or connect the equipment you already have.',fam,
        [('20+','sensor types'),('8','camera types'),('7','gateway types'),('140+','protocols read')])
    chips=''.join(f'<button type="button" data-l="{k}" aria-pressed="{"true" if n==0 else "false"}">{t}</button>' for n,(k,t,*_) in enumerate(LOC))
    sums=''.join(f'<p data-l="{k}"><b>{len(p)} points</b> we watch in {"an" if t=="ATM" else "a"} {t if t=="ATM" else t.lower()}, and the product behind each one. <a href="{h}">{pg} →</a></p>' for k,t,p,h,pg in LOC)
    bar=('<div class="pd-bar"><div class="pd-sw" role="group" aria-label="Browse products"><button type="button" class="on" data-m="product" aria-pressed="true">By product</button><button type="button" data-m="location" aria-pressed="false">By location type</button></div>'
         f'<div class="pd-loc" role="group" aria-label="Location type">{chips}</div></div><div class="pd-sum" aria-live="polite">{sums}</div>')
    mdc=(f'<a class="pd-mdc" id="systems" href="micro-data-centres.html">{RACK}<div><h3>Micro data centres</h3><p>Smart racks and container data centres. Power, cooling, fire, access and cameras, on one screen.</p><span>See micro data centres →</span></div>'
         '<dl><div><dt>16</dt><dd>points in a smart rack</dd></div><div><dt>15</dt><dd>points in a container data centre</dd></div></dl></a><!-- PENDING: whether the micro data centre cabinet is our own product, what is inside it, photo [confirm] -->')
    grp=''
    for gid,t,ct,l,ids in G:
        grp+=(f'<div class="pd-g" id="{gid}"><div class="pd-gh"><h3>{t}</h3>{f"<em>{ct}</em>" if ct else ""}<p>{l}</p></div><div class="pd-r n{len(ids)}">'+''.join(_card(i,len(ids)==1) for i in ids)+'</div></div>')
    cat=f'<section class="sg-sec pd" data-pd data-mode="product" data-loc="branch">{head("","The full range.","Browse by product, or pick a type of location to see what goes into it.")}{bar}{mdc}{grp}</section>'
    two=sec(head('','Works with the equipment you already run.'),'<div class="sx-two reveal"><div><h4>Existing locations</h4><p>We connect the meters, cameras, generators and controllers already on site, from any maker, and add our own devices where a reading is missing.</p></div><div><h4>New locations</h4><p>Plan our devices in from the start, alongside the brands you prefer.</p></div></div>')
    return hero+cat+two+cta('Tell us what is on your site.','We will tell you what we can connect as it is, and which devices you would need to add.')+\
        nxt([('Platform','SCALE X, the edge gateway','scale-x.html'),('Products','Micro data centres','micro-data-centres.html'),('Service','The 24x7 command centre','command-centre.html')])
