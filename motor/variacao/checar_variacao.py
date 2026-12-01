"""Confere se a pauta da semana está variada antes de gastar crédito.
Uso: python3 motor/variacao/checar_variacao.py motor/posts/semana_AAAA_MM_DD.csv
Regras em motor/variacao/VARIACAO.md. Sai com código 1 se tiver ERRO."""
import csv, sys, os, datetime as dt, re, unicodedata
from collections import Counter
AQUI = os.path.dirname(os.path.abspath(__file__))
def norm(s):
    s = unicodedata.normalize('NFKD', s.lower()); s = ''.join(c for c in s if not unicodedata.combining(c))
    STOP = {'motion','quiz','resposta','story','queen','tela','hoje','feed','prova','provas','questao','questoes','semana','dica','contagem','isso','aquilo','medqueen','com','sem'}
    return set(w for w in re.findall(r'[a-z0-9-]+', s) if len(w) > 3 and w not in STOP)
def ler(p): return list(csv.DictReader(open(p, encoding='utf-8')))
plano = ler(sys.argv[1]); reg = ler(os.path.join(AQUI, 'registro.csv'))
erros, avisos = [], []
feed = sorted([r for r in plano if r['slot'] in ('feed',)], key=lambda r: (r['data'], r['hora']))
car = [r for r in feed if r['formato'] != 'reel']
# 1. layout
for a, b in zip(feed, feed[1:]):
    if a['layout'] == b['layout'] and a['formato'] != 'reel':
        erros.append(f"layout {a['layout']} em dois feeds seguidos ({a['data']} e {b['data']})")
c = Counter(r['layout'] for r in car)
for k, v in c.items():
    if v > 2: erros.append(f"layout {k} usado {v} vezes na semana (máx 2)")
if c.get('L01', 0) > 1: erros.append(f"L01 (título + 3 cards) usado {c['L01']} vezes (máx 1)")
# 2. pilares
p = Counter(r['pilar'] for r in feed)
cota = {'VENDA': 3, 'ESTUDO': 2, 'CALENDARIO': 1, 'MARCA': 1}
for k, v in cota.items():
    if p.get(k, 0) < v: erros.append(f"pilar {k}: {p.get(k,0)} (mínimo {v})")
if p.get('ESTUDO', 0) > 3: avisos.append(f"ESTUDO com {p['ESTUDO']} feeds: está puxando pro conteúdo de sempre")
# 3. ganchos
g = Counter(r['gancho'] for r in feed)
for k, v in g.items():
    if v > 2: erros.append(f"gancho {k} {v} vezes (máx 2)")
for a, b in zip(feed, feed[1:]):
    if a['gancho'] == b['gancho']: erros.append(f"gancho {a['gancho']} em dois feeds seguidos ({a['data']} e {b['data']})")
if sum('o que cai na prova' in r['tema'].lower() for r in plano) > 1: erros.append('"o que cai na prova" mais de 1 vez')
# 4. séries
s = Counter(r['serie'] for r in plano if r['serie'])
for k, v in s.items():
    if v > 1: erros.append(f"série '{k}' {v} vezes na semana (máx 1)")
# 5. Queen
q = [r for r in feed if r['queen_pose']]
if not 3 <= len(q) <= 4: erros.append(f"Queen em {len(q)} feeds (tem que ser 3 ou 4)")
poses = [r['queen_pose'] for r in plano if r['queen_pose']]
for k, v in Counter(poses).items():
    if v > 1: erros.append(f"pose {k} da Queen repetida {v} vezes")
dias_q = sorted({dt.date.fromisoformat(r['data']) for r in q})
for a, b, c3 in zip(dias_q, dias_q[1:], dias_q[2:]):
    if (c3 - a).days == 2: erros.append(f"Queen 3 dias seguidos no feed ({a}..{c3})")
# 6. tema repetido em 28 dias
ini = min(dt.date.fromisoformat(r['data']) for r in plano)
rec = [r for r in reg if (ini - dt.date.fromisoformat(r['data'])).days <= 28]
for r in plano:
    w = norm(r['tema'])
    for o in rec:
        ow = norm(o['tema'])
        if w and ow and len(w & ow) / min(len(w), len(ow)) >= 0.6:
            erros.append(f"tema parecido com post de {o['data']}: '{r['tema']}' x '{o['tema']}'"); break
# 7. CTA de comentário
for r in plano:
    if re.search(r'\bcoment[ea]', r.get('cta', '') + ' ' + r['tema'], re.I):
        erros.append(f"CTA de comentário em {r['data']} {r['hora']} (proibido por enquanto)")
# 8. stories
st = [r for r in plano if r['slot'] == 'story']
por_dia = {}
for r in st: por_dia.setdefault(r['data'], []).append(r['tipo_story'])
for d, ts in por_dia.items():
    if len(ts) != len(set(ts)): erros.append(f"stories de {d} repetem tipo: {ts}")
ct = Counter(r['tipo_story'] for r in st)
for k, v in ct.items():
    if v > 4: erros.append(f"story {k} {v} vezes na semana (máx 4)")
if st and ct.get('S6', 0) < 2: erros.append(f"story S6 (tela do produto) só {ct.get('S6',0)} vez(es), mínimo 2")
dias = sorted(por_dia)
for d in dias:
    if 'S1' in por_dia[d]:
        nx = str(dt.date.fromisoformat(d) + dt.timedelta(days=1))
        if 'S2' not in por_dia.get(nx, []): avisos.append(f"quiz S1 de {d} sem resposta S2 em {nx}")
print(f"{len(feed)} feeds, {len(st)} stories | layouts {dict(c)} | pilares {dict(p)} | ganchos {dict(g)}")
for a in avisos: print('AVISO:', a)
for e in erros: print('ERRO:', e)
print('OK' if not erros else f'{len(erros)} erro(s): ajustar a pauta antes de gerar')
sys.exit(1 if erros else 0)
