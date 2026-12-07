# Arquitetura

```mermaid
flowchart LR
    W["Streamlit: início e simuladores"] --> E["EduCheck"]
    W --> S["ShopCheck"]
    P["Painel Streamlit / CLI"] --> R["Executor local"]
    R --> Y["Pytest"]
    Y --> F["Fixtures: versão selecionada"]
    F --> E
    F --> S
    Y --> A["JUnit XML, terminal e cobertura"]
    A --> P
```

EduCheck e ShopCheck têm contratos independentes. Cada pacote contém `rules.py` para tipos, constantes e validação e dois módulos com a lógica que muda. Os módulos de negócio operam sobre argumentos e devolvem resultados determinísticos. O EduCheck retorna um `Situacao`. O ShopCheck retorna um `Pedido` imutável com quatro valores `Decimal`.

A interface chama os módulos, formata entradas decimais com vírgula e mostra expectativas fixas dos exemplos como dados didáticos. O painel usa argumentos permitidos, `sys.executable`, `shell=False` e limite de 60 segundos. Cada execução cria uma pasta independente. Os contadores de resultado vêm do JUnit XML, a coleta vem da linha do Pytest e a cobertura vem do JSON do pytest-cov. Os relatórios incluem a saída do subprocesso. Cada sessão mantém as oito últimas execuções para consulta.

A opção CLI é registrada no `conftest.py` da raiz. As fixtures de `tests/conftest.py` importam apenas a versão selecionada de cada domínio. A medição inclui o módulo selecionado e `rules.py` de cada domínio executado. Relatórios HTML ficam com as respectivas execuções, o que permite arquivar ou mover cada conjunto de evidências.
