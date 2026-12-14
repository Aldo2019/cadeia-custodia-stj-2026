# Livro de códigos

Vocabulário controlado usado no fichamento dos acórdãos (Apêndice B do artigo) e dicionário de expressões (Apêndice D).

## Desfechos

| Categoria | Definição |
|---|---|
| Alegação não apreciada | O tribunal não examinou a tese, em razão de óbice processual (supressão de instância, Súmula 7/STJ, ausência de prequestionamento ou outro). |
| Mérito apreciado | O colegiado se pronunciou de forma conclusiva sobre a integridade da prova ou sobre o prejuízo. Soma de “rejeitada no mérito” e “vício reconhecido”. |
| Rejeitada no mérito | O tribunal examinou a tese e afastou o vício. |
| Vício reconhecido – nível 1 | O STJ declara ou mantém a inadmissibilidade, a imprestabilidade ou a nulidade da prova ou dos atos dela decorrentes (variável `_n1`). |
| Vício reconhecido – nível 2 | O STJ reconhece o vício e determina medida corretiva (perícia complementar, acesso à cópia forense integral, novo julgamento), sem declarar a prova imprestável (variável `_n2`). |
| Nível 3 | Reconhecimento feito apenas na origem, sem efeito no julgamento do STJ; contado como rejeição no mérito (um caso: AgRg no RHC 228.899/PI). |

Variáveis derivadas em `resultados/03_corpus_807.json`: `_mer` (mérito apreciado), `_nul` (vício reconhecido, níveis 1 e 2), `_n1`, `_n2`, `_hib` (caso híbrido), `_reg` (região), `_uf` (unidade da federação de origem).

## Facetas do fichamento

| Faceta | Termos | Regra de aplicação |
|---|---|---|
| Tipo de prova digital | Extração forense de dispositivo; Mensagens de aplicativo; Vídeo; Áudio; Imagens ou fotografias; Dados telemáticos, ERB ou geolocalização; Dados de nuvem ou rede social; E-mail; Documento digital; Outro; Não especificado na ementa | Tipo predominante descrito na ementa; “Outro” quando há vários tipos sem predominância; “Não especificado” quando a ementa só menciona “prova digital”. |
| Etapa do art. 158-B | I a X (reconhecimento a descarte); Genérica ou não especificada | Etapa indicada pela defesa ou pelo tribunal; “Genérica” quando não há indicação. |
| Apreciação do mérito | Sim; Não – supressão de instância ou inovação recursal; Não – reexame de provas (Súmula 7/STJ); Não – ausência de prequestionamento; Não – outro óbice processual | “Sim” quando há pronunciamento conclusivo sobre integridade ou prejuízo; caso contrário, o óbice é determinante. |
| Reconhecimento do vício | Nível 1; Nível 2; Nível 3; Não; Não apreciada | Ver seção 3.2. Nível 3 é contado como rejeição no mérito. |
| Fundamento principal | Ausência de prejuízo (art. 563); Provas autônomas; Supressão de instância; Ausência de prequestionamento; Ausência de hash ou espelhamento; Extração sem perícia oficial; Acesso sem autorização judicial; Adulteração demonstrada; Outro | Fundamento determinante da decisão; os motivos concorrentes são captados pelo dicionário (seção 3.3). |
| Provas autônomas | Sim; Não; Não informado | “Sim” quando o acórdão invoca prova independente para manter a decisão. |
| Caso híbrido | Marcação nas observações do codificador | Exame de mérito combinado a óbice processual; regra de desempate na seção 3.2 e sensibilidade na seção 3.3. |
| Indicadores técnicos | Hash; lacre; laudo pericial; perito oficial; extração de dados; captura de tela; metadados; espelhamento; cópia ou imagem forense; ferramenta nomeada; ata notarial; auto de apreensão; nuvem; e-mail; ERB; nenhum indicador técnico | Presença do termo ou de equivalente na ementa; não exclusivos. |

## Dicionário de expressões

Expressões aplicadas às sínteses de fundamentação e às teses registradas no fichamento, após conversão para minúsculas e remoção de acentos. Os termos funcionam como radicais: “adultera” recupera “adulteração” e “adulterado”. Um processo é contado em todas as categorias cujas expressões aparecem em seu texto.

| Categoria | Expressões | Uso |
|---|---|---|
| Ausência de demonstração concreta de adulteração | adultera; manipula; contamina; comprometimento | Tab. 7 |
| Ausência de prejuízo (art. 563 do CPP) | prejuizo; 563; nullite | Tab. 7 |
| Provas autônomas ou de corroboração | autonom; independente; conjunto probatorio; outros elementos; demais provas; corrobora; ou campo “Provas autônomas?” = Sim | Tab. 7 |
| Óbice processual cumulado | sumula 7; via estreita; revolvimento; reexame; dilacao probatoria | Tab. 7 |
| Menção a documentação técnica | hash; lacr; laudo; pericia oficial; ferramenta forense; relatorio tecnico; formulario | Tab. 7 |
| Confirmação em juízo, contraditório ou admissão | confirmad; ratificad; contraditorio; confess; confissao; admitiu; reconheceu o envio | Tab. 7 |
| Autorização judicial | autorizacao judicial; autorizado(a) judicialmente; mandado | Tab. 7 |
| Alegação genérica ou abstrata | generic; abstrat; mera alegacao | Tab. 7 |
| Prova produzida por particular ou interlocutor | particular; interlocutor; pela vitima; pela propria vitima; espontaneamente | Tab. 7 |
| Perito oficial não obrigatório | 158-c; preferencial; perito oficial; investigador | Tab. 7 |
| Preclusão ou nulidade de algibeira | preclus; algibeira; arguicao tardia; alegacao tardia; tardiamente | Tab. 7 |
| Fatos anteriores à Lei n. 13.964/2019 | tempus regit; irretroa; anterior(es) a lei 13.964; antes da lei 13.964 | Tab. 7 |
| Dilação probatória ou via estreita | dilacao; via estreita; revolvimento; exame aprofundado; reexame | Seção 4.3 |
| Súmula 182/STJ | 182; dialeticidade; impugnacao especifica; impugnar especificamente | Seção 4.3 |
| Reiteração de pedido | reitera | Seção 4.3 |
| Habeas corpus substitutivo | substitutiv; sucedaneo | Seção 4.3 |
| Impugnação de decisão liminar | 691; liminar | Seção 4.3 |
| Súmulas 283 e 284/STF | sumula 283; sumula 284; 283/stf; 284/stf | Seção 4.3 |
| Revisão criminal ou trânsito em julgado | revisao criminal; transito em julgado | Seção 4.3 |
| Instrução em curso | instrucao | Seção 4.3 |

As expressões exatas, em forma de expressão regular, estão nos dicionários `D` e `OO` de `src/03_analisar.py`.
