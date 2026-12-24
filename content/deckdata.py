# Product and solution detail for the stand-alone pages, taken from the 6th Energy introduction deck (v23.0 / v24.0).
# Partner-specific slides (Schneider partnership, EcoStruxure, competitor table) are deliberately not used.
# Each block: ('feat', features, benefits) | ('cover', title, intro, [(name, line)]) | ('groups', title, intro, [(name, line, [tags])])
#             ('flow', title, intro, [(step, name, line, [tags], status)]) | ('case', title, question, data, intel, actions, outcomes)
#             ('stats', title, [(value, label)]) | ('grid', title, intro, [(name, line)])

ARCH=('groups','End-to-end, from device to decision','Three layers, one architecture. Each one is ours, so data never gets lost between vendors.',[
  ('Devices &amp; sensors','Collect data from everything, everywhere.',['Site &amp; environmental sensors','Power &amp; electrical','Energy storage','Cameras','Meters','Controllers']),
  ('SCALE X edge','Local processing, 140+ protocols and real-time actions at the site.',['Local control','Protocol integration','Secure acquisition','Works offline']),
  ('ScaleData platform','Ingest, process and add context, on private cloud, public cloud or on-premises.',['Secure ingestion','Stream analytics','Rules &amp; context','Role-based access']),
  ('Applications &amp; intelligence','Turn data into alerts, insights and actions.',['Alarms','Dashboards','Live images &amp; video analytics','Predictive analytics','Recommended actions','Web &amp; mobile app'])])

D={
'platform.html':[
  ('cols','One platform, two worlds','UNiLENZ connects enterprise IT and physical infrastructure, then turns the unified data into decisions and action.',[
    ('Enterprise IT','Business applications and functions','',[('Finance','ERP, financial planning, costing'),('Sales','CRM, orders, revenue'),('HR','People and workforce planning'),
      ('Procurement','Vendors, contracts, spend'),('Operations','Process, projects, performance'),('IT &amp; helpdesk','Service management and assets'),('Documents','Policies, compliance, knowledge')]),
    ('The core','What sits in the middle','core',[('ScaleData','Unified data platform for enterprise IT and physical infrastructure'),('Tryxi','AI intelligence engine, in development'),('SCALE X','Intelligent edge for the physical world'),
      ('Devices','Sensors, cameras, meters, controllers')]),
    ('Physical infrastructure','Assets, sites and operations','',[('Buildings','BMS, facilities, space'),('Data centres','Power, cooling, capacity, uptime'),('Manufacturing','Equipment, production, OEE'),
      ('Energy &amp; utilities','Generation, distribution, renewables'),('Airports &amp; transport','Terminals, baggage, runways, rail'),('Warehouses','Inventory, fleet, cold chain'),('Multi-site operations','Plants, branches, offices, remote sites')])]),
  ('flow','Intent-to-Intelligence','Start from the business need, not the technology. An intelligent, executable solution without traditional development.',[
    ('01','Define','The business problem or the outcome you want.',[],''),('02','Connect','The enterprise and infrastructure data that matters.',[],''),
    ('03','Configure','Applications, intelligence, rules and workflows.',[],''),('04','Execute','Measurable business outcomes.',[],'')]),
  ('cols','The old way, and the new way','',[
    ('The old way','Technology-led, bottom-up','bad',[('Siloed devices','Infrastructure that operates independently'),('Data silos','Data not integrated or trusted'),('Too many applications','BMS, DCIM, EMS and unused features'),('Reports first','Outcomes come last')]),
    ('The new way','Business-led, outcome-driven','good',[('Outcomes and KPIs first','The business decides what matters'),('Unified intelligence','Analytics, AI, business rules and workflows together'),('Enterprise systems connected','ERP, CRM, finance, billing'),('Enterprise and physical systems unified','Sensors, meters, controllers, infrastructure')])]),
  ('grid','Six core capabilities','',[('Data ingestion &amp; integration','Structured, unstructured and real-time data.'),('Contextualisation','Business, operational and asset context.'),
    ('AI &amp; analytics','Predict, optimise and recommend.'),('Application development','Apps, workflows and experiences without traditional coding.'),
    ('Workflow automation','Orchestrated across enterprise and physical systems.'),('Governance &amp; security','Trusted, compliant, role-based access.')]),
  ARCH,
  ('grid','Edge to cloud, on our own hardware','Proprietary devices, multi-protocol connectivity and real-time intelligence.',[('Sensors','20+ types.'),('Cameras','8 types, including thermal.'),
    ('Meters','Power quality.'),('Gateways','7 variants.'),('SCALE X','Intelligent edge, 1U.'),('Connectivity','Wi-Fi, 4G/5G, Ethernet, LoRa, Bluetooth.')]),
  ('groups','Applications we build and unify','Switch them on as you need them. They share one dashboard, one mobile app and one data platform.',[
    ('Buildings &amp; facilities','',['BMS','IWMS','Lighting controls','Water &amp; utility','Asset management','Ticketing &amp; service']),
    ('Energy &amp; power','',['EMS','Power quality','Solar','BESS','DG monitoring','EV charging','LV panel','ESG']),
    ('Critical infrastructure','',['DCIM','HVAC &amp; cooling AI','Battery health','Predictive maintenance']),
    ('Safety &amp; security','',['Fire &amp; life safety','Access control','CCTV &amp; video analytics','Thermal cameras'])]),
  ('cols','Brownfield or greenfield','',[
    ('Brownfield','Make what you already have intelligent','good',[('Legacy and new systems','Connected together'),('No rip-and-replace','Keep existing equipment'),('Multi-vendor, multi-protocol','Any OEM'),('Rapid deployment','Measurable outcomes early')]),
    ('Greenfield','Intelligent from day one','good',[('Integrated design and deployment','Planned in from the start'),('Edge, sensors and applications','6th Energy and partner OEM devices'),('Scales across sites and regions','One architecture everywhere'),('Future-ready','For AI and sustainability goals')])]),
  ('grid','Why UNiLENZ','',[('22 years of domain expertise','Physical infrastructure and enterprise operations, proven at large enterprises.'),
    ('One vendor-neutral platform','140+ protocols and multiple OEMs, with no dependency on a single vendor.'),
    ('Your data, your IP, your control','Cloud, on-premises or your own cloud. No mandatory third-party cloud.'),
    ('Lower technology costs','One platform across use cases replaces point solutions and integration work.'),
    ('Any segment, any site','Start with one function, asset or site, and expand at your pace.'),
    ('Enterprise-grade security','Role-based access, audit trails, deployed in BFSI and government.')])],
'scale-x.html':[
  ('feat',[('Local processing &amp; control','Decisions run at the site, so a lost connection does not stop control.'),
           ('140+ protocols','BACnet, Modbus, OPC UA, SNMP, MQTT and more. Legacy and new equipment join without rip-and-replace.'),
           ('Secure data acquisition','Readings are collected and sent securely to ScaleData.'),
           ('Real-time actions at the edge','Commands and automations execute on site, in real time.'),
           ('Any connection','Wi-Fi, cellular, LoRa and Ethernet.')],
          [('Vendor-neutral','Works with any OEM and any existing system.'),('Brownfield and greenfield','Retrofit old sites or design new ones around it.'),
           ('Fewer site visits','Diagnose and act remotely.'),('Engineered in India','Proven in mission-critical sites in 18 countries.')]),
  ('groups','What SCALE X connects','Everything on a typical site, through one gateway.',[
    ('Site &amp; environment','Monitor critical environmental conditions.',['Primary utility','Backup genset','Diesel tank','Switchgear &amp; distribution','Temperature','Humidity','Smoke','Intrusion']),
    ('Power &amp; electrical','Capture power, energy and operational data.',['UPS','PDU','Remote power panel','Rack power strip','Images &amp; video','Chiller','Precision AC','Solar plant']),
    ('Energy storage &amp; power systems','Keep backup power reliable and sustainable.',['Lead-acid battery','Lithium-ion battery','Rectifier','AHU','Cabinet','Coolant distribution unit'])])],
'scaledata.html':[
  ('feat',[('Secure data ingestion &amp; storage','Readings from machines and business systems, in any format.'),
           ('Real-time processing','Stream analytics on live data.'),
           ('Rules and contextual intelligence','Every value tagged with its site, asset and business hours.'),
           ('Role-based access &amp; security','Audit trails and governance suited to regulated industries.'),
           ('Deploy your way','Private cloud, public cloud or on-premises.')],
          [('One source of truth','Energy, operations and ESG from the same trusted data.'),('Works across every site','All entities and geographies in one place.'),
           ('Real-time and historical','Live readings with full history behind them.'),('You own your data','No mandatory third-party cloud.')]),
  ('groups','What it brings together','Infrastructure, enterprise and unstructured data on one foundation.',[
    ('Physical infrastructure','',['Meters','Sensors','BMS','EMS','HVAC','DG','Solar','BESS']),
    ('Enterprise systems','',['ERP','CRM','HR','Finance','Procurement','Facilities']),
    ('Unstructured data','',['Utility bills','Contracts','Reports','Images','Documents'])]),
  ('flow','From unified data to unified intelligence','A progressive journey, with value at every stage.',[
    ('01','Unify data','One trusted foundation across IT, physical infrastructure, functions and locations.',['Connect','Standardise','Govern','Reconcile'],''),
    ('02','Business intelligence &amp; outcomes','Define the business requirement; configure apps, dashboards, rules and workflows. Value even without AI.',['Dashboards','KPI tracking','Exception alerts','Workflows'],''),
    ('03','AI and natural language','Ask what is driving a cost or which plant is at risk. Explain, predict and recommend.',['Explain','Predict','Recommend','Simulate'],'Tryxi, in development'),
    ('04','Collaborate, decide, execute','Alerts, approvals, tasks and discussions in one mobile app.',['Approvals','Tasks','Alerts','Integrations'],'')])],
'energy-sustainability.html':[
  ('flow','Monitor, analyse, optimise, report. Every day, not once a year.','Why rely on periodic energy audits when you can monitor and optimise 24x7?',[
    ('01','Monitor','24x7 real-time data from every energy source and system.',['Grid','Solar','BESS','DG','HVAC','Chillers','Lighting','Meters'],''),
    ('02','Analyse','Find inefficiencies, trends, anomalies and opportunities.',['Usage &amp; trends','Anomaly detection','Benchmarking','Emissions'],''),
    ('03','Optimise','Rules, recommendations and automated controls cut consumption and cost.',['Demand management','Solar-BESS-DG','HVAC &amp; lighting','Tariff optimisation'],''),
    ('04','Report','Automated ESG reporting with audit-ready, accurate data.',['Scope 1, 2 &amp; 3','ESG disclosures','Multi-entity','Audit-ready reports'],'')]),
  ('grid','What changes','',[('Lower energy costs','Optimise consumption and reduce peak demand.'),('Lower emissions','Track, reduce and report Scope 1, 2 and 3.'),
    ('Higher resource efficiency','Better use of electricity, fuel, water and assets.'),('Automated ESG reporting','Audit-ready, compliant and investor-ready.'),
    ('Group-wide visibility','Across entities, sites and geographies.')])],
'buildings-data-centres.html':[
  ('feat',[('24x7 real-time monitoring','Temperature, humidity, energy, door access, DG and fuel, UPS and battery, water ingress and HVAC. PUE and carbon footprint tracked.'),
           ('Smoke detection','Early detection and instant alerts as part of the fire alarm system.'),
           ('Access control, CCTV and motion detection','Safety and security on the same screen.'),
           ('Reports and predictive maintenance','Energy audit reports, uptime analysis and predictive maintenance insights.'),
           ('Next-gen command and control','Run it all through ScaleData, and build more operations apps on top.')],
          [('Less unexpected downtime','Predictive alerts before a fault stops the site.'),('Cost-efficient operation','Power usage tracked continuously.'),
           ('One data layer','Data from every silo in one place.'),('Multi-site management','Centralised control across every location.')]),
  ('grid','Applications you can switch on','',[('BMS','Building management.'),('DCIM','Data centre infrastructure management.'),('EMS','Energy management.'),
    ('HVAC &amp; cooling AI','Cooling that adjusts to load.'),('Battery health','VRLA and lithium-ion.'),('Power quality','Sags, swells and harmonics.'),
    ('Water ingress','Leaks and flooding.'),('PUE &amp; carbon','Efficiency and footprint.')])],
'safety-security.html':[
  ('feat',[('AI on your CCTV','Enhance camera monitoring with AI and watch many applications without manual intervention.'),
           ('Where it runs','Diesel generators, bank vaults, bank branches, ATM vestibules and off-site ATM rooms.'),
           ('Fire and life safety','Smoke, heat and camera signals fused, so only confirmed risks raise an alarm.'),
           ('Access and intrusion','Door, shutter, motion and panic signals linked to the same incident.')],
          [('Object removal and addition','Something taken or left behind is flagged.'),('Face cover detection','Masked faces at sensitive points.'),
           ('Armed-hours alerts','Unauthorised access or a door opened while the site is armed.'),('Crowd and people detection','Unusual presence in a zone.'),
           ('Camera tampering','Masking or a changed camera angle.')]),
  ('case2','Tested: a battery removed during armed hours','No object should leave the electrical room while it is armed. We tested this at our own office: a battery was removed from a rack, and in a second test the rack itself was moved.',
    'Edge AI on the camera detected both changes. The before and after images were stitched together and sent to the command centre, so the engineer could see exactly what was removed or moved.'),
  ('flow','From thermal images to intervention','Thermal imaging finds hotspots. Fusing it with electrical, mechanical and operational data tells you what they mean.',[
    ('01','Detect','Thermal image and hotspot detection.',['Hotspots'],'Available now'),
    ('02','Correlate','Combine thermal, electrical and operational data.',['Current','Voltage','Vibration','Usage'],'Next phase'),
    ('03','Predict','Identify potential failure conditions.',['Asset health','Remaining life'],'To be validated'),
    ('04','Act','Recommend or start corrective actions.',['Workflows','Automated intervention'],'Future')])],
'banking.html':[
  ('cover','What we monitor in a branch','Energy, environment, HVAC, safety, security and assets, on one platform.',[
    ('Energy monitoring','Track and optimise energy use.'),('Humidity','Indoor air quality.'),('HVAC control','Automate and optimise HVAC.'),
    ('Temperature','Ambient temperature.'),('Shutter sensor','Shutter status.'),('Door sensor','Door open and close.'),
    ('Signage control','Digital signage and messaging.'),('Panic switch','Emergency alert.'),('Intrusion','Unauthorised access.'),
    ('Third-party devices','Integrate existing systems.'),('Cameras','Video surveillance and analytics.'),('Surveillance monitoring','Live video and analytics.'),
    ('Two-way audio','Instant communication.'),('3-in-1 vibration sensor','Health of ACs, pumps and gensets.'),('Motion sensor','Occupancy and movement.'),
    ('UPS, battery and generator','Power availability and health.'),('Smoke sensor','Early smoke detection.'),('Attendance keypad','Access control and attendance.')]),
  ('cover','What we monitor at an ATM','Every component of the ATM location, watched and controllable remotely.',[
    ('Smoke sensor','Early detection and alerting.'),('Two-way audio','Live talk-down and announcements.'),('Camera','Surveillance and recording.'),
    ('Removal sensor','Tampering or unauthorised removal.'),('Attendance keypad','Access logs and authentication.'),('Panic switch','Instant emergency alert.'),
    ('Reboot switch','Remote restart of connected devices.'),('Water ingress','Leaks and flooding.'),('3-in-1 vibration','Vibration, tilt and shock.'),
    ('Motion sensor','Movement and activity.'),('Siren / hooter','Deterrence and audio alerts.'),('Signage control','Remote control of LED signage.'),
    ('Door sensor','Door open and close.'),('Energy monitoring','Consumption and anomalies.'),('UPS monitoring','UPS health, battery and alarms.'),
    ('Temperature and humidity','Levels and trends.')])],
'data-centres.html':[
  ('cover','Data centres, MSCs and exchanges','Energy, environment, cooling, fire safety, intrusion, security and assets.',[
    ('DG controller for legacy gensets',''),('Smart DG integration',''),('Fuel sensor',''),('AC energy meter for legacy DG',''),('3-phase AC energy meter',''),
    ('Distribution panel integration',''),('HVAC and AHU integration',''),('Li-ion controller integration',''),('BHMS',''),('DC energy meter',''),
    ('UPS integration',''),('Temperature and humidity',''),('Water ingress',''),('Smoke sensors',''),('Surveillance cameras',''),
    ('Door access and touch keypads',''),('Attendance keypad',''),('Smart cabinets over protocol',''),('Any protocol-based smart device','')]),
  ('cover','Container data centres','Every system, device and environment in the container.',[
    ('PDU monitoring','Power distribution and load.'),('Temperature and humidity','Optimal environment.'),('Fire and smoke','Early detection and alerts.'),
    ('Cameras','Three or four, inside and outside.'),('Aircon control','Precision cooling.'),('Fan control','Speed and performance.'),
    ('Hidden camera','Discreet added security.'),('Water ingress','Leaks and flooding.'),('Door open / close','Status in real time.'),
    ('Access control','Secure entry.'),('Local recording (NVR)','On-site video storage.'),('Battery health','VRLA and Li-ion, voltage and life.'),
    ('UPS monitoring','Status, load and alarms.'),('Energy and PUE','Usage and PUE insights.'),('DG / diesel','Fuel, runtime and performance.')]),
  ('cover','Smart racks','Every rack, device, environment and service.',[
    ('PDU and energy','Over protocol.'),('UPS','Over protocol.'),('Battery health','Over protocol.'),('Bluetooth lock','With the mobile app.'),
    ('Air-conditioner control','Over protocol.'),('Fire suppression','Through relay.'),('Fire and smoke',''),('Temperature and humidity',''),
    ('External IP camera',''),('Rack monitoring in the app',''),('SNMP agent',''),('Modbus/TCP agent',''),('REST API',''),('BMS integration',''),
    ('Broadband / 4G',''),('Coolant distribution unit','')])],
'retail.html':[
  ('case','Retail store energy management','How can we cut energy costs across our stores without hurting comfort or customer experience?',
    ['HVAC and lighting','Energy meters','Occupancy','Store operations','Sales','Weather','Facility tickets'],
    ['Analyse consumption by store, zone and equipment','Correlate with occupancy, sales, weather and opening hours','Spot inefficient patterns and setpoint drift','Predict demand and recommend schedules'],
    ['Adjust HVAC and lighting schedules and setpoints automatically','Turn off non-critical equipment at low occupancy','Raise alerts and work orders for abnormal consumption','Give store managers clear recommendations'],
    [('15–25%','lower energy cost'),('Better','store comfort'),('Central','multi-site control'),('Lower','carbon footprint')]),
  ('cover','What we monitor in a store','Energy, environment, HVAC, safety, security and assets.',[
    ('Energy monitoring',''),('HVAC control',''),('Temperature and humidity',''),('Door and shutter sensors',''),('Motion and occupancy',''),
    ('Smoke sensor',''),('Intrusion',''),('Cameras and analytics',''),('Signage control',''),('UPS, battery and generator',''),('3-in-1 vibration',''),('Third-party devices','')])],
'telecom.html':[
  ('cover','What we monitor at a tower site','Energy, power, battery, HVAC, fuel, security and remote site management.',[
    ('HVAC control','Monitor and control temperature and cooling remotely.'),('Generator monitoring','Performance, runtime and alarm status.'),
    ('Fuel tank monitoring','Fuel level, leakage and refills.'),('Access control','Secure entry with activity logs.'),
    ('Power and battery','Power inputs, battery health, backup status and alarms.'),('Cameras and intrusion alerts','Video analytics and intrusion detection.'),
    ('Energy monitoring','Real-time site energy consumption.')]),
  ('grid','What changes','',[('Centralised visibility','One platform for every site, device and system.'),('Real-time alerts','Faster response and resolution.'),
    ('Operational efficiency','Higher uptime, fewer manual checks.'),('Energy and cost savings','Lower energy use and operating cost.'),
    ('Secure and compliant','Audit trails and compliance support.')])],
'enterprise-buildings.html':[
  ('feat',[('24x7 real-time monitoring','HVAC, lighting, energy meters, environment, fire and safety, and CCTV.'),
           ('Temperature, humidity and water ingress','Ambient conditions and leaks, all the time.'),
           ('Security integration','Fire alarms and access control on the same platform.'),
           ('Reports and predictive analytics','Insights from an AI/ML engine.'),
           ('Next-gen command and control','Through ScaleData, with more operations apps on top.')],
          [('Optimised power usage','Across every building system.'),('Ideal indoor environment','Comfort and security maintained.'),
           ('Early fault detection','Less downtime.'),('Centralised monitoring','Full visibility and control.'),
           ('One data layer','Data from every silo in one place.'),('Multi-site management','Every building, one view.')])],
'solar-bess-dg.html':[
  ('feat',[('Real-time monitoring','Solar generation, battery charge and discharge, and load.'),
           ('Smart load balancing','Spread load between grid, solar and other sources at the site.'),
           ('Theoretical vs actual generation','Find losses from shading, dust or panel angle.'),
           ('Energy accounting','Generation against consumption, source by source.')],
          [('Lower OPEX','Energy sources cycled intelligently.'),('Lower carbon footprint','Renewables used first.'),
           ('Remote visibility','Generation and site status on dashboards and alerts.'),('Better decisions','Actionable insights and history.')]),
  ('case','Solar, BESS and DG optimisation','How can we minimise total energy cost while keeping every site reliable and sustainable?',
    ['Energy meters','Solar and BESS','DG and UPS','Weather','Tariffs','Production / load','Maintenance'],
    ['Predict demand and generation from history and live data','Optimise BESS charging and DG operation','Factor in tariffs, fuel cost, reliability and emission targets','Spot anomalies and underperforming equipment'],
    ['Schedule BESS charging and discharging automatically','Start and stop DGs on load, tariff and fuel cost','Adjust setpoints and send commands to controllers','Raise work orders for underperforming assets'],
    [('15–30%','lower energy cost'),('20–40%','lower DG runtime'),('&gt;99.5%','power availability'),('20–40%','lower emissions')])],
'airport-energy-billing.html':[
  ('feat',[('One stop solution','The entire metering and billing workflow.'),
           ('Remote load cut-off','Based on balance logic or a grace period.'),
           ('Remote reinstatement','Power restored once dues are paid or a minimum balance is kept.'),
           ('Tenant energy distribution','Energy accounted for, tenant by tenant.'),
           ('Dedicated cut-off meter','For every tenant.'),
           ('All submeters on one platform','Existing airport submeters integrated alongside ours.')],
          [('Tenant consumption monitoring','Live, per tenant.'),('Energy reconciliation','Supply matched against billing.'),
           ('Prepaid and postpaid billing','Both models supported.'),('Holiday rules','Configured for prepaid monitoring.')]),
  ('grid','How it runs','',[('Real-time monitoring',''),('Tenant-wise allocation',''),('Prepaid and postpaid billing',''),
    ('Remote cut-off and reconnection',''),('Reconciliation and reporting',''),('Holiday and grace periods','')])],
'highway-generators.html':[
  ('feat',[('One platform for scattered DGs','Standalone generators spread across a wide geography.'),
           ('24x7 status','Every DG, all the time.'),('Remote control and configuration','For every generator, from one place.'),
           ('Usage and grid insights','Usage patterns and grid availability statistics.'),
           ('Non-operational DGs found automatically','No manual checks needed.')],
          [('Predictive fuel-fill dates','From consumption patterns.'),('Predictive maintenance','Alerts based on run hours.'),
           ('Pilferage alerts','Potential fuel theft identified and escalated.'),('Prepaid and postpaid billing','Accurate tenant settlements.'),
           ('Remote cut-off and reinstatement','Based on account balance.')])],
'battery-ups.html':[
  ('feat',[('Battery health and alerts','Across every UPS, 24x7: campus, enterprise or multi-site.'),
           ('Voltage, impedance and temperature','Measured at the negative lead of each battery.'),
           ('Wireless battery sensors','Non-intrusive, neat installation.'),
           ('Cloud, on-premises or edge','Deploy the way your IT team prefers.'),
           ('Audit reports and insights','Energy audits, uptime analysis and predictive maintenance.')],
          [('Proactive maintenance','Fewer unexpected failures.'),('Deferred capex','Batteries replaced when needed, not by calendar.'),
           ('UPS and battery uptime','Backed by real-time data.'),('Longer battery life','Predictive maintenance.'),
           ('Full battery health score','From cycle count, depth of discharge, current, SoC, impedance, voltage and temperature.')]),
  ('grid','What every battery reports','',[('Voltage',''),('Internal impedance',''),('Temperature',''),('State of charge',''),('Charge / discharge current',''),('Cycle count','')])],
'about.html':[
  ('stats','6th Energy in numbers',[('22+','years of domain expertise'),('15+','years in mission-critical operations'),('400+','end customers'),('18','countries, 4 continents'),('24x7','command centre')]),
  ('grid','What we are built on','',[('Full-stack technology ownership','Proprietary hardware, firmware, edge intelligence, software and analytics.'),('UNiLENZ','Unifying enterprise IT and physical infrastructure through ScaleData and Tryxi (in development).'),('SCALE X intelligent edge','Local intelligence, multi-protocol connectivity and physical-world integration.'),('Managed operations at scale','A 24x7 command centre, governed actions and continuous optimisation.'),('Vendor-neutral','Hardware-agnostic, integrates with any OEM.'),('Engineered in India','Proven in mission-critical environments, ready for the world.')])],
'command-centre.html':[
  ('stats','Impact at a glance',[('24x7','continuous monitoring'),('&lt;1 min','average alert acknowledgement'),('30–50%','faster resolution'),
    ('10–20%','lower operating cost'),('99%+','infrastructure uptime')]),
  ('grid','How the command centre creates value','',[('Always-on visibility','Every site and asset watched in real time.'),
    ('Faster incident response','Intelligent alerts and runbooks for rapid triage.'),('Higher uptime','Failures caught before they hit operations.'),
    ('Operational efficiency','Remote diagnostics and automation cut site visits.'),('Lower operating cost','Energy optimisation and proactive maintenance.'),
    ('Risk and compliance','Continuous monitoring with audit trails.'),('Better customer experience','Sites that keep working for your customers.'),
    ('Sustainability','Energy insights and ESG reporting.'),('Scales with you','A managed model that grows with your sites.')])],
}
