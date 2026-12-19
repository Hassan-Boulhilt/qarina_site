#!/usr/bin/env python3
"""Builds the static Qarina site: 3 languages x (home, pro, privacy). Run: python3 build.py"""
import os, shutil, html
LIVE_STORES = False   # flip when the App Store / Play listing is live, and set links below
APP_STORE = None      # e.g. "https://apps.apple.com/app/id6849395717"
PLAY_STORE = None
PRO_STORE_LIVE = True  # https://devandrepair.com/store/qarina is live (2026-12-19)
STORE_URL = "https://devandrepair.com/store/qarina"
SITE = "https://qarina.devandrepair.com"

T = {
"en": dict(dir="ltr", name="English", title="Qarina: a daily murder-mystery logic puzzle",
 desc="One murder-mystery logic puzzle a day. Read the clues, mark the grid, name the culprit. No account, no ads.",
 nav_how="How it works", nav_pro="Pro", nav_priv="Privacy", skip="Skip to content",
 h1="A murder mystery. One a day.", lead="Read the clues, mark the grid, name the culprit. Every case can be solved by logic alone.",
 soon="Coming soon to iOS and Android", cta_how="See how it works", ios="App Store", android="Google Play",
 how_h="How a case works", steps=[("Read the clues","A short story, a few suspects, and clues that are all true."),("Mark the grid","A cross for “not there”, a check for “there”. A row and column cross out on their own if you let them."),("Name the culprit","One answer, no guessing. Then share your result without spoilers.")],
 img_alt=["The case screen: story, clues and the grid","The solved case report","The archive of past cases","The Majorelle Garden colour world"],
 worlds_h="Four colour worlds", worlds_p="Pick the mood that suits your eyes. A calmer mode with less glow is in Settings too.", worlds=["Terracotta Dusk","Majorelle Garden","Fes Zellige","Mint Tea Daylight"],
 free_h="Free, and complete on its own", free_p="A new case every day, the same for every player. Three levels, a guided first case, hints that point without telling, and a streak. It plays offline, with no account and no ads. Arabic, French and English, with right-to-left support.",
 pro_h="Qarina Pro", pro_p="Pro is optional. It adds:", pro_l=["Medium and hard cases every day","Every past case","Unlimited hints","A day off for your streak"],
 pro_more="About Pro",
 faq_h="Questions", faq=[("Do I need an account?","No. Your progress stays on your device."),("Does it need internet?","No. The daily cases play offline."),("Which languages?","Arabic, French and English."),("Is it the same case for everyone?","Yes. Everyone gets the same case each day.")],
 pf_h="Qarina Pro", pf_lead="The free game is complete. Pro adds more cases and hints.",
 pf_what="What Pro adds", pf_prices="Prices", pf_price_p="7.99 USD a year, or 14.99 USD once for lifetime. Euro prices are the same numbers. Tax is included.",
 pf_how="How to get it", pf_how_p_ios="On iPhone and iPad you buy Pro inside the app, through Apple.", pf_how_p_web="On Android you buy Pro on the web and unlock it with a licence key: open Pro in the app and choose “I have a key”. A key works on up to 3 of your devices.",
 buy="Buy Pro on the store page", buy_soon="The store page opens with the launch.",
 pv_h="Privacy", pv_lead="Qarina keeps almost nothing about you, and none of it leaves your device unless you buy Pro.",
 pv=[("What stays on your device","Your progress, streak, settings and language are saved on your device only. There is no account, no ads and no analytics."),
     ("What Pro sends","Only if you unlock Pro with a licence key: a random device ID and the key go to our licence service at license.devandrepair.com, so it can check the key and count your devices. Nothing else."),
     ("Buying","Web purchases are handled by Paddle on devandrepair.com, which sends the licence key to the email you give there. On iPhone, Apple handles the purchase."),
     ("Sharing","If you tap Share, the text you chose to share goes to the app you pick. Qarina does not see it."),
     ("Your choices","Delete the app and its data is gone from your device. To ask about licence data, contact us through devandrepair.com.")],
 foot="By Dev and Repair", home="Home"),
"fr": dict(dir="ltr", name="Français", title="Qarina : une énigme policière logique par jour",
 desc="Une énigme logique policière par jour. Lisez les indices, remplissez la grille, démasquez le coupable. Sans compte, sans publicité.",
 nav_how="Comment ça marche", nav_pro="Pro", nav_priv="Confidentialité", skip="Aller au contenu",
 h1="Une enquête. Une par jour.", lead="Lisez les indices, remplissez la grille, démasquez le coupable. Chaque affaire se résout par la seule logique.",
 soon="Bientôt sur iOS et Android", cta_how="Voir comment ça marche", ios="App Store", android="Google Play",
 how_h="Comment se déroule une affaire", steps=[("Lisez les indices","Une courte histoire, quelques suspects et des indices tous vrais."),("Remplissez la grille","Une croix pour « pas là », une coche pour « là ». La ligne et la colonne se barrent seules si vous le souhaitez."),("Démasquez le coupable","Une seule réponse, sans deviner. Puis partagez votre résultat sans spoiler.")],
 img_alt=["L’écran de l’affaire : histoire, indices et grille","Le rapport d’une affaire résolue","Les affaires passées","L’univers de couleur Jardin Majorelle"],
 worlds_h="Quatre univers de couleur", worlds_p="Choisissez l’ambiance qui convient à vos yeux. Un mode plus calme, moins lumineux, est aussi dans les Réglages.", worlds=["Crépuscule terracotta","Jardin Majorelle","Zellige de Fès","Thé à la menthe, plein jour"],
 free_h="Gratuit, et complet", free_p="Une nouvelle affaire chaque jour, la même pour tous. Trois niveaux, une première affaire guidée, des indices qui orientent sans révéler, et une série. Fonctionne hors ligne, sans compte et sans publicité. Arabe, français et anglais, avec l’écriture de droite à gauche.",
 pro_h="Qarina Pro", pro_p="Pro est facultatif. Il ajoute :", pro_l=["Des affaires moyennes et difficiles chaque jour","Toutes les affaires passées","Des indices illimités","Un jour de repos pour votre série"],
 pro_more="À propos de Pro",
 faq_h="Questions", faq=[("Faut-il un compte ?","Non. Votre progression reste sur votre appareil."),("Faut-il Internet ?","Non. Les affaires du jour se jouent hors ligne."),("Quelles langues ?","Arabe, français et anglais."),("Est-ce la même affaire pour tous ?","Oui. Tout le monde reçoit la même affaire chaque jour.")],
 pf_h="Qarina Pro", pf_lead="Le jeu gratuit est complet. Pro ajoute des affaires et des indices.",
 pf_what="Ce que Pro ajoute", pf_prices="Tarifs", pf_price_p="7,99 USD par an, ou 14,99 USD une fois pour toujours. Les prix en euros sont les mêmes chiffres. Taxes incluses.",
 pf_how="Comment l’obtenir", pf_how_p_ios="Sur iPhone et iPad, vous achetez Pro dans l’app, via Apple.", pf_how_p_web="Sur Android, vous achetez Pro sur le web et le débloquez avec une clé de licence : ouvrez Pro dans l’app et choisissez « J’ai une clé ». Une clé fonctionne sur 3 de vos appareils.",
 buy="Acheter Pro sur la page boutique", buy_soon="La page boutique ouvre avec le lancement.",
 pv_h="Confidentialité", pv_lead="Qarina ne garde presque rien sur vous, et rien ne quitte votre appareil, sauf si vous achetez Pro.",
 pv=[("Ce qui reste sur votre appareil","Votre progression, votre série, vos réglages et votre langue sont enregistrés sur votre appareil seulement. Il n’y a ni compte, ni publicité, ni mesure d’audience."),
     ("Ce que Pro envoie","Seulement si vous débloquez Pro avec une clé : un identifiant d’appareil aléatoire et la clé sont envoyés à notre service de licences (license.devandrepair.com), pour vérifier la clé et compter vos appareils. Rien d’autre."),
     ("L’achat","Les achats web sont gérés par Paddle sur devandrepair.com, qui envoie la clé à l’adresse e-mail que vous y indiquez. Sur iPhone, Apple gère l’achat."),
     ("Le partage","Si vous touchez Partager, le texte choisi va vers l’app que vous sélectionnez. Qarina ne le voit pas."),
     ("Vos choix","Supprimez l’app et ses données disparaissent de votre appareil. Pour une question sur les données de licence, contactez-nous via devandrepair.com.")],
 foot="Par Dev and Repair", home="Accueil"),
"ar": dict(dir="rtl", name="العربية", title="قرينة: لغز جريمة منطقي كل يوم",
 desc="لغز جريمة منطقي واحد كل يوم. اقرأ الأدلة، علّم الشبكة، واكشف الجاني. بلا حساب وبلا إعلانات.",
 nav_how="كيف تعمل", nav_pro="برو", nav_priv="الخصوصية", skip="انتقل إلى المحتوى",
 h1="قضية غامضة. واحدة كل يوم.", lead="اقرأ الأدلة، علّم الشبكة، واكشف الجاني. كل قضية تُحَلّ بالمنطق وحده.",
 soon="قريبًا على iOS وأندرويد", cta_how="شاهد كيف تعمل", ios="App Store", android="Google Play",
 how_h="كيف تسير القضية", steps=[("اقرأ الأدلة","قصة قصيرة، وبضعة مشتبه بهم، وأدلة كلها صحيحة."),("علّم الشبكة","علامة ✕ لـ«ليس هناك» وعلامة ✓ لـ«هناك». ويمكن للصف والعمود أن يُشطبا تلقائيًا."),("اكشف الجاني","إجابة واحدة دون تخمين. ثم شارك نتيجتك دون كشف الحل.")],
 img_alt=["شاشة القضية: القصة والأدلة والشبكة","تقرير قضية محلولة","القضايا السابقة","عالم الألوان حديقة ماجوريل"],
 worlds_h="أربعة عوالم ألوان", worlds_p="اختر الأجواء التي تناسب عينيك. وفي الإعدادات وضع أهدأ بتوهج أقل.", worlds=["غروب التراكوتا","حديقة ماجوريل","زليج فاس","شاي بالنعناع، نهارًا"],
 free_h="مجاني وكامل", free_p="قضية جديدة كل يوم، هي نفسها لكل اللاعبين. ثلاثة مستويات، وقضية أولى مُرشدة، وتلميحات تدلّ دون أن تكشف الحل، وسلسلة أيام متتالية. تعمل دون إنترنت، وبلا حساب وبلا إعلانات. بالعربية والفرنسية والإنجليزية مع دعم الكتابة من اليمين إلى اليسار.",
 pro_h="قرينة برو", pro_p="برو اختياري. وهو يضيف:", pro_l=["قضايا متوسطة وصعبة كل يوم","كل القضايا السابقة","تلميحات غير محدودة","يوم راحة لسلسلتك"],
 pro_more="عن برو",
 faq_h="أسئلة", faq=[("هل أحتاج إلى حساب؟","لا. يبقى تقدمك على جهازك."),("هل تحتاج إلى إنترنت؟","لا. قضايا اليوم تعمل دون إنترنت."),("ما اللغات؟","العربية والفرنسية والإنجليزية."),("هل القضية نفسها للجميع؟","نعم. يحصل الجميع على القضية نفسها كل يوم.")],
 pf_h="قرينة برو", pf_lead="اللعبة المجانية كاملة. وبرو يضيف قضايا وتلميحات.",
 pf_what="ما يضيفه برو", pf_prices="الأسعار", pf_price_p="7.99 دولار أمريكي في السنة، أو 14.99 دولار مرة واحدة مدى الحياة. أسعار اليورو بالأرقام نفسها. الضريبة مشمولة.",
 pf_how="كيف تحصل عليه", pf_how_p_ios="على آيفون وآيباد تشتري برو داخل التطبيق عبر Apple.", pf_how_p_web="على أندرويد تشتري برو من الموقع وتفعّله بمفتاح ترخيص: افتح برو في التطبيق واختر «لدي مفتاح». يعمل المفتاح على 3 من أجهزتك.",
 buy="اشترِ برو من صفحة المتجر", buy_soon="تُفتح صفحة المتجر مع الإطلاق.",
 pv_h="الخصوصية", pv_lead="لا تحتفظ قرينة بشيء تقريبًا عنك، ولا يغادر شيء جهازك إلا إذا اشتريت برو.",
 pv=[("ما يبقى على جهازك","يُحفظ تقدمك وسلسلتك وإعداداتك ولغتك على جهازك فقط. لا حساب ولا إعلانات ولا تحليلات."),
     ("ما يرسله برو","فقط إذا فعّلت برو بمفتاح ترخيص: يُرسل معرّف جهاز عشوائي والمفتاح إلى خدمة التراخيص لدينا (license.devandrepair.com) للتحقق من المفتاح وعدّ أجهزتك. ولا شيء غير ذلك."),
     ("الشراء","تتولى Paddle عمليات الشراء من الموقع عبر devandrepair.com، وتُرسل مفتاح الترخيص إلى البريد الذي تدخله هناك. وعلى آيفون تتولى Apple الشراء."),
     ("المشاركة","إذا ضغطت «شارك» ينتقل النص الذي اخترته إلى التطبيق الذي تحدده. ولا تراه قرينة."),
     ("خياراتك","احذف التطبيق فتُحذف بياناته من جهازك. للاستفسار عن بيانات الترخيص تواصل معنا عبر devandrepair.com.")],
 foot="من Dev and Repair", home="الرئيسية"),
}
ORDER=["en","fr","ar"]
def base(l): return "" if l=="en" else f"/{l}"
def head(l,page,depth,t):
    pre="../"*depth
    alts="".join(f'<link rel="alternate" hreflang="{o}" href="{SITE}{base(o)}/{page}">' if page else f'<link rel="alternate" hreflang="{o}" href="{SITE}{base(o)}/">' for o in ORDER)
    return f'<!DOCTYPE html><html lang="{l}" dir="{t["dir"]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(t["title"])}</title><meta name="description" content="{html.escape(t["desc"])}">{alts}<link rel="icon" href="{pre}img/icon.png"><link rel="stylesheet" href="{pre}style.css"></head><body><a class="skip" href="#main">{t["skip"]}</a>'
def chrome(l,page,depth,t):
    pre="../"*depth; b=base(l)
    pg=f"{page}/" if page else ""
    langs="".join(f'<a href="{base(o)}/{pg}" hreflang="{o}" lang="{o}"{" aria-current=\"true\"" if o==l else ""}>{T[o]["name"]}</a>' for o in ORDER)
    def cur(p): return ' aria-current="page"' if page==p else ""
    return f'<header><div class="wrap"><a class="mark" href="{b}/">Qarina</a><nav aria-label="Main"><a href="{b}/#how">{t["nav_how"]}</a><a href="{b}/pro/"{cur("pro")}>{t["nav_pro"]}</a><a href="{b}/privacy/"{cur("privacy")}>{t["nav_priv"]}</a><div class="langs">{langs}</div></nav></div></header>'
def foot(l,t):
    b=base(l)
    return f'<footer><div class="wrap"><span>Qarina, {t["foot"]}</span><span><a href="{b}/">{t["home"]}</a> &nbsp; <a href="{b}/pro/">{t["nav_pro"]}</a> &nbsp; <a href="{b}/privacy/">{t["nav_priv"]}</a></span></div></footer></body></html>'
def store(l,t):
    if LIVE_STORES and (APP_STORE or PLAY_STORE):
        out="".join(f'<a class="btn" href="{u}">{n}</a>' for n,u in ((t["ios"],APP_STORE),(t["android"],PLAY_STORE)) if u)
        return out
    return f'<span class="soon">{t["soon"]}</span>'
def home(l,t):
    b=base(l); im=lambda n,i:f'<img src="{"../" if l!="en" else ""}img/{n}-{l}.webp" width="540" height="1080" alt="{html.escape(t["img_alt"][i])}"{"" if i==0 else " loading=\"lazy\""}>'
    steps="".join(f'<div class="step"><h3>{a}</h3><p>{c}</p></div>' for a,c in t["steps"])
    worlds="".join(f"<li>{w}</li>" for w in t["worlds"]); pl="".join(f"<li>{x}</li>" for x in t["pro_l"])
    faq="".join(f"<div><dt>{q}</dt><dd>{a}</dd></div>" for q,a in t["faq"])
    return f'''<main id="main"><div class="wrap"><div class="hero"><div><h1>{t["h1"]}</h1><p class="lead">{t["lead"]}</p><div class="actions">{store(l,t)}<a class="btn ghost" href="#how">{t["cta_how"]}</a></div></div><div class="phone"><div class="screen">{im("play",0)}</div></div></div></div>
<section id="how"><div class="wrap"><h2>{t["how_h"]}</h2><div class="steps">{steps}</div></div></section>
<section><div class="wrap worlds"><div class="phone"><div class="screen">{im("majorelle",3)}</div></div><div><h2>{t["worlds_h"]}</h2><p style="margin-top:var(--space-lg)">{t["worlds_p"]}</p><ul>{worlds}</ul></div></div></section>
<section><div class="wrap"><h2>{t["free_h"]}</h2><p style="margin-top:var(--space-lg)">{t["free_p"]}</p></div></section>
<section><div class="wrap"><div class="sheet pro"><div><h2>{t["pro_h"]}</h2><p style="margin-top:var(--space-md)">{t["pro_p"]}</p><p style="margin-top:var(--space-lg)"><a href="{b}/pro/">{t["pro_more"]}</a></p></div><ul>{pl}</ul></div></div></section>
<section><div class="wrap"><h2>{t["faq_h"]}</h2><dl>{faq}</dl></div></section></main>'''
def pro(l,t):
    pl="".join(f"<li>{x}</li>" for x in t["pro_l"])
    btn=f'<a class="btn" href="{STORE_URL}">{t["buy"]}</a>' if PRO_STORE_LIVE else f'<span class="soon">{t["buy_soon"]}</span>'
    return f'<main id="main"><div class="wrap doc"><h1>{t["pf_h"]}</h1><p>{t["pf_lead"]}</p><h2>{t["pf_what"]}</h2><ul>{pl}</ul><h2>{t["pf_prices"]}</h2><p>{t["pf_price_p"]}</p><h2>{t["pf_how"]}</h2><p>{t["pf_how_p_ios"]}</p><p>{t["pf_how_p_web"]}</p><div class="actions">{btn}</div></div></main>'
def priv(l,t):
    body="".join(f"<h2>{a}</h2><p>{c}</p>" for a,c in t["pv"])
    return f'<main id="main"><div class="wrap doc"><h1>{t["pv_h"]}</h1><p>{t["pv_lead"]}</p>{body}</div></main>'
out="dist"; shutil.rmtree(out,ignore_errors=True); os.makedirs(out)
for l in ORDER:
    t=T[l]
    for page,fn in (("",home),("pro",pro),("privacy",priv)):
        depth=(0 if l=="en" else 1)+(1 if page else 0)
        d=os.path.join(out,*(([] if l=="en" else [l])+([page] if page else [])))
        os.makedirs(d,exist_ok=True)
        doc=head(l,page,depth,t)+chrome(l,page,depth,t)+fn(l,t)+foot(l,t)
        if l=="fr": doc=doc.replace(" :","&nbsp;:").replace("« ","«&nbsp;").replace(" »","&nbsp;»")
        open(os.path.join(d,"index.html"),"w",encoding="utf-8").write(doc)
for d in ("img","fonts"): shutil.copytree(d,os.path.join(out,d))
shutil.copy("style.css",out); shutil.copy("tokens.css",out); shutil.copy("base.css",out)
open(os.path.join(out,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
urls=[f"{SITE}{base(l)}/{p}" for l in ORDER for p in ("","pro/","privacy/")]
open(os.path.join(out,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{u}</loc></url>" for u in urls)+"</urlset>")
open(os.path.join(out,"_headers"),"w").write("""/*
  Referrer-Policy: strict-origin-when-cross-origin
  X-Content-Type-Options: nosniff
  X-Frame-Options: SAMEORIGIN
  Content-Security-Policy: default-src 'self'; img-src 'self' data:; style-src 'self'; font-src 'self'; frame-ancestors 'none'; object-src 'none'; base-uri 'none'; form-action 'none'
/fonts/*
  Cache-Control: public, max-age=31536000, immutable
/img/*
  Cache-Control: public, max-age=31536000, immutable
""")
open(os.path.join(out,"404.html"),"w",encoding="utf-8").write(head("en","",0,T["en"]).replace('href="style.css"','href="/style.css"').replace('href="img/icon.png"','href="/img/icon.png"').replace("<title>","<title>Not found. ")+chrome("en","",0,T["en"])+'<main id="main"><div class="wrap doc"><h1>404</h1><p>This page does not exist.</p><p><a href="/">Qarina</a></p></div></main>'+foot("en",T["en"]))
print("built",len(urls),"pages")
