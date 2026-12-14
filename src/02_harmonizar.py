"""Etapa 2: define a unidade de análise (processo) e a janela temporal.

Regras (seção 3.1 do artigo):
- um registro por número de registro no STJ; prioridade: vício reconhecido > mérito apreciado > acórdão mais antigo;
- exclusão dos processos julgados fora de 2026;
- recodificação do processo 2025/0329724-7 (AM) como alegação não apreciada (Súmula 7/STJ).
"""
import json, re, collections as C, datetime as D
from comum import RES

linhas = json.load(open(RES / '01_registros.json', encoding='utf-8'))
dt = lambda s: D.datetime.strptime(s, '%d/%m/%Y')
grupos = C.defaultdict(list)
for r in linhas:
    grupos[r['Nº registro']].append(r)
H = []
for v in grupos.values():
    v = sorted(v, key=lambda r: dt(r['Data julgamento']))
    m = ([r for r in v if r['Nulidade reconhecida?'] in ('Sim', 'Parcial')]
         or [r for r in v if r['Mérito apreciado?'] == 'Sim'] or v)
    H.append(m[0])
for r in H:
    r['_mer'] = r['Mérito apreciado?'] == 'Sim'
    r['_nul'] = r['Nulidade reconhecida?'] in ('Sim', 'Parcial')
    r['_hib'] = bool(re.search('h[íi]brid', r.get('Observações do pesquisador') or '', re.I))
print('processos (todos os anos):', len(H))
H = [r for r in H if r['Data julgamento'].endswith('2026')]
for r in H:
    if r['Nº registro'] == '2025/0329724-7':
        r['_mer'] = False; r['_recod'] = True
json.dump(H, open(RES / '02_processos_2026.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('processos julgados em 2026:', len(H))
