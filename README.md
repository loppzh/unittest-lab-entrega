# UnitTest Lab

Estudo de caso sobre **Ferramentas de Teste de Unidade** para Engenharia de Software II, Bacharelado em Sistemas de Informação do Instituto Federal Catarinense, Campus Araquari. Integrantes **Hugo, Thiago, Vitor e Kelvin**.

O laboratório usa Pytest para verificar regras de dois sistemas fictícios. No EduCheck, a versão defeituosa aprova um aluno com nota 10 e frequência de 60%. No ShopCheck, ela cobra frete no limite de R$ 200,00. As mesmas expectativas valem para as duas versões.

## Instalação no Windows

Abra a raiz do projeto no VS Code e execute no PowerShell. Use Python 3.12. A instalação requer internet. Depois disso, os testes, o painel e os relatórios funcionam localmente.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run apps/home.py
```

Abra **http://127.0.0.1:8501**. Se a porta estiver ocupada, acrescente `--server.port 8502` ao último comando. A configuração local está em `.streamlit/config.toml`, com acesso restrito ao próprio computador e telemetria desativada. No VS Code, selecione `.venv\Scripts\python.exe` como interpretador.

## Testes no terminal

No PowerShell, execute `. .\.venv\Scripts\Activate.ps1` se a política local permitir. Também é possível substituir `python` pelo caminho completo do ambiente virtual, como acima.

```powershell
python -m pytest -v
python -m pytest -v --implementacao=buggy
python -m pytest -v --implementacao=fixed
python -m pytest -v tests/test_educheck.py
python -m pytest -v tests/test_shopcheck.py
python -m unittest -v comparisons.test_unittest_example
```

O Pytest usa a versão corrigida por padrão. A versão defeituosa termina com código 1 por causa das três falhas didáticas observadas. O painel apresenta separadamente erros de configuração, execução ou coleta.

## Reprodução do experimento

```powershell
python -m scripts.run_demo
```

O comando executa antes e depois, mede linhas e ramificações, compara Pytest e Unittest e cria uma pasta datada em `reports/reproducoes/`. Para escolher outra pasta, passe `--saida CAMINHO` e use um caminho novo. Consulte [resultados e evidências](docs/RESULTADOS.md) para ler a coleta registrada. No painel, a seção **Experimento registrado** exibe esses dados e dá acesso aos relatórios. Extraia o ZIP de cobertura e abra `index.html` no navegador.

## Estrutura

| Caminho | Conteúdo |
|---|---|
| `src/educheck/`, `src/shopcheck/` | Regras compartilhadas e implementações `buggy` e `fixed` |
| `apps/` | Página inicial, simuladores e painel Streamlit |
| `tests/` e `conftest.py` | Mesma suíte com fixtures e seleção de versão |
| `comparisons/` | Caso equivalente com Unittest |
| `scripts/` | Executor local e reprodução do experimento |
| `reports/` | Evidências, cobertura HTML, resultados XML e JSON |
| `docs/` | Estudo de caso, preparação, referências e roteiros |
| `apresentacao/` | Material editável para projeção |

Consulte a [arquitetura](ARCHITECTURE.md), o [estudo de caso](docs/ESTUDO_DE_CASO.md) e a [matriz de avaliação](docs/CRITERIOS_AVALIACAO.md).

## Guia de leitura e avaliação

Professor Mehran Misaghi, para ler e avaliar o trabalho, comece pela [documentação em `docs/`](docs/). A pasta reúne a documentação do seminário e das atividades práticas. Consulte também `ARCHITECTURE.md`, na raiz do projeto, para entender como as regras de negócio, os testes e as interfaces estão organizados.

- **Pesquisa e fundamentação.** Leia `FUNDAMENTACAO_TEORICA.md`, `REFERENCIAS.md`, `REGISTRO_PESQUISA_BIBLIOGRAFICA.md`, `FICHAMENTOS_BIBLIOGRAFICOS.md`, `TRABALHOS_RELACIONADOS.md` e `MATRIZ_RASTREABILIDADE_BIBLIOGRAFICA.md` para conferir as fontes e como elas embasam o trabalho.
- **Atividades práticas e evidências.** Consulte `ESTUDO_DE_CASO.md`, `METODOLOGIA.md` e `CASOS_DE_TESTE.md` para entender o experimento. Em `RESULTADOS.md`, a seção **Verificação da Fase 13** indica os relatórios que permitem comparar as duas versões e conferir o teste no limite do frete. Use `CRITERIOS_AVALIACAO.md` para localizar as evidências associadas aos critérios do seminário.
- **Prompts e uso de IA.** Leia `PROMPT_CODEX.md`, `PROMPT_CODEX_FASE13.md`, `PROMPT_CODEX_REVISAO_VISUAL.md` e `USO_DE_IA.md` para acompanhar as instruções usadas no desenvolvimento, na complementação científica e na revisão visual.

## Apresentação revisada

[PPTX editável](apresentacao/UnitTest%20Lab.pptx) · [PDF](apresentacao/UnitTest%20Lab.pdf).
