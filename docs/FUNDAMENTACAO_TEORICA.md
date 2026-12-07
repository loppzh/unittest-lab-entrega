# Fundamentação teórica

Um teste de unidade verifica o comportamento de uma unidade específica, como uma função, usando entradas controladas. As funções verificadas aqui recebem valores e retornam a situação ou o pedido. A ausência de rede e persistência reduz dependências do ambiente e facilita a reprodução.

Um teste automatizado constrói uma expectativa verificável. O padrão **Arrange, Act, Assert (AAA)** organiza o teste em preparar as entradas e a expectativa, chamar a função e comparar a saída ou a exceção. Nos testes parametrizados, os parâmetros fazem parte do Arrange. A expressão `assert obtido == esperado` mostra a comparação. A reescrita de assertions do Pytest ajuda a exibir os operandos e a diferença. [Documentação do Pytest](https://docs.pytest.org/en/stable/).

**Particionamento de equivalência** agrupa entradas das quais se espera comportamento semelhante. No ShopCheck, há valores abaixo do limite e valores que atendem à condição de frete grátis. **Análise de valores-limite** exercita pontos junto à transição, como R$ 199,99, R$ 200,00 e R$ 200,01. Cada combinação torna-se um teste identificável com `pytest.mark.parametrize`. [Guia de parametrização](https://docs.pytest.org/en/stable/how-to/parametrize.html).

**Regressão** é a reintrodução de um defeito ou a quebra de um comportamento já definido. A expectativa do caso que revelou o defeito permanece na suíte para detectar recorrência em mudanças futuras. As entradas inválidas também fazem parte do contrato. Os testes verificam tipos, faixas e valores como NaN e infinito.

**Cobertura de linhas** divide as linhas executáveis exercitadas pelo total de linhas executáveis no escopo. **Cobertura de ramificações** mede destinos de fluxo exercitados, como os dois resultados de um `if`. A cobertura do experimento foi alta inclusive na versão defeituosa. A execução de um caminho e a correção de sua saída são verificações distintas. [Coverage.py](https://coverage.readthedocs.io/en/latest/branch.html).

## Fundamentos aplicados e fontes

Misaghi (s.d., p. 5–8, 11, 16 e 22–29) e Valente (2020, §§ 8.1–8.3) situam testes unitários na base da pirâmide: executar funções isoladas exige menos infraestrutura e permite muitos retornos rápidos. Testes de integração e sistema verificam interações e jornadas. A verificação compara a saída com um contrato conhecido. A validação investiga se o contrato atende à necessidade. Um conjunto finito de execuções pode revelar falhas sem provar ausência de defeitos.

| FIRST | Evidência no laboratório | Alcance |
|---|---|---|
| Fast | Funções pequenas e tempos do Pytest nos logs | Observação local, sem promessa de desempenho |
| Independent | Cada parâmetro fornece a entrada completa, sem depender de outro caso | A fixture de sessão entrega uma função, sem estado de pedidos ou alunos |
| Repeatable | A mesma entrada determina a saída, sem rede, relógio ou banco | Repetido na validação da Fase 13 |
| Self-validating | Assertions e exceções esperadas determinam o resultado | Pytest sinaliza divergências sem inspeção manual |
| Timely | Casos de regressão acompanham o experimento | A cronologia não comprova testes escritos antes da implementação |

Os testes usam as assinaturas públicas e partições do contrato (caixa-preta). A leitura das condições e a medição estrutural complementam a análise (caixa-branca). Separar as regras de Streamlit permite testá-las diretamente, como sugere o exemplo de extração de lógica em Misaghi (p. 42–45). Os módulos não precisam de mocks para rede ou armazenamento porque essas dependências não participam do cálculo. A presença de falhas e correções em sequência não caracteriza por si só TDD. [Valente, §§ 8.5–8.7 e 8.10](https://engsoftmoderna.info/cap8.html).

## A igualdade na fronteira

| Caso | Regra | Comparação defeituosa | Entrada crítica | Efeito |
|---|---|---|---|---|
| Exercício escolar | Conceito A para nota ≥ 90 | `nota > 90` | 90 | O aluno perde o conceito A |
| ShopCheck | Frete grátis a partir de R$ 200 | `valor > 200` | 200,00 | Cobra R$ 25,00 de frete |

```mermaid
flowchart LR
 A["R$ 199,99 · frete pago"] --- B["R$ 200,00 · divergência"] --- C["R$ 200,01 · frete grátis"]
```

As notas 85 e 95 exercitam as duas saídas da condição sem expor a falha em 90. De modo análogo, R$ 199,99 e R$ 200,01 exercitam ambos os resultados da condição de frete sem testar a igualdade. A ligação foi identificada durante a complementação bibliográfica, após o desenvolvimento do ShopCheck. [Valente, 2020, exercício 7](https://engsoftmoderna.info/cap8.html) e Misaghi (p. 39).

## Manutenção corretiva e depuração

Defeito é a condição incorreta no código. Falha é o comportamento observável quando uma entrada a evidencia. A manutenção corretiva trata o defeito e os testes automatizados ajudam a proteger o comportamento durante a evolução. O UnitTest Lab é um laboratório didático. [Valente, 2026, caps. 1](https://manutencaosoftware.org/cap1), [5](https://manutencaosoftware.org/cap5) e [8, § 8.2.3](https://manutencaosoftware.org/cap8).

| Passo (Valente, 2026, § 6.2) | EduCheck | ShopCheck |
|---|---|---|
| Reproduzir | Nota 10 e 60% retorna Aprovado | R$ 200 retorna frete R$ 25 |
| Localizar | Inspecionar a sequência de guardas | Inspecionar a condição de frete |
| Identificar a causa raiz | A nota causa retorno antes da guarda de frequência | A comparação estrita exclui a igualdade |
| Corrigir | Avaliar a frequência primeiro | Incluir igualdade com `>=` |

A reexecução da mesma suíte é a verificação experimental complementar. Manter os casos na suíte protege contra regressão. [Valente, 2026, cap. 6](https://manutencaosoftware.org/cap6).
