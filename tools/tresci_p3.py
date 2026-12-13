"""Treści podstron P3 (w stopce i spisie usług, nie w menu)."""

ROZRACHUNKI = {
    "slug": "rozrachunki",
    "title": "Nierozliczone wpłaty i rozrachunki z kontrahentami | J-SOFT",
    "description": "Przegląd nierozliczonych wpłat za miesiąc: dopasowanie przelewów do faktur z uzasadnieniem, podział przyczyn, rekomendacja. Bez dostępu do bankowości.",
    "eyebrow": "Rozrachunki",
    "h1": "Nierozliczone wpłaty<br><em>i rozrachunki.</em>",
    "hero": "Dla firm, w których co miesiąc ktoś ręcznie ustala, czego dotyczą wpłaty, których program nie rozliczył sam.",
    "service_type": "Przegląd nierozliczonych wpłat i rozrachunków",
    "answer": "Przegląd rozrachunków to analiza jednego miesiąca: biorę wyciąg z banku i listę nierozliczonych należności, dopasowuję przelewy do faktur regułami i oddaję listę nierozliczonych operacji z proponowaną parą i uzasadnieniem, podział przyczyn i rekomendację, co poprawić ustawieniami programu, a co opłaca się zautomatyzować. Nie potrzebuję dostępu do bankowości. Usługa jest dla firm, które księgowość mają w biurze, a wpłaty wyjaśniają u siebie.",
    "facts": [
        ("Dla kogo", "Firmy, które co miesiąc ręcznie rozliczają wpłaty"),
        ("Na wejściu", "Eksport wyciągu (MT940, CAMT lub CSV) i lista nierozliczonych należności"),
        ("Na wyjściu", "Lista operacji z proponowaną parą, przyczyny, rekomendacja"),
        ("Pierwszy krok", "30 minut na wspólnym ekranie, bezpłatnie, bez plików"),
    ],
    "sections": [
        ("Dlaczego program nie rozliczył wpłaty?", """
<p>Najczęściej z jednego z kilku powodów: płatność za kilka faktur naraz, płatność częściowa, nadpłata, przelew z innego rachunku niż zwykle, tytuł bez numeru faktury, waluta albo podzielona płatność. Każdy z nich wymaga innej reguły. Opisałem je w artykule <a href="/blog/nierozliczone-wplaty-5-przyczyn">Nierozliczone wpłaty: 5 przyczyn braku dopasowania przelewu</a>.</p>"""),
        ("Co dostajesz po przeglądzie jednego miesiąca?", """
<ul>
<li>listę nierozliczonych operacji z proponowaną parą (faktura, zaliczka albo korekta) i uzasadnieniem każdej propozycji,</li>
<li>podział przyczyn: płatności zbiorcze, częściowe, nadpłaty, brak numeru faktury, inny rachunek, waluta, podzielona płatność,</li>
<li>listę należności przeterminowanych ponad 90 dni, z datami, do decyzji księgowej,</li>
<li>rekomendację: co poprawić ustawieniami, co zmianą procesu, a co opłaca się zautomatyzować, z wyceną automatyzacji.</li>
</ul>"""),
        ("Czy potrzebujesz dostępu do naszej bankowości?", """
<p>Nie. Wystarczy eksport wyciągu za miesiąc i lista nierozliczonych należności oraz zobowiązań. Na pierwszej, bezpłatnej rozmowie wystarczy pokazać trzy przykłady na wspólnym ekranie, bez przekazywania plików. Sposób przekazania danych i zasady przetwarzania ustalamy przed startem.</p>"""),
        ("Jak dopasowuję wpłaty do faktur?", """
<p>Regułami, nie przez AI. Kwoty, numery faktur, rachunki i daty porównuję w sposób, który można sprawdzić, a każda propozycja ma uzasadnienie. AI może pomóc odczytać nietypowy tytuł przelewu, ale nie decyduje o rozliczeniu. Od 2021 r. programuję systemy płatności w banku, więc wiem, co bank przekazuje w wyciągu, a czego nie. Więcej o formatach wyciągów w <a href="/formaty-bankowe-iso-20022">poradniku o ISO 20022</a>.</p>"""),
        ("Co dalej po przeglądzie?", """
<p>Jeśli ma to sens: stała obsługa co miesiąc albo automat w firmie. Każdy kolejny etap to osobna decyzja i osobna wycena. Jeśli wystarczy zmiana ustawień programu, mówię to od razu i na tym kończymy.</p>"""),
    ],
    "nie": [
        "Nie księguję i nie wprowadzam operacji do programu ani bankowości.",
        "Nie doradzam podatkowo i nie zastępuję biura rachunkowego.",
        "Nie dopasowuję kwot przez AI. Każda propozycja ma uzasadnienie do sprawdzenia.",
    ],
    "kroki": [
        ("30 minut na ekranie", "Trzy ostatnie nierozliczone wpłaty i sposób ich wyjaśniania. Bezpłatnie, bez plików."),
        ("Przegląd miesiąca", "Wyciąg i lista należności, wynik w uzgodnionym terminie."),
        ("Rekomendacja", "Ustawienia, proces albo automatyzacja, z wyceną."),
        ("Dalej, jeśli ma sens", "Stała obsługa co miesiąc albo automat w firmie."),
    ],
    "cena": """<p><strong>Pierwsza rozmowa jest bezpłatna. Cena przeglądu, obsługi i automatyzacji jest stała i ustalana osobno, przed startem.</strong></p>""",
    "faq": [
        ("Czym różni się stała obsługa od zatrudnienia kogoś na etat?", "Przy stałej obsłudze płacisz za wykonaną pracę w ustalonym zakresie, bez rekrutacji, urlopów i organizowania zastępstw. Wynik to lista operacji gotowa do sprawdzenia i zaksięgowania przez firmę lub biuro."),
        ("Jakie formaty wyciągów obsługujesz?", "MT940, CAMT (camt.053) i CSV z bankowości. Jeśli bank zmienił ostatnio format wyciągu albo ustawienia importu, zaznacz to w opisie, bo to częsta przyczyna nowych problemów."),
        ("Nie wiem, czy da się to zautomatyzować. Co wtedy?", "Na pierwszej rozmowie sprawdzam, czy problem leży w ustawieniach programu, w procesie czy w powtarzalnej pracy. Jeśli automat się nie opłaca, można rozważyć stałą obsługę albo uporządkowanie procesu."),
    ],
    "powiazane": ["ksef", "formaty-bankowe-iso-20022", "audyt-faktur-ksef"],
    "blog": [("/blog/nierozliczone-wplaty-5-przyczyn", "Nierozliczone wpłaty: 5 przyczyn braku dopasowania przelewu")],
    "cta": "Opisz 3 nierozliczone wpłaty",
}

AUDYT = {
    "slug": "audyt-faktur-ksef",
    "title": "Audyt faktur z KSeF: duplikaty i anomalie | J-SOFT",
    "description": "Przegląd faktur kosztowych z KSeF: duplikaty, nietypowe kwoty, podwyżki u dostawców, rachunki spoza białej listy VAT, faktury pod progiem akceptacji.",
    "eyebrow": "Audyt faktur z KSeF",
    "h1": "Audyt faktur z KSeF:<br><em>duplikaty i anomalie.</em>",
    "hero": "KSeF sprawdza, czy faktura jest poprawna technicznie. Nie sprawdza, czy powinniście ją zapłacić.",
    "service_type": "Audyt faktur kosztowych z KSeF",
    "answer": "Audyt faktur z KSeF to przegląd faktur kosztowych za wybrany okres pod kątem tego, czego KSeF nie sprawdza: zdublowanych faktur, nietypowych kwot, podwyżek u dostawców, rachunków spoza białej listy VAT, nowych dostawców pojawiających się tylko w jednym oddziale i faktur tuż pod progiem akceptacji. Wynik to lista pozycji do wyjaśnienia, każda z uzasadnieniem. Usługa jest dla średnich firm z wieloma dostawcami i dla biur rachunkowych.",
    "facts": [
        ("Dla kogo", "Firmy z wieloma dostawcami i oddziałami, biura rachunkowe"),
        ("Na wejściu", "Faktury kosztowe z KSeF za wybrany okres, lista progów akceptacji"),
        ("Na wyjściu", "Lista pozycji do wyjaśnienia z uzasadnieniem"),
        ("Cena", "Stała za okres, ustalana przed startem"),
    ],
    "sections": [
        ("Czego KSeF nie sprawdza?", """
<p>KSeF przyjmuje fakturę, jeśli jest zgodna ze schematem. Nie sprawdza, czy ta sama faktura nie przyszła już pod innym numerem, czy cena nie wzrosła bez uzgodnienia, czy rachunek do zapłaty jest na białej liście VAT ani czy faktura nie została podzielona, żeby zmieścić się pod progiem akceptacji. Dane z KSeF są za to uporządkowane, więc takie kontrole da się zrobić automatycznie na wszystkich fakturach.</p>"""),
        ("Jakie anomalie wyszukuję?", """
<ul>
<li><strong>duplikaty</strong>: różne numery, ten sam kontrahent i kwota w krótkim czasie,</li>
<li><strong>zmiany cen</strong>: ta sama pozycja droższa niż w poprzednich okresach,</li>
<li><strong>rozrzut cen</strong>: ta sama pozycja kupowana od kilku dostawców po wyraźnie różnych cenach,</li>
<li><strong>nowi dostawcy</strong> pojawiający się tylko w fakturach jednego oddziału lub jednej osoby,</li>
<li><strong>faktury tuż pod progiem akceptacji</strong>, szczególnie seriami,</li>
<li><strong>rachunki spoza białej listy VAT</strong>: przy płatności powyżej 15 000 zł na taki rachunek firma ryzykuje, że nie zaliczy wydatku do kosztów (art. 15d ustawy o CIT).</li>
</ul>"""),
        ("Co dostajesz?", """
<p>Arkusz z listą pozycji do wyjaśnienia: faktura, rodzaj anomalii, dane, które ją uzasadniają, i proponowane pytanie. Do tego krótkie podsumowanie: ile faktur przejrzano, ile pozycji wymaga wyjaśnienia i których dostawców dotyczą.</p>"""),
        ("Jednorazowo czy co miesiąc?", """
<p>Można zacząć od jednorazowego przeglądu za kilka miesięcy wstecz. Jeśli wyniki są przydatne, te same kontrole mogą działać co miesiąc albo przed każdą paczką przelewów, razem z <a href="/ksef">obsługą faktur z KSeF</a>.</p>"""),
    ],
    "nie": [
        "Anomalia to pytanie, a nie dowód nadużycia. Nikogo nie oskarżam, pokazuję dane do wyjaśnienia.",
        "Nie doradzam podatkowo. Skutki podatkowe ocenia biuro rachunkowe lub doradca.",
        "Nie koryguję faktur i nie kontaktuję się z dostawcami w Waszym imieniu.",
    ],
    "kroki": [
        ("Okres i zakres", "Za jaki okres, jakie progi akceptacji, czy dzielić na oddziały."),
        ("Dostęp do danych", "Eksport faktur z KSeF lub uprawnienie do odczytu."),
        ("Przegląd", "Lista pozycji do wyjaśnienia i podsumowanie."),
        ("Dalej, jeśli ma sens", "Te same kontrole co miesiąc albo przed płatnościami."),
    ],
    "cena": """<!-- TODO(Jakub): cena „od” za audyt faktur -->
<p><strong>Stała cena za przegląd okresu, ustalana przed startem</strong>, zależna od liczby faktur i liczby kontroli.</p>""",
    "faq": [
        ("Czy potrzebujesz dostępu do naszego KSeF?", "Wystarczy eksport faktur kosztowych za okres albo uprawnienie tylko do odczytu. Zakres dostępu ustalamy przed startem."),
        ("Czy to wykryje oszustwo?", "Wskaże faktury, które odstają od normy i warto je wyjaśnić. Czy za anomalią stoi błąd, zmiana warunków czy nadużycie, ustala firma."),
        ("Czy biuro rachunkowe może to zamówić dla klientów?", "Tak. Biuro może zlecić przegląd dla wybranych klientów i dostać wyniki do przekazania lub omówienia."),
    ],
    "powiazane": ["ksef", "rozrachunki", "marza-gastronomia"],
    "blog": [("/blog/ksef-faktury-kosztowe-kontrole-przed-platnoscia", "KSeF i faktury kosztowe: 5 kontroli przed płatnością")],
    "extra_link": ("/demo-ksef", "Zobacz demo kontroli faktury"),
    "cta": "Opisz, ile faktur chcesz sprawdzić",
}

MARZA = {
    "slug": "marza-gastronomia",
    "title": "Marża na produkcie w restauracji i pubie z KSeF | J-SOFT",
    "description": "Koszt i marża na produkcie z faktur zakupowych w KSeF i raportu sprzedaży z kasy: piwo z kega, danie, drink. Do tego płatności w miesiącu.",
    "eyebrow": "Gastronomia",
    "h1": "Marża na produkcie<br><em>z faktur i kasy.</em>",
    "hero": "Dla pubów, restauracji i małych sklepów, które znają obrót, ale nie wiedzą dokładnie, na czym zarabiają.",
    "service_type": "Analiza marży na produkcie w gastronomii",
    "answer": "Zestawiam faktury zakupowe z KSeF z raportem sprzedaży z kasy fiskalnej lub systemu POS i liczę koszt oraz marżę na konkretnym produkcie: piwie z kega, daniu, drinku. Do tego zestawienie płatności w miesiącu: co zapłacone, co czeka. Usługa jest dla pubów, restauracji i małych sklepów, które znają obrót, ale nie wiedzą, które produkty zarabiają, a które tylko się sprzedają.",
    "facts": [
        ("Dla kogo", "Puby, restauracje, kawiarnie, małe sklepy"),
        ("Na wejściu", "Faktury zakupowe z KSeF, raport sprzedaży z kasy, receptury"),
        ("Na wyjściu", "Koszt i marża na produkcie, zmiany cen u dostawców, płatności"),
        ("Cena", "Stała, ustalana przed startem"),
    ],
    "sections": [
        ("Skąd biorą się dane do policzenia marży?", """
<p>Z trzech źródeł. Faktury zakupowe z KSeF mają pozycje z ceną jednostkową, więc wiadomo, ile kosztuje keg, butelka czy kilogram. Raport sprzedaży z kasy lub systemu POS pokazuje, ile porcji czego sprzedano i za ile. Receptury albo normatywy porcji (ile czego idzie na danie lub drinka) podaje właściciel.</p>"""),
        ("Czy kasa fiskalna wysyła dane do KSeF?", """
<p>Nie. Paragony z kas online trafiają do Centralnego Repozytorium Kas, a faktury do KSeF. To dwa oddzielne źródła i dlatego trzeba je zestawić, żeby zobaczyć koszt i sprzedaż tego samego produktu obok siebie.</p>"""),
        ("Jak liczony jest koszt porcji, np. piwa z kega?", """
<p>Koszt porcji to cena zakupu netto podzielona przez liczbę porcji, które realnie z niego wychodzą, z uwzględnieniem strat (piana, płukanie instalacji, resztki). Normatyw strat ustalamy z Tobą. Przy daniach koszt porcji to suma składników z receptury po aktualnych cenach z faktur.</p>"""),
        ("Co widać w zestawieniu?", """
<ul>
<li>koszt i marża na każdym produkcie z karty,</li>
<li>produkty o najniższej marży i te, które sprzedają się najlepiej,</li>
<li>zmiany cen u dostawców miesiąc do miesiąca,</li>
<li>płatności: które faktury są opłacone, a które czekają.</li>
</ul>"""),
    ],
    "nie": [
        "Nie prowadzę księgowości i nie doradzam podatkowo.",
        "Nie robię inwentaryzacji na miejscu i nie liczę strat bez Twoich danych.",
        "Nie zmieniam ustawień kasy ani systemu POS.",
    ],
    "kroki": [
        ("Opis lokalu", "Jaka kasa lub POS, ilu dostawców, które produkty są najważniejsze."),
        ("Dane za miesiąc", "Faktury z KSeF, raport sprzedaży, receptury."),
        ("Zestawienie", "Koszt i marża na produkcie, zmiany cen, płatności."),
        ("Co miesiąc, jeśli ma sens", "To samo zestawienie po każdym miesiącu."),
    ],
    "cena": """<!-- TODO(Jakub): cena „od” za zestawienie marży -->
<p><strong>Stała cena ustalana przed startem</strong>, zależna od liczby produktów w karcie i formatu raportu z kasy.</p>""",
    "faq": [
        ("Jaki raport z kasy jest potrzebny?", "Raport sprzedaży z podziałem na produkty (ilość i wartość) za ten sam okres co faktury. Większość systemów POS ma taki eksport do pliku."),
        ("Czy muszę mieć receptury?", "Przy napojach z kega lub butelki nie, wystarczy wielkość porcji. Przy daniach i drinkach tak, przynajmniej dla najważniejszych pozycji karty."),
        ("Czy to zadziała w małym sklepie?", "Tak, jeśli kasa raportuje sprzedaż w podziale na towary. Bez receptur jest nawet prościej."),
    ],
    "powiazane": ["ksef", "audyt-faktur-ksef", "narzedzia-na-zamowienie"],
    "blog": [],
    "cta": "Opisz swój lokal",
}

ZAPYTANIA = {
    "slug": "obsluga-zapytan-i-reklamacji",
    "title": "Obsługa zapytań i reklamacji z AI | J-SOFT Dębica",
    "description": "AI rozpoznaje zapytania ofertowe i reklamacje w skrzynce, przygotowuje szkice odpowiedzi i prowadzi rejestr reklamacji z terminami. Wysyła człowiek.",
    "eyebrow": "Zapytania i reklamacje",
    "h1": "Zapytania i reklamacje:<br><em>szkice odpowiedzi i rejestr.</em>",
    "hero": "Dla firm produkcyjnych i handlowych, w których skrzynkę obsługuje jedna lub dwie osoby.",
    "service_type": "Obsługa zapytań i reklamacji z AI",
    "answer": "AI czyta maile przychodzące do firmy, rozpoznaje, czy to zapytanie ofertowe, reklamacja czy zwykła sprawa, przygotowuje szkic odpowiedzi i wpisuje reklamację do rejestru z terminem. Odpowiedź sprawdza i wysyła człowiek. Usługa jest dla firm produkcyjnych i handlowych, w których skrzynkę obsługuje jedna albo dwie osoby.",
    "facts": [
        ("Dla kogo", "Produkcja i handel, firmy z jedną wspólną skrzynką"),
        ("Na wejściu", "Maile od klientów z załącznikami"),
        ("Na wyjściu", "Oznaczone wiadomości, szkice odpowiedzi, rejestr reklamacji"),
        ("Cena", "Stała, ustalana przed startem"),
    ],
    "sections": [
        ("Jak AI rozpoznaje rodzaj wiadomości?", """
<p>Na podstawie treści i załączników przypisuje mail do jednej z ustalonych kategorii, np. zapytanie ofertowe, reklamacja, pytanie o status zamówienia, faktura, inne. Kategorie ustalamy na przykładach z Waszej skrzynki. Wiadomości, których AI nie jest pewne, trafiają do człowieka bez oznaczenia.</p>"""),
        ("Co jest w rejestrze reklamacji?", """
<p>Data wpływu, klient, produkt lub partia, opis zgłoszenia, termin odpowiedzi i status. Przy reklamacjach od konsumentów termin ma znaczenie: sprzedawca ma 14 dni na odpowiedź, inaczej reklamację uważa się za uznaną. Rejestr pilnuje terminu i przypomina o nim.</p>"""),
        ("Skąd AI wie, co odpowiedzieć?", """
<p>Szkic powstaje z Waszych wcześniejszych odpowiedzi, cennika, warunków gwarancji i bazy wiedzy, a nie z ogólnej wiedzy modelu. Jeśli brakuje informacji, szkic zawiera pytanie do osoby, która odpowiada, zamiast zgadywać. Więcej o źródłach wiedzy przy <a href="/baza-wiedzy-ai">bazie wiedzy z AI</a>.</p>"""),
        ("Jak to łączy się z ofertowaniem?", """
<p>Zapytanie ofertowe rozpoznane w skrzynce może od razu trafić do <a href="/ofertowanie">asystenta ofertowania</a>, który wypisze wymagania, braki i przygotuje szkic oferty. To ten sam proces, tylko z dalszym krokiem.</p>"""),
    ],
    "nie": [
        "Nie odpowiada klientom samodzielnie. Szkice sprawdza i wysyła człowiek.",
        "Nie decyduje o uznaniu lub odrzuceniu reklamacji.",
        "To nie jest chatbot na stronę ani do sprzedaży.",
    ],
    "kroki": [
        ("Przykłady ze skrzynki", "Kilkadziesiąt wiadomości z ostatnich miesięcy, bez danych wrażliwych, jeśli to możliwe."),
        ("Kategorie i szablony", "Rodzaje spraw, wzory odpowiedzi, rejestr reklamacji."),
        ("Próba", "Kilka tygodni z oznaczaniem i szkicami, z kontrolą wyników."),
        ("Praca na co dzień", "Utrzymanie i poprawki, gdy zmieniają się produkty lub warunki."),
    ],
    "cena": """<p><strong>Stała cena za wdrożenie i stała kwota miesięczna za utrzymanie</strong>, ustalane przed startem. Zależą od liczby kategorii, skrzynek i tego, czy rejestr ma trafiać do Waszego systemu.</p>""",
    "faq": [
        ("Czy AI ma dostęp do całej skrzynki?", "Tylko do tej, którą wskażecie, i tylko w ustalonym zakresie. Korzystam z biznesowych usług AI, których umowy wykluczają trenowanie modeli na Waszych danych."),
        ("Co jeśli AI źle rozpozna wiadomość?", "Dlatego odpowiedź wysyła człowiek. Błędne oznaczenia zbieramy i poprawiamy reguły. Przed startem testuję proces na Waszych przykładach."),
        ("Czy to działa z Outlookiem i Gmailem?", "Tak, obie skrzynki da się podłączyć. Sposób podłączenia zależy od tego, jak firma zarządza pocztą."),
    ],
    "powiazane": ["ofertowanie", "baza-wiedzy-ai", "narzedzia-na-zamowienie"],
    "blog": [("/blog/mapa-uzycia-ai-w-firmie", "Mapa użycia AI w firmie: od narzędzi do kontroli procesu"),
             ("/blog/testy-niezawodnosci-workflow-ai", "Testy niezawodności workflow AI: co sprawdzić przed startem")],
    "cta": "Opisz, co przychodzi do skrzynki",
}

NARZEDZIA = {
    "slug": "narzedzia-na-zamowienie",
    "title": "Narzędzia na zamówienie: panele i integracje | J-SOFT",
    "description": "Wewnętrzne aplikacje, panele i integracje między programami, z których firma już korzysta. Raporty z kilku źródeł bez ręcznego przepisywania.",
    "eyebrow": "Narzędzia na zamówienie",
    "h1": "Narzędzia na zamówienie:<br><em>panele, integracje, raporty.</em>",
    "hero": "Gdy brakuje jednego narzędzia do konkretnej pracy albo połączenia między programami, które już macie.",
    "service_type": "Wewnętrzne aplikacje i integracje na zamówienie",
    "answer": "Buduję wewnętrzne aplikacje, panele i integracje między programami, z których firma już korzysta: raport składany automatycznie z kilku systemów, panel do obsługi dokumentów, przepływ danych bez ręcznego przepisywania. Najpierw sprawdzam, czy nie wystarczy konfiguracja tego, co już macie. Usługa jest dla małych i średnich firm.",
    "facts": [
        ("Dla kogo", "Małe i średnie firmy"),
        ("Na wejściu", "Opis procesu, używane programy, oczekiwany wynik"),
        ("Na wyjściu", "Działające narzędzie z ustalonymi zasadami utrzymania"),
        ("Cena", "Stała za wdrożenie, ustalana przed startem"),
    ],
    "sections": [
        ("Jakie narzędzia buduję?", """
<ul>
<li>wewnętrzne aplikacje i panele do obsługi dokumentów i procesów,</li>
<li>integracje między programami, z których firma już korzysta,</li>
<li>raporty składane automatycznie z kilku źródeł,</li>
<li>automaty, które przenoszą dane między systemami bez przepisywania.</li>
</ul>"""),
        ("Kiedy wystarczy konfiguracja zamiast nowego narzędzia?", """
<p>Częściej, niż się wydaje. Wiele programów ma funkcje, z których firma nie korzysta, albo import, który wystarczy dobrze ustawić. Dlatego pierwszy krok to opis procesu i sprawdzenie, czy problem nie leży w ustawieniach. Jeśli leży, mówię to od razu.</p>"""),
        ("Co trzeba opisać na start?", """
<p>Obecny proces, używane programy i oczekiwany wynik. Do tego, co ma się stać przy brakujących danych, błędzie lub ponownym przesłaniu tego samego dokumentu. Jeśli raport powstaje dziś ręcznie z kilku źródeł, wskaż, skąd pochodzą dane i kto korzysta z gotowego zestawienia.</p>"""),
        ("Kto utrzyma narzędzie po wdrożeniu?", """
<p>Ustalamy to przed startem: zakres poprawek, reakcję na awarie i to, co się dzieje, gdy zmieni się program po drugiej stronie integracji. O tym, dlaczego to ważne, piszę w artykule <a href="/blog/ai-ulatwia-budowanie-kto-utrzyma">AI ułatwia budowanie. Kto utrzyma to wszystko w działaniu?</a></p>"""),
        ("W jakich technologiach pracuję?", """
<p>Backend i integracje: Java, Spring Boot, Python, SQL, REST API. Aplikacje: Angular, React, React Native, Flutter. Automatyzacja: Python, modele językowe, przepływy pracy. Wdrożenie: Docker, CI/CD, chmura, Linux. Technologię dobieram do tego, co firma będzie w stanie utrzymać.</p>"""),
    ],
    "nie": [
        "Nie robię chatbotów sprzedażowych ani stron sprzedażowych jako osobnej usługi.",
        "Nie zastępuję systemu ERP ani programu księgowego. Łączę je i uzupełniam.",
        "Nie buduję narzędzia, jeśli wystarczy konfiguracja tego, co już macie.",
    ],
    "kroki": [
        ("Opis procesu", "Co dziś robicie ręcznie, w jakich programach i co ma wyjść na końcu."),
        ("Propozycja", "Zakres, wynik, stała cena i zasady utrzymania."),
        ("Budowa i testy", "Na Waszych danych, z akceptacją wyników."),
        ("Utrzymanie", "Poprawki i zmiany według ustaleń."),
    ],
    "cena": """<p><strong>Stała cena za wdrożenie i ustalone zasady utrzymania</strong>, znane przed startem.</p>""",
    "faq": [
        ("Czy narzędzie będzie nasze?", "Tak. Zasady dotyczące kodu, dostępu i przekazania ustalamy przed startem."),
        ("Czy możesz zintegrować KSeF z naszym programem?", "Często tak, ale najpierw sprawdzam, czy Wasz program nie ma już takiej funkcji. Więcej przy <a href=\"/ksef\">fakturach z KSeF</a>."),
        ("Ile trwa wdrożenie?", "Termin ustalam w propozycji, po opisie procesu. Zaczynamy od najmniejszej wersji, która daje wynik."),
    ],
    "powiazane": ["baza-wiedzy-ai", "obsluga-zapytan-i-reklamacji", "ksef"],
    "blog": [("/blog/ai-ulatwia-budowanie-kto-utrzyma", "AI ułatwia budowanie. Kto utrzyma to wszystko w działaniu?"),
             ("/blog/mapa-uzycia-ai-w-firmie", "Mapa użycia AI w firmie: od narzędzi do kontroli procesu")],
    "cta": "Opisz proces do usprawnienia",
}

BAZA = {
    "slug": "baza-wiedzy-ai",
    "title": "Baza wiedzy z AI dla firmy: wdrożenie i utrzymanie | J-SOFT",
    "description": "Wyszukiwanie w dokumentach firmy z AI: odpowiedź z linkiem do źródła, uprawnienia, aktualizacja. Dla zespołów, które szukają informacji w wielu plikach.",
    "eyebrow": "Baza wiedzy z AI",
    "h1": "Firmowa baza wiedzy z AI<br><em>ze wskazaniem źródeł.</em>",
    "hero": "Dla zespołów, które szukają informacji w rozproszonych dokumentach: procedurach, cennikach, umowach, instrukcjach.",
    "service_type": "Firmowa baza wiedzy z AI",
    "answer": "Firmowa baza wiedzy z AI to wyszukiwarka, która odpowiada na pytania pracowników na podstawie dokumentów firmy (procedur, cenników, umów, instrukcji) i przy każdej odpowiedzi pokazuje źródło. Pracownik sprawdza fragment dokumentu, zamiast wierzyć modelowi na słowo. Usługa jest dla małych i średnich firm, w których wiedza jest rozproszona w wielu plikach i głowach.",
    "facts": [
        ("Dla kogo", "MŚP: handel, serwis, księgowość, ofertowanie"),
        ("Na wejściu", "Dokumenty firmy i lista typowych pytań"),
        ("Na wyjściu", "Wyszukiwarka z odpowiedziami i źródłami, zasady aktualizacji"),
        ("Cena", "Stała za wdrożenie, ustalana przed startem"),
    ],
    "sections": [
        ("Kto może zatwierdzić rabat?", """
<div id="demo-bazy" class="knowledge">
<p>Wybierz pytanie pracownika. To symulacja odpowiedzi na podstawie fikcyjnej procedury sprzedaży.</p>
<details name="pytanie" open><summary>Czy mogę dać klientowi 8% rabatu?</summary><p>Potrzebujesz zgody kierownika sprzedaży. Samodzielnie możesz przyznać do 5%. <a href="#procedura">Sprawdź punkt 2</a>.</p></details>
<details name="pytanie"><summary>Czy rabat obejmuje transport?</summary><p>Nie znalazłem tej informacji w dostępnej procedurze. Zapytaj kierownika przed wysłaniem oferty.</p></details>
<details name="pytanie"><summary>Jaka jest marża na zamówieniu?</summary><p>W roli handlowca nie masz dostępu do raportów marżowych. W pilotażu sprawdzimy, czy wyszukiwarka ogranicza źródła zgodnie z uprawnieniami.</p></details>
<p id="procedura"><strong>Procedura sprzedaży, wersja 3, pkt 2</strong><br>Handlowiec przyznaje rabaty do 5% włącznie. Wyższe rabaty zatwierdza kierownik sprzedaży.</p>
</div>
<p>Na próbę wybierz jeden dział, zestaw procedur i dziesięć typowych pytań. Razem ocenimy poprawność odpowiedzi, wskazanie źródeł i reakcję na brak informacji. <a href="/kontakt?temat=baza-wiedzy-ai">Zapytaj o pilotaż bazy wiedzy</a>.</p>"""),
        ("Po co firmie baza wiedzy z AI?", """
<p>Żeby odpowiedź na pytanie, które w firmie pada co tydzień, nie zależała od jednej osoby. Wiedza zwykle leży w głowach kilku pracowników, w mailach, plikach i czatach. Problem zaczyna się, gdy ta osoba idzie na urlop albo odchodzi, nowy pracownik pyta o to samo co poprzedni, a dwie osoby podają klientowi dwie różne wersje. Wcześniej bazy wiedzy padały, bo ich napisanie, przeszukiwanie i aktualizacja kosztowały za dużo pracy. AI obniża wszystkie trzy koszty, jeśli człowiek zatwierdza treść.</p>"""),
        ("Jak działa baza wiedzy z AI?", """
<p>Technika nazywa się RAG (Retrieval-Augmented Generation). Zanim AI odpowie, wyszukuje fragmenty Waszych dokumentów pasujące do pytania i odpowiada na ich podstawie, a nie z ogólnej wiedzy. Dzięki temu odpowiedź dotyczy Waszej firmy i ma wskazane źródło.</p>"""),
        ("Od czego zacząć, skoro nie mamy dokumentacji?", """
<p>Od materiałów, które już są: maili do klientów, ofert i wycen, instrukcji, notatek ze spotkań, nagrań szkoleń i rozwiązanych reklamacji. AI nie wymyśla treści, tylko porządkuje ten bałagan w szkice odpowiedzi, np. jedną procedurę z dwudziestu maili. Osoba, która zna temat, czyta szkic i zatwierdza go albo poprawia. Dopiero zatwierdzony wpis trafia do bazy.</p>"""),
        ("Gdzie baza wiedzy przydaje się najbardziej?", """
<ul>
<li><strong>Handel i hurtownie</strong>: rabaty, terminy płatności, minima logistyczne i indywidualne cenniki sprawdzane przed rozmową z klientem.</li>
<li><strong>Serwis</strong>: historia kodów błędów i napraw, dostępna także dla młodszego technika.</li>
<li><strong>Księgowość i obieg dokumentów</strong>: zasady akceptacji faktur, ścieżka wyjątków, kto co zatwierdza.</li>
<li><strong>Ofertowanie</strong>: wcześniejsze oferty, zaakceptowane zapisy i granice tego, co firma może obiecać. Łączy się to z <a href="/ofertowanie">asystentem ofertowania</a>.</li>
</ul>"""),
        ("Skąd wiadomo, że odpowiedź jest prawdziwa?", """
<p>Z linku do źródła. Każda odpowiedź pokazuje dokument i fragment, z którego pochodzi. Jeśli w dokumentach nie ma odpowiedzi, system ma to powiedzieć, zamiast zgadywać. Przed startem testuję go na liście prawdziwych pytań z Waszej firmy.</p>"""),
        ("Czy dane firmy są bezpieczne?", """
<p>To zależy od sposobu wdrożenia i dlatego ustalamy go na początku. Biznesowe usługi AI dają umowy, które wykluczają trenowanie modeli na Waszych danych. Ustalamy też, które dokumenty w ogóle trafiają do bazy i kto ma dostęp do jakich odpowiedzi.</p>"""),
        ("Jak utrzymać bazę aktualną?", """
<p>Każdy obszar ma właściciela, który zatwierdza zmiany. AI pomaga w utrzymaniu: wskazuje dokumenty, które sobie przeczą, zbiera pytania, na które baza nie umiała odpowiedzieć (to gotowa lista tematów do uzupełnienia), oznacza wpisy dawno nieprzeglądane i po wpłynięciu nowego cennika czy regulaminu proponuje poprawki do zatwierdzenia. Baza, którą automat aktualizuje sam, bez nadzoru, po kilku miesiącach zaczyna podawać nieprawdę. Szczegóły w artykule <a href="/blog/baza-wiedzy-firmowa-z-ai">Firmowa baza wiedzy z AI: jak ją zbudować i utrzymać</a>.</p>"""),
        ("Czego się wystrzegać?", """
<ul>
<li><strong>Brak uprawnień od startu</strong>: wynagrodzenia, marże i dane osobowe muszą być rozdzielone od początku, a nie dorobione później.</li>
<li><strong>Odpowiedzi bez źródła</strong>: takiej odpowiedzi nie da się sprawdzić.</li>
<li><strong>Nieaktualne wersje na wejściu</strong>: trzy wersje tego samego regulaminu dadzą trzy sprzeczne odpowiedzi.</li>
<li><strong>Brak właściciela obszaru</strong>: bez niego baza umiera po pół roku, tak jak klasyczna dokumentacja.</li>
</ul>"""),
    ],
    "nie": [
        "Nie traktuję odpowiedzi AI jako bezbłędnej. Dlatego każda ma źródło do sprawdzenia.",
        "Nie podejmuje decyzji o płatnościach, księgowaniu ani ofertach.",
        "Nie wymyśla odpowiedzi, gdy w dokumentach jej nie ma.",
    ],
    "kroki": [
        ("Jeden obszar", "Wybieramy jeden typ dokumentów i listę pytań, które padają najczęściej."),
        ("Zasady danych", "Co może trafić do bazy, kto ma dostęp, gdzie działa system."),
        ("Testy", "Prawdziwe pytania, sprawdzenie odpowiedzi i źródeł."),
        ("Utrzymanie", "Aktualizacja dokumentów, kolejne obszary."),
    ],
    "cena": """<p><strong>Stała cena za wdrożenie pierwszego obszaru i stała kwota za utrzymanie</strong>, ustalane przed startem.</p>""",
    "faq": [
        ("Czym różni się ChatGPT od AI wdrożonego w firmie?", "ChatGPT to ogólny asystent: odpowiada na pytania, ale nie zna Twojej firmy. AI wdrożone w firmie jest podłączone do Waszych dokumentów i narzędzi i wykonuje konkretne zadania według ustalonych zasad."),
        ("Co to jest agent AI?", "Program, który nie tylko odpowiada na pytania, ale wykonuje zadania w kilku krokach: sprawdza skrzynkę, odczytuje załącznik, zagląda do systemu i przygotowuje dokument. Ty ustalasz zasady i granice, agent pokazuje wynik do akceptacji."),
        ("Jakie dokumenty nadają się do bazy?", "Procedury, instrukcje, cenniki, warunki handlowe, umowy wzorcowe, odpowiedzi na częste pytania. Skany słabej jakości trzeba najpierw sprawdzić."),
        ("Jak sprawdzić, czy pilotaż się udał?", "Po kilku tygodniach patrzymy, czy ludzie nadal pytają system, czy wrócili do pytania kolegi. Jeśli wrócili, czegoś brakuje w treści albo w wygodzie dostępu i trzeba to poprawić przed rozszerzeniem na kolejne obszary."),
    ],
    "powiazane": ["obsluga-zapytan-i-reklamacji", "ofertowanie", "narzedzia-na-zamowienie"],
    "blog": [("/blog/baza-wiedzy-firmowa-z-ai", "Firmowa baza wiedzy z AI: jak ją zbudować i utrzymać"),
             ("/blog/testy-niezawodnosci-workflow-ai", "Testy niezawodności workflow AI: co sprawdzić przed startem")],
    "cta": "Opisz, czego szukacie w dokumentach",
}

SZKOLENIA = {
    "slug": "szkolenia-ai",
    "nav": "szkolenia",
    "title": "Szkolenia z AI dla firm: online i u klienta | J-SOFT",
    "description": "Szkolenia z AI dla zespołów i zarządu: AI w codziennej pracy na dokumentach firmy, automatyzacje i agenci, warsztat od czego zacząć. Online i na miejscu.",
    "eyebrow": "Szkolenia z AI",
    "h1": "Szkolenia z AI<br><em>na Waszych dokumentach.</em>",
    "hero": "Dla firm, w których pracownicy używają ChatGPT jak wyszukiwarki, a mógłby za nich czytać umowy, liczyć raporty i przygotowywać dokumenty.",
    "service_type": "Szkolenia z AI dla firm",
    "answer": "Prowadzę szkolenia z AI dla zespołów i zarządu małych i średnich firm: jak używać AI w codziennej pracy na dokumentach, jak budować proste automatyzacje i agentów oraz od czego zacząć wdrożenie w firmie. Ćwiczenia robimy na przykładach z Waszej branży: mailach, ofertach, protokołach, fakturach. Szkolenia prowadzę online albo na miejscu w firmie, w okolicach Dębicy, Tarnowa i Rzeszowa.",
    "facts": [
        ("Dla kogo", "Zespoły biurowe, kierownicy, właściciele i zarząd MŚP"),
        ("Tematy", "AI w codziennej pracy, automatyzacje i agenci, warsztat dla zarządu"),
        ("Forma", "Online albo na miejscu: Dębica, Tarnów, Rzeszów i okolice"),
        ("Cena", "Stała za szkolenie, ustalana przed startem"),
    ],
    "sections": [
        ("Jakie szkolenia prowadzę?", """
<p>Trzy tematy, od najbardziej podstawowego. Można wybrać jeden albo połączyć je w kilka spotkań:</p>
<ol>
<li><strong>AI w codziennej pracy.</strong> Dla całego zespołu. Nie „jak pisać prompty”, tylko jak oddać AI całe zadanie: przeczytać umowę i wypisać ryzyka, zrobić z eksportu z programu raport z wykresem, przygotować protokół ze zdjęć z telefonu, zbudować asystenta, który zna Wasz cennik. Do tego: jak przyłapać AI na zmyślaniu i czego nie wklejać do czatu.</li>
<li><strong>Automatyzacje i agenci.</strong> Dla osób, które chcą pójść dalej. Jak AI samo klika w przeglądarce: wypełnia formularze, wystawia ogłoszenia, szuka podwykonawców i dostawców. Jak z powtarzalnej czynności zrobić prosty przepływ pracy z AI, gdzie postawić akceptację człowieka i jak przetestować go, zanim zacznie działać na prawdziwych danych.</li>
<li><strong>Warsztat dla zarządu.</strong> Krótkie spotkanie dla właściciela lub zarządu: gdzie w firmie AI ma sens, a gdzie nie, jak spisać zasady korzystania z AI i od którego procesu zacząć.</li>
</ol>"""),
        ("Co uczestnicy zrobią sami na szkoleniu „AI w codziennej pracy”?", """
<p>Każdy uczestnik pracuje na swoim komputerze i na przykładach z Waszej firmy. Po szkoleniu zostaje z rzeczami, które działają w poniedziałek rano, a nie z listą gotowych poleceń:</p>
<ul>
<li><strong>własny asystent firmy</strong>: projekt w ChatGPT, Claude lub Copilot z Waszym cennikiem, warunkami gwarancji i wzorami pism, który odpowiada klientom w Waszym stylu,</li>
<li><strong>raport z eksportu</strong>: AI dostaje plik Excel albo CSV z programu, liczy zestawienie, robi wykres i pisze wnioski, a uczestnik sprawdza, skąd wzięła się każda liczba,</li>
<li><strong>porównanie dwóch ofert albo umów</strong>: różnice w zakresie, cenach, terminach i karach w jednej tabeli, z odwołaniem do strony dokumentu,</li>
<li><strong>dokument ze zdjęcia i głosówki</strong>: protokół, notatka po spotkaniu albo lista materiałów zrobiona z telefonu, prosto z budowy, magazynu czy od klienta,</li>
<li><strong>małe narzędzie bez programowania</strong>: kalkulator, checklista albo formularz, które AI buduje na podstawie opisu w kilku zdaniach,</li>
<li><strong>test na zmyślanie</strong>: jak zadać pytanie kontrolne, żeby AI przyznało, czego w dokumencie nie było.</li>
</ul>
<p>Jeśli przekażecie przed szkoleniem kilka dokumentów (mogą być zanonimizowane), ćwiczymy na nich.</p>"""),
        ("Co obejmuje szkolenie z automatyzacji i agentów?", """
<p>Pokazuję, jak wygląda prosty agent AI: program, który sprawdza skrzynkę albo folder, czyta załącznik, zagląda do cennika lub listy i przygotowuje dokument do akceptacji. Uczestnicy rozpisują jeden własny proces na kroki, wskazują, które robi AI, a które człowiek, i ustalają, jak sprawdzić, że automatyzacja działa także na nietypowych danych. Przykłady pochodzą z narzędzi, które buduję dla klientów, np. <a href="/protokol-usterek">protokołu usterek ze zdjęć</a> i <a href="/asystent-ai-z-telefonu">agenta AI, któremu zlecasz zadania przez komunikator</a>.</p>"""),
        ("Czy AI może klikać za nas w przeglądarce?", """
<p>Tak. Agent AI potrafi sam otworzyć stronę, przeczytać ją, klikać, wpisywać dane i przechodzić między zakładkami, tak jak pracownik przy komputerze. Na szkoleniu pokazuję to na żywo, na zadaniach, które w firmach zabierają godziny:</p>
<ul>
<li><strong>wypełnianie formularzy</strong>: przepisanie danych z maila, PDF-u albo arkusza do portalu klienta, platformy zakupowej czy programu bez integracji,</li>
<li><strong>wystawianie ofert i ogłoszeń</strong>: opis, cena i parametry przygotowane ze zdjęć i notatki, wpisane w formularz serwisu ogłoszeniowego albo sklepu,</li>
<li><strong>szukanie podwykonawców i dostawców</strong>: lista firm z wyszukiwarki, map i katalogów branżowych, z kontaktem, zakresem i lokalizacją w jednej tabeli,</li>
<li><strong>przegląd ogłoszeń i przetargów</strong>: codzienne sprawdzanie nowych pozycji i odrzucanie tych, które nie pasują,</li>
<li><strong>pobieranie dokumentów</strong>: faktury i wyciągi z portali dostawców, zapisane w jednym folderze.</li>
</ul>
<p>Zasada jest jedna: agent przygotowuje wszystko do ostatniego kliknięcia, a „Wyślij”, „Opublikuj” czy „Zapłać” klika człowiek. Agent pracuje wolniej niż wprawny pracownik i myli się na nietypowych stronach, więc opłaca się tam, gdzie zadanie jest nudne, powtarzalne i łatwe do sprawdzenia. Sam używam takich agentów na co dzień, np. do przeglądu ogłoszeń i rozliczeń z klientem.</p>"""),
        ("Kto prowadzi szkolenia?", """
<p>Ja, Jakub Drapała. Przez blisko dwa lata (2021–2023) byłem trenerem programowania w Software Development Academy: prowadziłem zdalnie kurs „Java od podstaw” dla dorosłych, zajęcia teoretyczne i praktyczne, i opiekowałem się początkującymi programistami. Od 2021 r. programuję systemy płatności w jednym z pięciu największych banków w Polsce, gdzie jako wiodący programista wdrażałem nowe osoby do zespołu. AI używam na co dzień w programowaniu i buduję z nim narzędzia do pracy na dokumentach. Wcześniej przez 3,5 roku byłem kosztorysantem, więc przykłady z budownictwa i ofertowania znam z praktyki. <a href="/o-mnie">Więcej o mnie</a>.</p>"""),
        ("Online czy na miejscu?", """
<p>Obie formy są możliwe. Online sprawdza się przy krótszych spotkaniach i rozproszonym zespole. Na miejscu w firmie łatwiej o ćwiczenia na Waszych komputerach i dokumentach. Mieszkam w Dębicy, na granicy Podkarpacia i Małopolski, więc stacjonarnie najłatwiej mi dojechać do firm w okolicach Dębicy, Tarnowa, Rzeszowa, Mielca i Ropczyc. Dalej po ustaleniu.</p>"""),
        ("Czego potrzebuję na start?", """
<ul>
<li>informacji, kto będzie na szkoleniu i czym te osoby zajmują się na co dzień,</li>
<li>z jakich narzędzi AI firma już korzysta albo chce korzystać,</li>
<li>jeśli to możliwe, 2–3 przykładowych dokumentów do ćwiczeń.</li>
</ul>"""),
    ],
    "nie": [
        "Nie wydaję opinii prawnych o AI Act ani o RODO. Pokazuję dobre praktyki, a ocenę prawną zostawiam prawnikowi.",
        "Nie uczę „zarabiania na AI” ani obsługi generatorów obrazów do reklam. Szkolenie dotyczy pracy na dokumentach firmy.",
        "Nie prowadzę szkoleń otwartych z zapisami. Każde szkolenie jest dla jednej firmy i jej przykładów.",
        "Nie obiecuję, że po jednym szkoleniu AI zrobi pracę za zespół. Pokazuję, gdzie realnie pomaga, a gdzie trzeba je sprawdzać.",
    ],
    "kroki": [
        ("Krótki opis", "Kto będzie na szkoleniu, czym się zajmuje i który temat Was interesuje. Pierwsza rozmowa jest bezpłatna."),
        ("Program pod firmę", "Dobieram ćwiczenia do Waszych dokumentów i narzędzi. Ustalamy formę, długość i termin."),
        ("Szkolenie", "Online albo na miejscu, z ćwiczeniami na przykładach z Waszej pracy."),
        ("Po szkoleniu", "Materiały z ćwiczeniami i poleceniami do dalszej pracy. Jeśli z warsztatu wyjdzie proces do automatyzacji, mogę go potem wdrożyć."),
    ],
    "cena": """<!-- TODO(Jakub): cena „od” za szkolenie (online / na miejscu) -->
<p><strong>Stała cena za szkolenie, ustalana przed startem.</strong> Zależy od długości, liczby uczestników, formy (online czy na miejscu) i tego, ile ćwiczeń przygotowuję na Waszych dokumentach. Wycenę dostajesz po krótkiej rozmowie.</p>""",
    "faq": [
        ("Czy uczestnicy muszą coś umieć wcześniej?", "Nie. Szkolenie „AI w codziennej pracy” zaczyna się od podstaw. Wystarczy, że uczestnicy pracują na komputerze z mailem i dokumentami. Szkolenie z automatyzacji zakłada, że uczestnicy już korzystają z czatu AI."),
        ("Na jakich narzędziach AI pracujemy?", "Na tych, z których firma korzysta albo chce korzystać, np. ChatGPT, Claude, Gemini czy Copilot w Microsoft 365. Jeśli firma jeszcze nie wybrała narzędzia, pokazuję różnice i to, na co zwrócić uwagę przy wersjach biznesowych."),
        ("Czy możemy ćwiczyć na naszych dokumentach?", "Tak i to najlepiej działa. Dokumenty mogą być zanonimizowane. Przed szkoleniem ustalamy, które z nich mogą trafić do narzędzia AI, a które pokazujemy tylko jako przykład."),
        ("Czy szkolenie pomaga spełnić obowiązek z art. 4 AI Act?", "Art. 4 AI Act od lutego 2025 r. wymaga od firm, które korzystają z AI, zadbania o odpowiedni poziom kompetencji pracowników w zakresie AI. Praktyczne szkolenie z bezpiecznego korzystania z AI jest jednym z elementów takiego działania. Czy w Waszej firmie to wystarczy, oceni prawnik."),
        ("Czy po szkoleniu możesz wdrożyć to, co wymyślimy?", "Tak. Jeśli na warsztacie wyjdzie proces, który warto zautomatyzować, mogę przygotować wycenę wdrożenia, np. <a href=\"/ofertowanie\">ofertowania</a> albo <a href=\"/obsluga-zapytan-i-reklamacji\">obsługi zapytań</a>. Szkolenie nie zobowiązuje do niczego więcej."),
    ],
    "powiazane": ["asystent-ai-z-telefonu", "baza-wiedzy-ai", "narzedzia-na-zamowienie"],
    "blog": [("/blog/mapa-uzycia-ai-w-firmie", "Mapa użycia AI w firmie: od narzędzi do kontroli procesu"),
             ("/blog/testy-niezawodnosci-workflow-ai", "Testy niezawodności workflow AI: co sprawdzić przed startem")],
    "cta": "Opisz, kogo chcesz przeszkolić",
}

P3 = [ROZRACHUNKI, AUDYT, MARZA, ZAPYTANIA, NARZEDZIA, BAZA, SZKOLENIA]
