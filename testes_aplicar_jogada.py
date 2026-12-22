"""Testes de regressão de aplicar_jogada (Dia 07).

Salve ao lado de motor.py e execute:
    python -m unittest -v testes_aplicar_jogada
"""
import unittest
from unittest.mock import patch
from motor import aplicar_jogada, mover_peca, promover_peca


def criar_tabuleiro(*pecas):
    tabuleiro = [[0] * 8 for _ in range(8)]
    for linha, coluna, valor in pecas:
        tabuleiro[linha][coluna] = valor
    return tabuleiro


class TestAplicarJogada(unittest.TestCase):
    def verificar(self, pecas, trajeto, esperado):
        t = criar_tabuleiro(*pecas)
        original_trajeto = trajeto.copy()
        aplicar_jogada(t, trajeto)
        self.assertEqual(t, criar_tabuleiro(*esperado))
        self.assertEqual(trajeto, original_trajeto)

    def test_movimento_simples_positivo(self):
        self.verificar([(5, 2, 1)], [(5, 2), (4, 3)], [(4, 3, 1)])

    def test_movimento_simples_negativo(self):
        self.verificar([(2, 3, -1)], [(2, 3), (3, 2)], [(3, 2, -1)])

    def test_movimento_longo_dama(self):
        self.verificar([(7, 0, 2)], [(7, 0), (2, 5)], [(2, 5, 2)])

    def test_captura_comum_de_dama(self):
        self.verificar([(5, 2, 1), (4, 3, -2)],
                       [(5, 2), (3, 4)], [(3, 4, 1)])

    def test_captura_para_tras_negativa(self):
        self.verificar([(5, 2, -1), (4, 3, 2)],
                       [(5, 2), (3, 4)], [(3, 4, -1)])

    def test_captura_longa_dama_negativa(self):
        self.verificar([(7, 0, -2), (4, 3, 1)],
                       [(7, 0), (1, 6)], [(1, 6, -2)])

    def test_captura_multipla_comum_muda_direcao(self):
        self.verificar([(5, 2, 1), (4, 3, -1), (4, 5, -2)],
                       [(5, 2), (3, 4), (5, 6)], [(5, 6, 1)])

    def test_captura_multipla_dama_muda_direcao(self):
        self.verificar([(7, 0, 2), (5, 2, -1), (5, 6, -2)],
                       [(7, 0), (3, 4), (6, 7)], [(6, 7, 2)])

    def test_promocao_apos_movimento(self):
        self.verificar([(1, 2, 1)], [(1, 2), (0, 3)], [(0, 3, 2)])

    def test_promocao_apos_captura_negativa(self):
        self.verificar([(5, 2, -1), (6, 3, 1)],
                       [(5, 2), (7, 4)], [(7, 4, -2)])

    def test_nao_promove_ao_passar_pela_ultima_linha(self):
        self.verificar([(2, 1, 1), (1, 2, -1), (1, 4, -1)],
                       [(2, 1), (0, 3), (2, 5)], [(2, 5, 1)])

    def test_preserva_pecas_nao_envolvidas(self):
        self.verificar([(5, 2, 1), (4, 3, -1), (7, 0, 2), (0, 7, -2)],
                       [(5, 2), (3, 4)],
                       [(3, 4, 1), (7, 0, 2), (0, 7, -2)])

    def test_dama_retorna_a_origem(self):
        self.verificar(
            [(3, 0, 2), (2, 1, -1), (1, 4, -1),
             (4, 5, -1), (5, 2, -1)],
            [(3, 0), (0, 3), (3, 6), (6, 3), (3, 0)],
            [(3, 0, 2)],
        )

    def test_remocao_apenas_apos_todos_os_saltos(self):
        t = criar_tabuleiro((5, 2, 1), (4, 3, -1), (2, 5, -2))
        estados = []

        def observar_movimento(tabuleiro, origem, destino):
            estados.append((tabuleiro[4][3], tabuleiro[2][5]))
            mover_peca(tabuleiro, origem, destino)

        with patch("motor.mover_peca", side_effect=observar_movimento):
            aplicar_jogada(t, [(5, 2), (3, 4), (1, 6)])

        self.assertEqual(estados, [(-1, -2), (-1, -2)])
        self.assertEqual(t, criar_tabuleiro((1, 6, 1)))

    def test_promocao_chamada_so_no_final(self):
        t = criar_tabuleiro((2, 1, 1), (1, 2, -1), (1, 4, -1))
        with patch("motor.promover_peca", wraps=promover_peca) as prom:
            aplicar_jogada(t, [(2, 1), (0, 3), (2, 5)])
        prom.assert_called_once_with(t, 2, 5)
        self.assertEqual(t, criar_tabuleiro((2, 5, 1)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
