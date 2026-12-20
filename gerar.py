# -*- coding: utf-8 -*-
"""Gerador das páginas das linhas (modelo igual ao da Linha 11)."""
import json, pathlib
BASE = pathlib.Path(__file__).parent

TEMPLATE = r"""<!DOCTYPE html>
<html lang="pt-BR" data-theme="trem">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{title} | Mapa Unifilar Interativo</title>
<link rel="manifest" href="manifest.json" />
<meta name="theme-color" content="{color}" />
<script src="https://cdn.tailwindcss.com"></script>
<link href="https://cdn.jsdelivr.net/npm/daisyui@4.12.14/dist/full.min.css" rel="stylesheet" type="text/css" />
<style id="tema-trem">
[data-theme="trem"]{{
  --p:24 95% 53%; --pc:0 0% 100%;
  --s:174 72% 40%; --sc:0 0% 100%;
  --a:217 91% 60%; --ac:0 0% 100%;
  --n:240 5% 16%; --nc:240 6% 90%;
  --b1:240 6% 4%; --b2:240 6% 7%; --b3:240 6% 11%; --bc:240 6% 95%;
  --in:217 91% 60%; --inc:0 0% 100%;
  --su:142 71% 45%; --suc:0 0% 100%;
  --wa:48 96% 53%; --wac:240 6% 10%;
  --er:0 84% 60%; --erc:0 0% 100%;
  --rounded-box:1rem; --rounded-btn:.75rem; --rounded-badge:.5rem; --border-btn:1px;
}}
</style>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet" />
<style>
html{{scroll-behavior:smooth;font-family:'Inter',system-ui,sans-serif;background:#0A0A0B;color:#fff;-webkit-font-smoothing:antialiased}}
body{{margin:0;background:radial-gradient(1200px 500px at 50% -10%,#1C1C21 0%,#0A0A0B 55%);overflow-x:hidden}}
.station-card{{scroll-margin-top:124px;border-radius:16px!important;background:#101013!important;box-shadow:0 1px 2px rgba(0,0,0,.4)}}
header#fixedHeader{{backdrop-filter:blur(8px)}}
.station-chip{{border-radius:10px!important}}
.no-scrollbar::-webkit-scrollbar{{display:none}} .no-scrollbar{{-ms-overflow-style:none;scrollbar-width:none}}
#mapZoomWrapper{{transform-origin:top center;transition:transform .2s ease-out}}
.station-card{{transition:border-color .25s,background-color .25s,box-shadow .25s}}
.station-card.active{{border-color:{accent}!important;background-color:#0d0d0d!important;box-shadow:0 0 0 1px {accent},0 8px 28px rgba(0,0,0,.4)}}
.station-chip.active{{background-color:#111827!important;transform:translateY(-1px)}} .station-chip.active .chip-code{{color:#fff!important}}
</style>
</head>
<body class="bg-black text-white min-h-screen flex flex-col">
<header id="fixedHeader" class="fixed top-0 left-0 right-0 z-50 shadow-2xl">
  <div class="px-3 sm:px-5 py-2.5 flex items-center justify-between gap-2" style="background-color:{color}">
    <div class="flex items-center gap-2 min-w-0">
      <a href="index.html" title="Voltar" class="text-white/90 hover:text-white font-bold text-lg leading-none shrink-0" style="text-decoration:none">&larr;</a>
      <svg class="w-6 h-6 text-white shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="4" y="3" width="16" height="14" rx="3"/><path d="M4 11h16"/><path d="M8 15h.01M16 15h.01" stroke-linecap="round"/><path d="M7 17l-2 4M17 17l2 4" stroke-linecap="round"/></svg>
      <h1 class="text-white font-extrabold text-base sm:text-lg tracking-wide truncate">{title}</h1>
    </div>
    <div class="flex items-center gap-1.5 shrink-0">
      <button id="zoomOutBtn" class="bg-black/30 hover:bg-black/50 text-white font-bold w-8 h-8 rounded-lg text-lg">−</button>
      <button id="zoomResetBtn" class="bg-black/30 hover:bg-black/50 text-white font-semibold px-2.5 h-8 rounded-lg text-xs min-w-[52px]">100%</button>
      <button id="zoomInBtn" class="bg-black/30 hover:bg-black/50 text-white font-bold w-8 h-8 rounded-lg text-lg">+</button>
    </div>
  </div>
  <nav id="stationHeaderScroll" class="bg-white border-b-2 overflow-x-auto no-scrollbar" style="border-color:{accent}">
    <div id="stationChipsContainer" class="flex items-stretch gap-1.5 px-3 sm:px-4 py-2.5 min-w-max"></div>
  </nav>
</header>
<div id="headerSpacer" class="h-[108px] shrink-0"></div>
<main class="flex-1 w-full max-w-3xl mx-auto px-2 sm:px-4 pt-5 pb-28">
  <div class="mb-3 flex flex-wrap items-center justify-between gap-2 text-[11px] sm:text-xs text-zinc-400 px-1">
    <div class="flex items-center gap-3 flex-wrap">
      <span class="flex items-center gap-1.5"><span class="w-2.5 h-2.5 rounded-full inline-block" style="background:{accent}"></span> Estação</span>
      <span class="flex items-center gap-1.5"><span class="w-2.5 h-2.5 border border-[#3B82F6] inline-block"></span> Integração</span>
      <span class="flex items-center gap-1.5"><span class="w-2.5 h-2.5 bg-[#FACC15] inline-block rounded-sm"></span> Trecho / Referências</span>
    </div>
    <span class="text-zinc-500">{route}</span>
  </div>
  <div class="bg-zinc-900 border border-zinc-800 rounded-xl p-3 sm:p-4 mb-3 text-xs sm:text-sm text-zinc-200"><p class="font-extrabold text-white mb-1.5">DADOS DA LINHA</p><p>{lineinfo}</p></div>
  <p class="text-[11px] text-zinc-500 px-1 mb-3">Operadora: {operator}. Diagrama esquemático elaborado a partir de dados públicos de estações e integrações. Não constitui o diagrama oficial de sinalização.</p>
  <div id="mapZoomWrapper"><div id="stationsList" class="flex flex-col"></div></div>
</main>
<footer class="fixed bottom-0 left-0 right-0 bg-zinc-950/95 backdrop-blur border-t border-zinc-800 px-4 py-2 flex items-center justify-between text-xs z-40">
  <div class="flex items-center gap-2 min-w-0"><span class="w-2 h-2 rounded-full shrink-0" style="background:{accent}"></span><span class="text-zinc-400">Estação ativa:</span><strong id="activeStationFooter" class="truncate" style="color:{accent}"></strong></div>
  <button id="scrollTopBtn" class="text-zinc-300 bg-zinc-800 px-2.5 py-1 rounded-md text-[11px] font-medium shrink-0">Topo ↑</button>
</footer>
<div id="toastBox" class="fixed top-[118px] left-1/2 -translate-x-1/2 bg-zinc-900 border text-white text-xs font-medium px-4 py-2 rounded-full shadow-2xl opacity-0 pointer-events-none transition-opacity duration-200 z-50" style="border-color:{accent}"></div>
<script>
const STATIONS = {stations_json};
const ACCENT = '{accent}';
const IMG_PREFIX = '{imgprefix}';
let activeCode = STATIONS[0].code, currentZoom = 1, toastTimer = null;
const chipsContainer = document.getElementById('stationChipsContainer');
const headerScroll = document.getElementById('stationHeaderScroll');
const stationsList = document.getElementById('stationsList');
const fixedHeader = document.getElementById('fixedHeader');
const headerSpacer = document.getElementById('headerSpacer');
const mapZoomWrapper = document.getElementById('mapZoomWrapper');
const activeStationFooter = document.getElementById('activeStationFooter');
const zoomResetBtn = document.getElementById('zoomResetBtn');
const toastBox = document.getElementById('toastBox');
function showToast(m){{toastBox.textContent=m;toastBox.classList.remove('opacity-0');clearTimeout(toastTimer);toastTimer=setTimeout(()=>toastBox.classList.add('opacity-0'),2200);}}
function syncHeaderSpacer(){{headerSpacer.style.height = fixedHeader.getBoundingClientRect().height + 'px';}}
function renderHeaderChips(){{
  chipsContainer.innerHTML='';
  STATIONS.forEach(s=>{{
    const b=document.createElement('button'); b.type='button'; b.dataset.code=s.code;
    b.className='station-chip flex flex-col items-center justify-between w-[58px] sm:w-[64px] pt-2 rounded-md bg-zinc-100 hover:bg-zinc-200 overflow-hidden shrink-0 border border-zinc-200'+(s.code===activeCode?' active':'');
    b.innerHTML=`<span class="chip-code text-[13px] font-extrabold text-zinc-900 tracking-tight mb-1.5 leading-none">${{s.code}}</span><span class="w-full h-1.5" style="background-color:${{s.barColor}}"></span>`;
    b.addEventListener('click',()=>selectStation(s.code,true)); chipsContainer.appendChild(b);
  }});
}}
function buildTrackSvg(s,isFirst,isLast){{
  const top=isFirst?'':'<line x1="22" y1="0" x2="22" y2="50" stroke="#FFF" stroke-width="2.5"/><line x1="38" y1="0" x2="38" y2="50" stroke="#FFF" stroke-width="2.5"/>';
  const bot=isLast?'':'<line x1="22" y1="50" x2="22" y2="100" stroke="#FFF" stroke-width="2.5"/><line x1="38" y1="50" x2="38" y2="100" stroke="#FFF" stroke-width="2.5"/>';
  const amv=s.integration?'<line x1="22" y1="14" x2="38" y2="46" stroke="#FFF" stroke-width="1.8"/>':'';
  return `<div class="relative w-11 sm:w-12 h-full shrink-0"><svg viewBox="0 0 60 100" preserveAspectRatio="none" class="absolute inset-0 w-full h-full">${{top}}${{bot}}</svg><div class="absolute inset-0 flex items-center justify-center"><svg viewBox="0 0 60 60" class="w-full h-auto"><line x1="22" y1="0" x2="22" y2="60" stroke="#FFF" stroke-width="2.5"/><line x1="38" y1="0" x2="38" y2="60" stroke="#FFF" stroke-width="2.5"/>${{amv}}<rect x="13" y="20" width="6" height="20" rx="1" fill="none" stroke="#9CA3AF" stroke-width="1.2"/><rect x="41" y="20" width="6" height="20" rx="1" fill="none" stroke="#9CA3AF" stroke-width="1.2"/><circle cx="30" cy="30" r="6" fill="#000" stroke="${{ACCENT}}" stroke-width="2.2"/></svg></div></div>`;
}}
function renderStationsMap(){{
  stationsList.innerHTML='';
  STATIONS.forEach((s,idx)=>{{
    const card=document.createElement('section'); card.id='station-'+s.code; card.dataset.code=s.code;
    card.className='station-card flex items-stretch bg-[#09090B] border border-zinc-800 rounded-xl mb-2.5 overflow-hidden'+(s.code===activeCode?' active':'');
    const notes=s.notes.map(n=>`<span class="inline-block bg-[#FACC15]/15 border border-[#FACC15]/60 text-[#FACC15] text-[11px] font-semibold px-2 py-0.5 rounded-md">${{n}}</span>`).join('');
    const integ=s.integration?`<div class="inline-flex items-center border-2 border-[#3B82F6] bg-[#3B82F6]/10 text-[#60A5FA] text-xs font-bold px-2.5 py-0.5 rounded-sm mt-1.5">${{s.integration}}</div>`:'';
    card.innerHTML=`<div class="flex flex-col items-center justify-center bg-black/60 border-r border-zinc-800/80 px-1">${{buildTrackSvg(s,idx===0,idx===STATIONS.length-1)}}</div>
    <div class="flex-1 p-3 sm:p-4 min-w-0">
      <div class="flex items-start justify-between gap-2 mb-1.5"><h2 class="font-extrabold text-base sm:text-lg leading-tight tracking-wide" style="color:${{ACCENT}}">${{s.name.toUpperCase()}}</h2><span class="text-white text-[11px] font-bold px-2 py-0.5 rounded shrink-0" style="background-color:${{s.barColor}}">${{s.code}}</span></div>
      <div class="space-y-1 text-xs sm:text-sm text-zinc-200">
        <p><span class="text-zinc-400 font-medium">Localização:</span> ${{s.city}}</p>
        <p><span class="text-zinc-400 font-medium">Vias:</span> V1 e V2</p>
        ${{s.mdu?`<p><span class="text-zinc-400 font-medium">Demanda (MDU):</span> ${{s.mdu}} embarques/dia útil</p>`:''}}
        ${{s.obs?`<p><span class="text-zinc-400 font-medium">Obs.:</span> ${{s.obs}}</p>`:''}}
      </div>${{integ}}<div class="flex flex-wrap gap-1.5 mt-2.5">${{notes}}</div>
      <div id="preview-wrap-${{s.code}}" class="hidden mt-3 rounded-lg overflow-hidden border border-zinc-700 bg-black">
        <img id=\"preview-img-${{s.code}}\" data-base-low=\"${{IMG_PREFIX}}${{s.code.toLowerCase()}}\" data-base-up=\"mapas/${{(IMG_PREFIX.replace('mapas/','')+s.code).toUpperCase()}}\" alt=\"Mapa da estação ${{s.name}}\" class=\"w-full h-auto block object-contain max-h-[680px]\" />
      </div>
      <div class="mt-3 pt-2 border-t border-zinc-800/80 flex items-center justify-end gap-2">
        <span class="text-[10px] text-zinc-500">#${{idx+1}}/${{STATIONS.length}}</span>
      </div>
    </div>`;
    stationsList.appendChild(card);
  }});
}}
function selectStation(code,scroll){{
  const s=STATIONS.find(x=>x.code===code); if(!s) return; activeCode=code;
  document.querySelectorAll('.station-chip').forEach(c=>{{const cur=c.dataset.code===code;c.classList.toggle('active',cur); if(cur){{headerScroll.scrollTo({{left:Math.max(0,c.offsetLeft-headerScroll.clientWidth/2+c.clientWidth/2),behavior:'smooth'}});}}}});
  document.querySelectorAll('.station-card').forEach(c=>c.classList.toggle('active',c.dataset.code===code));
  activeStationFooter.textContent=`${{s.code}} — ${{s.name}}`;
  if(scroll){{const t=document.getElementById('station-'+code); if(t){{window.scrollTo({{top:Math.max(0,t.getBoundingClientRect().top+window.scrollY-fixedHeader.getBoundingClientRect().height-10),behavior:'smooth'}});}}}}
}}
function applyZoom(z){{currentZoom=Math.min(1.6,Math.max(.75,+z.toFixed(2)));mapZoomWrapper.style.transform=`scale(${{currentZoom}})`;zoomResetBtn.textContent=Math.round(currentZoom*100)+'%';}}
document.getElementById('zoomInBtn').addEventListener('click',()=>applyZoom(currentZoom+.1));
document.getElementById('zoomOutBtn').addEventListener('click',()=>applyZoom(currentZoom-.1));
zoomResetBtn.addEventListener('click',()=>applyZoom(1));
document.getElementById('scrollTopBtn').addEventListener('click',()=>selectStation(STATIONS[0].code,true));
window.addEventListener('DOMContentLoaded',()=>{{renderHeaderChips();renderStationsMap();syncHeaderSpacer();const h=(location.hash||'').replace('#station-','').toUpperCase();const found=STATIONS.find(s=>s.code===h);selectStation(found?found.code:STATIONS[0].code,!!found);}});
window.addEventListener('resize',syncHeaderSpacer);
if(document.fonts&&document.fonts.ready){{document.fonts.ready.then(()=>syncHeaderSpacer());}}
if('serviceWorker' in navigator){{navigator.serviceWorker.register('sw.js').catch(()=>{{}})}}
function tryStationImage(img){{
  if(img.dataset.userSet) return;
  const urls=[img.dataset.baseLow+'.jpg', img.dataset.baseLow+'.png', img.dataset.baseUp+'.jpg', img.dataset.baseUp+'.png'];
  let i=0; const probe=new Image();
  probe.onload=()=>{{ if(img.dataset.userSet) return; img.src=urls[i]; const w=img.closest('[id^=preview-wrap]'); if(w) w.classList.remove('hidden'); }};
  probe.onerror=()=>{{ i++; if(i<urls.length) probe.src=urls[i]; }};
  probe.src=urls[0];
}}
window.addEventListener('DOMContentLoaded',()=>{{document.querySelectorAll('img[data-base-low]').forEach(tryStationImage);}});
</script>
</body>
</html>
"""

def S(code, name, city, *args):
    integration, notes, bar = "", [], "#888"
    for a in args:
        if isinstance(a, list): notes = a
        elif isinstance(a, str) and a.startswith("#"): bar = a
        elif isinstance(a, str) and a: integration = a
    return {"code": code, "name": name, "city": city, "integration": integration, "notes": notes, "barColor": bar}

LINES = {}

# ---------------- Linha 8 - Diamante ----------------
c8 = "#6B7280"; a8 = "#9CA3AF"
st8 = [
 S("ABU","Amador Bueno","Itapevi · Terminal oeste","","",["Extensão operacional Itapevi ↔ Amador Bueno"],c8),
 S("AMB","Ambuitá","Itapevi","","",["Reaberta na extensão operacional"],c8),
 S("SRT","Santa Rita","Itapevi","","",c8),
 S("IPV","Itapevi","Itapevi","Extensão Amador Bueno · Corredor Itapevi–Butantã",["Viad. José dos Santos Novaes"],c8),
 S("ECD","Engenheiro Cardoso","Itapevi","","",c8),
 S("SCO","Sagrado Coração","Jandira","","",["Viad. Ameríndia"],c8),
 S("JDI","Jandira","Jandira","","",c8),
 S("JSI","Jardim Silveira","Barueri","","",["Viad. Rev. José Manuel da Conceição"],c8),
 S("JBE","Jardim Belval","Barueri","","",c8),
 S("BRU","Barueri","Barueri","Terminal de ônibus · Corredor Itapevi–Butantã",["Viad. Ver. Isaías Pereira Souto"],c8),
 S("AJO","Antônio João","Barueri","","",["Viad. dos Trabalhadores"],c8),
 S("STE","Santa Terezinha","Carapicuíba","Corredor Itapevi–Butantã",["Pátio Santa Terezinha"],c8),
 S("CPB","Carapicuíba","Carapicuíba","Corredor Itapevi–Butantã",["Viad. Ver. Jorge Julian","Rodoanel Mário Covas"],c8),
 S("GMC","General Miguel Costa","Osasco","","",["Ribeirão Carapicuíba"],c8),
 S("QTU","Quitaúna","Osasco","","",["Viad. Pedro Lins Wanderley"],c8),
 S("CSA","Comandante Sampaio","Osasco","Corredor Itapevi–Butantã","",c8),
 S("OSA","Osasco","Osasco","Linha 9 - Esmeralda · Terminais urbano/rodoviário",["Viad. Pres. Tancredo Neves"],c8),
 S("PAL","Presidente Altino","Osasco","Linha 9 - Esmeralda",["Pátio Presidente Altino"],c8),
 S("ILE","Imperatriz Leopoldina","São Paulo · Vila Leopoldina","","",["Viad. Miguel Mofarrej"],c8),
 S("DMO","Domingos de Moraes","São Paulo · Lapa","","",["Viad. Domingos de Moraes"],c8),
 S("LAP","Lapa","São Paulo · Lapa","Linha 7 - Rubi (estação Lapa separada) · Terminal Lapa",["Pátio Lapa","Viad. Com. Elias Nagib Breim"],c8),
 S("BFU","Palmeiras-Barra Funda","São Paulo · Barra Funda","Linhas 3, 7, 10, 11 · Expresso Aeroporto",["Viad. Antártica","Viad. Pompéia"], "#DC2626"),
 S("JPR","Júlio Prestes","São Paulo · Santa Cecília · Terminal leste","","",["Marco zero da linha","Sala São Paulo"],c8),
]
LINES["linha-8.html"] = dict(title="LINHA 8 - Diamante", color="#4B5563", accent=a8, route="Amador Bueno → Júlio Prestes", operator="ViaMobilidade Linhas 8 e 9", stations=st8)

# ---------------- Linha 9 - Esmeralda ----------------
c9 = "#0F766E"; a9 = "#2DD4BF"
st9 = [
 S("VAG","Varginha","São Paulo · Parelheiros/Grajaú · Terminal sul","","",["Pátio Varginha","Ciclovia Rio Pinheiros"],c9),
 S("MVN","Bruno Covas / Mendes-Vila Natal","São Paulo · Grajaú","","",c9),
 S("GRA","Grajaú","São Paulo · Grajaú","Terminal urbano",["Pátio Grajaú"],c9),
 S("INT","Primavera-Interlagos","São Paulo · Interlagos","","",["Av. Dona Belmira Marin"],c9),
 S("AUT","Autódromo","São Paulo · Interlagos","","",["Rio Jurubatuba","Ponte Jurubatuba"],c9),
 S("JUR","Jurubatuba","São Paulo · Jurubatuba","","",["Ponte Socorro"],c9),
 S("SOC","Socorro","São Paulo · Socorro","","",c9),
 S("SAM","Santo Amaro","São Paulo · Santo Amaro","Linha 5 - Lilás · Terminal Largo Treze",["Ponte Transamérica","Ponte João Dias"],c9),
 S("JOD","João Dias","São Paulo · Santo Amaro","","",["Ponte Laguna"],c9),
 S("GJT","Granja Julieta","São Paulo · Santo Amaro","","",["Ponte Nova do Morumbi"],c9),
 S("MRB","Morumbi","São Paulo · Morumbi","Linha 17 - Ouro (desde 2026)",["Ponte Octávio Frias de Oliveira","Ponte do Morumbi"],c9),
 S("BRR","Berrini","São Paulo · Itaim Bibi","","",["Ponte Eng. Ary Torres"],c9),
 S("VOL","Vila Olímpia","São Paulo · Vila Olímpia","","",["Ciclovia Rio Pinheiros"],c9),
 S("CJD","Cidade Jardim","São Paulo · Itaim Bibi","","",["Ponte Eng. Roberto R. Zuccolo"],c9),
 S("HBR","Hebraica-Rebouças","São Paulo · Pinheiros","Terminal urbano","",c9),
 S("PIN","Pinheiros","São Paulo · Pinheiros","Linha 4 - Amarela · Terminal urbano",["Ponte Eusébio Matoso","Ponte Bernardo Goldfarb"],c9),
 S("USP","Cidade Universitária","São Paulo · Alto de Pinheiros","","",["Marginal Pinheiros","Rio Pinheiros"],c9),
 S("JAG","Villa Lobos-Jaguaré","São Paulo · Jaguaré","","",["Ponte do Jaguaré","Parque Villa-Lobos"],c9),
 S("CEA","Ceasa","São Paulo · Vila Leopoldina","","",c9),
 S("PAL","Presidente Altino","Osasco","Linha 8 - Diamante",["Pátio Presidente Altino"],c9),
 S("OSA","Osasco","Osasco · Terminal norte","Linha 8 - Diamante · Terminais urbano/rodoviário",["Viad. Dona Ignês Coutinho"],c9),
]
LINES["linha-9.html"] = dict(title="LINHA 9 - Esmeralda", color="#0F766E", accent=a9, route="Varginha → Osasco", operator="ViaMobilidade Linhas 8 e 9", stations=st9)

# ---------------- Linha 12 - Safira ----------------
c12 = "#1D4ED8"; a12 = "#60A5FA"
st12 = [
 S("CVN","Calmon Viana","Poá · Terminal leste","Linha 11 - Coral",["Rod. São Paulo-Mogi (SP-66)"], "#F04E23"),
 S("ARC","Aracaré","Itaquaquecetuba","","",["Córrego Itaim"],c12),
 S("IQC","Itaquaquecetuba","Itaquaquecetuba","","",c12),
 S("EMF","Engenheiro Manoel Feio","Itaquaquecetuba","","",["Pátio Manoel Feio","Linha de carga MRS · sentido Rio de Janeiro"],c12),
 S("JRO","Jardim Romano","São Paulo · Itaim Paulista","","",["Córrego Tijuco","Córrego Três Pontes"],c12),
 S("ITI","Itaim Paulista","São Paulo · Itaim Paulista","","",["Viad. Carlito Maia"],c12),
 S("JHE","Jardim Helena-Vila Mara","São Paulo · São Miguel","","",["Viad. da China","Córrego Lageado"],c12),
 S("SMP","São Miguel Paulista","São Paulo · São Miguel","","",["Rio Itaquera","Viad. Jacu-Pêssego"],c12),
 S("ERM","Comendador Ermelino","São Paulo · Ermelino Matarazzo","","",["Estrada de Cumbica"],c12),
 S("USL","USP Leste","São Paulo · Ermelino Matarazzo","","",["Acesso à USP Leste"],c12),
 S("EGO","Engenheiro Goulart","São Paulo · Cangaíba","Linha 13 - Jade",["Eng. Sebastião Gualberto (desativada)"],c12),
 S("TAT","Tatuapé","São Paulo · Tatuapé","Linhas 3 - Vermelha e 11 - Coral",["Viad. Carlos Ferraci"], "#DC2626"),
 S("BAS","Brás","São Paulo · Brás · Terminal oeste","Linhas 3, 10, 11 e Expresso Aeroporto",["Pátio Roosevelt / Oficina Roosevelt","Viad. Bresser","Viad. Guadalajara"], "#2563EB"),
]
LINES["linha-12.html"] = dict(title="LINHA 12 - Safira", color="#1E40AF", accent=a12, route="Calmon Viana → Brás", operator="Trivia Trens (linhas 11, 12 e 13)", stations=st12)

# ---------------- Linha 13 - Jade ----------------
c13 = "#047857"; a13 = "#34D399"
st13 = [
 S("AGU","Aeroporto-Guarulhos","Guarulhos · Terminal leste","","",["Aeromóvel / People Mover p/ Terminais 1, 2 e 3","Passarela p/ Terminal 1","Trens série 2500 com porta-bagagens"],c13),
 S("GCE","Guarulhos-Cecap","Guarulhos · Cecap","","",["Rod. Hélio Smidt (SP-19)","Rod. Presidente Dutra (BR-116)"],c13),
 S("EGO","Engenheiro Goulart","São Paulo · Cangaíba · Terminal do serviço regular","Linha 12 - Safira",["Rio Tietê","Rod. Ayrton Senna (SP-70)"],c13),
 S("LUZ","Luz","São Paulo · Centro · só Expresso Aeroporto","Linhas 1 - Azul e 4 - Amarela · Expresso Aeroporto",["Serviço expresso de hora em hora"], "#DB2777"),
 S("BFU","Palmeiras-Barra Funda","São Paulo · Barra Funda · terminal do Expresso Aeroporto","Linhas 3, 7, 8, 10, 11",["Expresso Aeroporto: BFU → Luz → Cecap → Aeroporto","Brás é parada do expresso só no sentido centro"], "#DC2626"),
]
LINES["linha-13.html"] = dict(title="LINHA 13 - Jade", color="#065F46", accent=a13, route="Aeroporto → Eng. Goulart / Barra Funda (Expresso)", operator="Trivia Trens (linhas 11, 12 e 13)", stations=st13)


# ---------- Detalhe nível Linha 11: MDU, observações e dados técnicos ----------
MDU8 = {"JPR":"5.300","BFU":"97.240","LAP":"20.320","DMO":"17.400","ILE":"15.590","PAL":"7.060","OSA":"36.940","CSA":"9.640","QTU":"6.020","GMC":"14.550","CPB":"25.400","STE":"2.390","AJO":"15.200","BRU":"21.110","JBE":"3.770","JSI":"6.980","JDI":"13.220","SCO":"1.920","ECD":"6.260","IPV":"24.440","SRT":"2.020","AMB":"660","ABU":"2.910"}
OBS8 = {"JPR":"Marco zero da linha · Sala São Paulo ao lado","BFU":"Alguns trens têm esta estação como ponto final no pico","GMC":"Chamava-se KM 21 até 1987","IPV":"Troca para a extensão operacional de Amador Bueno (tarifa gratuita no trecho)","LAP":"Integração com a Linha 7 é em estação separada; há projeto de estação unificada","AMB":"Reconstruída — reabriu em 04/04/2025","ABU":"Extensão comporta trens de 4 carros nas plataformas"}
MDU9 = {"OSA":"16.300","PAL":"3.500","CEA":"5.930","JAG":"11.730","USP":"6.380","PIN":"109.010","HBR":"9.020","CJD":"15.720","VOL":"31.940","BRR":"20.630","MRB":"25.160","GJT":"13.590","JOD":"7.790","SAM":"95.250","SOC":"9.960","JUR":"16.480","AUT":"11.020","INT":"15.690","GRA":"41.270","MVN":"15.770","VAG":"27.860"}
OBS9 = {"PIN":"Alguns trens têm esta estação como ponto final","INT":"Chamava-se apenas Interlagos até 2007","BRR":"Integração com o corredor de ônibus Diadema–Morumbi (EMTU)","GRA":"Integração com o terminal de ônibus Grajaú (SPTrans)","VAG":"Integração com o Terminal Estação Varginha (SPTrans)","JOD":"Inaugurada em 05/11/2021, construída como contrapartida de empreendimento"}
MDU12 = {"BAS":"190.091","TAT":"78.426","EGO":"7.249","USL":"7.117","ERM":"8.644","SMP":"18.271","JHE":"16.289","ITI":"33.895","JRO":"20.816","EMF":"12.974","IQC":"18.037","ARC":"7.897","CVN":"8.792"}
OBS12 = {"BAS":"Expresso Aeroporto só no sentido Palmeiras-Barra Funda","JRO":"Estação mais a leste da cidade de São Paulo","EMF":"Reformada, entregue em julho/2024","EGO":"Nova estação entregue em agosto/2017","SMP":"Nova estação entregue em agosto/2013","CVN":"Projeto de extensão da Linha 12 até Suzano"}
MDU13 = {"EGO":"7.249","GCE":"3.628","AGU":"7.698"}
OBS13 = {"EGO":"Terminal do serviço regular · troca para a Linha 12","GCE":"Tarifada com o Terminal Rodoviário de Guarulhos (EMTU)","AGU":"Translado gratuito ao aeroporto · people mover (aeromóvel) p/ Terminais 1, 2 e 3","LUZ":"Parada do Expresso Aeroporto","BFU":"Terminal do Expresso Aeroporto · partidas de hora em hora, 5h–0h","BAS":"Parada do Expresso só no sentido Barra Funda"}
def apply_detail(cfg, mdu, obs):
    for s in cfg["stations"]:
        if s["code"] in mdu: s["mdu"] = mdu[s["code"]]
        if s["code"] in obs: s["obs"] = obs[s["code"]]
apply_detail(LINES["linha-8.html"], MDU8, OBS8)
apply_detail(LINES["linha-9.html"], MDU9, OBS9)
apply_detail(LINES["linha-12.html"], MDU12, OBS12)
apply_detail(LINES["linha-13.html"], MDU13, OBS13)
LINES["linha-8.html"]["lineinfo"] = "Extensão: 41,6 km (35,28 km Júlio Prestes–Itapevi + 6,33 km da extensão a Amador Bueno) · Bitola: 1.600 mm · Eletrificação: 3 kV DC (catenária) · Sinalização: ATC · Velocidade operacional: até 90 km/h · Intervalo no pico: 6 min (trecho principal) e 30 min (extensão) · Tempo de percurso: 58 min + 12 min · Frota: CAF série 7000 e Alstom série 8900 · Passagens de nível: 2 + 3 (extensão) · Antiga Linha B - Cinza / Linha Oeste da Fepasa, tronco da E. F. Sorocabana (1875)."
LINES["linha-8.html"]["imgprefix"] = "mapas/l8-"
LINES["linha-9.html"]["lineinfo"] = "Extensão: 39,1 km · Bitola: 1.600 mm · Eletrificação: 3 kV DC (catenária) · Sinalização: ATC · Velocidade operacional: até 90 km/h · Frota: Alstom série 8900 · Pátio: Presidente Altino (dividido com a Linha 8) · Trajeto ao longo da Marginal/Rio Pinheiros · Antigo Ramal de Jurubatuba da E. F. Sorocabana, ex-Linha C - Celeste."
LINES["linha-9.html"]["imgprefix"] = "mapas/l9-"
LINES["linha-12.html"]["lineinfo"] = "Extensão: 39 km · Bitola: 1.600 mm · Eletrificação: 3 kV DC (catenária) · Sinalização: ATC · Velocidade operacional: até 90 km/h · Frota: CAF séries 7000, 7500 e 8500 e Alstom série 9000 · Pátios/ abrigos: Roosevelt e Engenheiro São Paulo · É a antiga Variante de Poá da E. F. Central do Brasil (1934), ex-Linha F - Violeta."
LINES["linha-12.html"]["imgprefix"] = "mapas/l12-"
LINES["linha-13.html"]["lineinfo"] = "Extensão: 12,2 km (4,3 km em superfície + 7,9 km em elevado) · Bitola: 1.600 mm · Eletrificação: 3 kV DC (catenária) · Sinalização: ATO (operação automática desde 2021) · Velocidade: até 90 km/h · Frota exclusiva: CRRC série 2500 (com porta-bagagens) · Inaugurada em 31/03/2018, a linha mais curta do sistema · Expresso Aeroporto: de hora em hora, 5h–0h, com integração tarifária."
LINES["linha-13.html"]["imgprefix"] = "mapas/l13-"

for fname, cfg in LINES.items():
    html = TEMPLATE.format(title=cfg["title"], color=cfg["color"], accent=cfg["accent"],
                           route=cfg["route"], operator=cfg["operator"],
                           stations_json=json.dumps(cfg["stations"], ensure_ascii=False, indent=2), lineinfo=cfg.get("lineinfo",""), imgprefix=cfg.get("imgprefix","mapas/x-"))
    (BASE / fname).write_text(html, encoding="utf-8")
    print("gerado", fname, len(cfg["stations"]), "estações")
