from decimal import Decimal

import pytest


@pytest.mark.parametrize(
    ("subtotal", "frete_esperado", "total_esperado"),
    [
        pytest.param("149.90", "25.00", "174.90", id="abaixo-de-200"),
        pytest.param("199.99", "25.00", "224.99", id="199-99"),
        pytest.param("200.00", "0.00", "200.00", id="regressao-200-00"),
        pytest.param("200.01", "0.00", "200.01", id="200-01"),
        pytest.param("300.00", "0.00", "300.00", id="acima-de-200"),
        pytest.param("0.00", "25.00", "25.00", id="pedido-zero"),
    ],
)
def test_calcula_frete_e_total_sem_cupom(calcular_pedido, subtotal, frete_esperado, total_esperado):
    pedido = calcular_pedido(Decimal(subtotal))

    assert pedido.frete == Decimal(frete_esperado)
    assert pedido.total == Decimal(total_esperado)
    assert pedido.desconto == Decimal("0.00")
    assert pedido.subtotal == Decimal(subtotal)


@pytest.mark.parametrize(
    ("subtotal", "cupom", "desconto", "frete", "total"),
    [
        pytest.param("100.00", "PROMO10", "10.00", "25.00", "115.00", id="cupom-valido"),
        pytest.param("100.00", "NATAL", "0.00", "25.00", "125.00", id="cupom-desconhecido"),
        pytest.param("100.00", " ", "0.00", "25.00", "125.00", id="cupom-vazio"),
        pytest.param("210.00", " promo10 ", "21.00", "0.00", "189.00", id="frete-antes-do-desconto"),
        pytest.param("0.05", "PROMO10", "0.01", "25.00", "25.04", id="meio-centavo"),
    ],
)
def test_aplica_politica_de_desconto(calcular_pedido, subtotal, cupom, desconto, frete, total):
    pedido = calcular_pedido(subtotal, cupom)

    assert pedido.desconto == Decimal(desconto)
    assert pedido.frete == Decimal(frete)
    assert pedido.total == Decimal(total)


def test_normaliza_subtotal_com_arredondamento_half_up(calcular_pedido):
    subtotal = "99.995"

    pedido = calcular_pedido(subtotal)

    assert pedido.subtotal == Decimal("100.00")
    assert pedido.subtotal.as_tuple().exponent == -2


@pytest.mark.parametrize(
    ("subtotal", "erro"),
    [
        pytest.param("-0.01", ValueError, id="negativo"),
        pytest.param("-0.001", ValueError, id="negativo-antes-do-arredondamento"),
        pytest.param("nove", ValueError, id="texto-invalido"),
        pytest.param("", ValueError, id="texto-vazio"),
        pytest.param("NaN", ValueError, id="nan"),
        pytest.param("Infinity", ValueError, id="infinito"),
        pytest.param(200.0, TypeError, id="float"),
        pytest.param(True, TypeError, id="booleano"),
        pytest.param(None, TypeError, id="ausente"),
    ],
)
def test_rejeita_subtotal_invalido(calcular_pedido, subtotal, erro):
    with pytest.raises(erro, match="Subtotal"):
        calcular_pedido(subtotal)


def test_rejeita_tipo_invalido_de_cupom(calcular_pedido):
    with pytest.raises(TypeError, match="Cupom"):
        calcular_pedido(300, 10)
