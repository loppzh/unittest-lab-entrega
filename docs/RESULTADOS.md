# Resultados do experimento

Execução iniciada em **03/12/2026 às 13h49min15s (BRT, UTC−03)** em Windows 11 build 26200 AMD64, Python 3.12.10, Pytest 9.0.2, pytest-cov 7.1.0, Coverage.py 7.18.0 e Streamlit 1.58.0. Consulte a [lista completa de dependências e comando de reprodução](../reports/ambiente.txt).

| Execução | Coletados | Aprovados | Reprovados | Ignorados | Erros | Tempo do Pytest | Tempo do subprocesso |
|---|---:|---:|---:|---:|---:|---:|---:|
| Defeituosa | 43 | 40 | 3 | 0 | 0 | 0,18 s | 0,459 s |
| Corrigida | 43 | 43 | 0 | 0 | 0 | 0,16 s | 0,450 s |

O código de saída foi **1** antes e **0** depois. Os comandos completos, hora de início, contagens e detalhes estão nos resumos de [antes](../reports/before/resumo.json) e [depois](../reports/after/resumo.json). As durações registradas pelo Pytest estão nas saídas de [antes](../reports/before/terminal.txt) e [depois](../reports/after/terminal.txt). O tempo do subprocesso inclui inicialização e encerramento do interpretador e dos plugins. Uma única execução por condição não sustenta comparação de desempenho.

| Falha | Esperado | Obtido em `buggy` | Correção |
|---|---|---|---|
| EduCheck com nota 10 e frequência 60% | Reprovado por faltas | Aprovado | Verificar frequência antes de avaliar nota |
| EduCheck com nota 8 e frequência 74,99% | Reprovado por faltas | Aprovado | Mesma correção de ordem |
| ShopCheck com subtotal R$ 200,00, sem cupom | Frete R$ 0,00 e total R$ 200,00 | Frete R$ 25,00 e total R$ 225,00 | Trocar `>` por `>=` |

No ShopCheck, o Pytest interrompeu aquele caso na primeira comparação de frete. A saída registra o objeto com total de R$ 225,00. Na versão corrigida, as assertions de frete e total passaram.

A reprodução final em um ambiente virtual limpo, com Streamlit 1.62.0 conforme requirements.txt, produziu as mesmas contagens e as mesmas coberturas. A versão do Streamlit foi atualizada após o registro principal para corrigir a compatibilidade HTTP durante a validação do painel. [Notas da versão 1.62.0](https://docs.streamlit.io/develop/quick-reference/release-notes/2026#version-1620).

## Cobertura

| Escopo | Linhas exercitadas | Ramificações exercitadas | Linhas ou destinos faltantes |
|---|---:|---:|---:|
| Versões defeituosas e respectivas regras compartilhadas | 67/67 (100%) | 14/14 (100%) | 0 |
| Versões corrigidas e respectivas regras compartilhadas | 67/67 (100%) | 14/14 (100%) | 0 |

A meta de 90% de linhas foi atingida. O relatório cobre os módulos de negócio selecionados em cada rodada. Interface, painel, executor e exemplos comparativos ficam fora da medição. O resultado de 100% coexistiu com três falhas na primeira execução.

- Antes: [HTML de cobertura](../reports/before/coverage/index.html) e [JUnit XML](../reports/before/junit.xml).
- Depois: [HTML de cobertura](../reports/after/coverage/index.html) e [JUnit XML](../reports/after/junit.xml).
- Exemplo equivalente: [Pytest](../reports/comparisons/pytest.txt) e [Unittest](../reports/comparisons/unittest.txt), um caso aprovado em cada ferramenta.

## Verificação da Fase 13

O [registro independente](../reports/fase13/ambiente.txt) preserva os resultados de referência. Foram novamente 40 aprovações e três falhas na [versão defeituosa](../reports/fase13/before/resumo.json) e 43 aprovações na [corrigida](../reports/fase13/after/resumo.json). Os módulos de negócio medidos registraram 67/67 linhas e 14/14 ramificações nas duas versões. Como no exercício escolar de Misaghi (p. 39) e na discussão de Valente (2020, § 8.4), executar todos os caminhos medidos coexiste com um resultado incorreto. Aprovação indica conformidade para os casos observados.

### Subconjuntos na fronteira

| Seleção em `src.shopcheck.buggy` | Resultado | Linhas | Ramificações reportadas |
|---|---|---|---|
| R$ 199,99 e R$ 200,01 | 2 passam | 5/5 | 0 oportunidades |
| Os mesmos valores e R$ 200,00 | 2 passam, 1 falha | 5/5 | 0 oportunidades |

Os dois casos extremos percorrem resultados opostos do predicado. O Coverage.py registrou zero oportunidades de ramificação nesse módulo: o operador está numa expressão condicional de uma única linha. Esse recorte não permite reportar percentual de ramificações. A igualdade expõe a falha sem alterar a cobertura de linhas. [Execução sem igualdade](../reports/fase13/fronteira/sem-igualdade/terminal.txt) · [Execução com igualdade](../reports/fase13/fronteira/com-igualdade/terminal.txt).
