# Uso de inteligência artificial

| Ferramenta | Aplicação | Evidência |
|---|---|---|
| ChatGPT, OpenAI | Apoio ao planejamento do seminário, à seleção do tema e à escolha das duas dinâmicas | [Registro de decisões](../Registro%20de%20Decisões%20do%20Seminário.md) e identificação solicitada no enunciado |
| OpenAI Codex | Leitura das origens, planejamento técnico, configuração, implementação, execução da suíte, preparação de documentação e slides | [Prompt inicial com abertura revisada](PROMPT_CODEX.md), [progresso](../PROGRESS.md) e [relatórios](RESULTADOS.md) |

O ambiente identificou o Codex como agente baseado em GPT-6. A variante específica do modelo e o modelo da sessão de planejamento do ChatGPT não foram confirmados. Na versão pública, as aberturas do prompt inicial e do prompt da Fase 13 foram revisadas para explicar que o responsável pelo projeto forneceu as orientações e que o Codex executou a parte prática. O conteúdo a partir de Informações acadêmicas foi preservado. O prompt da revisão visual foi mantido integralmente. Os textos exatos de eventuais prompts anteriores do planejamento não constam nas fontes fornecidas.

O Codex propôs compartilhar validações dentro de cada domínio, selecionar a implementação por fixture, registrar resultados em JUnit XML e medir só os módulos pertinentes. Para o ShopCheck, adotou arredondamento HALF_UP em centavos, frete fixo em pedidos de subtotal zero e normalização de cupons. Essas escolhas técnicas estão registradas no [estudo de caso](ESTUDO_DE_CASO.md).

## Verificação e revisão

As execuções de Pytest, Unittest, cobertura e verificação no Edge foram automatizadas. O roteiro de ensaio, a revisão bibliográfica e a aprovação para envio são etapas do grupo. Conferir atribuições, relógio de apresentação, dados acadêmicos e legibilidade no projetor antes de enviar o material. O estudo não atribui essas atividades como realizadas pelos integrantes.

A comparação de JUnit e Jest é documental. O link complementar de orientação do professor esteve inacessível durante a análise. Consulte [limitações](LIMITACOES.md).

## Registro cronológico

| Ferramenta e data | Objetivo e trabalho registrado | Prompt e artefato | Verificação |
|---|---|---|---|
| ChatGPT, data não comprovada | Planejamento inicial informado pelo usuário, incluindo requisitos, arquitetura, ferramentas e preparação de prompts. O usuário relata também busca de fontes, localização do PDF do BugsInPy, leitura de Valente, Misaghi e Rezaalipour/Furia e identificação do paralelo escolar | Transcrições originais a incorporar quando disponibilizadas | Relato do usuário. Revisão humana independente pendente |
| OpenAI Codex, 03/12/2026, implementação inicial | Código, testes, ensaios, relatórios, documentação e PPTX inicial | [Prompt inicial](PROMPT_CODEX.md) | Logs e relatórios da primeira fase |
| OpenAI Codex, 03/12/2026, Fase 13 | Pesquisa e conferência de fontes, revisão acadêmica, atualização da apresentação e reexecução | [Prompt da Fase 13](PROMPT_CODEX_FASE13.md) e [registro bibliográfico](REGISTRO_PESQUISA_BIBLIOGRAFICA.md) | Fontes consultadas independentemente dos resumos de IA. Validação técnica registrada em PROGRESS.md. Revisão final do grupo pendente |

O modelo das sessões de ChatGPT não foi identificado. Para completar o registro histórico, o grupo pode acrescentar as transcrições originais das sessões anteriores.

## Revisão visual e roteiro · 03/12/2026

O OpenAI Codex recebeu o [prompt integral da revisão visual](PROMPT_CODEX_REVISAO_VISUAL.md). Conferiu o deck anterior, capturou o software em execução, atualizou PPTX e PDF, registrou as atribuições e elaborou as notas, a demonstração e os quatro guias individuais. A validação combinou conferência dos relatórios e renderização dos slides. A revisão humana final e o ensaio permanecem pendentes.
