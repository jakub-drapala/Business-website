/* Formularz kontaktowy (EmailJS). Logika przeniesiona z inline <script> dla scislego CSP. */
(function () {
  'use strict';
  var form = document.getElementById('contact-form');
  if (!form) return;
  /* ?temat=<slug> z podstron usług: temat, pytanie i podpowiedź pod konkretną usługę */
  var TEMATY = {
    'wideo': ['Piosenka / klip', 'Co chcesz pokazać w filmie?', 'Np. rolka 30 s o nowej usłudze na Instagram i TikTok, klimat na wesoło. Albo piosenka na 20-lecie firmy z historiami z pracy.'],
    'asystent-ai-z-telefonu': ['Agent AI: zlecanie zadań przez komunikator', 'Co chcesz zlecać z telefonu?', 'Np. kierownik robi obchody na trzech budowach, protokoły i pisma do podwykonawców powstają wieczorem w biurze.'],
    'ofertowanie': ['Ofertowanie', 'Jak dziś przygotowujecie oferty?', 'Np. zapytania przychodzą mailem z rysunkiem w PDF, jedna osoba liczy materiał w Excelu, miesięcznie kilkadziesiąt zapytań.'],
    'protokol-usterek': ['Protokół usterek', 'Jak dziś wyglądają obchody i protokoły?', 'Np. kierownik robi zdjęcia telefonem, wieczorem przepisuje usterki do Excela i wysyła podwykonawcom mailem.'],
    'porownanie-ofert-wykonawcow': ['Porównanie ofert', 'Jakie oferty chcesz porównać?', 'Np. trzy oferty na termomodernizację, dwie w PDF i jedna w Excelu, jest przedmiar od projektanta.'],
    'analiza-swz': ['Analiza SWZ', 'Który przetarg i na kiedy?', 'Np. link do postępowania na platformie zakupowej, termin składania ofert, czy startujecie sami czy z partnerem.'],
    'kosztorysy': ['Kosztorys / przedmiar', 'Co trzeba sporządzić lub sprawdzić?', 'Np. przedmiar z przetargu na halę, chcemy wiedzieć, czego w nim brakuje względem projektu.'],
    'ksef': ['Faktury z KSeF', 'Jak dziś wygląda obieg faktur?', 'Np. księgowość prowadzi biuro, a u nas jedna osoba opisuje faktury z KSeF i przygotowuje przelewy.'],
    'formaty-bankowe-iso-20022': ['Formaty bankowe ISO 20022', 'Jakie formaty i jaki bank Was dotyczą?', 'Np. eksport przelewów z ERP do pliku, bank zapowiedział wycofanie pain.001.001.03.'],
    'rozrachunki': ['Rozrachunki', 'Jak dziś rozliczacie wpłaty?', 'Np. co miesiąc kilkadziesiąt wpłat, których program nie rozliczył sam, wyjaśniamy je ręcznie.'],
    'audyt-faktur-ksef': ['Audyt faktur z KSeF', 'Jakie faktury i za jaki okres?', 'Np. ok. 300 faktur kosztowych miesięcznie, trzy oddziały, chcemy sprawdzić ostatni kwartał.'],
    'marza-gastronomia': ['Marża w gastronomii', 'Opisz swój lokal', 'Np. pub, kasa z raportem sprzedaży, piwo z kegów od dwóch dostawców, chcemy wiedzieć, na czym zarabiamy.'],
    'obsluga-zapytan-i-reklamacji': ['Zapytania i reklamacje', 'Co przychodzi do Waszej skrzynki?', 'Np. jedna skrzynka biuro@, zapytania ofertowe, reklamacje i pytania o status zamówień, obsługują ją dwie osoby.'],
    'narzedzia-na-zamowienie': ['Narzędzie na zamówienie', 'Jaki proces chcesz usprawnić?', 'Np. co tydzień ręcznie składamy raport z trzech programów do jednego Excela.'],
    'szkolenia-ai': ['Szkolenie z AI', 'Kogo chcesz przeszkolić?', 'Np. 8 osób z biura i działu handlowego, część korzysta już z ChatGPT, chcemy szkolenie na miejscu w firmie.'],
    'baza-wiedzy-ai': ['Baza wiedzy z AI', 'Czego szukacie w dokumentach?', 'Np. handlowcy pytają o warunki gwarancji i cenniki, odpowiedzi są w kilkudziesięciu plikach.']
  };
  var temat = (window.location.search.match(/[?&]temat=([a-z0-9-]+)/) || [])[1];
  if (temat && TEMATY.hasOwnProperty(temat)) {
    var subject = document.getElementById('subject');
    var message = document.getElementById('message');
    var label = document.querySelector('label[for="message"]');
    if (subject && !subject.value) subject.value = TEMATY[temat][0];
    if (label) label.textContent = TEMATY[temat][1];
    if (message) message.placeholder = TEMATY[temat][2];
  }
  if (typeof emailjs !== 'undefined') {
    emailjs.init('ZOBwl7GMNRPwk_VRu');
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var btn = document.getElementById('submit-btn');
    if (typeof emailjs === 'undefined') {
      btn.textContent = 'Moduł wysyłki nie działa — napisz na jakubdrapala@gmail.com';
      return;
    }
    btn.textContent = 'Wysyłanie...';
    btn.disabled = true;
    emailjs.sendForm('service_3ae2jx4', 'template_tkwp64l', form)
      .then(function () {
        btn.textContent = 'Wysłano! ✓';
      }, function (error) {
        btn.textContent = 'Błąd — spróbuj ponownie';
        btn.disabled = false;
        console.error('EmailJS error:', error);
      });
  });
})();
