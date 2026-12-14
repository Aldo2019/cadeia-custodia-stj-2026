"""Executa o pipeline completo: python executar.py"""
import runpy, sys
from pathlib import Path
src = Path(__file__).resolve().parent / 'src'
sys.path.insert(0, str(src))
for etapa in ['01_carregar.py', '02_harmonizar.py', '03_analisar.py', '04_figuras.py']:
    print(f'== {etapa}')
    runpy.run_path(str(src / etapa), run_name='__main__')
