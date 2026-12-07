# Trabalhos relacionados

```mermaid
flowchart LR
 A["2020 · BugsInPy: catálogo de defeitos reais"] --> B["2024 · FauxPy: avaliação com amostra do BugsInPy"]
 A --> C["2026 · UnitTest Lab: contextualização bibliográfica posterior"]
 B --> C
```

Widyasari et al. (2020, seções 1–3 e tabela 1) disponibilizaram pares de revisões e testes reprodutores em projetos Python. Rezaalipour e Furia (2024, seção 4.1) usaram uma revisão posterior da mesma base, com 501 registros, para selecionar 135 defeitos. Os 493 registros são da publicação original da base. O laboratório adotou cenários próprios e identificou retrospectivamente a semelhança entre o desenho antes/depois e o benchmark. O grupo não reproduziu os experimentos dos artigos.

A assertion do Pytest **detecta** divergência e informa o teste e os valores envolvidos. A localização automatizada **classifica pontos suspeitos** do programa, por exemplo a partir de cobertura comparada de testes que passam e falham. No laboratório, a localização foi feita por inspeção das condições. A mutação relacional descrita em Rezaalipour e Furia (2024, seção 2.2) oferece uma analogia ao ShopCheck. A avaliação da precedência das condições no EduCheck também motiva investigar *predicate switching*, que força resultados de predicados para medir seus efeitos (seção 2.3). O laboratório não executou FauxPy nem avaliação sistemática por mutação. [Fichamentos](FICHAMENTOS_BIBLIOGRAFICOS.md).

## Caso real documentado · FastAPI, BugsInPy 1

O catálogo identifica como revisão defeituosa `766157bfb4e7dfccba09ab398e8ec444d14e947c` e como revisão corrigida `3397d4d69a9c2d64c1219fcbf291ea5697a4abb8`. O teste catalogado é `tests/test_jsonable_encoder.py::test_encode_model_with_default`. Com `exclude_defaults=True`, o serializador deve excluir campos cujo valor é igual ao padrão, inclusive um campo definido explicitamente com esse mesmo valor. A versão anterior carecia dessa opção. O patch introduz `exclude_defaults`, propaga a opção e mantém distinto o critério `exclude_unset`, que depende de o campo ter sido informado. O teste confirma que `bar` permanece com `exclude_unset`, mas sai com `exclude_defaults`. A relação com ShopCheck é a necessidade de especificar o comportamento exato na igualdade. Foi feita análise documental, sem execução do FastAPI. [Metadados](https://raw.githubusercontent.com/soarsmu/BugsInPy/master/projects/fastapi/bugs/1/bug.info) · [Patch](https://raw.githubusercontent.com/soarsmu/BugsInPy/master/projects/fastapi/bugs/1/bug_patch.txt) · [Comando](https://raw.githubusercontent.com/soarsmu/BugsInPy/master/projects/fastapi/bugs/1/run_test.sh) · [Teste na revisão corrigida](https://raw.githubusercontent.com/fastapi/fastapi/3397d4d69a9c2d64c1219fcbf291ea5697a4abb8/tests/test_jsonable_encoder.py).
