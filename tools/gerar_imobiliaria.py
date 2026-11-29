"""Gera /imobiliaria-antonio-carlos a partir do index.html principal.
Rode depois de qualquer mudança no index.html:  python3 tools/gerar_imobiliaria.py"""
import re, os, urllib.parse
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'imobiliaria-antonio-carlos'
URL = f'https://a2nconstrutora.netlify.app/{SLUG}'
NUM_ORIG, NUM_NOVO = '5548996615473', '5548999474958'
FONE_ORIG, FONE_NOVO = '(48) 99661-5473', '(48) 99947-4958'
MSG = f'Olá! Vi a casa no site e gostaria de mais informações sobre ela: {URL}'

s = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
# links de WhatsApp: novo número e nova mensagem
s, n = re.subn(r'https://wa\.me/' + NUM_ORIG + r'\?text=[^"]*', 'https://wa.me/' + NUM_NOVO + '?text=' + urllib.parse.quote(MSG), s)
assert n >= 4, n
assert FONE_ORIG in s
s = s.replace(FONE_ORIG, FONE_NOVO)
assert NUM_ORIG not in s
# preview de compartilhamento aponta para a página do corretor
s = s.replace('<meta property="og:url" content="https://a2nconstrutora.netlify.app/">', f'<meta property="og:url" content="{URL}">')
s = s.replace('<link rel="canonical" href="https://a2nconstrutora.netlify.app/">', f'<link rel="canonical" href="{URL}">')
assert URL in s
# caminhos das imagens passam a ser absolutos (a página fica numa subpasta)
s = re.sub(r'(["\'`(])img/', r'\1/img/', s)
os.makedirs(os.path.join(ROOT, SLUG), exist_ok=True)
open(os.path.join(ROOT, SLUG, 'index.html'), 'w', encoding='utf-8').write(s)
print(f'ok: {n} links de WhatsApp -> {NUM_NOVO}')
