"""Strona główna j-soft.me jako hub usług (notatka 2026-12-05, pkt 1)."""
from uklad import (TAGI_P2, BEACON, DOMENA, FIRMA_ID, OSOBA_ID, USLUGI, USLUGI_PO_SLUGU, esc, faq_html, faq_schema,
                   head, nawigacja, stopka)

from wideo import CZAS_FILMU

TITLE = "AI do dokumentów w firmie: oferty, protokoły, KSeF | J-SOFT"
DESCRIPTION = ("Programista z banku i były kosztorysant. AI do dokumentów: ofertowanie, protokoły usterek, "
               "porównanie ofert, analiza SWZ, faktury z KSeF. Dębica.")

FAQ_WSPOLPRACA = [
    ("Ile to kosztuje?", "Pierwsza rozmowa jest bezpłatna. Po opisie pracy albo rozmowie przygotowuję zakres i propozycję ze stałą ceną. Cenę wdrożenia, stałej obsługi albo jednorazowego zestawienia ustalam przed startem. Zasadę wyceny każdej usługi opisuję na jej stronie."),
    ("Czy muszę mieć gotową specyfikację?", "Nie. Wystarczy kilka zdań o tym, jak ta praca wygląda dziś, i kilka przykładowych dokumentów: zapytań, protokołów, ofert albo faktur. Można je też pokazać na wspólnym ekranie, bez przekazywania plików."),
    ("Jak szybko zobaczę efekty?", "Zaczynam od małego zakresu, który daje wynik: jednego typu dokumentu, jednego obiektu albo jednego miesiąca. Przed startem ustalamy wynik i termin. Po pierwszej próbie widać, czy warto iść dalej."),
    ("Nie wiem, czy da się to zautomatyzować. Co wtedy?", "Na pierwszej rozmowie sprawdzam, czy problem leży w ustawieniach programu, w procesie czy w powtarzalnej pracy. Jeśli wystarczy zmiana ustawień, mówię to od razu i na tym kończymy."),
    ("Czym różni się stała obsługa od zatrudnienia kogoś na etat?", "Przy stałej obsłudze płacisz za wykonaną pracę w ustalonym zakresie, bez rekrutacji, urlopów i organizowania zastępstw. Wynik dostajesz do sprawdzenia i decyzji. Nie księguję i nie zastępuję biura rachunkowego."),
]

FAQ_AI = [
    ("Czym różni się ChatGPT od AI wdrożonego w firmie?", "ChatGPT to ogólny asystent: odpowiada na pytania, ale nie zna Twojej firmy i nie wykona pracy w Twoich systemach. AI wdrożone w firmie jest podłączone do Waszych dokumentów i narzędzi (skrzynki, faktur, cennika) i wykonuje konkretne, powtarzalne zadania według ustalonych zasad."),
    ("Do czego mała firma może realnie wykorzystać AI?", "Najczęściej tam, gdzie ktoś ręcznie czyta i przepisuje: zapytania ofertowe z załącznikami, zdjęcia i notatki z obchodu, oferty wykonawców w różnych formatach, dokumentacja przetargowa, faktury. Dobre wdrożenie zaczyna się od jednego wąskiego zadania, które zabiera najwięcej czasu."),
    ("Czy AI może samo wysyłać oferty albo odpisywać klientom?", "Może, ale nie powinno robić tego bez nadzoru. Sprawdzony model to człowiek w pętli: AI przygotowuje szkic oferty, protokołu czy odpowiedzi, a człowiek go przegląda i wysyła. Jeden błąd w ilości, cenie albo NIP-ie kosztuje więcej niż czas zaoszczędzony na pisaniu."),
    ("Czy nasze dane są bezpieczne, gdy firma korzysta z AI?", "To zależy od sposobu wdrożenia i dlatego ustalamy go na początku. Biznesowe usługi AI, w przeciwieństwie do darmowych czatów, mają umowy, które wykluczają trenowanie modeli na Waszych danych. Można też ograniczyć, co w ogóle trafia do AI: dane wrażliwe da się pominąć albo zanonimizować."),
    ("Co to jest agent AI?", "Program, który nie tylko odpowiada na pytania, ale wykonuje zadania w kilku krokach: sprawdza skrzynkę, odczytuje załącznik, zagląda do cennika i przygotowuje dokument. Ty ustalasz zasady i granice, agent pokazuje wynik do akceptacji."),
    ("Co to jest RAG i po co AI dostęp do naszych dokumentów?", "RAG (Retrieval-Augmented Generation) to technika, w której AI przed odpowiedzią wyszukuje informacje w Waszych dokumentach i odpowiada na ich podstawie, ze wskazaniem źródła. To podstawa <a href=\"/baza-wiedzy-ai\">firmowej bazy wiedzy</a>."),
]


def _karta(slug, tag):
    s, n, o, g, p = USLUGI_PO_SLUGU[slug]
    return (f'<a class="hub-card" href="/{s}"><span class="hub-card-tag">{esc(tag)}</span>'
            f'<h3>{esc(n)}</h3><p>{esc(o)}.</p><span class="hub-card-more">Zobacz szczegóły ↗</span></a>')


def schema():
    firma = {
        "@type": ["ProfessionalService", "LocalBusiness"],
        "@id": FIRMA_ID,
        "name": "J-SOFT Jakub Drapała",
        "description": "AI do dokumentów w firmie: ofertowanie, protokoły usterek, porównanie ofert wykonawców, analiza SWZ, kosztorysy, faktury z KSeF i rozrachunki.",
        "url": DOMENA + "/",
        "logo": {"@type": "ImageObject", "url": f"{DOMENA}/j-soft-gradient.jpeg", "width": 1024, "height": 1024},
        "image": f"{DOMENA}/j-soft-gradient.jpeg",
        "telephone": "+48881087928",
        "email": "jakubdrapala@gmail.com",
        "address": {"@type": "PostalAddress", "addressLocality": "Dębica",
                    "addressRegion": "podkarpackie", "addressCountry": "PL"},
        "areaServed": [{"@type": "Country", "name": "Polska"},
                       {"@type": "AdministrativeArea", "name": "województwo podkarpackie"},
                       {"@type": "AdministrativeArea", "name": "województwo małopolskie"}],
        "founder": {"@type": "Person", "@id": OSOBA_ID, "name": "Jakub Drapała", "url": f"{DOMENA}/o-mnie"},
        "priceRange": "$$",
        "hasOfferCatalog": {
            "@type": "OfferCatalog",
            "name": "Usługi J-SOFT",
            "itemListElement": [
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": n, "url": f"{DOMENA}/{s}"}}
                for s, n, o, g, p in USLUGI],
        },
    }
    witryna = {"@type": "WebSite", "@id": f"{DOMENA}/#witryna", "url": DOMENA + "/", "name": "J-SOFT",
               "inLanguage": "pl-PL", "publisher": {"@id": FIRMA_ID}}
    return {"@context": "https://schema.org",
            "@graph": [firma, witryna, faq_schema(FAQ_WSPOLPRACA + FAQ_AI)]}


HERO_ASSETS = """<link rel="stylesheet" href="/hero.css?v=1">
<script src="/hero.js?v=1" defer></script>
"""


def strona_glowna():
    p1 = "\n".join(_karta(s, t) for s, t in [
        ("asystent-ai-z-telefonu", "Budowa · warsztat · trasa · u klienta"),
        ("ofertowanie", "Budownictwo · instalacje · produkcja"),
        ("protokol-usterek", "Przykład zadania dla agenta AI"),
        ("porownanie-ofert-wykonawcow", "GW · inwestorzy · wspólnoty")])
    p2 = "\n".join(_karta(s, TAGI_P2[s]) for s in TAGI_P2)
    p3 = "\n".join(f'<li><a href="/{s}">{esc(n)}<span>{esc(o)}</span></a></li>'
                   for s, n, o, g, p in USLUGI if p == 3)

    return f"""<!DOCTYPE html>
<html lang="pl">
{head(TITLE, DESCRIPTION, "/", schema(), dodatki=HERO_ASSETS)}
<body class="home-page">

<a class="skip-link" href="#main-content">Przejdź do treści</a>

{nawigacja("")}

<main id="main-content">
<section class="hero" aria-labelledby="hero-title">
  <div class="hero-left">
    <div class="hero-tag">Automatyzacja dokumentów dla firm</div>
    <h1 id="hero-title">Mniej przepisywania.<br><em>Więcej czasu na firmę.</em></h1>
    <p class="hero-desc">Ze zdjęć z budowy powstaje protokół, z maila klienta szkic oferty, a z wyciągu bankowego lista wpłat do rozliczenia. Wdrażam te rozwiązania na Waszych szablonach i regułach. Wy zatwierdzacie wynik.</p>
    <p class="hero-proof">Jestem Jakub Drapała. Programuję systemy płatności w banku. Wcześniej przez 3,5 roku pracowałem jako kosztorysant u generalnego wykonawcy.</p>
    <div class="hero-buttons">
      <a href="#przyklady" class="btn-gold">Zobacz przykłady <span aria-hidden="true">↓</span></a>
      <a href="/kontakt?temat=konsultacja" class="btn-outline">Umów bezpłatne 30 minut <span aria-hidden="true">↗</span></a>
    </div>
    <div class="hero-bar">
      <div class="hero-bar-item">Odpowiadam w 1–2 dni robocze</div>
      <div class="hero-bar-item">Stała cena przed startem</div>
      <div class="hero-bar-item">Zdalnie w całej Polsce</div>
    </div>
  </div>
  <div class="hero-right">
    <div class="show" role="group" aria-label="Demonstracja tworzenia protokołu ze zdjęć z obchodu">
    <div class="intro">Automatyzacja w praktyce</div>
    <h2>Od zdjęć do protokołu usterek</h2>
    <p class="example-context"><strong>To tylko przykład.</strong> Podobny system możemy zbudować dla innych dokumentów z Twojej branży.</p>
    <div class="steps" aria-label="Wybierz etap animacji">
    <button>1. Wysyłasz zdjęcia</button><button>2. AI tworzy pliki</button><button>3. Sprawdzasz</button>
    </div>
    <p id="caption"></p>
    <div class="stage">
    <div class="phone">
    <div class="screen">
    <div class="status">10:33 <i></i><svg width="35" height="10" viewBox="0 0 35 10" fill="currentColor"><path d="M0 9V6h2v3zm4 0V4h2v5zm4 0V2h2v7zm4 0V0h2v9z"/><rect x="19" y="1" width="14" height="8" rx="2" fill="none" stroke="currentColor"/><rect x="21" y="3" width="10" height="4" rx="1"/></svg></div>
    <div class="chat"><span>‹</span><b>J</b><div>Asystent AI<small>● &nbsp;online</small></div></div>
    <div class="thread">
    <div class="start">Zaczynamy obchód.<br>Wyślij zdjęcia z opisem.</div>
    <div class="album"><img src="/img/usterki/cokol.jpg" alt="Cokół schodów"><img src="/img/usterki/posadzka.jpg" alt="Poziomica na posadzce"><img src="/img/usterki/rysa.jpg" alt="Rysa na ścianie"></div>
    <div class="end">Koniec obchodu <span>✓✓</span></div>
    <div class="waiting">Tworzę pliki<span>•••</span></div>
    <div class="done">Pliki gotowe ✓</div>
    </div>
    <div class="send">＋ <span>Wiadomość</span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="9" y="2" width="6" height="13" rx="3"/><path d="M5 10a7 7 0 0 0 14 0M12 17v5"/></svg></div>
    </div></div>
    <div class="notes">
    <div class="label">ZDJĘCIA Z OBCHODU</div>
    <div class="note"><img src="/img/usterki/cokol.jpg" alt=""><div><small>01 &nbsp; KLATKA SCHODOWA</small>Odstający cokół<span class="added">✓ Dodano do protokołu</span></div></div>
    <div class="note"><img src="/img/usterki/posadzka.jpg" alt=""><div><small>02 &nbsp; KORYTARZ</small>Nierówna posadzka<span class="added">✓ Dodano do protokołu</span></div></div>
    <div class="note"><img src="/img/usterki/rysa.jpg" alt=""><div><small>03 &nbsp; PODDASZE</small>Rysa na ścianie<span class="added">✓ Dodano do protokołu</span></div></div>
    <div class="load"><div></div>Przygotowuję PDF i Excel</div>
    </div>
    <div class="report">
    <a class="paper" href="/przyklady/protokol.pdf?v=2" target="_blank" rel="noopener"><img src="/img/usterki/protokol.webp" alt="Otwórz protokół Murtal ze zdjęciami w PDF"></a>
    <a class="excel" href="/przyklady/usterki.xlsx?v=2"><b>X</b><div>Lista usterek.xlsx<small>Wersja do edycji</small></div><span>↓</span></a>
    <div class="time"><b>✓</b><div><strong>22 s</strong><small>od ostatniej wiadomości<br>w tym teście</small></div></div>
    </div>
    </div>
    <div class="player"><button id="pause" aria-label="Wstrzymaj animację">Ⅱ</button><button id="repeat" aria-label="Odtwórz od początku">↻</button><div class="meter"><div></div></div><a href="https://www.youtube.com/watch?v=BtB5dpkvzVk" target="_blank" rel="noopener"><svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path fill="currentColor" d="M2 1L11 6 2 11Z"/></svg> Zobacz cały proces na filmie (3:45)</a></div>
    </div>
  </div>
</section>

<section class="samples" id="przyklady" aria-labelledby="sample-title">
  <div class="section-eyebrow">Przykłady na fikcyjnych danych</div>
  <h2 class="section-title-serif" id="sample-title">Co dostaniesz <em>do sprawdzenia?</em></h2>
  <div class="sample-list">
    <article>
      <h3>Protokół z obchodu</h3>
      <p>Trzy zdjęcia z telefonu, jeden protokół i osobne listy prac dla stolarzy, posadzkarzy i tynkarzy.</p>
      <a href="/protokol-usterek#jak-to-dziala">Obejrzyj demo · 1:49 ↗</a>
      <a href="/przyklady/protokol.pdf?v=2">Protokół ze zdjęciami (PDF)</a>
      <a href="/protokol-usterek#dokumenty">Excel, Word i PDF-y dla ekip</a>
    </article>
    <article>
      <h3>Kontrola pliku z ERP</h3>
      <p>Dwa przelewy, 50 zł różnicy w sumie kontrolnej. Sprawdź, co poprawić przed importem do banku.</p>
      <a href="/formaty-bankowe-iso-20022#jak-to-dziala">Sprawdź zakres przeglądu ↗</a>
      <a href="/przyklady/iso-20022.pdf">Otwórz raport PDF</a>
    </article>
    <article>
      <h3>Firmowa baza wiedzy AI</h3>
      <p>Kto zatwierdza rabat? Sprawdź odpowiedź w procedurze i zobacz, co się dzieje, gdy brakuje danych.</p>
      <a href="/baza-wiedzy-ai#demo-bazy">Wybierz pytanie ↗</a>
    </article>
  </div>
  <p class="sample-note">Na początek możemy przetestować jeden proces. Przed startem ustalamy zakres, termin i stałą cenę. <a href="/kontakt?temat=pilotaz">Zapytaj o pilotaż ↗</a></p>
</section>

<section class="credentials-section" aria-label="Doświadczenie i zasady współpracy">
  <div class="credentials">
    <div class="cred-item"><div class="cred-num">7 lat</div><div class="cred-text"><strong>Programowania dla finansów</strong><span>Od 2021 systemy płatności w banku</span></div></div>
    <div class="cred-item"><div class="cred-num">3,5</div><div class="cred-text"><strong>Roku jako kosztorysant</strong><span>U generalnego wykonawcy</span></div></div>
    <div class="cred-item"><div class="cred-num">1:1</div><div class="cred-text"><strong>Bez pośredników</strong><span>Bezpośrednia współpraca ze mną</span></div></div>
    <div class="cred-item"><div class="cred-num cred-word">KSeF</div><div class="cred-text"><strong>Na własnej firmie</strong><span>Własna księgowość z KSeF</span></div></div>
  </div>
</section>

<section class="problems-section" aria-labelledby="problems-title">
  <div class="section-header"><div><div class="section-eyebrow">Brzmi znajomo?</div><h2 class="section-title-serif" id="problems-title">Praca, którą da się<br><em>zdjąć z ludzi.</em></h2></div></div>
  <div class="problems-grid">
    <div class="problem-card"><div class="problem-quote" aria-hidden="true">“</div><div class="problem-text">Zapytania ofertowe czekają w skrzynce, bo nie ma kto przeczytać załączników i policzyć materiału.</div></div>
    <div class="problem-card"><div class="problem-quote" aria-hidden="true">“</div><div class="problem-text">Po obchodzie ktoś wieczorem przepisuje usterki ze zdjęć do Excela i rozsyła je podwykonawcom.</div></div>
    <div class="problem-card"><div class="problem-quote" aria-hidden="true">“</div><div class="problem-text">Trzy oferty wykonawców w trzech formatach, a porównanie powstaje ręcznie w arkuszu.</div></div>
    <div class="problem-card"><div class="problem-quote" aria-hidden="true">“</div><div class="problem-text">Faktury z KSeF trzeba przypisać do zleceń i oddziałów, zanim ktokolwiek je zatwierdzi.</div></div>
  </div>
</section>

<section class="services-section" id="uslugi" aria-labelledby="services-title">
  <div class="section-header">
    <div><div class="section-eyebrow">Usługi</div><h2 class="section-title-serif" id="services-title">Co mogę<br><em>od Ciebie przejąć.</em></h2></div>
    <a class="section-link" href="/uslugi">Wszystkie usługi <span aria-hidden="true">↗</span></a>
  </div>
  <div class="hub-group">
    <div class="hub-grid hub-grid-4">
{p1}
    </div>
  </div>
  <div class="hub-group">
    <h3 class="hub-group-title">Przetargi, kosztorysy, faktury, płatności i wiedza firmy</h3>
    <div class="hub-grid">
{p2}
    </div>
  </div>
  <div class="hub-group">
    <h3 class="hub-group-title">Poza tym</h3>
    <ul class="hub-mini">
{p3}
    </ul>
  </div>
  <div class="cooperation-note" style="margin-top: 40px;"><strong>Szkolenia z AI</strong><p>Dla zespołów i zarządu: AI w codziennej pracy na dokumentach, agenci, którzy sami klikają w przeglądarce, i warsztat, od czego zacząć. Online albo na miejscu w firmie. <a href="/szkolenia-ai" style="color: var(--gold); font-weight: 600;">Zobacz program szkoleń ↗</a></p></div>
  <div class="cooperation-note" style="margin-top: 18px;"><strong>Piosenki na zamówienie</strong><p>O firmie, o produkcie albo na okazję, z klipem: mój tekst, muzyka z AI, generowane memy i animacje oraz Wasze zdjęcia i nagrania. <a href="/wideo-ai" style="color: var(--gold); font-weight: 600;">Zobacz przykłady i ceny ↗</a></p></div>
</section>

<section class="process-section" aria-labelledby="process-title">
  <div class="section-header section-header-centered"><div><div class="section-eyebrow">Proces</div><h2 class="section-title-serif" id="process-title">Jak wygląda <em>współpraca</em></h2><p class="section-intro">Na początek wystarczy opis pracy. Nie trzeba przygotowywać specyfikacji.</p></div></div>
  <div class="process-grid">
    <div class="process-step"><div class="process-num">01</div><div class="process-name">Krótki opis albo 30 minut na ekranie</div><div class="process-desc">Kilka zdań o obecnej pracy albo kilka przykładowych dokumentów pokazanych na wspólnym ekranie.</div><p class="process-more">Pierwsza rozmowa jest bezpłatna. Wystarczy opis w stylu „zapytania czekają tydzień, bo jedna osoba liczy wszystkie oferty”. Resztę pytań zadam ja.</p></div>
    <div class="process-step"><div class="process-num">02</div><div class="process-name">Ocena problemu</div><div class="process-desc">Sprawdzam, czy problem leży w ustawieniach programu, w procesie czy w pracy, którą warto zautomatyzować.</div><p class="process-more">Jeśli wystarczy zmiana ustawień, mówię to od razu i na tym kończymy.</p></div>
    <div class="process-step"><div class="process-num">03</div><div class="process-name">Propozycja ze stałą ceną</div><div class="process-desc">Przygotowuję zakres pracy, oczekiwany wynik i stałą cenę. Decyzja o starcie należy do firmy.</div><p class="process-more">Zaczynam od najmniejszego zakresu, który daje wynik: jednego typu dokumentu, jednego obiektu albo jednego miesiąca.</p></div>
    <div class="process-step"><div class="process-num">04</div><div class="process-name">Wdrożenie albo stała obsługa</div><div class="process-desc">Ustawiam automat w firmie albo co miesiąc przygotowuję wynik do sprawdzenia.</div><p class="process-more">Akceptacja zostaje po stronie firmy. AI przygotowuje, człowiek decyduje.</p></div>
  </div>
</section>

<section class="audience-section" aria-labelledby="audience-title">
  <div class="audience-grid">
    <div><div class="section-eyebrow">Dla kogo</div><h2 class="section-title-serif" id="audience-title">Firmy, w których dokumenty<br><em>czekają na jedną osobę.</em></h2><p class="scope-note">Nie mam uprawnień budowlanych, nie prowadzę ksiąg i nie doradzam podatkowo. Przygotowuję dokumenty i zestawienia do sprawdzenia i decyzji.</p></div>
    <ul class="audience-list">
      <li>Firmy budowlane, instalacyjne i produkcyjne, które odpowiadają na zapytania ofertowe i startują w przetargach.</li>
      <li>Generalni wykonawcy i kierownicy budów, którzy prowadzą odbiory i rozliczają podwykonawców.</li>
      <li>Inwestorzy i zarządcy wspólnot, którzy wybierają wykonawcę spośród kilku ofert.</li>
      <li>Firmy z księgowością w biurze, które same opisują faktury z KSeF i rozliczają wpłaty.</li>
    </ul>
  </div>
</section>

<section class="about-section" aria-labelledby="about-title">
  <div>
    <div class="section-eyebrow">O mnie</div>
    <h2 class="section-title-serif about-title" id="about-title">Programista z banku.<br><em>Kosztorysant z budowy.</em></h2>
    <p class="about-quote">Od 2021 programuję systemy płatności w jednym z pięciu największych banków w Polsce: przelewy, zwroty i rozliczenia międzybankowe. Wcześniej dwa lata w software house przy systemach dla banków spółdzielczych i firmy faktoringowej, a jeszcze wcześniej 3,5 roku jako kosztorysant generalnego wykonawcy.</p>
    <p class="about-body">Własną firmę prowadzę od ponad 5 lat, a od sierpnia 2026 samodzielnie prowadzę jej księgowość, łącznie z KSeF. <a href="/realizacje" style="color: var(--gold)">Zobacz, jak z agentem AI rozliczam miesiąc w 15 minut (film, {CZAS_FILMU}).</a></p>
    <a class="section-link" href="/o-mnie">Więcej o mnie <span aria-hidden="true">↗</span></a>
  </div>
  <div>
    <div class="about-photo"><div class="about-photo-frame"><picture><source srcset="/jakub-drapala.webp" type="image/webp"><img src="/jakub-drapala.jpg" alt="Jakub Drapała, założyciel J-SOFT" width="200" height="250" loading="lazy"></picture></div><div class="about-photo-caption"><div class="about-photo-name">Jakub Drapała</div><div class="about-photo-role">Założyciel J-SOFT · Dębica</div></div></div>
    <div class="trust-grid">
      <div class="trust-item"><div class="trust-num">7 lat</div><div class="trust-label">programowania dla sektora finansowego</div></div>
      <div class="trust-item"><div class="trust-num">3,5 roku</div><div class="trust-label">pracy jako kosztorysant generalnego wykonawcy</div></div>
      <div class="trust-item"><div class="trust-num">30 min</div><div class="trust-label">pierwsza rozmowa bezpłatnie, bez plików</div></div>
      <div class="trust-item"><div class="trust-num">1:1</div><div class="trust-label">bezpośrednia współpraca ze mną</div></div>
    </div>
  </div>
</section>

<section class="faq-section" aria-labelledby="faq-title">
  <div class="section-header"><div><div class="section-eyebrow">FAQ</div><h2 class="section-title-serif" id="faq-title">Warto wiedzieć<br><em>przed współpracą.</em></h2></div></div>
  <div class="faq-groups">
    <div class="faq-group">
      <h3 class="faq-group-title">Współpraca</h3>
{faq_html(FAQ_WSPOLPRACA)}
    </div>
    <div class="faq-group">
      <h3 class="faq-group-title">AI po ludzku</h3>
{faq_html(FAQ_AI)}
    </div>
  </div>
  <p class="section-intro" style="margin-top: 30px;">Pytania o KSeF są przy <a href="/ksef" style="color: var(--gold);">fakturach z KSeF</a>, a o MT940, camt.053 i ISO 20022 w <a href="/formaty-bankowe-iso-20022" style="color: var(--gold);">poradniku o formatach bankowych</a>.</p>
</section>

<div class="cta-section">
  <div>
    <h2 class="cta-title">Opisz problem —<br>wrócę z <em>propozycją.</em></h2>
    <div class="cta-sub">Nie musisz wiedzieć, jakie rozwiązanie wybrać. Wystarczy, że opiszesz, jak ta praca wygląda dziś.</div>
  </div>
  <a href="/kontakt" class="btn-gold">Opisz, jak to wygląda u Ciebie <span class="arr" aria-hidden="true">↗</span></a>
</div>

</main>

{stopka()}

{BEACON}
</body>
</html>
"""
