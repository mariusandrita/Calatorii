const T=%TRIP%, STOPS=%STOPS%;
const lang=()=>document.documentElement.lang||'en';
const setLang=l=>{document.documentElement.lang=l;try{localStorage.setItem('lang',l)}catch(e){}document.querySelectorAll('[data-set-lang]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.setLang===l))};
document.querySelectorAll('[data-set-lang]').forEach(b=>b.addEventListener('click',()=>setLang(b.dataset.setLang)));
let saved=new URLSearchParams(location.search).get('lang')||'en';try{saved=new URLSearchParams(location.search).get('lang')||localStorage.getItem('lang')||'en'}catch(e){}
setLang(saved==='ro'?'ro':'en');
const map=L.map('map',{scrollWheelZoom:false});
L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{attribution:'&copy; OpenStreetMap',maxZoom:18}).addTo(map);
const trip=((window.TRIPS||{}).trips||[]).find(t=>t.id===T);
const markers=[];
if(trip){let seg=[];const flush=()=>{if(seg.length>1)L.polyline(seg,{color:'#dd4a2e',weight:3,opacity:.85}).addTo(map);seg=[]};
trip.path.forEach(p=>{if(p[0]>39.4&&p[0]<41.4&&p[1]>16.3&&p[1]<18.8)seg.push(p);else flush()});flush()}
STOPS.forEach(s=>{const m=L.circleMarker([s.lat,s.lng],{radius:7,color:'#054756',weight:2,fillColor:'#e9b949',fillOpacity:1}).addTo(map).bindTooltip(s.n+' · '+s.d);markers.push(m)});
map.fitBounds(L.featureGroup(markers).getBounds(),{padding:[30,30]});
const lb=document.getElementById('lb'),li=lb.querySelector('img'),lc=lb.querySelector('figcaption');
document.addEventListener('click',e=>{const f=e.target.closest('.ph,.dish-card');if(f){const i=f.querySelector('img');li.src=i.src;lc.textContent=f.dataset[lang()]||i.alt;lb.classList.add('on')}else if(lb.contains(e.target))lb.classList.remove('on')});
document.addEventListener('keydown',e=>{if(e.key==='Escape')lb.classList.remove('on')});
