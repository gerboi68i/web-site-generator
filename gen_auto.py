#!/usr/bin/env python3
# Auto-shop demo generator. Add a business dict, run, get a personalized single-file site.
import os, string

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
  :root{--bg:#13161b;--bg2:#1a1e25;--light:#f5f7f9;--light2:#e9edf1;--text:#181b20;--muted:#5b636e;--accent:#ff6a2b;--accent2:#e8551c;--line:rgba(255,106,43,.25)}
  *{margin:0;padding:0;box-sizing:border-box}
  html{scroll-behavior:smooth}
  body{font-family:'Inter',system-ui,sans-serif;color:var(--text);background:var(--light);line-height:1.65;-webkit-font-smoothing:antialiased}
  h1,h2,h3{font-family:'Manrope',system-ui,sans-serif;font-weight:800;line-height:1.12;letter-spacing:-.01em}
  a{color:inherit;text-decoration:none}
  .wrap{width:100%;max-width:1160px;margin:0 auto;padding:0 24px}
  .btn{display:inline-block;padding:14px 30px;border-radius:6px;font-weight:700;font-size:.92rem;cursor:pointer;border:2px solid transparent;transition:.22s}
  .btn-primary{background:var(--accent);color:#fff}
  .btn-primary:hover{background:var(--accent2)}
  .btn-ghost{background:transparent;color:#fff;border-color:rgba(255,255,255,.35)}
  .btn-ghost:hover{border-color:var(--accent);color:var(--accent)}
  .eyebrow{display:inline-block;font-size:.78rem;letter-spacing:.18em;text-transform:uppercase;color:var(--accent);font-weight:700;margin-bottom:14px}
  .section{padding:96px 0}
  .section h2{font-size:clamp(1.9rem,4vw,2.8rem);margin-bottom:16px}
  .center{text-align:center}
  .center .lead{max-width:640px;margin:0 auto}
  .lead{color:var(--muted);font-size:1.06rem;font-weight:300}
  header{position:fixed;top:0;left:0;right:0;z-index:50;transition:.3s}
  header.scrolled{background:rgba(19,22,27,.97);box-shadow:0 6px 28px rgba(0,0,0,.3)}
  .nav{display:flex;align-items:center;justify-content:space-between;padding:18px 0}
  .brand{font-family:'Manrope',sans-serif;font-size:1.32rem;font-weight:800;color:#fff;letter-spacing:-.02em}
  .brand b{color:var(--accent)}
  .nav-links{display:flex;align-items:center;gap:30px}
  .nav-links a{color:#fff;font-size:.9rem;font-weight:600;opacity:.9}
  .nav-links a:hover{color:var(--accent)}
  .nav-links .btn{padding:10px 20px;font-size:.82rem}
  .burger{display:none;flex-direction:column;gap:5px;cursor:pointer;background:none;border:0}
  .burger span{width:26px;height:2px;background:#fff;display:block}
  .hero{min-height:96vh;display:flex;align-items:center;color:#fff;position:relative;background:linear-gradient(rgba(15,18,22,.72),rgba(15,18,22,.86)),#1a1e25;background-image:linear-gradient(rgba(15,18,22,.74),rgba(15,18,22,.9)),url('https://images.unsplash.com/photo-1486006920555-c77dcf18193c?auto=format&fit=crop&w=1700&q=80');background-size:cover;background-position:center}
  .hero .inner{max-width:760px;padding:120px 0 60px}
  .hero h1{font-size:clamp(2.6rem,6.5vw,4.4rem);margin:6px 0 20px}
  .hero h1 span{color:var(--accent)}
  .hero p.tag{font-size:clamp(1.05rem,2.2vw,1.3rem);font-weight:300;color:#d4dae1;max-width:560px;margin-bottom:34px}
  .hero .cta{display:flex;gap:14px;flex-wrap:wrap}
  .hero .meta{margin-top:40px;display:flex;gap:26px;flex-wrap:wrap;font-size:.92rem;color:#c3cbd4}
  .hero .meta b{color:#fff;display:block;font-family:'Manrope',sans-serif}
  .services{background:var(--light)}
  .svc-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:52px}
  .svc{background:#fff;border:1px solid #e4e9ee;border-radius:10px;padding:26px 22px;transition:.25s}
  .svc:hover{transform:translateY(-5px);box-shadow:0 18px 40px rgba(0,0,0,.09);border-color:var(--accent)}
  .svc .ic{font-size:1.8rem;margin-bottom:12px}
  .svc h3{font-size:1.1rem;margin-bottom:8px;font-weight:700}
  .svc p{font-size:.9rem;color:var(--muted)}
  .about{background:var(--bg);color:#fff}
  .about h2{color:#fff}
  .about-grid{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center}
  .about-grid p{color:#c4ccd5;margin-bottom:16px}
  .about-img{height:380px;border-radius:10px;background:#262b33 center/cover;background-image:url('https://images.unsplash.com/photo-1487754180451-c456f719a1fc?auto=format&fit=crop&w=900&q=80')}
  .checks{list-style:none;margin-top:22px;display:grid;gap:12px}
  .checks li{display:flex;gap:12px;align-items:flex-start;color:#dbe1e8;font-size:.97rem}
  .checks .ic{color:var(--accent);font-weight:800}
  .strip{background:var(--accent);color:#fff;padding:34px 0}
  .strip .wrap{display:flex;justify-content:space-around;flex-wrap:wrap;gap:24px;text-align:center}
  .strip .n{font-family:'Manrope',sans-serif;font-size:1.7rem;font-weight:800}
  .strip .l{font-size:.85rem;opacity:.92}
  .contact{background:var(--light2)}
  .c-grid{display:grid;grid-template-columns:1fr 1fr;gap:50px;margin-top:46px}
  .c-form{display:grid;gap:14px}
  .c-form .row{display:grid;grid-template-columns:1fr 1fr;gap:14px}
  .c-form input,.c-form textarea{width:100%;padding:14px 16px;border:1px solid #ccd4dc;border-radius:6px;font-family:inherit;font-size:.95rem;background:#fff}
  .c-form input:focus,.c-form textarea:focus{outline:none;border-color:var(--accent)}
  .c-side{display:flex;flex-direction:column;gap:20px}
  .info-line{display:flex;gap:14px;align-items:flex-start}
  .info-line .ic{color:var(--accent);font-size:1.2rem;margin-top:2px}
  .info-line b{display:block;font-family:'Manrope',sans-serif}
  .info-line span{color:var(--muted);font-size:.95rem}
  .map{flex:1;min-height:220px;border:0;border-radius:8px;filter:grayscale(.25)}
  .ok-msg{display:none;background:#e7f3e3;color:#2f6d31;padding:14px;border-radius:6px;font-size:.92rem}
  footer{background:var(--bg);color:rgba(255,255,255,.72);padding:58px 0 26px}
  .foot-grid{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:38px;margin-bottom:36px}
  footer .brand{display:block;margin-bottom:12px;font-size:1.4rem}
  footer h4{color:var(--accent);font-size:.82rem;letter-spacing:.1em;text-transform:uppercase;margin-bottom:14px}
  footer ul{list-style:none;display:grid;gap:8px;font-size:.93rem}
  footer a:hover{color:var(--accent)}
  .foot-bottom{border-top:1px solid rgba(255,255,255,.1);padding-top:20px;display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px;font-size:.82rem;color:rgba(255,255,255,.5)}
  .demo-badge{position:fixed;bottom:16px;right:16px;z-index:60;background:var(--accent);color:#fff;font-size:.72rem;letter-spacing:.1em;text-transform:uppercase;padding:8px 14px;border-radius:30px;box-shadow:0 8px 22px rgba(0,0,0,.3)}
  .reveal{opacity:0;transform:translateY(24px);transition:.65s ease}
  .reveal.in{opacity:1;transform:none}
  @media(max-width:900px){.svc-grid{grid-template-columns:1fr 1fr}.about-grid,.c-grid{grid-template-columns:1fr;gap:32px}.about-img{height:280px}}
  @media(max-width:600px){.section{padding:66px 0}.svc-grid,.c-form .row{grid-template-columns:1fr}.nav-links{position:fixed;inset:0 0 0 auto;width:80%;max-width:320px;background:var(--bg2);flex-direction:column;justify-content:center;gap:24px;transform:translateX(100%);transition:.3s;padding:40px}.nav-links.open{transform:none}.burger{display:flex}.hero .meta{gap:18px}}
</style>
</head>
<body>
<header id="hdr"><div class="wrap nav">
  <a href="#top" class="brand">$brand</a>
  <nav class="nav-links" id="navlinks">
    <a href="#services">Szolgáltatások</a>
    <a href="#about">Rólunk</a>
    <a href="#contact">Kapcsolat</a>
    <a href="#contact" class="btn btn-primary">Időpontfoglalás</a>
  </nav>
  <button class="burger" id="burger" aria-label="Menü"><span></span><span></span><span></span></button>
</div></header>
<section class="hero" id="top"><div class="wrap"><div class="inner">
  <span class="eyebrow">$eyebrow</span>
  <h1>$hero_h1</h1>
  <p class="tag">$hero_tag</p>
  <div class="cta"><a href="#contact" class="btn btn-primary">Időpontfoglalás</a><a href="#services" class="btn btn-ghost">Szolgáltatásaink</a></div>
  <div class="meta"><div><b>$phone</b>Hívjon minket</div><div><b>$hours_short</b>Nyitvatartás</div><div><b>$addr_short</b>Óbuda</div></div>
</div></div></section>
<section class="section services" id="services">
  <div class="wrap center"><span class="eyebrow">Szolgáltatások</span><h2>Egy helyen minden, amire autójának szüksége van</h2><p class="lead">A kisebb javításoktól a teljes körű szervizig, márkától függetlenül.</p></div>
  <div class="wrap svc-grid">$services_html</div>
</section>
<section class="section about" id="about"><div class="wrap about-grid">
  <div class="reveal"><span class="eyebrow">Rólunk</span><h2>$about_h2</h2>$about_html<ul class="checks">$checks_html</ul></div>
  <div class="about-img reveal"></div>
</div></section>
<section class="strip"><div class="wrap">
  <div><div class="n">Modern eszközök</div><div class="l">Pontos munkavégzés</div></div>
  <div><div class="n">Átlátható árak</div><div class="l">Meglepetések nélkül</div></div>
  <div><div class="n">Garancia</div><div class="l">Az elvégzett munkára</div></div>
  <div><div class="n">Pontos időpontok</div><div class="l">Gyors ügyintézés</div></div>
</div></section>
<section class="section contact" id="contact">
  <div class="wrap center"><span class="eyebrow">Kapcsolat</span><h2>Kérjen időpontot vagy ajánlatot</h2><p class="lead">Töltse ki az űrlapot, vagy hívjon minket.</p></div>
  <div class="wrap c-grid">
    <form class="c-form reveal" id="cForm">
      <div class="row"><input type="text" placeholder="Név" required /><input type="tel" placeholder="Telefonszám" required /></div>
      <div class="row"><input type="text" placeholder="Autó típusa" /><input type="text" placeholder="Rendszám (opcionális)" /></div>
      <textarea rows="4" placeholder="Miben segíthetünk?"></textarea>
      <button type="submit" class="btn btn-primary">Üzenet küldése</button>
      <div class="ok-msg" id="okMsg">Köszönjük! Hamarosan felvesszük Önnel a kapcsolatot.</div>
    </form>
    <div class="c-side reveal">
      <div class="info-line"><span class="ic">&#128205;</span><div><b>Cím</b><span>$addr_full</span></div></div>
      <div class="info-line"><span class="ic">&#128222;</span><div><b>Telefon</b><span><a href="tel:$phone_href">$phone</a></span></div></div>
      <div class="info-line"><span class="ic">&#9993;</span><div><b>E-mail</b><span><a href="mailto:$email">$email</a></span></div></div>
      <div class="info-line"><span class="ic">&#128336;</span><div><b>Nyitvatartás</b><span>$hours</span></div></div>
      <iframe class="map" loading="lazy" src="https://www.google.com/maps?q=$map_q&output=embed"></iframe>
    </div>
  </div>
</section>
<footer><div class="wrap">
  <div class="foot-grid">
    <div><span class="brand">$brand</span><p style="font-size:.92rem;max-width:300px">$foot_desc</p></div>
    <div><h4>Szolgáltatások</h4><ul>$foot_services_html</ul></div>
    <div><h4>Kapcsolat</h4><ul><li>$addr_full</li><li><a href="tel:$phone_href">$phone</a></li><li><a href="mailto:$email">$email</a></li><li>$hours</li></ul></div>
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

def svc(items):
    return ''.join('<div class="svc reveal"><div class="ic">%s</div><h3>%s</h3><p>%s</p></div>' % (i,n,d) for i,n,d in items)
def checks(items):
    return ''.join('<li><span class="ic">&#10003;</span> %s</li>' % c for c in items)
def paras(items):
    return ''.join('<p>%s</p>' % p for p in items)
def footsvc(items):
    return ''.join('<li><a href="#services">%s</a></li>' % n for i,n,d in items[:4])

BUSINESSES = [
 dict(slug='kedvenc', brand='Kedvenc <b>Autószerviz</b>', brand_plain='Kedvenc Autószerviz',
   title='Kedvenc Autószerviz - Gyorsszerviz és autójavítás Óbudán',
   desc='Kedvenc Autószerviz Óbudán: gyorsszerviz, olajcsere, fékszerviz, diagnosztika, állapotfelmérés. Garancia, modern eszközök.',
   eyebrow='Óbuda, 1037 Budapest', hero_h1='Gyors, megbízható <span>autószerviz</span>',
   hero_tag='Gyorsszerviztől a teljes körű javításig Óbudán. Pörgősen dolgozunk, jó minőségű alkatrészekkel, garanciával.',
   phone='06 70 544 4555', phone_href='+36705444555', email='szerviz@akedvenc.hu',
   addr_full='1037 Budapest, Bécsi út 277.', addr_short='Bécsi út 277.',
   hours='Hétfő - Péntek: 08:00 - 17:00', hours_short='H-P 08:00-17:00',
   map_q='Kedvenc%20Aut%C3%B3szerviz%20B%C3%A9csi%20%C3%BAt%20277%20Budapest',
   about_h2='Gyors munka, amiben megbízhat',
   about_html=paras(['Csak egy gyors olajcserére vágyik? Jöjjön! Pörgősen dolgozunk, és kizárólag jó minőségű alkatrészeket használunk, munkánkra garanciát vállalunk.','Gyors állapotfelmérésünkön átnézzük autója legfontosabb részeit, hogy ne érjék kellemetlen meglepetések. Használt autó vásárlása előtt is segítünk szakszerű állapotfelméréssel.']),
   checks_html=checks(['Gyorsszerviz, rövid határidővel','Jó minőségű alkatrészek','Garancia az elvégzett munkára','Műszeres diagnosztika']),
   _svc=[('&#129704;','Gyors olajcsere','Motorolaj- és szűrőcsere röviden, a gyártói előírások szerint.'),('&#128721;','Féktárcsák, fékbetétek','Betétek, tárcsák és fékcsövek ellenőrzése és cseréje.'),('&#128267;','Akkumulátor ellenőrzés','Akkumulátor tesztelése és csere szükség esetén.'),('&#128187;','Műszeres diagnosztika','Számítógépes hibakeresés a pontos javításért.'),('&#128295;','Gyorsszerviz','Gyors, megbízható javítás rövid várakozással.'),('&#128269;','Állapotfelmérés','Autó átnézése a meglepetések elkerüléséért.'),('&#128663;','Használt autó felmérés','Vásárlás előtti szakszerű állapotfelmérés.'),('&#128736;','Karosszéria','Karosszéria-javítás és kapcsolódó munkák.')]),
 dict(slug='kecskes', brand='Kecskés <b>Szerviz</b>', brand_plain='Kecskés Szerviz',
   title='Kecskés Szerviz - Teljes körű autójavítás és műszaki vizsga Óbudán',
   desc='Kecskés Szerviz Óbudán: műszaki vizsga, klímatöltés, gumiszerviz, futómű, váltó- és kormányműjavítás. Teljes körű gépjárműjavítás.',
   eyebrow='Óbuda, 1037 Budapest', hero_h1='Teljes körű <span>gépjárműjavítás</span>',
   hero_tag='Műszaki vizsgától a váltójavításig - személyautó és kisteherautó szerviz Óbudán, modern eszközökkel.',
   phone='06 70 635 9398', phone_href='+36706359398', email='info@kecskesszerviz.hu',
   addr_full='1037 Budapest, Pomázi út 5.', addr_short='Pomázi út 5.',
   hours='Hétfő - Péntek: 08:00 - 17:00', hours_short='H-P 08:00-17:00',
   map_q='Kecsk%C3%A9s%20Szerviz%20Pom%C3%A1zi%20%C3%BAt%205%20Budapest',
   about_h2='Komplett gépjárműjavítás egy helyen',
   about_html=paras(['Csapatunk teljes körű szervizt nyújt személyautókhoz és kisteherautókhoz egyaránt - a kisebb javításoktól a nagyobb felújításokig mindenben segítünk.','Műszaki vizsgára felkészítés, klímatöltés, gumiszerviz, futómű-, kormánymű- és váltójavítás, mindezt egy helyen, megbízható minőségben.']),
   checks_html=checks(['Műszaki vizsgára felkészítés','Személy- és kisteherautó szerviz','Futómű, kormánymű, váltó','Teljes körű javítás egy helyen']),
   _svc=[('&#128203;','Műszaki vizsga','Személy- és kisteherautó vizsgáztatásra felkészítés.'),('&#10052;','Klíma töltés-javítás','Klímatöltés, javítás és fertőtlenítés.'),('&#128445;','Gumiszerviz','Gumiszerelés, centírozás, téli-nyári gumicsere.'),('&#129517;','Futómű beállítás','Futómű ellenőrzés és precíz beállítás.'),('&#128295;','Kormánymű javítás','Kormánymű és szervószivattyú javítása.'),('&#9881;','Váltójavítás','Sebességváltó javítás és karbantartás.'),('&#128666;','Teljes körű javítás','Komplett gépjárműjavítás minden alkatrészre.'),('&#128187;','Diagnosztika','Műszeres hibakeresés a pontos javításért.')]),
 dict(slug='piros', brand='Piros <b>Autószerviz</b>', brand_plain='Piros Autószerviz',
   title='Piros Autószerviz - Megbízható autószerviz Óbudán 1996 óta',
   desc='Piros Autószerviz Óbudán: olajcsere, fékszerviz, gumiszerviz, diagnosztika és általános javítás. Minőségi alkatrészek, korrekt árak.',
   eyebrow='Óbuda, 1037 Budapest', hero_h1='Megbízható <span>autószerviz</span> Óbudán',
   hero_tag='Tudás, minőség és pénztárca-barát árak 1996 óta. Minőségi alkatrészek és őszinte tanácsadás egy helyen.',
   phone='+36 30 951 3068', phone_href='+36309513068', email='sozso@piros-autoszerviz.hu',
   addr_full='1037 Budapest, Bojtár utca 33.', addr_short='Bojtár utca 33.',
   hours='Időpont telefonos egyeztetéssel', hours_short='Egyeztetés szerint',
   map_q='Piros%20Aut%C3%B3szerviz%20Bojt%C3%A1r%20utca%2033%20Budapest',
   about_h2='Minőség és őszinte tanácsadás 1996 óta',
   about_html=paras(['Autószervizünket 1996-ban alapítottuk Óbudán. Azóta arra törekszünk, hogy ügyfeleink tudást, minőséget és pénztárca-barát árakat kapjanak, egy helyen.','Az Autó Dr. szellemében nem csak javítunk: segítünk megérteni a hibát és megtalálni a legjobb megoldást. Keressen minket bizalommal!']),
   checks_html=checks(['Több mint 25 év tapasztalat','Minőségi alkatrészek jó áron','Őszinte tanácsadás (Autó Dr.)','Átlátható, korrekt árazás']),
   _svc=[('&#128738;','Olajcsere','Motorolaj- és szűrőcsere a gyártói előírások szerint.'),('&#128721;','Fékszerviz','Fékbetétek és féktárcsák ellenőrzése és cseréje.'),('&#128736;','Gumiszerviz','Gumiszerelés, centírozás és szezonális gumicsere.'),('&#128187;','Diagnosztika','Számítógépes hibakeresés és állapotfelmérés.'),('&#128295;','Általános javítás','Kisebb és nagyobb javítások egy helyen.'),('&#129517;','Futómű','Futómű ellenőrzés és precíz beállítás.'),('&#9881;','Alkatrész-ellátás','Minőségi alkatrészek versenyképes áron.'),('&#129658;','Autó Dr. tanácsadás','Segítünk megtalálni a megoldást autója gondjára.')]),
 dict(slug='cvh', brand='CVH <b>Autószerviz</b>', brand_plain='CVH Autószerviz és karosszéria',
   title='CVH Autószerviz és karosszéria - Óbuda, a felújítás itt kezdődik',
   desc='CVH Autószerviz és karosszéria Óbudán: mechanikus javítás, karosszéria, fényezés, kerámiás alvázvédelem és felújítás. Minden egy helyen.',
   eyebrow='Óbuda, III. kerület', hero_h1='Autószerviz és <span>karosszéria</span> egy helyen',
   hero_tag='Rozsdás vagy sérült az autója? Mechanikai javítás, fényezés és kerámiás alvázvédelem Óbudán, kényelmesen, egy helyen.',
   phone='+36 70 904 00 48', phone_href='+36709040048', email='info@cvhszerviz.hu',
   addr_full='1037 Budapest, Bojtár utca 37.', addr_short='Bojtár utca 37.',
   hours='Időpont online vagy telefonon egyeztethető', hours_short='Egyeztetés szerint',
   map_q='CVH%20Aut%C3%B3szerviz%20Bojt%C3%A1r%20utca%2037%20Budapest',
   about_h2='Minden, ami az autójával kapcsolatos, egy helyen',
   about_html=paras(['Tudjuk, hogy a sok teendő miatt általában csak akkor visszük szervizbe az autót, amikor már muszáj. Nálunk szinte mindent meg tud oldani egy helyszínen, egy szervizzel.','Online vagy telefonon egyeztetjük az állapotfelmérés vagy a behozatal időpontját, igény esetén az autóért is megyünk. A felújítás itt kezdődik.']),
   checks_html=checks(['Szerviz és karosszéria egy helyen','Kerámiás alvázvédelem','Behozatal és szállítás igény szerint','Online és telefonos időpont']),
   _svc=[('&#128663;','Karosszéria és fényezés','Sérülések javítása és professzionális fényezés.'),('&#128737;','Kerámiás alvázvédelem','Tartós kerámiás bevonat az alváz védelméért.'),('&#128295;','Mechanikus javítás','Teljes körű mechanikai javítás és szerviz.'),('&#128736;','Rozsda- és sérülésjavítás','Rozsdás vagy sérült karosszéria helyreállítása.'),('&#10024;','Felújítás','Autója teljes körű felújítása egy helyen.'),('&#128187;','Diagnosztika','Műszeres hibakeresés és állapotfelmérés.'),('&#128666;','Behozatal és szállítás','Igény esetén elhozzuk és visszavisszük autóját.'),('&#128738;','Időszakos szerviz','Rendszeres karbantartás és olajcsere.')]),
]

for b in BUSINESSES:
    b['services_html']=svc(b['_svc'])
    b['foot_services_html']=footsvc(b['_svc'])
    b['foot_desc']='Márkafüggetlen autószerviz Óbudán. Megbízható javítás, átlátható árak, modern eszközök.'
    html=TEMPLATE.safe_substitute(b)
    d='/home/beni/freelance/demos/'+b['slug']
    os.makedirs(d,exist_ok=True)
    open(d+'/index.html','w',encoding='utf-8').write(html)
    print('wrote', d+'/index.html', len(html),'bytes')
