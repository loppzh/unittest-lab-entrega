# Fichamentos bibliográficos

## Widyasari et al. (2020)

**Fonte.** ESEC/FSE, p. 1556–1560. Texto consultado nas seções 1–3 e tabela 1 do PDF de cinco páginas. A cópia arXiv foi depositada em janeiro de 2024. [Publicação](https://doi.org/10.1145/3368089.3417943) · [Texto aberto](https://arxiv.org/pdf/2401.15481).

**Problema e objetivo.** A pesquisa em testes e depuração para Python precisava de um corpus compartilhado de defeitos reais, com versões reproduzíveis e evidência de teste.

**Método.** Os autores partiram de projetos populares em vários domínios, examinaram correções do histórico e validaram manualmente o isolamento da mudança. Selecionaram casos para os quais era possível obter as revisões e reproduzir a falha com teste que passa na versão corrigida. O catálogo inclui metadados, referências Git, testes e comandos de configuração e execução. As ferramentas acessam as revisões e apoiam coleta de cobertura e análise de mutação.

**Resultado.** 493 defeitos em 17 projetos, incluindo Pandas, Keras, FastAPI, Matplotlib e Ansible, com estimativa de 831 horas de construção e validação. O catálogo abrange projetos com Pytest e Unittest.

**Limitações e relação.** A seleção privilegia projetos populares com versões reconstruíveis e correções isoláveis. Dependências podem impedir reproduções posteriores. No laboratório, a fixture e os módulos pareados oferecem uma comparação didática semelhante, com defeitos semeados e relatórios próprios.

## Rezaalipour e Furia (2024)

**Fonte.** *Empirical Software Engineering*, v. 29, art. 92, publicado em 13 jun. 2024. Consulta ao PDF local, resumo, §§ 1–2.3, 4.1, 4.7, 5, 5.7 e 6. [Publicação](https://doi.org/10.1007/s10664-024-10475-3) · [Pacote experimental](https://doi.org/10.6084/m9.figshare.23254688).

**Objetivo.** Comparar efetividade e custo de técnicas de localização em Python. FauxPy integra execução com Pytest e Unittest. As famílias usam espectro de execução, mutação, inversão de predicados e rastros de pilha.

**Método.** Os pesquisadores partiram dos 501 registros da revisão b4bfe91, verificaram a reprodução nas duas versões, filtraram casos com dependências ausentes, sem localização de referência ou com custo excessivo e sortearam uma amostra estratificada de 135 defeitos de 13 projetos. Compararam sete técnicas individuais, totalizando 945 execuções experimentais individuais, com referência derivada das alterações corretivas. Mediram posição do ponto defeituoso e custo da análise.

**Resultados e limites.** Técnicas baseadas em espectro foram relativamente mais efetivas no contexto estudado, seguidas por mutação. Seleção de casos reproduzíveis, aproximação da localização real via correções, disponibilidade de ferramentas e aplicação restrita ao corpus limitam a generalização. O trabalho sugere um caminho futuro com FauxPy. O operador de frete e a precedência da frequência servem como analogias de investigação.
