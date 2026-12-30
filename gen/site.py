# The game as a website: a small start page, and the rest in parts of 47 KB that load side by side. python3 gen/site.py
import base64,gzip,hashlib,json,os,re,shutil
R='';O=R+'site/';shutil.rmtree(O,ignore_errors=True);os.makedirs(O+'up')
h=open(R+'web/index.html').read();P={}
for k,n in (('folk0','volt'),('folk1','ash'),('cann','cannon'),('gunp','guns')):
    m=re.search(r'<script id="%s"[^>]*>([^<]*)</script>'%k,h);P[n]=base64.b64decode(m[1]);h=h.replace(m[1],'@@'+n+'@@')
h=h.replace('https://cdn.jsdelivr.net/npm/peerjs@1.5.4/dist/peerjs.min.js','./peerjs.min.js')
h=re.sub(r'<meta name="claude:search"[^>]*>','',h)
P['app']=gzip.compress(h.encode(),9,mtime=0);S=1000000;L={}
def put(name,b):
    s=hashlib.sha1(b).hexdigest();open(O+name,'wb').write(b);t=base64.b64encode(b).decode();f=O+'up/'+name+'.b64';open(f,'w').write(t);return dict(file=name,sha=s,size=len(b),b64=len(t),sha256=hashlib.sha256(t.encode()).hexdigest(),path=f)
F=[]
for n in ('app','volt','ash','cannon','guns'):
    L[n]=[]
    for i in range(0,len(P[n]),S):
        b=P[n][i:i+S];f=n+'-'+hashlib.sha1(b).hexdigest()[:8]+'.bin';L[n].append(f);F.append(put(f,b))
I='''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Ink battle 3D</title><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="theme-color" content="#2a0913">
<meta name="description" content="Four against four with real flowing ink. Cover more ground than the other team before the clock runs out. Play in the browser, alone or with friends.">
<meta property="og:title" content="Ink battle 3D"><meta property="og:description" content="Four against four with real flowing ink, in your browser.">
<style>html,body{height:100%;margin:0}body{display:grid;place-content:center;justify-items:center;gap:18px;background:#2a0913;color:#fffaf4;font:800 22px/1.3 system-ui,sans-serif;text-align:center;padding:24px;box-sizing:border-box}#b{width:min(320px,70vw);height:14px;border-radius:9px;background:#ffffff22;overflow:hidden}#b i{display:block;height:100%;width:0;background:#ff5a1c;border-radius:9px;transition:width .2s}label{display:grid;gap:8px;font-size:16px;width:min(320px,70vw)}input{font:inherit;font-size:18px;height:48px;box-sizing:border-box;width:100%;border:3px solid #6b2a3c;border-radius:14px;background:#3d1524;color:#fffaf4;padding:0 14px;text-align:center}input:focus{border-color:#f5b921;outline:none}button{font:inherit;font-size:18px;min-height:48px;padding:0 22px;border:0;border-radius:14px;background:#ff5a1c;color:#2a0913}[hidden]{display:none}</style></head>
<body><div id="t">Filling the ink tanks</div><div id="b"><i></i></div><label>Your name<input id="n" maxlength="14" autocomplete="nickname" spellcheck="false" placeholder="Type a name"></label><button id="g" hidden>Play</button><button id="r" hidden onclick="location.reload()">Try again</button>
<script>(async()=>{const nm=document.getElementById('n');try{nm.value=localStorage.ink3dName||''}catch{}const keep=()=>{try{localStorage.ink3dName=nm.value.trim()}catch{}};nm.oninput=keep;const L=@@L@@,all=Object.values(L).flat(),bar=document.querySelector('#b i');let done=0;
const get=async(f,n=0)=>{try{const r=await fetch('./'+f);if(!r.ok)throw Error(r.status);const b=new Uint8Array(await r.arrayBuffer());bar.style.width=++done/all.length*100+'%';return b}catch(e){if(n>2)throw e;await new Promise(y=>setTimeout(y,600*(n+1)));return get(f,n+1)}};
try{const G={};await Promise.all(Object.entries(L).map(async([k,v])=>{G[k]=new Blob(await Promise.all(v.map(f=>get(f))))}));
const b64=b=>new Promise((y,n)=>{const r=new FileReader;r.onload=()=>y(r.result.slice(r.result.indexOf(',')+1));r.onerror=n;r.readAsDataURL(b)});
let h=await new Response(G.app.stream().pipeThrough(new DecompressionStream('gzip'))).text();for(const k of ['volt','ash','cannon','guns']){const t=await b64(G[k]);h=h.split('@@'+k+'@@').join(t)}
if(document.activeElement===nm)await new Promise(y=>{const g=document.getElementById('g');document.getElementById('t').textContent='Ready';g.hidden=false;g.onclick=y;nm.onkeydown=e=>{if(e.key==='Enter')y()}});keep();
document.open();document.write(h);document.close()}catch(e){console.error(e);document.getElementById('t').textContent='The game did not load fully. Check your connection.';document.getElementById('r').hidden=false}})()</script></body></html>'''.replace('@@L@@',json.dumps(L,separators=(',',':')))
F.insert(0,put('index.html',I.encode()));V=json.dumps({"headers":[{"source":"/(.*).bin","headers":[{"key":"Cache-Control","value":"public, max-age=31536000, immutable"},{"key":"Content-Type","value":"application/octet-stream"}]}]}).encode();F.append(put('vercel.json',V))
shutil.rmtree(O+"up");shutil.copy("vendor/peerjs.min.js",O+"peerjs.min.js");print(len(F),'files',sum(f['size'] for f in F)//1000,'KB',{k:len(v) for k,v in L.items()})
