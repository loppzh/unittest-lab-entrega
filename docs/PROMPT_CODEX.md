# PROJETO UNITTEST LAB — ESTUDO DE CASO SOBRE FERRAMENTAS DE TESTE DE UNIDADE

## 1. Contextualização

Com base nas informações e orientações que forneci para o UnitTest Lab, execute a parte prática: implemente o software e os testes, organize a documentação acadêmica e crie os slides da apresentação.

Informações acadêmicas:

- Instituição: Instituto Federal Catarinense — Campus Araquari.
- Curso: Bacharelado em Sistemas de Informação.
- Disciplina: Engenharia de Software II.
- Tema: Ferramentas de Teste de Unidade.
- Integrantes: Hugo, Thiago, Vitor e Kelvin.
- Prazo de entrega do material: 07/12/2026.
- Datas possíveis de apresentação: 08/12/2026 e 10/12/2026.
- Tempo máximo considerado para apresentação: 20 minutos.

O projeto será apresentado em sala de aula, utilizando slides e uma demonstração prática dos softwares em funcionamento.

O foco principal é demonstrar ferramentas de teste de unidade, especialmente o Pytest, e não simplesmente desenvolver aplicações com interfaces gráficas.

## 2. Leitura obrigatória dos arquivos

Antes de iniciar o desenvolvimento:

1. Analise integralmente os arquivos `seminarios.md` e `Registro de Decisões do Seminário.md`.
2. Identifique todos os requisitos acadêmicos, critérios de avaliação e decisões anteriores.
3. Inspecione os arquivos existentes no workspace.
4. Preserve os arquivos originais fornecidos.
5. Crie uma matriz de rastreabilidade relacionando os critérios do professor com os respectivos arquivos, funcionalidades e slides.
6. Considere o prazo atualizado de 07/12/2026 e o limite de apresentação de 20 minutos, registrando as divergências encontradas nas orientações.
7. Crie um planejamento inicial e prossiga com a implementação, sem interromper o desenvolvimento para pedir confirmação sobre decisões técnicas simples.

Não invente requisitos atribuídos ao professor.

## 3. Objetivo geral

Desenvolver um laboratório acadêmico denominado UnitTest Lab, composto por dois pequenos softwares independentes em suas regras de negócio, que permitam demonstrar:

- Conceitos de testes de unidade.
- Testes automatizados.
- Identificação de defeitos.
- Assertions.
- Resultados esperados versus resultados obtidos.
- Testes parametrizados.
- Análise de valores-limite.
- Particionamento de equivalência.
- Validação de entradas.
- Testes de regressão.
- Cobertura de código.
- Cobertura de ramificações.
- Vantagens e desvantagens de ferramentas de teste.
- Comparação entre versões defeituosas e corrigidas.

O projeto deverá ser simples de compreender, reproduzível, visualmente agradável e adequado a uma apresentação acadêmica.

Os defeitos serão introduzidos intencionalmente para fins didáticos. Não apresente os cenários como incidentes reais de empresas.

## 4. Stack tecnológica

Utilize preferencialmente:

- Python 3.12 ou versão compatível disponível no ambiente.
- Pytest.
- Pytest-cov.
- Streamlit para as interfaces web locais.
- Decimal para cálculos monetários.
- HTML e CSS complementar quando necessário.
- Markdown para documentação.
- Mermaid para diagramas.
- Git para controle de versão.
- Unittest para um exemplo comparativo.

Evite dependências desnecessárias.

Não utilize banco de dados, autenticação, APIs externas, serviços pagos ou infraestrutura em nuvem.

O projeto deverá funcionar localmente no Windows, utilizando VS Code, e não depender de conexão com a internet depois da instalação das dependências.

## 5. Software 1 — EduCheck

Desenvolva um sistema de avaliação e aprovação escolar.

### 5.1. Regras de negócio

Adote as seguintes regras fictícias para o estudo de caso:

- Nota mínima para aprovação: 6,0.
- Frequência mínima para aprovação: 75%.
- Alunos com frequência inferior a 75% deverão ser reprovados por faltas, independentemente da nota.
- Alunos com frequência suficiente, mas nota inferior a 6,0, deverão ser reprovados por nota.
- Alunos que atendem aos dois critérios deverão ser aprovados.
- Notas válidas devem estar entre 0 e 10.
- Frequências válidas devem estar entre 0% e 100%.
- Valores inválidos devem produzir exceções apropriadas.

### 5.2. Defeito proposital

Crie uma versão defeituosa na qual a lógica verifica a aprovação pela nota antes de verificar a frequência, retornando incorretamente a aprovação.

Exemplo:

- Nota: 10,0.
- Frequência: 60%.
- Resultado esperado: Reprovado por faltas.
- Resultado defeituoso: Aprovado.

### 5.3. Versão corrigida

Implemente uma segunda versão corrigindo a ordem de verificação das condições.

As duas versões devem possuir contratos e assinaturas equivalentes, diferindo apenas nas alterações necessárias à demonstração do defeito.

### 5.4. Interface gráfica

Desenvolva uma interface contendo:

- Identidade visual própria.
- Campo de nota.
- Campo de frequência.
- Botão para avaliar o aluno.
- Exibição da situação acadêmica.
- Apresentação das regras de negócio.
- Seleção da versão defeituosa ou corrigida.
- Indicação clara da versão em execução.
- Exibição do código correspondente.
- Exemplos predefinidos de entradas.
- Comparação com o resultado esperado nos cenários didáticos.
- Indicadores visuais de sucesso e falha.
- Acesso à demonstração dos testes reais.

A interface não deverá implementar ou duplicar as regras de negócio. Ela deverá chamar as funções presentes nos módulos Python.

### 5.5. Testes automatizados

Implemente testes unitários que cubram:

- Aprovação por nota e frequência suficientes.
- Reprovação por nota.
- Reprovação por frequência.
- Reprovação simultânea pelos dois critérios, respeitando a prioridade.
- Nota exatamente igual a 6,0.
- Nota imediatamente abaixo de 6,0.
- Frequência exatamente igual a 75%.
- Frequência imediatamente abaixo de 75%.
- Notas mínimas e máximas válidas.
- Frequências mínimas e máximas válidas.
- Notas negativas.
- Notas acima de 10.
- Frequências negativas.
- Frequências superiores a 100%.
- Outros valores inválidos relevantes.

Utilize nomes descritivos, assertions claras e parametrização quando apropriado.

## 6. Software 2 — ShopCheck

Desenvolva uma calculadora de frete, descontos e valor final de pedidos de um comércio eletrônico.

### 6.1. Regras de negócio

- Compras abaixo de R$ 200,00 possuem frete fixo de R$ 25,00.
- Compras iguais ou superiores a R$ 200,00 possuem frete grátis.
- O cupom PROMO10 concede 10% de desconto sobre o subtotal dos produtos.
- Cupons desconhecidos não concedem desconto.
- O frete grátis é calculado com base no subtotal original, antes dos descontos.
- O valor final corresponde ao subtotal menos o desconto mais o frete.
- Valores negativos devem ser rejeitados.
- Defina e documente o comportamento para pedidos de valor zero.
- Utilize Decimal e uma política explícita de arredondamento monetário.

### 6.2. Defeito proposital

Implemente incorretamente a condição do frete grátis, utilizando o operador `>` em vez de `>=`.

Exemplo:

- Subtotal: R$ 200,00.
- Frete esperado: R$ 0,00.
- Frete calculado incorretamente: R$ 25,00.
- Total esperado sem desconto: R$ 200,00.
- Total incorreto: R$ 225,00.

### 6.3. Versão corrigida

Corrija o operador relacional sem alterar as demais regras.

### 6.4. Interface gráfica

Desenvolva uma interface com aparência de checkout de uma loja virtual, contendo:

- Valor dos produtos.
- Campo de cupom.
- Subtotal.
- Desconto.
- Frete.
- Total do pedido.
- Seleção da versão defeituosa ou corrigida.
- Exibição da regra de negócio.
- Exemplos predefinidos.
- Comparação com o resultado esperado nos cenários didáticos.
- Exibição do código correspondente.
- Acesso à execução dos testes reais.

Crie botões de demonstração rápida para compras de R$ 199,99, R$ 200,00, R$ 200,01 e R$ 300,00.

### 6.5. Testes automatizados

Implemente testes para:

- Compras inferiores a R$ 200,00.
- Compras de R$ 199,99.
- Compras de exatamente R$ 200,00.
- Compras de R$ 200,01.
- Compras superiores a R$ 200,00.
- Aplicação de cupom válido.
- Aplicação de cupom inválido.
- Compra sem cupom.
- Cálculo do valor final.
- Frete grátis considerando o subtotal antes do desconto.
- Arredondamento monetário.
- Valores negativos.
- Valores inválidos.
- Comportamento para valor zero.

Utilize `pytest.mark.parametrize` para demonstrar a análise de valores-limite.

## 7. Arquitetura e organização

Separe rigorosamente:

- Camada de apresentação.
- Regras de negócio.
- Versões defeituosas.
- Versões corrigidas.
- Testes automatizados.
- Relatórios.
- Documentação.

As funções de negócio deverão ser pequenas, determinísticas, independentes da interface e fáceis de testar.

Utilize tipagem, nomes claros e boas práticas de desenvolvimento, evitando complexidade arquitetural desnecessária.

Estrutura sugerida:

- `apps/`
  - `home.py`
  - `educheck.py`
  - `shopcheck.py`
- `src/`
  - `educheck/buggy.py`
  - `educheck/fixed.py`
  - `shopcheck/buggy.py`
  - `shopcheck/fixed.py`
- `tests/`
  - `conftest.py`
  - `test_educheck.py`
  - `test_shopcheck.py`
- `comparisons/`
  - `test_unittest_example.py`
- `scripts/`
  - `run_demo.py`
- `reports/`
  - `before/`
  - `after/`
  - `coverage/`
- `docs/`
- `README.md`
- `AGENTS.md`
- `ROADMAP.md`
- `PROGRESS.md`
- `ARCHITECTURE.md`
- `requirements.txt`
- `pyproject.toml`
- `.gitignore`

Adapte a estrutura quando necessário e documente as decisões.

## 8. Laboratório de testes

Configure o Pytest para utilizar exatamente a mesma suíte de testes nas duas implementações.

Crie uma opção de linha de comando, como `--implementacao`, que permita selecionar `buggy` ou `fixed`.

A implementação corrigida deve ser o comportamento padrão.

Comandos esperados:

- `python -m pytest -v`
- `python -m pytest -v --implementacao=buggy`
- `python -m pytest -v --implementacao=fixed`
- `python -m pytest -v tests/test_educheck.py`
- `python -m pytest -v tests/test_shopcheck.py`

Os testes devem importar ou receber a implementação selecionada por meio de fixtures.

Não altere as expectativas dos testes para fazer as versões defeituosas passarem.

Não utilize mocks para substituir as próprias funções que estão sendo testadas.

Não marque os defeitos principais como xfail, pois é necessário demonstrar as falhas reais durante a apresentação.

Utilize o padrão Arrange, Act, Assert (AAA) e explique esse padrão na documentação.

## 9. Painel de demonstração

Crie uma página inicial denominada UnitTest Lab que permita acessar os dois softwares e um painel de testes.

O painel deverá possuir:

- Navegação entre EduCheck e ShopCheck.
- Seleção de implementação.
- Botão para executar todos os testes.
- Botão para executar apenas os testes escolares.
- Botão para executar apenas os testes comerciais.
- Quantidade de testes coletados.
- Quantidade de testes aprovados.
- Quantidade de testes reprovados.
- Quantidade de testes ignorados, se houver.
- Tempo de execução.
- Percentual de cobertura, quando disponível.
- Saída real do terminal.
- Detalhamento das assertions que falharam.
- Comparação entre resultados antes e depois da correção.
- Histórico das últimas execuções, se isso puder ser implementado de forma simples.
- Acesso aos relatórios gerados.

Execute o Pytest de verdade, utilizando subprocessos locais e relatórios estruturados, como JUnit XML.

Utilize argumentos fixos e permitidos, `sys.executable`, execução sem shell, timeout e tratamento de erros.

Não execute comandos arbitrários fornecidos pela interface.

Não simule testes aprovados ou reprovados mediante valores fixos na interface. Os indicadores devem refletir os resultados reais da ferramenta.

Diferencie uma falha esperada de teste de um erro de execução, coleta ou configuração.

## 10. Experimento acadêmico

Realize e documente o seguinte procedimento:

1. Definição das regras de negócio.
2. Implementação das versões defeituosas.
3. Definição dos casos de teste e resultados esperados.
4. Execução da suíte contra as versões defeituosas.
5. Registro das falhas identificadas.
6. Identificação da causa de cada defeito.
7. Implementação das correções.
8. Nova execução da mesma suíte de testes.
9. Comparação dos resultados.
10. Execução da cobertura de código e ramificações.
11. Análise dos resultados e limitações.

Registre:

- Data e horário reais.
- Ambiente utilizado.
- Versão do Python.
- Versão do Pytest.
- Versão das dependências.
- Comandos executados.
- Quantidade de testes.
- Testes aprovados e reprovados.
- Tempo de execução.
- Resultados esperados e obtidos.
- Cobertura de código.
- Cobertura de ramificações.
- Defeitos encontrados.
- Correções realizadas.

Não invente números, datas de execução, percentuais ou evidências.

Não altere testes com o objetivo de aumentar artificialmente a taxa de aprovação.

Caso uma execução seja impossível no ambiente, documente o motivo e forneça instruções para sua reprodução.

## 11. Cobertura de código

Utilize Pytest-cov para gerar:

- Relatório de cobertura no terminal.
- Relatório HTML.
- Cobertura de linhas.
- Cobertura de ramificações.
- Identificação das partes não testadas.

A meta inicial será alcançar pelo menos 90% de cobertura de linhas nas regras de negócio corrigidas, buscando cobertura de ramificações adequada.

Configure a medição considerando somente a implementação selecionada e as unidades de negócio pertinentes, sem misturar artificialmente interfaces gráficas e versões não executadas.

Explique que cobertura elevada não garante a inexistência de defeitos.

## 12. Comparação de ferramentas

Elabore um comparativo entre:

- Pytest.
- Unittest.
- JUnit.
- Jest.

Analise:

- Linguagens suportadas.
- Facilidade de utilização.
- Instalação.
- Sintaxe.
- Assertions.
- Organização dos testes.
- Fixtures.
- Parametrização.
- Relatórios.
- Integração com CI/CD.
- Cobertura de código, distinguindo recursos próprios e plugins.
- Vantagens.
- Desvantagens.
- Cenários de utilização.

Implemente pelo menos um caso de teste equivalente utilizando Unittest e Pytest, para demonstrar na prática a diferença de sintaxe.

Execute os dois exemplos e documente os resultados.

JUnit e Jest poderão permanecer como comparativos teóricos, deixando explícito que não foram executados neste estudo.

Utilize documentação oficial como referência.

## 13. Design e experiência do usuário

Desenvolva uma interface moderna, profissional e acadêmica.

Diretrizes:

- Layout responsivo.
- Boa hierarquia visual.
- Identidade visual para UnitTest Lab.
- EduCheck com identidade predominantemente azul.
- ShopCheck com identidade predominantemente verde.
- Verde para testes aprovados.
- Vermelho para testes reprovados.
- Amarelo para avisos.
- Indicadores acompanhados de textos, não apenas cores.
- Cartões com métricas.
- Código com destaque de sintaxe.
- Tabelas de resultados.
- Gráficos comparativos.
- Relatórios legíveis.
- Navegação intuitiva.

Priorize legibilidade em projetores utilizados em sala de aula.

Mantenha os elementos essenciais visíveis sem exigir navegação excessiva.

## 14. Documentação acadêmica obrigatória

Crie uma documentação completa em português brasileiro.

### README.md

Deverá apresentar:

- Contextualização.
- Integrantes.
- Objetivos.
- Tecnologias.
- Arquitetura.
- Instalação.
- Configuração.
- Execução dos softwares.
- Execução dos testes.
- Geração de relatórios.
- Estrutura de diretórios.
- Instruções para reprodução do experimento.

### docs/ESTUDO_DE_CASO.md

Estruture como um documento acadêmico contendo:

1. Identificação do trabalho.
2. Resumo.
3. Introdução.
4. Fundamentação teórica.
5. Problema de pesquisa.
6. Objetivo geral.
7. Objetivos específicos.
8. Metodologia.
9. Preparação do grupo.
10. Ferramentas utilizadas.
11. Arquitetura dos softwares.
12. Estudo de caso EduCheck.
13. Estudo de caso ShopCheck.
14. Casos de teste.
15. Defeitos introduzidos.
16. Resultados antes das correções.
17. Resultados depois das correções.
18. Análise comparativa.
19. Vantagens e desvantagens.
20. Limitações do trabalho.
21. O que não foi realizado.
22. O que poderia ter sido realizado.
23. Trabalhos futuros.
24. Conclusão.
25. Uso de inteligência artificial.
26. Referências bibliográficas.

### Documentos complementares

Crie também:

- `docs/FUNDAMENTACAO_TEORICA.md`
- `docs/FERRAMENTAS.md`
- `docs/CASOS_DE_TESTE.md`
- `docs/METODOLOGIA.md`
- `docs/RESULTADOS.md`
- `docs/APRESENTACAO.md`
- `docs/ROTEIRO_DEMO.md`
- `docs/DIVISAO_DO_GRUPO.md`
- `docs/CRITERIOS_AVALIACAO.md`
- `docs/USO_DE_IA.md`
- `docs/PROMPT_CODEX.md`
- `docs/REFERENCIAS.md`
- `docs/LIMITACOES.md`

Evite duplicações extensas entre documentos e utilize links internos quando apropriado.

## 15. Material para apresentação

Prepare um material de apresentação com aproximadamente 12 slides.

Estrutura sugerida:

1. Capa, disciplina e integrantes.
2. Contextualização e importância dos testes.
3. Conceito de teste de unidade.
4. Ferramentas de teste e justificativa da escolha.
5. Objetivos e metodologia do estudo de caso.
6. Arquitetura do UnitTest Lab.
7. Estudo de caso EduCheck.
8. Estudo de caso ShopCheck.
9. Demonstração prática dos testes.
10. Resultados, falhas e cobertura.
11. Vantagens, desvantagens, limitações e trabalhos futuros.
12. Conclusão, uso de IA e referências.

Cada slide deverá possuir:

- Título.
- Conteúdo objetivo.
- Sugestão de imagem, gráfico ou diagrama, quando relevante.
- Notas para o apresentador.
- Tempo estimado.
- Identificação do integrante responsável.

Evite slides com excesso de texto.

Gere o roteiro em Markdown e, se houver suporte técnico no ambiente, uma apresentação editável em PPTX.

Não declare que um arquivo de apresentação foi criado caso não tenha conseguido gerá-lo.

## 16. Divisão da apresentação

Organize uma divisão equilibrada entre os integrantes:

- Hugo: contextualização, fundamentos, objetivos e metodologia.
- Thiago: ferramentas, comparativo e demonstração do EduCheck.
- Vitor: demonstração do ShopCheck e testes parametrizados.
- Kelvin: resultados, cobertura, limitações, trabalhos futuros e conclusão.

Planeje aproximadamente 4 a 5 minutos por integrante, garantindo que o tempo total, incluindo transições, não ultrapasse 20 minutos.

A distribuição poderá ser ajustada pelo grupo.

## 17. Demonstração ao vivo

Crie um roteiro detalhado para a apresentação prática, especificando:

- Qual aplicação abrir.
- Qual versão selecionar.
- Quais valores inserir.
- Qual comportamento incorreto mostrar.
- Qual teste executar.
- Como explicar a assertion.
- Como identificar a causa da falha.
- Qual correção apresentar.
- Como executar novamente os mesmos testes.
- Como analisar os resultados.
- Como apresentar a cobertura de código.

A demonstração precisa ser simples, previsível e reproduzível.

Mantenha versões defeituosas e corrigidas disponíveis para que a apresentação possa ser repetida sem alterar manualmente arquivos.

Prepare um plano de contingência com relatórios, saídas reais do terminal e evidências previamente registradas, caso ocorra algum problema durante a apresentação ao vivo.

## 18. Registro do uso de inteligência artificial

Como o professor exige a identificação da IA utilizada e dos prompts:

- Registre a utilização do ChatGPT no planejamento.
- Registre a utilização do OpenAI Codex no desenvolvimento.
- Informe os modelos específicos apenas se forem conhecidos.
- Salve este prompt integralmente em `docs/PROMPT_CODEX.md`.
- Documente as principais atividades realizadas com auxílio de IA.
- Registre decisões arquiteturais sugeridas pela IA.
- Documente limitações encontradas.
- Diferencie verificações automatizadas de revisões humanas.
- Não atribua aos integrantes atividades que eles ainda não realizaram.
- Identifique os pontos que deverão ser revisados pelo grupo antes da entrega.

## 19. Referências

Utilize fontes confiáveis e documentação oficial, incluindo:

- https://docs.pytest.org/
- https://docs.python.org/3/library/unittest.html
- https://docs.python.org/3/library/decimal.html
- https://pytest-cov.readthedocs.io/
- https://junit.org/
- https://jestjs.io/docs/getting-started
- https://docs.streamlit.io/

Inclua referências bibliográficas em formato ABNT, com datas reais de acesso.

Não invente artigos científicos, autores, DOI, datas ou referências bibliográficas.

## 20. Critérios de aceitação

O projeto somente deverá ser considerado concluído quando:

- Os dois softwares estiverem implementados.
- As interfaces estiverem funcionais.
- As regras de negócio estiverem isoladas das interfaces.
- As versões defeituosas e corrigidas estiverem disponíveis.
- Os testes unitários estiverem implementados.
- Os defeitos intencionais forem detectados pelos testes.
- As versões corrigidas passarem em todos os testes definidos.
- A mesma suíte for utilizada para comparar as duas versões.
- Os resultados reais estiverem registrados.
- A cobertura de código estiver disponível.
- O comparativo de ferramentas estiver documentado.
- O exemplo em Unittest estiver executado.
- Os comandos de instalação e execução estiverem documentados.
- O roteiro da apresentação estiver concluído.
- Os critérios acadêmicos estiverem contemplados.
- O uso de IA estiver documentado.
- As limitações estiverem declaradas.
- O projeto puder ser reproduzido em outro computador.

Caso algum critério não possa ser atendido, registre-o como pendente, explicando o motivo.

## 21. Fluxo de desenvolvimento

Execute o desenvolvimento nas seguintes fases:

Fase 1 — Análise dos documentos e planejamento.

Fase 2 — Estruturação do projeto e configuração do ambiente.

Fase 3 — Desenvolvimento das regras de negócio.

Fase 4 — Implementação das versões defeituosas e corrigidas.

Fase 5 — Implementação dos testes unitários.

Fase 6 — Execução dos experimentos e geração de evidências.

Fase 7 — Desenvolvimento das interfaces gráficas.

Fase 8 — Desenvolvimento do painel de testes.

Fase 9 — Comparativo entre ferramentas.

Fase 10 — Documentação acadêmica.

Fase 11 — Preparação dos slides e roteiro.

Fase 12 — Revisão geral, validação e preparação da entrega.

Atualize o arquivo `PROGRESS.md` ao finalizar cada etapa.

Utilize `ROADMAP.md` para registrar etapas e pendências e `AGENTS.md` para orientar futuras interações com agentes de desenvolvimento.

## 22. Diretrizes finais

Não se limite a fornecer sugestões ou exemplos de código na conversa.

Crie efetivamente os arquivos no workspace, implemente as funcionalidades, instale as dependências necessárias quando permitido, execute os testes e valide o projeto.

Priorize inicialmente as regras de negócio, os testes e as evidências, deixando melhorias visuais secundárias para depois.

Não sobrescreva arquivos existentes sem necessidade.

Não invente resultados.

Não introduza complexidade que não contribua para o aprendizado.

Ao finalizar, apresente um resumo contendo:

- Arquivos criados.
- Funcionalidades implementadas.
- Resultados reais dos testes.
- Defeitos encontrados.
- Cobertura obtida.
- Comandos para executar o projeto.
- Pendências.
- Limitações.
- Recomendações para a apresentação.

Inicie agora a análise dos documentos fornecidos e prossiga com a execução das fases de desenvolvimento do UnitTest Lab.