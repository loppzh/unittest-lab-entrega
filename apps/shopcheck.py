from decimal import Decimal

import streamlit as st

from apps.common import codigo, hero, ver_testes, versao
from src.shopcheck import buggy, fixed, rules

EXEMPLOS = {
    "199,99": ("25.00", "224.99"),
    "200,00": ("0.00", "200.00"),
    "200,01": ("0.00", "200.01"),
    "300,00": ("0.00", "300.00"),
}


def brl(valor: Decimal) -> str:
    return f"R$ {valor:,.2f}".translate(str.maketrans({".": ",", ",": "."}))


def preencher(subtotal: str) -> None:
    st.session_state["shop_exemplo"] = subtotal
    st.session_state["shop_versao_entrada"] = st.session_state.get("shop_versao_entrada", 0) + 1


def mostrar() -> None:
    hero("ShopCheck", "Calcule desconto, frete e total de um pedido fictício.", "shop")
    implementacao = versao("shop_versao")
    modulo = buggy if implementacao == "buggy" else fixed
    entrada, saida = st.columns([1, 1], gap="medium")
    with entrada:
        with st.container(border=True):
            st.subheader("Seu pedido")
            st.caption("Valores para demonstração")
            for coluna, valor in zip(st.columns(2), EXEMPLOS):
                coluna.button(f"R$ {valor}", on_click=preencher, args=(valor,), width="stretch")
            subtotal_inicial = st.session_state.get("shop_exemplo", "200,00")
            revisao = st.session_state.get("shop_versao_entrada", 0)
            subtotal = st.text_input("Subtotal dos produtos (R$)", subtotal_inicial, key=f"shop_subtotal_{revisao}")
            cupom = st.text_input("Cupom", placeholder="PROMO10", key=f"shop_cupom_{revisao}")
            if st.button("Calcular pedido", type="primary", width="stretch"):
                st.session_state["shop_calculado"] = (subtotal, cupom)
            st.markdown("**Regra de frete e desconto**")
            st.write("Frete de R$ 25,00 abaixo de R$ 200,00, inclusive no subtotal zero. "
                     "A partir de R$ 200,00, o frete é grátis. PROMO10 dá 10% de desconto "
                     "sobre os produtos. O frete usa o subtotal antes do desconto.")

    with saida:
        with st.container(border=True):
            st.subheader("Resumo do checkout")
            if st.session_state.get("shop_calculado") == (subtotal, cupom):
                try:
                    pedido = modulo.calcular_pedido((subtotal or "").replace(",", "."), cupom)
                except (TypeError, ValueError, ArithmeticError) as erro:
                    st.error(f"Entrada inválida. {erro}")
                else:
                    st.metric("Total do pedido", brl(pedido.total))
                    st.write(f"**Subtotal** · {brl(pedido.subtotal)}")
                    st.write(f"**Desconto** · {brl(pedido.desconto)}")
                    st.write(f"**Frete** · {brl(pedido.frete)}")
                    subtotal_exemplo = format(pedido.subtotal, "f").replace(".", ",")
                    if subtotal_exemplo in EXEMPLOS and not cupom.strip():
                        frete, total = map(Decimal, EXEMPLOS[subtotal_exemplo])
                        st.caption(f"Esperado · frete {brl(frete)} · total {brl(total)}")
                        if (pedido.frete, pedido.total) == (frete, total):
                            st.success("Resultado igual ao esperado.")
                        else:
                            st.error("Resultado diferente do esperado.")
            else:
                st.info("Clique em Calcular pedido para ver os valores.")
    codigo(modulo, rules)
    ver_testes("shopcheck", implementacao)
