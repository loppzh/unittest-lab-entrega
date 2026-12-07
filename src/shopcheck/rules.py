from dataclasses import dataclass
from decimal import Context, Decimal, InvalidOperation, ROUND_HALF_UP, localcontext

ValorMonetario = Decimal | int | str
CENTAVO = Decimal("0.01")
TAXA_DESCONTO = Decimal("0.10")
SEM_FRETE = Decimal("0.00")
FRETE_FIXO = Decimal("25.00")
LIMITE_FRETE_GRATIS = Decimal("200.00")


@dataclass(frozen=True)
class Pedido:
    subtotal: Decimal
    desconto: Decimal
    frete: Decimal
    total: Decimal


def validar_subtotal(valor: ValorMonetario) -> Decimal:
    if isinstance(valor, bool) or not isinstance(valor, (Decimal, int, str)):
        raise TypeError("Subtotal deve ser Decimal, inteiro ou texto decimal")
    try:
        numero = Decimal(valor)
    except InvalidOperation as erro:
        raise ValueError("Subtotal inválido") from erro
    if not numero.is_finite() or numero < 0:
        raise ValueError("Subtotal deve ser finito e não negativo")
    with localcontext(Context(prec=max(28, numero.adjusted() + 5), rounding=ROUND_HALF_UP)):
        normalizado = numero.quantize(CENTAVO)
    return normalizado.copy_abs()


def compor_pedido(subtotal: Decimal, cupom: str | None, frete: Decimal) -> Pedido:
    if cupom is not None and not isinstance(cupom, str):
        raise TypeError("Cupom deve ser texto ou None")
    codigo = (cupom or "").strip().upper()
    with localcontext(Context(prec=max(28, subtotal.adjusted() + 7), rounding=ROUND_HALF_UP)):
        desconto = (subtotal * TAXA_DESCONTO).quantize(CENTAVO) if codigo == "PROMO10" else SEM_FRETE
        total = subtotal - desconto + frete
    return Pedido(subtotal, desconto, frete, total)
