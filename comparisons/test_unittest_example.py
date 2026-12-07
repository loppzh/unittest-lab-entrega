from unittest import TestCase

from src.educheck.fixed import avaliar
from src.educheck.rules import Situacao


class TestEduCheck(TestCase):
    def test_reprova_por_faltas_com_nota_10(self):
        nota, frequencia = "10", "60"
        esperado = Situacao.POR_FALTAS

        obtido = avaliar(nota, frequencia)

        self.assertEqual(obtido, esperado)
