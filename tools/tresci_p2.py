"""Treści podstron P2: analiza SWZ, kosztorysy, KSeF, poradnik ISO 20022."""

from wideo import ROZLICZENIE

ANALIZA_SWZ = {
    "slug": "analiza-swz",
    "title": "Analiza SWZ: streszczenie przetargu i ryzyka | J-SOFT",
    "description": "Streszczenie SWZ na jedną stronę: przedmiot zamówienia, lista dokumentów, terminy, kryteria, kary i ryzyka umowne z odwołaniem do punktów SWZ.",
    "eyebrow": "Przetargi",
    "h1": "Analiza SWZ<br><em>przed decyzją o starcie.</em>",
    "hero": "Streszczenie dokumentacji przetargowej, lista dokumentów, terminy i ryzyka umowne. Zanim ktoś spędzi kilka dni nad ofertą.",
    "service_type": "Analiza dokumentacji przetargowej (SWZ)",
    "answer": "Analiza SWZ to streszczenie dokumentacji przetargowej na jedną, dwie strony: co jest przedmiotem zamówienia, jakie dokumenty trzeba złożyć, jakie są terminy i kryteria oceny, jakie kary i ryzyka zawiera wzór umowy. Każdy punkt ma odwołanie do konkretnego miejsca w SWZ. Pomaga zdecydować, czy startować w przetargu, zanim ktoś poświęci kilka dni na ofertę. Usługa jest dla działów przetargów i małych firm budowlanych.",
    "facts": [
        ("Dla kogo", "Działy przetargów, małe i średnie firmy budowlane"),
        ("Na wejściu", "Link do postępowania albo SWZ z załącznikami"),
        ("Na wyjściu", "Streszczenie, lista dokumentów, terminy, ryzyka, pytania do zamawiającego"),
        ("Cena", "Stała za analizę, ustalana przed startem"),
    ],
    "sections": [
        ("Co jest w analizie SWZ?", """
<ul>
<li><strong>Przedmiot i zakres</strong> zamówienia w kilku zdaniach, z podziałem na części, jeśli są.</li>
<li><strong>Warunki udziału</strong>: wymagane doświadczenie, osoby, sytuacja finansowa.</li>
<li><strong>Lista dokumentów</strong> do złożenia z ofertą i na wezwanie, z numerem załącznika.</li>
<li><strong>Terminy</strong>: składanie ofert, pytania do zamawiającego, wadium, termin realizacji.</li>
<li><strong>Kryteria oceny</strong> i ich wagi.</li>
<li><strong>Ryzyka we wzorze umowy</strong>: kary umowne i ich limit, gwarancja, terminy płatności, waloryzacja, sposób rozliczenia (ryczałt czy kosztorys).</li>
<li><strong>Niejasności</strong> zapisane jako gotowe pytania do zamawiającego.</li>
</ul>"""),
        ("Dlaczego warto sprawdzić przedmiar w przetargu?", """
<p>Bo braki i błędy w przedmiarze stają się Waszym problemem po podpisaniu umowy, szczególnie przy wynagrodzeniu ryczałtowym. Przy analizie mogę porównać przedmiar z opisem przedmiotu zamówienia i projektem: wskazać pozycje bez pokrycia w dokumentacji, pominięcia i ilości do sprawdzenia. To osobna praca, opisana przy <a href="/kosztorysy">kontroli kosztorysów i przedmiarów</a>.</p>"""),
        ("Jakie ryzyka umowne wychodzą przy porównaniu umów?", """
<p>Najczęściej różnice w karach umownych i ich limitach, w okresie gwarancji, w terminach płatności i w waloryzacji. W przykładzie przygotowanym do prezentacji (wzór umowy z publicznego przetargu i krótka umowa podwykonawcza na to samo zadanie) zestawienie wykazało 16 rozbieżności, m.in. kary 0,2% wobec 0,1% za dzień, gwarancję 60 wobec 24 miesięcy i termin płatności dla podwykonawcy dłuższy niż dopuszczał wzór umowy głównej. Każda rozbieżność ma cytat paragrafu. Ocena prawna należy do prawnika.</p>"""),
        ("Skąd biorę przetargi?", """
<p>Analizuję postępowanie, które wskażecie. Mogę też regularnie przeglądać nowe ogłoszenia z Biuletynu Zamówień Publicznych i TED dla Waszego regionu i branży i przesyłać krótką listę tych, które warto przeczytać. Taki skan ogłoszeń mam już zbudowany. Zakres i częstotliwość ustalamy na początku.</p>"""),
        ("Kto przygotowuje analizę?", """
<p>Ja. Przez 3,5 roku jako kosztorysant generalnego wykonawcy brałem udział w przetargach, przygotowywałem przedmiary i kosztorysy ofertowe. AI pomaga mi przeczytać kilkaset stron dokumentacji i niczego nie pominąć, ale wnioski sprawdzam sam. <a href="/o-mnie">Więcej o mnie</a>.</p>"""),
    ],
    "nie": [
        "Nie składam ofert w Waszym imieniu i nie podpisuję dokumentów.",
        "Nie udzielam porad prawnych i nie piszę odwołań do KIO. Ryzyka umowne to lista do sprawdzenia przez prawnika.",
        "Nie gwarantuję wygranej ani opłacalności kontraktu. Decyzja o starcie jest Wasza.",
        "Nie rozstrzygam niejasności w SWZ. Zamieniam je w pytania do zamawiającego.",
    ],
    "kroki": [
        ("Link do postępowania", "Wskazujecie przetarg i termin, na kiedy potrzebna jest analiza."),
        ("Wycena i termin", "Po przejrzeniu objętości dokumentacji podaję stałą cenę."),
        ("Analiza", "Streszczenie, lista dokumentów, terminy, ryzyka i pytania do zamawiającego."),
        ("Dalej, jeśli startujecie", "Kontrola przedmiaru, porównanie ofert podwykonawców, przygotowanie kalkulacji."),
    ],
    "cena": """<!-- TODO(Jakub): cena „od” za analizę SWZ i ewentualny abonament skanu przetargów -->
<p><strong>Stała cena za analizę jednego postępowania</strong>, zależna od objętości dokumentacji i tego, czy obejmuje kontrolę przedmiaru. Regularny przegląd nowych przetargów to osobna, stała kwota miesięczna.</p>""",
    "faq": [
        ("Ile trwa analiza SWZ?", "Termin ustalam przed startem, zależnie od objętości dokumentacji i daty składania ofert. Jeśli do terminu pytań do zamawiającego zostało mało czasu, zaczynam od listy pytań."),
        ("Czy analizujesz przetargi spoza budownictwa?", "Moja praktyka dotyczy robót budowlanych, więc tam analiza jest najpełniejsza. Przetargi na dostawy i usługi mogę streścić i wypisać dokumenty, ale bez oceny technicznej zakresu."),
        ("Czy to jest porada prawna?", "Nie. Wypisuję zapisy SWZ i umowy z odwołaniem do punktów i pokazuję, co może być ryzykiem. Ocenę prawną zostawiam prawnikowi."),
        ("Czy pomagasz też przy samej ofercie?", "Mogę przygotować lub sprawdzić przedmiar, porównać oferty podwykonawców i pomóc w kalkulacji. Ofertę składa i podpisuje firma."),
    ],
    "powiazane": ["kosztorysy", "porownanie-ofert-wykonawcow", "ofertowanie"],
    "blog": [],
    "cta": "Wskaż przetarg do analizy",
}

KOSZTORYSY = {
    "slug": "kosztorysy",
    "title": "Sporządzanie i kontrola kosztorysów i przedmiarów | J-SOFT",
    "description": "Kosztorys ofertowy z przedmiaru i kontrola kosztorysu lub przedmiaru względem dokumentacji: pominięcia, dublowanie, pozycje bez pokrycia, ilości.",
    "eyebrow": "Kosztorysy i przedmiary",
    "h1": "Sporządzanie i kontrola<br><em>kosztorysów i przedmiarów.</em>",
    "hero": "3,5 roku jako kosztorysant generalnego wykonawcy. Dziś z narzędziami, które pomagają niczego nie przeoczyć.",
    "service_type": "Sporządzanie i kontrola kosztorysów i przedmiarów",
    "answer": "Sporządzam kosztorysy ofertowe z przedmiaru i kontroluję cudze kosztorysy oraz przedmiary względem dokumentacji projektowej. Dostajesz zestawienie pominięć, dublujących się pozycji, pozycji bez pokrycia w projekcie i ilości do wyjaśnienia, każde z numerem pozycji i odwołaniem do rysunku lub opisu. Przez 3,5 roku byłem kosztorysantem generalnego wykonawcy przy halach, pawilonach handlowych i budynkach wielorodzinnych. Usługa jest dla generalnych wykonawców i inwestorów.",
    "facts": [
        ("Dla kogo", "Generalni wykonawcy, inwestorzy, firmy startujące w przetargach"),
        ("Na wejściu", "Przedmiar lub kosztorys i dokumentacja projektowa"),
        ("Na wyjściu", "Kosztorys albo zestawienie rozbieżności do wyjaśnienia"),
        ("Cena", "Stała, po zobaczeniu dokumentacji"),
    ],
    "sections": [
        ("Co sprawdzam w kontroli kosztorysu lub przedmiaru?", """
<ul>
<li><strong>pominięcia</strong>: roboty widoczne w projekcie, których nie ma w przedmiarze,</li>
<li><strong>dublowanie</strong>: ta sama robota w dwóch pozycjach albo w dwóch działach,</li>
<li><strong>pozycje bez pokrycia</strong> w rysunkach i opisie technicznym,</li>
<li><strong>ilości i jednostki</strong>: zgodność z dokumentacją i między pozycjami,</li>
<li><strong>sumy i działy</strong>: czy wartości się zgadzają.</li>
</ul>
<p>Wynik to zestawienie rozbieżności do wyjaśnienia z autorem dokumentacji albo z zamawiającym, przed decyzją o cenie lub podpisaniu umowy.</p>"""),
        ("Kiedy warto sprawdzić przedmiar?", """
<p>Przed złożeniem oferty, przed podpisaniem umowy z podwykonawcą i przed porównaniem ofert. Przy wynagrodzeniu ryczałtowym braki w przedmiarze zwykle obciążają wykonawcę, a przy kosztorysowym zmieniają rozliczenie po obmiarze. W obu przypadkach taniej jest je znaleźć przed podpisem niż na budowie.</p>"""),
        ("W czym pomaga AI, a co robię sam?", """
<p>AI pomaga przy pracy na dużych dokumentach: zestawia pozycje, porównuje przedmiar z opisem, sprawdza sumy i wyszukuje powtórzenia. Ilości z rysunków i ocenę, czy pozycja ma sens, robię sam. Modele AI zawodzą przy zliczaniu symboli na rysunkach, dlatego nie oferuję automatycznego generatora przedmiarów z rysunków.</p>"""),
        ("Jakie mam doświadczenie w kosztorysowaniu?", """
<p>Przez 3,5 roku (2015–2019) pracowałem jako kosztorysant generalnego wykonawcy. Przygotowywałem przedmiary oraz kosztorysy ofertowe i powykonawcze, brałem udział w przetargach, zbierałem i porównywałem oferty podwykonawców i monitorowałem koszty budowy. Obiekty: hale, pawilony handlowe, budynki wielorodzinne. Potem zostałem programistą. <a href="/o-mnie">Więcej o mnie</a>.</p>"""),
        ("Jakie dokumenty są potrzebne?", """
<ul>
<li>przedmiar lub kosztorys do sprawdzenia (PDF, Excel albo wydruk z programu kosztorysowego),</li>
<li>projekt: rysunki i opis techniczny,</li>
<li>specyfikacja techniczna wykonania i odbioru robót, jeśli jest,</li>
<li>informacja, do czego ma posłużyć wynik: oferta, umowa, porównanie.</li>
</ul>"""),
    ],
    "nie": [
        "Nie mam uprawnień budowlanych i nie podpisuję dokumentacji jako osoba uprawniona.",
        "Nie zastępuję autora dokumentacji projektowej ani kierownika budowy.",
        "Nie liczę ilości automatycznie z rysunków.",
        "Nie wykonuję obmiarów na budowie.",
    ],
    "kroki": [
        ("Opis i dokumentacja", "Co jest do sporządzenia lub sprawdzenia i do czego posłuży wynik."),
        ("Wycena", "Po zobaczeniu dokumentacji podaję stałą cenę i termin."),
        ("Kosztorys albo zestawienie", "Kosztorys lub lista rozbieżności z numerami pozycji i odwołaniami."),
        ("Wyjaśnienia", "Na życzenie omawiamy rozbieżności i przygotowuję pytania do autora dokumentacji."),
    ],
    "cena": """<!-- TODO(Jakub): cena „od” za kontrolę kosztorysu / przedmiaru -->
<p><strong>Stała cena ustalana po zobaczeniu dokumentacji.</strong> Zależy od wielkości obiektu, liczby branż i pozycji oraz od tego, czy chodzi o sporządzenie kosztorysu, czy o kontrolę gotowego.</p>""",
    "faq": [
        ("Czy pracujesz zdalnie?", "Tak. Dokumentację dostaję elektronicznie, wynik przesyłam w PDF i Excelu. Rozmowy przez telefon albo wideo."),
        ("Jak wygląda wynik kontroli?", "To arkusz z listą rozbieżności: numer pozycji, opis problemu, odwołanie do rysunku lub opisu i proponowane pytanie. Do tego krótkie podsumowanie najważniejszych różnic."),
        ("Czy sprawdzasz kosztorysy podwykonawców?", "Tak, to częsty przypadek: kosztorys podwykonawcy względem zakresu z umowy głównej. Przy kilku ofertach lepiej sprawdza się <a href=\"/porownanie-ofert-wykonawcow\">porównanie ofert</a>."),
        ("Czy przygotujesz kosztorys do przetargu?", "Tak, kosztorys ofertowy z przedmiaru zamawiającego. Ceny i narzuty ustalamy razem, bo to decyzja firmy."),
    ],
    "powiazane": ["porownanie-ofert-wykonawcow", "analiza-swz", "ofertowanie"],
    "blog": [],
    "cta": "Opisz, co trzeba sprawdzić",
}

KSEF = {
    "slug": "ksef",
    "wideo": ROZLICZENIE,
    "title": "Faktury z KSeF: opis, kontrola, korekty, przelewy | J-SOFT",
    "description": "Opisywanie faktur kosztowych z KSeF, kontrola z umową i zamówieniem, lista przelewów do akceptacji. Stała obsługa albo automat w firmie.",
    "eyebrow": "Faktury z KSeF",
    "h1": "Faktury kosztowe z KSeF:<br><em>opis, kontrola, przelewy.</em>",
    "hero": "Praca między odebraniem faktury a przekazaniem jej do biura rachunkowego. Stała obsługa z zewnątrz albo automat u Was.",
    "service_type": "Obsługa faktur kosztowych z KSeF",
    "answer": "Przejmuję albo automatyzuję pracę z fakturami kosztowymi z KSeF: opisanie faktury według Waszych reguł (zlecenie, oddział, umowa), porównanie z umową lub zamówieniem, kontrole kwot, duplikatów i rachunku przed płatnością oraz przygotowanie listy przelewów do akceptacji. Usługa jest dla firm, które księgowość mają w biurze rachunkowym, a obieg faktur prowadzą u siebie.",
    "facts": [
        ("Dla kogo", "Firmy z księgowością w biurze, które same opisują i akceptują faktury"),
        ("Na wejściu", "Faktury z KSeF (XML), umowy, zamówienia, reguły opisu"),
        ("Na wyjściu", "Opisane faktury, lista rozbieżności, lista przelewów do akceptacji"),
        ("Cena", "Stała, ustalana przed startem"),
    ],
    "sections": [
        ("Jak rozliczam miesiąc z agentem AI w swojej JDG?", """
<ol>
<li>Wpisuję „rozlicz listopad”. Agent pobiera faktury z KSeF. Dałem mu dostęp tylko do odczytu. Może też uwzględnić zdjęcia paragonów i raporty z kasy.</li>
<li>Agent liczy ryczałt, przygotowuje JPK_V7M i ZUS DRA, sprawdza strukturę pliku JPK i podaje kwoty oraz terminy przelewów.</li>
<li>Sam sprawdzam dokumenty, podpisuję je, wysyłam i robię przelewy. W mojej firmie rozliczenie listopada zajęło mi 10–15 minut.</li>
</ol>"""),
        ("Co się dzieje z fakturą kosztową od KSeF do przelewu?", """
<p>W większości firm to pięć etapów: odebranie faktury, opisanie (do czego dotyczy), akceptacja przez osobę odpowiedzialną, przygotowanie płatności i przekazanie dokumentów do biura rachunkowego. KSeF zmienia tylko pierwszy z nich. Reszta zostaje w firmie i to tę pracę mogę przejąć albo zautomatyzować.</p>"""),
        ("Co sprawdzić przed zapłaceniem faktury?", """
<p>Między innymi, czy faktura nie jest duplikatem, czy kwota zgadza się z umową lub zamówieniem, czy dane sprzedawcy są poprawne i czy rachunek jest na białej liście VAT. Szczegółowo opisałem to w artykule <a href="/blog/ksef-faktury-kosztowe-kontrole-przed-platnoscia">KSeF i faktury kosztowe: 5 kontroli przed płatnością</a>, a w <a href="/demo-ksef">interaktywnym demo</a> widać, jak takie kontrole działają na przykładowej fakturze.</p>"""),
        ("Jak skorygować fakturę w KSeF?", """
<p>Fakturą korygującą wystawioną w KSeF. Faktury przyjętej przez KSeF nie da się poprawić ani usunąć, więc sprzedawca wystawia nową e-fakturę typu korygującego (w strukturze to rodzaj „KOR”) i wskazuje w niej fakturę pierwotną: jej numer, datę i numer KSeF. Jeśli faktura pierwotna powstała poza KSeF, korekta to zaznacza. Krok po kroku:</p>
<ol>
<li>Ustal, czego dotyczy błąd: kwoty, stawki, ilości, danych nabywcy czy całej faktury.</li>
<li>W programie do fakturowania wybierz korektę do faktury pierwotnej, tak żeby dane faktury korygowanej (w tym numer KSeF) uzupełniły się same.</li>
<li>Wpisz stan przed korektą i po korekcie albo różnice, zgodnie z tym, jak program prezentuje korektę, oraz przyczynę korekty.</li>
<li>Wyślij korektę do KSeF i sprawdź, czy dostała własny numer KSeF.</li>
</ol>
<p>Przy fakturach kosztowych ważne jest to, co dzieje się po odebraniu korekty: musi trafić do tej samej sprawy co faktura pierwotna, zanim ktoś zapłaci pełną kwotę. Opisałem to w artykule <a href="/blog/ksef-faktury-korygujace-kontrola-procesu">KSeF i faktury korygujące: jak opanować wyjątki w procesie</a>. Szczegółowe zasady wystawiania korekt są w materiałach Ministerstwa Finansów na <a href="https://ksef.podatki.gov.pl/">ksef.podatki.gov.pl</a>.</p>"""),
        ("Jak wygląda automatyczna kontrola faktury?", """
<p>Jak w <a href="/demo-ksef">interaktywnym demo kontroli faktury</a>: przykładowa faktura (fikcyjne dane) przechodzi kolejno przez pięć kontroli: zgodność XML z PDF, kwoty, NIP, rachunek na białej liście VAT i duplikaty, a na końcu widać, które pozycje trafiają do wyjaśnienia. To ten sam mechanizm, który ustawiam w firmie na prawdziwych fakturach.</p>
<p><a class="btn-gold" href="/demo-ksef" style="color: var(--navy); margin-top: 6px;">Uruchom demo kontroli faktury <span class="arr" aria-hidden="true">↗</span></a></p>"""),
        ("Stała obsługa czy automat w firmie?", """
<p>Przy stałej obsłudze co miesiąc przygotowuję opisane faktury i listę przelewów, a Wy akceptujecie. Płacicie za wykonaną pracę, bez kosztów etatu, rekrutacji i zastępstw na urlop. Przy automacie ustawiam reguły i kontrole w firmie, a do ludzi trafiają tylko rozbieżności. Zakres i cena są znane przed startem w obu wariantach.</p>"""),
        ("Skąd znam obieg faktur?", """
<p>Od sierpnia 2026 r. samodzielnie prowadzę księgowość własnej firmy, łącznie z KSeF. Od 2021 r. programuję systemy płatności w jednym z pięciu największych banków w Polsce. <a href="/o-mnie">Więcej o mnie</a>.</p>"""),
    ],
    "nie": [
        "Nie prowadzę ksiąg i nie doradzam podatkowo. Nie zastępuję biura rachunkowego.",
        "Nie zatwierdzam i nie wykonuję płatności. Akceptacja przelewów zostaje w firmie.",
        "Nie rozstrzygam rozbieżności z dostawcami. Przygotowuję je do decyzji.",
    ],
    "kroki": [
        ("Opis obiegu", "Skąd przychodzą faktury, kto je opisuje, jak wygląda akceptacja i płatność. Pierwsza rozmowa jest bezpłatna."),
        ("Reguły i kontrole", "Ustalamy wymiary opisu, kontrole i sposób akceptacji."),
        ("Pierwszy miesiąc", "Obsługa albo automat na prawdziwych fakturach, z kontrolą wyników."),
        ("Stała praca", "Co miesiąc ten sam wynik do akceptacji, poprawki reguł, gdy zmienia się firma."),
    ],
    "cena": """<p><strong>Stała cena ustalana przed startem</strong>, zależna od liczby faktur w miesiącu, liczby wymiarów opisu i kontroli. Automat wyceniam osobno, ze stałą kwotą za wdrożenie i utrzymanie.</p>""",
    "faq": [
        ("Czym różni się faktura PDF od faktury XML?", "PDF to obraz faktury przeznaczony dla człowieka. Żeby zaksięgować dane z PDF, ktoś musi je przepisać albo użyć OCR, który się myli. XML to faktura zapisana jako dane: każda pozycja, kwota i NIP ma swoje miejsce w strukturze, więc program odczyta ją automatycznie. Krótko: PDF czyta człowiek, XML czyta komputer."),
        ("Co to jest faktura ustrukturyzowana?", "To faktura w formacie XML zgodnym ze schematem Ministerstwa Finansów, wystawiona przez KSeF. Wszystkie dane (sprzedawca, nabywca, pozycje, stawki VAT) mają ściśle określone miejsca, więc każdy system odczyta ją tak samo. W obowiązkowym KSeF to ona jest fakturą, a PDF czy wydruk to tylko jej wizualizacja."),
        ("Skoro mam PDF-y, to po co mi KSeF?", "PDF nie zastępuje wystawienia faktury w KSeF, jeśli obejmuje Cię ten obowiązek. Wdrożenie jest etapowe: pierwszy etap ruszył 1 lutego, a drugi 1 kwietnia 2026 r., ale obowiązują wyjątki. Zakres obowiązku dla swojej firmy sprawdź w <a href=\"https://ksef.podatki.gov.pl/wyjasnienia/1-kwietnia-rusza-ii-etap-wdrozenia-krajowego-systemu-e-faktur\">wyjaśnieniach Ministerstwa Finansów</a>."),
        ("Czy KSeF sam wykryje błędy i nadużycia na fakturach?", "Nie. KSeF sprawdza, czy faktura jest technicznie poprawna, a nie czy jest zasadna. Na danych z KSeF można zbudować własne kontrole: duplikaty, nietypowe kwoty, zmiany cen u dostawców, rachunek spoza białej listy VAT. Opisuję to przy <a href=\"/audyt-faktur-ksef\">audycie faktur z KSeF</a>."),
        ("Co jeszcze dają dane z KSeF poza wystawianiem faktur?", "Wszystkie faktury firmy w jednym miejscu i w formie danych to materiał do analizy: które faktury są opłacone, a które po terminie, zestawienie kosztów bez ręcznego Excela, historia cen od dostawców. W gastronomii z faktur zakupowych i raportu z kasy da się policzyć <a href=\"/marza-gastronomia\">marżę na produkcie</a>."),
        ("Czy w KSeF można wystawić notę korygującą?", "Nie. Nota korygująca wystawiana przez nabywcę pozostaje poza KSeF. Korektę przez KSeF wystawia sprzedawca, fakturą korygującą."),
        ("Czy potrzebujesz dostępu do naszego programu księgowego?", "Nie zawsze. Często wystarczy eksport faktur i uprawnienie do odczytu w KSeF. Zakres dostępu i sposób przekazania danych ustalamy przed startem."),
    ],
    "powiazane": ["audyt-faktur-ksef", "rozrachunki", "formaty-bankowe-iso-20022", "marza-gastronomia"],
    "blog": [("/blog/ksef-faktury-kosztowe-kontrole-przed-platnoscia", "KSeF i faktury kosztowe: 5 kontroli przed płatnością"),
             ("/blog/ksef-faktury-korygujace-kontrola-procesu", "KSeF i faktury korygujące: jak opanować wyjątki")],
    "extra_link": ("/demo-ksef", "Zobacz demo kontroli faktury"),
    "cta": "Opisz obieg faktur w firmie",
}

ISO = {
    "slug": "formaty-bankowe-iso-20022",
    "kind": "poradnik",
    "title": "ISO 20022 w polskich bankach: pain.001, camt.053 | J-SOFT",
    "description": "Poradnik: pain.001.001.09 zamiast starych formatów, camt.053 zamiast MT940, adres ustrukturyzowany, Elixir na ISO 20022, VoP. Terminy i źródła.",
    "eyebrow": "Poradnik · formaty bankowe",
    "h1": "Formaty bankowe ISO 20022:<br><em>co się zmienia i kiedy.</em>",
    "hero": "pain.001, camt.053, adres ustrukturyzowany, Elixir, VoP. Stan na 5 grudnia 2026 r., ze źródłami.",
    "service_type": "Konsultacje: formaty bankowe ISO 20022",
    "answer": "ISO 20022 to standard komunikatów bankowych w XML, który zastępuje stare formaty: przelewy zlecane plikiem przechodzą na pain.001 (w wersji 09), a wyciągi z MT940 na camt.053. Zmiana dotyczy głównie firm, które eksportują przelewy z ERP lub importują wyciągi do programu księgowego, oraz dostawców i partnerów wdrożeniowych tych programów. Poniżej terminy według źródeł banków i KIR na 5 grudnia 2026 r. Część z nich się przesuwa, więc przed decyzją sprawdź komunikat swojego banku.",
    "facts": [
        ("Dla kogo", "Partnerzy wdrożeniowi ERP, działy finansowe z eksportem przelewów i importem wyciągów"),
        ("Najbliższe terminy", "SEPA Instant w euro: 9.01.2027 · VoP: 9.07.2027"),
        ("Pomoc", "Przegląd plików eksportu i importu, testy na przykładowych plikach"),
        ("Stan na", "5 grudnia 2026"),
    ],
    "sections": [
        ("Czy plik z ERP jest gotowy do importu w banku?", """
<p>W przykładowym eksporcie pain.001 dwa przelewy na 750 i 500 zł dają razem 1 250 zł. W nagłówku pozostało 1 200 zł. Raport pokazuje, gdzie szukać przyczyny i jak powtórzyć test po zmianie.</p>
<p class="sample-files"><a href="/przyklady/iso-20022.pdf">Otwórz przykładowy raport PDF</a> <a href="/blog/kontrola-pliku-przelewow-pain-001">Sprawdź sumę krok po kroku</a></p>
<p><strong>Pierwszy przegląd obejmuje jeden bank i jeden format.</strong> Porównuję testowy plik ze specyfikacją. Dostajesz listę rozbieżności, zalecenia dla zespołu ERP i sposób weryfikacji poprawek. Wdrożenie zmian wyceniam osobno.</p>
<p><a href="/kontakt?temat=formaty-bankowe-iso-20022">Podaj bank, program i format</a>. Na tym etapie wystarczy opis, bez danych klientów i plików produkcyjnych.</p>"""),
        ("Co to jest ISO 20022?", """
<p>Międzynarodowy standard wymiany danych finansowych, czyli wspólny język, w którym banki opisują przelewy, wyciągi i statusy płatności. Zamiast skrótowych pól tekstowych używa struktury XML, w której każda informacja (nadawca, odbiorca, tytuł, kwota) ma jednoznaczne miejsce. Przechodzi na niego cały świat płatności, ze SWIFT na czele, a stopniowo także polskie banki i system Elixir.</p>"""),
        ("Jakie terminy zmian obowiązują w Polsce?", """
<div class="svc-table-wrap"><table>
<thead><tr><th>Zmiana</th><th>Termin (stan na 5.12.2026)</th><th>Źródło</th></tr></thead>
<tbody>
<tr><td>Adres ustrukturyzowany w przelewach zagranicznych (SWIFT)</td><td>Miał obowiązywać od 14.11.2026, SWIFT go przełożył. Nowa data ma być ogłoszona w połowie grudnia 2026</td><td><a href="https://www.mbank.pl/komunikaty/klienci-msp-i-korporacje/zmiany-w-platnosciach-zagranicznych/">mBank</a></td></tr>
<tr><td>Import przelewów: pain.001.001.09 zamiast MT101/MT103 i pain.001.001.03</td><td>Banki wycofują stare formaty importu, np. PKO BP</td><td><a href="https://www.pkobp.pl/aktualnosci/zmiany-w-przelewach-zagranicznych-zwiazane-z-norma-iso-20022">PKO BP</a></td></tr>
<tr><td>Przyjmowanie przelewów natychmiastowych w euro przez banki spoza strefy euro</td><td>od 9.01.2027</td><td><a href="https://www.mbank.pl/en/help/iso/sepa-instant/">mBank</a></td></tr>
<tr><td>Weryfikacja odbiorcy (VoP)</td><td>w Polsce do 9.07.2027, część banków wcześniej (PKO BP od IX 2026)</td><td><a href="https://www.kir.pl/en/news/poles-see-vop-as-additional-protection-against-transfer-errors-and-fraud-findings-from-a-kir-and-zbp-survey,1800">KIR</a></td></tr>
<tr><td>Elixir na ISO 20022</td><td>według bank.pl pierwsza połowa 2027, według mBanku pełne przejście w II kwartale 2028</td><td><a href="https://bank.pl/migracja-elixir-do-iso-20022/">bank.pl</a>, <a href="https://www.mbank.pl/en/help/iso/">mBank</a></td></tr>
<tr><td>Wyciągi MT940 → camt.053</td><td>Bez krajowego terminu wycofania. Banki zalecają camt.053, w sieci SWIFT MT940 do IV kwartału 2028</td><td><a href="https://www.mbank.pl/pomoc/akty-prawne/iso/wyciagi/">mBank</a></td></tr>
</tbody></table></div>"""),
        ("Co to jest MT940 i czym go zastąpi camt.053?", """
<p>MT940 to format elektronicznego wyciągu bankowego używany od dekad: plik tekstowy z listą operacji, który firmy importują do programów księgowych. Ma mało miejsca na szczegóły przelewu, a każdy bank wypełnia go trochę inaczej. Jego następcą jest rodzina komunikatów CAMT: <strong>camt.053</strong> to wyciąg dzienny, <strong>camt.052</strong> raport w ciągu dnia, a <strong>camt.054</strong> powiadomienia o uznaniach i obciążeniach. CAMT niesie pełne dane nadawcy, referencje i kody opłat, więc automatyczne rozliczanie wpłat jest dokładniejsze.</p>"""),
        ("Co to jest pain.001.001.09?", """
<p>To wersja komunikatu ISO 20022, w którym firma przekazuje bankowi paczkę przelewów do wykonania, np. eksport z ERP. Banki przechodzą ze starszej wersji pain.001.001.03 i formatów MT101/MT103 na wersję 09, między innymi dlatego, że obsługuje ona adres ustrukturyzowany. Jeśli Wasz program eksportuje przelewy do pliku, dostawca programu musi wspierać nową wersję.</p>"""),
        ("Co to jest adres ustrukturyzowany?", """
<p>Adres odbiorcy przelewu zagranicznego zapisany w osobnych polach (ulica, numer, kod, miasto, kraj), a nie w jednej linii tekstu. SWIFT wymaga go w przelewach transgranicznych, a termin, który miał obowiązywać od 14 listopada 2026 r., został przełożony. Dla firmy oznacza to uporządkowanie danych adresowych kontrahentów zagranicznych w programie, z którego eksportuje przelewy.</p>"""),
        ("Co to jest VoP (weryfikacja odbiorcy)?", """
<p>Sprawdzenie przed wysłaniem przelewu, czy nazwa odbiorcy zgadza się z nazwą posiadacza rachunku. Bank pokazuje wynik: zgodność, częściowa zgodność albo brak zgodności. W Polsce banki muszą to wdrożyć do 9 lipca 2027 r., niektóre robią to wcześniej. Przy przelewach z pliku dobrze mieć w bazie kontrahentów pełne, aktualne nazwy.</p>"""),
        ("Co te zmiany oznaczają dla firmy?", """
<p>Jeśli przelewy zlecacie ręcznie w bankowości internetowej, większość zmian przejdzie bez Waszego udziału. Uwagi wymagają trzy sytuacje: eksport przelewów z ERP lub programu księgowego do pliku, import wyciągów MT940 do programu i przelewy zagraniczne z danymi kontrahentów zapisanymi w jednej linii. Wtedy warto zapytać dostawcę programu o obsługę pain.001.001.09 i camt.053 i przetestować pliki przed terminem banku.</p>
<p>Na przejściu można też zyskać: camt.053 ma więcej danych o każdej operacji, więc automatyczne dopasowanie wpłat do faktur działa lepiej. Piszę o tym przy <a href="/rozrachunki">rozrachunkach</a>.</p>"""),
        ("Kto napisał ten poradnik i w czym mogę pomóc?", """
<p>Od 2021 r. programuję systemy płatności w jednym z pięciu największych banków w Polsce, przy komunikatach ISO 20022 od strony banku. Partnerom wdrożeniowym ERP i działom finansowym mogę pomóc przejrzeć pliki eksportu przelewów i importu wyciągów, przygotować przypadki testowe i wskazać, co zmienić przed terminem banku. <a href="/o-mnie">Więcej o mnie</a>.</p>"""),
    ],
    "nie": [
        "To nie jest oficjalny komunikat banku. Terminy potwierdzaj w swoim banku.",
        "Nie zmieniam ustawień w Waszej bankowości i nie zlecam przelewów.",
        "Nie zastępuję dostawcy programu księgowego ani ERP. Mogę wskazać, co sprawdzić, i pomóc w testach.",
    ],
    "kroki": [
        ("Opis sytuacji", "Jaki program, jakie pliki, który bank i jaki termin Was dotyczy."),
        ("Przegląd plików", "Przykładowe pliki eksportu i importu, bez danych produkcyjnych, jeśli to możliwe."),
        ("Lista zmian", "Co poprawić w programie lub danych i jak to przetestować."),
    ],
    "cena": """<p><strong>Stała cena za przegląd, ustalana przed startem</strong>, zależna od liczby formatów i banków. Dla partnerów wdrożeniowych możliwa współpraca godzinowa przy projekcie.</p>""",
    "faq": [
        ("Czy MT940 przestanie działać?", "W Polsce nie ma jednego terminu wycofania MT940. Banki zalecają przejście na camt.053, a w sieci SWIFT MT940 ma działać do IV kwartału 2028 r. (według mBanku). Termin w Twoim banku sprawdź w jego komunikatach."),
        ("Czy mała firma musi coś zrobić?", "Jeśli zleca przelewy ręcznie w bankowości internetowej, zwykle nie. Jeśli eksportuje przelewy z programu do pliku albo importuje wyciągi, powinna zapytać dostawcę programu o obsługę nowych formatów."),
        ("Co mogę zautomatyzować, mając wyciągi camt.053?", "Przede wszystkim dopasowanie wpłat do faktur, bo camt.053 ma pełniejsze dane nadawcy i tytułu. Do tego bieżący obraz płatności: co weszło, co wyszło, co jest po terminie."),
        ("Czym jest Elixir i dlaczego przechodzi na ISO 20022?", "Elixir to system rozliczeń przelewów krajowych w złotych prowadzony przez KIR. Przejście na ISO 20022 ujednolica go z systemami europejskimi. Według dostępnych źródeł ma nastąpić między pierwszą połową 2027 a II kwartałem 2028 r."),
    ],
    "powiazane": ["rozrachunki", "ksef", "narzedzia-na-zamowienie"],
    "blog": [("/blog/nierozliczone-wplaty-5-przyczyn", "Nierozliczone wpłaty: 5 przyczyn braku dopasowania przelewu")],
    "cta": "Zapytaj o przegląd jednego formatu",
}

P2 = [ANALIZA_SWZ, KOSZTORYSY, KSEF, ISO]
