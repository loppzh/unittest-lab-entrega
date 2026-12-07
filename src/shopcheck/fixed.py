from .rules import (
    FRETE_FIXO,
    LIMITE_FRETE_GRATIS,
    SEM_FRETE,
    Pedido,
    ValorMonetario,
    compor_pedido,
    validar_subtotal,
)


def calcular_pedido(subtotal: ValorMonetario, cupom: str | None = None) -> Pedido:
    valor = validar_subtotal(subtotal)
    frete = SEM_FRETE if valor >= LIMITE_FRETE_GRATIS else FRETE_FIXO
    return compor_pedido(valor, cupom, frete)
