# Casos de teste

As entradas, expectativas e identificadores individuais estão nos arquivos [EduCheck](../tests/test_educheck.py) e [ShopCheck](../tests/test_shopcheck.py). Os mesmos IDs aparecem no XML e no terminal do experimento.

| Unidade | Classe, limite ou política | Casos coletados | Expectativas |
|---|---|---:|---|
| EduCheck | Situação acadêmica | 11 | Aprovação, reprovação por nota e reprovação por faltas, com prioridade se ambos falharem. Nota 5,99/6,00, frequência 74,99/75,00 e extremos 0–10 e 0–100. |
| EduCheck | Entrada inválida | 10 | Nota e frequência fora da faixa, números não finitos, texto inválido ou vazio, booleano e ausência. `ValueError` para conteúdo inválido e `TypeError` para tipos fora do contrato. |
| ShopCheck | Frete e total sem cupom | 6 | R$ 149,90, R$ 199,99, R$ 200,00, R$ 200,01, R$ 300,00 e R$ 0,00. Conferência de subtotal, frete, desconto zero e total. |
| ShopCheck | Desconto | 5 | PROMO10, código desconhecido, vazio, normalização do cupom e desconto que reduz o valor para abaixo do limite após o cálculo do frete. Inclui meio centavo. |
| ShopCheck | Arredondamento do subtotal | 1 | 99,995 vira 100,00 e preserva duas casas. |
| ShopCheck | Validação | 10 | Subtotal negativo, inclusive abaixo de um centavo, NaN, infinito, texto inválido ou vazio, float, booleano, ausência e cupom com tipo impróprio. |

A granularidade da vizinhança foi de 0,01 ponto/percentual no caso escolar e um centavo no comercial. Exemplo AAA: o parâmetro prepara o subtotal 200,00 e o frete esperado 0,00. A chamada calcula o pedido. A primeira assertion verifica `pedido.frete`, seguida por total, desconto e subtotal caso a anterior passe. O esperado vem das regras de negócio e permanece constante entre execuções.
