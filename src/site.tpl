<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Cybersecurity and Indian Cyber Law Mind Map</title>
<meta name="claude:search" content="An interactive study mind map of cybersecurity principles, the threat landscape and cyber laws in India. Expand branches, zoom, search, and select a point to read an explanation, or switch to a list view.">
<style>
:root{--bg:#090d1a;--fg:#eef1fb;--mut:#9aa3c0;--card:#111729;--line:#27304d;--p:#2ee6c9;--t:#ff6b7a;--l:#a394ff;--e:#ffc15a;--on:#090d1a;--star:#ffffff55}
:root[data-theme=light]{--bg:#f7f8fd;--fg:#14161f;--mut:#565d72;--card:#fff;--line:#dfe2ee;--p:#0b7a6b;--t:#c01f3c;--l:#4b37c4;--e:#a35c00;--on:#fff;--star:#4b37c433}
*{box-sizing:border-box}
body{margin:0;background:radial-gradient(60vw 40vw at 0 0,color-mix(in srgb,var(--p) 11%,transparent),transparent),radial-gradient(60vw 40vw at 100% 0,color-mix(in srgb,var(--l) 14%,transparent),transparent),var(--bg);color:var(--fg);font:15px/1.5 "Avenir Next","Helvetica Neue",Arial,sans-serif;min-height:100vh}
header,section,footer{padding:16px 20px;max-width:1280px;margin:0 auto}
h1{margin:0;font-size:clamp(26px,5vw,44px);line-height:1.15;background:linear-gradient(90deg,var(--p),var(--l),var(--t),var(--e));-webkit-background-clip:text;background-clip:text;color:transparent}
header p{margin:4px 0 0;color:var(--mut)}
.bar{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
button,input{font:inherit;color:var(--fg);background:var(--card);border:1px solid var(--line);border-radius:999px;padding:7px 15px}
button{cursor:pointer}button:hover{border-color:var(--l)}button[aria-pressed=true]{background:var(--fg);color:var(--bg)}
input{flex:1;min-width:180px}
#chips button{border-color:var(--c);display:flex;gap:8px;align-items:center}#chips i{width:10px;height:10px;border-radius:50%;background:var(--c);box-shadow:0 0 10px var(--c)}#chips small{color:var(--mut)}
#stage{position:relative;height:74vh;min-height:440px;border-block:1px solid var(--line);overflow:hidden;background-image:radial-gradient(var(--star) 1px,transparent 1.5px);background-size:34px 34px}
#map{width:100%;height:100%;touch-action:none;cursor:grab;display:block}
#map .node{cursor:pointer}
#map .node rect{transition:filter .2s}#map .node:hover rect{filter:drop-shadow(0 0 9px var(--c))}
#map .node:focus-visible{outline:2px solid var(--fg)}
.flow{stroke-dasharray:2 14;animation:flow 1.2s linear infinite}@keyframes flow{to{stroke-dashoffset:-32}}
.spin{animation:spin 24s linear infinite;transform-origin:0 0}.spin.rev{animation-direction:reverse;animation-duration:40s}@keyframes spin{to{transform:rotate(360deg)}}
.intro{animation:in .9s ease both}@keyframes in{from{opacity:0}}
@media (prefers-reduced-motion:reduce){.flow,.spin,.intro{animation:none}}
#info{position:absolute;left:12px;bottom:12px;max-width:min(440px,calc(100% - 24px));background:var(--card);border:1px solid var(--c);border-radius:16px;padding:14px 46px 14px 18px;box-shadow:0 0 34px color-mix(in srgb,var(--c) 35%,transparent)}
#info h2{margin:2px 0 4px;font-size:16px}#info p{margin:0}#info small{color:var(--c)}
#info button{position:absolute;right:8px;top:8px;padding:2px 11px}
[hidden]{display:none!important}
#list h2{color:var(--c);margin:28px 0 12px}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(330px,100%),1fr));gap:14px;align-items:start}
.card{background:var(--card);border:1px solid var(--line);border-top:4px solid var(--c);border-radius:16px;padding:14px 16px}
.card h3{display:flex;gap:10px;align-items:center;margin:0 0 8px;font-size:17px;color:var(--c)}.card svg{flex:none}
details{border-top:1px solid var(--line);padding:6px 0}summary{cursor:pointer}details p{margin:6px 0 2px;color:var(--mut)}
footer{color:var(--mut);font-size:14px}footer h2{font-size:16px;color:var(--fg)}footer a{color:inherit}
</style>
</head>
<body>
<header>
<h1>Cybersecurity Mind Map</h1>
<p>Principles, threats, Indian law, ethics and case studies. Select a branch to open it, then a point to read what it means. Drag to move; scroll or pinch to zoom. Legal position as understood in __ASOF__.</p>
<div class="bar" id="chips"></div>
<div class="bar">
<button id="vMap" aria-pressed="true">Mind map</button><button id="vList" aria-pressed="false">List</button>
<input id="q" type="search" placeholder="Search, e.g. 66D, phishing, DPDP" aria-label="Search the mind map">
<span id="tools"><button id="open">Expand all</button> <button id="close">Collapse</button> <button id="zin" aria-label="Zoom in">+</button> <button id="zout" aria-label="Zoom out">−</button> <button id="fit">Fit</button></span><button id="theme">Light / dark</button>
</div>
</header>
<div id="stage"><svg id="map" role="group" aria-label="Cybersecurity mind map"></svg>
<aside id="info" hidden aria-live="polite"><button aria-label="Close">×</button><small></small><h2></h2><p></p></aside></div>
<section id="list" hidden></section>
<footer>
<h2>Points that older notes often get wrong</h2>
<ul>
<li>The Indian Penal Code was replaced by the Bharatiya Nyaya Sanhita on 1 July 2024.</li>
<li>Appeals under the IT Act go to TDSAT, not the former Cyber Appellate Tribunal.</li>
<li>17 October 2000 is when the IT Act came into force; assent was on 9 June 2000.</li>
<li>Section 66A was struck down in 2015 and cannot be used.</li>
<li>The 2011 Sony PlayStation Network breach was a network intrusion, not social engineering of users.</li>
<li>The DPDP Act is in force only in stages; most duties start on 13 May 2027.</li>
</ul>
<h2>Check the current position</h2>
<p>This is a study aid, not legal advice. Sentences are summarised and omit conditions. Verify against <a href="https://www.indiacode.nic.in">India Code</a>, <a href="https://egazette.gov.in">the e-Gazette</a>, <a href="https://www.meity.gov.in">MeitY</a> and <a href="https://www.cert-in.org.in">CERT-In</a>.</p>
</footer>
<script>
const TREE=__DATA__,ICONS=__ICONS__;
let branchBox={},first=true;
const $=s=>document.querySelector(s),NS="http://www.w3.org/2000/svg",svg=$("#map");
const open=new Set(TREE.map(b=>b.key));let view={x:0,y:0,k:1},query="",picked="",bounds;
const hit=s=>query&&s.toLowerCase().includes(query);
const groups=b=>b.groups.map((g,i)=>({id:b.key+i,name:g[0],leaves:g[1].filter(l=>!query||hit(l[0]+l[1]+g[0])),all:g[1]})).filter(g=>!query||g.leaves.length);
const ctx=document.createElement("canvas").getContext("2d");
const width=(t,f)=>{ctx.font=f+'px "Helvetica Neue",Arial';return ctx.measureText(t).width};
function el(n,a,p){const e=document.createElementNS(NS,n);for(const k in a)e.setAttribute(k,a[k]);p&&p.appendChild(e);return e}
let root;
function icon(p,name,x,y,c,s=1){return el("path",{transform:`translate(${x-12*s},${y-12*s}) scale(${s})`,d:ICONS[name],fill:"none",stroke:c,"stroke-width":2,"stroke-linecap":"round","stroke-linejoin":"round"},p)}
function draw(){
  svg.textContent="";root=el("g",{},svg);branchBox={};
  const links=el("g",{},root),nodes=el("g",{},root);
  bounds={x1:-130,x2:130,y1:-130,y2:130};
  const see=(x1,x2,y)=>{bounds.x1=Math.min(bounds.x1,x1);bounds.x2=Math.max(bounds.x2,x2);bounds.y1=Math.min(bounds.y1,y-30);bounds.y2=Math.max(bounds.y2,y+30)};
  const curve=(x1,y1,x2,y2,c,w)=>{const m=(x1+x2)/2;el("path",{d:`M${x1},${y1}C${m},${y1} ${m},${y2} ${x2},${y2}`,fill:"none",stroke:c,"stroke-width":w,opacity:.75,class:first?"intro":""},links);if(w>=5){el("path",{d:`M${x1},${y1}C${m},${y1} ${m},${y2} ${x2},${y2}`,fill:"none",stroke:"var(--fg)","stroke-width":1.6,opacity:.6,class:"flow"},links)}};
  function button(label,act,state){const g=el("g",{class:"node",tabindex:0,role:"button"},nodes);if(state!==undefined)g.setAttribute("aria-expanded",state);g.addEventListener("click",act);g.addEventListener("keydown",e=>{if(e.key=="Enter"||e.key==" "){e.preventDefault();act()}});g.dataset.id=label;return g}
  function pill(g,x,y,w,h,fill,c,text,tc,fs){el("rect",{x,y:y-h/2,width:w,height:h,rx:h/2,fill,stroke:c,"stroke-width":2},g);el("text",{x:x+w/2,y:y+fs*.35,"text-anchor":"middle","font-size":fs,"font-weight":700,fill:tc},g).textContent=text}
  const toggle=id=>()=>{if(moved)return;open.has(id)?open.delete(id):open.add(id);const f=document.activeElement?.dataset?.id;draw();apply();[...svg.querySelectorAll(".node")].find(n=>n.dataset.id===f)?.focus({preventScroll:true})};
  for(const side of ["L","R"]){
    const s=side=="L"?-1:1;
    const bl=TREE.filter(b=>b.side==side).map(b=>{const gs=(open.has(b.key)||query)?groups(b):[];
      gs.forEach(g=>{g.open=open.has(g.id)||!!query;g.h=g.open?Math.max(46,g.leaves.length*31):46});
      return{b,gs,h:Math.max(70,gs.reduce((a,g)=>a+g.h+14,-14))}});
    let y=-(bl.reduce((a,x)=>a+x.h+50,-50))/2;
    for(const {b,gs,h} of bl){
      const c=`var(--${b.key})`,by=y+h/2,bi=s*215,bo=bi+s*270;
      curve(s*120,0,bi,by,c,5);
      pill(button(b.name,toggle(b.key),open.has(b.key)),Math.min(bi,bo),by,270,54,c,c,b.name+(open.has(b.key)||query?"":"  +"),"var(--on)",20);
      see(Math.min(bi,bo),Math.max(bi,bo),by);
      nodes.lastChild.style.setProperty("--c",c);
      const bx=branchBox[b.key]={x1:Math.min(bi,bo),x2:Math.max(bi,bo),y1:y-30,y2:y+h+30};
      let gy=y;
      for(const g of gs){
        const my=gy+g.h/2,gi=bo+s*55,go=gi+s*340;
        curve(bo,by,gi,my,c,2.5);
        pill(button(g.name,toggle(g.id),g.open),Math.min(gi,go),my,340,38,"var(--card)",c,g.name+(g.open?"":"  +"),c,16);
        see(Math.min(gi,go),Math.max(gi,go),my);
        const gn=nodes.lastChild;gn.style.setProperty("--c",c);el("circle",{cx:Math.min(gi,go)+20,cy:my,r:15,fill:c,"fill-opacity":.18},gn);icon(gn,g.name,Math.min(gi,go)+20,my,c,.85);gn.querySelector("text").setAttribute("x",Math.min(gi,go)+184);
        bx.x1=Math.min(bx.x1,gi,go);bx.x2=Math.max(bx.x2,gi,go);
        if(g.open){const li=go+s*42,top=my-g.leaves.length*31/2;
          g.leaves.forEach((l,i)=>{const ly=top+31*i+15.5,w=width(l[0],16)+22;
            curve(go,my,li,ly,c,1.4);
            const n=button(l[0],()=>{if(!moved)show(b,g,l)});
            el("rect",{x:s<0?li-w-4:li-6,y:ly-14,width:w+10,height:28,rx:6,fill:picked===l[0]||hit(l[0]+l[1])?c:"transparent","fill-opacity":.18},n);
            el("circle",{cx:li,cy:ly,r:3.5,fill:c},n);
            el("text",{x:li+s*11,y:ly+5.5,"text-anchor":s<0?"end":"start","font-size":16,fill:"var(--fg)"},n).textContent=l[0];
            see(s<0?li-w:li,s<0?li:li+w,ly);bx.x1=Math.min(bx.x1,s<0?li-w:li);bx.x2=Math.max(bx.x2,s<0?li:li+w)})}
        gy+=g.h+14}
      y+=h+50}
  }
  const hub=el("g",{},nodes);
  el("circle",{r:140,class:"spin",fill:"none",stroke:"var(--p)","stroke-width":3,"stroke-dasharray":"90 40",opacity:.6},hub);
  el("circle",{r:156,class:"spin rev",fill:"none",stroke:"var(--e)","stroke-width":3,"stroke-dasharray":"6 16",opacity:.6},hub);
  el("circle",{r:122,fill:"var(--card)",stroke:"var(--l)","stroke-width":3},hub);
  el("path",{transform:"translate(0,-38)",d:"M0,-54L45,-37V-2C45,30 23,50 0,62C-23,50-45,30-45,-2V-37Z",fill:"var(--p)","fill-opacity":.14,stroke:"var(--p)","stroke-width":4},hub);
  icon(hub,"Cryptography",0,-40,"var(--p)",2.2);
  ["CYBER","SECURITY"].forEach((t,i)=>el("text",{y:54+i*31,"text-anchor":"middle","font-size":27,"font-weight":700,"letter-spacing":2,fill:"var(--fg)"},hub).textContent=t);
  first=false;
}
const apply=()=>root.setAttribute("transform",`translate(${view.x},${view.y}) scale(${view.k})`);
function fit(box){const q=box&&box.x1!==undefined?box:bounds,r=svg.getBoundingClientRect(),w=q.x2-q.x1+40,h=q.y2-q.y1+40;view.k=Math.min(r.width/w,r.height/h,1.2);view.x=r.width/2-(q.x1+q.x2)/2*view.k;view.y=r.height/2-(q.y1+q.y2)/2*view.k;apply()}
function zoom(f,cx,cy){const r=svg.getBoundingClientRect();cx??=r.width/2;cy??=r.height/2;const k=Math.min(3,Math.max(.15,view.k*f));view.x=cx-(cx-view.x)*k/view.k;view.y=cy-(cy-view.y)*k/view.k;view.k=k;apply()}
function show(b,g,l){picked=l[0];const i=$("#info");i.hidden=false;i.style.setProperty("--c",`var(--${b.key})`);i.querySelector("small").textContent=b.name+" › "+g.name;i.querySelector("h2").textContent=l[0];i.querySelector("p").textContent=l[1];draw();apply()}
$("#info button").onclick=()=>{$("#info").hidden=true;picked="";draw();apply()};
const pts=new Map();let moved=false,start;
svg.addEventListener("pointerdown",e=>{if(!pts.size){moved=false;start=[e.clientX,e.clientY]}pts.set(e.pointerId,[e.clientX,e.clientY])});
addEventListener("pointermove",e=>{const p=pts.get(e.pointerId);if(!p)return;const n=[e.clientX,e.clientY];
  if(pts.size==1){if(Math.hypot(n[0]-start[0],n[1]-start[1])>5)moved=true;if(moved){view.x+=n[0]-p[0];view.y+=n[1]-p[1];apply()}}
  else{moved=true;const o=[...pts].find(([id])=>id!=e.pointerId)[1],r=svg.getBoundingClientRect(),d0=Math.hypot(p[0]-o[0],p[1]-o[1]),d1=Math.hypot(n[0]-o[0],n[1]-o[1]);if(d0)zoom(d1/d0,(n[0]+o[0])/2-r.left,(n[1]+o[1])/2-r.top)}
  pts.set(e.pointerId,n)});
["pointerup","pointercancel"].forEach(t=>addEventListener(t,e=>pts.delete(e.pointerId)));
svg.addEventListener("wheel",e=>{e.preventDefault();const r=svg.getBoundingClientRect();zoom(Math.exp(-e.deltaY*.0015),e.clientX-r.left,e.clientY-r.top)},{passive:false});
function list(){const L=$("#list");L.textContent="";
  const add=(p,t,x,c)=>{const e=document.createElement(t);if(x)e.textContent=x;if(c)e.className=c;p.appendChild(e);return e};
  for(const b of TREE){const gs=groups(b);if(!gs.length)continue;const d=add(L,"div");d.style.setProperty("--c",`var(--${b.key})`);add(d,"h2",b.name);const cs=add(d,"div",0,"cards");
    for(const g of gs){const card=add(cs,"div",0,"card");const h3=add(card,"h3");const sv=el("svg",{width:26,height:26,viewBox:"0 0 24 24","aria-hidden":true},h3);el("path",{d:ICONS[g.name],fill:"none",stroke:"var(--c)","stroke-width":2,"stroke-linecap":"round","stroke-linejoin":"round"},sv);add(h3,"span",g.name);for(const l of g.leaves){const x=add(card,"details");x.open=!!query;add(x,"summary",l[0]);add(x,"p",l[1])}}}
  if(!L.children.length)add(L,"p","No matches. Try a shorter term.")}
function mode(isList){$("#stage").hidden=isList;$("#tools").hidden=isList;$("#list").hidden=!isList;$("#vMap").setAttribute("aria-pressed",!isList);$("#vList").setAttribute("aria-pressed",isList);if(!isList){draw();fit()}}
$("#vMap").onclick=()=>mode(false);$("#vList").onclick=()=>mode(true);
$("#open").onclick=()=>{TREE.forEach(b=>{open.add(b.key);b.groups.forEach((_,i)=>open.add(b.key+i))});draw();fit()};
$("#close").onclick=()=>{open.clear();TREE.forEach(b=>open.add(b.key));draw();fit()};
$("#zin").onclick=()=>zoom(1.25);$("#zout").onclick=()=>zoom(.8);$("#fit").onclick=()=>fit();
$("#q").oninput=e=>{query=e.target.value.trim().toLowerCase();list();if(!$("#stage").hidden){draw();fit()}};
let lastW=innerWidth;addEventListener("resize",()=>{if(innerWidth===lastW)return;lastW=innerWidth;if(!$("#stage").hidden)fit()});
for(const b of TREE){const c=document.createElement("button");c.style.setProperty("--c",`var(--${b.key})`);c.append(document.createElement("i"),b.name);const n=document.createElement("small");n.textContent=b.groups.reduce((a,g)=>a+g[1].length,0);c.append(n);
  c.onclick=()=>{$("#q").value="";query="";list();if(!$("#list").hidden){[...document.querySelectorAll("#list h2")].find(x=>x.textContent===b.name).scrollIntoView({behavior:"smooth"});return}b.groups.forEach((_,i)=>open.add(b.key+i));open.add(b.key);draw();fit(branchBox[b.key]);$("#stage").scrollIntoView({behavior:"smooth",block:"nearest"})};$("#chips").append(c)}
$("#theme").onclick=()=>{const d=document.documentElement;d.dataset.theme=d.dataset.theme=="light"?"dark":"light"};
list();draw();fit();if(innerWidth<700)mode(true);
</script>
</body>
</html>
