# Limitações e trabalhos futuros

Os cenários representam regras fictícias e dois defeitos semeados. A amostra cobre classes e fronteiras escolhidas. Os resultados se aplicam às implementações e entradas exercitadas.

## O que ficou fora do estudo experimental

- Execução prática de JUnit e Jest. A comparação é documental.
- Cobertura da interface, painel, executor e exemplos comparativos pela suíte de regras.
- Validação estatística de desempenho e avaliação com usuários em sala.
- Integração com banco de dados, autenticação e infraestrutura externa, dispensáveis no recorte.

O link de orientações complementares no Canva retornou erro de acesso. A matriz usa os critérios expressos nos documentos locais. A consulta desse material pelo grupo pode esclarecer orientações adicionais.

## O que poderia ser feito

Ampliar os casos comerciais para sequências de decisões combinadas, testar propriedades como `total == subtotal - desconto + frete` com entradas geradas e aplicar teste de mutação ao operador de limite. Esses experimentos complementariam a execução pontual de caminhos.

## Trabalhos futuros

Adicionar testes de integração automatizados do painel e uma rotina de CI que publique XML e HTML. Repetir o estudo com um domínio equivalente implementado em Java e JavaScript, com critérios comuns de comparação e execução de JUnit e Jest.

## Discussão científica

Dois softwares pequenos com defeitos intencionais limitam a generalização a produção. As expectativas, inclusive as elaboradas com IA, precisam de revisão independente. Testes de integração e sistema ficaram fora do foco experimental. O laboratório não mediu efetividade de localização automatizada nem executou uma campanha de mutação. Trabalhos futuros incluem ampliar regras, integrar CI e testes de integração, testar mutantes, aplicar FauxPy, reproduzir um defeito real do BugsInPy e comparar testes escritos manualmente com testes assistidos por IA.
