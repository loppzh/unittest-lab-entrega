# Registro de Decisões: Seminário sobre Testes de Unidade

Este documento consolida as escolhas e direcionamentos definidos para a montagem do seminário acadêmico.

## 1\. O Ponto de Partida

Inicialmente, o objetivo era escolher um tema acessível, de baixo risco e fácil de apresentar ("prova de balas" para iniciantes) a partir de uma lista de seis opções:

* Kanban e Scrumban  
* Desenvolvimento Dirigido a Testes (TDD)  
* Arquitetura Microsserviços  
* Arquitetura Orientada a Mensagens  
* Ferramentas de Teste de Unidade  
* Ferramentas de Refactoring

Embora a recomendação inicial de menor esforço tenha sido *Kanban e Scrumban*, a decisão final foi seguir por uma rota mais técnica, porém controlada: **Ferramentas de Teste de Unidade, com foco em uma demonstração prática.**

## 2\. Abordagem Escolhida

Para não ficar apenas na teoria chata, foi solicitado o planejamento de um **estudo de caso prático** para ser executado ao vivo (ou mostrado em slides) durante a aula. A estratégia é mostrar lógicas simples, sem banco de dados ou dependências complexas.

## 3\. Estudos de Caso Selecionados

Dentre as opções de dinâmicas apresentadas, foram escolhidos dois cenários complementares para compor a apresentação:

### Cenário A: Sistema de Aprovação Escolar

* **Objetivo didático:** Demonstrar um bug de **ordem lógica**.  
* **O que será mostrado:** Um código onde o aluno tira nota 10, mas reprova por faltas. O código foi escrito de forma que a nota é validada antes da presença, causando uma falsa aprovação. O teste de unidade apontará a falha de imediato.

### Cenário B: Calculadora de Frete e Desconto E-commerce

* **Objetivo didático:** Demonstrar um bug de **valor limite (boundary value)**.  
* **O que será mostrado:** A regra de negócio diz que compras de R$200oumaistêmfretegrátis.Ocódigopossuiumerrodeoperador(`>`emvezde`>=`).OtesteemqueacompraédeexatamenteR$ 200 vai falhar, ilustrando como testes salvam a empresa de erros sutis.

## 4\. Ferramentas Definidas para a Prática

* **Linguagem:** Python  
* **Framework de Testes:** `pytest`  
* **Justificativa:** O código em Python com pytest assemelha-se muito à leitura em inglês estruturado, permitindo que a plateia e o professor compreendam a dinâmica mesmo que não tenham familiaridade profunda com a linguagem.