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
# ---------- no 3D on this device: show the sign portrait; menu brackets stay on one line
s=open('public/index.html').read()
r("}catch(err){console.error(err);room=null;}","}catch(err){console.error(err);room=null;const f=new Image();f.className='flat';f.alt='A capybara in a suit behind the Bara St sign';f.src=ICO[0];$('s-home').insertBefore(f,$('tags'));$('tags').style.display='none'}")
r(".s3{position:absolute;inset:0;overflow:hidden}",".flat{position:absolute;left:50%;top:41%;transform:translate(-50%,-50%);width:min(42%,350px);image-rendering:pixelated}#nav a{white-space:nowrap}.s3{position:absolute;inset:0;overflow:hidden}")
open('public/index.html','w').write(s)
# ---------- the bots: named, labelled, and pushy. Buy button and address as soon as config has them
s=open('public/index.html').read()
r('<p id="prac" hidden>Practice votes. Wallet voting isn\'t open yet.</p>','')
r('<div id="ctl"><div class="t">','<div id="ctl"><p id="prac" role="status"></p><div class="t">')
r("#ctl.in>:not(#ticket){display:none}","#ctl.in>:not(#ticket):not(#prac){display:none}")
r("$('prac').hidden=false;","")
r("const chatter=()=>{","""const BOTS=[['Burnadette',0],['Match Stick',0],['Penny Payout',1],['Uncle Dividend',1],['Dip Van Winkle',2],['Guac',2],['Saint Bernard',3],['Tip Jar',3],['Coinflip Carl',-1],['Contrary Mary',-2],['Copycat Pat',-3]];
let botT=6,botN='',botS=0;const idleBots=`${LIVE?'Practice':'Demo'} votes. The other voters are bots.`;$('prac').textContent=idleBots;
const botPull=()=>{const s=share(),o=[0,1,2,3].sort((a,b)=>s[b]-s[a]);let b;do b=pick(BOTS);while(b[0]===botN);botN=b[0];
 const i=b[1]>=0?b[1]:b[1]===-1?R()*4|0:b[1]===-2?o[3]:o[0],want=clamp(s[i]+rnd(6,left<20?24:15),0,72);
 for(let k=0;k<500&&share()[i]<want;k++){const w=R()*N|0;if(w!==YOU)vote(w,i)}
 const up=share()[i]-s[i];if(up<1)return;const p=$('prac');p.textContent=`${b[0]} the bot piles on ${L[i].n}, up ${up.toFixed(0)}%`;p.style.background=L[i].c;botS=now;
 if(seen($('hero'))){clunk();for(let n=0;n<9;n++)later(n*30,()=>add('txt',innerWidth/2+rnd(-150,150),innerHeight*.72,rnd(-1,1),rnd(-7,-4),{c:L[i].c,q:L[i].g,s:rnd(10,16),d:.03}))}};
const bots=dt=>{if(phase!=='open')return;if(botS&&now-botS>4.5){botS=0;$('prac').textContent=idleBots;$('prac').style.background=''}botT-=dt;if(botT<0){botT=left<20?rnd(3,5.5):rnd(7,13);botPull()}};
const chatter=()=>{""")
r("holding();speech(dt);","holding();speech(dt);bots(dt);")
r('<button id="conn" class="pill">','<a id="buyT" class="pill" target="_blank" rel="noopener" hidden>Buy</a><button id="conn" class="pill">')
r(".flat{position:absolute;","#buyT{background:var(--mood);color:var(--bg)}@media(max-width:700px){.buy #sndt{display:none}.buy .r .pill{padding:0 10px}}.flat{position:absolute;")
r("if(LIVE&&!TEST&&CA){$('buy').hidden=false;$('buy').href='https://pump.fun/coin/'+CA}","{const go=CONFIG.buy||(LIVE&&!TEST&&CA?'https://pump.fun/coin/'+CA:'');if(/^https:\\/\\//.test(go)){for(const i of['buy','buyT']){$(i).hidden=false;$(i).href=go}$('buy').textContent=go.includes('pump.fun')?'Buy on pump.fun':'Buy';root.classList.add('buy')}if(CA){$('hero').after($('caB').closest('.hd'));if(!LIVE)$('foot').textContent='The numbers and votes here are a demo until launch, with made-up wallets, bots and fake SOL. Crypto tokens are high risk and you can lose everything you put in.'}}")
r("The levers are practice: wallet voting is not open yet, so votes don't move any money.","The levers are practice and the other voters are bots: wallet voting is not open yet, so votes don't move any money.")
open('public/index.html','w').write(s)
# ---------- the dev wallet does the work, the votes tell it what to do
s=open('public/index.html').read()
r("A trading firm usually does this. Here it's the holders. Your pull weighs","The dev wallet holds the fees. The votes tell it what to do with them. Your pull weighs")
r("<p>What the desk has to work with. Fees collect here until the bell, then the winning lever empties it.</p>","<p id=\"tankp\">The fees in the dev wallet. They pile up until the bell, then the dev wallet does whatever the top lever says.</p>")
r("Every holder works here","The dev wallet holds the fees")
r("'Every bell prints a receipt','Click the room","'The votes give it orders','Click the room")
r("The holders run this desk. I run the holders.","The dev wallet does the work. {click} The votes do the bossing.")
r("A trading firm usually runs a coin\\'s desk. Here the holders do. Every trade pays a small creator fee into one tank.","Every trade pays a small creator fee to the dev wallet. The votes decide what that wallet does with it.")
r("When the bell rings, the whole tank goes to one place:","When the bell rings, the dev wallet sends the whole tank to one place:")
r("SOL a day for holders to steer.","SOL a day for the votes to steer.")
r("so votes don't move any money.","so votes don't move the dev wallet's fees yet.")
r("$('demoB').hidden=$('pick').hidden=true;","$('demoB').hidden=$('pick').hidden=true;$('tankp').textContent=\"Creator fees waiting right now, read from the chain. The practice votes don't move them yet.\";")
r("p.textContent=`${b[0]} the bot piles on ${L[i].n}, up ${up.toFixed(0)}%`","p.textContent=`${b[0]} (bot): ${L[i].n} +${up.toFixed(0)}%`")
open('public/index.html','w').write(s)
# ---------- a proper description, on the page and in How it works
s=open('public/index.html').read()
r("""<div class="hd"><div><h2>In the tank right now</h2>""","""<div class="hd" id="what"><h2>What is Bara Street?</h2></div>
 <div id="whatc" class="card"><div><p class="lead">A trading firm run by a capybara. He has one job, four levers and no idea what a chart is.</p><p>Every trade of the coin pays a small creator fee, and those fees land in the dev wallet. On most coins you never hear about them again. Here, the votes decide where they go.</p><p>A round lasts 2 minutes. Pick a lever, watch the bots try to outvote you, and when the bell rings the top lever wins. Then the dev wallet has its orders.</p><p id="stand"></p></div>
 <dl><div style="--c:#ff5a3c"><dt># Burn</dt><dd>Buys coins and destroys them, so fewer exist.</dd></div><div style="--c:#ffc34d"><dt>$ Pay</dt><dd>Splits the fees between the people holding.</dd></div><div style="--c:#6fb6ff"><dt>v Dip</dt><dd>Waits for a red chart, then buys.</dd></div><div style="--c:#ff9bd0"><dt>+ Give</dt><dd>Sends the fees to charity.</dd></div></dl></div>
 <div class="hd"><div><h2>In the tank right now</h2>""")
r(".flat{position:absolute;","#whatc{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:20px clamp(24px,4vw,56px);padding:clamp(18px,3vw,32px)}#whatc p{margin:0 0 14px;max-width:62ch}#whatc .lead{color:var(--ink);font-weight:700;font-size:18px;line-height:1.5}#whatc #stand{margin:0;color:var(--mood);font-weight:700}#whatc dl{margin:0;display:grid;align-content:start}#whatc dl>div{padding:12px 0;border-bottom:1px dashed var(--line,#7a5142)}#whatc dl>div:last-child{border:0}#whatc dt{color:var(--c);font-weight:800;font-size:17px}#whatc dd{margin:4px 0 0;color:var(--ink)}@media(max-width:700px){#whatc{grid-template-columns:minmax(0,1fr)}}.flat{position:absolute;")
r("$('prac').textContent=idleBots;\nconst botPull","$('prac').textContent=idleBots;$('stand').textContent=LIVE?\"Price, fees and holders on this page are live. The votes are practice for now, so they don't move the dev wallet yet.\":'This is the demo. The numbers, votes and bots are for show until the coin launches.';\nconst botPull")
r("['No market maker','Every trade pays a small creator fee to the dev wallet. The votes decide what that wallet does with it.'","['Fees pile up','Every trade pays a small creator fee to the dev wallet. Instead of vanishing, it sits in the tank for 2 minutes while everyone argues about it.'")
r("['Seniority counts','Your pull weighs coins held times hours held. Someone who bought a minute ago has almost no say.'","['You pull a lever','Hold a button to lock in your vote. It weighs your coins times the hours you have held them, so someone who bought a minute ago has almost no say. The bots will try to swing it.'")
r("['The top lever takes it all','When the bell rings, the dev wallet sends the whole tank to one place: Burn, Pay, Dip or Give.'","['The bell rings','The top lever wins the whole tank. Burn destroys coins, Pay goes to holders, Dip buys when it is red, Give goes to charity. The dev wallet carries it out and a new round starts.'")
open('public/index.html','w').write(s)
# ---------- Buy BARA ST: on as soon as there is an address
s=open('public/index.html').read()
r("CONFIG.buy||(LIVE&&!TEST&&CA?","CONFIG.buy||(!TEST&&CA?")
r("$('buy').textContent=go.includes('pump.fun')?'Buy on pump.fun':'Buy';","$('buy').textContent='Buy BARA ST';")
r('rel="noopener" hidden>Buy</a>','rel="noopener" hidden>Buy<span>&nbsp;BARA ST</span></a>')
r("#buyT{background:var(--mood);color:var(--bg)}","#buy,#buyT{background:var(--mood);color:var(--bg)}@media(min-width:701px) and (max-width:1180px){#buyT span{display:none}}@media(max-width:400px){#buyT span{display:none}}@media(max-width:700px){#top .r .pill,#eq,#eq i{flex:none}}")
open('public/index.html','w').write(s)
# ---------- contract address, top right, tap to copy
s=open('public/index.html').read()
r('<button id="snd" class="pill"','<button id="snd" class="pill" title="Music and sound" aria-label="Music and sound"')
r('<a id="buyT" class="pill"','<button id="caT" class="pill" hidden><b>CA</b><span></span></button><a id="buyT" class="pill"')
r("if(CA){$('hero').after(","if(CA){const t=$('caT'),q=t.lastChild,w=CA.slice(0,5)+'…'+CA.slice(-4);t.hidden=false;t.title=CA;t.setAttribute('aria-label','Copy the contract address '+CA);q.textContent=w;t.onclick=async()=>{await $('caB').onclick();q.textContent='Copied';t.classList.add('ok');clearTimeout(t.z);t.z=setTimeout(()=>{q.textContent=w;t.classList.remove('ok')},1600)};$('hero').after(")
r("#buy,#buyT{background:","#caT{gap:8px;outline:1px dashed var(--mood);outline-offset:-1px}#caT b{color:var(--mood)}#caT span{min-width:10ch;text-align:left}#caT.ok{background:var(--ink);color:var(--bg)}#caT.ok b{color:var(--bg)}.buy #sndt{display:none}.buy #top .r .pill{padding:0 12px;flex:none}.buy #eq,.buy #eq i{flex:none}.buy header{gap:12px}@media(min-width:901px){.buy #nav{gap:0}}@media(min-width:901px) and (max-width:1180px){.buy #nav a{padding-left:0;padding-right:0}.buy #top .r{gap:6px!important}.buy #top .r .pill{padding:0 9px}}@media(max-width:700px){#caT span{display:none}.buy #top .r .pill{padding:0 9px}.buy #top .r{gap:6px!important}}#buy,#buyT{background:")
open('public/index.html','w').write(s)
# ---------- no holder list yet: say so, instead of "Reading" forever
s=open('public/index.html').read()
r("every(async()=>{const j=await getJ(CONFIG.holdersApi+qs);","every(async()=>{let j;try{j=await getJ(CONFIG.holdersApi+qs)}catch(e){if((M.hf=(M.hf||0)+1)===2){listing();market()}throw e}")
r("'Not in the top 100 holders.':'Reading the holders.'","'Not in the top 100 holders.':M.hf>1?\"The holder list isn't connected yet. Price and fees still are.\":'Reading the holders.'")
r("M.count?M.count.toLocaleString('en-US'):'Reading'","M.count?M.count.toLocaleString('en-US'):M.hf>1?'Soon':'Reading'")
open('public/index.html','w').write(s)
