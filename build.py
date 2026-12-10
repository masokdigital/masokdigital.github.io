import json, html, os
URL="https://YOURUSERNAME.github.io"
NAME="Masok"
EMAIL="your@email.com"; WA="8801XXXXXXXXX"; FORM="https://formspree.io/f/YOUR_FORM_ID"
UP="https://www.upwork.com/freelancers/YOUR_UPWORK"; FV="https://www.fiverr.com/YOUR_FIVERR"; LI="https://www.linkedin.com/in/YOUR_LINKEDIN"
NAV=[("index.html","Home"),("services.html","Services"),("case-studies.html","Case studies"),("reviews.html","Reviews"),("about.html","About"),("contact.html","Contact")]
FAQ=[
("What does Masok do?","Masok is a freelance digital marketer who manages Meta Ads and sets up conversion tracking (Meta Pixel, Conversions API, Google Tag Manager and GA4) for eCommerce brands selling to the USA."),
("What is the Meta Conversions API and do I need it?","The Conversions API (CAPI) sends purchase and funnel events from your server to Meta, alongside the browser Pixel. It helps recover events lost to browser privacy limits and ad blockers. If you spend on Meta Ads, it is usually worth setting up, with deduplication so events are not counted twice."),
("How do I know if my Meta tracking is broken?","Common signs are purchases in Meta that do not match your store orders, duplicate purchase events, a low event match quality score in Events Manager, or ROAS that changes without any change in sales. A tracking audit checks each of these."),
("Which platforms do you work with?","Shopify and WooCommerce stores, Meta Ads Manager, Google Tag Manager and Google Analytics 4. Most clients are eCommerce brands in the USA."),
("How do I get started?","Send your store link and what you want to measure through the contact page. I reply with the first things I would check.")]
def ld(path,extra=None):
    g=[{"@type":"ProfessionalService","@id":URL+"/#business","name":NAME+" – Meta Ads & Conversion Tracking","url":URL+"/","email":EMAIL,
        "description":"Freelance Meta Ads manager and conversion tracking specialist for USA eCommerce brands.","areaServed":{"@type":"Country","name":"United States"},
        "knowsAbout":["Meta Ads","Meta Pixel","Meta Conversions API","Google Tag Manager","Google Analytics 4","eCommerce tracking"],
        "sameAs":[UP,FV,LI]}]
    if extra:g+=extra
    return json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False)
def faq_ld(items):return {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in items]}
def crumb_ld(label,path):return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":URL+"/"},{"@type":"ListItem","position":2,"name":label,"item":URL+"/"+path}]}
def faq_html(items):return '<section class="faq"><div class="wrap"><h2>Common questions</h2>'+''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q,a in items)+'</div></section>'
def page(path,title,desc,body,extra=None,script=True):
    nav=''.join(f'<li><a href="/{p if p!="index.html" else ""}"{" aria-current=\"page\"" if p==path else ""}>{l}</a></li>' for p,l in NAV)
    canon=URL+"/"+("" if path=="index.html" else path)
    out=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}"><meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{URL}/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;700;800&family=Instrument+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css">
<script type="application/ld+json">{ld(path,extra)}</script></head><body>
<header><div class="wrap"><nav aria-label="Main"><a class="logo" href="/">{NAME}<i>.</i></a><ul>{nav}</ul></nav></div></header>
<main>{body}</main>
<footer><div class="wrap"><span>© <span id="yr"></span> {NAME}. Meta Ads &amp; conversion tracking for eCommerce.</span>
<span><a href="{UP}">Upwork</a><a href="{FV}">Fiverr</a><a href="{LI}">LinkedIn</a><a href="mailto:{EMAIL}">Email</a></span></div></footer>
<a class="wa" href="https://wa.me/{WA}">WhatsApp</a><script>document.getElementById("yr").textContent=new Date().getFullYear()</script><script src="/script.js" defer></script></body></html>'''
    os.makedirs(os.path.dirname(path) or ".",exist_ok=True)
    open(path,"w").write(out)
def hero(h1,p,label=None):
    return f'<section class="dark page-hero"><div class="wrap"><div class="crumbs"><a href="/">Home</a> / {label}</div><h1>{h1}</h1><p class="muted lead" style="margin:0">{p}</p></div></section>'
band='<section class="band"><div class="wrap"><h2>Get a tracking audit for your store</h2><a class="btn" href="/contact.html">Contact me</a></div></section>'

FAQ=[
("What does Masok do?","Masok is a freelance digital marketer who runs Meta Ads and Google Ads and sets up conversion tracking: Meta Pixel, Conversions API, event parameters, Google Ads conversions, GA4 and Google Tag Manager. Clients are eCommerce brands and service businesses, mostly in the USA."),
("What is Event Match Quality and what score can you reach?","Event Match Quality (EMQ) is Meta's 0 to 10 score for how well your events can be matched to real people. I send the right customer data (hashed email, phone, name, fbp, fbc, IP and user agent) through the Pixel and Conversions API, and aim for 9/10 or higher where your site collects that data."),
("What is the Meta Conversions API and do I need it?","The Conversions API (CAPI) sends events from your server to Meta alongside the browser Pixel. It recovers events lost to browser privacy limits and ad blockers. If you spend on Meta Ads, it is usually worth setting up, with deduplication so events are not counted twice."),
("Do you only work with eCommerce stores?","No. I track and advertise for eCommerce stores (Shopify, WooCommerce) and for service websites that need leads, calls, form submissions and bookings."),
("Can you manage ads and fix tracking together?","Yes. Tracking and ad management are the same job: campaigns only improve when the conversions they optimise for are correct."),
("How do I get started?","Send your website link and what you want to measure through the contact page. I reply with the first things I would check.")]
S=[ # slug,group,title,short,intro,includes,problems,faq
("meta-ads-management","Meta Ads","Meta Ads campaign setup and management","Campaign setup, optimization and ongoing management for Facebook and Instagram ads.",
 "I build Meta Ads campaigns from scratch or take over an existing account, then optimise it every week against real conversion data.",
 ["Account and campaign structure (prospecting, retargeting)","Audience, placement and budget setup","Creative and copy testing plan","Weekly optimization and scaling decisions","Reporting you can read in five minutes"],
 ["Spend is high but purchases or leads are low","Campaigns are scattered with no testing plan","Meta reports results that do not match your orders"],
 [("What is included in Meta Ads management?","Campaign setup, audience and budget control, creative testing, weekly optimization and regular reporting. Tracking is checked first so campaigns optimise on correct data."),("Do you manage ads for service businesses too?","Yes. For service sites I optimise for leads, calls or bookings instead of purchases.")]),
("meta-pixel-events","Meta Ads","Meta Pixel and event setup","Standard and custom events with correct event parameters, tested in Events Manager.",
 "A Pixel that only fires PageView is not enough. I set up the full set of events with the parameters Meta needs to optimise.",
 ["ViewContent, AddToCart, InitiateCheckout, Purchase, Lead","Event parameters: value, currency, content_ids, content_type, num_items","Custom events and conversions","Testing with Events Manager and Meta Pixel Helper","Documentation of every event"],
 ["Purchase events fire twice or with no value","content_ids do not match your catalog","Events fire on the wrong pages"],
 [("Which event parameters matter most?","For purchases: value, currency, content_ids, content_type and num_items. Correct values let Meta optimise for revenue, not just clicks."),("How do you test the events?","I check each event in Events Manager Test Events and Meta Pixel Helper before and after launch.")]),
("meta-conversions-api","Meta Ads","Meta Conversions API (CAPI) setup","Server-side events with deduplication, sent alongside your Pixel.",
 "I set up the Conversions API so Meta still receives your events when browsers block the Pixel.",
 ["CAPI through GTM server container, Shopify or WooCommerce setup","Event deduplication with matching event IDs","Customer data parameters for better matching","Server events checked in Events Manager","Setup notes for your team"],
 ["Purchases in Meta are lower than your store orders","Events are duplicated after enabling CAPI","Meta warns about missing server events"],
 [("Does CAPI replace the Pixel?","No. Best practice is to run both and deduplicate them using the same event ID."),("Which platforms can you set CAPI up on?","Shopify, WooCommerce and custom sites, using a GTM server container or a platform integration.")]),
("event-match-quality","Meta Ads","Event Match Quality improvement (aim: 9/10)","Raise your Event Match Quality score by sending the right customer data.",
 "Event Match Quality is Meta's score for how well each event can be matched to a person. A higher score gives the algorithm better data.",
 ["Audit of your current EMQ per event","Hashed email, phone, name, location parameters","fbp, fbc, IP address and user agent","Pixel and CAPI both sending the same data","Before and after score check"],
 ["EMQ is 4 to 6 out of 10","Server events have no customer data","fbp and fbc are missing from server events"],
 [("What EMQ score can you reach?","I aim for 9/10 or higher. The final score depends on the customer data your site collects, for example whether email and phone are captured at checkout or in forms."),("Why does EMQ matter?","A better match rate helps Meta attribute conversions and optimise delivery, which usually improves campaign efficiency.")]),
("google-ads-management","Google Ads","Google Ads management","Search, Shopping and Performance Max campaigns built on correct conversion data.",
 "I set up and optimise Google Ads campaigns, starting from the conversions they will learn from.",
 ["Search, Shopping and Performance Max setup","Keyword, negative keyword and budget control","Conversion goals and bidding strategy","Search term and placement cleanup","Weekly optimization and reports"],
 ["Clicks are expensive and do not convert","Performance Max spends without clear results","Smart bidding learns from the wrong conversions"],
 [("What do you optimise Google Ads for?","For real business outcomes: purchases and revenue for stores, leads, calls and bookings for service sites."),("Do you fix conversion tracking too?","Yes. I check and fix Google Ads conversions before changing campaigns.")]),
("google-ads-conversion-tracking","Google Ads","Google Ads conversion tracking","Purchases, leads, calls and form submits recorded correctly in Google Ads.",
 "Google Ads bidding is only as good as the conversions it receives. I set them up so the numbers match your business.",
 ["Conversion actions for purchases, leads, calls and forms","Conversion Linker and tag setup in GTM","Enhanced Conversions","Conversion value and currency","Primary and secondary goal cleanup"],
 ["Conversions show zero or are duplicated","Page views are counted as conversions","Reported conversions do not match real leads"],
 [("What are Enhanced Conversions?","Enhanced Conversions send hashed customer data to Google to improve conversion measurement. I set them up where your site collects it."),("Can you track phone calls and form submits?","Yes. Calls from ads, click-to-call and form submissions can be tracked as conversions.")]),
("ga4-tracking","Tracking","GA4 tracking setup","GA4 events, key events and ecommerce reporting that match your real numbers.",
 "I set up or repair GA4 so you can see where revenue and leads actually come from.",
 ["GA4 property and data stream setup","Ecommerce and lead events","Key events (conversions)","Custom dimensions and cross-domain tracking","Check of GA4 revenue against store orders"],
 ["GA4 revenue does not match your store","Key events are missing or duplicated","Traffic is attributed to the wrong source"],
 [("Can GA4 match my Shopify or WooCommerce orders?","Close matches are possible with a correct dataLayer and purchase event. I compare GA4 with real orders to confirm it."),("Do you track leads in GA4 too?","Yes. Form submits, calls, WhatsApp clicks and bookings can all be tracked as events.")]),
("service-website-tracking","Tracking","Service website tracking","Track leads, calls, forms and bookings for service businesses.",
 "Service websites do not have a checkout, so the important actions are leads. I track every one of them and send them to Meta, Google Ads and GA4.",
 ["Form submit tracking","Phone call and click-to-call tracking","WhatsApp and chat clicks","Booking and appointment tracking","Lead events to Meta, Google Ads and GA4"],
 ["You do not know which ads produce leads","Form submits fire even when the form fails","Calls are not tracked at all"],
 [("What can be tracked on a service website?","Form submissions, calls, WhatsApp clicks, booking confirmations and thank-you page visits."),("Can lead events be sent to Meta and Google together?","Yes. One setup in Google Tag Manager can send the same lead event to Meta, Google Ads and GA4.")]),
("google-tag-manager","Tracking","Google Tag Manager setup","A clean container with a proper dataLayer and tags that fire only when they should.",
 "Google Tag Manager is the control centre for all your tracking. I build it tidy so it is easy to maintain.",
 ["Container audit and cleanup","Clear naming for tags, triggers and variables","dataLayer implementation","Preview and debug testing","Handover documentation"],
 ["Tags fire on every page or not at all","Nobody knows what is inside the container","Old tags create duplicate conversions"],
 [("Can you clean up an existing container?","Yes. I audit it, remove duplicates and rename items so it is clear what each tag does."),("Do I need GTM for Meta and Google tracking?","It is the most flexible way to run both and is needed for a server-side setup.")])]
GROUPS=["Meta Ads","Google Ads","Tracking"]
band='<section class="band"><div class="wrap"><h2>Get your tracking and ads checked</h2><a class="btn" href="/contact.html">Contact me</a></div></section>'
def card(x):return f'<div class="card"><h3>{x[2]}</h3><p>{x[3]}</p><a class="more" href="/services/{x[0]}.html">Learn more</a></div>'
# HOME
home=f'''<section class="dark hero"><div class="wrap grid"><div>
<h1>Meta Ads and Google Ads that scale, because the tracking is right.</h1>
<p class="muted">I set up, optimise and manage Meta and Google ad campaigns, and fix Pixel, Conversions API, events, GA4 and conversion tracking for eCommerce brands and service businesses.</p>
<div class="cta"><a class="btn" href="/contact.html">Get a tracking audit</a><a class="btn ghost" href="/case-studies.html">See case studies</a></div>
<div class="proof"><div><b>5+ years</b>Ads and tracking</div><div><b>Aim 9/10</b>Event Match Quality</div><div><b>USA</b>eCommerce and services</div></div></div>
<div class="stream" aria-label="Example of events reaching Meta"><h3><span>Events received by Meta</span><span>Pixel + CAPI</span></h3>
<div class="ev"><span class="dot"></span><span class="n">ViewContent</span><span class="t"><em>Deduplicated</em></span></div>
<div class="ev"><span class="dot"></span><span class="n">AddToCart</span><span class="t"><em>Deduplicated</em></span></div>
<div class="ev"><span class="dot"></span><span class="n">InitiateCheckout</span><span class="t"><em>Deduplicated</em></span></div>
<div class="ev"><span class="dot"></span><span class="n">Purchase</span><span class="t"><em>Value $128.00 · Matched</em></span></div></div></div></section>
<section><div class="wrap"><h2>Ads and tracking in one place</h2><p class="lead muted">The person running your campaigns also makes sure the numbers can be trusted.</p>
<div class="cards">{''.join(card(x) for x in S)}</div></div></section>
<section class="dark"><div class="wrap"><h2>How we work together</h2><p class="lead muted">Five steps, no surprises.</p><div class="steps">
<div class="step"><h3>Audit</h3><p>I review your current ads and tracking.</p></div><div class="step"><h3>Plan</h3><p>We agree what to track and what to test.</p></div>
<div class="step"><h3>Implement</h3><p>I set up tracking and launch or fix campaigns.</p></div><div class="step"><h3>Test</h3><p>Every event is checked before we trust it.</p></div>
<div class="step"><h3>Optimise</h3><p>Weekly improvements and clear reports.</p></div></div></div></section>
{faq_html(FAQ)}{band}'''
page("index.html","Meta Ads, Google Ads & Conversion Tracking | "+NAME,"Freelance Meta Ads and Google Ads manager. Meta Pixel, Conversions API, event match quality, Google Ads conversions and GA4 tracking for eCommerce and service businesses.",home,[faq_ld(FAQ[:5])])
# SERVICES HUB
hub=''.join(f'<h2 class="grp">{g}</h2><div class="cards">{"".join(card(x) for x in S if x[1]==g)}</div>' for g in GROUPS)
page("services.html","Services: Meta Ads, Google Ads, Pixel, CAPI, GA4 | "+NAME,"Meta Ads management, Meta Pixel and events, Conversions API, Event Match Quality, Google Ads, Google conversion tracking, GA4 and service website tracking.",
 hero("Services","Meta Ads, Google Ads and the tracking that makes them work.","Services")+f'<section><div class="wrap">{hub}</div></section>'+band,[crumb_ld("Services","services.html")])
# SERVICE DETAIL PAGES
for slug,g,t,short,intro,inc,prob,fq in S:
    rel=''.join(f'<a href="/services/{x[0]}.html">{x[2]}</a>' for x in S if x[0]!=slug and x[1]==g)
    body=hero(t,short,f'<a href="/services.html">Services</a> / {t}')+f'''<section><div class="wrap"><p class="lead">{intro}</p><div class="two">
<div class="card"><h2 style="font-size:22px">What is included</h2><ul>{"".join(f"<li>{i}</li>" for i in inc)}</ul></div>
<div class="card"><h2 style="font-size:22px">Problems I fix</h2><ul>{"".join(f"<li>{i}</li>" for i in prob)}</ul></div></div>
<p class="related" style="margin-top:30px"><b>Related: </b>{rel}</p></div></section>{faq_html(fq)}{band}'''
    svc={"@type":"Service","name":t,"description":short,"provider":{"@id":URL+"/#business"},"areaServed":{"@type":"Country","name":"United States"},"url":URL+f"/services/{slug}.html"}
    bc={"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":URL+"/"},{"@type":"ListItem","position":2,"name":"Services","item":URL+"/services.html"},{"@type":"ListItem","position":3,"name":t,"item":URL+f"/services/{slug}.html"}]}
    page(f"services/{slug}.html",t+" | "+NAME,short+" By "+NAME+".",body,[svc,bc,faq_ld(fq)])
# CASES
CASES=[("Fashion eCommerce · USA","Fixing Meta tracking and scaling purchases","Pixel-only tracking, duplicate purchase events and a low Event Match Quality score.","Rebuilt Pixel and Conversions API with deduplication and customer data matching.",[("X/10","Event Match Quality"),("+XX%","Reported purchases"),("X.Xx","ROAS")]),
("Home & Garden · USA","Meta Ads campaign restructure","Scattered campaigns, wasted spend and no testing plan.","New prospecting and retargeting structure, creative testing and weekly reporting.",[("+XX%","Revenue"),("X.Xx","ROAS"),("-XX%","CPA")]),
("Service business · USA","Lead tracking for Google Ads and Meta","Forms, calls and bookings were not tracked, so ads optimised blindly.","Form, call and booking events sent to Google Ads, Meta and GA4 from one GTM setup.",[("XX","Leads tracked per month"),("-XX%","Cost per lead"),("3","Platforms in sync")]),
("Shopify Store · USA","GA4 and Google Ads conversion fix","GA4 revenue did not match Shopify and Google Ads conversions were duplicated.","Clean ecommerce dataLayer, GA4 key events and Google Ads Enhanced Conversions.",[("98%","Order match"),("6","Funnel events"),("1","Clean container")])]
cs=''.join(f'<article class="case"><div class="info"><div class="tag">{a}</div><h2>{b}</h2><dl><dt>Problem</dt><dd>{c}</dd><dt>What I did</dt><dd>{d}</dd></dl><div class="results">{"".join(f"<div><b>{x}</b><small>{y}</small></div>" for x,y in r)}</div></div><div class="shot"><span>Add a results screenshot here</span></div></article>' for a,b,c,d,r in CASES)
page("case-studies.html","Case studies: Meta Ads, Google Ads & tracking | "+NAME,"Real examples of Meta Ads, Google Ads and conversion tracking work, with the problem, the fix and the results.",hero("Case studies","Client names are private. Replace the placeholder numbers with your real results.","Case studies")+f'<section><div class="wrap">{cs}</div></section>'+band,[crumb_ld("Case studies","case-studies.html")])
# REVIEWS
rv=''.join('<figure class="quote"><div class="stars" aria-label="5 stars">★★★★★</div><p>EDIT: paste a real client review here.</p><figcaption class="who"><b>Client name</b>Store owner, USA</figcaption></figure>' for _ in range(3))
vids=''.join('<div class="vid"><div class="ph">Video review slot. Replace this div with a YouTube block (see README).</div></div>' for _ in range(2))
page("reviews.html","Client reviews | "+NAME,"Written and video reviews from Meta Ads, Google Ads and tracking clients on Upwork and Fiverr.",hero("What clients say","Reviews from Upwork and Fiverr clients.","Reviews")+f'<section class="dark"><div class="wrap"><div class="rev">{rv}</div><h2 style="margin-top:56px">Video reviews</h2><div class="videos">{vids}</div></div></section>'+band,[crumb_ld("Reviews","reviews.html")])
# ABOUT
ab=f'''<section><div class="wrap"><div class="two"><div><h2>I work where advertising meets data</h2>
<p style="margin-bottom:14px">I am {NAME}, a freelance digital marketer with 5+ years of experience in Meta Ads, Google Ads and conversion tracking. I mainly work with eCommerce brands in the USA, and with service businesses that need leads.</p>
<p style="margin-bottom:14px">I handle the full chain: campaign setup and optimization, Meta Pixel, Conversions API, event parameters, Event Match Quality, Google Ads conversions, GA4 and Google Tag Manager.</p>
<p>EDIT: add your own short story here: how you started, what you are best at, and how you work with clients.</p>
<p style="margin-top:22px"><a class="btn" href="/contact.html">Work with me</a></p></div>
<div class="card" style="display:flex;align-items:center;justify-content:center;min-height:300px;color:var(--muted)">Add your photo here</div></div></div></section>'''
page("about.html","About | "+NAME,"About "+NAME+": freelance Meta Ads and Google Ads specialist with 5+ years of experience in conversion tracking for eCommerce and service businesses.",hero("About me","Freelance ads and tracking specialist.","About")+ab+band,[crumb_ld("About","about.html")])
# CONTACT
ct=f'''<section><div class="wrap contact"><div><h2>Tell me what is not tracking</h2><p class="muted">Send your website link and what you want to measure. I reply with the first things I would check.</p>
<ul><li><a href="https://wa.me/{WA}">Chat on WhatsApp</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{UP}">Hire me on Upwork</a></li><li><a href="{FV}">Order on Fiverr</a></li><li><a href="{LI}">LinkedIn</a></li></ul></div>
<form id="form" action="{FORM}" method="POST"><label>Full name<input name="name" required autocomplete="name"></label><label>Email<input name="email" type="email" required autocomplete="email"></label>
<label>Website<input name="website" placeholder="https://"></label><label>What do you need?<select name="service">{"".join(f"<option>{x[2]}</option>" for x in S)}<option>Tracking audit</option><option>Something else</option></select></label>
<label>Message<textarea name="message" required></textarea></label><input class="hp" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true"><button class="btn" type="submit">Send message</button><p id="msg" role="status"></p></form></div></section>'''
page("contact.html","Contact | "+NAME,"Contact "+NAME+" for Meta Ads, Google Ads, Pixel, Conversions API, GA4 or conversion tracking.",hero("Contact","Tell me about your website and what you want to measure.","Contact")+ct,[crumb_ld("Contact","contact.html")])
page("404.html","Page not found | "+NAME,"Page not found.",hero("Page not found","That page does not exist. Try the home page.","404")+'<section><div class="wrap"><a class="btn" href="/">Go home</a></div></section>')
paths=["","services.html","case-studies.html","reviews.html","about.html","contact.html"]+[f"services/{x[0]}.html" for x in S]
open("sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{URL}/{p}</loc></url>' for p in paths)+'</urlset>')
open("robots.txt","w").write(f"User-agent: *\nAllow: /\n\nSitemap: {URL}/sitemap.xml\n")
open("llms.txt","w").write(f"# {NAME} – Meta Ads, Google Ads & Conversion Tracking\n> Freelance digital marketer with 5+ years of experience. Meta Ads setup, optimization and management, Meta Pixel, Conversions API, event parameters, Event Match Quality, Google Ads, Google Ads conversion tracking, GA4, Google Tag Manager and service website tracking. Clients: eCommerce brands and service businesses, mainly in the USA.\n\n## Pages\n- [Home]({URL}/)\n- [Services]({URL}/services.html)\n"+''.join(f"- [{x[2]}]({URL}/services/{x[0]}.html): {x[3]}\n" for x in S)+f"- [Case studies]({URL}/case-studies.html)\n- [Reviews]({URL}/reviews.html)\n- [About]({URL}/about.html)\n- [Contact]({URL}/contact.html)\n\n## Profiles\n- [Upwork]({UP})\n- [Fiverr]({FV})\n- [LinkedIn]({LI})\n")
