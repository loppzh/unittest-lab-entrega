from pathlib import Path

import streamlit as st

from apps import educheck, painel, shopcheck
from apps.common import hero

PAGINAS = ("Início", "EduCheck", "ShopCheck", "Painel de testes")


def navegar(pagina: str) -> None:
    st.session_state["pagina"] = pagina


def inicio() -> None:
    hero("Ferramentas de teste de unidade",
         "Dois estudos de caso em Python. Execute a mesma suíte com Pytest antes e depois da correção.",
         "home")
    st.markdown("### Estudos de caso")
    for col, tema, titulo, descricao in zip(
        st.columns(3, gap="medium"), ("edu", "shop", "panel"), PAGINAS[1:],
        ("Avalie a aprovação de um aluno e verifique a prioridade da frequência.",
         "Descubra o que muda exatamente no limite de R$ 200,00.",
         "Execute o Pytest, leia as falhas e compare os relatórios."),
    ):
        with col:
            with st.container(border=True):
                st.html(f'<div class="lab-entry lab-{tema}"><h3>{titulo}</h3><p>{descricao}</p></div>')
                st.button(f"Abrir {titulo}", key=f"abrir-{tema}", width="stretch", on_click=navegar,
                          args=(titulo,))
    st.caption("Instituto Federal Catarinense · Campus Araquari · Engenharia de Software II")


st.set_page_config(page_title="UnitTest Lab", layout="wide")
st.html(Path(__file__).with_name("lab.css"))
st.html('<div class="lab-brand">UNITTEST LAB</div>')
if "pagina" not in st.session_state:
    st.session_state["pagina"] = "Início"
pagina = st.radio("Navegação", PAGINAS, horizontal=True, key="pagina", label_visibility="collapsed")
{"Início": inicio, "EduCheck": educheck.mostrar, "ShopCheck": shopcheck.mostrar,
 "Painel de testes": painel.mostrar}[pagina]()
