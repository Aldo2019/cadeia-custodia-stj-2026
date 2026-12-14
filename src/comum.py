"""Caminhos e funções comuns ao pipeline."""
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[1]
DADOS = RAIZ / 'dados' / 'fichamentos'
RES = RAIZ / 'resultados'
RES.mkdir(exist_ok=True)
# A ordem de leitura importa apenas para a semente do teste de permutação (03_analisar.py);
# mantenha-a para reproduzir exatamente os p-valores do artigo.
REGIOES = {'Centro-Oeste': 'centro_oeste.json', 'Nordeste': 'nordeste.json', 'Norte': 'norte.json',
           'Sudeste': 'sudeste.json', 'Sul': 'sul.json'}
