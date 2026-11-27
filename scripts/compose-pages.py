"""Compose the Mdihni source pages (EN in the root, NL in /nl) from one template.

Usage:  python scripts/compose-pages.py .
Edit the texts here, run this script, then scripts/prepare-pages.py builds the published site.
It overwrites the 18 page files; header, footer and both languages stay consistent."""
import json, sys
from pathlib import Path

REPO = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
SITE = 'https://mdihni.com/'
ARROW = '<svg aria-hidden="true" width="16" height="16" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M3.5 10h13M11 4.5l5.5 5.5-5.5 5.5"/></svg>'

NAV = [('services', 'Services', 'Diensten'), ('approach', 'Approach', 'Werkwijze'),
       ('working-capital', 'Calculator', 'Rekenhulp'), ('about', 'About', 'Over Mdihni'), ('contact', 'Contact', 'Contact')]
SVC = {'en': [('financial-analysis', 'Financial analysis'), ('reporting', 'Management reporting'), ('planning', 'Budgeting &amp; forecasting'), ('cashflow', 'Cash flow &amp; working capital'), ('control', 'Finance &amp; control'), ('modelling', 'Decision support')],
       'nl': [('financial-analysis', 'Financiële analyse'), ('reporting', 'Managementrapportage'), ('planning', 'Begroting &amp; prognose'), ('cashflow', 'Cashflow &amp; werkkapitaal'), ('control', 'Finance &amp; control'), ('modelling', 'Beslisondersteuning')]}

def T(lang, en, nl): return en if lang == 'en' else nl
def url(name, lang): return SITE + ('nl/' if lang == 'nl' else '') + ('' if name == 'index' else name + '.html')
def cur(n, name): return ' aria-current="page"' if n == name else ''

def page(name, lang, title, desc, body, *, ld=None, preload=''):
    a = '../' if lang == 'nl' else ''
    other = 'nl' if lang == 'en' else 'en'
    switch = ('nl/' if lang == 'en' else '../') + name + '.html'
    own = name + '.html'
    nav = ''.join(f'<a href="{n}.html"{cur(n, name)}>{T(lang, e, d)}</a>' for n, e, d in NAV)
    mnav = f'<a href="index.html"{cur("index", name)}>Home</a>' + nav
    en_link = f'<a href="{own if lang == "en" else switch}" hreflang="en" lang="en" aria-label="English"{" aria-current=\"true\"" if lang == "en" else ""}>EN</a>'
    nl_link = f'<a href="{own if lang == "nl" else switch}" hreflang="nl" lang="nl" aria-label="Nederlands"{" aria-current=\"true\"" if lang == "nl" else ""}>NL</a>'
    org = {"@context": "https://schema.org", "@type": "Organization", "name": "Mdihni Advisory", "url": SITE,
           "logo": SITE + "assets/logo-monogram.webp", "email": "contact@mdihni.com", "telephone": "+31683515003",
           "description": T(lang, "Independent finance and control practice in Eindhoven: financial analysis, management reporting, budgeting and forecasting, cash flow and decision support. Meetings by appointment.",
                            "Onafhankelijke finance & control-praktijk in Eindhoven: financiële analyse, managementrapportage, begroting en prognose, cashflow en beslisondersteuning. Gesprekken op afspraak.")}
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in [org] + (ld or []))
    f_services = ''.join(f'<li><a href="services.html#{i}">{t}</a></li>' for i, t in SVC[lang])
    f_practice = ''.join(f'<li><a href="{n}.html">{T(lang, e, d)}</a></li>' for n, e, d in NAV[1:])
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="dark light">
<meta name="theme-color" content="#0a1324">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url(name, lang)}">
<link rel="alternate" hreflang="en" href="{url(name, 'en')}">
<link rel="alternate" hreflang="nl" href="{url(name, 'nl')}">
<link rel="alternate" hreflang="x-default" href="{url(name, 'en')}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Mdihni Advisory">
<meta property="og:locale" content="{T(lang, 'en_GB', 'nl_NL')}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url(name, lang)}">
<meta property="og:image" content="{SITE}assets/social-cover.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{T(lang, 'Building in the Fontys Eindhoven entrepreneurial environment', 'Gebouw in de ondernemersomgeving van Fontys Eindhoven')}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}assets/social-cover.jpg">
<link rel="icon" href="{a}assets/favicon.ico" sizes="any">
<link rel="icon" href="{a}assets/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="{a}assets/apple-touch-icon.png">
<link rel="preload" href="{a}assets/fonts/manrope.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{a}assets/fonts/cormorant.woff2" as="font" type="font/woff2" crossorigin>
{preload}<link rel="stylesheet" href="{a}assets/site.css?v=13">
<script>document.documentElement.classList.add('js')</script>
<script defer src="{a}assets/vendor/lenis-1.3.26.min.js"></script>
<script defer src="{a}assets/site.js?v=13"></script>
{lds}
</head>
<body>
<a class="skip-link" href="#main">{T(lang, 'Skip to content', 'Direct naar de inhoud')}</a>
<header class="site-header" id="top">
<div class="wrap header-inner">
<a class="brand" href="index.html" aria-label="Mdihni Advisory, home"><img src="{a}assets/monogram-light.webp" width="38" height="38" alt=""><span class="brand-name"><strong>MDIHNI</strong><small>ADVISORY</small></span></a>
<nav class="nav" aria-label="{T(lang, 'Main navigation', 'Hoofdnavigatie')}">{nav}</nav>
<div class="header-end">
<nav class="lang" aria-label="{T(lang, 'Choose language', 'Kies taal')}">{en_link}{nl_link}</nav>
<a class="btn" href="contact.html">{T(lang, 'Plan a conversation', 'Plan een gesprek')}</a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="mobile-menu" aria-label="{T(lang, 'Open menu', 'Menu openen')}"><span></span><span></span></button>
</div>
</div>
</header>
<div class="mobile-menu" id="mobile-menu" data-lenis-prevent>
<nav aria-label="{T(lang, 'Mobile navigation', 'Mobiele navigatie')}">{mnav}</nav>
<div class="menu-foot"><a class="btn" href="contact.html">{T(lang, 'Plan a conversation', 'Plan een gesprek')}{ARROW}</a><a href="mailto:contact@mdihni.com">contact@mdihni.com</a><a href="tel:+31683515003">+31 6 83515003</a><a href="{switch}" lang="{other}">{T(lang, 'Nederlands', 'English')}</a></div>
</div>
<main id="main" tabindex="-1">
{body}
</main>
<footer class="footer theme-deep">
<div class="wrap">
<div class="footer-top">
<div class="footer-intro"><p class="footer-lead">{T(lang, 'Finance and control support for entrepreneurs and SMEs.', 'Finance &amp; control-ondersteuning voor ondernemers en mkb-bedrijven.')}</p><a class="link" href="contact.html">{T(lang, 'Plan a conversation', 'Plan een gesprek')}{ARROW}</a></div>
<div><h2>{T(lang, 'Services', 'Diensten')}</h2><ul>{f_services}</ul></div>
<div><h2>{T(lang, 'Practice', 'Praktijk')}</h2><ul>{f_practice}</ul></div>
<div><h2>Contact</h2><ul><li><a href="mailto:contact@mdihni.com">contact@mdihni.com</a></li><li><a href="mailto:ihab@mdihni.com">ihab@mdihni.com</a></li><li><a href="tel:+31683515003">+31 6 83515003</a></li><li><span>{T(lang, 'Eindhoven, by appointment', 'Eindhoven, op afspraak')}</span></li></ul></div>
</div>
<div class="wordmark" aria-hidden="true"><img src="{a}assets/monogram-light.webp" width="96" height="96" alt="" loading="lazy"><span><span class="wm">Mdihni <em>Advisory</em></span><span class="wm-sub">{T(lang, "Finance · Control · Clarity · Eindhoven", "Finance · Control · Helderheid · Eindhoven")}</span></span></div>
<div class="footer-bottom"><span>© <span id="year">2026</span> Mdihni Advisory</span><nav aria-label="{T(lang, 'Legal', 'Juridisch')}"><a href="privacy.html">Privacy</a><a href="disclaimer.html">Disclaimer</a><a href="{switch}" lang="{other}">{T(lang, 'Nederlands', 'English')}</a><a href="#top">{T(lang, 'Back to top', 'Naar boven')}</a></nav></div>
</div>
</footer>
</body>
</html>
'''

def page_hero(lang, label, h1, lead, extra='', aside=''):
    side = f'<div class="rise" style="--d:.22s">{aside}</div>' if aside else ''
    cls = 'wrap' if aside else 'wrap solo'
    return f'''<section class="page-hero theme-dark texture"><div class="{cls}"><div>
<p class="label rise">{label}</p>
<h1 class="display rise" style="--d:.08s">{h1}</h1>
<p class="lead rise" style="--d:.16s">{lead}</p>{extra}
</div>{side}</div></section>'''

def aside_list(head, tag, items):
    # items: (href, number, title, subtitle)
    rows = ''.join(f'<a href="{h}"><span class="n">{n}</span><span>{t}' + (f'<small>{sub}</small>' if sub else '') + f'</span>{ARROW}</a>' for h, n, t, sub in items)
    return f'<div class="aside"><div class="aside-head"><span>{head}</span><span>{tag}</span></div><nav class="aside-list" aria-label="{head}">{rows}</nav></div>'

def cta(lang, h, p, btn):
    return f'''<section class="cta theme-deep texture" aria-labelledby="cta-title"><div class="wrap cta-grid">
<div data-reveal><h2 class="display" id="cta-title">{h}</h2><p class="lead">{p}</p></div>
<div class="cta-side" data-reveal><a class="btn btn-solid" href="contact.html">{btn}{ARROW}</a>
<span>{T(lang, 'Or directly', 'Of direct')}: <a class="plain" href="mailto:contact@mdihni.com">contact@mdihni.com</a> · <a class="plain" href="tel:+31683515003">+31 6 83515003</a></span></div>
</div></section>'''

# ------------------------------------------------------------------ shared content
ROWS = {'en': ['Results, margins and the drivers behind your numbers.', 'Monthly reports and KPIs that show where you stand.', 'Plans, assumptions and scenarios you can assess.', 'Where cash goes, and where it is tied up.', 'Clearer financial processes and routines.', 'Structured analysis for a specific business question.'],
        'nl': ['Resultaten, marges en de drijfveren achter uw cijfers.', 'Maandrapportages en KPI’s die laten zien waar u staat.', 'Plannen, aannames en scenario’s die u kunt beoordelen.', 'Waar het geld naartoe gaat, en waar het vastzit.', 'Duidelijkere financiële processen en routines.', 'Gestructureerde analyse voor een concrete zakelijke vraag.']}

PRINCIPLES = {'en': [('Question first', 'Every engagement starts with the decision the analysis needs to support.'), ('Traceable numbers', 'Figures can be followed back to their source, and assumptions are stated openly.'), ('Plain language', 'Findings are explained clearly, with the points that need attention made explicit.'), ('Agreed scope', 'Question, information, timing and output are agreed before work begins.')],
              'nl': [('Eerst de vraag', 'Elke opdracht begint bij de beslissing die de analyse moet ondersteunen.'), ('Herleidbare cijfers', 'Cijfers zijn terug te voeren op hun bron en aannames worden open benoemd.'), ('Heldere taal', 'Bevindingen worden begrijpelijk uitgelegd, met de aandachtspunten expliciet benoemd.'), ('Afgesproken scope', 'Vraag, informatie, planning en resultaat worden vooraf afgestemd.')]}

def report(lang):
    en = lang == 'en'
    months = ['Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov'] if en else ['jun', 'jul', 'aug', 'sep', 'okt', 'nov']
    act = [162, 170, 158, 175, 179, 184]; bud = [165, 166, 168, 170, 173, 176.6]
    fmt = (lambda x: f'{x:g}') if en else (lambda x: f'{x:g}'.replace('.', ','))
    bars = ''.join(f'<div class="bar" role="img" aria-label="{m}: {T(lang, "actual", "realisatie")} €{fmt(a)}k, {T(lang, "budget", "begroting")} €{fmt(b)}k"><span class="a" style="height:{a/200*100:.1f}%"></span><span class="b" style="height:{b/200*100:.1f}%"></span></div>' for m, a, b in zip(months, act, bud))
    k = ([('Revenue', '€184.0k', 'up', '+4.2% vs budget'), ('Gross margin', '38.5%', 'down', '−1.1 pt vs budget'), ('Operating costs', '€51.2k', 'down', '+2.4% vs budget'), ('EBITDA', '€19.6k', 'down', '−1.5% vs budget')] if en else
         [('Omzet', '€ 184,0k', 'up', '+4,2% t.o.v. begroting'), ('Brutomarge', '38,5%', 'down', '−1,1 pt t.o.v. begroting'), ('Bedrijfskosten', '€ 51,2k', 'down', '+2,4% t.o.v. begroting'), ('EBITDA', '€ 19,6k', 'down', '−1,5% t.o.v. begroting')])
    kp = ''.join(f'<div class="kpi"><dt>{a}</dt><dd><span class="v">{b}</span><span class="delta {c}">{d}</span></dd></div>' for a, b, c, d in k)
    return f'''<div class="report" data-reveal>
<div class="report-top"><strong>{T(lang, 'Example company', 'Voorbeeldbedrijf')}</strong><span class="tag">{T(lang, 'Illustrative · fictional figures', 'Illustratief · fictieve cijfers')}</span></div>
<div class="report-body">
<h3>{T(lang, 'Monthly report', 'Maandrapportage')}</h3><p class="sub">{T(lang, 'November · actual against budget', 'November · realisatie tegenover begroting')}</p>
<dl class="kpis">{kp}</dl>
<div class="chart"><div class="legend"><span><i style="background:#dfe7f7"></i>{T(lang, 'Revenue, actual', 'Omzet, realisatie')}</span><span><i style="background:#3b5584"></i>{T(lang, 'Budget', 'Begroting')}</span></div>
<div class="bars">{bars}</div><div class="bar-labels" aria-hidden="true">{''.join(f'<span>{m}</span>' for m in months)}</div></div>
<p class="comment"><strong>{T(lang, 'Variance note.', 'Toelichting.')}</strong> {T(lang, 'Revenue is ahead of budget, but margin is under pressure. Review purchase prices and product mix before the next forecast.', 'De omzet ligt boven begroting, maar de marge staat onder druk. Bekijk inkoopprijzen en productmix vóór de volgende prognose.')}</p>
<p class="fineprint">{T(lang, 'Fictional example showing a possible report structure. Not a client result.', 'Fictief voorbeeld van een mogelijke rapportstructuur. Geen klantresultaat.')}</p>
</div></div>'''

# ------------------------------------------------------------------ HOME
def home(lang):
    a = '../' if lang == 'nl' else ''
    rows = ''.join(f'<a class="row" href="services.html#{i}"><span class="n">0{k+1}</span><h3>{t}</h3><p>{ROWS[lang][k]}</p><span class="arrow">{ARROW}</span></a>' for k, (i, t) in enumerate(SVC[lang]))
    pr = ''.join(f'<article class="col"><span class="n">0{k+1}</span><h3>{h}</h3><p>{p}</p></article>' for k, (h, p) in enumerate(PRINCIPLES[lang]))
    steps = T(lang, [('Introduction', 'A short conversation about your question and context.'), ('Scope', 'Agree the question, the information needed, timing and output.'), ('Analysis', 'Structure the data, examine drivers and test assumptions.'), ('Discussion', 'Walk through the findings and possible next steps.')],
              [('Kennismaking', 'Een kort gesprek over uw vraag en de context.'), ('Afbakening', 'Afspraken over vraag, benodigde informatie, planning en resultaat.'), ('Analyse', 'Gegevens structureren, drijfveren onderzoeken en aannames toetsen.'), ('Bespreking', 'De bevindingen doorlopen en mogelijke vervolgstappen bespreken.')])
    st = ''.join(f'<article><span class="n">0{k+1}</span><h3>{h}</h3><p>{p}</p></article>' for k, (h, p) in enumerate(steps))
    body = f'''<section class="hero theme-dark" aria-labelledby="hero-title">
<div class="hero-media"><img src="{a}assets/hero-1600.webp" srcset="{a}assets/hero-1100.webp 1100w, {a}assets/hero-1600.webp 1600w" sizes="(max-width:960px) 100vw, 62vw" width="1600" height="1200" alt="" fetchpriority="high" decoding="async"></div>
<div class="wrap hero-inner">
<p class="label rise">{T(lang, 'Independent finance &amp; control · Eindhoven', 'Onafhankelijke finance &amp; control · Eindhoven')}</p>
<h1 class="display rise" id="hero-title" style="--d:.08s"><span>Finance.</span><span>Control.</span><span><em>{T(lang, 'Clarity.', 'Helderheid.')}</em></span></h1>
<p class="lead rise" style="--d:.18s">{T(lang, 'Mdihni Advisory supports entrepreneurs and SMEs with financial analysis, management reporting, budgeting and cash flow. Practical, independent and based on your own figures.', 'Mdihni Advisory ondersteunt ondernemers en mkb-bedrijven bij financiële analyse, managementrapportage, begroting en cashflow. Praktisch, onafhankelijk en op basis van uw eigen cijfers.')}</p>
<div class="actions rise" style="--d:.26s"><a class="btn btn-solid" href="contact.html">{T(lang, 'Plan a first conversation', 'Plan een kennismaking')}{ARROW}</a><a class="btn btn-line" href="services.html">{T(lang, 'View services', 'Bekijk de diensten')}</a></div>
<div class="hero-meta rise" style="--d:.34s"><div><strong>{T(lang, 'Analysis &amp; reporting', 'Analyse &amp; rapportage')}</strong>{T(lang, 'Monthly figures and KPIs', 'Maandcijfers en KPI’s')}</div><div><strong>{T(lang, 'Budgets, forecasts &amp; cash', 'Begroting, prognose &amp; cash')}</strong>{T(lang, 'Plans with clear assumptions', 'Plannen met heldere aannames')}</div><div><strong>Eindhoven</strong>{T(lang, 'Meetings by appointment', 'Gesprekken op afspraak')}</div></div>
</div>
<p class="hero-credit" aria-hidden="true">{T(lang, 'Fontys Eindhoven entrepreneurial environment', 'Ondernemersomgeving Fontys Eindhoven')}</p>
</section>

<section class="section theme-navy" aria-labelledby="intro-title"><div class="wrap">
<p class="label" data-reveal>{T(lang, "About the practice", "Over de praktijk")}</p>
<h2 class="statement" id="intro-title" data-reveal>{T(lang, 'Many businesses have plenty of figures but little overview. Mdihni Advisory brings structure to that information, so you know where you stand and can decide with confidence.', 'Veel bedrijven hebben genoeg cijfers, maar weinig overzicht. Mdihni Advisory brengt structuur in die informatie, zodat u weet waar u staat en met vertrouwen kunt beslissen.')}</h2>
<div class="section-gap" aria-hidden="true"></div>
<div class="head" data-reveal><div><p class="label">{T(lang, 'Services', 'Diensten')}</p><h2 class="title" id="services-title">{T(lang, 'What Mdihni can help with', 'Waarmee Mdihni u kan helpen')}</h2></div><a class="link" href="services.html">{T(lang, 'All services', 'Alle diensten')}{ARROW}</a></div>
<div class="rows" data-reveal data-stagger>{rows}</div>
</div></section>

<section class="section theme-ink" aria-labelledby="output-title"><div class="wrap two mid">
<div data-reveal><p class="label">{T(lang, 'Example', 'Voorbeeld')}</p><h2 class="title" id="output-title">{T(lang, 'What a monthly report can look like', 'Zo kan een maandrapportage eruitzien')}</h2>
<p class="lead">{T(lang, 'A useful report shows where the business stands, explains the main differences from budget and makes clear what needs attention.', 'Een bruikbare rapportage laat zien waar het bedrijf staat, licht de belangrijkste verschillen met de begroting toe en maakt duidelijk wat aandacht vraagt.')}</p>
<ul class="list compact" style="margin-top:32px"><li>{T(lang, 'A few KPIs that fit your business', 'Een beperkt aantal KPI’s dat past bij uw bedrijf')}</li><li>{T(lang, 'Actuals against budget or forecast', 'Realisatie tegenover begroting of prognose')}</li><li>{T(lang, 'Short, specific explanations of variances', 'Korte, concrete toelichting op afwijkingen')}</li></ul>
<p style="margin-top:32px"><a class="link" href="services.html#reporting">{T(lang, 'About management reporting', 'Over managementrapportage')}{ARROW}</a></p></div>
{report(lang)}
</div></section>

<section class="section theme-dark" aria-labelledby="principles-title" id="principles"><div class="wrap">
<div class="head" data-reveal><div><p class="label">{T(lang, 'How Mdihni works', 'Hoe Mdihni werkt')}</p><h2 class="title" id="principles-title">{T(lang, 'Principles behind every engagement', 'Uitgangspunten bij elke opdracht')}</h2></div><a class="link" href="about.html">{T(lang, 'About Mdihni', 'Over Mdihni')}{ARROW}</a></div>
<div class="cols cols-4 cards" data-reveal data-stagger>{pr}</div>
</div></section>

<section class="band" aria-label="{T(lang, 'Principle', 'Uitgangspunt')}">
<div class="band-media"><img src="{a}assets/courtyard-1200.webp" srcset="{a}assets/courtyard-720.webp 720w, {a}assets/courtyard-1200.webp 1200w" sizes="100vw" width="1200" height="1200" alt="" loading="lazy" decoding="async"></div>
<div class="wrap" data-reveal><blockquote class="quote">{T(lang, 'Good financial information is up to date, correct and relevant to the decisions you need to make.', 'Goede financiële informatie is actueel, klopt en sluit aan op de beslissingen die u moet nemen.')}</blockquote><p class="quote-by">{T(lang, 'Starting point for every engagement', 'Uitgangspunt bij elke opdracht')}</p></div>
</section>

<section class="section theme-dark" aria-labelledby="process-title"><div class="wrap">
<div class="head" data-reveal><div><p class="label">{T(lang, 'Process', 'Werkwijze')}</p><h2 class="title" id="process-title">{T(lang, 'How an engagement works', 'Zo verloopt een opdracht')}</h2></div><a class="link" href="approach.html">{T(lang, 'The full approach', 'De volledige werkwijze')}{ARROW}</a></div>
<div class="steps-h" data-reveal data-stagger>{st}</div>
</div></section>

<section class="section theme-navy" aria-labelledby="tool-title"><div class="wrap two mid">
<div data-reveal><p class="label">{T(lang, 'Free calculator', 'Gratis rekenhulp')}</p><h2 class="title" id="tool-title">{T(lang, 'How much cash is tied up in working capital?', 'Hoeveel geld zit er vast in uw werkkapitaal?')}</h2>
<p class="lead">{T(lang, 'Calculate receivable, inventory and payable days and the cash conversion cycle. The calculation runs in your browser; nothing is stored or sent.', 'Bereken debiteuren-, voorraad- en crediteurendagen en de kasconversiecyclus. De berekening gebeurt in uw browser; er wordt niets opgeslagen of verzonden.')}</p>
<div class="actions"><a class="btn btn-solid" href="working-capital.html">{T(lang, 'Open the calculator', 'Open de rekenhulp')}{ARROW}</a></div></div>
<div class="formula" data-reveal data-stagger aria-label="{T(lang, 'How the cycle is built up', 'Opbouw van de cyclus')}">
<div><span>{T(lang, 'Receivable days', 'Debiteurendagen')}</span><span>DSO</span></div>
<div><span>{T(lang, 'plus inventory days', 'plus voorraaddagen')}</span><span>DIO</span></div>
<div><span>{T(lang, 'minus payable days', 'min crediteurendagen')}</span><span>DPO</span></div>
<div class="total"><span>{T(lang, 'Cash conversion cycle', 'Kasconversiecyclus')}</span><span>{T(lang, 'days', 'dagen')}</span></div>
</div>
</div></section>
{cta(lang, T(lang, 'Have a question about your figures?', 'Een vraag over uw cijfers?'), T(lang, 'Send a short description of your question. You will receive a personal reply on whether and how Mdihni can help.', 'Stuur een korte omschrijving van uw vraag. U ontvangt een persoonlijke reactie over of en hoe Mdihni kan helpen.'), T(lang, 'Plan a conversation', 'Plan een gesprek'))}'''
    pre = f'<link rel="preload" as="image" href="{a}assets/hero-1600.webp" imagesrcset="{a}assets/hero-1100.webp 1100w, {a}assets/hero-1600.webp 1600w" imagesizes="(max-width:960px) 100vw, 62vw" fetchpriority="high">\n'
    site = {"@context": "https://schema.org", "@type": "WebSite", "name": "Mdihni Advisory", "url": SITE, "inLanguage": lang}
    return page('index', lang, 'Finance &amp; Control | Mdihni Advisory, Eindhoven',
                T(lang, 'Mdihni Advisory is an independent finance and control practice in Eindhoven: financial analysis, management reporting, budgeting, forecasting and cash flow insight. Meetings by appointment.',
                  'Mdihni Advisory is een onafhankelijke finance & control-praktijk in Eindhoven: financiële analyse, managementrapportage, begroting, prognose en cashflowinzicht. Gesprekken op afspraak.'), body, ld=[site], preload=pre)

# ------------------------------------------------------------------ SERVICES
SERVICES = {
 'en': [('Financial analysis &amp; performance', 'Understand how results come about: which products, customers or activities drive revenue and margin, and how performance develops over time.',
         ['Why is profit falling while revenue grows?', 'Which products or customers really contribute to margin?', 'How do our results compare with last year?'],
         ['An analysis of results and margins with clear charts', 'An overview of key ratios and trends', 'A short memo with findings and points of attention'], 'Margin analysis, ratio analysis, trend analysis, cost structure'),
        ('Management reporting', 'Turn financial and operational data into a consistent monthly or periodic report that shows where you stand and what needs attention.',
         ['Which KPIs actually matter for our business?', 'How do we compare actuals with budget every month?', 'How can the report be produced faster and more consistently?'],
         ['A KPI set that fits your business', 'A monthly report with variance analysis', 'Agreements on data sources, definitions and timing'], 'KPIs, variance analysis, monthly reporting, dashboard structure'),
        ('Budgeting &amp; forecasting', 'Make plans and assumptions explicit and testable, with budgets and forecasts you can update when circumstances change.',
         ['Is our budget for next year realistic?', 'What happens if revenue drops 10% or costs rise?', 'How do we turn the annual budget into a rolling forecast?'],
         ['A budget or forecast model with documented assumptions', 'A comparison of scenarios (base, upside, downside)', 'A summary of the main sensitivities'], 'Budget, rolling forecast, scenarios, sensitivity analysis'),
        ('Cash flow &amp; working capital', 'Get a clear view of cash movements, liquidity and the working capital tied up in receivables, inventory and payables.',
         ['Why is there less cash than profit suggests?', 'Will we have enough liquidity in the coming months?', 'How much cash is tied up in receivables and inventory?'],
         ['A cash flow overview or liquidity forecast', 'A working capital analysis (DSO, DIO, DPO)', 'Concrete points of attention to release cash'], 'Cash flow forecast, liquidity, DSO / DIO / DPO, working capital'),
        ('Finance &amp; control', 'Bring structure to financial processes and routines, so information is reliable, timely and easier to manage.',
         ['How can the month-end close become faster and more reliable?', 'Where are the risks in our financial processes?', 'Who is responsible for which financial information?'],
         ['A description of key financial routines', 'An overview of control points and responsibilities', 'Practical suggestions for improvement'], 'Month-end close, process mapping, internal control, reporting discipline'),
        ('Decision support &amp; business insight', 'Use structured models and analysis to explore a concrete business question and compare options on the same basis.',
         ['Is this investment financially sensible?', 'What are the effects of a price change or a new product?', 'Which option fits our cash position best?'],
         ['A financial model or business case', 'A comparison of options with the main assumptions', 'A clear summary for decision-makers'], 'Business case, investment analysis, pricing, financial model')],
 'nl': [('Financiële analyse &amp; prestaties', 'Begrijp hoe resultaten tot stand komen: welke producten, klanten of activiteiten de omzet en marge bepalen, en hoe de prestaties zich ontwikkelen.',
         ['Waarom daalt de winst terwijl de omzet groeit?', 'Welke producten of klanten dragen echt bij aan de marge?', 'Hoe verhouden onze resultaten zich tot vorig jaar?'],
         ['Een analyse van resultaten en marges met heldere grafieken', 'Een overzicht van kerncijfers en trends', 'Een korte notitie met bevindingen en aandachtspunten'], 'Margeanalyse, ratioanalyse, trendanalyse, kostenstructuur'),
        ('Managementrapportage', 'Zet financiële en operationele gegevens om in een consistent maand- of periodeoverzicht dat laat zien waar u staat en wat aandacht vraagt.',
         ['Welke KPI’s zijn echt belangrijk voor ons bedrijf?', 'Hoe vergelijken we elke maand realisatie met begroting?', 'Hoe maken we de rapportage sneller en consistenter?'],
         ['Een KPI-set die past bij uw bedrijf', 'Een maandrapportage met afwijkingsanalyse', 'Afspraken over bronnen, definities en planning'], 'KPI’s, afwijkingsanalyse, maandrapportage, dashboardstructuur'),
        ('Begroting &amp; prognose', 'Maak plannen en aannames expliciet en toetsbaar, met begrotingen en prognoses die u kunt bijwerken als de omstandigheden veranderen.',
         ['Is onze begroting voor volgend jaar realistisch?', 'Wat gebeurt er als de omzet 10% daalt of de kosten stijgen?', 'Hoe maken we van de jaarbegroting een rollende prognose?'],
         ['Een begrotings- of prognosemodel met vastgelegde aannames', 'Een vergelijking van scenario’s (basis, positief, negatief)', 'Een samenvatting van de belangrijkste gevoeligheden'], 'Begroting, rollende prognose, scenario’s, gevoeligheidsanalyse'),
        ('Cashflow &amp; werkkapitaal', 'Krijg helder zicht op geldstromen, liquiditeit en het werkkapitaal dat vastzit in debiteuren, voorraad en crediteuren.',
         ['Waarom is er minder geld dan de winst doet vermoeden?', 'Hebben we de komende maanden voldoende liquiditeit?', 'Hoeveel geld zit er vast in debiteuren en voorraad?'],
         ['Een cashflowoverzicht of liquiditeitsprognose', 'Een werkkapitaalanalyse (DSO, DIO, DPO)', 'Concrete aandachtspunten om geld vrij te maken'], 'Liquiditeitsprognose, liquiditeit, DSO / DIO / DPO, werkkapitaal'),
        ('Finance &amp; control', 'Breng structuur in financiële processen en routines, zodat informatie betrouwbaar, tijdig en beter beheersbaar is.',
         ['Hoe wordt de maandafsluiting sneller en betrouwbaarder?', 'Waar zitten de risico’s in onze financiële processen?', 'Wie is verantwoordelijk voor welke financiële informatie?'],
         ['Een beschrijving van belangrijke financiële routines', 'Een overzicht van controlepunten en verantwoordelijkheden', 'Praktische verbetervoorstellen'], 'Maandafsluiting, procesanalyse, interne beheersing, rapportagediscipline'),
        ('Beslisondersteuning &amp; bedrijfsinzicht', 'Gebruik gestructureerde modellen en analyses om een concrete zakelijke vraag te onderzoeken en opties op dezelfde basis te vergelijken.',
         ['Is deze investering financieel verstandig?', 'Wat zijn de gevolgen van een prijswijziging of nieuw product?', 'Welke optie past het best bij onze kaspositie?'],
         ['Een financieel model of businesscase', 'Een vergelijking van opties met de belangrijkste aannames', 'Een heldere samenvatting voor de beslissers'], 'Businesscase, investeringsanalyse, prijsstelling, financieel model')]}

FAQ = {'en': [('Who is Mdihni Advisory for?', 'Entrepreneurs, smaller organisations and project teams that want clearer financial information, structured analysis and stronger management insight.'),
              ('What does a first conversation involve?', 'A short, no-obligation conversation about your question, the information available and the outcome you want. Afterwards you know whether and how Mdihni can help.'),
              ('Which information do I need to provide?', 'That depends on the question. An export from the accounting system, recent reports or a budget is usually enough to start. Agree a secure way to share information before sending anything confidential.'),
              ('How are scope and costs agreed?', 'Before any work begins, the question, scope, timing and any fees are agreed in writing. There are no standard packages or hidden commitments.'),
              ('Does Mdihni provide statutory audits or regulated advice?', 'No. Statutory audits, licensed financial or investment advice and specialist tax or legal advice are not offered. For those, consult an appropriately qualified provider.')],
       'nl': [('Voor wie is Mdihni Advisory bedoeld?', 'Voor ondernemers, kleinere organisaties en projectteams die duidelijkere financiële informatie, gestructureerde analyse en beter stuurinzicht willen.'),
              ('Wat houdt een eerste gesprek in?', 'Een kort, vrijblijvend gesprek over uw vraag, de beschikbare informatie en het gewenste resultaat. Daarna weet u of en hoe Mdihni kan helpen.'),
              ('Welke informatie moet ik aanleveren?', 'Dat hangt af van de vraag. Meestal is een export uit het boekhoudpakket, recente rapportages of een begroting genoeg om te beginnen. Spreek een veilige manier van delen af voordat u iets vertrouwelijks verstuurt.'),
              ('Hoe worden scope en kosten afgesproken?', 'Voordat er gewerkt wordt, worden vraag, scope, planning en eventuele kosten schriftelijk afgestemd. Er zijn geen standaardpakketten of verborgen verplichtingen.'),
              ('Verzorgt Mdihni wettelijke controles of vergunningplichtig advies?', 'Nee. Wettelijke accountantscontrole, vergunningplichtig financieel of beleggingsadvies en specialistisch fiscaal of juridisch advies worden niet aangeboden. Raadpleeg daarvoor een daartoe bevoegde partij.')]}

def services(lang):
    blocks = ''
    for k, ((i, _), (h, p, qs, outs, topics)) in enumerate(zip(SVC[lang], SERVICES[lang])):
        blocks += f'''<article class="service" id="{i}" aria-labelledby="{i}-title">
<div class="service-intro" data-reveal><span class="n">0{k+1}</span><h2 id="{i}-title">{h}</h2><p>{p}</p></div>
<div class="service-body" data-reveal>
<div><h3>{T(lang, 'Typical questions', 'Typische vragen')}</h3><ul class="list compact">{''.join(f'<li>{q}</li>' for q in qs)}</ul></div>
<div><h3>{T(lang, 'Possible output', 'Mogelijk resultaat')}</h3><ul class="list compact">{''.join(f'<li>{o}</li>' for o in outs)}</ul></div>
<p class="topics"><strong>{T(lang, 'Topics', 'Onderwerpen')}</strong>{topics}</p>
</div></article>'''
    side = aside_list(T(lang, 'Six areas', 'Zes gebieden'), T(lang, 'Jump to', 'Ga naar'), [(f'#{i}', f'0{k+1}', t, ROWS[lang][k]) for k, (i, t) in enumerate(SVC[lang])])
    ways = T(lang, [('One-off analysis', 'A defined question with a clear end result, such as a margin analysis or a business case.'), ('Periodic support', 'Recurring help with management reporting or forecasting, at an agreed rhythm.'), ('Project support', 'Financial input for a specific project, plan or change in your organisation.')],
             [('Eenmalige analyse', 'Een afgebakende vraag met een duidelijk eindresultaat, zoals een margeanalyse of businesscase.'), ('Periodieke ondersteuning', 'Terugkerende hulp bij managementrapportage of prognoses, in een afgesproken ritme.'), ('Projectondersteuning', 'Financiële inbreng voor een specifiek project, plan of verandering in uw organisatie.')])
    w = ''.join(f'<article class="col"><span class="n">0{k+1}</span><h3>{h}</h3><p>{p}</p></article>' for k, (h, p) in enumerate(ways))
    faq = ''.join(f'<details><summary>{q}<span class="pm" aria-hidden="true"></span></summary><p>{ans}</p></details>' for q, ans in FAQ[lang])
    faqld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in FAQ[lang]]}
    body = page_hero(lang, 'Finance &amp; control', T(lang, 'Services', 'Diensten'),
                     T(lang, 'Six areas of finance and control, each with concrete questions and tangible output. Every engagement starts with a clear, agreed scope.', 'Zes gebieden binnen finance en control, elk met concrete vragen en tastbaar resultaat. Elk traject begint met een heldere, afgesproken scope.'), aside=side) + f'''
<section class="section theme-navy"><div class="wrap">{blocks}</div></section>
<section class="section theme-ink" aria-labelledby="ways-title"><div class="wrap">
<div class="head" data-reveal><div><p class="label">{T(lang, 'Working together', 'Samenwerken')}</p><h2 class="title" id="ways-title">{T(lang, 'Forms of collaboration', 'Vormen van samenwerking')}</h2><p class="lead">{T(lang, 'Scope, timing and any fees are always agreed before work begins.', 'Scope, planning en eventuele kosten worden altijd vooraf afgestemd.')}</p></div></div>
<div class="cols cols-3" data-reveal data-stagger>{w}</div>
<div class="notice" style="margin-top:64px" data-reveal><h3>{T(lang, 'Outside the scope', 'Buiten de scope')}</h3><p>{T(lang, 'Mdihni Advisory does not provide statutory audits, assurance engagements, licensed financial or investment advice, or specialist tax and legal advice.', 'Mdihni Advisory verzorgt geen wettelijke accountantscontrole, assurance-opdrachten, vergunningplichtig financieel of beleggingsadvies, of specialistisch fiscaal en juridisch advies.')}</p></div>
</div></section>
<section class="section theme-navy" aria-labelledby="faq-title" id="faq"><div class="wrap two">
<div class="sticky" data-reveal><p class="label">{T(lang, 'Questions', 'Vragen')}</p><h2 class="title" id="faq-title">{T(lang, 'Frequently asked questions', 'Veelgestelde vragen')}</h2></div>
<div class="faq" data-reveal>{faq}</div>
</div></section>
{cta(lang, T(lang, 'Would you like to discuss a question?', 'Wilt u een vraag voorleggen?'), T(lang, 'Tell Mdihni which area your question concerns. A short description is enough to start.', 'Laat Mdihni weten over welk gebied uw vraag gaat. Een korte omschrijving is genoeg om te beginnen.'), T(lang, 'Discuss your question', 'Bespreek uw vraag'))}'''
    return page('services', lang, T(lang, 'Services: analysis, reporting, forecasting &amp; cash | Mdihni Advisory', 'Diensten: analyse, rapportage, prognose &amp; cashflow | Mdihni Advisory'),
                T(lang, 'Financial analysis, management reporting, budgeting and forecasting, cash flow and working capital, finance & control and decision support , with concrete questions and output.', 'Financiële analyse, managementrapportage, begroting en prognose, cashflow en werkkapitaal, finance & control en beslisondersteuning , met concrete vragen en resultaten.'), body, ld=[faqld])

# ------------------------------------------------------------------ APPROACH
def approach(lang):
    tl = T(lang, [('Introduction', 'A short, no-obligation conversation about your question, your organisation and what a useful result would look like.', 'Clarity on whether and how Mdihni can help.'),
                  ('Scope &amp; information', 'Together the question is defined, along with the information needed, timing, output and any fees.', 'A written agreement on scope and a short list of the information needed.'),
                  ('Analysis', 'The data is structured and checked, drivers and variances are examined, and assumptions are tested and documented.', 'Interim questions where something is unclear, so the analysis stays traceable.'),
                  ('Discussion', 'The findings are explained in plain language, with uncertainties and possible next steps clearly separated.', 'A report, model or memo, and a walkthrough of the results.'),
                  ('Follow-up', 'Where useful, the analysis is updated or turned into a recurring routine, such as a monthly report.', 'Only when agreed: an update or periodic support.')],
             [('Kennismaking', 'Een kort, vrijblijvend gesprek over uw vraag, uw organisatie en hoe een bruikbaar resultaat eruitziet.', 'Duidelijkheid over of en hoe Mdihni kan helpen.'),
              ('Afbakening &amp; informatie', 'Samen wordt de vraag scherp gemaakt, met de benodigde informatie, planning, het resultaat en eventuele kosten.', 'Een schriftelijke afspraak over de scope en een korte lijst met benodigde informatie.'),
              ('Analyse', 'De gegevens worden gestructureerd en gecontroleerd, drijfveren en afwijkingen onderzocht, en aannames getoetst en vastgelegd.', 'Tussentijdse vragen waar iets onduidelijk is, zodat de analyse herleidbaar blijft.'),
              ('Bespreking', 'De bevindingen worden in heldere taal toegelicht, met onzekerheden en mogelijke vervolgstappen duidelijk gescheiden.', 'Een rapport, model of notitie, en een toelichting op de uitkomsten.'),
              ('Vervolg', 'Waar zinvol wordt de analyse bijgewerkt of omgezet in een vaste routine, zoals een maandrapportage.', 'Alleen als dat is afgesproken: een update of periodieke ondersteuning.')])
    rows = ''.join(f'<article class="step-v" id="step-{k+1}" data-reveal><span class="n">0{k+1}</span><div><h3>{h}</h3><p>{p}</p></div><div class="out"><strong>{T(lang, "What you receive", "Wat u ontvangt")}</strong><p>{o}</p></div></article>' for k, (h, p, o) in enumerate(tl))
    prep = T(lang, ['The question or decision you are facing', 'Recent figures: an export, annual accounts or reports', 'Any budget, forecast or plan that already exists', 'Who will use the result, and by when'],
             ['De vraag of beslissing waar u voor staat', 'Recente cijfers: een export, jaarrekening of rapportages', 'Een eventuele bestaande begroting, prognose of planning', 'Wie het resultaat gebruikt, en wanneer'])
    side = aside_list(T(lang, 'Five steps', 'Vijf stappen'), T(lang, 'Overview', 'Overzicht'), [(f'#step-{k+1}', f'0{k+1}', h, o) for k, (h, p, o) in enumerate(tl)])
    body = page_hero(lang, T(lang, 'How Mdihni works', 'Hoe Mdihni werkt'), T(lang, 'Approach', 'Werkwijze'),
                     T(lang, 'Every engagement follows the same steps, from a no-obligation introduction to the discussion of the results. Scope, timing and any fees are agreed in advance.', 'Elke opdracht verloopt in vaste stappen, van een vrijblijvende kennismaking tot de bespreking van de uitkomsten. Scope, planning en eventuele kosten worden vooraf afgestemd.'), aside=side) + f'''
<section class="section theme-navy" aria-labelledby="steps-title"><div class="wrap">
<div class="head" data-reveal><div><p class="label">{T(lang, 'Five steps', 'Vijf stappen')}</p><h2 class="title" id="steps-title">{T(lang, 'From introduction to result in five steps', 'In vijf stappen van kennismaking tot resultaat')}</h2></div></div>
<div class="steps-v">{rows}</div>
</div></section>
<section class="section theme-ink" aria-labelledby="prep-title"><div class="wrap two">
<div data-reveal><p class="label">{T(lang, 'Preparation', 'Voorbereiding')}</p><h2 class="title" id="prep-title">{T(lang, 'Preparing for the first conversation', 'Voorbereiding op het eerste gesprek')}</h2><p class="lead">{T(lang, 'You do not need a perfect file. A rough picture is enough for the first conversation; the rest is agreed together.', 'U hoeft geen perfect dossier te hebben. Een globaal beeld is genoeg voor het eerste gesprek; de rest wordt samen afgestemd.')}</p></div>
<div data-reveal><ul class="list">{''.join(f'<li>{x}</li>' for x in prep)}</ul>
<div class="notice" style="margin-top:36px"><h3>{T(lang, 'Handling your information', 'Omgaan met uw informatie')}</h3><p>{T(lang, 'Only the information needed for the question is requested. Agree a secure way of sharing before sending confidential documents.', 'Alleen de informatie die nodig is voor de vraag wordt opgevraagd. Spreek een veilige manier van delen af voordat u vertrouwelijke stukken stuurt.')}</p></div></div>
</div></section>
<section class="section theme-dark" aria-label="{T(lang, 'Principle', 'Uitgangspunt')}"><div class="wrap" data-reveal>
<blockquote class="quote">{T(lang, 'Good financial information is up to date, correct and relevant to the decisions you need to make.', 'Goede financiële informatie is actueel, klopt en sluit aan op de beslissingen die u moet nemen.')}</blockquote>
<p class="quote-by">{T(lang, 'Starting point for every engagement', 'Uitgangspunt bij elke opdracht')}</p>
</div></section>
{cta(lang, T(lang, 'Start with an introduction', 'Begin met een kennismaking'), T(lang, 'The first step is a short, no-obligation introduction to discuss your question.', 'De eerste stap is een korte, vrijblijvende kennismaking om uw vraag te bespreken.'), T(lang, 'Plan an introduction', 'Plan een kennismaking'))}'''
    return page('approach', lang, T(lang, 'Approach: from first conversation to clear insight | Mdihni Advisory', 'Werkwijze: van kennismaking naar helder inzicht | Mdihni Advisory'),
                T(lang, 'How Mdihni Advisory works: introduction, scope, analysis, discussion and follow-up. Transparent steps, agreed in advance.', 'Zo werkt Mdihni Advisory: kennismaking, afbakening, analyse, bespreking en vervolg. Transparante stappen, vooraf afgestemd.'), body)

# ------------------------------------------------------------------ ABOUT
def about(lang):
    a = '../' if lang == 'nl' else ''
    vals = T(lang, [('Independent', 'No products to sell and no stake in a particular outcome. The analysis follows the numbers.'), ('Careful', 'Data is checked, sources are named and uncertainty is not hidden.'), ('Clear', 'Findings in plain language, with charts where they help.'), ('Practical', 'Insight that connects to the decisions you actually need to make.')],
             [('Onafhankelijk', 'Geen producten om te verkopen en geen belang bij een bepaalde uitkomst. De analyse volgt de cijfers.'), ('Zorgvuldig', 'Gegevens worden gecontroleerd, bronnen benoemd en onzekerheid niet verstopt.'), ('Helder', 'Bevindingen in begrijpelijke taal, met grafieken waar die helpen.'), ('Praktisch', 'Inzicht dat aansluit op de beslissingen die u werkelijk moet nemen.')])
    v = ''.join(f'<article class="col"><span class="n">0{k+1}</span><h3>{h}</h3><p>{p}</p></article>' for k, (h, p) in enumerate(vals))
    is_ = T(lang, ['Financial analysis and performance insight', 'Management reporting and KPIs', 'Budgets, forecasts and scenarios', 'Cash flow and working capital', 'Financial processes and decision support'],
            ['Financiële analyse en prestatie-inzicht', 'Managementrapportage en KPI’s', 'Begrotingen, prognoses en scenario’s', 'Cashflow en werkkapitaal', 'Financiële processen en beslisondersteuning'])
    not_ = T(lang, ['Statutory audits or assurance', 'Licensed financial or investment advice', 'Specialist tax or legal advice', 'Bookkeeping or payroll administration'],
             ['Wettelijke accountantscontrole of assurance', 'Vergunningplichtig financieel of beleggingsadvies', 'Specialistisch fiscaal of juridisch advies', 'Boekhouding of salarisadministratie'])
    alt = T(lang, 'Courtyard and building in the Fontys Eindhoven entrepreneurial environment', 'Binnenplaats en gebouw in de ondernemersomgeving van Fontys Eindhoven')
    side = f'<figure class="aside-figure"><img src="{a}assets/courtyard-1200.webp" srcset="{a}assets/courtyard-720.webp 720w, {a}assets/courtyard-1200.webp 1200w" sizes="(max-width:960px) 100vw, 44vw" width="1200" height="1200" alt="{alt}" decoding="async"></figure>'
    body = page_hero(lang, T(lang, 'Independent finance &amp; control', 'Onafhankelijke finance &amp; control'), T(lang, 'About Mdihni Advisory', 'Over Mdihni Advisory'),
                     T(lang, 'Mdihni Advisory is a young, independent finance and control practice in Eindhoven that supports entrepreneurs with financial analysis, reporting and planning.', 'Mdihni Advisory is een jonge, onafhankelijke finance &amp; control-praktijk in Eindhoven die ondernemers ondersteunt bij financiële analyse, rapportage en planning.'), aside=side) + f'''
<section class="section theme-navy" aria-labelledby="story-title"><div class="wrap two">
<div data-reveal><p class="label">{T(lang, 'The story', 'Het verhaal')}</p><h2 class="title" id="story-title">{T(lang, 'Why Mdihni Advisory', 'Waarom Mdihni Advisory')}</h2></div>
<div class="lead" data-reveal style="max-width:60ch">
<p>{T(lang, 'Many organisations have more financial data than ever: accounting software, spreadsheets, bank portals. Yet the questions that matter often remain hard to answer. Where is the margin going? Is the plan realistic? How much room is there in the coming months?', 'Veel organisaties hebben meer financiële gegevens dan ooit: boekhoudsoftware, spreadsheets, bankportalen. Toch blijven de vragen die ertoe doen vaak lastig te beantwoorden. Waar blijft de marge? Is het plan realistisch? Hoeveel ruimte is er de komende maanden?')}</p>
<p>{T(lang, 'Mdihni Advisory was set up to close that gap: to bring structure to financial information and translate it into insight that is clear, traceable and usable.', 'Mdihni Advisory is opgezet om die kloof te dichten: structuur brengen in financiële informatie en die vertalen naar inzicht dat helder, herleidbaar en bruikbaar is.')}</p>
<p style="margin:0">{T(lang, 'The practice is young and is being built step by step. Every engagement gets direct attention, and every conversation starts with your question, the information available and a clear agreement on scope.', 'De praktijk is jong en wordt stap voor stap opgebouwd. Elk traject krijgt directe aandacht, en elk gesprek begint met uw vraag, de beschikbare informatie en een heldere afspraak over de scope.')}</p>
</div>
</div></section>
<section class="section theme-dark" aria-labelledby="values-title"><div class="wrap" data-reveal>
<p class="label">{T(lang, 'Mission', 'Missie')}</p>
<p class="quote" id="mission-title">{T(lang, 'To make financial information understandable and useful, so entrepreneurs can decide with confidence.', 'Financiële informatie begrijpelijk en bruikbaar maken, zodat ondernemers met vertrouwen kunnen beslissen.')}</p>
</div>
<div class="wrap section-continue" id="principles">
<span id="team"></span>
<div class="head" data-reveal><div><p class="label">{T(lang, 'Principles', 'Uitgangspunten')}</p><h2 class="title" id="values-title">{T(lang, 'What you can expect', 'Wat u kunt verwachten')}</h2></div><a class="link" href="approach.html">{T(lang, 'How Mdihni works', 'Hoe Mdihni werkt')}{ARROW}</a></div>
<div class="cols cols-4 cards" data-reveal data-stagger>{v}</div>
</div></section>
<section class="section theme-navy" aria-labelledby="scope-title"><div class="wrap two">
<div data-reveal><p class="label">Focus</p><h2 class="title" id="scope-title">{T(lang, 'Focus and boundaries', 'Focus en afbakening')}</h2><p class="lead">{T(lang, 'Mdihni focuses on finance and control. Where a question requires a licensed or specialist professional, Mdihni will say so.', 'Mdihni richt zich op finance en control. Vraagt uw vraag om een bevoegde of gespecialiseerde professional, dan geeft Mdihni dat aan.')}</p></div>
<div class="cols cols-2" data-reveal data-stagger>
<div><h3 class="label" style="color:var(--fg)">{T(lang, 'Focus areas', 'Focusgebieden')}</h3><ul class="list compact">{''.join(f'<li>{x}</li>' for x in is_)}</ul></div>
<div><h3 class="label" style="color:var(--fg)">{T(lang, 'Not offered', 'Niet aangeboden')}</h3><ul class="list compact">{''.join(f'<li>{x}</li>' for x in not_)}</ul></div>
</div>
</div></section>
<section class="section theme-ink" aria-labelledby="place-title"><div class="wrap two mid">
<figure class="figure ratio-3x2" data-reveal><img src="{a}assets/facade-1000.webp" width="1000" height="550" loading="lazy" decoding="async" alt="{T(lang, 'Facade of a building in the Fontys Eindhoven entrepreneurial environment', 'Gevel van een gebouw in de ondernemersomgeving van Fontys Eindhoven')}"><figcaption>{T(lang, 'Fontys Eindhoven, working environment', 'Fontys Eindhoven, werkomgeving')}</figcaption></figure>
<div data-reveal><p class="label">{T(lang, 'Working environment', 'Werkomgeving')}</p><h2 class="title" id="place-title">{T(lang, 'Working from Eindhoven', 'Werkplek in Eindhoven')}</h2>
<p class="lead">{T(lang, 'Mdihni currently works from a workspace within the Fontys Eindhoven entrepreneurial environment.', 'Mdihni werkt momenteel vanuit een werkruimte binnen de ondernemersomgeving van Fontys Eindhoven.')}</p>
<p class="muted">{T(lang, 'Meetings are by appointment only. The meeting location is agreed when you plan a conversation.', 'Gesprekken zijn uitsluitend op afspraak. De locatie wordt afgestemd wanneer u een gesprek plant.')}</p>
<p style="margin-top:28px"><a class="link" href="contact.html">{T(lang, 'Arrange a meeting', 'Maak een afspraak')}{ARROW}</a></p></div>
</div></section>
{cta(lang, T(lang, 'Want to get acquainted?', 'Kennismaken?'), T(lang, 'A short introduction is the easiest way to find out whether Mdihni suits your question.', 'Een korte kennismaking is de eenvoudigste manier om te ontdekken of Mdihni bij uw vraag past.'), T(lang, 'Get in touch', 'Neem contact op'))}'''
    return page('about', lang, T(lang, 'About: an independent finance &amp; control practice | Mdihni Advisory', 'Over Mdihni: een onafhankelijke finance &amp; control-praktijk | Mdihni Advisory'),
                T(lang, 'Mdihni Advisory is a young, independent finance and control practice in Eindhoven. Mission, principles, focus and working environment.', 'Mdihni Advisory is een jonge, onafhankelijke finance & control-praktijk in Eindhoven. Missie, uitgangspunten, focus en werkomgeving.'), body)

# ------------------------------------------------------------------ CONTACT
def contact(lang):
    a = '../' if lang == 'nl' else ''
    subj = T(lang, 'Introduction%20-%20Mdihni%20Advisory', 'Kennismaking%20-%20Mdihni%20Advisory')
    def method(key, value, desc, href, act, copy=None, cid=''):
        cp = f'<button class="btn btn-line" type="button" data-copy="{copy}" aria-describedby="{cid}">{T(lang, "Copy", "Kopiëren")}</button>' if copy else ''
        st = f'<p class="copy-state" id="{cid}" aria-live="polite"></p>' if copy else ''
        return f'<div class="method"><div><span class="k">{key}</span><a class="v" href="{href}">{value}</a><span class="d">{desc}</span>{st}</div><div class="method-actions"><a class="btn btn-solid" href="{href}">{act}{ARROW}</a>{cp}</div></div>'
    methods = (method(T(lang, 'Email', 'E-mail'), 'contact@mdihni.com', T(lang, 'For a new question or a first introduction.', 'Voor een nieuwe vraag of een eerste kennismaking.'), f'mailto:contact@mdihni.com?subject={subj}', T(lang, 'Send email', 'Stuur e-mail'), 'contact@mdihni.com', 'copy-1') +
               method(T(lang, 'Telephone', 'Telefoon'), '+31 6 83515003', T(lang, 'For a short call to see whether your question fits.', 'Voor een kort gesprek om te kijken of uw vraag past.'), 'tel:+31683515003', T(lang, 'Call', 'Bellen')) +
               method(T(lang, 'Founder', 'Oprichter'), 'ihab@mdihni.com', T(lang, 'Direct contact with the founder of Mdihni Advisory.', 'Direct contact met de oprichter van Mdihni Advisory.'), 'mailto:ihab@mdihni.com', T(lang, 'Send email', 'Stuur e-mail'), 'ihab@mdihni.com', 'copy-2'))
    expect = T(lang, [('Send a short description', 'What you want to understand or decide, and which figures are available. A few sentences are enough.'), ('Personal reply', 'Mdihni responds personally and indicates whether the question fits the current focus and availability.'), ('Introduction by appointment', 'A conversation in Eindhoven or by video call, at a time agreed together.')],
                     [('Stuur een korte omschrijving', 'Wat u wilt begrijpen of beslissen, en welke cijfers beschikbaar zijn. Een paar zinnen zijn genoeg.'), ('Persoonlijke reactie', 'Mdihni reageert persoonlijk en geeft aan of de vraag past bij de huidige focus en beschikbaarheid.'), ('Kennismaking op afspraak', 'Een gesprek in Eindhoven of via een videogesprek, op een samen afgesproken moment.')])
    ex = ''.join(f'<li><div><strong>{h}</strong><span>{p}</span></div></li>' for h, p in expect)
    body = page_hero(lang, 'Contact', T(lang, 'Get in touch', 'Neem contact op'),
                     T(lang, 'Do you have a question about your figures, a decision to prepare or a report that should be clearer? Get in touch by email or phone.', 'Heeft u een vraag over uw cijfers, een beslissing die u wilt voorbereiden of een rapportage die duidelijker moet? Neem contact op per e-mail of telefoon.'), f'<p class="muted rise" style="--d:.2s;margin-top:18px">{T(lang, "Meetings by appointment only, in Eindhoven or by video call.", "Gesprekken uitsluitend op afspraak, in Eindhoven of via een videogesprek.")}</p>', aside=f'<div class="contact-methods">{methods}</div>') + f'''
<section class="section theme-ink" aria-labelledby="expect-title"><div class="wrap two">
<div data-reveal><p class="label">{T(lang, 'What to expect', 'Wat u kunt verwachten')}</p><h2 class="title" id="expect-title">{T(lang, 'What happens after your message', 'Wat er gebeurt na uw bericht')}</h2></div>
<div data-reveal><ol class="expect">{ex}</ol>
<div class="notice" style="margin-top:36px"><h3>{T(lang, 'Confidential information', 'Vertrouwelijke informatie')}</h3><p>{T(lang, 'Please do not send confidential figures or documents in your first message. A secure way of sharing is agreed first.', 'Stuur geen vertrouwelijke cijfers of documenten mee in uw eerste bericht. Eerst wordt een veilige manier van delen afgesproken.')}</p></div></div>
</div></section>
<section class="section theme-dark" id="location" aria-labelledby="loc-title"><div class="wrap two mid">
<div data-reveal><p class="label">{T(lang, 'Location', 'Locatie')}</p><h2 class="title" id="loc-title">{T(lang, 'Workspace in Eindhoven', 'Werkplek in Eindhoven')}</h2>
<p class="lead">{T(lang, 'Mdihni currently works from a workspace within the Fontys Eindhoven entrepreneurial environment.', 'Mdihni werkt momenteel vanuit een werkruimte binnen de ondernemersomgeving van Fontys Eindhoven.')}</p>
<p class="muted">{T(lang, 'Meeting details are agreed when you plan a conversation. Please do not visit without an appointment.', 'De details worden afgestemd wanneer u een gesprek plant. Kom niet langs zonder afspraak.')}</p></div>
<figure class="figure ratio-3x2" data-reveal><img src="{a}assets/facade-1000.webp" width="1000" height="550" loading="lazy" decoding="async" alt="{T(lang, 'Facade of a building in the Fontys Eindhoven entrepreneurial environment', 'Gevel van een gebouw in de ondernemersomgeving van Fontys Eindhoven')}"><figcaption>{T(lang, 'Fontys Eindhoven, working environment', 'Fontys Eindhoven, werkomgeving')}</figcaption></figure>
</div></section>'''
    return page('contact', lang, T(lang, 'Contact: plan a conversation | Mdihni Advisory', 'Contact: plan een gesprek | Mdihni Advisory'),
                T(lang, 'Contact Mdihni Advisory: contact@mdihni.com, +31 6 83515003. Meetings by appointment in Eindhoven or by video call.', 'Neem contact op met Mdihni Advisory: contact@mdihni.com, +31 6 83515003. Gesprekken op afspraak in Eindhoven of via video.'), body)

# ------------------------------------------------------------------ CALCULATOR
def calculator(lang):
    def f(n, label, val, hint='', eur=True):
        desc = f'{n}-error' + (f' {n}-hint' if hint else '')
        inp = f'<input id="c-{n}" name="{n}" type="text" inputmode="decimal" autocomplete="off" value="{val}" aria-describedby="{desc}">'
        h = f'<span class="hint" id="{n}-hint">{hint}</span>' if hint else ''
        return f'<div class="field"><label for="c-{n}">{label}</label>{"<div class=\"eur\">" + inp + "</div>" if eur else inp}{h}<span class="err" id="{n}-error" aria-live="polite"></span></div>'
    d = T(lang, 'days', 'dagen')
    form = f'''<form class="panel" id="wc-form" novalidate aria-labelledby="calc-title">
<h2 id="calc-title">{T(lang, 'Your figures', 'Uw cijfers')}</h2>
<p class="muted" style="margin:0">{T(lang, 'Pre-filled with a fictional example of a typical small business. Replace the values with your own figures.', 'Vooraf ingevuld met een fictief voorbeeld van een gemiddeld mkb-bedrijf. Vervang de waarden door uw eigen cijfers.')}</p>
<div class="form">
<div class="pair">{f('revenue', T(lang, 'Annual revenue', 'Jaaromzet'), '850000', T(lang, 'Excluding VAT', 'Exclusief btw'))}{f('cogs', T(lang, 'Annual cost of sales', 'Kostprijs van de omzet'), '520000', T(lang, 'Per year', 'Per jaar'))}</div>
<div class="pair">{f('receivables', T(lang, 'Trade receivables', 'Debiteuren'), '105000', T(lang, 'At period end', 'Op balansdatum'))}{f('inventory', T(lang, 'Inventory', 'Voorraad'), '68000', T(lang, 'At period end', 'Op balansdatum'))}</div>
<div class="pair">{f('payables', T(lang, 'Trade payables', 'Crediteuren'), '52000', T(lang, 'At period end', 'Op balansdatum'))}{f('target', T(lang, 'Collect receivables faster by', 'Debiteuren sneller innen met'), '7', T(lang, 'Days, for the cash effect', 'Dagen, voor het kaseffect'), eur=False)}</div>
<div class="form-foot"><button class="btn btn-line" type="reset">{T(lang, 'Reset example values', 'Voorbeeldwaarden herstellen')}</button><span>{T(lang, 'Results update as you type.', 'De uitkomst wordt direct bijgewerkt.')}</span></div>
</div></form>'''
    results = f'''<div class="results panel" aria-labelledby="res-title">
<h2 id="res-title">{T(lang, 'Result', 'Uitkomst')}</h2>
<p class="sr-only" id="wc-live" aria-live="polite"></p>
<dl class="res-grid">
<div class="res"><dt>{T(lang, 'Receivable days (DSO)', 'Debiteurendagen (DSO)')}</dt><dd><span id="r-dso">–</span><small>{d}</small></dd></div>
<div class="res"><dt>{T(lang, 'Inventory days (DIO)', 'Voorraaddagen (DIO)')}</dt><dd><span id="r-dio">–</span><small>{d}</small></dd></div>
<div class="res"><dt>{T(lang, 'Payable days (DPO)', 'Crediteurendagen (DPO)')}</dt><dd><span id="r-dpo">–</span><small>{d}</small></dd></div>
<div class="res"><dt>{T(lang, 'Net working capital', 'Netto werkkapitaal')}</dt><dd id="r-nwc">–</dd></div>
<div class="res total"><dt>{T(lang, 'Cash conversion cycle', 'Kasconversiecyclus')}</dt><dd><span id="r-ccc">–</span><small>{d}</small></dd></div>
</dl>
<div aria-hidden="true"><div class="cycle-track"><div class="seg inv" id="seg-inv"></div><div class="seg ar" id="seg-ar"></div><div class="seg ap" id="seg-ap"></div></div>
<div class="cycle-key"><span><i style="background:var(--navy-600)"></i>{T(lang, 'Inventory days', 'Voorraaddagen')}</span><span><i style="background:var(--blue)"></i>{T(lang, 'Receivable days', 'Debiteurendagen')}</span><span><i style="background:var(--good)"></i>{T(lang, 'Payable days, financed by suppliers', 'Crediteurendagen, gefinancierd door leveranciers')}</span></div></div>
<p class="sentence">{T(lang, 'Collecting receivables <span id="r-days">–</span> days faster would release roughly <strong id="r-freed">–</strong> in cash, assuming revenue stays the same.', 'Als debiteuren <span id="r-days">–</span> dagen sneller betalen, komt ongeveer <strong id="r-freed">–</strong> aan kas vrij, bij gelijkblijvende omzet.')}</p>
<p class="fineprint" style="color:var(--muted)">{T(lang, 'Indicative calculation, not advice. Uses period-end balances and a 365-day year; seasonality and averages can change the picture.', 'Indicatieve berekening, geen advies. Gebaseerd op eindsaldi en een jaar van 365 dagen; seizoensinvloeden en gemiddelden kunnen het beeld veranderen.')}</p>
</div>'''
    defs = T(lang, [('Receivable days (DSO)', 'Receivables ÷ revenue × 365', 'How many days, on average, customers take to pay.'), ('Inventory days (DIO)', 'Inventory ÷ cost of sales × 365', 'How long stock stays in the business before it is sold.'), ('Payable days (DPO)', 'Payables ÷ cost of sales × 365', 'How many days, on average, you take to pay suppliers.'), ('Cash conversion cycle', 'DSO + DIO − DPO', 'The days your own cash is tied up in operations.')],
             [('Debiteurendagen (DSO)', 'Debiteuren ÷ omzet × 365', 'Hoeveel dagen klanten gemiddeld nodig hebben om te betalen.'), ('Voorraaddagen (DIO)', 'Voorraad ÷ kostprijs omzet × 365', 'Hoe lang voorraad in het bedrijf blijft voordat die verkocht wordt.'), ('Crediteurendagen (DPO)', 'Crediteuren ÷ kostprijs omzet × 365', 'Hoeveel dagen u gemiddeld neemt om leveranciers te betalen.'), ('Kasconversiecyclus', 'DSO + DIO − DPO', 'Het aantal dagen dat uw eigen geld vastzit in de bedrijfsvoering.')])
    dd = ''.join(f'<div><h3>{h}</h3><code>{c}</code><p>{p}</p></div>' for h, c, p in defs)
    side = aside_list(T(lang, 'In this calculator', 'In deze rekenhulp'), T(lang, 'Local, not stored', 'Lokaal, niet opgeslagen'), [('#calc-title', '01', T(lang, 'Enter your figures', 'Vul uw cijfers in'), T(lang, 'Revenue, cost of sales and balances', 'Omzet, kostprijs en balansposten')), ('#res-title', '02', T(lang, 'Read the result', 'Lees de uitkomst'), T(lang, 'DSO, DIO, DPO and the cash cycle', 'DSO, DIO, DPO en de kasconversiecyclus')), ('#def-title', '03', T(lang, 'Understand the ratios', 'Begrijp de ratio’s'), T(lang, 'Formulas and what they mean', 'Formules en wat ze betekenen'))])
    body = page_hero(lang, T(lang, 'Free tool', 'Gratis hulpmiddel'), T(lang, 'Working capital calculator', 'Rekenhulp werkkapitaal'),
                     T(lang, 'Calculate how many days cash is tied up in receivables and inventory, and how much faster collection could release. The calculation runs in your browser; nothing is stored or sent.', 'Bereken hoeveel dagen geld vastzit in debiteuren en voorraad, en hoeveel sneller incasseren kan opleveren. De berekening gebeurt in uw browser; er wordt niets opgeslagen of verzonden.'), aside=side) + f'''
<section class="section theme-ink"><div class="wrap calc">{form}{results}</div></section>
<section class="section theme-navy" aria-labelledby="def-title"><div class="wrap">
<div class="head" data-reveal><div><p class="label">{T(lang, 'Explanation', 'Toelichting')}</p><h2 class="title" id="def-title">{T(lang, 'How the ratios are calculated', 'Zo worden de ratio’s berekend')}</h2><p class="lead">{T(lang, 'A shorter cycle generally means less cash is needed to run the business. What is realistic depends on your sector, payment terms and seasonality.', 'Een kortere cyclus betekent doorgaans dat er minder geld nodig is om het bedrijf te laten draaien. Wat realistisch is, hangt af van sector, betalingstermijnen en seizoen.')}</p></div></div>
<div class="defs" data-reveal data-stagger>{dd}</div>
</div></section>
{cta(lang, T(lang, 'Want more insight into your working capital?', 'Meer inzicht in uw werkkapitaal?'), T(lang, 'A working capital analysis looks beyond averages: per customer group, per product and over time.', 'Een werkkapitaalanalyse kijkt verder dan gemiddelden: per klantgroep, per product en door de tijd heen.'), T(lang, 'Discuss your working capital', 'Bespreek uw werkkapitaal'))}'''
    tool = {"@context": "https://schema.org", "@type": "WebApplication", "name": T(lang, "Working capital calculator", "Rekenhulp werkkapitaal"), "applicationCategory": "BusinessApplication", "operatingSystem": "Any", "isAccessibleForFree": True, "inLanguage": lang, "url": url('working-capital', lang)}
    return page('working-capital', lang, T(lang, 'Working capital calculator: DSO, DIO, DPO &amp; cash cycle | Mdihni Advisory', 'Rekenhulp werkkapitaal: DSO, DIO, DPO &amp; kasconversiecyclus | Mdihni Advisory'),
                T(lang, 'Free calculator for receivable, inventory and payable days and the cash conversion cycle. Runs in your browser; nothing is stored or sent.', 'Gratis rekenhulp voor debiteuren-, voorraad- en crediteurendagen en de kasconversiecyclus. Werkt in uw browser; er wordt niets opgeslagen of verzonden.'), body, ld=[tool])

# ------------------------------------------------------------------ LEGAL
def legal(name, lang):
    upd = T(lang, 'Updated 27 November 2026', 'Bijgewerkt op 27 november 2026')
    mail = '<a href="mailto:contact@mdihni.com">contact@mdihni.com</a>'
    if name == 'privacy':
        sec = [(T(lang, '1. Who this notice concerns', '1. Waar deze verklaring over gaat'), T(lang, f'This notice applies to the public website mdihni.com of Mdihni Advisory. Questions about your personal data can be sent to {mail}.', f'Deze verklaring geldt voor de openbare website mdihni.com van Mdihni Advisory. Vragen over uw persoonsgegevens kunt u sturen naar {mail}.')),
               (T(lang, '2. What is collected', '2. Welke gegevens worden verwerkt'), T(lang, 'This is a static website without a contact form. Email links open your own email application; copy buttons place an address on your clipboard. Nothing you do on this website is sent to or stored by it.', 'Dit is een statische website zonder contactformulier. E-maillinks openen uw eigen e-mailprogramma; kopieerknoppen zetten een adres op uw klembord. Niets wat u op deze website doet, wordt erdoor verzonden of opgeslagen.') + '</p><p>' +
                T(lang, 'The working capital calculator processes the figures you enter only in your browser. They are not stored, sent or shared, and disappear when you leave the page.', 'De rekenhulp werkkapitaal verwerkt de ingevoerde cijfers uitsluitend in uw browser. Ze worden niet opgeslagen, verzonden of gedeeld en verdwijnen wanneer u de pagina verlaat.') + '</p><p>' +
                T(lang, 'If you email or call Mdihni, the information you provide, such as your name, email address and message, is received through the STRATO email service or by telephone.', 'Als u Mdihni mailt of belt, worden de gegevens die u verstrekt, zoals uw naam, e-mailadres en bericht, ontvangen via de e-maildienst van STRATO of telefonisch.') + '</p><p>' +
                T(lang, 'The website is hosted on GitHub Pages. GitHub may log visitor IP addresses for security purposes. Hosting and email providers process technical data to deliver and secure their services. More information: ', 'De website wordt gehost via GitHub Pages. GitHub kan IP-adressen van bezoekers vastleggen voor beveiligingsdoeleinden. Hosting- en e-mailproviders verwerken technische gegevens om hun diensten te leveren en te beveiligen. Meer informatie: ') + '<a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">GitHub General Privacy Statement</a>.'),
               (T(lang, '3. Why information is used', '3. Waarvoor gegevens worden gebruikt'), T(lang, 'Information you send is used to read, answer and handle business enquiries and, where relevant, to take steps you request before an agreement. Depending on the situation, this is based on legitimate interest or on steps prior to entering into an agreement.', 'Gegevens die u stuurt, worden gebruikt om zakelijke vragen te lezen, te beantwoorden en af te handelen en, waar van toepassing, om op uw verzoek stappen te zetten voorafgaand aan een overeenkomst. Afhankelijk van de situatie is de grondslag een gerechtvaardigd belang of het nemen van precontractuele maatregelen.')),
               (T(lang, '4. Cookies and tracking', '4. Cookies en tracking'), T(lang, 'The website code does not set cookies, does not use browser storage and includes no analytics, advertising trackers or tracking pixels. Fonts, images and scripts are served from this website itself.', 'De websitecode plaatst geen cookies, gebruikt geen browseropslag en bevat geen analysediensten, advertentietrackers of trackingpixels. Lettertypen, afbeeldingen en scripts worden vanaf deze website zelf geladen.')),
               (T(lang, '5. Storage and sharing', '5. Bewaren en delen'), T(lang, 'Emails may be kept in the business mailbox for as long as reasonably necessary to handle the correspondence or to meet applicable record-keeping obligations. Enquiry information is not sold. Technical service providers may process data as part of providing email or hosting.', 'E-mails kunnen in de zakelijke mailbox worden bewaard zolang dat redelijkerwijs nodig is om de correspondentie af te handelen of om aan toepasselijke bewaarplichten te voldoen. Gegevens uit aanvragen worden niet verkocht. Technische dienstverleners kunnen gegevens verwerken als onderdeel van e-mail of hosting.')),
               (T(lang, '6. Your rights', '6. Uw rechten'), T(lang, f'Under the GDPR you may request access to, correction or deletion of your personal data, restriction of processing, or object to processing. Contact {mail}. You also have the right to lodge a complaint with the Dutch Data Protection Authority (', f'Op grond van de AVG kunt u verzoeken om inzage, correctie of verwijdering van uw persoonsgegevens, om beperking van de verwerking, of bezwaar maken tegen de verwerking. Neem contact op via {mail}. U hebt ook het recht een klacht in te dienen bij de ') + '<a href="https://autoriteitpersoonsgegevens.nl/" rel="noopener">Autoriteit Persoonsgegevens</a>' + T(lang, ').', '.')),
               (T(lang, '7. Changes', '7. Wijzigingen'), T(lang, 'This notice is updated when the website or the way information is processed changes. The latest version is always published on this page.', 'Deze verklaring wordt bijgewerkt wanneer de website of de manier van verwerken verandert. De meest recente versie staat altijd op deze pagina.'))]
        h1 = T(lang, 'Privacy notice', 'Privacyverklaring')
        lead = T(lang, 'How personal information is handled when you visit this website or contact Mdihni Advisory.', 'Hoe er met persoonsgegevens wordt omgegaan wanneer u deze website bezoekt of contact opneemt met Mdihni Advisory.')
        title = T(lang, 'Privacy notice | Mdihni Advisory', 'Privacyverklaring | Mdihni Advisory')
        desc = T(lang, 'How Mdihni Advisory handles personal data: static website, no cookies or tracking, email via STRATO, hosting via GitHub Pages.', 'Hoe Mdihni Advisory omgaat met persoonsgegevens: statische website, geen cookies of tracking, e-mail via STRATO, hosting via GitHub Pages.')
    else:
        sec = [(T(lang, '1. General', '1. Algemeen'), T(lang, 'This website describes the focus areas of Mdihni Advisory, a young, independent finance and control practice. The information is a general introduction intended to make first contact easier.', 'Deze website beschrijft de focusgebieden van Mdihni Advisory, een jonge, onafhankelijke finance &amp; control-praktijk. De informatie is een algemene introductie, bedoeld om een eerste contact te vergemakkelijken.')),
               (T(lang, '2. No personal professional advice', '2. Geen persoonlijk professioneel advies'), T(lang, 'Information on this website is not individual financial, investment, legal, tax or accounting advice and does not create an advisory relationship. Specific decisions should be based on a professional assessment of the relevant circumstances.', 'De informatie op deze website is geen individueel financieel, beleggings-, juridisch, fiscaal of boekhoudkundig advies en doet geen adviesrelatie ontstaan. Concrete beslissingen horen te berusten op een professionele beoordeling van de relevante omstandigheden.')),
               (T(lang, '3. Regulated activities', '3. Gereguleerde activiteiten'), T(lang, 'Nothing on this website is an offer of statutory audits, regulated investment services, licensed financial advice or other services that require a licence or professional authorisation. Where such services are needed, consult an appropriately qualified or licensed provider.', 'Niets op deze website is een aanbod van wettelijke accountantscontrole, gereguleerde beleggingsdiensten, vergunningplichtig financieel advies of andere diensten waarvoor een vergunning of beroepsbevoegdheid nodig is. Raadpleeg daarvoor een daartoe bevoegde of vergunninghoudende partij.')),
               (T(lang, '4. Examples and calculator', '4. Voorbeelden en rekenhulp'), T(lang, 'Examples on this website, such as the sample monthly report, use fictional figures. They only illustrate a possible structure and are not client results. The working capital calculator gives an indicative calculation based on the values you enter; it is not advice and its results are not guaranteed.', 'Voorbeelden op deze website, zoals de voorbeeldmaandrapportage, gebruiken fictieve cijfers. Ze illustreren alleen een mogelijke structuur en zijn geen klantresultaten. De rekenhulp werkkapitaal geeft een indicatieve berekening op basis van de ingevoerde waarden; dit is geen advies en de uitkomsten zijn niet gegarandeerd.')),
               (T(lang, '5. No representation of engagements', '5. Geen voorstelling van opdrachten'), T(lang, 'Every engagement starts with a discussion of the question, scope and availability. This website does not guarantee a particular outcome and does not claim an existing client portfolio or proven results.', 'Elk traject begint met een gesprek over de vraag, de scope en de beschikbaarheid. Deze website garandeert geen bepaalde uitkomst en claimt geen bestaande klantenportefeuille of bewezen resultaten.')),
               (T(lang, '6. Accuracy and availability', '6. Juistheid en beschikbaarheid'), T(lang, 'Reasonable care is taken to keep the content clear and current, but information may be incomplete, change over time or contain errors. External links lead to independently operated services.', 'Er wordt redelijke zorg besteed aan heldere en actuele inhoud, maar informatie kan onvolledig zijn, in de tijd veranderen of fouten bevatten. Externe links verwijzen naar zelfstandig beheerde diensten.')),
               ('7. Contact', T(lang, f'Questions about this disclaimer can be sent to {mail}.', f'Vragen over deze disclaimer kunt u sturen naar {mail}.'))]
        h1 = T(lang, 'Disclaimer', 'Disclaimer')
        lead = T(lang, 'Important information about the content, scope and use of this website.', 'Belangrijke informatie over de inhoud, reikwijdte en het gebruik van deze website.')
        title = 'Disclaimer | Mdihni Advisory'
        desc = T(lang, 'Disclaimer for mdihni.com: general information, no personal advice, no regulated services, illustrative examples and calculator.', 'Disclaimer voor mdihni.com: algemene informatie, geen persoonlijk advies, geen gereguleerde diensten, illustratieve voorbeelden en rekenhulp.')
    secs = ''.join(f'<h2 id="sec-{k+1}">{h}</h2><p>{b}</p>' for k, (h, b) in enumerate(sec))
    toc = aside_list(T(lang, 'Contents', 'Inhoud'), upd, [(f'#sec-{k+1}', f'0{k+1}', h.split('. ', 1)[1], '') for k, (h, b) in enumerate(sec)])
    body = page_hero(lang, T(lang, 'Legal', 'Juridisch'), h1, lead, '', aside=toc) + f'<section class="section theme-navy"><div class="wrap"><div class="prose">{secs}</div></div></section>'
    return page(name, lang, title, desc, body)

def notfound(lang):
    links = ''.join(f'<a class="btn btn-line" href="{n}.html">{T(lang, e, d)}</a>' for n, e, d in NAV[:3] + NAV[4:])
    body = f'''<section class="page-hero theme-dark" style="min-height:80vh"><div class="wrap"><span class="code404 rise">404</span><h1 class="display rise" style="--d:.08s">{T(lang, 'Page not found', 'Pagina niet gevonden')}</h1>
<p class="lead rise" style="--d:.16s">{T(lang, 'The page you are looking for does not exist or has moved.', 'De pagina die u zoekt bestaat niet of is verplaatst.')}</p>
<div class="actions rise" style="--d:.24s"><a class="btn btn-solid" href="index.html">{T(lang, 'Back to home', 'Terug naar home')}{ARROW}</a>{links}</div></div></section>'''
    return page('404', lang, T(lang, 'Page not found | Mdihni Advisory', 'Pagina niet gevonden | Mdihni Advisory'), T(lang, 'This page could not be found.', 'Deze pagina kon niet worden gevonden.'), body)

BUILDERS = {'index': home, 'services': services, 'approach': approach, 'about': about, 'contact': contact, 'working-capital': calculator,
            'privacy': lambda l: legal('privacy', l), 'disclaimer': lambda l: legal('disclaimer', l), '404': notfound}
if __name__ == '__main__':
    for name, fn in BUILDERS.items():
        for lang in ('en', 'nl'):
            (REPO / (('nl/' if lang == 'nl' else '') + name + '.html')).write_text(fn(lang), encoding='utf-8', newline='\n')
    print('wrote', len(BUILDERS) * 2, 'pages')
