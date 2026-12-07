# Metodologia e preparação

O [registro de decisões](../Registro%20de%20Decisões%20do%20Seminário.md) documenta a escolha do tema, a preferência por uma demonstração simples e os dois defeitos. O [plano inicial](../ROADMAP.md) organizou configuração, implementação, verificação e material. O grupo organiza as atividades de ensaio e apresentação.

1. Formalizar regras fictícias e escrever expectativas independentes das implementações.
2. Implementar a versão com a condição intencionalmente incorreta em cada domínio e isolar a validação em comum.
3. Definir casos representativos e valores-limite, revisando as entradas e saídas esperadas.
4. Executar primeiro contra `buggy` e registrar quais assertions divergiram.
5. Examinar a primeira decisão do EduCheck e a condição relacional do ShopCheck.
6. Executar a mesma coleta contra `fixed`, comparando código de saída e casos identificados.
7. Coletar linhas e ramificações pelo pytest-cov em ambas as execuções e interpretar os resultados dentro do recorte medido.
8. Executar o caso equivalente em Pytest e Unittest e verificar o caminho de demonstração no painel.

A variável alterada nas duas execuções é a implementação selecionada. As fixtures recebem a opção da linha de comando. Os casos, seus IDs e suas expectativas permanecem iguais. Dados coletados e duração estão em [Resultados](RESULTADOS.md). Em uma nova reprodução, compare os resultados e preserve o registro original. A duração varia conforme a máquina.

## Complementação bibliográfica

O estudo de caso didático combina experimento comparativo controlado e pesquisa bibliográfica dirigida. O problema é compreender como testes unitários automatizados contribuem para detectar defeitos em regras de negócio e confirmar suas correções. O objetivo é demonstrar a aplicação de Pytest a dois defeitos intencionais em softwares Python.

Historicamente, o desenvolvimento definiu regras e implementações, construiu a suíte, executou a versão defeituosa, identificou as divergências, analisou as causas, executou a versão corrigida, comparou os resultados e mediu cobertura. A leitura científica aprofundada foi posterior. [Registro da pesquisa](REGISTRO_PESQUISA_BIBLIOGRAFICA.md).
