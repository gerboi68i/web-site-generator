#!/usr/bin/env python3
# FB-channel demo generator (salon, restaurant). Optional email/phone; Facebook contact; parameterized labels.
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
  .btn-primary{background:var(--accent);color:#fff}.btn-primary:hover{background:var(--accent2)}
  .btn-ghost{background:transparent;color:#fff;border-color:rgba(255,255,255,.35)}.btn-ghost:hover{border-color:var(--accent)}
  .eyebrow{display:inline-block;font-size:.78rem;letter-spacing:.18em;text-transform:uppercase;color:var(--accent);font-weight:700;margin-bottom:14px}
  .section{padding:96px 0}.section h2{font-size:clamp(1.9rem,4vw,2.7rem);margin-bottom:16px}
  .center{text-align:center}.center .lead{max-width:640px;margin:0 auto}
  .lead{color:var(--muted);font-size:1.06rem;font-weight:300}
  header{position:fixed;top:0;left:0;right:0;z-index:50;transition:.3s}
  header.scrolled{background:rgba(19,22,27,.97);box-shadow:0 6px 28px rgba(0,0,0,.3)}
  .nav{display:flex;align-items:center;justify-content:space-between;padding:18px 0}
  .brand{font-family:'Manrope',sans-serif;font-size:1.3rem;font-weight:800;color:#fff;letter-spacing:-.02em}
  .brand b{color:var(--accent)}
  .nav-links{display:flex;align-items:center;gap:30px}
  .nav-links a{color:#fff;font-size:.9rem;font-weight:600;opacity:.9}.nav-links a:hover{color:var(--accent)}
  .nav-links .btn{padding:10px 20px;font-size:.82rem}
  .burger{display:none;flex-direction:column;gap:5px;cursor:pointer;background:none;border:0}
  .burger span{width:26px;height:2px;background:#fff;display:block}
  .hero{min-height:94vh;display:flex;align-items:center;color:#fff;position:relative;background:radial-gradient(circle at 78% 28%,rgba(255,255,255,.07),transparent 42%),linear-gradient(135deg,#0e1116 0%,$heroTint 100%)}
  .hero .inner{max-width:760px;padding:120px 0 60px}
  .hero h1{font-size:clamp(2.5rem,6vw,4.2rem);margin:6px 0 20px}.hero h1 span{color:var(--accent)}
  .hero p.tag{font-size:clamp(1.05rem,2.2vw,1.3rem);font-weight:300;color:#d4dae1;max-width:560px;margin-bottom:34px}
  .hero .cta{display:flex;gap:14px;flex-wrap:wrap}
  .hero .meta{margin-top:40px;display:flex;gap:26px;flex-wrap:wrap;font-size:.9rem;color:#c3cbd4}
  .hero .meta b{color:#fff;display:block;font-family:'Manrope',sans-serif}
  .services{background:var(--light)}
  .svc-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:52px}
  .svc{background:#fff;border:1px solid #e4e9ee;border-radius:11px;padding:26px 22px;transition:.25s}
  .svc:hover{transform:translateY(-5px);box-shadow:0 18px 40px rgba(0,0,0,.09);border-color:var(--accent)}
  .svc .ic{font-size:1.8rem;margin-bottom:12px}.svc h3{font-size:1.08rem;margin-bottom:8px;font-weight:700}.svc p{font-size:.9rem;color:var(--muted)}
  .about{background:var(--bg);color:#fff}.about h2{color:#fff}
  .about-grid{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center}
  .about-grid p{color:#c4ccd5;margin-bottom:16px}
  .about-panel{height:340px;border-radius:14px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;text-align:center;padding:30px;background:linear-gradient(150deg,$heroTint,var(--accent))}
  .about-panel .big{font-size:3.4rem}.about-panel .claim{font-family:'Manrope',sans-serif;font-weight:800;font-size:1.35rem;color:#fff;max-width:240px}
  .checks{list-style:none;margin-top:22px;display:grid;gap:12px}
  .checks li{display:flex;gap:12px;align-items:flex-start;color:#dbe1e8;font-size:.97rem}.checks .ic{color:var(--accent);font-weight:800}
  .strip{background:var(--accent);color:#fff;padding:34px 0}
  .strip .wrap{display:flex;justify-content:space-around;flex-wrap:wrap;gap:24px;text-align:center}
  .strip .n{font-family:'Manrope',sans-serif;font-size:1.55rem;font-weight:800}.strip .l{font-size:.85rem;opacity:.92}
  .contact{background:var(--light2)}
  .c-grid{display:grid;grid-template-columns:1fr 1fr;gap:50px;margin-top:46px}
  .c-form{display:grid;gap:14px}.c-form .row{display:grid;grid-template-columns:1fr 1fr;gap:14px}
  .c-form input,.c-form textarea{width:100%;padding:14px 16px;border:1px solid #ccd4dc;border-radius:7px;font-family:inherit;font-size:.95rem;background:#fff}
  .c-form input:focus,.c-form textarea:focus{outline:none;border-color:var(--accent)}
  .c-side{display:flex;flex-direction:column;gap:20px}
  .info-line{display:flex;gap:14px;align-items:flex-start}
  .info-line .ic{color:var(--accent);font-size:1.2rem;margin-top:2px}
  .info-line b{display:block;font-family:'Manrope',sans-serif}.info-line span{color:var(--muted);font-size:.95rem}
  .map{flex:1;min-height:210px;border:0;border-radius:8px;filter:grayscale(.2)}
  .ok-msg{display:none;background:#e7f3e3;color:#2f6d31;padding:14px;border-radius:7px;font-size:.92rem}
  footer{background:var(--bg);color:rgba(255,255,255,.72);padding:58px 0 26px}
  .foot-grid{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:38px;margin-bottom:36px}
  footer .brand{display:block;margin-bottom:12px;font-size:1.35rem}
  footer h4{color:var(--accent);font-size:.82rem;letter-spacing:.1em;text-transform:uppercase;margin-bottom:14px}
  footer ul{list-style:none;display:grid;gap:8px;font-size:.93rem}footer a:hover{color:var(--accent)}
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
    <a href="#services">$nav_services</a><a href="#about">Rólunk</a><a href="#contact">Kapcsolat</a>
    <a href="#contact" class="btn btn-primary">$cta_label</a>
  </nav>
  <button class="burger" id="burger" aria-label="Menü"><span></span><span></span><span></span></button>
</div></header>
<section class="hero" id="top"><div class="wrap"><div class="inner">
  <span class="eyebrow">$eyebrow</span><h1>$hero_h1</h1><p class="tag">$hero_tag</p>
  <div class="cta"><a href="#contact" class="btn btn-primary">$cta_label</a><a href="#services" class="btn btn-ghost">$nav_services</a></div>
  <div class="meta">$hero_meta_html</div>
</div></div></section>
<section class="section services" id="services">
  <div class="wrap center"><span class="eyebrow">$nav_services</span><h2>$services_heading</h2><p class="lead">$services_sub</p></div>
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
      <div class="row"><input type="email" placeholder="E-mail" /><input type="text" placeholder="Tárgy" /></div>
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
    <div><h4>$nav_services</h4><ul>$foot_services_html</ul></div>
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
    if b.get('phone'): first=(b['phone'],'Hívjon minket')
    elif b.get('email'): first=(b['email'],'Írjon nekünk')
    else: first=('Facebook','Üzenjen nekünk')
    items=[first,(b['hours_short'],'Nyitvatartás'),(b['addr_short'],'Óbuda')]
    return ''.join('<div><b>%s</b>%s</div>'%(v,l) for v,l in items)
def contact_lines(b):
    L=[('&#128205;','Cím',b['addr_full'])]
    if b.get('phone'): L.append(('&#128222;','Telefon','<a href="tel:%s">%s</a>'%(b['phone_href'],b['phone'])))
    if b.get('email'): L.append(('&#9993;','E-mail','<a href="mailto:%s">%s</a>'%(b['email'],b['email'])))
    if b.get('facebook'): L.append(('&#128241;','Facebook','<a href="%s">Üzenjen Messengeren</a>'%b['facebook']))
    L.append(('&#128336;','Nyitvatartás',b['hours']))
    return ''.join('<div class="info-line"><span class="ic">%s</span><div><b>%s</b><span>%s</span></div></div>'%(ic,t,v) for ic,t,v in L)
def foot_contact(b):
    L=['<li>%s</li>'%b['addr_full']]
    if b.get('phone'): L.append('<li><a href="tel:%s">%s</a></li>'%(b['phone_href'],b['phone']))
    if b.get('email'): L.append('<li><a href="mailto:%s">%s</a></li>'%(b['email'],b['email']))
    if b.get('facebook'): L.append('<li><a href="%s">Facebook Messenger</a></li>'%b['facebook'])
    L.append('<li>%s</li>'%b['hours'])
    return ''.join(L)

BUSINESSES = [
 dict(accent='#b5638a', accent2='#9c4f74', heroTint='#2e1d28', slug='contour',
   brand='Contour <b>Fodrászat</b>', brand_plain='Contour Fodrászat',
   title='Contour Fodrászat - Modern fodrászat Óbudán',
   desc='Contour Fodrászat Óbudán: női és férfi hajvágás, hajfestés, melírozás, alkalmi frizurák. Tapasztalt fodrászok, minőségi termékek.',
   eyebrow='Óbuda, 1031 Budapest', hero_h1='Stílus és <span>törődés</span> Óbudán',
   hero_tag='Modern fodrászat a Sulyok utcában. Vágás, festés, melír és alkalmi frizurák, személyre szabva.',
   cta_label='Időpontfoglalás', email='', facebook='https://www.facebook.com/contourfodrasz',
   addr_full='1031 Budapest, Sulyok utca 6.', addr_short='Sulyok utca 6.',
   hours='Időpont egyeztetéssel', hours_short='Egyeztetés szerint',
   map_addr='Sulyok utca 6 Budapest 1031',
   about_h2='Az Ön stílusa, a mi szakértelmünk', about_icon='&#128135;', about_claim='Stílus, ami Önhöz illik',
   about_html=paras(['Fodrászatunk a Sulyok utcában várja vendégeit barátságos, igényes környezetben. Célunk, hogy mindenki elégedetten és jó közérzettel távozzon.','A hajvágástól a festésen és melíron át az alkalmi frizurákig mindent személyre szabva, minőségi termékekkel készítünk.']),
   checks_html=checks(['Tapasztalt fodrászok','Minőségi termékek','Rugalmas időpontok','Személyes tanácsadás']),
   strip=[('Szakértő','Tapasztalt csapat'),('Prémium','Minőségi termékek'),('Rugalmas','Könnyű időpontok'),('Óbudai','A Sulyok utcában')],
   form_intro='Foglaljon időpontot vagy írjon nekünk, hamarosan jelentkezünk.', form_submit='Időpontkérés küldése',
   foot_desc='Modern fodrászat Óbudán, a Sulyok utcában. Stílus és törődés minden vendégnek.',
   _svc=[('&#9986;','Női hajvágás','Vágás és formázás az arcformához igazítva.'),('&#9986;','Férfi hajvágás','Klasszikus és modern férfi fazonok.'),('&#127912;','Hajfestés','Tartós, élénk színek profi technikával.'),('&#10024;','Melírozás','Természetes hatású melír és highlight.'),('&#127744;','Dauer és göndörítés','Tartós hullámok és göndörítés.'),('&#128081;','Alkalmi frizura','Konty és alkalmi frizura esküvőre, ünnepre.'),('&#128134;','Hajápolás','Regeneráló pakolások és hajápolás.'),('&#128172;','Tanácsadás','Személyre szabott stílustanácsadás.')]),
 dict(accent='#d24b34', accent2='#b33d28', heroTint='#2a100c', slug='bamboo',
   brand='Bamboo <b>Restaurant</b>', brand_plain='Bamboo Restaurant',
   title='Bamboo Restaurant - Friss ázsiai ízek Óbudán',
   desc='Bamboo Restaurant Óbudán: Pho, Pad Thai, ramen és sushi. Friss alapanyagok, autentikus ázsiai konyha a Szentendrei úton.',
   eyebrow='Óbuda, 1033 Budapest', hero_h1='Friss <span>ázsiai</span> ízek Óbudán',
   hero_tag='Pho, Pad Thai, ramen és sushi a Szentendrei úton. Friss alapanyagok, autentikus ázsiai konyha.',
   cta_label='Asztalfoglalás', nav_services='Étlap', services_heading='Kínálatunk', services_sub='Friss, autentikus ázsiai ízek Óbudán.',
   email='', facebook='https://www.facebook.com/bambooetterem',
   addr_full='1033 Budapest, Szentendrei út 115.', addr_short='Szentendrei út 115.',
   hours='Nyitvatartás a Facebook-oldalon', hours_short='Lásd Facebook',
   map_addr='Szentendrei út 115 Budapest 1033',
   about_h2='Autentikus ázsiai konyha Óbudán', about_icon='&#127836;', about_claim='Friss ázsiai ízek',
   about_html=paras(['Éttermünk friss, autentikus ázsiai fogásokkal várja vendégeit a Szentendrei úton, Óbuda szívében.','A vietnami Pho-tól a thai Pad Thai-on át a japán ramenig és sushiig napi friss alapanyagokból főzünk, helyben fogyasztásra és elvitelre is.']),
   checks_html=checks(['Napi friss alapanyagok','Autentikus receptek','Helyben és elvitelre','Barátságos árak']),
   strip=[('Friss','Napi alapanyagok'),('Ázsiai','Autentikus konyha'),('Elvitel','Helyben és elvitelre'),('Korrekt','Barátságos árak')],
   form_intro='Foglaljon asztalt vagy kérdezzen, hamarosan visszajelzünk.', form_submit='Foglalás küldése',
   foot_desc='Friss ázsiai konyha Óbudán, a Szentendrei úton. Pho, Pad Thai, ramen, sushi.',
   _svc=[('&#127836;','Pho','Hagyományos vietnami leves friss fűszerekkel.'),('&#127858;','Pad Thai','Thai wokos tészta klasszikus ízvilággal.'),('&#127837;','Ramen','Gazdag japán ramen házias alaplével.'),('&#127843;','Sushi','Friss sushi válogatás napi kínálattal.'),('&#127844;','Tempura','Ropogós tempura zöldségekkel és rákkal.'),('&#129375;','Gyoza','Töltött japán batyu, pirítva vagy párolva.'),('&#127835;','Curry','Krémes ázsiai curry friss rizzsel.'),('&#129483;','Bubble tea','Frissítő buborékos tea sokféle ízben.')]),
]

for b in BUSINESSES:
    b.setdefault('nav_services','Szolgáltatások'); b.setdefault('services_heading','Amiben segítünk'); b.setdefault('services_sub','Teljes körű ellátás egy helyen, Óbudán.')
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
