// Cloudflare Pages. Logujemy wyłącznie wartości znane aplikacji.
const events = new Set(['click_phone', 'click_email', 'download_example', 'contact_link',
  'view_demo', 'contact_start', 'generate_lead', 'contact_error']);
const sources = new Set(['google', 'wizytowka', 'youtube', 'wewnetrzne', 'inne']);
const topics = new Set(['konsultacja', 'pilotaz', 'wideo', 'asystent-ai-z-telefonu', 'ofertowanie',
  'protokol-usterek', 'porownanie-ofert-wykonawcow', 'analiza-swz', 'kosztorysy', 'ksef',
  'formaty-bankowe-iso-20022', 'rozrachunki', 'audyt-faktur-ksef', 'marza-gastronomia',
  'obsluga-zapytan-i-reklamacji', 'narzedzia-na-zamowienie', 'szkolenia-ai', 'baza-wiedzy-ai']);
const files = new Set(['protokol.pdf', 'protokol.docx', 'iso-20022.pdf', 'usterki.xlsx',
  'stolarka.pdf', 'posadzki.pdf', 'tynki.pdf', 'lokatorium.pdf', 'lokatorium.xlsx']
  .map(name => '/przyklady/' + name));
const pages = new Set(['/', '/kontakt', '/uslugi', '/o-mnie', '/demo-ksef', '/wideo-ai', '/realizacje',
  '/blog/kontrola-pliku-przelewow-pain-001', '/blog/nierozliczone-wplaty-5-przyczyn', '/blog/baza-wiedzy-firmowa-z-ai',
  ...Array.from(topics, topic => '/' + topic)]);

export async function onRequestPost({request, env}) {
  const size = Number(request.headers.get('content-length'));
  if (request.headers.get('origin') !== new URL(request.url).origin || !size || size > 512)
    return new Response(null, {status: 400});
  const data = await request.json().catch(() => null);
  if (!data || !events.has(data.event) || !sources.has(data.source))
    return new Response(null, {status: 400});
  const page = pages.has(data.page) ? data.page : 'inne';
  const item = files.has(data.item) || topics.has(data.item) ? data.item : '';
  const {event, source} = data;
  // Nie potwierdzaj zapisu po utracie powiązania z Analytics Engine.
  if (!env.EVENTS) return new Response(null, {status: 503});
  env.EVENTS.writeDataPoint({indexes: [event], blobs: [source, page, item], doubles: [1]});
  return new Response(null, {status: 204});
}
