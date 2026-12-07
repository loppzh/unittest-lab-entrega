import pytest

from src.educheck.rules import Situacao


@pytest.mark.parametrize(
    ("nota", "frequencia", "esperado"),
    [
        pytest.param("8", "90", Situacao.APROVADO, id="aprovacao"),
        pytest.param("5", "90", Situacao.POR_NOTA, id="nota-insuficiente"),
        pytest.param("10", "60", Situacao.POR_FALTAS, id="regressao-nota-10-frequencia-60"),
        pytest.param("5", "60", Situacao.POR_FALTAS, id="ambos-prioridade-faltas"),
        pytest.param("6.00", "90", Situacao.APROVADO, id="nota-exatamente-6"),
        pytest.param("5.99", "90", Situacao.POR_NOTA, id="nota-5-99"),
        pytest.param("8", "75.00", Situacao.APROVADO, id="frequencia-exatamente-75"),
        pytest.param("8", "74.99", Situacao.POR_FALTAS, id="frequencia-74-99"),
        pytest.param(0, 100, Situacao.POR_NOTA, id="nota-min-frequencia-max"),
        pytest.param(10, 100, Situacao.APROVADO, id="ambos-maximos"),
        pytest.param(0.0, 0.0, Situacao.POR_FALTAS, id="ambos-minimos"),
    ],
)
def test_avalia_situacao_academica(avaliar, nota, frequencia, esperado):
    obtido = avaliar(nota, frequencia)

    assert obtido == esperado


@pytest.mark.parametrize(
    ("nota", "frequencia", "erro", "mensagem"),
    [
        pytest.param("-0.01", "75", ValueError, "Nota", id="nota-negativa"),
        pytest.param("10.01", "75", ValueError, "Nota", id="nota-acima-de-10"),
        pytest.param("10", "-0.01", ValueError, "Frequência", id="frequencia-negativa"),
        pytest.param("10", "100.01", ValueError, "Frequência", id="frequencia-acima-de-100"),
        pytest.param("texto", "75", ValueError, "Nota", id="nota-nao-numerica"),
        pytest.param("6", "", ValueError, "Frequência", id="frequencia-vazia"),
        pytest.param(float("nan"), "75", ValueError, "Nota", id="nota-nao-finita"),
        pytest.param("6", "Infinity", ValueError, "Frequência", id="frequencia-infinita"),
        pytest.param(True, "75", TypeError, "Nota", id="nota-booleana"),
        pytest.param("6", None, TypeError, "Frequência", id="frequencia-ausente"),
    ],
)
def test_rejeita_entrada_invalida(avaliar, nota, frequencia, erro, mensagem):
    with pytest.raises(erro, match=mensagem):
        avaliar(nota, frequencia)
