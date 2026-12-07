# UNITTEST LAB — FASE 13: COMPLEMENTAÇÃO CIENTÍFICA, FUNDAMENTAÇÃO TEÓRICA E REVISÃO DA APRESENTAÇÃO

## 1. Contextualização e estado atual do projeto

Com base nas informações e referências que forneci para esta etapa do UnitTest Lab, execute a parte prática: organize a fundamentação científica, atualize a documentação acadêmica e revise os slides.

Informações acadêmicas:

- Instituição: Instituto Federal Catarinense — Campus Araquari.
- Curso: Bacharelado em Sistemas de Informação.
- Disciplina: Engenharia de Software II.
- Professor: Mehran Misaghi.
- Integrantes: Hugo, Thiago, Vitor e Kelvin.
- Tema: Ferramentas de Teste de Unidade.
- Entrega: 07/12/2026.
- Apresentações: 08 ou 10/12/2026, conforme confirmação do grupo.
- Tempo máximo: 20 minutos.

Título acadêmico sugerido:

**Ferramentas de Teste de Unidade: uma análise experimental da detecção de defeitos em regras de negócio utilizando Pytest.**

Mantenha UnitTest Lab como nome do software.

## 2. Preservação da implementação existente

Não reconstrua o projeto do zero.

Não substitua o software, a arquitetura, as regras de negócio, a identidade visual ou a suíte de testes sem necessidade.

O projeto possui:

- EduCheck.
- ShopCheck.
- Interface web Streamlit.
- Implementações defeituosas e corrigidas.
- Pytest.
- Pytest-cov.
- Comparativo com Unittest.
- Relatórios XML, JSON e HTML.
- Painel de execução real dos testes.
- Documentação acadêmica.
- Apresentação editável em PowerPoint.

Resultados anteriormente registrados:

| Versão | Coletados | Aprovados | Reprovados | Cobertura de linhas | Cobertura de ramificações |
|---|---:|---:|---:|---:|---:|
| Defeituosa | 43 | 40 | 3 | 100% | 100% |
| Corrigida | 43 | 43 | 0 | 100% | 100% |

Confirme esses dados nos relatórios existentes.

A cobertura se refere exclusivamente aos módulos de negócio incluídos na medição, não ao software inteiro.

As três falhas de teste correspondem a dois defeitos intencionais distintos.

Preserve todas as evidências anteriores.

A prioridade desta etapa é acadêmica e documental, não a expansão de funcionalidades.

## 3. Inspeção obrigatória dos arquivos existentes

Antes de modificar qualquer arquivo, leia:

- AGENTS.md.
- README.md.
- ARCHITECTURE.md.
- PROGRESS.md.
- ROADMAP.md.
- seminarios.md.
- Registro de Decisões do Seminário.md.
- Documentação acadêmica existente em docs/.
- Evidências existentes em reports/.
- Roteiro da apresentação.
- Apresentação existente em apresentacao/UnitTest Lab.pptx.
- Scripts utilizados para gerar a apresentação, caso existam.
- Fontes acadêmicas em PDF e HTML adicionadas ao workspace.

Localize os arquivos acadêmicos mesmo que estejam em diretórios diferentes ou possuam pequenas diferenças de nome.

Identifique a estrutura atual e atualize-a sem criar documentos redundantes.

Preserve os arquivos originais fornecidos pelo professor.

Crie uma cópia de segurança da apresentação antes de modificá-la.

## 4. Fontes acadêmicas obrigatórias

Utilize como referências principais:

1. Engenharia de Software Moderna, Marco Tulio Valente, 2020.
2. Fundamentos de Manutenção de Software, Marco Tulio Valente, 2026.
3. Material didático Testes de Software, professor Mehran Misaghi.
4. BugsInPy, Widyasari et al., 2020.
5. An Empirical Study of Fault Localization in Python Programs, Rezaalipour e Furia, 2024.

Utilize como referências técnicas:

- Documentação oficial do Pytest.
- Documentação oficial do Pytest-cov.
- Documentação oficial do Unittest.
- Documentação oficial do JUnit.
- Documentação oficial do Jest.
- Documentação oficial do Streamlit, quando pertinente.

Considere também Ian Sommerville e Roger Pressman e Bruce Maxim como referências complementares.

Não invente referências ou citações.

Se não houver acesso à internet, utilize os arquivos locais e registre quais fontes não puderam ser consultadas.

## 5. Fundamentação teórica — Engenharia de Software Moderna

Fonte:

VALENTE, Marco Tulio. Engenharia de Software Moderna: Princípios e Práticas para Desenvolvimento de Software com Produtividade. Editora Independente, 2020.

Livro:

https://engsoftmoderna.info/

Capítulo 8:

https://engsoftmoderna.info/cap8.html

Utilize também o arquivo HTML local denominado aproximadamente:

Cap. 8_ Testes – Engenharia de Software Moderna.htm

Analise especialmente:

- Seção 8.1 — Introdução.
- Seção 8.2 — Testes de unidade.
- Seção 8.2.1 — Definições.
- Seção 8.2.3 — Benefícios.
- Seção 8.3.1 — Princípios FIRST.
- Seção 8.4 — Cobertura de testes.
- Seção 8.4.2 — Outras definições de cobertura.
- Seção 8.5 — Testabilidade.
- Seção 8.6 — Mocks.
- Seção 8.7 — TDD.
- Seção 8.10.1 — Testes caixa-preta e caixa-branca.
- Seção 8.10.2 — Seleção de dados de teste.
- Exercício de fixação 7.

Relacione os conceitos do livro com a implementação existente.

Explique:

- Por que os testes de unidade formam a base da pirâmide de testes.
- Por que a ausência de falhas não comprova a inexistência de defeitos.
- Como as assertions verificam resultados esperados.
- Como as fixtures permitem executar a mesma suíte nas duas versões.
- Como os princípios FIRST se relacionam com os testes existentes.
- Como a arquitetura favorece a testabilidade.
- Por que a separação entre interface e regras de negócio facilita os testes.
- Como valores-limite contribuem para detectar defeitos.
- Por que cobertura de código não equivale à correção do software.
- Por que não foi necessário utilizar mocks nos cenários atuais.
- Por que a metodologia adotada não deve ser automaticamente classificada como TDD.

Verifique cada relação no código existente antes de declarar que determinado princípio foi atendido.

## 6. Fundamentação teórica — Fundamentos de Manutenção de Software

Fonte:

VALENTE, Marco Tulio. Fundamentos de Manutenção de Software. Editora Independente, 2026.

https://manutencaosoftware.org/

Consulte:

- Capítulo 1 — Introdução e tipos de manutenção.
- Capítulo 5 — Bugs.
- Capítulo 6 — Depuração.
- Capítulo 8 — Sistemas Legados, especialmente seção 8.2.3, Testes Automatizados.

Links:

https://manutencaosoftware.org/cap1

https://manutencaosoftware.org/cap5

https://manutencaosoftware.org/cap6

https://manutencaosoftware.org/cap8

Utilize o livro para fundamentar:

- Diferença entre defeito e falha.
- Manutenção corretiva.
- Depuração.
- Reprodução de defeitos.
- Localização.
- Identificação da causa raiz.
- Correção.
- Proteção contra regressões.
- Importância dos testes automatizados na evolução de sistemas.

Relacione as quatro etapas da depuração apresentadas no capítulo 6 com o EduCheck e o ShopCheck.

Diferencie o processo descrito na literatura da etapa complementar de reexecução da suíte para confirmar a correção.

Não classifique o UnitTest Lab como sistema legado.

Respeite os direitos autorais. Utilize paráfrases, referências e diagramas próprios, sem redistribuir integralmente o conteúdo do livro.

## 7. Fundamentação no material didático do professor

Analise integralmente o arquivo:

ESWII - Testes de Software-1.pdf

O material possui 86 slides e foi elaborado pelo professor Mehran Misaghi, com base no capítulo 8 de Engenharia de Software Moderna.

Priorize as seguintes páginas do PDF:

- Página 5: testes manuais e automatizados.
- Página 6: limitações fundamentais dos testes.
- Página 7: defeito e falha.
- Página 8: verificação e validação.
- Página 11: pirâmide de testes.
- Página 16: testes de unidade.
- Página 22: padrão Arrange, Act, Assert.
- Página 23: frameworks xUnit.
- Página 28: benefícios dos testes de unidade.
- Página 29: princípios FIRST.
- Página 31: cobertura de comandos.
- Página 34: cobertura de ramificações.
- Página 35: exemplo de cobertura.
- Página 36: cobertura ideal.
- Página 39: exercício sobre conceito escolar A.
- Páginas 42 a 45: testabilidade e extração de regras de negócio.
- Páginas 80 e 81: técnicas caixa-preta, caixa-branca e equivalência.
- Demais páginas relevantes sobre valores-limite e regressão.

Confirme as páginas no documento original.

Inclua referências ao material didático na documentação e nos slides.

## 8. Relação direta entre o exercício do professor e o ShopCheck

Este ponto é obrigatório.

Na página 39 do material do professor, existe um exercício que estabelece que um aluno deve receber conceito A quando sua nota for maior ou igual a 90.

A implementação utiliza incorretamente:

`nota > 90`

A implementação correta seria:

`nota >= 90`

O defeito manifesta-se especificamente com a nota 90.

Esse exercício também aparece no capítulo 8 de Engenharia de Software Moderna, exercício de fixação 7.

Relacione esse exemplo ao ShopCheck:

- Regra: compras iguais ou superiores a R$ 200 possuem frete grátis.
- Defeito: utilização de `>` no lugar de `>=`.
- Entrada crítica: R$ 200,00.

Crie uma tabela comparativa e um diagrama de valores-limite.

Explique que testes com valores claramente abaixo e acima da fronteira podem exercitar todas as ramificações sem detectar o erro existente exatamente no limite.

Não afirme que o professor forneceu diretamente o código do ShopCheck.

Registre que a relação didática foi identificada durante a complementação bibliográfica.

## 9. Trabalho relacionado — BugsInPy

Referência:

WIDYASARI, Ratnadira et al. BugsInPy: A Database of Existing Bugs in Python Programs to Enable Controlled Testing and Debugging Studies. ESEC/FSE, ACM, 2020, p. 1556–1560.

DOI:

https://doi.org/10.1145/3368089.3417943

PDF de acesso gratuito:

https://arxiv.org/pdf/2401.15481

Repositório institucional:

https://ink.library.smu.edu.sg/sis_research/5630/

Evento oficial:

https://2020.esec-fse.org/details/esecfse-2020-tool-demos/26/BugsInPy-A-Database-of-Existing-Bugs-in-Python-Programs-to-Enable-Controlled-Testing

Repositório de código:

https://github.com/soarsmu/BugsInPy

Pesquisa no Google Acadêmico:

https://scholar.google.com/scholar?q=BugsInPy+A+Database+of+Existing+Bugs+in+Python+Programs

O artigo original foi publicado em 2020. A versão do arXiv foi disponibilizada posteriormente, em 2024.

Analise especialmente as seções 1, 2 e 3 e a Tabela 1.

Extraia e valide:

- Problema de pesquisa.
- Objetivos.
- Metodologia de seleção de defeitos.
- Critérios de reprodução.
- Critérios de isolamento das correções.
- Versões defeituosas e corrigidas.
- Testes capazes de evidenciar os defeitos.
- Artefatos e relatórios.
- Limitações.

Dados iniciais verificados:

- 493 defeitos reais na publicação original.
- 17 projetos Python.
- 831 horas de trabalho estimadas na construção e validação da base.
- Utilização de projetos como Pandas, Keras, FastAPI, Matplotlib e Ansible.
- Utilização de frameworks de teste como Pytest e Unittest nos projetos catalogados.

Relacione a metodologia do artigo com:

- Módulos buggy.py e fixed.py.
- Suíte compartilhada de testes.
- Correções isoladas.
- Reprodução dos experimentos.
- Relatórios de execução e cobertura.

Não declare que os defeitos do UnitTest Lab foram extraídos do BugsInPy.

A fundamentação foi incorporada posteriormente à implementação inicial.

Não declare que o grupo reproduziu a pesquisa original.

## 10. Trabalho relacionado — localização de defeitos em Python

Analise o PDF local:

s10664-024-10475-3.pdf

Referência:

REZAALIPOUR, Mohammad; FURIA, Carlo A. An empirical study of fault localization in Python programs. Empirical Software Engineering, v. 29, artigo 92, 2024.

Publicação original:

https://doi.org/10.1007/s10664-024-10475-3

Pacote experimental:

https://doi.org/10.6084/m9.figshare.23254688

O artigo foi publicado em 13 de junho de 2024 pela Springer.

Analise:

- Resumo.
- Seção 1 — Introdução.
- Seção 2 — Fault Localization and FauxPy.
- Seção 2.2 — Mutation-Based Fault Localization.
- Seção 2.3 — Predicate Switching.
- Seção 4 — Experimental Design.
- Seção 4.1 — Subjects.
- Seção 4.7 — Experimental Methodology.
- Seção 5 — Resultados.
- Ameaças à validade.
- Seção 6 — Conclusões.

Dados iniciais verificados:

- 135 defeitos reais selecionados.
- 13 projetos Python de código aberto.
- Sete técnicas individuais de localização.
- Quatro famílias de técnicas.
- 945 experimentos com técnicas individuais.
- Utilização da ferramenta FauxPy.
- Compatibilidade do FauxPy com Pytest e Unittest.
- Utilização direta da base BugsInPy.
- Melhor efetividade relativa das técnicas baseadas em espectro no contexto estudado, seguidas das técnicas baseadas em mutação.

Diferencie detecção de falhas de localização automatizada de defeitos.

Relacione a seção 2.2 ao erro de operador relacional no ShopCheck.

Relacione a investigação de condições lógicas ao EduCheck.

Não declare que o UnitTest Lab implementou algoritmos de localização automatizada de defeitos, testes de mutação completos ou FauxPy.

Apresente o FauxPy como ferramenta complementar e possibilidade de trabalho futuro.

Explique que a versão do BugsInPy utilizada no estudo de 2024 possuía 501 defeitos, enquanto a publicação original de 2020 apresentava 493.

## 11. Relação entre os dois artigos científicos

Crie uma seção denominada Trabalhos Relacionados.

Elabore um diagrama mostrando:

- 2020: desenvolvimento da base BugsInPy.
- 2024: utilização da base BugsInPy na pesquisa sobre localização de defeitos.
- 2026: contextualização bibliográfica dos experimentos do UnitTest Lab.

Explique que os dois artigos possuem conexão científica direta, pois o segundo utiliza a base desenvolvida pelo primeiro.

Crie fichamentos contendo:

- Identificação bibliográfica.
- Objetivo.
- Metodologia.
- Resultados.
- Limitações.
- Contribuição para o UnitTest Lab.
- Seções e páginas consultadas.
- Link oficial.

Separe os resultados publicados pelos pesquisadores dos resultados obtidos pelo grupo.

## 12. Caso real complementar

Caso seja possível acessar o repositório oficial do BugsInPy, selecione um único defeito real de um projeto Python relacionado a uma condição lógica ou operador de comparação.

Priorize casos pequenos e fáceis de compreender.

Documente:

- Projeto.
- Identificador real do defeito.
- Commit defeituoso.
- Commit corrigido.
- Regra esperada.
- Comportamento incorreto.
- Correção realizada.
- Teste que revela a falha.
- Relação com EduCheck ou ShopCheck.
- Fonte oficial.

A análise documental é suficiente.

Não instale um terceiro sistema nem altere a arquitetura existente para reproduzir esse caso.

Caso não encontre um defeito individual verificável, mantenha a discussão dos estudos científicos e registre essa limitação.

Não invente identificadores, commits ou resultados.

## 13. Referências complementares

Considere:

Ian Sommerville — Software Engineering, 10ª edição, capítulo 8.

https://www.pearson.com/en-gb/subject-catalog/p/Sommerville-Software-Engineering-Global-Edition-10th-Edition/P200000005464

Roger S. Pressman e Bruce R. Maxim — Software Engineering: A Practitioner's Approach, 9ª edição, capítulo 19.

https://www.mheducation.com/highered/product/software-engineering-a-practitioners-approach-pressman.html?exactIsbn=true

Caso não tenha acesso ao conteúdo integral, registre-os como bibliografia complementar recomendada.

Não invente citações, páginas ou conceitos atribuídos a capítulos não consultados.

## 14. Atualização da metodologia acadêmica

Caracterize o UnitTest Lab como um estudo de caso didático acompanhado de pesquisa bibliográfica e experimento comparativo controlado.

Problema de pesquisa:

Como ferramentas automatizadas de teste de unidade contribuem para detectar defeitos em regras de negócio e confirmar suas correções?

Objetivo geral:

Demonstrar a utilização do Pytest na identificação de defeitos intencionais e na verificação de suas correções em dois softwares Python.

Descreva a metodologia efetivamente realizada:

1. Definição dos cenários e regras de negócio.
2. Desenvolvimento das implementações.
3. Construção da suíte de testes.
4. Execução na versão defeituosa.
5. Identificação das falhas.
6. Análise dos defeitos.
7. Execução na versão corrigida.
8. Comparação dos resultados.
9. Medição de cobertura.
10. Fundamentação bibliográfica complementar.

Não altere a ordem histórica real das atividades para dar a impressão de que as fontes foram utilizadas antes da implementação.

Não classifique a pesquisa como revisão sistemática da literatura.

## 15. Discussão dos resultados experimentais

Utilize os resultados reais já registrados pelo projeto.

Destaque:

- 43 casos de teste.
- 40 aprovados na versão defeituosa.
- Três reprovados na versão defeituosa.
- Dois defeitos intencionalmente introduzidos.
- 43 aprovados na versão corrigida.
- Cobertura de linhas e ramificações de 100% no escopo medido em ambas as versões.

Relacione os resultados à fundamentação sobre cobertura apresentada por Valente e pelo professor.

Explique que a cobertura mede a execução de partes do código, não a correção de seus resultados.

O resultado de 100% de cobertura na versão defeituosa demonstra essa limitação.

A versão corrigida passar em todos os testes indica conformidade com os casos verificados, mas não garante a inexistência de outros defeitos.

### Experimento complementar opcional

Caso seja simples, execute dois subconjuntos dos testes existentes no ShopCheck:

- Casos abaixo e acima do limite de R$ 200, sem testar exatamente a fronteira.
- Casos que incluam exatamente R$ 200.

Utilize a implementação defeituosa.

Não altere a suíte principal nem substitua os relatórios anteriores.

Registre a execução complementar separadamente.

Compare os resultados e a cobertura apenas no escopo efetivamente medido.

Não presuma valores de cobertura antes da execução.

Priorize a fundamentação bibliográfica e a apresentação caso esse experimento demande alterações complexas.

## 16. Matriz de rastreabilidade bibliográfica

Crie uma tabela relacionando:

- Conceito.
- Referência bibliográfica.
- Capítulo, seção ou página.
- Aplicação no projeto.
- Arquivo correspondente.
- Caso de teste.
- Evidência experimental.
- Slide correspondente.

Exemplos:

- Testabilidade → Valente, 2020, seção 8.5 → separação entre apps e src.
- Valores-limite → Valente, 2020, seção 8.10.2 → ShopCheck.
- Operador relacional → Misaghi, slide 39 → frete de R$ 200.
- Reprodução de defeitos → Widyasari et al., 2020, seção 2 → versões buggy e fixed.
- Localização de defeitos → Rezaalipour e Furia, 2024 → análise das falhas e trabalhos futuros.
- Depuração → Valente, 2026, seção 6.2 → investigação da causa raiz.
- Cobertura → Valente, 2020, seção 8.4 → relatórios pytest-cov.

Todas as relações precisam corresponder ao conteúdo efetivamente consultado.

## 17. Atualização da documentação

Revise os documentos existentes, especialmente:

- README.md.
- docs/ESTUDO_DE_CASO.md.
- docs/FUNDAMENTACAO_TEORICA.md.
- docs/METODOLOGIA.md.
- docs/RESULTADOS.md.
- docs/REFERENCIAS.md.
- docs/APRESENTACAO.md.
- docs/ROTEIRO_DEMO.md.
- docs/CRITERIOS_AVALIACAO.md.
- docs/USO_DE_IA.md.
- PROGRESS.md.
- ROADMAP.md.

Crie apenas quando ainda não existirem:

- docs/TRABALHOS_RELACIONADOS.md.
- docs/FICHAMENTOS_BIBLIOGRAFICOS.md.
- docs/MATRIZ_RASTREABILIDADE_BIBLIOGRAFICA.md.
- docs/REFERENCIAS.bib.
- docs/REGISTRO_PESQUISA_BIBLIOGRAFICA.md.
- docs/GUIA_DE_ESTUDO_APRESENTADORES.md.

O guia de estudo deverá explicar os conceitos, a metodologia dos artigos, sua relação com o projeto e possíveis perguntas do professor com respostas fundamentadas.

Organize as referências conforme ABNT, com identificação de autoria, título, ano, publicação, DOI, endereço eletrônico e data real de consulta, quando aplicável.

Registre quais fontes foram consultadas integralmente, parcialmente ou apenas identificadas bibliograficamente.

Não redistribua materiais protegidos sem autorização. Mantenha os documentos originais de uso restrito fora de repositórios públicos.

## 18. Atualização da apresentação existente

Atualize o arquivo:

apresentacao/UnitTest Lab.pptx

Preserve sua identidade visual e os elementos que já funcionam.

Utilize aproximadamente 12 slides principais, mais slides de apoio não incluídos no roteiro principal, se necessário.

Estrutura sugerida:

1. Capa.
2. Introdução, problema e objetivos.
3. Fundamentação teórica: pirâmide, isolamento e FIRST.
4. Comparativo das ferramentas.
5. Trabalhos relacionados: artigos de 2020 e 2024.
6. Metodologia e arquitetura.
7. EduCheck e demonstração.
8. ShopCheck, valores-limite e relação com o exercício do professor.
9. Resultados experimentais e cobertura.
10. Manutenção, limitações e trabalhos futuros.
11. Conclusão e utilização de IA.
12. Referências bibliográficas.

Inclua referências autor-data no rodapé dos slides correspondentes.

Não concentre todas as fontes apenas no último slide.

Crie diagramas, gráficos e tabelas editáveis.

Utilize gráficos baseados nos resultados reais.

Evite copiar imagens ou textos extensos das fontes.

Inclua notas para os apresentadores com explicações mais detalhadas e identificação das referências.

Mantenha a apresentação em aproximadamente 18 minutos, reservando dois minutos de margem.

A demonstração ao vivo deve estar incluída nesse tempo.

Preserve a divisão dos quatro integrantes, ajustando os tempos conforme necessário.

Inclua slides de apoio com detalhes metodológicos dos artigos, princípios FIRST, cobertura e possíveis questões do professor, caso sejam úteis.

## 19. Transparência na utilização de inteligência artificial

Atualize a documentação do uso de IA para refletir as atividades efetivamente realizadas.

### ChatGPT — OpenAI

Atividades:

- Planejamento inicial do estudo de caso.
- Análise dos requisitos do professor.
- Sugestões de arquitetura e ferramentas.
- Elaboração do primeiro prompt de desenvolvimento.
- Elaboração dos prompts complementares.
- Pesquisa inicial de referências científicas.
- Localização do PDF do BugsInPy.
- Análise do capítulo 8 de Engenharia de Software Moderna.
- Análise do material do professor.
- Análise do artigo de Rezaalipour e Furia.
- Identificação da relação entre o exercício escolar do professor e o ShopCheck.
- Planejamento da atualização acadêmica e dos slides.

### OpenAI Codex — Visual Studio Code

Registre as atividades efetivamente realizadas e verificadas:

- Implementação dos softwares.
- Configuração do ambiente.
- Desenvolvimento dos testes.
- Execução dos experimentos.
- Desenvolvimento da interface.
- Geração dos relatórios.
- Produção da documentação.
- Criação da apresentação inicial.
- Atualização das referências e dos slides nesta nova fase.

Não invente atividades ou interações.

Registre os modelos apenas quando identificáveis.

Preserve o prompt inicial e salve este novo prompt integralmente, mantendo-os em ordem cronológica.

Para cada interação relevante, registre:

- Ferramenta.
- Data.
- Objetivo.
- Prompt.
- Serviço realizado.
- Artefatos produzidos.
- Validação técnica.
- Revisão humana realizada ou pendente.

Registre os textos originais das interações do ChatGPT quando forem disponibilizados pelo usuário. Caso não estejam disponíveis, solicite sua inclusão posteriormente, sem reconstruir o histórico como se fosse uma transcrição literal.

Não atribua ao grupo revisões humanas ainda não realizadas.

Explique que as ferramentas de IA auxiliaram tanto o planejamento quanto a implementação, e que as fontes científicas devem ser verificadas independentemente.

## 20. Limitações e trabalhos futuros

Atualize a discussão considerando:

- Apenas dois softwares didáticos.
- Defeitos intencionais.
- Quantidade reduzida de regras de negócio.
- Ausência de sistemas reais de produção nos experimentos próprios.
- Limitações de cobertura.
- Possibilidade de erros em testes gerados por IA.
- Necessidade de revisão independente das expectativas dos testes.
- Ausência de testes de integração e sistema como foco experimental.
- Ausência de localização automatizada de defeitos.
- Ausência de experimentos completos de mutação.

Trabalhos futuros:

- Integração contínua.
- Ampliação das regras de negócio.
- Testes de integração.
- Testes de mutação.
- Utilização do FauxPy.
- Reprodução de um defeito real do BugsInPy.
- Avaliação de testes desenvolvidos manualmente e com apoio de IA.

## 21. Validação técnica final

Respeite as orientações existentes em AGENTS.md.

Execute os comandos de validação com o ambiente virtual existente:

`.\.venv\Scripts\python.exe -m pytest -v`

`.\.venv\Scripts\python.exe -m scripts.run_demo`

Preserve os relatórios anteriores e registre as novas execuções em diretórios próprios.

Confirme que:

- As regras de negócio não sofreram alterações indevidas.
- Os 43 casos continuam disponíveis.
- As versões defeituosas evidenciam os defeitos previstos.
- A versão corrigida mantém o comportamento registrado.
- Os relatórios correspondem às execuções.
- As referências bibliográficas existem.
- As citações correspondem às fontes.
- A apresentação permanece editável.
- Os slides estão legíveis e sem sobreposição.
- O roteiro completo cabe em 20 minutos.
- Os critérios do professor estão contemplados.
- Os prompts e contribuições da IA estão documentados.

Renderize e revise visualmente os slides, quando o ambiente permitir.

Não invente resultados caso alguma execução ou renderização seja impossível.

## 22. Entregáveis desta fase

Ao finalizar, disponibilize:

1. Documentação acadêmica atualizada.
2. Fundamentação teórica ampliada.
3. Fichamentos dos artigos científicos.
4. Seção de trabalhos relacionados.
5. Referências bibliográficas verificadas.
6. Matriz de rastreabilidade científica.
7. Guia de estudo para os integrantes.
8. Apresentação PPTX atualizada e editável.
9. Roteiro de apresentação revisado.
10. Declaração atualizada do uso de IA.
11. Registro integral deste prompt.
12. PROGRESS.md e ROADMAP.md atualizados.
13. Relatórios de validação técnica.
14. Resumo das alterações, limitações e pendências.

A prioridade é elevar a qualidade acadêmica do trabalho existente sem comprometer sua estabilidade técnica.

Não reconstrua o projeto. Não aumente desnecessariamente seu escopo.

Comece pela inspeção dos documentos locais e das fontes acadêmicas, prossiga com a revisão documental e finalize com a atualização da apresentação.