import argparse
import platform
import subprocess
import sys
from datetime import datetime
from importlib.metadata import distributions
from pathlib import Path

from scripts.test_runner import BRT, ROOT, executar

EXEMPLOS = {
    "pytest": [
        "-m", "pytest", "-v", "--implementacao=fixed",
        "tests/test_educheck.py::test_avalia_situacao_academica[regressao-nota-10-frequencia-60]",
    ],
    "unittest": ["-m", "unittest", "-v", "comparisons.test_unittest_example"],
}


def main() -> int:
    parser = argparse.ArgumentParser(description="Registra o experimento UnitTest Lab.")
    parser.add_argument("--saida", type=Path, help="Nova pasta para os relatórios.")
    args = parser.parse_args()
    agora = datetime.now(BRT)
    destino = (args.saida or Path("reports/reproducoes") / agora.strftime("%Y%m%d-%H%M%S-%f")).resolve()
    try:
        destino.mkdir(parents=True, exist_ok=False)
    except OSError as erro:
        parser.error(f"Use uma pasta de saída nova: {erro}")

    instalados = sorted(f"{item.metadata['Name']}=={item.version}" for item in distributions())
    ambiente = [
        f"Início (BRT): {agora.isoformat(timespec='seconds')}",
        f"Sistema: {platform.platform()} ({platform.machine()})",
        f"Python: {platform.python_version()} ({sys.executable})",
        f"Comando: {subprocess.list2cmdline([sys.executable, '-m', 'scripts.run_demo', *sys.argv[1:]])}",
        "", "Dependências instaladas:", *instalados,
    ]
    (destino / "ambiente.txt").write_text("\n".join(ambiente) + "\n", encoding="utf-8")

    antes = executar("buggy", "todos", destino / "before")
    depois = executar("fixed", "todos", destino / "after")
    for resultado in (antes, depois):
        print(f"{resultado.versao}: {resultado.estado}, {resultado.aprovados} aprovados, "
              f"{resultado.reprovados} reprovados ({resultado.segundos:.3f} s)")

    comparativos = destino / "comparisons"
    comparativos.mkdir()
    exemplos_ok = True
    for nome, argumentos in EXEMPLOS.items():
        comando = [sys.executable, "-X", "utf8", *argumentos]
        inicio = datetime.now(BRT).isoformat(timespec="seconds")
        try:
            processo = subprocess.run(
                comando, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                shell=False, timeout=60, encoding="utf-8", errors="replace",
            )
            codigo, terminal = processo.returncode, processo.stdout
        except (OSError, subprocess.TimeoutExpired) as erro:
            codigo, terminal = None, str(erro)
        exemplos_ok = exemplos_ok and codigo == 0
        (comparativos / f"{nome}.txt").write_text(
            f"Início (BRT): {inicio}\nComando: {subprocess.list2cmdline(comando)}\n"
            f"Código de saída: {codigo}\n\n{terminal}", encoding="utf-8"
        )
        print(f"{nome}: código {codigo}")

    print(destino)
    return 0 if antes.estado == "Falhas de teste" and depois.codigo == 0 and exemplos_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
