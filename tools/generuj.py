#!/usr/bin/env python3
"""Generator podstron usług j-soft.me (SEO/GEO).

Uruchom z katalogu repo:  python3 tools/generuj.py
Tworzy/aktualizuje:
  - <slug>.html dla każdej usługi z tools/tresci_p*.py
  - o-mnie.html, uslugi.html, realizacje.html
  - nawigację i stopkę we wszystkich pozostałych stronach (także blog/)
  - sitemap.xml, llms.txt
Strony powstają jako zwykłe pliki HTML, więc Cloudflare Pages serwuje je bez budowania.
Treść zmieniasz w tools/tresci_p*.py, a potem uruchamiasz skrypt ponownie.
"""
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from uklad import (BEACON, CSS_WERSJA, DATA_AKTUALIZACJI, DATA_AKTUALIZACJI_SLOWNIE, DOMENA, FIRMA_ID, GRUPY,
                   OSOBA_ID, TAGI_P2, USLUGI, USLUGI_PO_SLUGU, bez_tagow, esc, faq_html, faq_schema, firma_ref,
                   head, nawigacja, okruszki_html, okruszki_schema, stopka)
from tresci_p1 import P1
from tresci_p2 import P2
from tresci_p3 import P3
from wideo import ROZLICZENIE, SKRYPT_FILMU, STYLE_FILMU, odtwarzacz, realizacje, schema_filmu, wpis_wideo
import strona_glowna

KATALOG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WSZYSTKIE = P1 + P2 + P3
OSTRZEZENIA = []
AKTUALIZACJE = {
    slug: ("2026-12-13", "13 grudnia 2026") for slug in (
        "kontakt", "o-mnie", "protokol-usterek", "formaty-bankowe-iso-20022", "baza-wiedzy-ai",
        "blog/", "blog/baza-wiedzy-firmowa-z-ai", "blog/nierozliczone-wplaty-5-przyczyn",
    )
}
AKTUALIZACJE.update(dict.fromkeys(("", "ksef", "realizacje"), ("2026-12-17", "17 grudnia 2026")))


def sprawdz_dlugosci(slug, title, description):
    if len(title) > 60:
        OSTRZEZENIA.append(f"{slug}: title ma {len(title)} znaków (> 60)")
    if len(description) > 155:
        OSTRZEZENIA.append(f"{slug}: description ma {len(description)} znaków (> 155)")


def zapisz(nazwa, tresc):
    with open(os.path.join(KATALOG, nazwa), "w", encoding="utf-8") as f:
        f.write(tresc)


def strona_uslugi(u):
    slug = u["slug"]
    sciezka = f"/{slug}"
    data, opis_daty = AKTUALIZACJE.get(slug, (DATA_AKTUALIZACJI, DATA_AKTUALIZACJI_SLOWNIE))
    krotka = USLUGI_PO_SLUGU[slug][1]
    sprawdz_dlugosci(slug, u["title"], u["description"])
    poradnik = u.get("kind") == "poradnik"
    okruszki = [("J-SOFT", "/"), ("Usługi", "/uslugi"), (krotka, sciezka)]

    service = {
        "@type": "Service",
        "@id": f"{DOMENA}{sciezka}#usluga",
        "name": bez_tagow(u["h1"].replace("<br>", " ")),
        "serviceType": u["service_type"],
        "description": u["answer"],
        "url": DOMENA + sciezka,
        "provider": firma_ref(),
        "areaServed": [{"@type": "Country", "name": "Polska"},
                       {"@type": "AdministrativeArea", "name": "województwo podkarpackie"},
                       {"@type": "AdministrativeArea", "name": "województwo małopolskie"}],
    }
    strona = {
        "@type": "TechArticle" if poradnik else "WebPage",
        "@id": f"{DOMENA}{sciezka}#strona",
        "url": DOMENA + sciezka,
        "name": u["title"],
        "description": u["description"],
        "inLanguage": "pl-PL",
        "dateModified": data,
        "author": {"@type": "Person", "@id": OSOBA_ID, "name": "Jakub Drapała", "url": f"{DOMENA}/o-mnie"},
        "about": {"@id": f"{DOMENA}{sciezka}#usluga"},
    }
    if poradnik:
        strona["headline"] = bez_tagow(u["h1"].replace("<br>", " "))
    schema = {"@context": "https://schema.org",
              "@graph": [strona, service, faq_schema(u["faq"]), okruszki_schema(okruszki)]}

    cta_href = f"/kontakt?temat={slug}"
    wideo = u.get("wideo")
    sekcje_html = [f'<section>\n<h2>{esc(h)}</h2>{body}\n</section>' for h, body in u["sections"]]
    poziomy = wideo and wideo.get("poziomy")
    drugi_link = f'<a class="btn-outline" href="#jak-to-dziala">{"Przejdź do treści" if poradnik else "Jak to działa"} <span aria-hidden="true">↓</span></a>'
    if wideo:
        h0, body0 = u["sections"][0]
        if poziomy:
            drugi_link = f'<a class="btn-outline" href="#wideo">{esc(wideo["link"])} <span aria-hidden="true">↓</span></a>'
            sekcje_html[0] = (
                f'<section id="wideo">\n<h2>{esc(h0)}</h2>\n{odtwarzacz(wideo)}\n{body0}\n</section>')
        else:
            sekcje_html[0] = (
                f'<section class="svc-with-video">\n<div class="svc-with-video-text">\n<h2>{esc(h0)}</h2>{body0}\n</div>\n'
                f'{odtwarzacz(wideo)}\n</section>')
        film = schema_filmu(wideo, sciezka)
        if poziomy:
            strona["video"] = {"@id": film["@id"]}
        schema["@graph"].append(film)
    sekcje = "\n".join(sekcje_html)
    nie = "\n".join(f"<li>{x}</li>" for x in u["nie"])
    kroki = "\n".join(f"<li><strong>{esc(n)}.</strong> {d}</li>" for n, d in u["kroki"])
    facts = "\n".join(f"<dt>{esc(a)}</dt><dd>{esc(b)}</dd>" for a, b in u["facts"])
    pow_li = "\n".join(
        f'<li><a href="/{s}">{esc(USLUGI_PO_SLUGU[s][1])}</a></li>' for s in u["powiazane"])
    blog_li = "\n".join(f'<li><a href="{h}">{esc(t)}</a></li>' for h, t in u["blog"])
    extra = ""
    if u.get("extra_link"):
        h, t = u["extra_link"]
        extra = f'<p class="svc-aside-title">Demo</p><ul class="svc-links"><li><a href="{h}">{esc(t)}</a></li></ul>'
    blog_box = f'<p class="svc-aside-title">Na blogu</p><ul class="svc-links">{blog_li}</ul>' if blog_li else ""
    tytul_nie = "Czego ten poradnik nie zastąpi?" if poradnik else "Czego to nie robi?"
    tytul_cena = "Ile kosztuje pomoc?" if poradnik else "Ile to kosztuje?"

    html_out = f"""<!DOCTYPE html>
<html lang="pl">
{head(u["title"], u["description"], sciezka, schema, og_typ="article" if poradnik else "website", dodatki=STYLE_FILMU if poziomy else "")}
<body>
<a class="skip-link" href="#main-content">Przejdź do treści</a>

{nawigacja(u.get("nav", "uslugi"), cta_href, "Opisz, czego potrzebujesz")}

<main id="main-content">
<header class="page-hero">
  {okruszki_html(okruszki)}
  <div class="section-eyebrow">{esc(u["eyebrow"])}</div>
  <h1>{u["h1"]}</h1>
  {('<p class="svc-hero-note">' + u["przed"] + "</p>") if u.get("przed") else ""}
  <p class="page-hero-desc">{esc(u["hero"])}</p>
  <div class="svc-hero-cta"><a class="btn-gold" href="{cta_href}">{esc(u["cta"])} <span class="arr" aria-hidden="true">↗</span></a>{drugi_link}</div>
</header>

<div class="svc-layout" id="jak-to-dziala">
<article class="svc-article">
<p class="svc-answer">{esc(u["answer"])}</p>
{sekcje}
<section class="svc-not">
<h2>{tytul_nie}</h2>
<ul>
{nie}
</ul>
</section>
<section>
<h2>Jak wygląda współpraca?</h2>
<ol class="svc-steps">
{kroki}
</ol>
</section>
<section>
<h2>{tytul_cena}</h2>
<div class="svc-price">{u["cena"]}</div>
</section>
<section class="svc-faq">
<h2>Najczęstsze pytania</h2>
<div class="faq-group">
{faq_html(u["faq"])}
</div>
</section>
<p class="svc-updated">Ostatnia aktualizacja: <time datetime="{data}">{opis_daty}</time> · Autor: <a href="/o-mnie">Jakub Drapała</a></p>
</article>

<aside class="svc-aside" aria-label="W skrócie">
<div class="svc-aside-box is-dark">
<p class="svc-aside-title">W skrócie</p>
<dl class="svc-facts">
{facts}
</dl>
<a class="btn-gold" href="{cta_href}">{esc(u["cta"])} <span class="arr" aria-hidden="true">↗</span></a>
</div>
<div class="svc-aside-box">
<p class="svc-aside-title">Powiązane usługi</p>
<ul class="svc-links">
{pow_li}
</ul>
{blog_box}
{extra}
</div>
</aside>
</div>

<div class="cta-section"><div><h2 class="cta-title">Opisz, jak to wygląda<br><em>u Ciebie.</em></h2><div class="cta-sub">Wystarczy kilka zdań. Odpowiadam z propozycją i wyceną, zwykle w 1–2 dni robocze. Pierwsza rozmowa jest bezpłatna.</div></div><a href="{cta_href}" class="btn-gold">{esc(u["cta"])} <span class="arr" aria-hidden="true">↗</span></a></div>
</main>

{stopka()}
{SKRYPT_FILMU if wideo else ""}
{BEACON}
</body>
</html>
"""
    zapisz(f"{slug}.html", html_out)


# ---------------------------------------------------------------- O mnie

def strona_o_mnie():
    title = "O mnie: Jakub Drapała, programista i kosztorysant | J-SOFT"
    description = "Jakub Drapała, J-SOFT Dębica. Od 2021 systemy płatności w dużym banku, wcześniej software house i 3,5 roku jako kosztorysant generalnego wykonawcy."
    sprawdz_dlugosci("o-mnie", title, description)
    okruszki = [("J-SOFT", "/"), ("O mnie", "/o-mnie")]
    osoba = {
        "@type": "Person",
        "@id": OSOBA_ID,
        "name": "Jakub Drapała",
        "url": f"{DOMENA}/o-mnie",
        "image": f"{DOMENA}/jakub-drapala.jpg",
        "jobTitle": "Programista systemów płatności, założyciel J-SOFT",
        "worksFor": {"@id": FIRMA_ID},
        "address": {"@type": "PostalAddress", "addressLocality": "Dębica",
                    "addressRegion": "podkarpackie", "addressCountry": "PL"},
        "knowsAbout": ["systemy płatności", "ISO 20022", "camt.053", "pain.001", "KSeF",
                       "kosztorysowanie budowlane", "przedmiary robót", "przetargi budowlane",
                       "automatyzacja dokumentów z AI", "szkolenia z AI", "Java", "Python"],
        "sameAs": ["https://www.linkedin.com/in/jakub-drapala/", "https://www.youtube.com/@jsoft-ai",
                   "https://www.tiktok.com/@j_soft_fun"],
    }
    profil = {
        "@type": "ProfilePage",
        "@id": f"{DOMENA}/o-mnie#strona",
        "url": f"{DOMENA}/o-mnie",
        "name": title,
        "inLanguage": "pl-PL",
        "mainEntity": {"@id": OSOBA_ID},
    }
    schema = {"@context": "https://schema.org", "@graph": [profil, osoba, okruszki_schema(okruszki)]}
    uslugi_li = "\n".join(
        f'<li><a href="/{s}">{esc(n)}</a>: {esc(o.lower() if o[0].isupper() and o[1].islower() else o)}</li>'
        for s, n, o, g, p in USLUGI if p <= 2)

    html_out = f"""<!DOCTYPE html>
<html lang="pl">
{head(title, description, "/o-mnie", schema, og_typ="profile")}
<body>
<a class="skip-link" href="#main-content">Przejdź do treści</a>

{nawigacja("o-mnie")}

<main id="main-content">
<header class="page-hero">
  {okruszki_html(okruszki)}
  <div class="section-eyebrow">O mnie</div>
  <h1>Programista z banku<br><em>i były kosztorysant.</em></h1>
  <p class="page-hero-desc">Jakub Drapała, J-SOFT, Dębica. Buduję narzędzia AI do pracy na dokumentach: w budownictwie i w finansach.</p>
</header>

<div class="svc-layout">
<article class="svc-article">
<div class="about-person">
  <picture><source srcset="/jakub-drapala.webp" type="image/webp"><img src="/jakub-drapala.jpg" alt="Jakub Drapała" width="130" height="163"></picture>
  <p class="svc-answer">Jestem Jakub Drapała i prowadzę J-SOFT w Dębicy. Od 2021 r. programuję systemy płatności w jednym z pięciu największych banków w Polsce. Wcześniej przez dwa lata w software house pisałem aplikacje dla banków spółdzielczych i firmy faktoringowej, a przez 3,5 roku byłem kosztorysantem generalnego wykonawcy. Dziś łączę te dwie dziedziny: buduję narzędzia AI do pracy na dokumentach, głównie w budownictwie i finansach.</p>
</div>

<section>
<h2>Gdzie pracowałem?</h2>
<div class="timeline">
  <div class="timeline-item">
    <div class="timeline-year">Od 2021</div>
    <div>
      <h3 class="timeline-role">Systemy płatności i integracje ISO 20022</h3>
      <div class="timeline-company">Jeden z pięciu największych banków w Polsce</div>
      <p class="timeline-desc">Programuję systemy płatności: przelewy, zwroty i rozliczenia międzybankowe. To doświadczenie wykorzystuję przy wyciągach, dopasowaniu wpłat, formatach bankowych i integracjach między systemami.</p>
    </div>
  </div>
  <div class="timeline-item">
    <div class="timeline-year">2021 – 2023</div>
    <div>
      <h3 class="timeline-role">Trener programowania</h3>
      <div class="timeline-company">Software Development Academy, równolegle do pracy w banku</div>
      <p class="timeline-desc">Blisko dwa lata prowadziłem zdalnie kurs „Java od podstaw” dla dorosłych: zajęcia teoretyczne i praktyczne z Javy, Hibernate i SQL oraz opieka nad początkującymi programistami. To doświadczenie wykorzystuję dziś na <a href="/szkolenia-ai">szkoleniach z AI</a>.</p>
    </div>
  </div>
  <div class="timeline-item">
    <div class="timeline-year">2019 – 2021</div>
    <div>
      <h3 class="timeline-role">Aplikacje dla sektora finansowego</h3>
      <div class="timeline-company">Software house, projekty bankowe i faktoringowe</div>
      <p class="timeline-desc">Kartoteka kontrahentów i generator umów dla banków spółdzielczych. Aplikacja do przetwarzania wniosków klientów firmy faktoringowej. Tu nauczyłem się budować rzeczy odporne na prawdziwe dane, a nie tylko na scenariusz pokazowy.</p>
    </div>
  </div>
  <div class="timeline-item">
    <div class="timeline-year">2015 – 2019</div>
    <div>
      <h3 class="timeline-role">Kosztorysant generalnego wykonawcy</h3>
      <div class="timeline-company">Budownictwo: hale, pawilony handlowe, budynki wielorodzinne</div>
      <p class="timeline-desc">3,5 roku przy prawdziwych budowach: przedmiary, kosztorysy ofertowe i powykonawcze, udział w przetargach, zbieranie i porównywanie ofert podwykonawców, monitorowanie kosztów budowy. Stąd wiem, jak wygląda zapytanie ofertowe, przedmiar z brakami i umowa z podwykonawcą od strony firmy, która musi na tym zarobić.</p>
    </div>
  </div>
</div>
</section>

<section>
<h2>Nad czym pracowałem?</h2>
<p>Wybrane projekty. Przy projektach dla klientów nie podaję nazw firm, przy własnych pokazach podaję, skąd są dane.</p>
<div class="svc-table-wrap"><table>
<thead><tr><th>Kiedy</th><th>Projekt</th><th>Co z tego wynika dla klienta</th></tr></thead>
<tbody>
<tr><td>od 2021</td><td>Systemy płatności w dużym banku: przelewy, zwroty, rozliczenia międzybankowe, komunikaty ISO 20022</td><td><a href="/formaty-bankowe-iso-20022">formaty bankowe</a>, <a href="/rozrachunki">rozrachunki</a></td></tr>
<tr><td>2019–2021</td><td>Kartoteka kontrahentów i generator umów dla banków spółdzielczych; aplikacja do wniosków klientów firmy faktoringowej</td><td><a href="/narzedzia-na-zamowienie">narzędzia na zamówienie</a></td></tr>
<tr><td>2015–2019</td><td>Przedmiary, kosztorysy ofertowe i powykonawcze, przetargi i oferty podwykonawców u generalnego wykonawcy (hale, pawilony handlowe, budynki wielorodzinne)</td><td><a href="/kosztorysy">kosztorysy</a>, <a href="/analiza-swz">analiza SWZ</a></td></tr>
<tr><td>2026</td><td>Pokaz porównania trzech ofert i zestawienia umowy podwykonawczej z umową główną, na jawnych dokumentach z przetargów publicznych</td><td><a href="/porownanie-ofert-wykonawcow">porównanie ofert</a></td></tr>
<tr><td>2026</td><td>Protokół usterek ze zdjęć i głosówek przez komunikator: PDF, lista w Excelu, PDF-y dla podwykonawców</td><td><a href="/protokol-usterek">protokół usterek</a></td></tr>
<tr><td>2026</td><td>Skan ogłoszeń przetargowych z BZP i TED dla wybranych powiatów</td><td><a href="/analiza-swz">analiza SWZ</a></td></tr>
<tr><td>2026</td><td>Interaktywne demo pięciu kontroli faktury z KSeF przed płatnością</td><td><a href="/demo-ksef">demo</a>, <a href="/ksef">faktury z KSeF</a></td></tr>
<tr><td>2026</td><td>Piosenki satyryczne z klipami na kanale Dżejsoft: tekst, muzyka z AI, memy i animacje, montaż. „Dobrały się dwa asy” ma prawie 500 tys. wyświetleń na YouTube</td><td><a href="/wideo-ai">piosenki na zamówienie</a></td></tr>
</tbody></table></div>
</section>

<section>
<h2>Skąd znam faktury i KSeF?</h2>
<p>Własną firmę prowadzę od ponad 5 lat, a od sierpnia 2026 r. samodzielnie prowadzę jej księgowość, łącznie z KSeF. Doświadczenie bankowe dotyczy płatności i rozliczeń, a obieg faktur znam od strony własnej firmy.</p>
</section>

<section>
<h2>Czym się zajmuję?</h2>
<ul>
{uslugi_li}
</ul>
<p>Pełna lista, łącznie z mniejszymi usługami, jest w <a href="/uslugi">spisie usług</a>.</p>
</section>

<section>
<h2>Jak pracuję?</h2>
<ul>
<li>Najpierw sprawdzam, czy wystarczą ustawienia programu. Jeśli tak, mówię to od razu.</li>
<li>Wynik AI zawsze sprawdza człowiek. AI nie wymyśla wymiarów, norm ani kwot, których nie ma w dokumentach.</li>
<li>Zakres i stała cena są znane przed startem.</li>
<li>Pracujesz bezpośrednio ze mną, bez pośredników.</li>
<li>Nie mam uprawnień budowlanych i nie doradzam podatkowo. Mówię to na początku, żeby było jasne, czego ode mnie oczekiwać.</li>
</ul>
</section>

<section>
<h2>Jakich technologii używam?</h2>
<p>Backend i integracje: Java, Spring Boot, SQL, Python, REST API. Aplikacje webowe i mobilne: Angular, React, React Native, Flutter. Automatyzacja i dane: Python, modele językowe, przepływy pracy. Wdrożenie i utrzymanie: Docker, CI/CD, chmura, Linux.</p>
</section>
<p class="svc-updated">Ostatnia aktualizacja: <time datetime="{AKTUALIZACJE["o-mnie"][0]}">{AKTUALIZACJE["o-mnie"][1]}</time></p>
</article>

<aside class="svc-aside" aria-label="W skrócie">
<div class="svc-aside-box is-dark">
<p class="svc-aside-title">W skrócie</p>
<dl class="svc-facts">
<dt>Programowanie</dt><dd>od 2019, od 2021 systemy płatności w banku</dd>
<dt>Kosztorysowanie</dt><dd>3,5 roku u generalnego wykonawcy</dd>
<dt>Własna firma</dt><dd>ponad 5 lat, księgowość z KSeF od 08.2026</dd>
<dt>Miejsce</dt><dd>Dębica, między Tarnowem a Rzeszowem, zdalnie w całej Polsce</dd>
</dl>
<a class="btn-gold" href="/kontakt">Opisz, czego potrzebujesz <span class="arr" aria-hidden="true">↗</span></a>
</div>
<div class="svc-aside-box">
<p class="svc-aside-title">Profil</p>
<ul class="svc-links">
<li><a href="https://www.linkedin.com/in/jakub-drapala/" rel="noopener">LinkedIn</a></li>
<li><a href="https://www.youtube.com/@jsoft-ai" rel="noopener">YouTube: J-SOFT · AI w praktyce</a></li>
<li><a href="https://www.tiktok.com/@j_soft_fun" rel="noopener">TikTok: @j_soft_fun</a></li>
</ul>
</div>
</aside>
</div>
</main>

{stopka()}

{BEACON}
</body>
</html>
"""
    zapisz("o-mnie.html", html_out)


# ---------------------------------------------------------------- Spis usług

ZAJAWKI = {
    # stare kotwice z uslugi.html -> nowe podstrony (linki z maili i z Google nie lądują na górze strony)
    "rozrachunki": ["rozrachunki"],
    "ksef": ["ksef", "faktury"],
    "narzedzia-na-zamowienie": ["narzedzia", "aplikacje", "systemy", "integracje", "automatyzacja"],
    "baza-wiedzy-ai": ["ai"],
    "obsluga-zapytan-i-reklamacji": ["email"],
    "kosztorysy": ["kosztorysy"],
}


def karta(slug, tag=""):
    s, n, o, g, p = USLUGI_PO_SLUGU[slug]
    kotwice = "".join(f'<span id="{k}" class="legacy-anchor" aria-hidden="true"></span>' for k in ZAJAWKI.get(slug, []))
    return f'<a class="hub-card" href="/{s}">{kotwice}<span class="hub-card-tag">{esc(tag)}</span><h3>{esc(n)}</h3><p>{esc(o)}.</p><span class="hub-card-more">Zobacz szczegóły ↗</span></a>'


def strona_uslugi_spis():
    title = "Usługi: AI do dokumentów, oferty, KSeF, kosztorysy | J-SOFT"
    description = "Spis usług J-SOFT: ofertowanie z AI, protokoły usterek, porównanie ofert, analiza SWZ, kosztorysy, faktury z KSeF, rozrachunki i narzędzia na zamówienie."
    sprawdz_dlugosci("uslugi", title, description)
    okruszki = [("J-SOFT", "/"), ("Usługi", "/uslugi")]
    lista = {
        "@type": "ItemList",
        "name": "Usługi J-SOFT",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "url": f"{DOMENA}/{s}"}
            for i, (s, n, o, g, p) in enumerate(USLUGI)],
    }
    schema = {"@context": "https://schema.org", "@graph": [lista, okruszki_schema(okruszki)]}
    p1 = "\n".join(karta(s, t) for s, t in [("asystent-ai-z-telefonu", "Budowa · warsztat · trasa · u klienta"),
                                             ("ofertowanie", "Budownictwo · instalacje · produkcja"),
                                             ("protokol-usterek", "Przykład zadania dla agenta AI"),
                                             ("porownanie-ofert-wykonawcow", "GW · inwestorzy · wspólnoty")])
    p2 = "\n".join(karta(s, TAGI_P2[s]) for s in TAGI_P2)
    p3 = "\n".join(
        f'<li><a href="/{s}">'
        + "".join(f'<span id="{k}" class="legacy-anchor" aria-hidden="true"></span>' for k in ZAJAWKI.get(s, []))
        + f'{esc(n)}<span>{esc(o)}</span></a></li>'
        for s, n, o, g, p in USLUGI if p == 3)
    html_out = f"""<!DOCTYPE html>
<html lang="pl">
{head(title, description, "/uslugi", schema)}
<body>
<a class="skip-link" href="#main-content">Przejdź do treści</a>

{nawigacja("uslugi")}

<main id="main-content">
<header class="page-hero">
  {okruszki_html(okruszki)}
  <div class="section-eyebrow">Usługi</div>
  <h1>Dokumenty, przy których<br><em>AI realnie pomaga.</em></h1>
  <p class="page-hero-desc">Każda usługa ma osobną stronę: co dostajesz, czego to nie robi, jak wygląda współpraca i jak ustalam cenę. Wynik AI zawsze sprawdza człowiek.</p>
</header>

<div class="page-content">
  <div class="hub-group">
    <h2 class="hub-group-title">Najczęściej wybierane</h2>
    <div class="hub-grid hub-grid-4">
{p1}
    </div>
  </div>
  <div class="hub-group">
    <h2 class="hub-group-title">Przetargi, kosztorysy, faktury, płatności i wiedza firmy</h2>
    <div class="hub-grid">
{p2}
    </div>
  </div>
  <div class="hub-group">
    <h2 class="hub-group-title">Pozostałe usługi</h2>
    <ul class="hub-mini">
{p3}
    </ul>
  </div>
  <div class="cooperation-note" style="margin-top: 46px;"><strong>Szkolenia z AI</strong><p>Dla zespołów i zarządu: AI w codziennej pracy na dokumentach, agenci, którzy sami klikają w przeglądarce, i warsztat, od czego zacząć. Online albo na miejscu w firmie. <a href="/szkolenia-ai" style="color: var(--gold); font-weight: 600;">Program szkoleń ↗</a></p></div>
  <div class="cooperation-note" style="margin-top: 18px;"><strong>Piosenki na zamówienie</strong><p>Poza pracą z dokumentami: piosenka o firmie, o produkcie albo na okazję, z klipem. <a href="/wideo-ai" style="color: var(--gold); font-weight: 600;">Przykłady i ceny ↗</a></p></div>
</div>

<div class="cta-section"><div><h2 class="cta-title">Nie wiesz, co wybrać?<br><em>Opisz problem.</em></h2><div class="cta-sub">Wystarczy kilka zdań o tym, jak ta praca wygląda dziś. Odpowiadam z propozycją i wyceną.</div></div><a href="/kontakt" class="btn-gold">Opisz, jak to wygląda u Ciebie <span class="arr" aria-hidden="true">↗</span></a></div>
</main>

{stopka()}

{BEACON}
</body>
</html>
"""
    zapisz("uslugi.html", html_out)


def strona_404():
    """Cloudflare Pages podaje 404.html z kodem 404. Bez tego pliku każdy błędny adres zwracał stronę główną z kodem 200."""
    naglowek = head("Nie ma takiej strony | J-SOFT", "Pod tym adresem nic nie ma. Przejdź do strony głównej albo do spisu usług.",
                    "/404", dodatki='<meta name="robots" content="noindex">\n')
    # Strona błędu pojawia się pod dowolnym adresem, więc nie może wskazywać kanonicznego.
    naglowek = re.sub(r'<link rel="canonical"[^>]*>\n|<meta property="og:url"[^>]*>\n', "", naglowek)
    zapisz("404.html", f"""<!DOCTYPE html>
<html lang="pl">
{naglowek}
<body>
<a class="skip-link" href="#main-content">Przejdź do treści</a>

{nawigacja()}

<main id="main-content">
<header class="page-hero">
  <div class="section-eyebrow">Błąd 404</div>
  <h1>Nie ma<br><em>takiej strony.</em></h1>
  <p class="page-hero-desc">Adres jest błędny albo strona zmieniła miejsce. Najszybciej trafisz dalej ze spisu usług.</p>
  <div class="hero-buttons" style="justify-content: center; margin-top: 32px;">
    <a href="/uslugi" class="btn-gold">Zobacz usługi <span class="arr" aria-hidden="true">↗</span></a>
    <a href="/" class="btn-outline">Strona główna</a>
  </div>
</header>
</main>

{stopka()}

{BEACON}
</body>
</html>
""")


# ---------------------------------------------------------------- Wspólne elementy na istniejących stronach

LINKI = [
    # (stary href, nowy href)
    ("/index.html", "/"), ("index.html", "/"),
    ("/uslugi.html#rozrachunki", "/rozrachunki"), ("uslugi.html#rozrachunki", "/rozrachunki"),
    ("/uslugi.html#faktury", "/ksef"), ("uslugi.html#faktury", "/ksef"),
    ("/uslugi.html#narzedzia", "/narzedzia-na-zamowienie"), ("uslugi.html#narzedzia", "/narzedzia-na-zamowienie"),
    ("/uslugi.html#ai", "/baza-wiedzy-ai"), ("uslugi.html#ai", "/baza-wiedzy-ai"),
    ("/uslugi.html#kosztorysy", "/kosztorysy"), ("uslugi.html#kosztorysy", "/kosztorysy"),
    ("/uslugi.html", "/uslugi"), ("uslugi.html", "/uslugi"),
    ("/doswiadczenie.html", "/o-mnie"), ("doswiadczenie.html", "/o-mnie"),
    ("/kontakt.html", "/kontakt"), ("kontakt.html", "/kontakt"),
    ("/demo-ksef.html", "/demo-ksef"), ("demo-ksef.html", "/demo-ksef"),
    ("/wideo-ai.html", "/wideo-ai"), ("wideo-ai.html", "/wideo-ai"),
    ("/realizacje.html", "/realizacje"), ("realizacje.html", "/realizacje"),
]


def popraw_linki(tresc):
    def zamien(m):
        href = m.group(2)
        for stary, nowy in LINKI:
            if href == stary or href.startswith(stary + "?") or (href.startswith(stary + "#") and "#" not in stary):
                href = nowy + href[len(stary):]
                break
        else:
            # linki do wpisów bloga bez .html (Cloudflare i tak przekierowuje 308)
            mm = re.match(r"^(/?blog/[a-z0-9-]+)\.html(#.*)?$", href)
            if mm:
                href = ("/" + mm.group(1).lstrip("/")) + (mm.group(2) or "")
        return m.group(1) + href + m.group(3)
    return re.sub(r'(href=")([^"]+)(")', zamien, tresc)


BLOG_USLUGI = {
    "ksef-faktury-kosztowe-kontrole-przed-platnoscia": ["ksef", "audyt-faktur-ksef"],
    "ksef-faktury-korygujace-kontrola-procesu": ["ksef", "audyt-faktur-ksef"],
    "baza-wiedzy-firmowa-z-ai": ["baza-wiedzy-ai", "obsluga-zapytan-i-reklamacji"],
    "mapa-uzycia-ai-w-firmie": ["obsluga-zapytan-i-reklamacji", "narzedzia-na-zamowienie"],
    "testy-niezawodnosci-workflow-ai": ["ofertowanie", "protokol-usterek"],
    "ai-ulatwia-budowanie-kto-utrzyma": ["narzedzia-na-zamowienie", "baza-wiedzy-ai"],
    "nierozliczone-wplaty-5-przyczyn": ["rozrachunki", "formaty-bankowe-iso-20022"],
    "agent-ai-w-komunikatorze": ["asystent-ai-z-telefonu", "protokol-usterek"],
}


def link_do_uslug(sciezka, tresc):
    """Link z wpisu na blogu do powiązanych podstron usług (raz, przed zastrzeżeniem)."""
    slug = os.path.basename(sciezka)[:-5]
    if slug not in BLOG_USLUGI or "article-related" in tresc:
        return tresc
    linki = " · ".join(f'<a href="/{s}">{esc(USLUGI_PO_SLUGU[s][1])}</a>' for s in BLOG_USLUGI[slug])
    blok = f'<p class="article-disclaimer article-related"><strong>Powiązane usługi:</strong> {linki}</p>\n  '
    for znacznik in ('<div class="article-disclaimer">', '<div class="article-cta">'):
        if znacznik in tresc:
            return tresc.replace(znacznik, blok + znacznik, 1)
    return tresc


def popraw_canonical(tresc):
    def zamien(m):
        url = m.group(2)
        if url.endswith("/index.html"):
            url = url[: -len("index.html")]
        elif url.endswith(".html"):
            url = url[:-5]
        return m.group(1) + url + m.group(3)
    tresc = tresc.replace("https://j-soft.me/index.html", "https://j-soft.me/")
    tresc = re.sub(r"https://j-soft\.me/((?:blog/)?[a-z0-9-]+)\.html", r"https://j-soft.me/\1", tresc)
    tresc = re.sub(r'(<link rel="canonical" href=")(https://j-soft\.me/[^"]*)(")', zamien, tresc)
    tresc = re.sub(r'(<meta property="og:url" content=")(https://j-soft\.me/[^"]*)(")', zamien, tresc)
    return tresc


def aktywna_dla(sciezka):
    if sciezka.startswith("blog/"):
        return "blog"
    return {"kontakt.html": "kontakt", "wideo-ai.html": "uslugi", "demo-ksef.html": "uslugi"}.get(sciezka, "")


def ujednolic(sciezka):
    p = os.path.join(KATALOG, sciezka)
    with open(p, encoding="utf-8") as f:
        t = f.read()
    stara = t
    # CTA w nawigacji: zostaw temat, jeśli strona go miała (np. wideo-ai)
    m = re.search(r'<a href="([^"]*)" class="nav-cta">([^<]*)</a>', t)
    cta_href, cta_tekst = "/kontakt", "Opisz, czego potrzebujesz"
    if m and "temat=" in m.group(1):
        cta_href, cta_tekst = popraw_linki(f'href="{m.group(1)}"')[6:-1], m.group(2)
    t = re.sub(r"<nav>.*?</nav>", lambda _: nawigacja(aktywna_dla(sciezka), cta_href, cta_tekst), t, count=1, flags=re.S)
    t = re.sub(r"<footer[^>]*>.*?</footer>", lambda _: stopka(), t, count=1, flags=re.S)
    t = re.sub(r'href="/?style\.css(\?v=\d+)?"', f'href="/style.css?v={CSS_WERSJA}"', t)
    t = re.sub(r'src="/?site\.js(\?v=\d+)?"', 'src="/site.js?v=6"', t)
    if "site.js" not in t:
        t = t.replace("</head>", '<script src="/site.js?v=6" defer></script>\n</head>', 1)
    if 'class="skip-link"' not in t and 'id="main-content"' in t:
        t = t.replace("<body>", '<body>\n<a class="skip-link" href="#main-content">Przejdź do treści</a>', 1)
    t = popraw_linki(t)
    t = popraw_canonical(t)
    if sciezka.startswith("blog/"):
        t = link_do_uslug(sciezka, t)
    if t != stara:
        with open(p, "w", encoding="utf-8") as f:
            f.write(t)


# ---------------------------------------------------------------- sitemap, llms.txt

def sitemap(blog_daty):
    wpisy = [("/", DATA_AKTUALIZACJI, "1.0"), ("/uslugi", DATA_AKTUALIZACJI, "0.9")]
    for s, n, o, g, p in USLUGI:
        wpisy.append((f"/{s}", DATA_AKTUALIZACJI, {1: "0.9", 2: "0.8", 3: "0.6"}[p]))
    wpisy += [("/realizacje", DATA_AKTUALIZACJI, "0.7"), ("/o-mnie", DATA_AKTUALIZACJI, "0.7"), ("/kontakt", DATA_AKTUALIZACJI, "0.7"),
              ("/demo-ksef", DATA_AKTUALIZACJI, "0.5"), ("/blog/", DATA_AKTUALIZACJI, "0.6")]
    for slug, data in blog_daty:
        wpisy.append((f"/blog/{slug}", data, "0.5"))
    wpisy = [(path, AKTUALIZACJE.get(path[1:], (date,))[0], priority) for path, date, priority in wpisy]
    xml = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">']
    for loc, lm, pr in wpisy:
        xml.append(f"  <url>\n    <loc>{DOMENA}{loc}</loc>\n    <lastmod>{lm}</lastmod>\n    <priority>{pr}</priority>")
        if loc == ROZLICZENIE["strona"]:
            xml.append(wpis_wideo())
        xml.append("  </url>")
    xml.append("</urlset>\n")
    zapisz("sitemap.xml", "\n".join(xml))


def llms_txt():
    linie = ["# J-SOFT Jakub Drapała", "",
             "> AI do dokumentów w firmie: oferty, protokoły usterek, porównania ofert, przetargi, kosztorysy i faktury z KSeF. "
             "Jakub Drapała, programista systemów płatności w banku (od 2021) i były kosztorysant generalnego wykonawcy (3,5 roku). "
             "Dębica, na granicy województw podkarpackiego i małopolskiego (między Tarnowem a Rzeszowem), praca zdalna w całej Polsce.", "",
             "Każda usługa ma osobną stronę z opisem wyniku, ograniczeń, przebiegu współpracy, zasady wyceny i FAQ. "
             "Wynik AI zawsze sprawdza człowiek. J-SOFT nie prowadzi ksiąg, nie doradza podatkowo i nie ma uprawnień budowlanych.", ""]
    for kod, tytul in GRUPY:
        linie.append(f"## {tytul}")
        linie.append("")
        for s, n, o, g, p in USLUGI:
            if g == kod:
                linie.append(f"- [{n}]({DOMENA}/{s}): {o}")
        linie.append("")
    linie += ["## O firmie", "",
              f"- [O mnie]({DOMENA}/o-mnie): doświadczenie, kompetencje, sposób pracy",
              f"- [Kontakt]({DOMENA}/kontakt): formularz, telefon +48 881 087 928",
              f"- [Blog]({DOMENA}/blog/): artykuły o KSeF, rozrachunkach i AI w firmie", ""]
    zapisz("llms.txt", "\n".join(linie))


ZAKAZANE = re.compile(r"rzeczoznaw|przegląd(u|em)? budynk|opini[aię] techniczn|4 lata|czterech lat", re.I)


def sprawdz_zakazane():
    for p in glob.glob(os.path.join(KATALOG, "*.html")) + glob.glob(os.path.join(KATALOG, "blog", "*.html")):
        t = open(p, encoding="utf-8").read()
        for m in ZAKAZANE.finditer(t):
            OSTRZEZENIA.append(f"{os.path.relpath(p, KATALOG)}: zakazane sformułowanie „{m.group(0)}”")


def main():
    import json
    for u in WSZYSTKIE:
        strona_uslugi(u)
    strona_o_mnie()
    strona_uslugi_spis()
    strona_404()
    zapisz("realizacje.html", realizacje())
    sprawdz_dlugosci("index", strona_glowna.TITLE, strona_glowna.DESCRIPTION)
    zapisz("index.html", strona_glowna.strona_glowna())
    nowe = {f"{u['slug']}.html" for u in WSZYSTKIE} | {"realizacje.html", "o-mnie.html", "uslugi.html", "index.html", "404.html"}
    for p in sorted(glob.glob(os.path.join(KATALOG, "*.html")) + glob.glob(os.path.join(KATALOG, "blog", "*.html"))):
        rel = os.path.relpath(p, KATALOG)
        if rel not in nowe:
            ujednolic(rel)
    posts = json.load(open(os.path.join(KATALOG, "blog", "posts.json"), encoding="utf-8"))
    sitemap([(x["slug"], x["date"]) for x in posts])
    llms_txt()
    sprawdz_zakazane()
    for o in OSTRZEZENIA:
        print("UWAGA:", o)
    print(f"Gotowe: {len(WSZYSTKIE)} podstron usług + o-mnie + uslugi.")


if __name__ == "__main__":
    main()
