# Cadeia de custódia da prova digital no STJ (2026): dados e código

Material de reprodução do artigo *Cadeia de custódia da prova digital no STJ: panorama nacional e a orientação minoritária que atribui ao Estado o ônus da integridade*, submetido à **Revista Brasileira de Criminalística**.

> Repositório anonimizado para avaliação cega. A identificação dos autores será acrescentada após o aceite, com arquivamento e DOI.

## Conteúdo

| Pasta / arquivo | Descrição |
|---|---|
| `dados/fichamentos/` | Fichamentos regionais (Norte, Nordeste, Centro-Oeste, Sudeste, Sul) dos acórdãos recuperados no SCON/STJ: 833 registros codificados com o vocabulário controlado descrito em `docs/livro_de_codigos.md`. |
| `src/01_carregar.py` | Reúne os cinco fichamentos (833 registros). |
| `src/02_harmonizar.py` | Unidade de análise (processo), janela de 2026 e recodificação documentada (824 → 817 processos). |
| `src/03_analisar.py` | Exclui as 10 ações de competência originária (807 processos recursais) e calcula todas as estatísticas do artigo. |
| `src/04_figuras.py` | Figuras 1 e 2. |
| `executar.py` | Executa as quatro etapas em sequência. |
| `resultados/` | Saídas: `03_estatisticas.json`, `03_corpus_807.json`, `03_corpus_807.csv`, `figura1.png`, `figura2.png`. |
| `docs/livro_de_codigos.md` | Facetas, termos, regras de aplicação, definição dos desfechos e dicionário de expressões. |

## Como reproduzir

Requer Python 3.10 ou superior.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python executar.py
```

Saída esperada nas últimas linhas:

```
processos recursais: 807 | mérito apreciado: 330 | vício reconhecido: 16 | nível 1: 12
```

O teste de permutação usa semente fixa (`seed=1`) e a ordem de leitura definida em `src/comum.py`; com ambos preservados, os p-valores coincidem com os do artigo.

## Correspondência com o artigo

| Artigo | Chave em `resultados/03_estatisticas.json` |
|---|---|
| Seção 4.1 e Tab. 1 (regiões) | `n`, `M`, `N`, `Ns`, `ci_tot`, `ci_mer`, `ci_s`, `reg` |
| Tab. 2 (unidades da federação) | `uf`, `uf_het_p` |
| Tab. 3 (tipo de prova) | `tipo`, `tipo_exame_V`, `tipo_nul_p`, `ne_vs_p` |
| Tab. 4 e seção 4.3 (óbices) | `ob`, `ob_outro`, `ob_outro_n` |
| Tab. 5 (indicadores técnicos) | `kw`, `tipo_ne`, `etapa_gen`, `nul_kw` |
| Seção 4.5, Tab. 6, Fig. 1 e 2 (Turmas e relatores) | `turma`, `turma_s`, `sem2`, `semRD`, `sens`, `mh`, `het_t5`, `het_t6`, `rel`, `org` |
| Tab. 7 (motivos da rejeição) | `rej`, `mot`, `rej_prej`, `rej_aut` |
| Seção 4.7 (precedentes) | `par_n`, `par_r` |
| Correção de Holm (seção 3.3) | `holm` |

## Fonte e natureza dos dados

Os acórdãos são documentos públicos do Superior Tribunal de Justiça, obtidos no sistema de Pesquisa de Jurisprudência (SCON) com a expressão de busca reproduzida na seção 3.1 do artigo, entre 11 e 13/12/2026. Os fichamentos registram campos de identificação dos processos e a codificação feita sobre os espelhos e as ementas; o pré-preenchimento foi feito com apoio de ferramenta de IA generativa e conferido pelos autores, conforme a declaração do artigo.

## Licença

Código sob licença MIT (arquivo `LICENSE`). Dados e documentação sob licença Creative Commons Atribuição 4.0 Internacional (CC BY 4.0).
