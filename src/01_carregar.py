"""Etapa 1: reúne os registros dos cinco fichamentos regionais (833 registros)."""
import json
from comum import DADOS, RES, REGIOES

def uf(d):
    for k in ('UF de origem', 'UF_pasta', 'UF da pasta', 'pasta_uf'):
        if d.get(k):
            return d[k]

linhas = []
for reg, arq in REGIOES.items():
    for d in json.load(open(DADOS / arq, encoding='utf-8'))['decisoes']:
        d = dict(d); d['_reg'] = reg; d['_uf'] = uf(d); linhas.append(d)
json.dump(linhas, open(RES / '01_registros.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('registros:', len(linhas))
