#!/usr/bin/env python3
# Local-service demo generator. Palette + content per business; phone optional.
import os, string
from urllib.parse import quote

TEMPLATE = string.Template(r'''<!DOCTYPE html>
<html lang="hu">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>$title</title>
<meta name="description" content="$desc" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@600;700;800&family=Inter:wght@300;400;500;600&display=swap" rel="stylesheet" />
<style>
  :root{--bg:#13161b;--bg2:#1a1e25;--light:#f6f8fa;--light2:#e9edf1;--text:#181b20;--muted:#5b636e;--accent:$accent;--accent2:$accent2}
  *{margin:0;padding:0;box-sizing:border-box}
  html{scroll-behavior:smooth}
  body{font-family:'Inter',system-ui,sans-serif;color:var(--text);background:var(--light);line-height:1.65;-webkit-font-smoothing:antialiased}
  h1,h2,h3{font-family:'Manrope',system-ui,sans-serif;font-weight:800;line-height:1.12;letter-spacing:-.01em}
  a{color:inherit;text-decoration:none}
  .wrap{width:100%;max-width:1160px;margin:0 auto;padding:0 24px}
  .btn{display:inline-block;padding:14px 30px;border-radius:7px;font-weight:700;font-size:.92rem;cursor:pointer;border:2px solid transparent;transition:.22s}
  .btn-primary{background:var(--accent);color:#fff}
  .btn-primary:hover{background:var(--accent2)}
  .btn-ghost{background:transparent;color:#fff;border-color:rgba(255,255,255,.35)}
  .btn-ghost:hover{border-color:var(--accent);color:#fff}
  .eyebrow{display:inline-block;font-size:.78rem;letter-spacing:.18em;text-transform:uppercase;color:var(--accent);font-weight:700;margin-bottom:14px}
  .section{padding:96px 0}
  .section h2{font-size:clamp(1.9rem,4vw,2.7rem);margin-bottom:16px}
  .center{text-align:center}.center .lead{max-width:640px;margin:0 auto}
  .lead{color:var(--muted);font-size:1.06rem;font-weight:300}
  header{position:fixed;top:0;left:0;right:0;z-index:50;transition:.3s}
  header.scrolled{background:rgba(19,22,27,.97);box-shadow:0 6px 28px rgba(0,0,0,.3)}
  .nav{display:flex;align-items:center;justify-content:space-between;padding:18px 0}
  .brand{font-family:'Manrope',sans-serif;font-size:1.3rem;font-weight:800;color:#fff;letter-spacing:-.02em}
  .brand b{color:var(--accent)}
  .nav-links{display:flex;align-items:center;gap:30px}
  .nav-links a{color:#fff;font-size:.9rem;font-weight:600;opacity:.9}
  .nav-links a:hover{color:var(--accent)}
  .nav-links .btn{padding:10px 20px;font-size:.82rem}
  .burger{display:none;flex-direction:column;gap:5px;cursor:pointer;background:none;border:0}
  .burger span{width:26px;height:2px;background:#fff;display:block}
  .hero{min-height:94vh;display:flex;align-items:center;color:#fff;position:relative;background:radial-gradient(circle at 78% 28%,rgba(255,255,255,.07),transparent 42%),linear-gradient(135deg,#0e1116 0%,$heroTint 100%)}
  .hero .inner{max-width:760px;padding:120px 0 60px}
  .hero h1{font-size:clamp(2.5rem,6vw,4.2rem);margin:6px 0 20px}
  .hero h1 span{color:var(--accent)}
  .hero p.tag{font-size:clamp(1.05rem,2.2vw,1.3rem);font-weight:300;color:#d4dae1;max-width:560px;margin-bottom:34px}
  .hero .cta{display:flex;gap:14px;flex-wrap:wrap}
  .hero .meta{margin-top:40px;display:flex;gap:26px;flex-wrap:wrap;font-size:.9rem;color:#c3cbd4}
  .hero .meta b{color:#fff;display:block;font-family:'Manrope',sans-serif}
  .services{background:var(--light)}
  .svc-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:52px}
  .svc{background:#fff;border:1px solid #e4e9ee;border-radius:11px;padding:26px 22px;transition:.25s}
  .svc:hover{transform:translateY(-5px);box-shadow:0 18px 40px rgba(0,0,0,.09);border-color:var(--accent)}
  .svc .ic{font-size:1.8rem;margin-bottom:12px}
  .svc h3{font-size:1.08rem;margin-bottom:8px;font-weight:700}
  .svc p{font-size:.9rem;color:var(--muted)}
  .about{background:var(--bg);color:#fff}
  .about h2{color:#fff}
  .about-grid{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center}
  .about-grid p{color:#c4ccd5;margin-bottom:16px}
  .about-panel{height:340px;border-radius:14px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;text-align:center;padding:30px;background:linear-gradient(150deg,$heroTint,var(--accent))}
  .about-panel .big{font-size:3.4rem}
  .about-panel .claim{font-family:'Manrope',sans-serif;font-weight:800;font-size:1.35rem;color:#fff;max-width:240px}
  .checks{list-style:none;margin-top:22px;display:grid;gap:12px}
  .checks li{display:flex;gap:12px;align-items:flex-start;color:#dbe1e8;font-size:.97rem}
  .checks .ic{color:var(--accent);font-weight:800}
  .strip{background:var(--accent);color:#fff;padding:34px 0}
  .strip .wrap{display:flex;justify-content:space-around;flex-wrap:wrap;gap:24px;text-align:center}
  .strip .n{font-family:'Manrope',sans-serif;font-size:1.55rem;font-weight:800}
  .strip .l{font-size:.85rem;opacity:.92}
  .contact{background:var(--light2)}
  .c-grid{display:grid;grid-template-columns:1fr 1fr;gap:50px;margin-top:46px}
  .c-form{display:grid;gap:14px}
  .c-form .row{display:grid;grid-template-columns:1fr 1fr;gap:14px}
  .c-form input,.c-form textarea{width:100%;padding:14px 16px;border:1px solid #ccd4dc;border-radius:7px;font-family:inherit;font-size:.95rem;background:#fff}
  .c-form input:focus,.c-form textarea:focus{outline:none;border-color:var(--accent)}
  .c-side{display:flex;flex-direction:column;gap:20px}
  .info-line{display:flex;gap:14px;align-items:flex-start}
  .info-line .ic{color:var(--accent);font-size:1.2rem;margin-top:2px}
  .info-line b{display:block;font-family:'Manrope',sans-serif}
  .info-line span{color:var(--muted);font-size:.95rem}
  .map{flex:1;min-height:210px;border:0;border-radius:8px;filter:grayscale(.2)}
  .ok-msg{display:none;background:#e7f3e3;color:#2f6d31;padding:14px;border-radius:7px;font-size:.92rem}
  footer{background:var(--bg);color:rgba(255,255,255,.72);padding:58px 0 26px}
  .foot-grid{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:38px;margin-bottom:36px}
  footer .brand{display:block;margin-bottom:12px;font-size:1.35rem}
  footer h4{color:var(--accent);font-size:.82rem;letter-spacing:.1em;text-transform:uppercase;margin-bottom:14px}
  footer ul{list-style:none;display:grid;gap:8px;font-size:.93rem}
  footer a:hover{color:var(--accent)}
  .foot-bottom{border-top:1px solid rgba(255,255,255,.1);padding-top:20px;display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px;font-size:.82rem;color:rgba(255,255,255,.5)}
  .demo-badge{position:fixed;bottom:16px;right:16px;z-index:60;background:var(--accent);color:#fff;font-size:.72rem;letter-spacing:.1em;text-transform:uppercase;padding:8px 14px;border-radius:30px;box-shadow:0 8px 22px rgba(0,0,0,.3)}
  .reveal{opacity:0;transform:translateY(24px);transition:.65s ease}.reveal.in{opacity:1;transform:none}
  @media(max-width:900px){.svc-grid{grid-template-columns:1fr 1fr}.about-grid,.c-grid{grid-template-columns:1fr;gap:32px}.about-panel{height:240px}}
  @media(max-width:600px){.section{padding:66px 0}.svc-grid,.c-form .row{grid-template-columns:1fr}.nav-links{position:fixed;inset:0 0 0 auto;width:80%;max-width:320px;background:var(--bg2);flex-direction:column;justify-content:center;gap:24px;transform:translateX(100%);transition:.3s;padding:40px}.nav-links.open{transform:none}.burger{display:flex}.hero .meta{gap:18px}}
</style>
</head>
<body>
<header id="hdr"><div class="wrap nav">
  <a href="#top" class="brand">$brand</a>
  <nav class="nav-links" id="navlinks">
    <a href="#services">Szolgáltatások</a><a href="#about">Rólunk</a><a href="#contact">Kapcsolat</a>
    <a href="#contact" class="btn btn-primary">$cta_label</a>
  </nav>
  <button class="burger" id="burger" aria-label="Menü"><span></span><span></span><span></span></button>
</div></header>
<section class="hero" id="top"><div class="wrap"><div class="inner">
  <span class="eyebrow">$eyebrow</span><h1>$hero_h1</h1><p class="tag">$hero_tag</p>
  <div class="cta"><a href="#contact" class="btn btn-primary">$cta_label</a><a href="#services" class="btn btn-ghost">Szolgáltatásaink</a></div>
  <div class="meta">$hero_meta_html</div>
</div></div></section>
<section class="section services" id="services">
  <div class="wrap center"><span class="eyebrow">Szolgáltatások</span><h2>Amiben segítünk</h2><p class="lead">Teljes körű ellátás egy helyen, Óbudán.</p></div>
  <div class="wrap svc-grid">$services_html</div>
</section>
<section class="section about" id="about"><div class="wrap about-grid">
  <div class="reveal"><span class="eyebrow">Rólunk</span><h2>$about_h2</h2>$about_html<ul class="checks">$checks_html</ul></div>
  <div class="about-panel reveal"><div class="big">$about_icon</div><div class="claim">$about_claim</div></div>
</div></section>
<section class="strip"><div class="wrap">$strip_html</div></section>
<section class="section contact" id="contact">
  <div class="wrap center"><span class="eyebrow">Kapcsolat</span><h2>$cta_label</h2><p class="lead">$form_intro</p></div>
  <div class="wrap c-grid">
    <form class="c-form reveal" id="cForm">
      <div class="row"><input type="text" placeholder="Név" required /><input type="tel" placeholder="Telefonszám" /></div>
      <div class="row"><input type="email" placeholder="E-mail" required /><input type="text" placeholder="Tárgy" /></div>
      <textarea rows="4" placeholder="Üzenet"></textarea>
      <button type="submit" class="btn btn-primary">$form_submit</button>
      <div class="ok-msg" id="okMsg">Köszönjük! Hamarosan felvesszük Önnel a kapcsolatot.</div>
    </form>
    <div class="c-side reveal">
      $contact_lines_html
      <iframe class="map" loading="lazy" src="https://www.google.com/maps?q=$map_q&output=embed"></iframe>
    </div>
  </div>
</section>
<footer><div class="wrap">
  <div class="foot-grid">
    <div><span class="brand">$brand</span><p style="font-size:.92rem;max-width:300px">$foot_desc</p></div>
    <div><h4>Szolgáltatások</h4><ul>$foot_services_html</ul></div>
    <div><h4>Kapcsolat</h4><ul>$foot_contact_html</ul></div>
  </div>
  <div class="foot-bottom"><span>&copy; 2026 $brand_plain. Minden jog fenntartva.</span><span>Bemutató (demó) verzió</span></div>
</div></footer>
<div class="demo-badge">Demó verzió</div>
<script>
  var hdr=document.getElementById('hdr');window.addEventListener('scroll',function(){hdr.classList.toggle('scrolled',window.scrollY>40);});
  var burger=document.getElementById('burger'),links=document.getElementById('navlinks');
  burger.addEventListener('click',function(){links.classList.toggle('open');});
  links.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){links.classList.remove('open');});});
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{threshold:.12});
  document.querySelectorAll('.reveal').forEach(function(el){io.observe(el);});
  document.getElementById('cForm').addEventListener('submit',function(ev){ev.preventDefault();document.getElementById('okMsg').style.display='block';this.querySelector('button').textContent='Elküldve';});
</script>
</body>
</html>
''')

def svc(items): return ''.join('<div class="svc reveal"><div class="ic">%s</div><h3>%s</h3><p>%s</p></div>'%(i,n,d) for i,n,d in items)
def checks(items): return ''.join('<li><span class="ic">&#10003;</span> %s</li>'%c for c in items)
def paras(items): return ''.join('<p>%s</p>'%p for p in items)
def footsvc(items): return ''.join('<li><a href="#services">%s</a></li>'%n for i,n,d in items[:4])
def strip_html(items): return ''.join('<div><div class="n">%s</div><div class="l">%s</div></div>'%(a,b) for a,b in items)
def hero_meta(b):
    first=(b['phone'],'Hívjon minket') if b.get('phone') else (b['email'],'Írjon nekünk')
    items=[first,(b['hours_short'],'Nyitvatartás'),(b['addr_short'],'Óbuda')]
    return ''.join('<div><b>%s</b>%s</div>'%(v,l) for v,l in items)
def contact_lines(b):
    L=[('&#128205;','Cím',b['addr_full'])]
    if b.get('phone'): L.append(('&#128222;','Telefon','<a href="tel:%s">%s</a>'%(b['phone_href'],b['phone'])))
    L.append(('&#9993;','E-mail','<a href="mailto:%s">%s</a>'%(b['email'],b['email'])))
    L.append(('&#128336;','Nyitvatartás',b['hours']))
    return ''.join('<div class="info-line"><span class="ic">%s</span><div><b>%s</b><span>%s</span></div></div>'%(ic,t,v) for ic,t,v in L)
def foot_contact(b):
    L=['<li>%s</li>'%b['addr_full']]
    if b.get('phone'): L.append('<li><a href="tel:%s">%s</a></li>'%(b['phone_href'],b['phone']))
    L.append('<li><a href="mailto:%s">%s</a></li>'%(b['email'],b['email']))
    L.append('<li>%s</li>'%b['hours'])
    return ''.join(L)

ACC = dict(accent='#2563a8', accent2='#1d4f8a', heroTint='#0f2747', eyebrow='Óbuda, III. kerület',
  cta_label='Ajánlatkérés', hours='Ügyfélfogadás egyeztetéssel', hours_short='Egyeztetés szerint',
  about_h2='Pontos könyvelés, nyugodt háttér', about_icon='&#128202;', about_claim='Pontos számok, nyugodt Ön',
  about_html=paras(['Irodánk teljes körű könyvelési és bérszámfejtési szolgáltatást nyújt óbudai vállalkozásoknak, a kisebb cégektől az egyéni vállalkozókig.','A pontos határidők és átlátható díjak mellett személyes kapcsolattartásra törekszünk, hogy Ön a vállalkozására koncentrálhasson.']),
  checks_html=checks(['Pontos határidők','Átlátható díjak','Személyes kapcsolattartás','Online ügyintézés']),
  strip=[('Pontos','Határidők betartva'),('Átlátható','Díjak meglepetés nélkül'),('Személyes','Valódi kapcsolattartás'),('Online','Papírmentes ügyintézés')],
  form_intro='Kérjen ajánlatot, hamarosan jelentkezünk.', form_submit='Ajánlatkérés küldése',
  _svc=[('&#128202;','Könyvelés','Teljes körű könyvelés vállalkozásoknak.'),('&#129534;','Bérszámfejtés','Pontos bérszámfejtés és járulékkezelés.'),('&#128188;','Adótanácsadás','Naprakész adózási tanácsadás.'),('&#127970;','Cégalapítás','Segítség a cégalapítás minden lépésében.'),('&#129518;','ÁFA-bevallás','Pontos ÁFA- és adóbevallások.'),('&#128200;','Beszámoló','Éves beszámoló elkészítése.'),('&#128221;','Munkaügy','Munkaügyi adminisztráció kézben tartva.'),('&#128187;','Online ügyintézés','Papírmentes, online dokumentumkezelés.')])

BUSINESSES = [
 dict(accent='#13a8b3', accent2='#0f8a94', heroTint='#093e44', slug='aquadent',
   brand='AquaDent <b>Fogászat</b>', brand_plain='AquaDent Fogászat',
   title='AquaDent Fogászat - Korszerű fogászati ellátás Óbudán',
   desc='AquaDent fogászat és szájsebészet Óbudán: szűrés, fogfehérítés, esztétikai tömés, fogpótlás, implantátum. Kíméletes, korszerű ellátás.',
   eyebrow='Óbuda, Római-part', hero_h1='Egészséges <span>mosoly</span> Óbudán',
   hero_tag='Korszerű, kíméletes fogászati ellátás a Római-parton. Modern eszközök, nyugodt légkör, rugalmas időpontok.',
   cta_label='Időpontfoglalás', phone='+36 1 533 3444', phone_href='+3615333444', email='aquadent@aquadent.hu',
   addr_full='1031 Budapest, Dósa utca 10/b', addr_short='Dósa utca 10/b',
   hours='Időpont egyeztetés alapján', hours_short='Egyeztetés szerint',
   map_addr='AquaDent fogászat Dósa utca 10 Budapest 1031',
   about_h2='Korszerű ellátás, kíméletes kezelés', about_icon='&#129463;', about_claim='Egészséges mosoly, nyugodt kezelés',
   about_html=paras(['Fogászatunk a Római-parton várja pácienseit korszerű, kíméletes ellátással. Célunk, hogy a kezelés kényelmes és fájdalommentes legyen.','A szűréstől az esztétikai kezelésekig és a fogpótlásig mindent egy helyen elvégzünk, modern eszközökkel és személyre szabott figyelemmel.']),
   checks_html=checks(['Fájdalommentes kezelés','Korszerű eszközök','Rugalmas időpontok','Átlátható árak']),
   strip=[('Korszerű','Modern eszközök'),('Kíméletes','Fájdalommentes kezelés'),('Rugalmas','Könnyű időpontok'),('Óbudai','A Római-parton')],
   form_intro='Foglaljon időpontot vagy kérdezzen, hamarosan visszajelzünk.', form_submit='Időpontkérés küldése',
   foot_desc='Korszerű fogászati ellátás Óbudán, a Római-parton. Kíméletes kezelés, modern eszközök.',
   _svc=[('&#129463;','Fogászati szűrés','Alapos vizsgálat és állapotfelmérés a megelőzésért.'),('&#10024;','Fogfehérítés','Biztonságos, látványos fogfehérítés szakszerűen.'),('&#128295;','Esztétikai tömés','Modern, esztétikus tömések kíméletesen.'),('&#128081;','Korona és fogpótlás','Tartós koronák és precíz fogpótlások.'),('&#128137;','Szájsebészet','Foghúzás és kisebb szájsebészeti beavatkozások.'),('&#129463;','Implantátum','Implantátumok a hiányzó fogak pótlására.'),('&#129523;','Szájhigiénia','Fogkő-eltávolítás és professzionális tisztítás.'),('&#128118;','Gyermekfogászat','Gyengéd ellátás a legkisebbeknek is.')]),
 dict(accent='#2f9e63', accent2='#24804f', heroTint='#123d28', slug='buza',
   brand='Búza Utcai <b>Állatorvos</b>', brand_plain='Búza Utcai Állatorvosi Rendelő',
   title='Búza Utcai Állatorvosi Rendelő - Gondoskodás Óbudán',
   desc='Búza Utcai Állatorvosi Rendelő Óbudán: általános vizsgálat, védőoltások, labordiagnosztika, kisműtétek, chipbeültetés. Empatikus ellátás.',
   eyebrow='Óbuda, 1033 Budapest', hero_h1='Gondoskodás a <span>kedvencéről</span>',
   hero_tag='Empatikus állatorvosi ellátás a Búza utcában. A család minden tagjának, helyben, Óbudán.',
   cta_label='Időpontfoglalás', phone='+36 30 013 2318', phone_href='+36300132318', email='rendelo@buzapet.hu',
   addr_full='1033 Budapest, Búza u. 10.', addr_short='Búza u. 10.',
   hours='Időpont egyeztetés alapján', hours_short='Egyeztetés szerint',
   map_addr='Búza utcai állatorvosi rendelő Búza u 10 Budapest 1033',
   about_h2='A kedvencek jó kezekben', about_icon='&#128062;', about_claim='A kedvencek jó kezekben',
   about_html=paras(['Rendelőnk a Búza utcában empatikus, gondos ellátást nyújt kutyáknak, macskáknak és kisállatoknak egyaránt.','Az általános vizsgálattól a védőoltásokon át a labordiagnosztikáig és a kisműtétekig mindent helyben elvégzünk, nyugodt, állatbarát környezetben.']),
   checks_html=checks(['Empatikus, állatbarát ellátás','Korszerű diagnosztika','Rugalmas időpontok','Helyben, Óbudán']),
   strip=[('Empatikus','Állatbarát ellátás'),('Korszerű','Modern diagnosztika'),('Helyi','A Búza utcában'),('Rugalmas','Könnyű időpontok')],
   form_intro='Foglaljon időpontot kedvencének, hamarosan jelentkezünk.', form_submit='Időpontkérés küldése',
   foot_desc='Empatikus állatorvosi ellátás Óbudán, a Búza utcában. A kedvencek jó kezekben.',
   _svc=[('&#129658;','Általános vizsgálat','Alapos kivizsgálás és állapotfelmérés.'),('&#128137;','Védőoltások','Kötelező és ajánlott védőoltások.'),('&#128300;','Labordiagnosztika','Vér- és egyéb laborvizsgálatok helyben.'),('&#129463;','Állatfogászat','Fogkő-eltávolítás és szájápolás.'),('&#128062;','Chipbeültetés','Mikrochip beültetése és regisztráció.'),('&#9986;','Kisműtétek','Kisebb sebészeti beavatkozások.'),('&#129460;','Ultrahang','Ultrahangos vizsgálatok diagnózishoz.'),('&#128054;','Parazita-mentesítés','Bolha-, kullancs- és féregtelenítés.')]),
 dict(ACC, slug='optima', brand='Optima Ratio <b>Könyvelő</b>', brand_plain='Optima Ratio Könyvelő Iroda',
   title='Optima Ratio Könyvelő Iroda - Megbízható könyvelés Óbudán',
   desc='Optima Ratio könyvelő iroda Óbudán: könyvelés, bérszámfejtés, adótanácsadás, cégalapítás. Pontos határidők, átlátható díjak.',
   hero_h1='Megbízható <span>könyvelés</span> Óbudán', hero_tag='Pontos könyvelés és adótanácsadás óbudai vállalkozásoknak, átlátható díjakkal.',
   email='optimaratiokft@gmail.com', addr_full='1035 Budapest, Búvár u. 3.', addr_short='Búvár u. 3.',
   map_addr='Búvár u 3 Budapest 1035', foot_desc='Megbízható könyvelés és adótanácsadás Óbudán. Pontos határidők, átlátható díjak.'),
 dict(ACC, slug='kontir', brand='KONTIR-SPIRIT <b>Könyvelő</b>', brand_plain='KONTIR-SPIRIT Könyvelő',
   title='KONTIR-SPIRIT Könyvelő - Könyvelés Óbudán',
   desc='KONTIR-SPIRIT könyvelő iroda Óbudán: könyvelés, bérszámfejtés, adótanácsadás, cégalapítás. Személyes odafigyelés.',
   hero_h1='Könyvelés Óbudán, <span>nyugodt háttérrel</span>', hero_tag='Teljes körű könyvelés és bérszámfejtés a Szentendrei úton, személyes odafigyeléssel.',
   email='kontirspirit@gmail.com', addr_full='1035 Budapest, Szentendrei út 22.', addr_short='Szentendrei út 22.',
   map_addr='Szentendrei út 22 Budapest 1035', foot_desc='Teljes körű könyvelés Óbudán, a Szentendrei úton. Személyes odafigyelés.'),
 dict(ACC, slug='tavugyvitel', brand='Távügyvitel <b>Könyvelő</b>', brand_plain='Távügyvitel Könyvelő',
   title='Távügyvitel - Online könyvelés Óbudán, korlátlan tanácsadással',
   desc='Távügyvitel online könyvelés Óbudán: könyvelés, bérszámfejtés, adótanácsadás korlátlan tanácsadással. Több idő a vállalkozására.',
   hero_h1='Online <span>könyvelés</span>, korlátlan tanácsadás', hero_tag='Modern, online könyvelés óbudai székhellyel. Papírmunka helyett több idő a vállalkozására.',
   email='info@tavugyvitel.hu', addr_full='1031 Budapest, Nánási út 16/A', addr_short='Nánási út 16/A',
   map_addr='Nánási út 16 Budapest 1031', foot_desc='Modern, online könyvelés Óbudán. Korlátlan tanácsadás, papírmentes ügyintézés.'),
]

for b in BUSINESSES:
    b['services_html']=svc(b['_svc'])
    b['foot_services_html']=footsvc(b['_svc'])
    b['strip_html']=strip_html(b['strip'])
    b['hero_meta_html']=hero_meta(b)
    b['contact_lines_html']=contact_lines(b)
    b['foot_contact_html']=foot_contact(b)
    b['map_q']=quote(b['map_addr'])
    html=TEMPLATE.safe_substitute(b)
    d='/home/beni/freelance/demos/'+b['slug']
    os.makedirs(d,exist_ok=True)
    open(d+'/index.html','w',encoding='utf-8').write(html)
    print('wrote', b['slug'], len(html),'bytes')
