from .rules import FREQUENCIA_MINIMA, NOTA_MINIMA, Numero, Situacao, validar


def avaliar(nota: Numero, frequencia: Numero) -> Situacao:
    nota_valida = validar(nota, 10, "Nota")
    frequencia_valida = validar(frequencia, 100, "Frequência")

    if frequencia_valida < FREQUENCIA_MINIMA:
        return Situacao.POR_FALTAS
    if nota_valida >= NOTA_MINIMA:
        return Situacao.APROVADO
    return Situacao.POR_NOTA
