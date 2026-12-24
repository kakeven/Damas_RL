"""Testes unitários e de regressão do motor do Damas RL.

Execute no diretório que contém motor.py:
    python testes_motor.py

Também compatível com:
    python -m unittest -v testes_motor
    python -m pytest -v testes_motor.py
"""
import unittest

from motor import (
    copiar_tabuleiro,
    filtrar_capturas_maximas,
    gerar_acoes_validas,
    gerar_capturas_dama,
    gerar_capturas_multiplas,
    gerar_capturas_validas,
    gerar_movimentos_dama,
    mover_peca,
    promover_peca,
)


def criar_tabuleiro(*pecas):
    """Cada peça é uma tupla (linha, coluna, valor)."""
    tabuleiro = [[0] * 8 for _ in range(8)]
    for linha, coluna, valor in pecas:
        tabuleiro[linha][coluna] = valor
    return tabuleiro


class TestPromocao(unittest.TestCase):
    def test_promove_jogador_positivo(self):
        t = criar_tabuleiro((0, 1, 1))
        promover_peca(t, 0, 1)
        self.assertEqual(t[0][1], 2)

    def test_promove_jogador_negativo(self):
        t = criar_tabuleiro((7, 0, -1))
        promover_peca(t, 7, 0)
        self.assertEqual(t[7][0], -2)

    def test_nao_promove_no_meio(self):
        t = criar_tabuleiro((3, 2, 1))
        promover_peca(t, 3, 2)
        self.assertEqual(t[3][2], 1)

    def test_nao_cria_peca_em_casa_vazia(self):
        t = criar_tabuleiro()
        promover_peca(t, 0, 3)
        self.assertEqual(t[0][3], 0)

    def test_nao_promove_na_linha_errada(self):
        for linha, coluna, peca in [(0, 5, -1), (7, 2, 1)]:
            with self.subTest(peca=peca):
                t = criar_tabuleiro((linha, coluna, peca))
                promover_peca(t, linha, coluna)
                self.assertEqual(t[linha][coluna], peca)

    def test_preserva_dama(self):
        for linha, coluna, peca in [(7, 2, -2), (0, 1, 2)]:
            with self.subTest(peca=peca):
                t = criar_tabuleiro((linha, coluna, peca))
                promover_peca(t, linha, coluna)
                self.assertEqual(t[linha][coluna], peca)


class TestMovimentoDama(unittest.TestCase):
    def test_diagonais_livres(self):
        t = criar_tabuleiro((3, 4, 2))
        original = copiar_tabuleiro(t)
        esperado = [
            (2, 3), (1, 2), (0, 1),
            (2, 5), (1, 6), (0, 7),
            (4, 3), (5, 2), (6, 1), (7, 0),
            (4, 5), (5, 6), (6, 7),
        ]
        self.assertCountEqual(gerar_movimentos_dama(t, 3, 4), esperado)
        self.assertEqual(t, original)

    def test_obstaculos(self):
        t = criar_tabuleiro((3, 4, 2), (1, 2, 1), (4, 5, -1))
        esperado = [
            (2, 3), (2, 5), (1, 6), (0, 7),
            (4, 3), (5, 2), (6, 1), (7, 0),
        ]
        self.assertCountEqual(gerar_movimentos_dama(t, 3, 4), esperado)

    def test_dama_negativa_na_borda(self):
        t = criar_tabuleiro((0, 1, -2))
        esperado = [(1, 0)] + [(i, i + 1) for i in range(1, 7)]
        self.assertCountEqual(gerar_movimentos_dama(t, 0, 1), esperado)


class TestMoverPeca(unittest.TestCase):
    def test_move_sem_remover_adversario(self):
        t = criar_tabuleiro((5, 2, 1), (4, 3, -1))
        mover_peca(t, (5, 2), (3, 4))
        self.assertEqual(t, criar_tabuleiro((3, 4, 1), (4, 3, -1)))

    def test_nao_promove_durante_salto(self):
        t = criar_tabuleiro((2, 1, 1), (1, 2, -1))
        mover_peca(t, (2, 1), (0, 3))
        self.assertEqual(t, criar_tabuleiro((0, 3, 1), (1, 2, -1)))

    def test_preserva_valor_da_dama(self):
        t = criar_tabuleiro((3, 4, -2))
        mover_peca(t, (3, 4), (6, 7))
        self.assertEqual(t, criar_tabuleiro((6, 7, -2)))


class TestCapturaComum(unittest.TestCase):
    def test_quatro_diagonais_e_novo_formato(self):
        t = criar_tabuleiro(
            (3, 4, 1), (2, 3, -1), (2, 5, -2),
            (4, 3, -1), (4, 5, -1),
        )
        esperado = [
            ((1, 2), (2, 3)), ((1, 6), (2, 5)),
            ((5, 2), (4, 3)), ((5, 6), (4, 5)),
        ]
        self.assertCountEqual(gerar_capturas_validas(t, 3, 4, 1), esperado)

    def test_jogador_negativo(self):
        t = criar_tabuleiro((3, 4, -1), (4, 5, 2))
        self.assertEqual(
            gerar_capturas_validas(t, 3, 4, -1),
            [((5, 6), (4, 5))],
        )

    def test_ignora_adversario_ja_capturado_e_preserva_conjunto(self):
        t = criar_tabuleiro((3, 4, 1), (2, 3, -1), (4, 5, -1))
        original = copiar_tabuleiro(t)
        capturadas = {(2, 3)}
        self.assertEqual(
            gerar_capturas_validas(t, 3, 4, 1, capturadas),
            [((5, 6), (4, 5))],
        )
        self.assertEqual(capturadas, {(2, 3)})
        self.assertEqual(t, original)

    def test_sem_captura(self):
        t = criar_tabuleiro((3, 4, 1))
        self.assertEqual(gerar_capturas_validas(t, 3, 4, 1), [])

    def test_origem_invalida(self):
        t = criar_tabuleiro((3, 4, 1))
        self.assertEqual(gerar_capturas_validas(t, -1, 4, 1), [])

    def test_destino_ocupado(self):
        t = criar_tabuleiro((3, 4, 1), (2, 3, -1), (1, 2, 1))
        self.assertEqual(gerar_capturas_validas(t, 3, 4, 1), [])


class TestCapturaDama(unittest.TestCase):
    def verificar_capturas(self, pecas, esperado, capturadas=None):
        t = criar_tabuleiro((3, 4, 2), *pecas)
        original = copiar_tabuleiro(t)
        conjunto = set() if capturadas is None else capturadas.copy()
        conjunto_original = conjunto.copy()
        resultado = gerar_capturas_dama(t, 3, 4, 1, conjunto)
        self.assertCountEqual(resultado, esperado)
        self.assertEqual(t, original)
        self.assertEqual(conjunto, conjunto_original)

    def test_multiplos_destinos(self):
        self.verificar_capturas(
            [(4, 5, -1)], [((5, 6), (4, 5)), ((6, 7), (4, 5))]
        )

    def test_sem_adversarios(self):
        self.verificar_capturas([], [])

    def test_aliado_bloqueia(self):
        self.verificar_capturas([(4, 5, 1), (5, 6, -1)], [])

    def test_adversarios_consecutivos(self):
        self.verificar_capturas([(4, 5, -1), (5, 6, -1)], [])

    def test_adversarios_separados(self):
        self.verificar_capturas(
            [(4, 5, -1), (6, 7, -1)], [((5, 6), (4, 5))]
        )

    def test_adversario_ja_capturado_bloqueia(self):
        self.verificar_capturas([(4, 5, -1), (6, 7, -1)], [], {(4, 5)})

    def test_adversario_na_borda(self):
        self.verificar_capturas([(0, 1, -1)], [])

    def test_diagonais_diferentes(self):
        self.verificar_capturas(
            [(1, 2, -1), (4, 5, -2)],
            [((0, 1), (1, 2)), ((5, 6), (4, 5)), ((6, 7), (4, 5))],
        )

    def test_dama_negativa_sem_conjunto_explicito(self):
        t = criar_tabuleiro((3, 4, -2), (4, 5, 1))
        self.assertCountEqual(
            gerar_capturas_dama(t, 3, 4, -1),
            [((5, 6), (4, 5)), ((6, 7), (4, 5))],
        )


class TestDFSCapturasMultiplas(unittest.TestCase):
    def verificar_caminhos(self, pecas, origem, jogador, esperado):
        t = criar_tabuleiro(*pecas)
        original = copiar_tabuleiro(t)
        caminhos = gerar_capturas_multiplas(t, *origem, jogador)
        # Converte caminhos em tuplas exclusivamente para comparar sem ordem.
        self.assertCountEqual(
            [tuple(c) for c in caminhos], [tuple(c) for c in esperado]
        )
        self.assertEqual(t, original)

    # Testes de regressão das peças comuns (Dia 06).
    def test_sem_captura(self):
        self.verificar_caminhos([(5, 2, 1)], (5, 2), 1, [])

    def test_captura_simples(self):
        self.verificar_caminhos(
            [(5, 2, 1), (4, 3, -1)], (5, 2), 1,
            [[(5, 2), (3, 4)]],
        )

    def test_captura_dupla(self):
        self.verificar_caminhos(
            [(5, 2, 1), (4, 3, -1), (2, 5, -1)], (5, 2), 1,
            [[(5, 2), (3, 4), (1, 6)]],
        )

    def test_ramificacoes(self):
        self.verificar_caminhos(
            [(5, 2, 1), (4, 3, -1), (2, 5, -1), (4, 1, -1)],
            (5, 2), 1,
            [[(5, 2), (3, 4), (1, 6)], [(5, 2), (3, 0)]],
        )

    def test_preserva_tabuleiro_original(self):
        t = criar_tabuleiro((5, 2, 1), (4, 3, -1), (4, 1, -1))
        original = copiar_tabuleiro(t)
        gerar_capturas_multiplas(t, 5, 2, 1)
        self.assertEqual(t, original)

    def test_mudanca_de_direcao(self):
        self.verificar_caminhos(
            [(5, 2, 1), (4, 3, -1), (4, 5, -1)], (5, 2), 1,
            [[(5, 2), (3, 4), (5, 6)]],
        )

    # Novos cenários: damas e remoção tardia.
    def test_dama_captura_com_varios_pousos(self):
        self.verificar_caminhos(
            [(3, 4, 2), (4, 5, -1)], (3, 4), 1,
            [[(3, 4), (5, 6)], [(3, 4), (6, 7)]],
        )

    def test_dama_captura_dupla_e_ramificacoes(self):
        self.verificar_caminhos(
            [(7, 0, 2), (5, 2, -1), (2, 5, -1)], (7, 0), 1,
            [
                [(7, 0), (4, 3), (1, 6)],
                [(7, 0), (4, 3), (0, 7)],
                [(7, 0), (3, 4), (1, 6)],
                [(7, 0), (3, 4), (0, 7)],
            ],
        )

    def test_dama_nao_atravessa_adversario_ja_capturado(self):
        # Remoção imediata permitiria inverter a direção e capturar o outro.
        # Pela regra brasileira, o adversário capturado continua bloqueando.
        self.verificar_caminhos(
            [(3, 4, 2), (2, 3, -1), (4, 5, -1)], (3, 4), 1,
            [
                [(3, 4), (1, 2)], [(3, 4), (0, 1)],
                [(3, 4), (5, 6)], [(3, 4), (6, 7)],
            ],
        )

    def test_dama_negativa(self):
        self.verificar_caminhos(
            [(3, 4, -2), (4, 5, 1)], (3, 4), -1,
            [[(3, 4), (5, 6)], [(3, 4), (6, 7)]],
        )

    def test_peca_nao_promove_no_meio_da_sequencia(self):
        self.verificar_caminhos(
            [(2, 1, 1), (1, 2, -1), (1, 4, -1)], (2, 1), 1,
            [[(2, 1), (0, 3), (2, 5)]],
        )

    def test_preserva_conjunto_recebido(self):
        t = criar_tabuleiro((3, 4, 2), (2, 3, -1), (4, 5, -1))
        capturadas = {(2, 3)}
        caminhos = gerar_capturas_multiplas(
            t, 3, 4, 1, capturadas=capturadas
        )
        self.assertCountEqual(
            [tuple(c) for c in caminhos],
            [((3, 4), (5, 6)), ((3, 4), (6, 7))],
        )
        self.assertEqual(capturadas, {(2, 3)})


class TestCapturaMajoritaria(unittest.TestCase):
    A = [(5, 2), (3, 4)]
    B = [(5, 2), (3, 4), (1, 6)]
    C = [(6, 1), (4, 3), (2, 5)]

    def test_lista_vazia(self):
        self.assertEqual(filtrar_capturas_maximas([]), [])

    def test_caminho_unico(self):
        self.assertEqual(filtrar_capturas_maximas([self.A]), [self.A])

    def test_caminho_majoritario(self):
        self.assertEqual(filtrar_capturas_maximas([self.A, self.B]), [self.B])

    def test_empate(self):
        self.assertEqual(
            filtrar_capturas_maximas([self.A, self.B, self.C]),
            [self.B, self.C],
        )

    def test_independencia_da_ordem(self):
        self.assertEqual(filtrar_capturas_maximas([self.B, self.A]), [self.B])


class TestAcoesValidas(unittest.TestCase):
    # Regressão do gerador atual de ações para peças comuns.
    def test_jogador_sem_pecas(self):
        self.assertEqual(gerar_acoes_validas(criar_tabuleiro(), 1), [])

    def test_movimentos_simples(self):
        t = criar_tabuleiro((5, 2, 1))
        resultado = gerar_acoes_validas(t, 1)
        self.assertCountEqual(
            [tuple(c) for c in resultado],
            [((5, 2), (4, 1)), ((5, 2), (4, 3))],
        )

    def test_peca_bloqueada(self):
        t = criar_tabuleiro((6, 1, -1), (7, 0, 1), (7, 2, 1))
        self.assertEqual(gerar_acoes_validas(t, -1), [])

    def test_captura_obrigatoria(self):
        t = criar_tabuleiro((5, 2, 1), (4, 3, -1), (7, 6, 1))
        self.assertEqual(gerar_acoes_validas(t, 1), [[(5, 2), (3, 4)]])

    def test_captura_majoritaria_global(self):
        t = criar_tabuleiro(
            (5, 2, 1), (6, 7, 1), (4, 3, -1), (2, 5, -1), (5, 6, -1)
        )
        self.assertEqual(
            gerar_acoes_validas(t, 1), [[(5, 2), (3, 4), (1, 6)]]
        )


    def test_movimentos_dama(self):
        t = criar_tabuleiro((7, 0, 2))
        esperado = [
            [(7, 0), (7-i, i)]
            for i in range(1, 8)
        ]
        self.assertCountEqual(
            gerar_acoes_validas(t, 1),
            esperado
        )
        
    def test_captura_majoritaria_dama_e_comum(self):
        t = criar_tabuleiro(
            (7, 0, 2),
            (5, 2, -1),
            (2, 5, -1),
            (6, 7, 1),
            (5, 6, -1)
        )

        esperado = [
            [(7, 0), (4, 3), (1, 6)],
            [(7, 0), (4, 3), (0, 7)],
            [(7, 0), (3, 4), (1, 6)],
            [(7, 0), (3, 4), (0, 7)]
        ]

        self.assertCountEqual(
            gerar_acoes_validas(t, 1),
            esperado
        )

if __name__ == "__main__":
    unittest.main(verbosity=2)
