# Ferramentas de Teste de Unidade

Uma análise experimental da detecção de defeitos em regras de negócio utilizando Pytest

## 1. Identificação do trabalho

Instituto Federal Catarinense, Campus Araquari. Bacharelado em Sistemas de Informação, disciplina Engenharia de Software II, professor Mehran Misaghi. Integrantes **Hugo, Thiago, Vitor e Kelvin**. Entrega de link por e-mail até 07/12/2026. Apresentação em 08 ou 10/12/2026, conforme alocação do grupo.

## 2. Resumo

O UnitTest Lab compara duas implementações de regras de aprovação escolar e duas implementações de regras de frete e desconto. Cada domínio apresenta um defeito intencional. A mesma suíte Pytest coletou 43 casos nas duas rodadas. Antes da correção, 40 passaram e três falharam. Depois, os 43 passaram. Os módulos medidos atingiram 100% de linhas e ramificações em ambas as rodadas. Um caso equivalente foi executado com Unittest.

## 3. Introdução

Uma condição aparentemente simples pode produzir a decisão errada quando o valor está no limite ou quando uma regra tem prioridade sobre outra. Cenários pequenos permitem observar a ligação entre o requisito, a entrada, a assertion e a alteração no código.

## 4. Fundamentação teórica

O experimento aplica testes de unidade, padrão AAA, fixtures, particionamento de equivalência, valores-limite e regressão. O painel ajuda a ler a diferença entre resultado esperado e obtido. A [fundamentação](FUNDAMENTACAO_TEORICA.md) descreve as técnicas e as métricas.

## 5. Problema de pesquisa

Como ferramentas automatizadas de teste de unidade contribuem para detectar defeitos em regras de negócio e confirmar suas correções?

## 6. Objetivo geral

Demonstrar o uso do Pytest para detectar falhas de precedência e de limite em duas unidades independentes de um laboratório acadêmico.

## 7. Objetivos específicos

- Definir expectativas a partir de regras e reutilizar os mesmos casos nas duas versões.
- Observar o diagnóstico da assertion, relacioná-lo ao código e preservar o caso como teste de regressão.
- Medir linhas e ramificações com pytest-cov.
- Comparar Pytest com Unittest, JUnit e Jest e executar um caso equivalente com Unittest.

## 8. Metodologia

O trabalho é um estudo de caso didático com experimento comparativo controlado e complementação bibliográfica posterior. A variável experimental é a implementação usada pelas fixtures. As entradas, expectativas e o ambiente se mantêm na comparação. As execuções geram terminal, JUnit XML, cobertura JSON e HTML. Consulte o [procedimento e a reprodução](METODOLOGIA.md).

## 9. Preparação do grupo

O [registro original](../Registro%20de%20Decisões%20do%20Seminário.md) documenta a seleção do tema, da ferramenta e dos dois cenários. O [plano](../ROADMAP.md) converteu essas escolhas em entregas verificáveis. O grupo organiza o ensaio e as transições.

## 10. Ferramentas utilizadas

Python 3.12, Pytest, pytest-cov, Coverage.py, Decimal, Streamlit, Unittest, Git, Markdown e Mermaid. A documentação oficial de JUnit e Jest sustenta a comparação teórica. [Referências](REFERENCIAS.md).

## 11. Arquitetura dos softwares

Cada domínio possui tipos, constantes e validação em comum e dois módulos com a mesma assinatura. A interface chama os módulos sem recalcular as regras. O painel e a CLI compartilham o executor de testes. [Diagrama e responsabilidades](../ARCHITECTURE.md).

## 12. Estudo de caso EduCheck

A faixa da nota vai de 0 a 10 e a frequência vai de 0 a 100%. Frequência inferior a 75% causa reprovação por faltas. Abaixo de 6,0, com frequência suficiente, a reprovação é por nota. Atendidos os dois critérios, o aluno é aprovado. Tipos impróprios geram `TypeError`. Conteúdo inválido, valores não finitos e fora da faixa geram `ValueError`.

## 13. Estudo de caso ShopCheck

O frete custa R$ 25,00 abaixo de R$ 200,00 e é grátis a partir desse limite. PROMO10 aplica 10% sobre o subtotal. O cupom admite espaços laterais e variações de caixa. Códigos desconhecidos ou vazios deixam o desconto em zero. A fórmula é subtotal menos desconto mais frete.

O subtotal aceita `Decimal`, `int` e texto decimal. O contrato rejeita `float` para evitar a conversão direta de ponto flutuante binário em dinheiro. A validação rejeita valores não finitos e negativos antes do arredondamento. A política adotada normaliza subtotal e desconto em centavos com `ROUND_HALF_UP`. O subtotal normalizado, ainda antes do desconto, define a faixa de frete. Pedido de valor zero é aceito e paga R$ 25,00 de frete, seguindo a mesma faixa inferior.

O exercício de conceito A no material de Misaghi (p. 39) e em Valente (2020, exercício 7) tem a mesma estrutura de fronteira, como detalhado na [fundamentação](FUNDAMENTACAO_TEORICA.md).

## 14. Casos de teste

O EduCheck tem 21 casos. O ShopCheck tem 22. Os exemplos incluem limites de nota e frequência, o trio 199,99/200,00/200,01, cupons, arredondamento, zero e validação. [Catálogo de casos](CASOS_DE_TESTE.md).

## 15. Defeitos introduzidos

EduCheck devolvia aprovação assim que a nota atingia 6,0, antes de consultar a frequência. ShopCheck exigia um subtotal estritamente maior que R$ 200,00. A correção alterou a ordem dos retornos no primeiro e trocou `>` por `>=` no segundo. Esses são defeitos didáticos em cenários fictícios.

## 16. Resultados antes das correções

Em 03/12/2026, às 13h49min15s BRT, a suíte coletou 43 testes, com 40 aprovações e três falhas. O EduCheck aprovou incorretamente os casos com nota 10 e frequência 60% e nota 8 e frequência 74,99%. ShopCheck devolveu frete de R$ 25,00 para compra de R$ 200,00. [Saída antes das correções](../reports/before/terminal.txt).

## 17. Resultados depois das correções

A mesma suíte de 43 testes passou integralmente. As duas rodadas exercitaram 67 de 67 linhas e 14 de 14 ramificações no escopo medido. [Saída depois das correções](../reports/after/terminal.txt) e [dados do experimento](RESULTADOS.md).

## 18. Trabalhos relacionados e análise comparativa

[Widyasari et al. (2020) e Rezaalipour e Furia (2024)](TRABALHOS_RELACIONADOS.md) relacionam reprodução e localização automatizada de defeitos reais em Python. Essas referências foram incorporadas depois dos experimentos próprios. Consulte a [matriz científica](MATRIZ_RASTREABILIDADE_BIBLIOGRAFICA.md).

Manter a suíte constante mostra que as divergências desapareceram após selecionar as correções. O teste equivalente em Pytest e Unittest passou em ambas as ferramentas, com diferenças de organização e sintaxe. A comparação documental com JUnit e Jest considera ecossistemas, preparação, parametrização, CI, relatórios e cobertura. [Comparativo](FERRAMENTAS.md).

## 19. Vantagens e desvantagens

Fixtures e parametrização reduzem repetição e facilitam a reprodução dos defeitos com IDs específicos. O runner agrega evidências e facilita a projeção. Pytest e cobertura exigem dependências adicionais. Manter o painel também exige lidar com saídas incompletas, erros do subprocesso e diferenças entre versões das ferramentas.

## 20. Limitações do trabalho

São dois exemplos fictícios, com expectativas escolhidas e uma coleta experimental por condição. A medição de cobertura tem recorte explícito. Tempos são descritivos. A análise de acesso ao material complementar do professor está em [Limitações](LIMITACOES.md).

## 21. O que não foi realizado

Execução de JUnit ou Jest, cobertura da aplicação web pela suíte de negócio e observação do uso no ambiente de aula ficaram fora do experimento.

## 22. O que poderia ter sido realizado

Testes de propriedades, de mutação e de cenários combinados investigariam lacunas nas expectativas e na seleção de entradas.

## 23. Trabalhos futuros

Incluir testes do painel na CI, publicar relatórios de execução e repetir o experimento com implementações na JVM e em JavaScript.

## 24. Conclusão

Os testes mostraram onde as duas regras divergiam e confirmaram as correções com os mesmos casos. Os 100% de cobertura em ambas as versões reforçam a importância de escolher dados e expectativas capazes de diferenciar comportamentos incorretos.

## 25. Uso de inteligência artificial

O grupo indicou uso do ChatGPT no planejamento. O OpenAI Codex apoiou desenvolvimento, verificação automatizada e documentação. [Registro do uso de IA](USO_DE_IA.md) e [prompt inicial com abertura revisada](PROMPT_CODEX.md).

## 26. Referências bibliográficas

Consulte as [fontes oficiais em formato ABNT](REFERENCIAS.md), com data de acesso.
