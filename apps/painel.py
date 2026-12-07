from datetime import datetime
from io import BytesIO
from uuid import uuid4
from zipfile import ZIP_DEFLATED, ZipFile

import altair as alt
import pandas as pd
import streamlit as st

from apps.common import LABELS, hero, versao
from scripts.test_runner import ROOT, Execucao, carregar, executar, percentuais

ESCOPOS = {"todos": "Todos os testes", "educheck": "EduCheck", "shopcheck": "ShopCheck"}


def valor_metrica(numero: int | None) -> str:
    return str(numero) if numero is not None else "—"


def percentual(numero: float | None) -> str:
    return f"{numero:.1f}%".replace(".", ",") if numero is not None else "—"


def relatorios(execucao: Execucao, chave: str) -> None:
    disponiveis = [("terminal.txt", "Saída do terminal"), ("junit.xml", "JUnit XML"),
                   ("coverage.json", "Cobertura JSON")]
    colunas = st.columns(4)
    for coluna, (arquivo, rotulo) in zip(colunas, disponiveis):
        caminho = execucao.pasta / arquivo
        if caminho.is_file():
            coluna.download_button(rotulo, caminho.read_bytes(), arquivo,
                                   key=f"{chave}-{arquivo}", on_click="ignore")
    pasta_html = execucao.pasta / "coverage"
    if (pasta_html / "index.html").is_file():
        conteudo = BytesIO()
        with ZipFile(conteudo, mode="w", compression=ZIP_DEFLATED) as pacote:
            for arquivo in pasta_html.iterdir():
                if arquivo.is_file():
                    pacote.write(arquivo, arcname=arquivo.name)
        colunas[-1].download_button("Cobertura HTML (.zip)", conteudo.getvalue(), "cobertura.zip",
                                    key=f"{chave}-html", on_click="ignore")


def detalhes(execucao: Execucao, chave: str) -> None:
    resumo = f"{LABELS[execucao.versao]} · {ESCOPOS[execucao.escopo]} · código {execucao.codigo}"
    if execucao.estado == "Suíte aprovada":
        st.success(f"Suíte aprovada · {resumo}")
    elif execucao.estado == "Falhas de teste":
        st.error(f"Pytest encontrou falhas de teste · {resumo}")
    else:
        st.warning(f"Erro de execução, coleta ou configuração · {resumo}")

    for coluna, (titulo, numero) in zip(st.columns(5), [
        ("Coletados", execucao.coletados), ("Aprovados", execucao.aprovados),
        ("Reprovados", execucao.reprovados), ("Ignorados", execucao.ignorados),
        ("Erros", execucao.erros),
    ]):
        coluna.metric(titulo, valor_metrica(numero), border=True)
    linhas, ramos = percentuais(execucao.cobertura)
    st.caption(f"Tempo do subprocesso: {execucao.segundos:.3f} s · "
               f"Cobertura: {percentual(linhas)} de linhas e {percentual(ramos)} de ramificações.")
    if execucao.detalhes:
        with st.expander("Assertions e erros", expanded=True):
            for item in execucao.detalhes:
                st.text(f"{item['tipo']} · {item['teste']}")
                st.code(item["texto"], language="text")
    with st.expander("Saída real do terminal"):
        st.code(execucao.terminal, language="text")
    relatorios(execucao, chave)


def comparativo(antes: Execucao, depois: Execucao) -> None:
    registros = []
    linhas_tabela = []
    for resultado in (antes, depois):
        rotulo = LABELS[resultado.versao]
        registros.extend([
            {"Versão": rotulo, "Resultado": "Aprovados", "Casos": resultado.aprovados},
            {"Versão": rotulo, "Resultado": "Reprovados", "Casos": resultado.reprovados},
        ])
        linhas, ramos = percentuais(resultado.cobertura)
        linhas_tabela.append({"Versão": rotulo, "Coletados": resultado.coletados,
                              "Aprovados": resultado.aprovados, "Reprovados": resultado.reprovados,
                              "Linhas": percentual(linhas), "Ramificações": percentual(ramos)})
    grafico = alt.Chart(pd.DataFrame(registros)).mark_bar(cornerRadiusEnd=4, size=16).encode(
        x=alt.X("Casos:Q", axis=alt.Axis(tickMinStep=1, tickCount=7)),
        y=alt.Y("Versão:N", sort=["Defeituosa", "Corrigida"], title=None, scale=alt.Scale(padding=0.65)),
        color=alt.Color("Resultado:N", scale=alt.Scale(
            domain=["Aprovados", "Reprovados"], range=["#72ddb0", "#ff868d"])),
        tooltip=["Versão", "Resultado", "Casos"],
    ).properties(height=150)
    st.altair_chart(grafico, width="stretch")
    st.dataframe(pd.DataFrame(linhas_tabela), hide_index=True, width="stretch")


def mostrar() -> None:
    hero("Painel de testes", "Execute o Pytest e compare as duas implementações com a mesma suíte.", "panel")
    selecionada = versao("painel_versao")
    botoes = st.columns(3)
    for coluna, escopo in zip(botoes, ESCOPOS):
        if coluna.button(f"Executar {ESCOPOS[escopo]}", width="stretch",
                         type="primary" if escopo == st.session_state.get("painel_escopo", "todos") else "secondary"):
            pasta = ROOT / "reports" / "live" / uuid4().hex
            try:
                with st.spinner("Executando Pytest..."):
                    novo = executar(selecionada, escopo, pasta)
            except OSError as erro:
                st.error(f"Erro ao gravar relatórios locais: {erro}")
            else:
                historico = st.session_state.get("execucoes", [])
                st.session_state["execucoes"] = [novo, *historico][:8]
                st.session_state["painel_historico"] = 0

    ao_vivo, evidencia = st.tabs(["Execuções desta sessão", "Experimento registrado"])
    with ao_vivo:
        historico = st.session_state.get("execucoes", [])
        if historico:
            posicao = st.selectbox("Histórico", list(range(len(historico))), key="painel_historico", format_func=lambda i:
                                  f"{i + 1}. {datetime.fromisoformat(historico[i].inicio):%H:%M:%S} · "
                                  f"{LABELS[historico[i].versao]} · {ESCOPOS[historico[i].escopo]}")
            detalhes(historico[posicao], "live")
            for escopo in ESCOPOS:
                pares = {valor: next((r for r in historico if r.escopo == escopo and
                                      r.versao == valor and r.estado != "Erro de execução"), None)
                         for valor in LABELS}
                if pares["buggy"] and pares["fixed"]:
                    st.subheader(f"Antes e depois · {ESCOPOS[escopo]}")
                    comparativo(pares["buggy"], pares["fixed"])
        else:
            st.info("Selecione a implementação e execute uma suíte. Os relatórios da apresentação "
                    "estão disponíveis em Experimento registrado.")
    with evidencia:
        try:
            antes, depois = (carregar(ROOT / "reports" / etapa) for etapa in ("before", "after"))
        except (OSError, ValueError, TypeError) as erro:
            st.warning(f"Evidência local indisponível: {erro}")
        else:
            st.subheader("Mesma suíte antes e depois da correção")
            st.caption(f"Registro de {datetime.fromisoformat(antes.inicio):%d/%m/%Y, %H:%M:%S} (BRT).")
            comparativo(antes, depois)
            abas = st.tabs(["Versão defeituosa", "Versão corrigida"])
            for aba, resultado in zip(abas, (antes, depois)):
                with aba:
                    detalhes(resultado, resultado.versao)
