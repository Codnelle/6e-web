L=open('frames.html').read().split('\n')
def wrap(n,attrs,end=None):
    end=end or n
    L[n-1]='<g '+attrs+'>'+L[n-1]; L[end-1]=L[end-1]+'</g>'
# S1
wrap(29,'data-in="0.6"',32); wrap(33,'data-in="1.0"',41); wrap(43,'data-in="1.6"'); wrap(45,'data-in="2.0"')
L[47]=L[47].replace('class="pill"','class="pill" data-in="0.2"')
for i,t in zip([48,49,50],['2.8','3.4','3.8']): L[i]=L[i].replace('class="card"','class="card" data-in="%s"'%t)
L[19]=L[19].replace('<svg ','<svg id="pan1" ')
# S2
for n,t in [(65,.6),(67,.9),(74,1.6),(75,1.8),(77,2.1)]: wrap(n,'data-in="%s"'%t)
wrap(69,'data-in="1.2"',72)
L[78]=L[78].replace('<path ','<path id="rope" ')
for n,t in zip(range(82,88),[3.2,3.6,4.0,4.4,4.8,5.2]): wrap(n,'data-in="%s"'%t)
# S3
L[109]=L[109].replace('class="card"','class="card" data-in="1.0"')
L[111]=L[111].replace('31°C <span','<span id="temp">23</span>°C <span id="tfrom" ')
L[112]=L[112].replace('<polyline ','<polyline id="tline" ')
L[114]=L[114].replace('class="card"','class="card" id="upscard" data-in="5.0"')
L[102]='<g id="eyesC">'+L[102]+'</g><g id="eyesO" opacity="0"><circle cx="405" cy="610" r="6" fill="#1e1a1a"/><circle cx="442" cy="610" r="6" fill="#1e1a1a"/></g>'
L[106]=L[106].replace('<g ','<g id="buzz" ')
# S4
wrap(141,'data-in="0.8"'); wrap(140,'data-in="1.3"')
for n in range(131,137): L[n-1]=L[n-1].replace('<path ','<path class="lk" ')
L[137]=L[137].replace('<g fill="#2db04b">','<g fill="#2db04b" id="pkts">')
# S5
L[146]=L[146].replace('<div style="position:absolute;left:120px','<div id="panel" data-in="0.1" style="position:absolute;left:120px')
L[150]=L[150].replace('class="card"','class="card" data-in="4.2"')
L[153]=L[153].replace('<div style="width:72%','<div id="bar" style="width:72%')
L[155]=L[155].replace('class="btn"','class="btn" data-in="6.0"')
L[157]=L[157].replace('class="card"','class="card" data-in="6.6"')
L[159]=L[159].replace('1.48 <span','<span id="pue">1.62</span> <span data-in="8.6"')
# S6
L[174]='<g id="zz">'+L[174]+'</g>'
L[177]='<div class="cap"><div data-in="1.0">No unplanned downtime.</div><div data-in="2.0">Lower PUE.</div><div data-in="3.2"><em>Every rack, watched live.</em></div></div>'
s='\n'.join(L)
s=s.replace('body{margin:0;background:#000;','body{margin:0;background:#000;overflow:hidden;')
s=s.replace('.f{width:1920px;height:1080px;position:relative;overflow:hidden}','#stage{position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:0 0}.f{width:1920px;height:1080px;position:absolute;left:0;top:0;overflow:hidden;opacity:0}[data-in]{transform-box:fill-box;transform-origin:center}')
s=s.replace('<body>','<body><div id="stage">').replace('<script>','</div><script>')
s=s.replace("(Math.random()<.45","(((i*2654435761)%100)/100<.45")
s=s.replace('</script>',open('anim.js').read()+'</script>')
open('anim.html','w').write(s)
