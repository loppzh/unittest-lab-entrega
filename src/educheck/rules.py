from decimal import Decimal, InvalidOperation
from enum import StrEnum

Numero = Decimal | int | float | str
NOTA_MINIMA = Decimal("6.0")
FREQUENCIA_MINIMA = Decimal("75")


class Situacao(StrEnum):
    APROVADO = "Aprovado"
    POR_NOTA = "Reprovado por nota"
    POR_FALTAS = "Reprovado por faltas"


def validar(valor: Numero, maximo: int, campo: str) -> Decimal:
    if isinstance(valor, bool) or not isinstance(valor, (Decimal, int, float, str)):
        raise TypeError(f"{campo} deve ser numérica")
    try:
        numero = Decimal(str(valor))
    except InvalidOperation as erro:
        raise ValueError(f"{campo} inválida") from erro
    if not numero.is_finite() or not 0 <= numero <= maximo:
        raise ValueError(f"{campo} deve estar entre 0 e {maximo}")
    return numero
