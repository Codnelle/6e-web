# solutions.html: every solution in deck v24 slides 6, 28 and 29, plus the use-case slides 40-53. Drawings are made in code.
# Left out on purpose: variable speed drives (slide 28: discontinued), indoor air quality (slide 28: in progress, slide 29: enabled),
# drone threat, education and smart hospital (slide 6 only, not cleared in the 23 Dec 2026 brief).
import re
from signature import esc,cta,nxt,split_hero,head
from signature2 import sec
from products import ART,_s

A=dict(ART)
A.update({
 'solar':_s('<circle class="h" cx="128" cy="24" r="8"/><path class="l" d="M128 8v4M128 36v4M112 24h4M140 24h4M117 13l3 3M136 32l3 3M117 35l3-3M136 16l3-3"/><path class="b" d="M38 38h62l14 38H24z"/><path class="l" d="M33 51h72M28 64h81M58 38l-6 38M79 38l5 38"/><path class="c" d="M69 76v14M54 90h30"/>'),
 'grid':_s('<rect class="b" x="62" y="36" width="36" height="28" rx="4"/><circle class="g" cx="80" cy="50" r="3"/><path class="w" d="M62 44H40V28M62 56H40v16M98 44h22V28M98 56h22v16"/><circle class="d" cx="40" cy="20" r="10"/><path class="l" d="M40 14v12M34 20h12"/><rect class="d" x="28" y="72" width="24" height="14" rx="2"/><path class="l" d="M36 76v6M44 76v6"/><path class="d" d="M120 8l9 20h-18z"/><path class="l" d="M114 20h12"/><rect class="d" x="106" y="72" width="28" height="14" rx="2"/><path class="l" d="M112 79h16"/>'),
 'ats':_s('<rect class="b" x="44" y="8" width="72" height="84" rx="4"/><circle class="l" cx="62" cy="24" r="4"/><circle class="a" cx="98" cy="24" r="4"/><path class="l" d="M62 34v12M98 34v12"/><path class="w" d="M80 72V60L98 48"/><circle class="g" cx="98" cy="48" r="3"/><circle class="l" cx="62" cy="48" r="3"/><circle class="g" cx="80" cy="72" r="3"/><path class="l" d="M80 76v10"/>'),
 'pdu':_s('<rect class="b" x="30" y="10" width="26" height="80" rx="4"/><circle class="g" cx="43" cy="19" r="2.4"/>'+''.join(f'<rect class="d" x="36" y="{28+k*12}" width="14" height="8" rx="1.5"/>' for k in range(5))+'<path class="w" d="M56 50h22"/><path class="d" d="M80 18h42v64l-7-5-7 5-7-5-7 5-7-5-7 5z"/><path class="l" d="M88 30h26M88 40h26M88 50h16"/><path class="w" d="M88 62h26"/>'),
 'gen':_s('<rect class="b" x="24" y="30" width="112" height="46" rx="4"/><path class="d" d="M32 38h40v30H32z"/><path class="l" d="M32 45h40M32 52h40M32 59h40"/><rect class="d" x="84" y="38" width="30" height="16" rx="2"/><circle class="g" cx="90" cy="64" r="2.6"/><circle class="a" cx="100" cy="64" r="2.6"/><path class="c" d="M122 30V16h8"/><path class="b" d="M18 76h124v8H18z"/>'),
 'cold':_s('<rect class="b" x="36" y="10" width="88" height="80" rx="4"/><rect class="d" x="46" y="18" width="50" height="72" rx="2"/><circle class="g" cx="90" cy="56" r="2.4"/><path class="l" d="M71 32v28M59 39l24 14M83 39L59 53"/><rect class="d" x="102" y="22" width="16" height="12" rx="2"/><path class="w" d="M105 28h10"/>'),
 'chil':_s('<rect class="b" x="18" y="44" width="124" height="34" rx="4"/><path class="d" d="M24 44l6-20h40l6 20zM84 44l6-20h40l6 20z"/><circle class="l" cx="50" cy="34" r="8"/><circle class="l" cx="110" cy="34" r="8"/><path class="l" d="M50 26v16M42 34h16M110 26v16M102 34h16"/><path class="w" d="M18 66H6M18 56H6"/><path class="l" d="M30 54h60M30 62h60"/><circle class="g" cx="128" cy="61" r="2.6"/>'),
 'fire':_s('<path class="d" d="M10 10h140v12H10z"/><path class="b" d="M66 22h28v12H66z"/><path class="l" d="M72 34v14h16V34"/><path class="h" d="M80 50q7 8 0 14-7-6 0-14z"/><path class="w" d="M62 60q-14 8-18 28M98 60q14 8 18 28M80 72v18"/><circle class="g" cx="140" cy="16" r="2.4"/>'),
 'intr':_s('<path class="b" d="M80 8l32 11v24c0 22-14 38-32 47-18-9-32-25-32-47V19z"/><rect class="d" x="66" y="42" width="28" height="22" rx="3"/><path class="c" d="M71 42v-7a9 9 0 0 1 18 0v7"/><circle class="g" cx="80" cy="53" r="3"/>'),
 'cab':_s('<rect class="b" x="38" y="8" width="50" height="84" rx="3"/><path class="d" d="M88 8l30 10v64L88 92z"/><path class="d" d="M44 16h38v14H44zM44 34h38v14H44zM44 52h38v14H44z"/><circle class="g" cx="76" cy="23" r="2"/><circle class="g" cx="76" cy="41" r="2"/><circle class="a" cx="76" cy="59" r="2"/><circle class="r" cx="63" cy="78" r="6"/><path class="w" d="M112 48v8"/>'),
 'rout':_s('<path class="c" d="M56 56V20M104 56V20"/><rect class="b" x="36" y="56" width="88" height="24" rx="4"/><circle class="g" cx="48" cy="68" r="2.4"/><circle class="g" cx="58" cy="68" r="2.4"/><path class="l" d="M84 62h9v9h-9zM100 62h9v9h-9z"/><path class="w" d="M70 38q10-9 20 0M64 30q16-14 32 0"/>'),
 'mill':_s('<path class="b" d="M22 84V34h116v50z"/><path class="d" d="M28 40h104v14H28z"/>'+''.join(f'<path class="c" d="M{36+k*15} 58v18"/><path class="w" d="M{36+k*15} 47v11"/>' for k in range(7))+'<path class="l" d="M22 84h116M22 34l12-16h92l12 16"/><circle class="g" cx="126" cy="26" r="2.4"/>'),
 'rem':_s('<rect class="b" x="14" y="24" width="60" height="42" rx="3"/><rect class="d" x="19" y="29" width="50" height="32" rx="1"/><path class="l" d="M34 74h20M25 38h22M25 46h14"/><path class="w" d="M76 46h26"/><circle class="g" cx="89" cy="46" r="3"/><rect class="b" x="104" y="20" width="40" height="52" rx="4"/><circle class="l" cx="124" cy="40" r="9"/><path class="l" d="M112 60h24"/>'),
})
T,B,S,O,D,F='tower','bank','store','office','dc','plant'
LOC=[(T,'Telecom towers'),(B,'Banks and ATMs'),(S,'Stores'),(O,'Buildings'),(D,'Data centres'),(F,'Factories and mills')]
LN=dict(LOC)
# (id, drawing, name, what it does, what it reads, where, page or '', extra place names from the deck)
G=[('energy','Energy, power and machines',[
 ('energy-monitoring','app','Energy monitoring and management','Shows what each site uses, compares sites, and points to the waste.','Meters, cooling, lighting, solar, generators',[T,O,S,B,F],'energy-sustainability.html',''),
 ('solar','solar','Solar plant monitoring','Compares what the panels should make with what they make, so dust, shade or a wrong angle shows up.','Generation, battery charge, load',[T],'solar-bess-dg.html',''),
 ('mini-grid','grid','Energy control and smart mini grid','Shares the load between solar, battery, grid and generator at a site, and accounts for what each one supplied.','Every source, and the load',[T],'solar-bess-dg.html',''),
 ('battery','batt','Battery and UPS monitoring','Gives each battery a health score, so a weak one is replaced before it fails.','Voltage, impedance, temperature, charge',[D,B,T],'battery-ups.html',''),
 ('ats','ats','ATS monitoring','Shows whether a site is on mains or on generator, and when it changed over.','The automatic transfer switch at the generator',[F],'',''),
 ('tenant-billing','tmeter','Prepaid metering and billing','Meters each tenant and bills them, prepaid or postpaid.','Tenant meters, tariffs, payments',[O],'airport-energy-billing.html','Airports'),
 ('pdu-billing','pdu','PDU monitoring and automatic bills','Reads the power each PDU supplies and prepares the bill from it.','Power distribution units',[D],'',''),
 ('textile','mill','Textile mill and machine monitoring','Shows which machines are running, idle or drifting, and compares one mill with another.','Machines, compressors, chillers, energy, total flow, doffing, peg movement, idle time',[F],'','')]),
('fuel','Generators and fuel',[
 ('diesel','fuel','Diesel monitoring and accounting','Keeps an account of every litre: filled, used, and missing.','Tank level, refills, generator run hours',[T,O],'telecom.html',''),
 ('generators','gen','Generator monitoring and remote control','Status, run hours and service dates for every generator, with start and settings from a distance.','Status, run hours, fuel, grid supply',[T,O,D],'highway-generators.html','Highway tolls')]),
('cooling','Cooling and environment',[
 ('temperature','env','Temperature and humidity monitoring','Keeps rooms inside their limits and alerts when one drifts.','Temperature and humidity in each room',[B,D,O,F],'','R&amp;D labs'),
 ('cold-rooms','cold','Cold room monitoring','Watches the temperature in a cold room day and night.','Cold room temperature',[],'','Cold rooms'),
 ('ac-control','ir','AC and air handler control','Runs cooling to the hours each site keeps, including ACs with no data connection.','Set temperature, run hours, filter pressure',[S,B,O],'retail.html',''),
 ('chillers','chil','Chiller plant monitoring','Shows how hard each chiller is working and flags faults early.','Inlet and outlet temperature, filter pressure, compressor, energy, cooling tower, condenser',[O,F],'','')]),
('safety','Safety and security',[
 ('fire','fire','Fire safety monitoring','Checks smoke, heat and camera readings together before it raises an alarm.','Smoke sensors, thermal cameras, fire panel',[O,S,B,D],'safety-security.html',''),
 ('intrusion','intr','Intrusion and security monitoring','Door, shutter, motion and vibration alerts, each with a picture.','Doors, shutters, motion, vibration, cameras',[O,S,B,T],'safety-security.html',''),
 ('access','bc','Access control','Records who enters and when, and checks it against the camera.','Doors, keypads, locks, attendance',[B,O,D,T],'safety-security.html',''),
 ('video','cam','AI video analytics','Spots objects taken or left, covered faces, crowds and masked cameras.','The CCTV you already have, or our cameras',[B,O,T],'safety-security.html',''),
 ('battery-security','vid','Battery security at telecom sites','Flags a battery that is moved or removed, with before and after pictures.','Cameras in the battery room',[T],'safety-security.html',''),
 ('cabinets','cab','Cabinet control and security','When the cabinet door opens, the camera inside takes a picture.','Door, camera, smoke, water, temperature, humidity, fans, rectifier',[T],'telecom.html','')]),
('remote','Connection and remote service',[
 ('ev-chargers','ev','EV charger monitoring','Shows which chargers are up, and alerts the charger maker by SMS or email when one is not.','Charger status and readings, grid energy, over OCPP, Modbus and MQTT',[],'','EV charging sites'),
 ('routers','rout','Cellular routers','Puts a site online over mobile data, with Wi-Fi as backup.','Mobile data, Wi-Fi, wired ports',[],'products.html#gateways','EV charging sites'),
 ('remote-access','rem','Remote device access','Lets your team open and set up a device at a site without travelling.','Connected devices at every site',[T,B,O],'scale-x.html',''),
 ('oem-service','mob','Digital service for equipment makers','Lets a maker see the units it has installed and plan their service.','The maker’s own equipment, over protocol',[],'','Equipment makers')])]
SITES=[('Bank branches and ATMs','18 points per branch, 16 per ATM','banking.html'),('Telecom tower sites','Fuel, power, cooling and access','telecom.html'),('Multi-site retail','AC that follows store hours','retail.html'),
 ('Buildings, small to large','Every floor on one screen','enterprise-buildings.html'),('Data centres','Halls, power and cooling','data-centres.html'),('Smart racks','16 points in one rack','smart-racks.html'),('Container data centres','15 points in one container','container-data-centres.html'),
 ('Airports','Tenant metering and billing','airport-energy-billing.html'),('Highway tolls','Generators along the route','highway-generators.html'),('Textile mills and plants','Machines, energy and production','#textile')]
BIZ=['Inventory across locations','Automated reporting','Bank management reports','Sales pipeline','Supply chain','Insurance claims','Pension funds','Management dashboards','Forms and approvals']
N=sum(len(g[2]) for g in G)

def _item(i):
    k,a,n,l,r,w,h,x=i
    wh=', '.join(([x] if x else [])+[LN[t] for t in w]);wh=re.sub(r', ([A-Z])(?=[a-z])',lambda m:', '+m.group(1).lower(),wh)
    link=f'<a href="{h}">See more →</a>' if h else f'<a href="contact.html" aria-label="Ask about {n}">Ask about this →</a>'
    return f'<article class="sln-c" id="{k}" data-w="{" ".join(w)}">{A[a]}<div><h4>{n}</h4><p>{l}</p><dl><dt>Reads</dt><dd>{r}</dd><dt>Used at</dt><dd>{wh}</dd></dl>{link}</div></article>'
def solutions():
    tiles=[('env','Temperature','24.5°C'),('solar','Solar plant','3.2 MW'),('fuel','Diesel','86%'),('fire','Fire safety','No alert'),('intr','Security','Secure'),('ats','ATS','On generator')]
    vis='<div class="sln-v"><div>'+''.join(f'<div class="sln-t">{A[a]}<b>{n}</b><span>{v}</span></div>' for a,n,v in tiles)+'</div><em class="sg-note">Sample readings.</em></div>'
    hero=split_hero('','Everything UNiLENZ can watch and run.','Start with one solution or take several. They share the same devices, the same screen and the same team on watch.',vis,
        [(str(N),'solutions for equipment and sites'),(str(len(SITES)),'types of site'),(str(len(BIZ)),'uses for business systems'),('1','screen for all of them')])
    ch='<button type="button" class="on" data-w="" aria-pressed="true">All</button>'+''.join(f'<button type="button" data-w="{k}" aria-pressed="false">{t}</button>' for k,t in LOC)
    grp=''.join(f'<div class="sln-g" id="{k}"><h3>{t}</h3><div class="sln-r">'+''.join(map(_item,it))+'</div></div>' for k,t,it in G)
    lst=(f'<section class="sg-sec sln" data-sln>{head("","Solutions for your equipment.","Pick a type of site to see what is used there.")}<div class="sln-f" role="group" aria-label="Type of site">{ch}</div>'
         f'<p class="sln-n" aria-live="polite"></p>{grp}<!-- PENDING: whether chiller, textile and EV charger monitoring can be called deployed [confirm with Dan]; indoor air quality, in progress or live [confirm] --></section>')
    sites=sec(head('','Solutions for a whole site.','Everything one type of location needs, already put together.'),'<div class="sln-s">'+''.join(
        (f'<a href="{h}"><b>{n}</b><span>{d}</span></a>' if h[0]!='#' else f'<a href="{h}"><b>{n}</b><span>{d}</span></a>') for n,d,h in SITES)+'</div>')
    biz=sec(head('','Solutions for your business systems.'),'<div class="sln-b"><div class="sln-bl">'+''.join(f'<a href="business-systems.html">{x}</a>' for x in BIZ)+'</div><p>UNiLENZ reads your ERP, sales and finance records alongside the equipment, finds what needs attention and starts the next step. <a href="business-systems.html">See business systems →</a></p></div>')
    return hero+lst+sites+biz+cta('Not sure which ones you need?','Tell us what is on your sites and we will suggest where to start.')+\
        nxt([('Products','The devices behind each solution','products.html'),('Platform','How UNiLENZ works','platform.html'),('Service','The 24x7 command centre','command-centre.html')])
