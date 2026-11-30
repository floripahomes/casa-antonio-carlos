"""Gera as páginas dos corretores a partir do index.html principal.
Rode depois de qualquer mudança no index.html:  python3 tools/gerar_paginas.py"""
import re, os, urllib.parse
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://a2nconstrutora.netlify.app'
NUM_ORIG, FONE_ORIG = '5548996615473', '(48) 99661-5473'
# preço diferente por página (padrão R$ 1.250.000)
PRECO = {'jean': ('1.450.000', '1450000', 'og-casa-1450.jpg')}
# slug, número com DDI, número exibido, nome
PAGINAS = [
    ('imobiliaria-antonio-carlos', '5548999474958', '(48) 99947-4958', 'Michel'),
    ('keli',    '5548991674013', '(48) 99167-4013', 'Keli'),
    ('thayse',  '5548988313982', '(48) 98831-3982', 'Thayse'),
    ('carlos',  '5548998336899', '(48) 99833-6899', 'Carlos'),
    ('daniel',  '5548999876199', '(48) 99987-6199', 'Daniel'),
    ('kleber',  '5548984189159', '(48) 98418-9159', 'Kleber'),
    ('kretzer', '5548999308447', '(48) 99930-8447', 'Kretzer'),
    ('jean',    '5547933843733', '(47) 93384-3733', 'Jan'),
    ('pedro',    '5548984737606', '(48) 98473-7606', 'Pedro'),
    ('carbonel', '5548996165218', '(48) 99616-5218', 'Tiago Carbonel'),
    ('rickson',  '5548998441759', '(48) 99844-1759', 'Rickson'),
    ('joao',     '5548988388891', '(48) 98838-8891', 'João'),
    ('pedrohenrique', '5548996937412', '(48) 99693-7412', 'Pedro Henrique'),
    ('amanda',   '5548991285436', '(48) 99128-5436', 'Amanda'),
    ('heitor',   '5548988329969', '(48) 98832-9969', 'Heitor'),
    ('fabio',    '5548996340599', '(48) 99634-0599', 'Fabio'),
    ('alfredo',  '5548984037090', '(48) 98403-7090', 'Alfredo'),
    ('lua',      '5548988196199', '(48) 98819-6199', 'Lua'),
    ('vania',    '5548992469938', '(48) 99246-9938', 'Vânia'),
    ('fabiobito', '5548996496996', '(48) 99649-6996', 'Fábio Bito'),
    ('adriane',  '5548999177755', '(48) 99917-7755', 'Adriane'),
    ('laura',    '5548991460906', '(48) 99146-0906', 'Laura'),
]
src = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
for slug, num, fone, nome in PAGINAS:
    url = f'{BASE}/{slug}'
    msg = f'Olá! Vi a casa no site e gostaria de mais informações sobre ela: {url}'
    s, n = re.subn(r'https://wa\.me/' + NUM_ORIG + r'\?text=[^"]*', 'https://wa.me/' + num + '?text=' + urllib.parse.quote(msg), src)
    assert n >= 4, (slug, n)
    assert FONE_ORIG in s
    s = s.replace(FONE_ORIG, fone)
    assert NUM_ORIG not in s
    s = s.replace(f'<meta property="og:url" content="{BASE}/">', f'<meta property="og:url" content="{url}">')
    # páginas pessoais: não indexar (conteúdo duplicado); o Google indexa só a principal
    s = s.replace(f'<link rel="canonical" href="{BASE}/">', f'<meta name="robots" content="noindex, follow">\n<link rel="canonical" href="{BASE}/">')
    assert url in s
    if slug in PRECO:
        txt, num_val, og = PRECO[slug]
        assert s.count('1.250.000') >= 5 and 'value: 1250000' in s
        s = s.replace('1.250.000', txt).replace('value: 1250000', 'value: ' + num_val).replace('img/og-casa.jpg', 'img/' + og)
    s = re.sub(r'(["\'`(])img/', r'\1/img/', s)
    os.makedirs(os.path.join(ROOT, slug), exist_ok=True)
    open(os.path.join(ROOT, slug, 'index.html'), 'w', encoding='utf-8').write(s)
    print(f'{BASE}/{slug}  ->  {nome} {fone}  ({n} botões)')
