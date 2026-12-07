# Rastreabilidade bibliográfica

| Conceito | Referência e localização | Aplicação e arquivo | Caso | Evidência | Slide |
|---|---|---|---|---|---:|
| Pirâmide, AAA e FIRST | Valente (2020), §§ 8.2–8.3.1. Misaghi, p. 11, 22, 29 | Funções e fixtures em [tests](../tests/) | Nota 10, frequência 60% | [XML](../reports/after/junit.xml) | 2–4 |
| Testabilidade | Valente (2020), § 8.5. Misaghi, p. 42–45 | [Arquitetura](../ARCHITECTURE.md), extração das regras | Recortes EduCheck e ShopCheck | [Terminal](../reports/after/terminal.txt) | 5 |
| Fronteira e operador | Valente (2020), § 8.10.2 e exercício 7. Misaghi, p. 39, 80–81 | [ShopCheck buggy](../src/shopcheck/buggy.py) | 199,99 / 200,00 / 200,01 | [Falha](../reports/before/terminal.txt) | 9 |
| Cobertura | Valente (2020), § 8.4. Misaghi, p. 31, 34–36 | Executor com pytest-cov | Suíte completa | [HTML](../reports/before/coverage/index.html) | 10–11 |
| Reprodução e isolamento | Widyasari et al. (2020), § 2 | [Fixture](../tests/conftest.py), pares buggy/fixed | Mesmos 43 IDs | [Resultados](RESULTADOS.md) | 7 |
| Localização e mutação | Rezaalipour e Furia (2024), §§ 2.2–2.3, 4–5 | [Trabalhos relacionados](TRABALHOS_RELACIONADOS.md) | R$ 200 e nota 10/60% como analogias | [Falhas](../reports/before/terminal.txt), localização manual | 7, 12 |
| Depuração e regressão | Valente (2026), §§ 6.2, 8.2.3 | Pares em [src](../src/) | Casos regressivos dos dois domínios | [Antes/depois](RESULTADOS.md) | 12 |
