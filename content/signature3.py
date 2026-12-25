# Pages added from the 23 Dec 2026 website brief. Same rules as signature.py and signature2.py:
# copy from the brief or the site only, sample screens labelled, unconfirmed facts left as PENDING comments.
from signature import esc,cta,nxt,split_hero,head
from signature2 import sec

# ================================================================ BUSINESS SYSTEMS
BIZ=['ERP','CRM','HR','Finance','Procurement']
EQP=['Energy meters','Generators','Air conditioning','Cameras','UPS and batteries']
SRC=['ERP','CRM','Helpdesk','Production system','Equipment data']
QS=[('Finance','Why is revenue growing while margins fall?',['ERP']),
    ('Treasury','Where is cash stuck across the group?',['ERP']),
    ('Energy','Why is energy cost per unit rising when production is lower?',['Equipment data']),
    ('Sales','Why are we losing orders with a strong pipeline?',['CRM']),
    ('Procurement','Why do our companies pay different prices for the same material?',['ERP']),
    ('Operations','Which plants are profitable after energy and downtime costs?',['Production system']),
    ('Service','Why are complaints rising when service numbers look healthy?',['Helpdesk']),
    ('Board','What should I report across all group companies?',SRC)]
# (title, copy, PENDING note for the number in the brief, or '')
USES=[('Inventory','Stock across many locations, joined with SAP.','2,000+ locations'),
      ('Automated reporting','Data pulled, reports built and sent without manual work.','100+ reports, from months to days'),
      ('Bank management reports','Performance dashboards and MIS in one place.',''),
      ('Sales pipeline','Pipeline, conversion and revenue in one view.','50%+ lower licence cost'),
      ('Supply chain','Purchase orders, quality, shipments and invoices tracked together.',''),
      ('Insurance claims','Policy, claims and customer data joined.',''),
      ('Pension funds','Subscribers, contributions and demographics.',''),
      ('Management dashboards','One view of operations for leadership.','60% faster decisions'),
      ('Forms and approvals','Web forms, approvals and notifications tied to your systems.','')]

def _bs_visual():
    col=lambda xs,s:''.join(f'<li data-w="{s}">{x}</li>' for x in xs)
    return ('<div class="sx-wire bs-hw" data-wire data-wire-m><svg class="sx-svg" aria-hidden="true"></svg>'
            f'<div class="sx-g sx-l"><h4>Business systems</h4><ul>{col(BIZ,"l")}</ul></div>'
            '<div class="sx-core"><div class="sx-dev"><b>UNiLENZ</b><span>One set of records</span></div></div>'
            f'<div class="sx-g sx-r"><h4>Equipment</h4><ul>{col(EQP,"r")}</ul></div></div>')

def _questions():
    btn=''.join(f'<button type="button" role="tab" aria-selected="{"true" if n==0 else "false"}" data-q="{n}"{" class=on" if n==0 else ""}>'
                f'<i>{who}</i><b>{q}</b></button>' for n,(who,q,s) in enumerate(QS))
    pan=''
    for n,(who,q,s) in enumerate(QS):
        chips=''.join(f'<span{" class=on" if x in s else ""}>{x}</span>' for x in SRC)
        pan+=(f'<div class="bq-p{" on" if n==0 else ""}" data-q="{n}" role="tabpanel"><span class="bq-who">Asked by {who.lower() if who!="Board" else "the board"}</span>'
              f'<h3>{q}</h3><h4>Where the answer comes from</h4><div class="bq-src">{chips}</div></div>')
    return ('<div class="bq reveal" data-bq><div class="bq-l" role="tablist" aria-label="Example questions">'+btn+'</div>'
            f'<div class="bq-r">{pan}<em class="sg-note">Example questions</em></div></div>')

def _uses():
    it=''
    for n,(a,b,num) in enumerate(USES):
        c=f'<!-- PENDING: {num} [confirm with Dan] -->' if num else ''
        it+=f'<div><i>{n+1:02d}</i><b>{a}</b><span>{b}</span>{c}</div>'
    return '<!-- PENDING: which of these use cases are live, and their numbers [confirm with Dan] --><div class="sg-tiles c3 reveal">'+it+'</div>'

def _steps():
    S=[('Read','UNiLENZ reads the records your teams already keep.',['Invoices','Orders','Contracts','Tickets','Tax dates']),
       ('Find','It looks for exceptions and for deadlines that are coming up.',['Exceptions','Upcoming deadlines']),
       ('Act','It starts the next step in the system where the work happens.',['Raise an invoice','Create a purchase order','Send an approval request','Send a compliance alert','Assign a ticket'])]
    return ('<div class="stp bstp reveal" data-stp><div class="stp-n">'+''.join(f'<button{" class=on" if n==0 else ""} data-s="{n}"><i>{n+1:02d}</i>{a}</button>' for n,(a,*_) in enumerate(S))+'</div><div class="stp-ps">'+
            ''.join(f'<div class="stp-p{" on" if n==0 else ""}" data-s="{n}"><h3>{a}</h3><p>{b}</p><div class="chips2">'+''.join(f'<span>{t}</span>' for t in tg)+'</div></div>' for n,(a,b,tg) in enumerate(S))+
            '</div><div class="stp-bar"><i></i></div></div>')

def _canvas():
    # blocks: (x, y, title, line)
    B=[(20,30,'Source','ERP: invoices and orders'),(20,190,'Source','Meter readings'),
       (300,110,'Join','Match records by location'),(560,30,'Rule','When a condition is met'),
       (560,190,'Action','Raise a request or ticket'),(820,110,'App','Dashboard and forms')]
    W,H=200,84
    blk=''.join(f'<g class="bcv-b" transform="translate({x} {y})"><rect width="{W}" height="{H}" rx="8"/><text x="16" y="30" class="bcv-t">{t}</text><text x="16" y="56" class="bcv-l">{l}</text></g>' for x,y,t,l in B)
    c=lambda a,b:(B[a][0]+W,B[a][1]+H/2,B[b][0],B[b][1]+H/2)
    L=[c(0,2),c(1,2),c(2,3),c(2,4),c(3,5),c(4,5)]
    lines=''.join(f'<path d="M{x1},{y1} C{(x1+x2)/2},{y1} {(x1+x2)/2},{y2} {x2},{y2}"/>' for x1,y1,x2,y2 in L)
    ports=''.join(f'<circle cx="{x1}" cy="{y1}" r="4"/><circle cx="{x2}" cy="{y2}" r="4"/>' for x1,y1,x2,y2 in L)
    # upright version for phones
    V=[(10,10),(210,10),(110,140),(10,270),(210,270),(110,400)];VW,VH=180,84
    vblk=''.join(f'<g class="bcv-b" transform="translate({x} {y})"><rect width="{VW}" height="{VH}" rx="8"/><text x="14" y="30" class="bcv-t">{t}</text><text x="14" y="58" class="bcv-l bcv-ls">{l}</text></g>' for (x,y),(_,_,t,l) in zip(V,B))
    vc=lambda a,b:(V[a][0]+VW/2,V[a][1]+VH,V[b][0]+VW/2,V[b][1])
    VL=[vc(0,2),vc(1,2),vc(2,3),vc(2,4),vc(3,5),vc(4,5)]
    vlines=''.join(f'<path d="M{x1},{y1} C{x1},{(y1+y2)/2} {x2},{(y1+y2)/2} {x2},{y2}"/>' for x1,y1,x2,y2 in VL)
    vports=''.join(f'<circle cx="{x1}" cy="{y1}" r="4"/><circle cx="{x2}" cy="{y2}" r="4"/>' for x1,y1,x2,y2 in VL)
    lab='An illustrative ScaleData canvas: two sources joined, a rule and an action, feeding an app'
    return ('<div class="bcv reveal"><div class="bcv-h"><b>ScaleData canvas</b><span>Illustrative</span></div>'
            f'<svg class="bcv-wide" viewBox="0 0 1040 304" role="img" aria-label="{lab}"><g class="bcv-w">{lines}</g><g class="bcv-p">{ports}</g>{blk}</svg>'
            f'<svg class="bcv-tall" viewBox="0 0 400 494" role="img" aria-label="{lab}"><g class="bcv-w">{vlines}</g><g class="bcv-p">{vports}</g>{vblk}</svg></div>')

def _band():
    S=[('Meter','Each tenant’s own reading'),('Tariff','From the airport’s ERP'),('Invoice','Calculated and generated'),('Payment','Balance and dues tracked'),('Power supply','Continues, or is cut with approval')]
    it=''.join(f'<div><i>{n+1:02d}</i><b>{a}</b><span>{b}</span></div>' for n,(a,b) in enumerate(S))
    return (f'<a class="bs-band reveal" href="airport-energy-billing.html"><div class="bs-bh"><h3>Airport tenant billing</h3>'
            '<p>One workflow that starts at an electricity meter and ends in the airport’s accounts.</p><span>See the airport workflow →</span></div>'
            f'<div class="bs-bs">{it}</div></a>')

def business():
    hero=split_hero('','Connect your ERP, sales and finance systems to what happens at every location.',
        'UNiLENZ reads your business systems and your equipment together, so a question about cost, stock or cash gets one answer.',
        _bs_visual(),
        [('ERP','finance, stock and orders'),('CRM','pipeline and customers'),('Helpdesk','tickets and service'),('Equipment','meters, sensors and cameras')])
    q=sec(head('','Questions it answers.','Pick a question to see which systems the answer is built from.'),_questions())
    u=sec(head('','What teams use it for.'),_uses())
    s=sec(head('','From a problem to an action.','The same three steps, whatever the system.'),_steps())
    b=sec(head('','How it is built.','ScaleData connects the sources, joins the records and sets the rules. The app is then built on a visual canvas.')+
          '<p class="bs-more reveal"><a href="scaledata.html">More about ScaleData →</a></p>',_canvas())
    w=sec(head('','See it in one workflow.'),_band())
    return hero+q+u+s+b+w+cta('Bring us one report your team still builds by hand.','We will show you which systems it draws on and how UNiLENZ would build it.')+\
        nxt([('Use case','Prepaid &amp; postpaid energy at airports','airport-energy-billing.html'),('Platform','ScaleData, the data platform','scaledata.html'),('Platform','How UNiLENZ works','platform.html')])

# ---- home page block (index.html, between BIZHOME markers)
def biz_home():
    """One screen: a row per location, a column per system. Values are illustrative and labelled so."""
    cols=['Energy','Cooling','Backup power','Fire and access','Stock','Service','Finance']
    rows=[('Store 112','Pune',['!22% above usual','!AC unit 2 needs service','Battery 96%','Normal','Filter in stock','!Technician booked','Bill matched']),
     ('Branch 0412','Mumbai',['Normal','24 °C','Battery 98%','Normal','Up to date','No open tickets','Bill matched']),
     ('Hospital C','Chennai',['Normal','Chiller normal','Generator ready','!Door 3 left open','Up to date','1 open ticket','Bill matched']),
     ('Tower 1460','Jaipur',['Normal','27 °C','!Battery 41%','Normal','Battery on order','!Technician booked','Fuel bill matched'])]
    def cell(i,v):
        w=v[0]=='!'
        return f'<td data-l="{cols[i]}"{' class="w"' if w else ''}><span>{v.lstrip("!")}</span></td>'
    body=''.join(f'<tr{' class="hi"' if k==0 else ''}><th scope="row">{n}<small>{c}</small></th>{"".join(cell(i,v) for i,v in enumerate(vs))}</tr>' for k,(n,c,vs) in enumerate(rows))
    return f'''<div class="cvw"><div class="bsh-h"><div><h2>A consolidated view of all your systems.</h2><p>Energy, cooling, security, stock, service and finance for every location, on one screen.</p></div><a class="bsh-a" href="business-systems.html">See business systems →</a></div>
  <div class="cvw-s"><div class="cvw-t"><b>All locations</b><span>Sample screen. Illustrative data.</span></div>
  <table><thead><tr><td></td><th colspan="4" scope="colgroup">Equipment</th><th colspan="3" scope="colgroup">Business systems</th></tr><tr><th scope="col">Location</th>{"".join(f'<th scope="col">{c}</th>' for c in cols)}</tr></thead><tbody>{body}</tbody></table>
  <p class="cvw-n"><b>Store 112 is using more power than usual.</b> The same row shows the cause and what is being done: an AC unit needs service, the filter is in stock and a technician is booked.</p></div></div>'''
