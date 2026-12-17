"""Wspólny układ stron j-soft.me: <head>, nawigacja, stopka, schema firmy.

Używany przez tools/generuj.py. Strona jest statyczna: wynikiem są pliki .html w katalogu głównym,
a ten moduł tylko pilnuje, żeby nawigacja i stopka były wszędzie takie same.
"""
import html
import json
import re

DOMENA = "https://j-soft.me"
CSS_WERSJA = "10"
JS_WERSJA = "6"
DATA_AKTUALIZACJI = "2026-12-05"
DATA_AKTUALIZACJI_SLOWNIE = "5 grudnia 2026"

FIRMA_ID = f"{DOMENA}/#firma"
OSOBA_ID = f"{DOMENA}/o-mnie#jakub"

# Kolejność = kolejność w stopce i w spisie usług. "grupa" decyduje o kolumnie stopki.
USLUGI = [
    # slug, krótka nazwa, opis w jednym zdaniu, grupa, priorytet
    ("asystent-ai-z-telefonu", "Agent AI: zlecanie zadań przez komunikator", "Zdjęcie i jedno zdanie z telefonu, gotowy dokument na czacie", "budowa", 1),
    ("ofertowanie", "Ofertowanie z AI", "Od zapytania ofertowego do szkicu oferty", "budowa", 1),
    ("protokol-usterek", "Protokół usterek", "PDF i lista usterek ze zdjęć i głosówek", "budowa", 1),
    ("porownanie-ofert-wykonawcow", "Porównanie ofert wykonawców", "Zestawienie ofert i kosztorysów pozycja po pozycji", "budowa", 1),
    ("analiza-swz", "Analiza SWZ", "Streszczenie przetargu, dokumenty, ryzyka, terminy", "budowa", 2),
    ("kosztorysy", "Kosztorysy i przedmiary", "Sporządzanie i kontrola kosztorysów", "budowa", 2),
    ("ksef", "Faktury z KSeF", "Opisywanie, kontrola i przelewy", "finanse", 2),
    ("formaty-bankowe-iso-20022", "Formaty bankowe ISO 20022", "Poradnik: pain.001, camt.053, terminy", "finanse", 2),
    ("rozrachunki", "Rozrachunki", "Nierozliczone wpłaty i dopasowanie przelewów", "finanse", 2),
    ("audyt-faktur-ksef", "Audyt faktur z KSeF", "Duplikaty i anomalie w fakturach kosztowych", "finanse", 3),
    ("marza-gastronomia", "Marża w gastronomii", "Marża na produkcie z KSeF i raportu z kasy", "finanse", 3),
    ("obsluga-zapytan-i-reklamacji", "Zapytania i reklamacje", "Klasyfikacja maili, szkice odpowiedzi, rejestr", "inne", 3),
    ("narzedzia-na-zamowienie", "Narzędzia na zamówienie", "Panele, integracje, raporty z kilku źródeł", "inne", 3),
    ("baza-wiedzy-ai", "Baza wiedzy z AI", "Wyszukiwanie w dokumentach firmy ze źródłami", "inne", 2),
    ("szkolenia-ai", "Szkolenia z AI", "AI w codziennej pracy, automatyzacje, warsztat dla zarządu", "inne", 2),
    ("wideo-ai", "Piosenki z klipem", "Piosenka o firmie lub na okazję, z teledyskiem", "inne", 2),
]
USLUGI_PO_SLUGU = {u[0]: u for u in USLUGI}

TAGI_P2 = {"analiza-swz": "Przetargi", "kosztorysy": "Kosztorysy", "ksef": "Faktury",
           "rozrachunki": "Wpłaty", "baza-wiedzy-ai": "Wiedza firmy", "formaty-bankowe-iso-20022": "Poradnik"}

GRUPY = [
    ("budowa", "Teren, budowa i oferty"),
    ("finanse", "Faktury i płatności"),
    ("inne", "Pozostałe"),
]


def esc(tekst):
    return html.escape(tekst, quote=True)


def bez_tagow(tekst):
    """HTML -> zwykły tekst do schema.org."""
    tekst = re.sub(r"<[^>]+>", "", tekst)
    return html.unescape(re.sub(r"\s+", " ", tekst)).strip()


def nawigacja(aktywna="", cta_href="/kontakt", cta_tekst="Opisz, czego potrzebujesz"):
    linki = [("/uslugi", "Usługi", "uslugi"), ("/szkolenia-ai", "Szkolenia", "szkolenia"), ("/o-mnie", "O mnie", "o-mnie"),
             ("/blog/", "Blog", "blog"), ("/kontakt", "Kontakt", "kontakt")]
    aktywny = ' class="active"'
    a = "\n".join(
        f'    <a href="{h}"{aktywny if k == aktywna else ""}>{t}</a>' for h, t, k in linki)
    return f"""<nav>
  <a href="/" class="logo"><img src="/img/marka/j-soft.svg" width="397" height="101" alt="J-SOFT"><span> Jakub Drapała</span></a>
  <div class="nav-links" id="navigation-links">
{a}
  </div>
  <a href="{cta_href}" class="nav-cta">{cta_tekst}</a>
  <button class="hamburger" type="button" aria-label="Otwórz menu" aria-controls="navigation-links" aria-expanded="false">
    <span></span><span></span><span></span>
  </button>
</nav>"""


def stopka():
    kolumny = []
    for kod, tytul in GRUPY:
        li = "\n".join(f'        <li><a href="/{s}">{esc(n)}</a></li>'
                       for s, n, _, g, _ in USLUGI if g == kod)
        if kod == "inne":
            li += '\n        <li><a href="/o-mnie">O mnie</a></li>\n        <li><a href="/blog/">Blog</a></li>'
        kolumny.append(f"""    <div class="footer-col">
      <p class="footer-col-title">{tytul}</p>
      <ul>
{li}
      </ul>
    </div>""")
    kol = "\n".join(kolumny)
    return f"""<footer class="site-footer">
  <div class="footer-top">
    <div class="footer-brand">
      <a href="/" class="footer-logo"><img src="/img/marka/j-soft-biale.svg" width="397" height="101" alt="J-SOFT"><span> Jakub Drapała</span></a>
      <p>AI do dokumentów w firmie: oferty, protokoły, porównania, przetargi, faktury.</p>
      <p>Dębica · między Tarnowem a Rzeszowem · zdalnie w całej Polsce<br><a href="tel:+48881087928">+48 881 087 928</a> · <a href="mailto:jakubdrapala@gmail.com">jakubdrapala@gmail.com</a></p>
    </div>
{kol}
  </div>
  <p class="footer-bottom">© 2026 J-SOFT Jakub Drapała · <a href="/kontakt">Kontakt</a> · <a href="/uslugi">Wszystkie usługi</a></p>
</footer>"""


BEACON = """<script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{"token": "882d9c8667b04eb5aa3e356e2c5c215f"}'></script>"""


def head(tytul, opis, sciezka, schema=None, og_typ="website", dodatki="",
         obraz="/img/marka/j-soft-social.png", alt="J-SOFT Jakub Drapała"):
    url = DOMENA + sciezka
    t, o = esc(tytul), esc(opis)
    ld = ""
    if schema:
        ld = '<script type="application/ld+json">\n' + json.dumps(schema, ensure_ascii=False, indent=2) + "\n</script>\n"
    return f"""<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="canonical" href="{url}">
<meta name="description" content="{o}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{o}">
<meta property="og:type" content="{og_typ}">
<meta property="og:locale" content="pl_PL">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="J-SOFT">
<meta property="og:image" content="{DOMENA}{obraz}">
<meta property="og:image:alt" content="{esc(alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{o}">
<meta name="twitter:image" content="{DOMENA}{obraz}">
<meta name="theme-color" content="#101f32">
<title>{t}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=DM+Sans:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png?v=2">
<link rel="apple-touch-icon" sizes="192x192" href="/favicon-192.png?v=2">
<link rel="stylesheet" href="/style.css?v={CSS_WERSJA}">
<script src="/site.js?v={JS_WERSJA}" defer></script>
{dodatki}{ld}</head>"""


def firma_ref():
    """Krótki opis dostawcy usługi do schema Service (pełny opis jest na stronie głównej)."""
    return {
        "@type": "ProfessionalService",
        "@id": FIRMA_ID,
        "name": "J-SOFT Jakub Drapała",
        "url": DOMENA + "/",
        "telephone": "+48881087928",
        "address": {"@type": "PostalAddress", "addressLocality": "Dębica",
                    "addressRegion": "podkarpackie", "addressCountry": "PL"},
    }


def okruszki_schema(elementy):
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": DOMENA + h}
            for i, (n, h) in enumerate(elementy)
        ],
    }


def okruszki_html(elementy):
    li = []
    for i, (n, h) in enumerate(elementy):
        if i == len(elementy) - 1:
            li.append(f'<li aria-current="page">{esc(n)}</li>')
        else:
            li.append(f'<li><a href="{h}">{esc(n)}</a></li>')
    return '<ol class="breadcrumbs" aria-label="Ścieżka">' + "".join(li) + "</ol>"


def faq_schema(faq):
    return {
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": bez_tagow(q),
             "acceptedAnswer": {"@type": "Answer", "text": bez_tagow(a)}}
            for q, a in faq
        ],
    }


def faq_html(faq):
    return "\n".join(
        f'<details class="faq-item"><summary>{q}</summary><div class="faq-answer"><p>{a}</p></div></details>'
        for q, a in faq)
