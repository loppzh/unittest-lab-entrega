import json
import os
import re
import subprocess
import sys
from dataclasses import asdict, dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from time import perf_counter
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
BRT = timezone(timedelta(hours=-3), "BRT")
VERSOES = ("buggy", "fixed")
ESCOPOS = {
    "todos": ("educheck", "shopcheck"),
    "educheck": ("educheck",),
    "shopcheck": ("shopcheck",),
}


@dataclass
class Execucao:
    versao: str
    escopo: str
    inicio: str
    segundos: float
    codigo: int | None
    estado: str
    coletados: int | None
    aprovados: int | None
    reprovados: int | None
    ignorados: int | None
    erros: int | None
    cobertura: dict
    detalhes: list[dict[str, str]]
    comando: list[str]
    pasta: Path
    terminal: str


def executar(versao: str, escopo: str, pasta: Path) -> Execucao:
    if versao not in VERSOES or escopo not in ESCOPOS:
        raise ValueError("Versão ou escopo fora das opções do laboratório")

    unidades = ESCOPOS[escopo]
    pasta.mkdir(parents=True, exist_ok=False)
    comando = [
        sys.executable, "-m", "pytest", "-p", "pytest_cov.plugin",
        "-v", "--tb=short", "--color=no", f"--implementacao={versao}",
        *(f"tests/test_{unidade}.py" for unidade in unidades),
        *(f"--cov=src.{unidade}.{modulo}" for unidade in unidades for modulo in ("rules", versao)),
        "--cov-branch", "--cov-report=term-missing",
        f"--cov-report=html:{pasta / 'coverage'}",
        f"--cov-report=json:{pasta / 'coverage.json'}",
        f"--junitxml={pasta / 'junit.xml'}",
    ]
    ambiente = os.environ.copy()
    for variavel in ("PYTEST_ADDOPTS", "PYTEST_PLUGINS", "COVERAGE_PROCESS_START"):
        ambiente.pop(variavel, None)
    ambiente.update(PYTEST_DISABLE_PLUGIN_AUTOLOAD="1", PYTHONIOENCODING="utf-8",
                    COVERAGE_FILE=str(pasta.resolve() / ".coverage"))
    inicio = datetime.now(BRT).isoformat(timespec="seconds")
    relogio = perf_counter()
    codigo = None
    try:
        processo = subprocess.run(
            comando, cwd=ROOT, shell=False, env=ambiente,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=60,
        )
        terminal = processo.stdout.decode("utf-8", errors="replace")
        codigo = processo.returncode
    except subprocess.TimeoutExpired as erro:
        terminal = (erro.stdout or b"").decode("utf-8", errors="replace")
        terminal += "\nTempo limite do subprocesso excedido (60 s).\n"
    except OSError as erro:
        terminal = f"Erro ao iniciar Pytest: {erro}\n"
    segundos = perf_counter() - relogio

    coleta = re.search(r"^(?:collecting \.\.\. )?collected (\d+) items?\b", terminal, flags=re.MULTILINE)
    coletados = int(coleta[1]) if coleta else None
    detalhes = []
    aprovados = reprovados = ignorados = erros = None
    try:
        raiz = ElementTree.parse(pasta / "junit.xml").getroot()
    except (OSError, ElementTree.ParseError):
        terminal += "\nRelatório JUnit XML indisponível ou inválido.\n"
    else:
        aprovados = reprovados = ignorados = erros = 0
        for caso in raiz.iter("testcase"):
            falha = caso.find("failure")
            erro = caso.find("error")
            if falha is not None:
                reprovados += 1
            if erro is not None:
                erros += 1
            if caso.find("skipped") is not None:
                ignorados += 1
            elif falha is None and erro is None:
                aprovados += 1
            for tipo, detalhe in (("Assertion/falha", falha), ("Erro", erro)):
                if detalhe is not None:
                    detalhes.append({
                        "teste": caso.get("name", ""),
                        "tipo": tipo,
                        "texto": detalhe.text or detalhe.get("message", ""),
                    })

    estado = "Erro de execução"
    if codigo == 0 and aprovados is not None:
        estado = "Suíte aprovada"
    elif codigo == 1 and reprovados and not erros:
        estado = "Falhas de teste"

    try:
        cobertura = json.loads((pasta / "coverage.json").read_text(encoding="utf-8"))["totals"]
    except (OSError, ValueError, KeyError):
        cobertura = {}

    resultado = Execucao(versao, escopo, inicio, segundos, codigo, estado, coletados, aprovados,
                         reprovados, ignorados, erros, cobertura, detalhes, comando, pasta, terminal)
    (pasta / "terminal.txt").write_text(terminal, encoding="utf-8")
    dados = asdict(resultado)
    del dados["pasta"], dados["terminal"]
    (pasta / "resumo.json").write_text(
        json.dumps(dados, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return resultado


def carregar(pasta: Path) -> Execucao:
    dados = json.loads((pasta / "resumo.json").read_text(encoding="utf-8"))
    return Execucao(**dados, pasta=pasta, terminal=(pasta / "terminal.txt").read_text(encoding="utf-8"))


def percentuais(cobertura: dict) -> tuple[float | None, float | None]:
    linhas = cobertura.get("num_statements", 0)
    ramos = cobertura.get("num_branches", 0)
    return (
        cobertura["covered_lines"] * 100 / linhas if linhas else None,
        cobertura["covered_branches"] * 100 / ramos if ramos else None,
    )
