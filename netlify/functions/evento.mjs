// API de Conversões da Meta: repete no servidor os eventos do Pixel.
// O token fica na variável META_CAPI_TOKEN do Netlify (nunca no código).
const PIXEL = '723024560727619';
const SITE = 'https://a2nconstrutora.netlify.app';
const PADRAO = ['PageView', 'Lead', 'Contact'];

export default async (req, context) => {
  if (req.method !== 'POST') return new Response('ok');
  const token = Netlify.env.get('META_CAPI_TOKEN');
  if (!token) return new Response('sem token', { status: 503 });
  let b;
  try { b = await req.json(); } catch { return new Response('json', { status: 400 }); }
  const nome = String(b.event_name || '');
  if (!PADRAO.includes(nome) && !/^(Visita|Lead)_[a-z0-9_]{1,40}$/.test(nome)) return new Response('evento', { status: 400 });
  const url = String(b.url || '').slice(0, 500);
  if (!url.startsWith(SITE)) return new Response('origem', { status: 400 });
  const user_data = { client_ip_address: context.ip, client_user_agent: req.headers.get('user-agent') || '' };
  if (b.fbp) user_data.fbp = String(b.fbp).slice(0, 200);
  if (b.fbc) user_data.fbc = String(b.fbc).slice(0, 300);
  const d = b.dados || {}, custom_data = {};
  for (const k of ['pagina', 'content_name', 'content_category', 'currency']) if (d[k]) custom_data[k] = String(d[k]).slice(0, 100);
  if (Number.isFinite(+d.value)) custom_data.value = +d.value;
  const evento = {
    event_name: nome,
    event_time: Math.floor(Date.now() / 1000),
    event_id: String(b.event_id || '').slice(0, 80),
    event_source_url: url,
    action_source: 'website',
    user_data, custom_data,
  };
  console.log('evento', nome, (b.dados && b.dados.pagina) || '', context.ip);
  const r = await fetch(`https://graph.facebook.com/v24.0/${PIXEL}/events?access_token=${encodeURIComponent(token)}`, {
    method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ data: [evento], ...(/^TEST\w{1,20}$/.test(b.test_event_code || '') ? { test_event_code: b.test_event_code } : {}) }),
  });
  if (!r.ok) console.log('Meta CAPI erro', r.status, (await r.text()).slice(0, 300));
  return new Response(r.ok ? 'ok' : 'erro', { status: r.ok ? 200 : 502 });
};

export const config = { path: '/api/evento' };
