# UNITTEST LAB — APRIMORAMENTO VISUAL DA APRESENTAÇÃO E ROTEIRO DOS APRESENTADORES

## 1. Contextualização

Complementando as orientações anteriores sobre fundamentação científica, referências bibliográficas e atualização acadêmica, realize uma revisão completa da apresentação PowerPoint existente do UnitTest Lab.

O software já está implementado e validado. Não reconstrua as aplicações ou altere suas regras de negócio.

Nesta etapa, concentre-se na qualidade visual, didática e acadêmica dos slides e na elaboração de um roteiro detalhado para os quatro apresentadores.

## 2. Preferências do professor

O professor prefere apresentações:

- Objetivas.
- Sucintas.
- Visuais.
- Com palavras-chave.
- Com frases curtas e explicativas.
- Com diagramas e representações gráficas.
- Com imagens relacionadas ao estudo de caso.
- Sem grandes blocos de texto.
- Sem parágrafos extensos.
- Sem leitura excessiva durante a apresentação.

O slide deve complementar a fala do apresentador, não substituí-la.

Transfira explicações detalhadas, definições extensas e discussões científicas para as notas do apresentador, roteiro de fala e documentação acadêmica.

## 3. Inspeção e preservação

Analise a apresentação existente:

`apresentacao/UnitTest Lab.pptx`

Analise também os scripts responsáveis por sua geração, caso existam.

Preserve a identidade visual do UnitTest Lab, mantendo elementos que já funcionam adequadamente.

Crie uma cópia de segurança antes de modificar a apresentação.

Integre as orientações deste prompt com os requisitos de fundamentação científica fornecidos anteriormente.

## 4. Direção de arte

Atue também como designer especializado em apresentações acadêmicas e tecnológicas.

Utilize:

- Formato widescreen 16:9.
- Identidade visual moderna e tecnológica.
- Paleta de cores consistente.
- Tipografia profissional.
- Alto contraste para projeção.
- Títulos grandes.
- Ícones vetoriais consistentes.
- Diagramas editáveis.
- Gráficos de resultados.
- Capturas reais do software.
- Trechos pequenos de código com destaque de sintaxe.
- Espaçamento adequado.
- Hierarquia visual clara.

Utilize azul para EduCheck, verde para ShopCheck, vermelho para falhas, verde para testes aprovados e uma cor complementar para conceitos científicos.

Adapte essas cores à identidade visual existente.

Não utilize imagens genéricas apenas como decoração.

Toda imagem deve possuir uma função explicativa.

## 5. Regras de composição dos slides

Cada slide deverá transmitir uma ideia central.

Preferencialmente, utilize:

- Um título curto.
- Uma frase explicativa.
- Até três ou quatro conceitos essenciais.
- Um elemento visual principal.
- Referência bibliográfica discreta no rodapé.

Como referência de composição, procure dedicar aproximadamente 60% a 70% do espaço aos elementos visuais nos slides conceituais, utilizando o restante para textos e palavras-chave.

Não trate essa proporção como obrigação rígida.

Evite textos corridos.

Utilize fontes de tamanho confortável para leitura em projetores, preferencialmente entre 32 e 44 pontos para títulos e entre 22 e 28 pontos para conteúdos principais.

Referências e legendas podem utilizar tamanhos menores, desde que legíveis.

## 6. Elementos visuais obrigatórios

### 6.1. Conceito de teste de unidade

Crie um diagrama mostrando:

Dados de entrada → Função isolada → Resultado obtido → Assertion → Resultado esperado.

Demonstre visualmente que o teste verifica uma pequena unidade de código.

Frase sugerida:

"Pequenas unidades. Resultados verificáveis."

### 6.2. Pirâmide de testes

Crie uma pirâmide vetorial editável com três níveis:

- Sistema: 10%.
- Integração: 20%.
- Unidade: 70%.

Destaque visualmente a base da pirâmide, correspondente ao foco do UnitTest Lab.

Utilize palavras-chave:

- Sistema: maior escopo.
- Integração: componentes juntos.
- Unidade: funções isoladas, rapidez e repetibilidade.

Explique nas notas que os percentuais representam uma recomendação genérica, não uma distribuição obrigatória ou uma medição do projeto.

Fontes:

- Marco Tulio Valente, Engenharia de Software Moderna, seção 8.1.
- Professor Mehran Misaghi, material Testes de Software, página 11.
- Mike Cohn, conforme atribuição presente nas fontes.

### 6.3. Princípios FIRST

Crie um infográfico contendo cinco cartões horizontais.

Cada cartão deverá possuir:

- Letra grande.
- Palavra em inglês.
- Tradução em português.
- Ícone representativo.
- Uma expressão curta.

F — Fast: rápidos. Ícone de velocidade.

I — Independent: independentes. Ícone de componentes separados.

R — Repeatable: repetíveis ou determinísticos. Ícone de repetição.

S — Self-checking: autoverificáveis. Ícone de verificação.

T — Timely: oportunos. Ícone de relógio.

Utilize como fontes Valente (2020), seção 8.3.1, e o material do professor, página 29.

Não afirme que todos os princípios foram comprovados sem verificar as evidências existentes.

Não afirme que o projeto adotou TDD apenas porque possui testes.

### 6.4. Padrão AAA

Crie uma representação visual de três etapas:

Arrange → Act → Assert.

Apresente:

- Preparar os dados.
- Executar a unidade.
- Verificar o resultado.

Inclua um trecho curto e verdadeiro de um teste existente no EduCheck ou ShopCheck.

Não invente nomes de funções ou valores esperados diferentes do código real.

### 6.5. Testabilidade e arquitetura

Crie um diagrama comparativo lado a lado.

Lado esquerdo: código acoplado.

- Interface gráfica.
- Regras de negócio misturadas.
- Dependências.
- Dificuldade de isolamento.

Lado direito: arquitetura do UnitTest Lab.

- Interface Streamlit.
- Módulos de regras de negócio.
- EduCheck.
- ShopCheck.
- Pytest acessando diretamente as funções.

Destaque que os testes de unidade não dependem da interface Streamlit.

Utilize a arquitetura real descrita em ARCHITECTURE.md.

Fonte: Valente (2020), seção 8.5.

Frase sugerida:

"Separar responsabilidades facilita testar o software."

### 6.6. Comparativo de ferramentas

Utilize quatro cartões com nomes, logos oficiais quando disponíveis e características principais:

- Pytest.
- Unittest.
- JUnit.
- Jest.

Destaque Pytest como ferramenta principal.

Diferencie as ferramentas efetivamente executadas das ferramentas comparadas bibliograficamente.

Mantenha apenas informações essenciais no slide.

Transfira a comparação detalhada, vantagens e desvantagens para o roteiro de fala e documentação.

### 6.7. Trabalhos científicos relacionados

Crie uma linha do tempo com três pontos:

2020 — BugsInPy.

- 493 defeitos reais na publicação original.
- 17 projetos Python.
- Versões defeituosas e corrigidas.
- Testes reproduzíveis.

2024 — An Empirical Study of Fault Localization in Python Programs.

- 135 defeitos.
- 13 projetos.
- Sete técnicas individuais.
- 945 experimentos com essas técnicas.

2026 — UnitTest Lab.

- Dois softwares didáticos.
- 43 testes.
- Dois defeitos intencionais.

Mostre a relação bibliográfica direta entre o BugsInPy e o artigo de 2024.

Diferencie pesquisas reais publicadas por terceiros dos experimentos didáticos do grupo.

Não apresente o UnitTest Lab como uma reprodução integral dos artigos.

Utilize as referências científicas verificadas anteriormente.

### 6.8. EduCheck

Execute a aplicação existente e produza capturas reais de tela.

Mostre o cenário:

- Nota 10.
- Frequência 60%.
- Aprovação indevida.
- Reprovação por faltas esperada.

Crie uma composição visual contendo:

- Captura da interface.
- Regra de negócio.
- Resultado esperado.
- Resultado obtido.
- Assertion que falhou.
- Correção da ordem lógica.

Utilize marcações visuais para destacar os campos relevantes da captura.

Não utilize uma imagem gerada por IA para simular uma evidência de execução.

### 6.9. ShopCheck

Execute o software e produza capturas reais mostrando o cenário de compra de R$ 200,00.

Compare:

Versão defeituosa:

`subtotal > 200`

Versão corrigida:

`subtotal >= 200`

Apresente a diferença entre o frete incorreto de R$ 25,00 e o frete correto de R$ 0,00.

Crie também uma representação gráfica dos valores-limite:

- R$ 199,99.
- R$ 200,00.
- R$ 200,01.

Destaque a fronteira crítica.

Relacione esse exemplo ao exercício sobre conceito A presente na página 39 do material do professor.

### 6.10. Resultados experimentais

Utilize gráficos editáveis e cartões numéricos.

Resultados anteriormente registrados, sujeitos à conferência nos relatórios:

Versão defeituosa:

- 43 testes coletados.
- 40 aprovados.
- Três reprovados.

Versão corrigida:

- 43 testes coletados.
- 43 aprovados.
- Zero reprovados.

Destaque que as três falhas revelaram dois defeitos intencionais.

Crie um gráfico comparativo antes e depois, utilizando verde e vermelho acompanhados de rótulos.

Inclua uma captura real do painel de testes do UnitTest Lab ou uma saída legível do Pytest.

### 6.11. Cobertura de código

Crie uma representação visual mostrando 100% de cobertura de linhas e ramificações nas duas versões, dentro do escopo medido.

Destaque a seguinte ideia:

"Cobertura completa não significa ausência de defeitos."

Utilize uma comparação visual entre:

- Versão defeituosa: 100% de cobertura e três testes que falharam.
- Versão corrigida: 100% de cobertura e todos os testes aprovados.

Fundamente a discussão no livro de Valente e no material do professor.

### 6.12. Depuração e manutenção

Crie um fluxograma visual:

Reproduzir → Localizar → Identificar a causa → Corrigir → Reexecutar os testes.

Utilize Fundamentos de Manutenção de Software, de Marco Tulio Valente, como fundamentação.

Diferencie as etapas de depuração apresentadas pelo autor da reexecução dos testes utilizada no projeto.

Apresente limitações e trabalhos futuros por meio de palavras-chave e ícones.

### 6.13. Utilização de inteligência artificial

Crie um slide visual dividido em três áreas:

ChatGPT:

- Planejamento.
- Pesquisa bibliográfica assistida.
- Prompts.

Codex:

- Desenvolvimento.
- Testes e relatórios.
- Documentação e apresentação.

Grupo:

- Escolhas e decisões.
- Revisão.
- Estudo e interpretação dos resultados.

Diferencie atividades efetivamente realizadas de atividades ainda pendentes de revisão humana.

Informe onde os prompts completos estão armazenados.

Não coloque textos extensos dos prompts no slide.

## 7. Capturas de tela e imagens

Crie uma pasta de recursos visuais, preferencialmente:

`apresentacao/assets/`

Organize:

- Capturas reais do EduCheck.
- Capturas reais do ShopCheck.
- Capturas do painel Pytest.
- Capturas dos relatórios.
- Diagramas.
- Gráficos.
- Logos e ícones.
- Fontes e atribuições dos recursos.

Utilize automação de navegador ou ferramentas disponíveis no ambiente para capturar as interfaces reais.

Recorte as imagens para eliminar áreas desnecessárias, informações pessoais, caminhos locais e elementos irrelevantes.

Mantenha resolução adequada à projeção.

Priorize formas nativas do PowerPoint para diagramas, pirâmides, cartões, tabelas e gráficos, permitindo edição posterior.

Caso utilize imagens externas, registre a origem e a licença.

## 8. Estrutura sugerida da apresentação

Organize aproximadamente 14 slides principais:

1. Capa.
2. Conceito de teste de unidade.
3. Pirâmide de testes.
4. Princípios FIRST e padrão AAA.
5. Testabilidade e arquitetura.
6. Ferramentas de teste unitário.
7. Trabalhos científicos relacionados.
8. EduCheck e demonstração.
9. ShopCheck e demonstração.
10. Resultados experimentais.
11. Cobertura de código.
12. Manutenção, limitações e trabalhos futuros.
13. Conclusão e utilização de IA.
14. Referências bibliográficas.

Inclua slides de apoio após as referências, caso necessários.

Os slides de apoio não deverão aumentar o tempo previsto da apresentação principal.

## 9. Roteiro completo de apresentação

Crie um documento denominado:

`docs/ROTEIRO_APRESENTACAO_COMPLETO.md`

Elabore falas naturais, objetivas e didáticas para cada integrante.

Para cada slide, registre:

- Número.
- Título.
- Apresentador.
- Tempo estimado.
- Objetivo.
- Conceitos que precisam ser explicados.
- Texto sugerido para a fala.
- Elementos visuais que deverão ser destacados.
- Referências utilizadas.
- Transição para o próximo slide.

O roteiro não deverá ser apenas uma reprodução dos textos dos slides.

Inclua explicações suficientes para que os integrantes compreendam o conteúdo e consigam apresentá-lo sem depender da leitura.

## 10. Divisão e controle de tempo

Utilize como planejamento inicial:

Hugo — 4 minutos e 20 segundos:

- Introdução.
- Conceito.
- Pirâmide.
- FIRST e AAA.
- Arquitetura.

Thiago — 4 minutos e 40 segundos:

- Ferramentas.
- Trabalhos científicos.
- EduCheck.

Vitor — 4 minutos e 30 segundos:

- ShopCheck.
- Demonstração.
- Resultados.

Kelvin — 4 minutos e 30 segundos:

- Cobertura.
- Manutenção.
- Limitações.
- Conclusão.
- Utilização de IA.
- Referências.

Tempo total previsto: 18 minutos.

Margem: dois minutos.

Inclua as demonstrações ao vivo no tempo de cada integrante.

Caso seja necessário ajustar a distribuição, preserve o equilíbrio do grupo e o limite máximo de 20 minutos.

## 11. Roteiro da demonstração prática

Atualize o roteiro existente com instruções precisas:

- Aplicação que deverá estar aberta.
- Versão selecionada.
- Dados de entrada.
- Resultado incorreto.
- Teste a executar.
- Assertion que deverá falhar.
- Correção a apresentar.
- Nova execução.
- Resultado final.
- Transição para os slides.

Prepare uma contingência utilizando capturas reais e relatórios existentes.

A demonstração deve ser curta e previsível.

## 12. Guia de estudo individual

Crie materiais individuais de estudo para Hugo, Thiago, Vitor e Kelvin.

Cada material deverá conter:

- Conceitos sob responsabilidade do integrante.
- Explicações aprofundadas.
- Relação com os artigos e livros.
- Exemplos práticos.
- Perguntas possíveis do professor.
- Respostas fundamentadas.
- Pontos que precisam ser revisados.

Organize esses materiais para que todos os integrantes também possam compreender o projeto completo.

## 13. Referências bibliográficas

Inclua referências resumidas nos rodapés dos slides correspondentes.

Priorize:

- Marco Tulio Valente, Engenharia de Software Moderna.
- Marco Tulio Valente, Fundamentos de Manutenção de Software.
- Mehran Misaghi, material didático Testes de Software.
- Widyasari et al., BugsInPy, 2020.
- Rezaalipour e Furia, 2024.
- Documentação oficial das ferramentas.

Inclua Sommerville, Pressman e Maxim quando o conteúdo correspondente tiver sido efetivamente consultado, diferenciando referências recomendadas de referências utilizadas.

Não invente páginas, citações, resultados ou fontes.

Mantenha as referências completas na documentação acadêmica.

## 14. Revisão visual e critérios de aceitação

Renderize todos os slides para inspeção visual.

Verifique individualmente:

- Legibilidade.
- Contraste.
- Alinhamento.
- Espaçamento.
- Ausência de sobreposição.
- Ausência de textos cortados.
- Qualidade das capturas.
- Correção dos diagramas.
- Correspondência dos gráficos com os resultados reais.
- Referências bibliográficas.
- Consistência visual.
- Tempo total da apresentação.

Utilize as notas dos apresentadores para armazenar o conteúdo detalhado.

Não considere a tarefa concluída apenas porque um arquivo PPTX foi gerado.

## 15. Entregáveis

Ao finalizar, disponibilize:

1. Apresentação PowerPoint atualizada e editável.
2. Versão PDF para consulta, se possível.
3. Recursos visuais organizados.
4. Capturas reais do projeto.
5. Roteiro completo de apresentação.
6. Roteiro da demonstração prática.
7. Guias de estudo dos quatro integrantes.
8. Referências atualizadas.
9. Slides complementares de apoio.
10. Registro de utilização de IA e deste prompt.
11. Relatório de revisão visual.
12. Atualização de PROGRESS.md e ROADMAP.md.

Preserve o software e os resultados existentes.

Priorize uma apresentação visual, científica, objetiva, didática e profissional, apropriada para a disciplina de Engenharia de Software II.

Inicie agora a inspeção da apresentação existente e execute o aprimoramento visual.