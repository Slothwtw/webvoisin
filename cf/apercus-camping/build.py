"""Génère les pages d'aperçu camping : a/<slug>/index.html + a/camping.css
Usage : python build.py <dossier_sortie>"""
import html, os, sys, urllib.parse
from data import CAMPINGS

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
e = html.escape

def paysage(theme, c, a):
    """Illustration SVG originale (pas de photo inventée)."""
    eau = {
        "lac": f'<path d="M0 300 Q300 285 600 300 T1200 300 V420 H0Z" fill="#7dd3fc" opacity=".55"/><path d="M0 330 Q300 318 600 330 T1200 330 V420 H0Z" fill="#38bdf8" opacity=".45"/>',
        "fleuve": f'<path d="M0 290 H1200 V420 H0Z" fill="#60a5fa" opacity=".5"/><path d="M0 315 Q400 305 800 318 T1200 312 V420 H0Z" fill="#2563eb" opacity=".35"/>',
        "riviere": f'<path d="M500 420 Q560 340 700 320 T1000 290 L1200 285 V300 Q1000 310 760 345 T620 420Z" fill="#38bdf8" opacity=".6"/>',
        "foret": "",
    }[theme]
    sapins = "".join(
        f'<path d="M{x} {y} l{s} {s*2.6} h-{s*2} z" fill="{c}" opacity="{o}"/>'
        for x, y, s, o in [(60,200,34,.9),(130,180,40,1),(210,215,30,.85),(950,190,38,1),(1030,170,44,.95),
                           (1110,205,32,.9),(300,235,24,.7),(880,230,26,.7),(1170,225,28,.8)])
    return f'''<svg class="paysage" viewBox="0 0 1200 420" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<defs><linearGradient id="ciel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fde68a"/><stop offset=".55" stop-color="#fed7aa"/><stop offset="1" stop-color="#fecaca"/></linearGradient></defs>
<rect width="1200" height="420" fill="url(#ciel)"/>
<circle cx="840" cy="150" r="62" fill="{a}" opacity=".85"/>
<path d="M0 260 L180 140 L320 230 L470 110 L640 240 L820 130 L1000 230 L1200 150 V420 H0Z" fill="{c}" opacity=".35"/>
<path d="M0 290 L220 200 L420 270 L620 190 L860 280 L1060 210 L1200 260 V420 H0Z" fill="{c}" opacity=".55"/>
{eau}{sapins}
<path d="M0 380 Q600 350 1200 380 V420 H0Z" fill="{c}"/>
<g transform="translate(930 318)"><path d="M0 52 L46 0 L92 52Z" fill="#fff7ed"/><path d="M46 0 L46 52 L60 52Z" fill="{a}" opacity=".7"/><path d="M38 52 L46 30 L54 52Z" fill="{c}"/></g>
</svg>'''

def mono(nom):
    mots=[m for m in nom.replace("'"," ").split() if m.lower() not in ("camping","camp","du","de","la","le","au","d","des","st")]
    return (mots[0][0] if mots else nom[0]).upper()

def page(k):
    c, a = k["couleur"], k["accent"]
    tel = k["tel"]
    tel_href = "tel:+1" + tel.replace("-", "") if tel else None
    maps = "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(k["nom"] + " " + k["adresse"])
    mail_sitto = "mailto:webvoisin8@gmail.com?subject=" + urllib.parse.quote("Je veux le site de " + k["nom"])
    appel = f'<a class="btn btn-ghost" href="{tel_href}">Appeler {e(tel)}</a>' if tel else f'<a class="btn btn-ghost" href="mailto:{e(k["courriel"])}">Nous écrire</a>'
    resa_txt = e(k["reservation"]) if k["reservation"] else "Réservez votre terrain"
    atouts = "".join(f'<div class="atout"><span class="pastille">{i+1:02d}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>'
                     for i, (t, d) in enumerate(k["atouts"]))
    photos = "".join(f'<div class="ph ph{i}"><span>Votre photo {i}</span></div>' for i in range(1, 6))
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Aperçu du site de {e(k["nom"])} — préparé par Sitto</title>
<meta name="description" content="Aperçu gratuit du site web de {e(k["nom"])} ({e(k["ville"])}), préparé par Sitto.">
<meta name="robots" content="noindex, nofollow">
<meta property="og:type" content="website">
<meta property="og:title" content="Voici à quoi pourrait ressembler le site de {e(k["nom"])}">
<meta property="og:description" content="Aperçu gratuit préparé par Sitto · 250 $, payé une seule fois, aucun abonnement.">
<meta property="og:image" content="https://sitto.pages.dev/og-image-sitto.png">
<meta property="og:url" content="https://sitto.pages.dev/a/{k["slug"]}/">
<link rel="icon" href="/logo.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,700;9..144,800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/a/camping.css">
<style>:root{{--c:{c};--a:{a}}}</style>
</head>
<body>

<div class="sitto-bar">
  <img src="/logo.svg" alt="" width="22" height="22">
  <p><b>Aperçu gratuit</b> préparé pour {e(k["nom"])} par Sitto</p>
  <a href="{mail_sitto}">Je veux ce site · 250 $</a>
</div>

<header class="hero">
  {paysage(k["theme"], c, a)}
  <nav class="nav wrap">
    <span class="logo"><span class="mono">{e(mono(k["nom"]))}</span>{e(k["nom"])}</span>
    <span class="liens"><a href="#atouts">Le camping</a><a href="#tarifs">Tarifs</a><a href="#photos">Photos</a><a href="#contact">Contact</a></span>
  </nav>
  <div class="hero-txt wrap">
    <p class="eyebrow">{e(k["ville"])} · {e(k["region"])}</p>
    <h1>{e(k["nom"])}</h1>
    <p class="lead">{e(k["accroche"])}</p>
    <div class="ctas"><a class="btn btn-main" href="#reserver">Réserver un terrain</a>{appel}</div>
  </div>
</header>

<main>
<section class="wrap intro">
  <p>{e(k["intro"])}</p>
</section>

<section id="atouts" class="wrap">
  <p class="kicker">Pourquoi nous choisir</p>
  <h2>Le camping en bref</h2>
  <div class="atouts">{atouts}</div>
</section>

<section id="tarifs" class="band">
  <div class="wrap">
    <p class="kicker">Saison 2027</p>
    <h2>Terrains et tarifs</h2>
    <div class="tarifs">
      <div class="tarif"><h3>Terrain à la nuitée</h3><p class="prix a-completer">Votre tarif ici</p><p>Services, ampérage, nombre de personnes.</p></div>
      <div class="tarif vedette"><h3>Terrain saisonnier</h3><p class="prix a-completer">Votre tarif ici</p><p>Dates de la saison, ce qui est inclus.</p></div>
      <div class="tarif"><h3>Semaine / mois</h3><p class="prix a-completer">Votre tarif ici</p><p>Forfaits, rabais, conditions.</p></div>
    </div>
    <p class="note">Les tarifs, la politique d'annulation et les règlements s'affichent ici, lisibles sur cellulaire.</p>
  </div>
</section>

<section id="photos" class="wrap">
  <p class="kicker">Galerie</p>
  <h2>Le terrain en images</h2>
  <div class="photos">{photos}</div>
</section>

<section id="reserver" class="wrap">
  <div class="resa">
    <div>
      <h2>{resa_txt}</h2>
      <p>Un gros bouton bien visible, sur toutes les pages : vos campeurs réservent ou vous appellent en un clic.</p>
    </div>
    <div class="ctas">{appel.replace("btn-ghost", "btn-main")}<a class="btn btn-line" href="mailto:{e(k["courriel"])}">{e(k["courriel"])}</a></div>
  </div>
</section>

<section id="contact" class="wrap contact">
  <div>
    <p class="kicker">Nous trouver</p>
    <h2>Contact</h2>
    <ul>
      <li><span>Adresse</span><a href="{maps}" rel="noopener" target="_blank">{e(k["adresse"])}</a></li>
      {"<li><span>Téléphone</span><a href='" + tel_href + "'>" + e(tel) + "</a></li>" if tel else ""}
      <li><span>Courriel</span><a href="mailto:{e(k["courriel"])}">{e(k["courriel"])}</a></li>
    </ul>
  </div>
  <a class="carte" href="{maps}" rel="noopener" target="_blank"><span>Ouvrir dans Google Maps →</span></a>
</section>
</main>

<section class="offre">
  <div class="wrap offre-in">
    <div>
      <p class="kicker">Ce site pourrait être le vôtre</p>
      <h2>250 $, payé une seule fois.</h2>
      <ul>
        <li>Vos vraies photos, vos tarifs, vos règlements</li>
        <li>Beau et rapide sur cellulaire</li>
        <li>Hébergement inclus, aucun abonnement</li>
        <li>Référencement Google de base</li>
        <li>2 rondes de corrections</li>
      </ul>
    </div>
    <div class="offre-cta">
      <a class="btn btn-main" href="{mail_sitto}">Oui, je veux ce site</a>
      <a class="btn btn-line" href="tel:+14507063949">Appeler Édouard · 450-706-3949</a>
    </div>
  </div>
</section>

<footer class="wrap pied">
  <p>Aperçu préparé par <a href="https://sitto.pages.dev/">Sitto</a> à partir des informations publiques de {e(k["nom"])}. Ce n'est pas le site officiel du camping. Les illustrations et les blocs « Votre… ici » seront remplacés par vos vraies photos et vos vrais tarifs.</p>
</footer>
</body>
</html>
'''

CSS = r'''*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{font-family:Inter,system-ui,sans-serif;color:#1c1917;background:#fffbf5;line-height:1.6;-webkit-font-smoothing:antialiased}
a{color:inherit}
.wrap{width:min(1120px,100% - 40px);margin-inline:auto}
h1,h2,h3{font-family:Fraunces,Georgia,serif;line-height:1.1;letter-spacing:-.01em}
h2{font-size:clamp(28px,4vw,42px);margin-bottom:28px}
.kicker{font-size:13px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--c);opacity:.8;margin-bottom:8px}
section{padding:72px 0}

.sitto-bar{position:sticky;top:0;z-index:50;display:flex;align-items:center;gap:10px;padding:9px 16px;background:#111827;color:#f9fafb;font-size:14px}
.sitto-bar p{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.sitto-bar a{flex:none;background:#4f46e5;color:#fff;text-decoration:none;font-weight:700;padding:7px 14px;border-radius:999px;font-size:13px}

.hero{position:relative;min-height:min(88vh,720px);display:flex;flex-direction:column;overflow:hidden;color:#fff}
.paysage{position:absolute;inset:0;width:100%;height:100%;z-index:-1}
.hero::after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,rgba(0,0,0,.25),rgba(0,0,0,0) 30%,rgba(0,0,0,.05) 55%,rgba(0,0,0,.45))}
.nav{display:flex;align-items:center;justify-content:space-between;padding:22px 0;gap:16px}
.logo{display:flex;align-items:center;gap:10px;font-family:Fraunces,serif;font-weight:800;font-size:20px;text-shadow:0 1px 8px rgba(0,0,0,.3)}
.mono{display:grid;place-items:center;width:38px;height:38px;border-radius:12px;background:var(--c);color:var(--a);font-size:20px;box-shadow:0 4px 14px rgba(0,0,0,.25)}
.liens{display:flex;gap:22px;font-weight:600;font-size:15px}
.liens a{text-decoration:none;text-shadow:0 1px 8px rgba(0,0,0,.35)}
.hero-txt{margin-top:auto;padding-bottom:64px}
.eyebrow{display:inline-block;background:rgba(255,255,255,.92);color:var(--c);font-weight:700;font-size:13px;padding:6px 12px;border-radius:999px;margin-bottom:16px}
.hero h1{font-size:clamp(42px,7.5vw,92px);text-shadow:0 4px 30px rgba(0,0,0,.35);max-width:14ch}
.lead{font-size:clamp(18px,2.2vw,22px);max-width:40ch;margin:14px 0 26px;text-shadow:0 2px 14px rgba(0,0,0,.45);font-weight:500}
.ctas{display:flex;flex-wrap:wrap;gap:12px}
.btn{display:inline-flex;align-items:center;justify-content:center;text-decoration:none;font-weight:700;padding:14px 22px;border-radius:14px;font-size:16px;transition:transform .15s}
.btn:hover{transform:translateY(-2px)}
.btn-main{background:var(--a);color:#1c1917;box-shadow:0 8px 24px rgba(0,0,0,.18)}
.btn-ghost{background:rgba(255,255,255,.95);color:var(--c)}
.btn-line{border:2px solid currentColor;color:var(--c)}

.intro{padding:56px 0 0}
.intro p{font-family:Fraunces,serif;font-size:clamp(22px,3vw,30px);line-height:1.35;max-width:32ch;color:var(--c)}
.atouts{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px}
.atout{background:#fff;border:1px solid #f1e8dc;border-radius:22px;padding:28px;box-shadow:0 1px 0 #f1e8dc}
.atout h3{font-size:22px;margin:14px 0 6px;color:var(--c)}
.atout p{color:#57534e}
.pastille{display:inline-grid;place-items:center;width:40px;height:40px;border-radius:50%;background:var(--a);font-weight:800;font-size:14px}

.band{background:var(--c);color:#fff}
.band h2,.band .kicker{color:#fff}
.tarifs{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:18px}
.tarif{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.18);border-radius:22px;padding:28px}
.tarif.vedette{background:#fff;color:#1c1917}
.tarif h3{font-size:20px}
.prix{font-family:Fraunces,serif;font-size:30px;font-weight:800;margin:10px 0}
.a-completer{display:inline-block;border:2px dashed currentColor;border-radius:12px;padding:2px 12px;font-size:20px;opacity:.75}
.tarif p:last-child{opacity:.8;font-size:15px}
.note{margin-top:22px;opacity:.8;font-size:15px}

.photos{display:grid;grid-template-columns:2fr 1fr 1fr;grid-template-rows:200px 200px;gap:14px}
.ph{position:relative;border-radius:22px;overflow:hidden;display:flex;align-items:flex-end;padding:16px;background:linear-gradient(160deg,color-mix(in srgb,var(--c) 30%,#fff),var(--c))}
.ph::before{content:"";position:absolute;inset:0;background:radial-gradient(circle at 75% 30%,var(--a) 0 22px,transparent 23px),linear-gradient(170deg,transparent 55%,rgba(0,0,0,.18) 56%)}
.ph span{position:relative;background:rgba(255,255,255,.9);color:var(--c);font-weight:700;font-size:13px;padding:6px 12px;border-radius:999px}
.ph1{grid-row:span 2}
.ph4{grid-column:span 1}

.resa{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:24px;background:#fff;border:2px solid var(--c);border-radius:28px;padding:40px}
.resa h2{margin-bottom:8px}
.resa p{color:#57534e;max-width:46ch}

.contact{display:grid;grid-template-columns:1fr 1fr;gap:28px;align-items:stretch}
.contact ul{list-style:none;display:grid;gap:16px}
.contact li{display:grid;gap:2px}
.contact li span{font-size:13px;font-weight:700;text-transform:uppercase;letter-spacing:.08em;color:#78716c}
.contact li a{font-size:18px;font-weight:600;color:var(--c);text-decoration:none}
.carte{min-height:260px;border-radius:28px;display:flex;align-items:flex-end;padding:20px;text-decoration:none;background:
 repeating-linear-gradient(0deg,transparent 0 38px,rgba(255,255,255,.5) 38px 40px),repeating-linear-gradient(90deg,transparent 0 38px,rgba(255,255,255,.5) 38px 40px),
 radial-gradient(circle at 50% 45%,var(--a) 0 12px,var(--c) 13px 20px,transparent 21px),#d6e4d3}
.carte span{background:#fff;color:var(--c);font-weight:700;padding:10px 16px;border-radius:999px}

.offre{background:#111827;color:#f9fafb;padding:64px 0}
.offre .kicker{color:#a5b4fc;opacity:1}
.offre-in{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:32px}
.offre h2{margin-bottom:16px}
.offre ul{list-style:none;display:grid;gap:8px}
.offre li::before{content:"✓";color:#a5b4fc;font-weight:800;margin-right:10px}
.offre-cta{display:grid;gap:12px}
.offre .btn-main{background:#4f46e5;color:#fff}
.offre .btn-line{color:#e0e7ff}
.pied{padding:28px 0 40px;font-size:13px;color:#78716c}

@media (max-width:720px){
 section{padding:52px 0}
 .liens{display:none}
 .hero{min-height:82vh}
 .hero-txt{padding-bottom:44px}
 .photos{grid-template-columns:1fr 1fr;grid-template-rows:190px 130px 130px}
 .ph1{grid-column:span 2;grid-row:span 1}
 .contact{grid-template-columns:1fr}
 .resa{padding:28px}
 .sitto-bar p b{display:none}
}
'''

os.makedirs(os.path.join(OUT, "a"), exist_ok=True)
with open(os.path.join(OUT, "a", "camping.css"), "w", encoding="utf-8") as f:
    f.write(CSS)
for k in CAMPINGS:
    d = os.path.join(OUT, "a", k["slug"])
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(page(k))
print("ok", len(CAMPINGS))
