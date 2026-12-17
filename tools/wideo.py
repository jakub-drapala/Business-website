"""Osadzone nagrania z serii AI w praktyce i strona realizacji."""
from uklad import BEACON, DOMENA, OSOBA_ID, esc, head, nawigacja, stopka

DLUGOSC = 362
MINUTY, SEKUNDY = divmod(DLUGOSC, 60)
CZAS_FILMU = f"{MINUTY}:{SEKUNDY:02}"
ROZLICZENIE = {
    "yt": "zdO1s1dlxnM",
    "tytul": "Jak zamykam miesiąc księgowy w 15 minut na JDG? Agent AI, KSeF, JPK i ZUS",
    "opis": "Pokazuję rozliczenie listopada w mojej JDG na ryczałcie. Agent AI pobiera faktury z KSeF, liczy ryczałt i przygotowuje JPK_V7M oraz ZUS DRA. Sam sprawdzam dokumenty, podpisuję je, wysyłam i robię przelewy.",
    "miniatura": "/img/wideo/rozliczenie-miesiaca.webp",
    "czas": f"PT{MINUTY}M{SEKUNDY}S",
    "link": f"Obejrzyj rozliczenie miesiąca ({CZAS_FILMU})",
    "strona": "/realizacje",
    "data": "2026-12-17",
    "poziomy": True,
    "podpis": "Zamazałem dane wrażliwe. Kwoty sprzedaży i podatków w rozmowie z agentem są przykładowe. Film nie jest poradą podatkową.",
}

# Początki fragmentów według polskich napisów do filmu.
ROZDZIALY = [
    (28, "Co rozliczam w swojej JDG"),
    (83, "Polecenie „rozlicz listopad”"),
    (112, "Faktury z KSeF i dostęp do odczytu"),
    (139, "PDF-y, paragony i raporty z kasy"),
    (181, "Kiedy agent pyta mnie o decyzję"),
    (208, "Kontrola JPK i deklaracja ZUS DRA"),
    (235, "Kwoty i terminy przelewów"),
    (267, "Podpis, wysyłka JPK i UPO"),
    (290, "Wysyłka deklaracji w eZUS"),
]

STYLE_FILMU = '<link rel="stylesheet" href="/film.css?v=1">\n'
SKRYPT_FILMU = '<script src="/wideo-ai.js?v=1" defer></script>'


def youtube(w):
    return f"https://www.youtube.com/watch?v={w['yt']}" if w.get("poziomy") else f"https://www.youtube.com/shorts/{w['yt']}"


def schema_filmu(w, sciezka):
    return {
        "@type": "VideoObject",
        "@id": f"{DOMENA}{sciezka}#wideo",
        "name": w["tytul"],
        "description": w["opis"],
        "thumbnailUrl": DOMENA + w["miniatura"],
        "uploadDate": w["data"],
        "duration": w["czas"],
        "embedUrl": f"https://www.youtube-nocookie.com/embed/{w['yt']}",
        "url": youtube(w),
        "inLanguage": "pl-PL",
    }


def odtwarzacz(w, glowny=False):
    poziomy = w.get("poziomy")
    format_css = "is-wide" if poziomy else "is-vertical"
    szer, wys = (1280, 720) if poziomy else (540, 960)
    ladowanie = 'fetchpriority="high"' if glowny else 'loading="lazy"'
    tytul = esc(w["tytul"])
    podpis = w["podpis"]
    if poziomy:
        linki = f'<a href="{youtube(w)}" target="_blank" rel="noopener">Otwórz na YouTube ↗</a>'
        if glowny:
            linki += '<a href="https://www.youtube.com/@jsoft-ai" target="_blank" rel="noopener">Kanał J-SOFT · AI w praktyce ↗</a>'
        elif w.get("strona"):
            linki += f'<a href="{w["strona"]}">Zobacz rozdziały filmu →</a>'
        podpis = f'<span class="film-links">{linki}</span>{podpis}'
    return f"""<figure class="svc-video">
<div class="video-frame {format_css}">
<img src="{w["miniatura"]}" width="{szer}" height="{wys}" alt="Kadr z filmu: {tytul}" {ladowanie}>
<button class="video-play" type="button" data-yt="{w["yt"]}" aria-label="Odtwórz film: {tytul}"><span aria-hidden="true">▶</span></button>
</div>
<figcaption>{podpis}</figcaption>
</figure>"""


def wpis_wideo():
    film = schema_filmu(ROZLICZENIE, ROZLICZENIE["strona"])
    return f"""    <video:video>
      <video:thumbnail_loc>{esc(film["thumbnailUrl"])}</video:thumbnail_loc>
      <video:title>{esc(film["name"])}</video:title>
      <video:description>{esc(film["description"])}</video:description>
      <video:player_loc>{esc(film["embedUrl"])}</video:player_loc>
      <video:duration>{DLUGOSC}</video:duration>
      <video:publication_date>{film["uploadDate"]}</video:publication_date>
    </video:video>"""


def realizacje():
    w = ROZLICZENIE
    tytul = "Jak rozliczam miesiąc w JDG z agentem AI | J-SOFT"
    opis = "W 10–15 minut zamykam miesiąc w swojej firmie. Na filmie pokazuję faktury z KSeF, kontrolę JPK_V7M, wysyłkę ZUS DRA i to, co sprawdzam sam."
    film = schema_filmu(w, w["strona"])
    strona = {
        "@type": "WebPage", "@id": DOMENA + "/realizacje#strona",
        "url": DOMENA + "/realizacje", "name": tytul, "description": opis,
        "inLanguage": "pl-PL", "dateModified": w["data"],
        "author": {"@type": "Person", "@id": OSOBA_ID, "name": "Jakub Drapała"},
        "mainEntity": {"@id": film["@id"]},
    }
    schema = {"@context": "https://schema.org", "@graph": [strona, film]}
    rozdzialy = "\n".join(
        f'<li><a href="{youtube(w)}&amp;t={s}s"><span>{s // 60}:{s % 60:02}</span>{esc(nazwa)}</a></li>'
        for s, nazwa in ROZDZIALY)
    return f"""<!DOCTYPE html>
<html lang="pl">
{head(tytul, opis, "/realizacje", schema, dodatki=STYLE_FILMU, obraz=w["miniatura"], alt=w["tytul"])}
<body>
<a class="skip-link" href="#main-content">Przejdź do treści</a>
{nawigacja(cta_href="/kontakt?temat=ksef", cta_tekst="Porozmawiajmy o fakturach")}
<main id="main-content">
<article class="film-page">
<header>
  <div class="section-eyebrow">Realizacje · AI w praktyce</div>
  <h1 class="section-title-serif">Jak zamykam miesiąc w JDG <em>w 15 minut?</em></h1>
  <p>Pokazuję, jak rozliczyłem listopad w swojej firmie. Agent AI przygotował dokumenty, a ja sprawdziłem kwoty, podpisałem deklaracje i zrobiłem przelewy.</p>
</header>
<div class="film-layout">
{odtwarzacz(w, glowny=True)}
<section class="film-chapters">
  <h2>Rozdziały na YouTube ↗ <span>{CZAS_FILMU}</span></h2>
  <ol>
{rozdzialy}
  </ol>
</section>
</div>
<section class="film-story">
  <div>
    <div class="section-eyebrow">Moja firma · ryczałt i VAT</div>
    <h2 class="section-title-serif">Co robi agent, <em>a co robię sam?</em></h2>
  </div>
  <div>
    <p>Wpisuję „rozlicz listopad”. Agent czyta spisane wcześniej zasady i pobiera faktury z KSeF. Ma dostęp tylko do odczytu. Zdjęcia paragonów i pliki PDF dodaję osobno.</p>
    <p>W listopadzie trafiła się faktura z nowego serwisu opon. Agent zapytał mnie, jak ją rozliczyć. Odpowiedź zapisał na kolejny miesiąc.</p>
    <p>Agent uzupełnia ewidencję przychodów, liczy ryczałt, sprawdza strukturę JPK_V7M i przygotowuje ZUS DRA. Dostaję też listę kwot, rachunków i terminów. Tylko ja mogę podpisać i wysłać dokumenty. Całość zajęła mi 10–15 minut.</p>
    <a class="section-link" href="/ksef">Jak mogę pomóc przy fakturach z KSeF <span aria-hidden="true">→</span></a>
  </div>
</section>
</article>
<div class="cta-section">
  <div><h2 class="cta-title">Co zajmuje Ci najwięcej czasu<br><em>przy rozliczaniu miesiąca?</em></h2>
  <p class="cta-sub">Opisz, skąd zbierasz faktury i co robisz z nimi ręcznie. Podpowiem, od którego kroku warto zacząć. Na początek wystarczy opis bez danych z faktur.</p></div>
  <a href="/kontakt?temat=ksef" class="btn-gold">Opisz swój obieg faktur <span aria-hidden="true">↗</span></a>
</div>
</main>
{stopka()}
{SKRYPT_FILMU}
{BEACON}
</body>
</html>
"""
