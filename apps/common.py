from html import escape
from pathlib import Path
from types import ModuleType

import streamlit as st

LABELS = {"fixed": "Corrigida", "buggy": "Defeituosa"}


def hero(title: str, description: str, theme: str) -> None:
    st.html(
        f'<section class="lab-hero lab-{theme}"><h1>{escape(title)}</h1>'
        f'<p>{escape(description)}</p></section>'
    )


def versao(key: str) -> str:
    selecao = st.radio("Implementação", ("fixed", "buggy"), format_func=LABELS.get,
                      horizontal=True, key=key)
    if selecao == "buggy":
        st.warning("Em execução: versão defeituosa. O defeito é intencional.")
    else:
        st.caption("Em execução: versão corrigida.")
    return selecao


def abrir_painel(escopo: str, implementacao: str) -> None:
    st.session_state["pagina"] = "Painel de testes"
    st.session_state["painel_versao"] = implementacao
    st.session_state["painel_escopo"] = escopo


def ver_testes(escopo: str, implementacao: str) -> None:
    st.button("Abrir painel de testes", on_click=abrir_painel, args=(escopo, implementacao),
              key=f"testes-{escopo}")


def codigo(modulo: ModuleType, comum: ModuleType) -> None:
    with st.expander("Código da implementação"):
        st.code(Path(modulo.__file__).read_text(encoding="utf-8"), language="python")
        st.markdown("**Tipos, constantes e validação compartilhados**")
        st.code(Path(comum.__file__).read_text(encoding="utf-8"), language="python")
