# Comparativo de ferramentas

Pytest e Unittest foram executados em Python. JUnit e Jest foram examinados pela documentação oficial. A comparação descreve recursos e escolhas de uso.

| Aspecto | Pytest | Unittest | JUnit Jupiter | Jest |
|---|---|---|---|---|
| Linguagem e instalação | Python, instalado via pip | Python, biblioteca padrão | Java e outras linguagens da JVM, via Maven ou Gradle | JavaScript e TypeScript com configuração de transformação quando necessária, via npm |
| Sintaxe e assertions | Funções, `assert`, `pytest.raises` e introspecção | Classes `TestCase`, `self.assertEqual`, `self.assertRaises` | Métodos anotados com `@Test`, `assertEquals`, `assertThrows` | `test`, `describe` e matchers como `expect(valor).toBe(...)` |
| Organização | Descoberta de arquivos, funções/classes, fixtures e marcas | Descoberta de módulos/classes e `TestSuite` | Jupiter na JUnit Platform, classes e anotações | Descoberta de arquivos, blocos `describe` |
| Preparação e limpeza | Fixtures injetadas por argumentos, com escopos e `yield` | `setUp`, `tearDown`, `setUpClass` e limpeza | `@BeforeEach`, `@AfterEach` e extensões | `beforeEach`, `afterEach` e equivalentes por suíte |
| Parametrização | `@pytest.mark.parametrize` gera casos selecionáveis com IDs | `subTest` indica combinações dentro do mesmo método | `@ParameterizedTest` com fontes como `@ValueSource` ou `@CsvSource` | `test.each` gera um teste por linha |
| Relatório e CI/CD | Terminal e JUnit XML nativo, fácil de arquivar na CI | Terminal e código de saída, XML exige runner complementar | Plataforma, ConsoleLauncher e integração com IDE e ferramentas de build, incluindo relatórios XML em fluxos suportados | Terminal, JSON e reporters configuráveis, XML requer reporter complementar. Modo `--ci` disponível |
| Cobertura | Plugin pytest-cov usa Coverage.py e produz terminal, HTML e JSON | Coverage.py pode instrumentar a execução | JaCoCo pode instrumentar código JVM pelo agente ou plugin de build | Geração integrada via `--coverage`, com provedores Babel/Istanbul ou V8 |
| Facilidade de adoção | Pouca cerimônia para este projeto, fixtures podem exigir familiaridade | Disponível de imediato, estrutura repetida em casos pequenos | Natural em projetos JVM já configurados, exige configurar dependências e runner | Matchers e configuração integrada, projetos TS ou ESM podem exigir ajustes |
| Cenário de uso | Regras isoladas, suites Python parametrizadas | Ambiente Python sem dependências extras, ou suíte existente baseada em classes | Aplicações Java/Kotlin com builds padronizados | Aplicações Node.js e módulos web em JavaScript/TypeScript |

Fontes oficiais: [Pytest](https://docs.pytest.org/en/stable/), [pytest-cov](https://pytest-cov.readthedocs.io/en/latest/), [Unittest](https://docs.python.org/3.12/library/unittest.html), [JUnit](https://docs.junit.org/current/user-guide/), [JaCoCo](https://www.jacoco.org/jacoco/trunk/doc/), [Jest API](https://jestjs.io/docs/api) e [configuração do Jest](https://jestjs.io/docs/configuration).

O Pytest foi escolhido pela leitura direta das assertions, pela identificação individual dos valores-limite e pela integração com XML e pytest-cov. O painel reforça a visualização das falhas em aula. A camada adicional de subprocesso, parsing e armazenamento aumenta o custo de manutenção em relação ao uso direto do terminal.

## Comparação prática

O caso escolar executa a versão corrigida com nota 10 e frequência de 60%. No [Pytest](../tests/test_educheck.py), `assert obtido == esperado` usa a fixture que seleciona a implementação. No [Unittest](../comparisons/test_unittest_example.py), `self.assertEqual(obtido, esperado)` está dentro de uma classe e importa a versão corrigida diretamente. Ambos passaram, um caso por execução. [Terminal Pytest](../reports/comparisons/pytest.txt) e [terminal Unittest](../reports/comparisons/unittest.txt).
