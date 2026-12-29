s=open('/home/claude/cr/base.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
r('<script>\n{\n','<script src="config.js"></script>\n<script>\n{\nconst asked=new URLSearchParams(location.search).get("test"),TEST=!CONFIG.released&&asked!==null&&!!CONFIG.testCa,DATA=!TEST?CONFIG.ca:/^[1-9A-HJ-NP-Za-km-z]{32,44}$/.test(asked)?asked:CONFIG.testCa,qs=TEST?"?test="+DATA:"",LIVE=TEST||CONFIG.released&&!!CONFIG.ca;\n')
# html
r("<b>You're hired.</b></p></div>","<b>You're hired.</b></p></div><div id=\"hud\"><span id=\"capl\">Demo market cap</span><b id=\"capn\" class=\"big\">$0</b><span id=\"capd\"></span><pre id=\"caps\"></pre></div>")
r('<b id="big" class="big">0%</b>','<p id="prac" hidden>Practice votes. Wallet voting isn\'t open yet.</p><b id="big" class="big">0%</b>')
r("<div><b>0.30%</b>of every trade drops into the tank</div>",'<div><b id="feeNow">0.30%</b>of every trade drops into the tank at this size</div>')
r('<div class="hd"><h2>Last three bells</h2>','''<div class="hd"><div><h2>What the chart says</h2><p id="report"></p></div><div id="demoB" style="flex:none;display:flex;gap:8px"><button class="pill" id="pump">Pump it</button><button class="pill" id="dumpb">Dump it</button></div></div>
 <div id="chartc" class="card"><div><canvas id="candles" role="img" aria-label="Market cap candles"></canvas><p class="note" id="cnote">One candle per round. The mark under it is the lever that won.</p></div>
  <div><span id="capl2">Demo market cap</span><b id="capb" class="big">$0</b><span id="capd2"></span><pre id="caps2"></pre><dl><div><dt>Highest so far</dt><dd id="caph"></dd></div><div><dt>Creator fee now</dt><dd id="capr"></dd></div><div><dt>Next fee step</dt><dd id="capx"></dd></div><div><dt>Fees waiting</dt><dd id="capf"></dd></div></dl></div></div>
 <div class="hd" id="bellsH"><h2>Last three bells</h2>''')
r('<div id="recent" class="card"></div>\n','<div id="recent" class="card"></div>\n <div class="hd"><div><h2>Contract address</h2><button id="caB"></button></div><span style="display:flex;gap:8px"><a class="pill" id="xl" target="_blank" rel="noopener" hidden>X</a><a class="pill" id="buy" target="_blank" rel="noopener" hidden>Buy on pump.fun</a></span></div>\n')
i=s.index("<footer><p>")+len("<footer><p>");j=s.index("Demo with made-up wallets",i);s=s[:j]+'<span id="foot">'+s[j:];r("lose everything you put in.</p></footer>","lose everything you put in.</span></p></footer>")
r('<p class="note">Uses 0.30%','<p class="note" id="knote">Uses 0.30%')
# css
r("#ctl{position:relative;","""#hud{position:absolute;z-index:1;right:24px;top:22px;width:23%;pointer-events:none;color:var(--mute);font-size:13px;line-height:1.5}#hud .big{font-size:clamp(50px,5.6vw,72px);color:var(--ink)}#hud #capd,#capd2{font-weight:700}#hud pre{font-size:12px}#prac{background:var(--mood);color:var(--bg);font-weight:700;margin:0 auto 6px;padding:3px 10px;width:fit-content;font-size:12px}
@media(max-width:700px){#hud{left:0;right:0;top:27px;width:auto;display:flex;justify-content:center;align-items:center;gap:10px;background:var(--bg);font-size:12px;height:32px}#hud .big{font-size:32px;width:86px}#hud pre{display:none}}
#chartc{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:clamp(18px,3vw,36px);padding:clamp(14px,2.4vw,26px)}#candles{width:100%;height:320px}#capb{font-size:clamp(54px,6vw,76px);color:var(--mood)}#chartc dl{margin:12px 0 0;display:grid;gap:9px;padding-top:12px;background:var(--dim) top/100% 2px no-repeat}#chartc dl div{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}#chartc dt{color:var(--mute)}#chartc dd{margin:0;font-weight:700}#capl2{color:var(--mute)}
#caB{border:0;background:none;color:var(--mood);font-weight:700;font-size:clamp(13px,1.8vw,18px);padding:10px 0;text-align:left;overflow-wrap:anywhere}#caB:hover{color:var(--ink)}
.dump #news::before{content:none}.dump main::after{content:"";position:fixed;inset:0;pointer-events:none;box-shadow:inset 0 0 0 12px #ff2a3a,inset 0 0 200px 40px #d0101e99;animation:dp 1s ease-out forwards}@keyframes dp{to{opacity:0}}
@media(max-width:760px){#chartc{grid-template-columns:minmax(0,1fr)}#candles{height:250px}}
#ctl{position:relative;""")
# rounds in live mode are practice: no SOL amounts are claimed
r("[[213,.191","(LIVE?[]:[[213,.191");r("[28,35,16,21]]].forEach(r=>receipt(...r));books();","[28,35,16,21]]]).forEach(r=>receipt(...r));books();")
r("${p.toFixed(3)} SOL<br>${L[win].done}<pre>","${LIVE?'Practice round<br>No SOL moved':p.toFixed(3)+' SOL<br>'+L[win].done}<pre>")
r("$('sent').textContent=all.toFixed(3)+' SOL';$('rung').textContent=hist.length;","if(!LIVE){$('sent').textContent=all.toFixed(3)+' SOL';$('rung').textContent=hist.length}")
r("<b>${h.p.toFixed(3)} SOL</b></div>`).join('');","<b>${LIVE?'Practice':h.p.toFixed(3)+' SOL'}</b></div>`).join('')||'<p style=\"padding:14px 0\">No bells yet.</p>';if(LIVE)return;")
r("fake SOL ${l.done}`,l.c)","fake SOL ${l.done}`.replace(/: .*/,x=>LIVE?' (practice)':x),l.c)");r("`${p.toFixed(3)} fake SOL ${l.done}.`","LIVE?'Practice round. No SOL moved.':`${p.toFixed(3)} fake SOL ${l.done}.`")
r("`Locked in. 2,400,000 coins, 96 hours on staff.`","LIVE?'Practice round. Wallet voting opens later.':`Locked in. 2,400,000 coins, 96 hours on staff.`")
r("$('tk2').textContent=(bell?0:pot).toFixed(3)+' SOL'","$('tk2').textContent=LIVE?'Practice':(bell?0:pot).toFixed(3)+' SOL'")
r("Sent out so far</dt><dd id=\"sent\"","Sent out so far</dt><dd id=\"sent\"")
r("left=120;pot=.004;","left=120;if(!LIVE)pot=.004;newCandle();");r("if(feeT<0){","if(!LIVE&&feeT<0){")
r("setBig('pot',(phase==='bell'?0:pot).toFixed(3));$('votes').textContent=cnt;","setBig('pot',LIVE&&M.fees==null?'...':(phase==='bell'&&!LIVE?0:pot).toFixed(3));if(!LIVE)$('votes').textContent=cnt;")
r("clamp(Math.round(pot*1000),4,CN)","clamp(Math.round(level()*CN),4,CN)");r("phase==='bell'?0:clamp(pot/.22,.06,.95)","phase==='bell'&&!LIVE?0:clamp(level()*.9,.06,.95)")
r("vol*.003;","vol*feeRate()[0]/100;")
# staff page: the real holders
r("const drawWall=()=>{","const drawReal=()=>{const[g,w,h]=fit(wall);g.clearRect(0,0,w,h);g.textAlign='center';g.textBaseline='middle';const n=Math.max(1,Math.min(1008,M.count)),c=Math.max(4,Math.round(Math.sqrt(n*w/h))),ch=h/Math.ceil(n/c),cw=w/c;for(let i=0;i<n;i++){const q=M.holders[i],x=(i%c+.5)*cw,y=((i/c|0)+.5)*ch,near=clamp(1-Math.hypot(x-wm.x,y-wm.y)/130,0,1),f=q?clamp(Math.min(cw,ch)*(.5+Math.pow(q.n/M.holders[0].n,.35)*.5),9,90):Math.min(cw,ch)*.5;g.globalAlpha=q?1:.5;g.fillStyle=q?L[i%4].c:th.mute;g.font=`800 ${f*(1+near*.4)}px \"Martian Mono\",monospace`;g.fillText(near>.4?'%#&8@$x*'[(i+(now*14|0))%8]:q?'@':'.',x,y)}g.globalAlpha=1;M.geo={c,cw,ch}};\nconst drawWall=()=>{if(LIVE)return drawReal();")
r("wm={x:e.clientX-r.left,y:e.clientY-r.top};const g=geo","wm={x:e.clientX-r.left,y:e.clientY-r.top};if(LIVE){const q=M.geo;if(!q)return;const i=(wm.y/q.ch|0)*q.c+(wm.x/q.cw|0),h=M.holders[i];if(i!==lastW){lastW=i;pluck(clamp(Math.floor(wm.x/r.width*12),0,14),h?1:-1)}$('who').textContent=h?`${h.w.slice(0,4)}…${h.w.slice(-4)} holds ${h.n.toLocaleString('en-US')} coins, ${(h.n/1e7).toFixed(2)}% of the supply.`:i<M.count?'A smaller holder.':'';return}const g=geo")
r("const listing=()=>{","const listing=()=>{if(LIVE){const q=$('find').value.trim().toLowerCase(),l=M.holders.map((h,i)=>({...h,i})).filter(h=>!q||h.w.toLowerCase().includes(q)).slice(0,12);$('list').innerHTML='<div class=\"row\"><span>Wallet</span><span>Coins</span><span>Supply</span><span>Rank</span></div>'+(l.map(h=>`<div class=\"row\"><span>${esc58(h.w)}</span><span>${Number(h.n).toLocaleString('en-US')}</span><span>${(h.n/1e7).toFixed(2)}%</span><b>${h.i+1}</b></div>`).join('')||`<p style=\"padding:14px 0\">${M.holders.length?'Not in the top 100 holders.':'Reading the holders.'}</p>`);return}")
r("let lastW=-1;","const esc58=w=>w.replace(/[^1-9A-HJ-NP-Za-km-z]/g,'').replace(/^(.{4}).*(.{4})$/,'$1…$2');let lastW=-1;")
r("/* ---------- main loop","/*LIVEJS*/\n/* ---------- main loop")
s=s.replace("/*LIVEJS*/",open('live.js').read())
r("if(seen(port))drawPort();","if(seen(port))drawPort();if(seen($('candles'))&&(chartT-=dt)<0){chartT=.4;drawChart()}M.str=lerp(M.str,50,dt*.006);")
r("let last=performance.now(),chT=2","let last=performance.now(),chartT=0,chT=2")
# live.js is created after these run once, so give the market a home early
a=s.index("const M={cap:");b=s.index("\n",a);line=s[a:b];s=s[:a]+s[b+1:]
r("/* ---------- the round ---------- */",line+"\n/* ---------- the round ---------- */")
a=s.index("const cash=v=>");b=s.index("const STR=",a);blk=s[a:b];s=s[:a]+s[b:];r("/* ---------- the round ---------- */",blk+"/* ---------- the round ---------- */")
a=s.index("/* tank level for the pictures");b=s.index("/* demo price",a);blk=s[a:b];s=s[:a]+s[b:];r("/* ---------- the round ---------- */",blk+"/* ---------- the round ---------- */")
if True:
    r("<dt>Sent out so far</dt>",'<dt id="d1">Sent out so far</dt>');r("<dt>Bells rung</dt>",'<dt id="d2">Bells rung</dt>');r("<dt>Pulled this round</dt>",'<dt id="d3">Pulled this round</dt>')
    r("$('cnote').textContent='15 minute","$('d1').textContent='Highest market cap';$('d2').textContent='Holders';$('d3').textContent='SOL price';$('cnote').textContent='15 minute")
open('public/index.html','w').write(s)
s=open('public/index.html').read()
r("cw=clamp(fs*.052,2.5,5),ch=cw*1.42,","cw=/\\d/.test(b.txt)?clamp(fs*.034,1.9,3.6):clamp(fs*.052,2.5,5),ch=cw*1.42,")
r("#hud .big{font-size:32px;width:86px}","#hud .big{font-size:34px;width:106px}")
r("g.fillStyle=q?L[i%4].c:th.mute;","g.fillStyle=i<10?mood:q?th.ink:th.mute;")
r("<p>Each character is one holder. #",'<p id="wallp">Each character is one holder. #')
r("$('demoB').hidden=true;","$('demoB').hidden=$('pick').hidden=true;$('wallp').textContent='Real holders, read from the chain. Each @ is one of the 100 biggest, and the top 10 are lit. Dots are everyone else.';")
r("#pick{display:flex;","#pick[hidden]{display:none}#pick{display:flex;")
open('public/index.html','w').write(s)
s=open('public/index.html').read()
r("#hud .big{font-size:34px;width:106px}","#hud>*{white-space:nowrap;flex:none}#hud .big{font-size:34px;width:100px}#hud{gap:6px!important;font-size:11px!important}")
open('public/index.html','w').write(s)
# ---------- countdown to the next effect
s=open('public/index.html').read()
r("<b>You're hired.</b></p></div>","<b>You're hired.</b></p><div id=\"next\"><span id=\"nxl\"></span><b id=\"nxt\" class=\"big\">0:00</b><pre id=\"nxb\"></pre></div></div>")
r("#hud{position:absolute;z-index:1;","""#next{margin-top:18px;font-weight:700;--c:var(--mood)}#next>*{background:var(--bg);width:fit-content;padding-right:8px}#nxl{display:block;color:var(--c)}#nxt{font-size:clamp(60px,7vw,88px);color:var(--ink);width:190px!important}#next.hot #nxt{color:#ff5a3c}#next.hot{animation:sh .5s steps(4) infinite}#nxb{font-size:13px}
@media(max-width:700px){#next{position:absolute;top:59px;left:0;right:0;margin:0;display:flex;justify-content:center;align-items:center;gap:8px;background:var(--bg);height:34px;font-size:12px}#nxt{font-size:36px;width:64px!important}#nxb{font-size:12px}}
#hud{position:absolute;z-index:1;""")
r("const unpull=()=>","""const DOING=['Burning it now','Paying holders now','Buying the dip now','Giving it away now'];
const nextUp=()=>{const s=share(),q=phase==='bell'?winner:s.indexOf(Math.max(...s)),l=L[q],e=$('next');e.style.setProperty('--c',l.c);e.classList.toggle('hot',phase==='open'&&left<8&&!RM);$('nxl').textContent=phase==='bell'?(LIVE?`${l.n} won the practice`:DOING[q]):LIVE?'Practice bell in':`${l.g} ${l.n} fires in`;setBig('nxt',phase==='bell'?'NOW':mss(Math.ceil(left)));$('nxb').innerHTML=bar(phase==='bell'?100:(120-left)/1.2,innerWidth<700?10:18)};
const unpull=()=>""")
r("lk.classList.toggle('on',inn&&!c.offsetParent);if(!inn)return;","lk.classList.toggle('on',!c.offsetParent);nextUp();if(!inn){const z=share(),q=phase==='bell'?winner:z.indexOf(Math.max(...z));lk.textContent=phase==='bell'?`${L[q].g} ${L[q].n} won this round.`:`${L[q].g} ${L[q].n} is ahead and ${LIVE?'the practice bell is':'fires'} in ${mss(Math.ceil(left))}. You haven't picked.`;return}")
r("'. Bell in '+mss(Math.ceil(left))","`. ${L[s.indexOf(Math.max(...s))].n} ${LIVE?'is ahead, bell':'fires'} in ${mss(Math.ceil(left))}`")
open('public/index.html','w').write(s)
s=open('public/index.html').read()
r("cam.setViewOffset(w,h,0,0,w,H)","cam.setViewOffset(w,h,0,w<700?-30:0,w,H)")
open('public/index.html','w').write(s)
# ---------- the street sign icon, everywhere
import base64
b64=lambda f:'data:image/png;base64,'+base64.b64encode(open('/home/claude/cr/'+f,'rb').read()).decode()
s=open('public/index.html').read()
print('icons',s.count(b64('icon-32.png')),s.count(b64('icon-32-open.png')))
s=s.replace(b64('icon-32.png'),b64('sign-32.png')).replace(b64('icon-32-open.png'),b64('sign-32-open.png'))
r("y:r.top+r.height*.53,logo:1","y:r.top+r.height*.51,logo:1")
r("#logo{width:48px;height:48px;","#logo{width:54px;height:54px;")
r("Alt","Alt",0) if False else None
s=s.replace('alt="Your boss, a capybara in a headset"','alt="Your boss, a capybara in a suit behind the Bara St sign"')
open('public/index.html','w').write(s)
# ---------- link preview tags
s=open('public/index.html').read()
D='This coin has no market maker. You\'re hired. Pull a lever every 2 minutes.'
r('<title>Bara Street</title>',f'''<title>Bara Street</title>
<meta name="description" content="{D}">
<meta property="og:title" content="Bara Street"><meta property="og:description" content="{D}">
<meta property="og:type" content="website"><meta property="og:url" content="https://barastreet.fun/">
<meta property="og:image" content="https://barastreet.fun/og.png"><meta name="twitter:card" content="summary_large_image">''')
open('public/index.html','w').write(s)
