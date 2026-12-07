from importlib import import_module

import pytest


@pytest.fixture(scope="session")
def avaliar(pytestconfig):
    versao = pytestconfig.getoption("--implementacao")
    return import_module(f"src.educheck.{versao}").avaliar


@pytest.fixture(scope="session")
def calcular_pedido(pytestconfig):
    versao = pytestconfig.getoption("--implementacao")
    return import_module(f"src.shopcheck.{versao}").calcular_pedido
