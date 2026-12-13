"""Treści podstron P1: ofertowanie, protokół usterek, porównanie ofert wykonawców.

Zasady (notatka 2026-12-05 i pamięć content-rules-jsoft):
- pierwszy akapit odpowiada na pytanie „co to jest, dla kogo, co dostaję”,
- H2 jako pytania klienta, pod każdym odpowiedź w pierwszym zdaniu,
- liczby tylko prawdziwe (research ofert pracy, demo na jawnych dokumentach),
- nigdy: rzeczoznawca, przegląd budynku, opinia techniczna,
- ceny „od”: decyzja Jakuba, w HTML zostaje TODO.
"""

CENA_TODO = "<!-- TODO(Jakub): cena „od” — otwarta decyzja (notatka 2026-12-05). Do tego czasu tylko zasada wyceny. -->"

OFERTOWANIE = {
    "slug": "ofertowanie",
    "title": "Automatyzacja ofertowania: od zapytania do oferty | J-SOFT",
    "description": "Asystent ofertowania dla budowlanki, instalacji i konstrukcji: AI czyta zapytanie, wypisuje wymagania i braki, liczy z cennika i szykuje szkic oferty.",
    "eyebrow": "Ofertowanie z AI",
    "h1": "Od zapytania ofertowego<br><em>do szkicu oferty.</em>",
    "hero": "Dla firm budowlanych, instalacyjnych i produkcyjnych, w których zapytania czekają, bo nie ma kto ich policzyć.",
    "service_type": "Automatyzacja ofertowania",
    "answer": "Asystent ofertowania to proces, w którym AI czyta zapytanie ofertowe razem z załącznikami, wypisuje wymagania, ilości, terminy i brakujące informacje, liczy wstępną kalkulację z Waszego cennika i przygotowuje szkic oferty w Waszym szablonie. Ofertowiec sprawdza wynik i wysyła ofertę. Usługa jest dla firm z budownictwa, instalacji i HVAC, konstrukcji stalowych i aluminiowych oraz prefabrykacji.",
    "facts": [
        ("Dla kogo", "Budownictwo, instalacje, HVAC, konstrukcje stalowe i aluminiowe, prefabrykaty"),
        ("Na wejściu", "Mail z zapytaniem i załącznikami: PDF, specyfikacja, przedmiar, SWZ"),
        ("Na wyjściu", "Lista wymagań i braków, wstępna kalkulacja, szkic oferty"),
        ("Cena", "Stała, ustalana przed startem"),
    ],
    "sections": [
        ("Jak wygląda droga od zapytania do oferty?", """
<p>W pięciu krokach, z których cztery robi automat, a ostatni człowiek:</p>
<ol>
<li><strong>Zapytanie</strong> przychodzi mailem z załącznikami: opis, rysunek w PDF, specyfikacja, przedmiar albo SWZ. Można je też przesłać z telefonu jako zdjęcie, PDF albo głosówkę, przez <a href="/asystent-ai-z-telefonu">agenta AI na komunikatorze</a>.</li>
<li><strong>AI wyciąga wymagania</strong>: zakres, ilości, materiały, terminy, warunki płatności i gwarancji. Każda pozycja ma wskazane miejsce w dokumencie, z którego pochodzi.</li>
<li><strong>AI wypisuje braki i sprzeczności</strong> jako gotowe pytania do klienta, np. brak klasy betonu, inne ilości w opisie i w zestawieniu.</li>
<li><strong>Wstępna kalkulacja</strong> powstaje z Waszego cennika, stawek i narzutów. Pozycje, których w cenniku nie ma, są oznaczone do uzupełnienia.</li>
<li><strong>Szkic oferty</strong> w Waszym szablonie trafia do ofertowca, który go sprawdza, poprawia i wysyła.</li>
</ol>"""),
        ("Co AI wyciąga z zapytania ofertowego?", """
<p>Wszystko, co jest zapisane w dokumentach, z odwołaniem do strony lub punktu:</p>
<ul>
<li>zakres prac i ilości z opisu, przedmiaru lub zestawienia materiałów,</li>
<li>wymagania materiałowe i normy, które klient wymienił w dokumentach,</li>
<li>terminy: złożenia oferty, realizacji, gwarancji, płatności,</li>
<li>warunki handlowe: kary, zabezpieczenia, sposób rozliczenia (ryczałt czy obmiar),</li>
<li>braki i niespójności, z propozycją pytania do klienta.</li>
</ul>
<p>Czego w dokumentach nie ma, tego AI nie dopisuje. Brakujący wymiar zostaje pytaniem, a nie założeniem.</p>"""),
        ("Skąd biorą się ceny w kalkulacji?", """
<p>Z Waszych danych: cennika materiałów, stawek robocizny, narzutów i wcześniejszych ofert. AI nie zgaduje cen z internetu. Dopasowuje pozycje z zapytania do pozycji z cennika i pokazuje, które dopasowanie jest pewne, a które trzeba sprawdzić. Marżę i ostateczną cenę ustala człowiek.</p>"""),
        ("Dla jakich firm to ma sens?", """
<p>Dla tych, w których oferty liczy jedna albo dwie osoby, a zapytań przychodzi więcej, niż zdążą policzyć. Taka praca jest powszechna: w ogłoszeniach o pracę z OLX z października i listopada 2026 r. znalazłem 80, które opisują dokładnie ten proces (przychodzi zapytanie z rysunkiem lub specyfikacją, pracownik je analizuje, liczy materiał i robociznę, składa ofertę). Najwięcej z budownictwa i instalacji, konstrukcji stalowych oraz produkcji z tworzyw. Widełki płacowe w tych ogłoszeniach to 5–12 tys. zł miesięcznie, a część firm szuka takiej osoby kolejny raz.</p>
<p class="svc-note">Liczby pochodzą z mojej analizy ogłoszeń z OLX (próba pod pracę biurową i dokumenty, nie cały rynek pracy). Pokazują, że firmy płacą za tę pracę, a nie, ile z nich kupi usługę.</p>"""),
        ("Dlaczego ofertowanie robi u mnie były kosztorysant?", """
<p>Bo przez 3,5 roku robiłem to ręcznie. Jako kosztorysant generalnego wykonawcy przygotowywałem przedmiary, kosztorysy ofertowe i powykonawcze, brałem udział w przetargach i zbierałem oferty podwykonawców. Wiem, gdzie w zapytaniu chowają się braki i które z nich kosztują najwięcej po podpisaniu umowy. Od 2019 r. programuję, od 2021 r. systemy płatności w jednym z pięciu największych banków w Polsce. <a href="/o-mnie">Więcej o mnie</a>.</p>"""),
        ("Jakie dokumenty są potrzebne na start?", """
<ul>
<li>3–5 zapytań z ostatnich miesięcy razem z ofertami, które na nie wysłaliście,</li>
<li>cennik lub arkusz, w którym dziś liczycie oferty,</li>
<li>szablon oferty, jeśli go macie.</li>
</ul>
<p>Na tych przykładach ustalamy, co oznacza dobry wynik. Pierwszą próbę robię na zapytaniu, które już wyceniliście, żeby porównać szkic z Waszą ofertą.</p>"""),
    ],
    "nie": [
        "Nie wymyśla wymiarów, ilości ani norm, których nie ma w dokumentach. Brak zostaje pytaniem do klienta.",
        "Nie liczy ilości z samego rysunku. Modele AI zawodzą przy zliczaniu symboli na rysunkach, więc ilości biorę z przedmiaru, zestawienia albo od ofertowca.",
        "Nie wysyła oferty klientowi. Szkic sprawdza i wysyła człowiek.",
        "Nie ustala marży ani ostatecznej ceny i nie podejmuje decyzji technicznych za projektanta.",
    ],
    "kroki": [
        ("Krótki opis i przykłady", "Kilka zdań o tym, jak dziś liczycie oferty, i 3–5 starych zapytań. Pierwsza rozmowa jest bezpłatna."),
        ("Próba na wycenionym zapytaniu", "Przepuszczam przez proces zapytanie, które już wyceniliście. Porównujemy szkic z Waszą ofertą."),
        ("Wdrożenie", "Podłączenie do skrzynki lub folderu, Wasz cennik i szablon oferty, zasady przekazywania wyjątków."),
        ("Utrzymanie", "Poprawki reguł, nowe produkty w cenniku, kontrola wyników na kolejnych zapytaniach."),
    ],
    "cena": CENA_TODO + """
<p><strong>Stała cena za wdrożenie, ustalana przed startem.</strong> Zależy od liczby typów zapytań, formy cennika i tego, czy szkic oferty ma powstawać w Waszym programie, czy w osobnym pliku. Utrzymanie rozliczamy osobno, też ze stałą kwotą miesięczną. Wycenę dostajesz po pierwszej rozmowie i zobaczeniu przykładów.</p>""",
    "faq": [
        ("Czy AI może samo wysłać ofertę klientowi?", "Nie w tej usłudze. AI przygotowuje szkic, listę braków i kalkulację, a ofertę sprawdza i wysyła człowiek. Jeden błąd w ilości albo w cenie może kosztować więcej niż czas zaoszczędzony na pisaniu."),
        ("Czy to działa z rysunkami w PDF?", "Częściowo. Z rysunku w PDF AI odczyta opisy, tabele, zestawienia i tabliczkę, ale nie policzy wiarygodnie ilości z symboli. Ilości bierzemy z przedmiaru, zestawienia albo od ofertowca. Skany słabej jakości trzeba sprawdzić ręcznie."),
        ("Gdzie trafiają nasze dokumenty?", "Ustalamy to przed startem. Korzystam z biznesowych usług AI, których umowy wykluczają trenowanie modeli na Waszych danych. Dokumenty, które nie mogą opuścić firmy, można pominąć albo zanonimizować."),
        ("Czy to zastąpi ofertowca?", "Nie. Zdejmuje z niego czytanie dokumentów i przepisywanie, a zostawia ocenę, cenę i kontakt z klientem. Przy tej samej obsadzie można odpowiedzieć na więcej zapytań."),
        ("Czy da się to połączyć z obsługą skrzynki?", "Tak. Ten sam automat może rozpoznawać, czy mail to zapytanie ofertowe, reklamacja czy zwykła sprawa. Opisuję to na stronie o <a href=\"/obsluga-zapytan-i-reklamacji\">obsłudze zapytań i reklamacji</a>."),
    ],
    "powiazane": ["porownanie-ofert-wykonawcow", "asystent-ai-z-telefonu", "analiza-swz", "kosztorysy", "obsluga-zapytan-i-reklamacji"],
    "blog": [("/blog/testy-niezawodnosci-workflow-ai", "Testy niezawodności workflow AI: co sprawdzić przed startem"),
             ("/blog/baza-wiedzy-firmowa-z-ai", "Firmowa baza wiedzy z AI: jak ją zbudować i utrzymać")],
    "cta": "Opisz, jak dziś liczycie oferty",
}

PROTOKOL = {
    "przed": 'Przykład <a href="/asystent-ai-z-telefonu">asystenta AI zlecanego z telefonu</a>. Protokół to jedno z zadań, które można mu zlecić z budowy.',
    "slug": "protokol-usterek",
    "title": "Protokół usterek ze zdjęć i głosówek | J-SOFT Dębica",
    "description": "Zdjęcia usterek i notatki głosowe z obchodu zamieniam w protokół PDF, listę usterek w Excelu i osobne PDF-y dla podwykonawców z terminami.",
    "eyebrow": "Przykład: asystent AI zlecany z telefonu",
    "h1": "Protokół usterek<br><em>ze zdjęć i głosówek.</em>",
    "hero": "Obchód robisz z telefonem. Protokół, lista usterek i pisma do podwykonawców powstają same.",
    "service_type": "Protokół usterek ze zdjęć",
    "wideo": {
        "yt": "lOSrHyv9Iwg",
        "tytul": "Protokół usterek ze zdjęć z telefonu w 22 sekundy",
        "opis": "Obchód po lokalu: zdjęcie usterki i jedno zdanie opisu wysłane z telefonu na Telegram. Agent AI na komputerze opisuje zdjęcia i układa protokół usterek: PDF do wysłania i Word do edycji. Człowiek sprawdza i dopiero wtedy wysyła. Firma i dane w nagraniu są fikcyjne.",
        "miniatura": "/img/wideo/protokol-usterek.webp",
        "czas": "PT1M49S",
        "data": "2026-12-07",
        "podpis": 'Nagranie z działającego demo (1:49). W tym teście dokument powstał 22 sekundy po ostatniej wiadomości. Dane są fikcyjne. Więcej filmów na kanale <a href="https://www.youtube.com/@jsoft-ai" target="_blank" rel="noopener">J-SOFT · AI w praktyce ↗</a>',
    },
    "answer": "Podczas obchodu robisz telefonem zdjęcia usterek z krótkim podpisem i nagrywasz głosówki. Na koniec dostajesz protokół w PDF, listę usterek w Excelu i osobny PDF dla każdego podwykonawcy, z terminem usunięcia zależnym od priorytetu. Rozwiązanie jest dla generalnych wykonawców, kierowników budów, firm odbierających mieszkania i zarządców najmu.",
    "facts": [
        ("Dla kogo", "Generalni wykonawcy, kierownicy budów, odbiory mieszkań, zarządcy najmu"),
        ("Na wejściu", "Zdjęcia z telefonu z podpisem i notatki głosowe z obchodu"),
        ("Na wyjściu", "Protokół PDF, lista usterek XLSX, PDF dla każdego podwykonawcy"),
        ("Cena", "Stała, ustalana przed startem"),
    ],
    "sections": [
        ("Jak wygląda obchód z telefonem?", """
<ol>
<li>Wysyłasz wiadomość „start” z nazwą obiektu.</li>
<li>Robisz zdjęcie usterki i dopisujesz krótki podpis, np. „klatka schodowa, cokół odchodzi od ściany”.</li>
<li>Jeśli wygodniej mówić niż pisać, nagrywasz głosówkę. Zamieniam ją na tekst i dopisuję do zdjęcia, którego dotyczy.</li>
<li>Na koniec wysyłasz „koniec”. Dostajesz komplet dokumentów na ten sam czat.</li>
</ol>
<p>W wersji, którą pokazuję, obchód działa przez komunikator Telegram, bez instalowania osobnej aplikacji.</p>"""),
        ("Pobierz dokumenty z filmu", """
<div id="dokumenty">
<p>Podczas obchodu 7 grudnia sfotografowałem trzy usterki. W protokole firmy Murtal każda ma swój numer, zdjęcie, opis i termin naprawy. Nazwy firm i dane obiektu są fikcyjne.</p>
<p class="sample-files"><a href="/przyklady/protokol.pdf?v=2">Protokół ze zdjęciami (PDF)</a> <a href="/przyklady/usterki.xlsx?v=2" download>Lista ze zdjęciami (Excel)</a> <a href="/przyklady/protokol.docx" download>Edytuj w Wordzie</a></p>
<h3>Co dostaje każda ekipa?</h3>
<p>Wybierz zdjęcie, żeby otworzyć PDF z pracami dla jednej ekipy. Numer usterki odpowiada pozycji w pełnym protokole i arkuszu.</p>
<div class="defect-photos">
<a href="/przyklady/stolarka.pdf"><img src="/img/usterki/cokol.jpg" width="700" height="700" loading="lazy" alt="Szczelina między cokołem schodów a ścianą"><strong>1. Cokół schodów</strong><span>Stolarka · PDF</span></a>
<a href="/przyklady/posadzki.pdf"><img src="/img/usterki/posadzka.jpg" width="700" height="700" loading="lazy" alt="Poziomica na posadzce korytarza na poddaszu"><strong>2. Poziom posadzki</strong><span>Posadzki · PDF</span></a>
<a href="/przyklady/tynki.pdf"><img src="/img/usterki/rysa.jpg" width="700" height="700" loading="lazy" alt="Pionowa rysa na ścianie w pokoju na poddaszu"><strong>3. Rysa na ścianie</strong><span>Tynki · PDF</span></a>
</div>
<h3>Te same zdjęcia w raporcie dla zarządcy najmu</h3>
<p>W wersji dla firmy Lokatorium zarządca widzi, kto zajmie się naprawą i do kiedy. Porównaj terminy i pola do podpisu w obu wzorach.</p>
<p class="sample-files"><a href="/przyklady/lokatorium.pdf">Lista napraw po odbiorze lokalu (PDF)</a> <a href="/przyklady/lokatorium.xlsx" download>Arkusz zarządcy (Excel)</a></p>
<p><a href="/kontakt?temat=protokol-usterek">Zapytaj o próbny obchód na swoim wzorze</a>. Przed wysyłką dokumentów potwierdzisz opisy, ekipy i terminy.</p>
</div>"""),
        ("Co jest w protokole usterek?", """
<p>Każda usterka to osobna pozycja z miniaturą zdjęcia i polami:</p>
<ul>
<li><strong>pomieszczenie</strong> i <strong>element</strong>, np. „ściana przy oknie”, „gniazdo podwójne”,</li>
<li><strong>branża</strong>: tynki, płytki, silikony i hydraulika, elektryka, stolarka, malowanie, posadzki albo inne,</li>
<li><strong>opis</strong> tego, co widać, językiem odbioru robót,</li>
<li><strong>wymagane działanie</strong>, np. „usunąć silikon i wykonać nową spoinę na odtłuszczonym podłożu”,</li>
<li><strong>priorytet</strong> (wysoki, średni, niski) i wynikający z niego termin usunięcia.</li>
</ul>
<p>Układ, logo, nazwy pól i terminy dla priorytetów ustawiamy pod Waszą firmę.</p>"""),
        ("Jak usterki trafiają do podwykonawców?", """
<p>Każda branża ma przypisanego podwykonawcę, więc po obchodzie każdy z nich dostaje osobny PDF tylko ze swoimi usterkami i terminem usunięcia. Nie trzeba ręcznie dzielić listy ani przepisywać jej do maili. Pełna lista w Excelu zostaje u Was do śledzenia, co zostało usunięte.</p>"""),
        ("Skąd AI wie, co jest na zdjęciu?", """
<p>Opisuje tylko to, co widać, i to, co napisałeś albo powiedziałeś. Twój podpis i głosówka mają pierwszeństwo przed interpretacją zdjęcia. Gdy zdjęcie jest nieczytelne, AI pyta, co na nim jest, zamiast zgadywać. Wymiarów, szerokości rys i odchyłek, których nikt nie zmierzył, nie podaje. Wpisuje wtedy „do pomiaru na miejscu”.</p>"""),
        ("Dlaczego data i godzina w protokole mają znaczenie?", """
<p>Protokół zapisuje, kiedy zrobiono zdjęcie i kiedy powstał dokument. Przy zgłoszeniu z placu budowy to jeden zapis: stwierdzone o tej godzinie, pismo wysłane kilka minut później. Gdy później pojawia się pytanie, kto i kiedy wiedział o usterce, taki zapis bywa ważniejszy niż treść samego pisma.</p>"""),

    ],
    "nie": [
        "Nie ocenia stanu technicznego ani przyczyn usterek. Dokumentuje to, co widać i co zgłosiła osoba na obchodzie.",
        "Nie zastępuje odbioru przez osobę z uprawnieniami budowlanymi.",
        "Nie podaje wymiarów, odchyłek w milimetrach ani numerów norm, których nikt nie zmierzył ani nie wskazał.",
        "Nie rozstrzyga, kto odpowiada za sporną usterkę. Taka pozycja jest oznaczona do decyzji.",
        "Nie wysyła pism samodzielnie. Dokumenty przegląda i wysyła człowiek.",
    ],
    "kroki": [
        ("Opis i Wasz wzór", "Jak dziś wyglądają obchody i protokoły. Jeśli macie wzór protokołu, zaczynamy od niego."),
        ("Konfiguracja", "Logo, branże, lista podwykonawców, terminy dla priorytetów, nazwy pól."),
        ("Próbny obchód", "Jeden obiekt, prawdziwe zdjęcia. Poprawiamy opisy i układ dokumentu."),
        ("Praca na co dzień", "Obchody na kolejnych obiektach i poprawki, gdy zmienia się ekipa lub wzór."),
    ],
    "cena": CENA_TODO + """
<p><strong>Stała cena za wdrożenie, ustalana przed startem</strong>, a potem stała kwota miesięczna albo opłata za obchód. Zależy od liczby obiektów, podwykonawców i tego, czy protokół ma trafiać do Waszego systemu. Wycenę dostajesz po pierwszej rozmowie.</p>""",
    "faq": [
        ("Czy muszę instalować nową aplikację?", "Nie. Obchód prowadzisz w komunikatorze na telefonie. W wersji, którą pokazuję, to Telegram."),
        ("Czy mogę użyć własnego wzoru protokołu?", "Tak. Ustawiamy logo, kolory, nazwy pól, listę branż, podwykonawców i terminy usunięcia dla każdego priorytetu."),
        ("Co jeśli zdjęcie jest nieczytelne?", "AI pyta, co jest na zdjęciu, zanim przygotuje protokół. Nie opisuje usterki, której nie widać."),
        ("Czy to nadaje się do odbioru mieszkań i lokali na wynajem?", "Tak, ten sam mechanizm działa przy odbiorach mieszkań od wykonawcy i przy przeglądach lokali przez zarządcę najmu. Zmienia się lista branż i adresatów."),
        ("Gdzie są przechowywane zdjęcia?", "Ustalamy to przed startem: na Waszym dysku, w Waszej chmurze albo u mnie z określonym czasem przechowywania. Zdjęcia z obchodu są Wasze."),
    ],
    "powiazane": ["asystent-ai-z-telefonu", "porownanie-ofert-wykonawcow", "ofertowanie", "kosztorysy"],
    "blog": [("/blog/testy-niezawodnosci-workflow-ai", "Testy niezawodności workflow AI: co sprawdzić przed startem")],
    "cta": "Chcę protokół w swoim szablonie",
}

POROWNANIE = {
    "slug": "porownanie-ofert-wykonawcow",
    "title": "Porównanie ofert wykonawców i kosztorysów | J-SOFT",
    "description": "Zestawiam oferty i kosztorysy wykonawców w różnych formatach pozycja po pozycji: braki, błędy w sumach i jednostkach, podsumowanie do decyzji.",
    "eyebrow": "Porównanie ofert",
    "h1": "Porównanie ofert wykonawców<br><em>pozycja po pozycji.</em>",
    "hero": "Trzy oferty w trzech formatach zamieniam w jedno zestawienie, z którego widać, gdzie naprawdę jest różnica w cenie.",
    "service_type": "Porównanie ofert i kosztorysów wykonawców",
    "answer": "Zbieram oferty i kosztorysy od kilku wykonawców, w różnych formatach (PDF, Excel, wydruk z programu kosztorysowego), i układam je w jedno zestawienie pozycja po pozycji, na tle przedmiaru. Dostajesz arkusz z różnicami, brakującymi pozycjami, błędami w sumach i jednostkach oraz jednostronicowe podsumowanie do decyzji. Usługa jest dla generalnych wykonawców, inwestorów i zarządców wspólnot mieszkaniowych.",
    "facts": [
        ("Dla kogo", "Generalni wykonawcy, inwestorzy, zarządcy wspólnot"),
        ("Na wejściu", "Oferty i kosztorysy wykonawców, najlepiej z przedmiarem"),
        ("Na wyjściu", "Arkusz porównawczy z flagami i podsumowanie na jedną stronę"),
        ("Cena", "Stała za zestawienie, ustalana przed startem"),
    ],
    "sections": [
        ("Dlaczego najtańsza oferta nie zawsze jest najtańsza?", """
<p>Bo różnica w sumie często siedzi w jednej albo dwóch pozycjach, brakującym zakresie albo błędzie. Pokazuję to na przykładzie, który przygotowałem do prezentacji:</p>
<div class="svc-table-wrap"><table>
<thead><tr><th></th><th>Na pierwszy rzut oka</th><th>Po zestawieniu pozycja po pozycji</th></tr></thead>
<tbody>
<tr><td>Oferta B</td><td>o 17% tańsza od oferty A</td><td>brakuje w niej jednej pozycji, suma nie zgadza się z kwotą w ofercie, a cała przewaga siedzi w jednej pozycji obmiarowej. Bez niej oferta B jest o 19,4% droższa od oferty A</td></tr>
<tr><td>Oferta C</td><td>najdroższa</td><td>jedna pozycja wyceniona w złej jednostce</td></tr>
</tbody></table></div>
<p class="svc-note">Dane przykładowe: przedmiar (27 pozycji) pochodzi z publicznego przetargu na przebudowę drogi gminnej, ceny w ofertach są modelowane, bo rozbicia prawdziwych ofert na pozycje się nie publikuje.</p>"""),
        ("Co jest w zestawieniu?", """
<p>Arkusz Excel z kilkoma zakładkami:</p>
<ul>
<li><strong>Podsumowanie</strong>: sumy ofert, ich kolejność i kolejność po korektach,</li>
<li><strong>Pozycje</strong>: każda pozycja przedmiaru obok cen wszystkich wykonawców,</li>
<li><strong>Flagi</strong>: braki, pozycje dodatkowe, inne jednostki, ceny odstające od pozostałych, niezgodne sumy, każda z numerem pozycji,</li>
<li><strong>Działy</strong>: porównanie po działach robót,</li>
<li><strong>Wrażliwość</strong>: jak zmieni się wynik, jeśli ilości obmiarowe okażą się inne.</li>
</ul>
<p>Do tego jedna strona podsumowania, którą można wkleić do maila albo dołączyć do dokumentów zebrania.</p>"""),
        ("Jakie formaty ofert da się porównać?", """
<p>PDF z tekstem, Excel i CSV oraz wydruki kosztorysów z programów kosztorysowych zapisane do PDF. Skany słabej jakości też, ale ich odczyt sprawdzam ręcznie. Oferty ryczałtowe bez rozbicia na pozycje da się porównać tylko na poziomie zakresu, sum i warunków, bez analizy cen jednostkowych.</p>"""),
        ("Jak to wykorzystać przy wyborze wykonawcy we wspólnocie?", """
<p>Zestawienie na jedną stronę pokazuje obok siebie zakres, cenę, termin, gwarancję i różnice między ofertami. Zarząd albo zarządca może je dołączyć do materiałów na zebranie lub do projektu uchwały, żeby właściciele głosowali nad porównywalnymi liczbami. Decyzja o wyborze wykonawcy należy do wspólnoty.</p>"""),
        ("Czy sprawdzacie też umowę z wykonawcą?", """
<p>Mogę zestawić umowę z podwykonawcą z umową główną i wypisać różnice: kary umowne i ich limity, okres gwarancji, terminy płatności, sposób rozliczenia, waloryzację. W przykładzie przygotowanym do prezentacji (wzór umowy z publicznego przetargu i krótka umowa podwykonawcza na to samo zadanie) takich rozbieżności było 16, każda z cytatem paragrafu. To lista do sprawdzenia przez prawnika, a nie porada prawna. Więcej przy <a href="/analiza-swz">analizie SWZ</a>.</p>"""),
    ],
    "nie": [
        "Nie wybiera wykonawcy. Pokazuje różnice, decyzja jest po Waszej stronie.",
        "Nie ocenia wiarygodności firmy ani jakości jej robót.",
        "Nie wycenia brakujących pozycji „z głowy”. Oznacza je i pokazuje, ile mogą zmienić wynik.",
        "Nie jest poradą prawną. Rozbieżności w umowach to lista do sprawdzenia przez prawnika.",
    ],
    "kroki": [
        ("Oferty i przedmiar", "Przesyłasz oferty, które macie, i przedmiar albo opis zakresu, na który były składane."),
        ("Wycena i termin", "Po zobaczeniu dokumentów podaję stałą cenę i termin zestawienia."),
        ("Zestawienie", "Arkusz z flagami i podsumowanie na jedną stronę."),
        ("Pytania do wykonawców", "Na życzenie lista pytań do każdego wykonawcy o braki i niejasności."),
    ],
    "cena": CENA_TODO + """
<p><strong>Stała cena za jedno zestawienie, podawana przed startem.</strong> Zależy od liczby ofert, liczby pozycji i formatu dokumentów: porównanie trzech ofert w Excelu to inna praca niż pięciu skanów. Wycenę dostajesz po zobaczeniu dokumentów.</p>""",
    "faq": [
        ("Ile ofert można porównać?", "Tyle, ile macie. Cena rośnie z liczbą ofert i pozycji, więc podaję ją po zobaczeniu dokumentów."),
        ("Co jeśli wykonawcy wycenili różne zakresy?", "To jedna z najczęstszych przyczyn różnic w cenie. Brakujące i dodatkowe pozycje są oznaczone osobno, a podsumowanie pokazuje, jak zmienia się kolejność ofert po wyrównaniu zakresu."),
        ("Czy potrzebuję przedmiaru?", "Najlepiej tak, bo jest wspólnym wzorcem. Bez przedmiaru buduję wspólną listę pozycji z samych ofert, ale wtedy łatwiej przeoczyć zakres, którego nie wycenił nikt."),
        ("Czy oferty wykonawców są u Ciebie bezpieczne?", "Oferty traktuję jako poufne. Sposób przekazania i czas przechowywania ustalamy przed startem, a po zakończeniu pracy pliki usuwam."),
        ("Czym to się różni od kontroli kosztorysu?", "Porównanie zestawia kilka ofert ze sobą. <a href=\"/kosztorysy\">Kontrola kosztorysu</a> sprawdza jeden kosztorys lub przedmiar względem dokumentacji projektowej."),
    ],
    "powiazane": ["kosztorysy", "analiza-swz", "ofertowanie", "protokol-usterek"],
    "blog": [("/blog/testy-niezawodnosci-workflow-ai", "Testy niezawodności workflow AI: co sprawdzić przed startem")],
    "cta": "Opisz, jakie oferty chcesz porównać",
}


ASYSTENT = {
    "slug": "asystent-ai-z-telefonu",
    "title": "Agent AI: zlecanie zadań przez komunikator | J-SOFT",
    "description": "Zdjęcie i jedno zdanie na Telegram, a dokument powstaje sam: protokół przyjęcia pojazdu, raport z serwisu, protokół zdawczo-odbiorczy, notatka.",
    "eyebrow": "Agent AI: zlecanie zadań przez komunikator",
    "h1": "Zlecasz z telefonu.<br><em>Dokumenty powstają w trakcie.</em>",
    "hero": "Na budowie, w warsztacie, w trasie, u klienta: zdjęcie i jedno zdanie na czat, a dokument czeka, zanim wrócisz do biura. Bez osobnej aplikacji.",
    "service_type": "Agent AI zlecany z telefonu",
    "answer": "Agent AI to program, któremu zlecasz zadania przez komunikator w telefonie: wysyłasz na czat zdjęcia, notatki głosowe i krótkie polecenia. Agent działa na komputerze w Waszej firmie albo u mnie, od razu przetwarza materiał, korzysta z Waszych wzorów, danych i programów i odsyła gotowe pliki (PDF, XLSX, pisma) na ten sam czat. Nie trzeba instalować osobnej aplikacji. To rozwiązanie dla osób, które pracują w terenie: na budowie, w warsztacie, w trasie i u klienta, w różnych branżach.",
    "facts": [
        ("Dla kogo", "Praca w terenie: budowa, warsztat, serwis, transport, najem, handel"),
        ("Na wejściu", "Zdjęcia, głosówki i krótkie polecenia z telefonu"),
        ("Na wyjściu", "Gotowe pliki na czacie: PDF, XLSX, pisma"),
        ("Cena", "Stała, ustalana przed startem"),
    ],
    "sections": [
        ("Co można zlecić z telefonu?", """
<h3>Przykład, który działa: protokół usterek</h3>
<p>Protokół usterek to tylko przykład. Z obchodu wysyłasz zdjęcia z podpisem i głosówki, a na koniec dostajesz protokół PDF, listę usterek w Excelu i osobne PDF-y dla podwykonawców. Mam działające demo na fikcyjnej firmie. Szczegóły: <a href="/protokol-usterek">protokół usterek ze zdjęć i głosówek</a>.</p>
<h3>Tak samo można zlecić z telefonu inne zadania</h3>
<p>Poniższe zastosowania ustalamy pod konkretną firmę:</p>
<ul>
<li><strong>Szkic oferty ze zdjęcia zapytania albo rysunku</strong>: lista wymagań, braki i wstępna kalkulacja z Waszego cennika. Zobacz <a href="/ofertowanie">ofertowanie z AI</a>.</li>
<li><strong>Notatka ze spotkania z głosówki</strong>: ustalenia, zadania i terminy w jednym dokumencie.</li>
<li><strong>Zestawienie faktur „na teraz”</strong> albo pytanie „czy X już zapłacił?”: odpowiedź z danych z KSeF i wyciągu. Zobacz <a href="/ksef">faktury z KSeF</a> i <a href="/rozrachunki">rozrachunki</a>.</li>
</ul>
<p class="svc-note">Działającym demo jest dziś tylko protokół usterek. Pozostałe zastosowania to kierunki, które budujemy pod konkretną firmę, na jej wzorach i danych.</p>"""),
        ("Przykłady z różnych branż", """
<p>Schemat jest wszędzie ten sam: jedno zdjęcie i jedno zdanie na czat, a dokument powstaje sam. Kilka przykładów:</p>
<div class="svc-table-wrap"><table>
<thead><tr><th>Branża</th><th>Wysyłasz z telefonu</th><th>Dostajesz</th></tr></thead>
<tbody>
<tr><td>Warsztat samochodowy: wymiana części</td><td>zdjęcie starej i nowej części oraz „Passat WX12345, klocki przód, 87 tys. km”</td><td>wpis do historii serwisowej auta, protokół wymiany dla klienta, pozycja do faktury</td></tr>
<tr><td>Warsztat: przyjęcie auta</td><td>kilka zdjęć karoserii, licznika i poziomu paliwa</td><td>protokół przyjęcia pojazdu z widocznymi uszkodzeniami i datą, mniej sporów przy odbiorze</td></tr>
<tr><td>Serwis klimatyzacji, pomp ciepła, kotłów</td><td>zdjęcie tabliczki znamionowej i głosówka</td><td>raport z serwisu ze zdjęć, lista zaleceń dla klienta, przypomnienie o kolejnym terminie</td></tr>
<tr><td>Elektryk, instalator</td><td>zdjęcia wykonanej instalacji i „zużyte: 30 m YDY 3x2,5, 4 gniazda”</td><td>protokół wykonania prac i lista materiałów do rozliczenia</td></tr>
<tr><td>Zarządca najmu, mieszkania na krótki termin</td><td>zdjęcia liczników i stanu lokalu</td><td>protokół zdawczo-odbiorczy mieszkania ze stanami liczników</td></tr>
<tr><td>Wypożyczalnia sprzętu</td><td>zdjęcia przy wydaniu i przy zwrocie</td><td>protokół z porównaniem stanu przed i po</td></tr>
<tr><td>Transport</td><td>zdjęcie CMR albo uszkodzonego ładunku; zdjęcie paragonu za paliwo</td><td>notatka szkodowa z datą i miejscem; rozliczenie trasy</td></tr>
<tr><td>Magazyn: przyjęcie dostawy</td><td>zdjęcie WZ i „brak 2 kartonów”</td><td>protokół rozbieżności dla dostawcy</td></tr>
<tr><td>Gastronomia i sklep</td><td>zdjęcie faktury od dostawcy albo spis z natury głosówką</td><td>zestawienie kosztów i stanów, <a href="/marza-gastronomia">marża na produkcie</a></td></tr>
<tr><td>Handlowiec w terenie</td><td>zdjęcie wizytówki i głosówka po spotkaniu</td><td>notatka ze spotkania, zadania i kontakt do CRM albo arkusza</td></tr>
<tr><td>Sprzątanie, ogrodnictwo</td><td>zdjęcia przed i po oraz adres</td><td>raport z wykonania usługi dla zleceniodawcy</td></tr>
<tr><td>Właściciel firmy</td><td>„czy X już zapłacił?” albo zdjęcie paragonu</td><td>odpowiedź z danych albo koszt dopisany do zestawienia (<a href="/rozrachunki">rozrachunki</a>, <a href="/ksef">faktury z KSeF</a>)</td></tr>
</tbody></table></div>
<p class="svc-note">To możliwe zastosowania, które ustalamy pod konkretną firmę, na jej wzorach i danych. Działającym demo jest dziś protokół usterek. Dokumenty z tabeli to dokumentacja zdjęciowa w terenie i dokumenty robocze. Nie zastępują wpisów ani dokumentów, które firma musi prowadzić na podstawie przepisów, chyba że ustali to sama ze swoim doradcą.</p>"""),
        ("Jak to działa technicznie?", """
<ol>
<li>Wysyłasz z telefonu zdjęcie, głosówkę albo polecenie na czat w komunikatorze.</li>
<li>Agent na komputerze odbiera wiadomość. Głosówkę zamienia na tekst, zdjęcia opisuje, polecenie dopasowuje do ustalonego zadania.</li>
<li>Przygotowuje dokument na Waszych wzorach i danych, np. w szablonie protokołu albo z Waszego cennika.</li>
<li>Gotowe pliki wracają na ten sam czat. Możesz je przejrzeć na telefonie i przesłać dalej.</li>
</ol>"""),
        ("Jaki komunikator?", """
<p>W wersji, którą pokazuję, Telegram. Działa na każdym telefonie i obsługuje zdjęcia, głosówki i pliki. Inny komunikator jest do ustalenia, jeśli firma już z jakiegoś korzysta i da się go podłączyć.</p>"""),
        ("Gdzie są dane i czy wychodzą poza firmę?", """
<p>Ustalamy to przed startem, bo zależy od wariantu. Agent i pliki mogą być na komputerze w Waszej firmie albo u mnie. Wiadomości przechodzą przez serwery komunikatora. Treść, którą agent analizuje (tekst i zdjęcia), trafia do modelu AI u dostawcy, w biznesowej usłudze, której umowa wyklucza trenowanie modeli na Waszych danych. Dokumentów, które nie mogą opuścić firmy, nie wysyłamy przez czat. Taki zakres ustalamy na początku.</p>"""),
        ("Co agent robi sam, a co zatwierdza człowiek?", """
<p>Agent przygotowuje dokumenty i odpowiada na czacie. Nie wysyła pism do podwykonawców ani klientów, nie składa ofert i nie zleca płatności. Te kroki robi człowiek po przejrzeniu plików. Dzięki temu pomyłka agenta kończy się poprawką w dokumencie, a nie wysłanym pismem.</p>"""),
        ("Co, gdy agent nie zrozumie polecenia?", """
<p>Dopytuje na czacie, zwykle jednym pytaniem z gotowymi odpowiedziami do wyboru, np. „Którego obiektu dotyczy zdjęcie?”. Gdy zdjęcie jest nieczytelne, pyta, co na nim jest, zamiast zgadywać. Możesz też odpisać „rób”, a agent przygotuje dokument i oznaczy miejsca do uzupełnienia.</p>"""),
    ],
    "nie": [
        "Nie wysyła pism, ofert ani maili na zewnątrz i nie zleca płatności. Przygotowuje pliki do decyzji człowieka.",
        "Nie ocenia stanu technicznego ani przyczyn usterek. Opisuje to, co widać i co zostało powiedziane.",
        "Nie wymyśla danych, których nie ma w materiałach. Braki zostają pytaniem albo miejscem do uzupełnienia.",
        "Nie działa bez ustalonych zadań i wzorów. Na start wybieramy jedno albo dwa zadania.",
    ],
    "kroki": [
        ("Jedno zadanie na start", "Wybieramy pracę, która dziś czeka na powrót do biura, np. protokół z obchodu, protokół przyjęcia pojazdu albo notatkę ze spotkania. Pierwsza rozmowa jest bezpłatna."),
        ("Wzory i dane", "Wasze szablony, listy (podwykonawcy, klienci, cennik) i zasady: co agent robi sam, o co pyta."),
        ("Próba w terenie", "Kilka prawdziwych zleceń z telefonu, poprawki wzorów i pytań."),
        ("Kolejne zadania", "Gdy pierwsze działa, dokładamy następne, np. ofertowanie albo zestawienia faktur."),
    ],
    "cena": CENA_TODO + """
<p><strong>Stała cena za wdrożenie pierwszego zadania</strong> i stała kwota miesięczna za utrzymanie, ustalane przed startem. Zależą od liczby zadań, wzorów i tego, czy agent działa na komputerze w Waszej firmie, czy u mnie.</p>""",
    "faq": [
        ("W jakich branżach to działa?", "Wszędzie tam, gdzie ktoś w terenie robi zdjęcia i notatki, a potem w biurze przepisuje je do dokumentu: budownictwo, warsztaty samochodowe, serwis urządzeń, instalatorzy, transport, magazyny, najem, gastronomia, handel. Działającym demo jest protokół usterek, a inne zadania ustalamy pod konkretną firmę."),
        ("Czy trzeba instalować aplikację?", "Nie. Wystarczy komunikator na telefonie. W wersji, którą pokazuję, to Telegram."),
        ("Czy agent działa, gdy komputer jest wyłączony?", "Nie. Agent działa na komputerze albo serwerze, który musi być włączony. Dlatego ustalamy, gdzie ma działać: w firmie albo u mnie."),
        ("Czy kilka osób może zlecać zadania?", "Tak, jeśli ustalimy, kto ma dostęp do czatu i do jakich zadań. Każde zlecenie jest zapisane razem z datą i godziną."),
        ("Czy mogę zobaczyć, jak to działa?", "Tak. Na rozmowie pokazuję obchód z protokołem usterek: wysyłam zdjęcia i głosówki z telefonu, a pliki wracają na czat."),
        ("Czym to się różni od ChatGPT w telefonie?", "ChatGPT odpowiada w rozmowie, ale nie zna Waszych wzorów, list podwykonawców ani cennika i nie odda gotowego pliku w Waszym formacie. Agent jest ustawiony pod konkretne zadania w firmie i pracuje na Waszych danych."),
    ],
    "powiazane": ["protokol-usterek", "ofertowanie", "ksef", "rozrachunki"],
    "blog": [("/blog/testy-niezawodnosci-workflow-ai", "Testy niezawodności workflow AI: co sprawdzić przed startem"),
             ("/blog/mapa-uzycia-ai-w-firmie", "Mapa użycia AI w firmie: od narzędzi do kontroli procesu")],
    "cta": "Opisz, co chcesz zlecać z telefonu",
}

P1 = [ASYSTENT, OFERTOWANIE, PROTOKOL, POROWNANIE]
