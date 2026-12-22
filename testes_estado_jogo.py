"""Testes finais do Dia 07: estado, turno, vitória e empate.

Salve ao lado de motor.py.
Execute: python -m unittest -v testes_estado_jogo
"""
import unittest
from motor import (
    EstadoJogo, gerar_chave_estado, aplicar_jogada, aplicar_turno,
    verificar_repeticao, decidir_ganhador, gerar_acoes_validas,
    LIMITE_SEM_PROGRESSO,
)


def criar_tabuleiro(*pecas):
    t = [[0] * 8 for _ in range(8)]
    for l, c, valor in pecas:
        t[l][c] = valor
    return t


def estado_damas(jogador=1, contador=0):
    return EstadoJogo(criar_tabuleiro((7, 0, 2), (0, 1, -2)),
                      jogador, contador)


class TestEstado(unittest.TestCase):
    def test_registro_inicial_unico(self):
        e = estado_damas()
        chave = gerar_chave_estado(e.tabuleiro, e.jogador)
        self.assertEqual(e.ocorrencias_estado, {chave: 1})

    def test_chave_considera_ambos_os_jogadores(self):
        t = criar_tabuleiro((7, 0, 2), (0, 1, -2))
        outro = criar_tabuleiro((7, 0, 2), (1, 0, -2))
        self.assertNotEqual(gerar_chave_estado(t, 1),
                            gerar_chave_estado(outro, 1))
        self.assertNotEqual(gerar_chave_estado(t, 1),
                            gerar_chave_estado(t, -1))

    def test_copia_preserva_estado_sem_registro_extra(self):
        e = estado_damas(contador=7)
        e.registrar_estado()
        copia = e.copiar_estado()
        self.assertEqual(copia.tabuleiro, e.tabuleiro)
        self.assertEqual(copia.jogador, e.jogador)
        self.assertEqual(copia.contador, e.contador)
        self.assertEqual(copia.ocorrencias_estado, e.ocorrencias_estado)
        self.assertIsNot(copia.ocorrencias_estado, e.ocorrencias_estado)
        self.assertIsNot(copia.tabuleiro, e.tabuleiro)
        for a, b in zip(copia.tabuleiro, e.tabuleiro):
            self.assertIsNot(a, b)

    def test_simular_turno_em_copia_nao_altera_original(self):
        e = estado_damas(contador=5)
        original = [linha.copy() for linha in e.tabuleiro]
        historico = e.ocorrencias_estado.copy()
        copia = e.copiar_estado()
        aplicar_turno(copia, [(7, 0), (6, 1)])
        self.assertNotEqual(copia.tabuleiro, original)
        self.assertEqual(copia.jogador, -1)
        self.assertEqual(copia.contador, 6)
        self.assertEqual(e.tabuleiro, original)
        self.assertEqual(e.jogador, 1)
        self.assertEqual(e.contador, 5)
        self.assertEqual(e.ocorrencias_estado, historico)


class TestRepeticao(unittest.TestCase):
    def test_primeira_segunda_e_terceira_ocorrencia(self):
        e = estado_damas()
        self.assertFalse(verificar_repeticao(e))
        e.registrar_estado()
        self.assertFalse(verificar_repeticao(e))
        e.registrar_estado()
        self.assertTrue(verificar_repeticao(e))

    def test_consulta_nao_registra_novas_ocorrencias(self):
        e = estado_damas()
        antes = e.ocorrencias_estado.copy()
        for _ in range(5):
            self.assertFalse(verificar_repeticao(e))
        self.assertEqual(e.ocorrencias_estado, antes)

    def test_chave_ausente_nao_causa_erro(self):
        e = estado_damas()
        e.alternar_turno()
        self.assertFalse(verificar_repeticao(e))
        self.assertEqual(len(e.ocorrencias_estado), 1)

    def test_mesmo_tabuleiro_com_outro_jogador_nao_empata(self):
        e = estado_damas()
        e.registrar_estado()
        e.registrar_estado()
        e.alternar_turno()
        self.assertFalse(verificar_repeticao(e))

    def test_repeticao_real_apos_dois_ciclos(self):
        e = estado_damas()
        ciclo = [
            [(7, 0), (6, 1)], [(0, 1), (1, 0)],
            [(6, 1), (7, 0)], [(1, 0), (0, 1)],
        ]
        for repeticao in range(2):
            for acao in ciclo:
                self.assertIsNone(decidir_ganhador(e))
                self.assertIn(acao, gerar_acoes_validas(e.tabuleiro, e.jogador))
                aplicar_turno(e, acao)
            chave = gerar_chave_estado(e.tabuleiro, e.jogador)
            self.assertEqual(e.ocorrencias_estado[chave], repeticao + 2)
        self.assertEqual(e.contador, 8)
        self.assertEqual(decidir_ganhador(e), 0)


class TestTurno(unittest.TestCase):
    def test_alterna_e_registra_jogador_da_vez(self):
        e = estado_damas()
        inicial = gerar_chave_estado(e.tabuleiro, 1)
        aplicar_turno(e, [(7, 0), (6, 1)])
        novo = gerar_chave_estado(e.tabuleiro, -1)
        errado = gerar_chave_estado(e.tabuleiro, 1)
        self.assertEqual(e.jogador, -1)
        self.assertEqual(e.ocorrencias_estado, {inicial: 1, novo: 1})
        self.assertNotIn(errado, e.ocorrencias_estado)

    def test_dama_sem_captura_incrementa_uma_vez(self):
        e = estado_damas(contador=10)
        aplicar_turno(e, [(7, 0), (4, 3)])
        self.assertEqual(e.contador, 11)

    def test_peca_comum_zera_contador(self):
        e = EstadoJogo(criar_tabuleiro((5, 2, 1), (0, 1, -2)), 1, 10)
        aplicar_turno(e, [(5, 2), (4, 3)])
        self.assertEqual(e.contador, 0)

    def test_captura_dama_zera_contador(self):
        e = EstadoJogo(criar_tabuleiro((7, 0, 2), (5, 2, -1)), 1, 10)
        aplicar_turno(e, [(7, 0), (3, 4)])
        self.assertEqual(e.contador, 0)
        self.assertEqual(e.tabuleiro, criar_tabuleiro((3, 4, 2)))

    def test_captura_multipla_registra_apenas_um_turno(self):
        e = EstadoJogo(criar_tabuleiro((5, 2, 1), (4, 3, -1),
                                       (2, 5, -2)), 1, 10)
        aplicar_turno(e, [(5, 2), (3, 4), (1, 6)])
        self.assertEqual(e.tabuleiro, criar_tabuleiro((1, 6, 1)))
        self.assertEqual(e.contador, 0)
        self.assertEqual(e.jogador, -1)
        self.assertEqual(sum(e.ocorrencias_estado.values()), 2)

    def test_promocao_zera_contador_e_registra_dama(self):
        e = EstadoJogo(criar_tabuleiro((1, 2, 1), (7, 0, -2)), 1, 10)
        aplicar_turno(e, [(1, 2), (0, 3)])
        self.assertEqual(e.contador, 0)
        self.assertEqual(e.tabuleiro[0][3], 2)
        chave = gerar_chave_estado(e.tabuleiro, -1)
        self.assertEqual(e.ocorrencias_estado[chave], 1)

    def test_retorno_aplicar_jogada_peca_original_e_capturas(self):
        t = criar_tabuleiro((2, 1, 1), (1, 2, -1))
        retorno = aplicar_jogada(t, [(2, 1), (0, 3)])
        self.assertEqual(retorno, (1, 1))
        self.assertEqual(t[0][3], 2)


class TestResultado(unittest.TestCase):
    def test_partida_em_andamento(self):
        self.assertIsNone(decidir_ganhador(estado_damas()))

    def test_preto_sem_pecas(self):
        e = EstadoJogo(criar_tabuleiro((5, 2, 1)), -1)
        self.assertEqual(decidir_ganhador(e), 1)

    def test_branco_sem_pecas(self):
        e = EstadoJogo(criar_tabuleiro((2, 3, -1)), 1)
        self.assertEqual(decidir_ganhador(e), -1)

    def test_jogador_com_pecas_mas_bloqueado(self):
        e = EstadoJogo(criar_tabuleiro((6, 1, -1),
                                       (7, 0, 1), (7, 2, 1)), -1)
        self.assertEqual(decidir_ganhador(e), 1)

    def test_empate_por_repeticao(self):
        e = estado_damas()
        e.registrar_estado()
        e.registrar_estado()
        self.assertEqual(decidir_ganhador(e), 0)

    def test_abaixo_limite_sem_progresso(self):
        self.assertEqual(LIMITE_SEM_PROGRESSO, 40)
        e = estado_damas(contador=39)
        self.assertIsNone(decidir_ganhador(e))

    def test_limite_sem_progresso_apos_turno(self):
        e = estado_damas(contador=39)
        aplicar_turno(e, [(7, 0), (6, 1)])
        self.assertEqual(e.contador, 40)
        self.assertEqual(decidir_ganhador(e), 0)

    def test_acima_limite_sem_progresso(self):
        self.assertEqual(decidir_ganhador(estado_damas(contador=41)), 0)

    def test_vitoria_tem_prioridade_sobre_empate(self):
        e = EstadoJogo(criar_tabuleiro((5, 2, 1)), -1, 40)
        e.registrar_estado()
        e.registrar_estado()
        self.assertEqual(decidir_ganhador(e), 1)

    def test_consulta_resultado_nao_modifica_estado(self):
        e = estado_damas(contador=4)
        antes = [linha.copy() for linha in e.tabuleiro]
        ocorrencias = e.ocorrencias_estado.copy()
        for _ in range(4):
            self.assertIsNone(decidir_ganhador(e))
        self.assertEqual(e.tabuleiro, antes)
        self.assertEqual(e.ocorrencias_estado, ocorrencias)
        self.assertEqual(e.contador, 4)
        self.assertEqual(e.jogador, 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
