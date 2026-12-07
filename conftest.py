def pytest_addoption(parser):
    parser.addoption(
        "--implementacao",
        choices=("buggy", "fixed"),
        default="fixed",
        help="Seleciona as regras de negócio usadas pelas fixtures.",
    )
