from decimal import Decimal

import streamlit as st

from apps.common import codigo, hero, ver_testes, versao
from src.educheck import buggy, fixed, rules
from src.educheck.rules import Situacao

EXEMPLOS = {
    "Nota 10 · 60%": ("10", "60", Situacao.POR_FALTAS),
    "Limite exato": ("6.00", "75.00", Situacao.APROVADO),
    "Abaixo de 75%": ("8", "74.99", Situacao.POR_FALTAS),
}


def preencher(exemplo: tuple[str, str, Situacao]) -> None:
    st.session_state["edu_exemplo"] = exemplo[:2]
    st.session_state["edu_versao_entrada"] = st.session_state.get("edu_versao_entrada", 0) + 1


def mostrar() -> None:
    hero("EduCheck", "Avalie como a nota e a frequência determinam a aprovação escolar.", "edu")
    implementacao = versao("edu_versao")
    modulo = buggy if implementacao == "buggy" else fixed
    entrada, saida = st.columns([1, 1], gap="medium")
    with entrada:
        with st.container(border=True):
            st.subheader("Dados do aluno")
            st.caption("Exemplos para demonstração")
            for coluna, (titulo, valores) in zip(st.columns(3), EXEMPLOS.items()):
                coluna.button(titulo, on_click=preencher, args=(valores,), width="stretch")
            nota_inicial, frequencia_inicial = st.session_state.get("edu_exemplo", ("10", "60"))
            revisao = st.session_state.get("edu_versao_entrada", 0)
            nota = st.text_input("Nota (0 a 10)", nota_inicial.replace(".", ","), key=f"edu_nota_{revisao}")
            frequencia = st.text_input("Frequência (%)", frequencia_inicial.replace(".", ","),
                                       key=f"edu_frequencia_{revisao}")
            if st.button("Avaliar aluno", type="primary", width="stretch"):
                st.session_state["edu_avaliado"] = (nota, frequencia)

    with saida:
        with st.container(border=True):
            st.subheader("Resultado da avaliação")
            if st.session_state.get("edu_avaliado") == (nota, frequencia):
                nota_decimal = (nota or "").replace(",", ".")
                frequencia_decimal = (frequencia or "").replace(",", ".")
                try:
                    obtido = modulo.avaliar(nota_decimal, frequencia_decimal)
                except (TypeError, ValueError) as erro:
                    st.error(str(erro))
                else:
                    st.metric("Situação obtida", obtido.value)
                    entradas = Decimal(nota_decimal), Decimal(frequencia_decimal)
                    esperado = next(
                        (situacao for n, f, situacao in EXEMPLOS.values()
                         if (Decimal(n), Decimal(f)) == entradas),
                        None,
                    )
                    if esperado is not None:
                        st.write(f"**Esperado:** {esperado.value}")
                        if obtido == esperado:
                            st.success("Resultado igual ao esperado.")
                        else:
                            st.error("Resultado diferente do esperado.")
            else:
                st.info("Clique em Avaliar aluno para ver a situação.")
            st.markdown("**Regra de aprovação**")
            st.write("A frequência abaixo de 75% tem prioridade. Com frequência suficiente, "
                     "a nota precisa ser de pelo menos 6,0.")
    codigo(modulo, rules)
    ver_testes("educheck", implementacao)
