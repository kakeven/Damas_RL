from copy import deepcopy
import motor as m
from agente import AgenteMinimax


def criar_estado(pecas, jogador=1):
    tabuleiro = [[0] * 8 for _ in range(8)]

    for linha, coluna, valor in pecas:
        tabuleiro[linha][coluna] = valor

    return m.EstadoJogo(tabuleiro, jogador)


# 1. Validar profundidade

for profundidade in (0, -1):
    try:
        AgenteMinimax(profundidade)
    except ValueError:
        pass
    else:
        raise AssertionError("Aceitou profundidade inválida")

print("1. Profundidade: OK")


# 2. Jogadas legais na posição inicial

for jogador in (1, -1):
    estado = m.EstadoJogo(m.criar_tabuleiro(), jogador)

    acao = AgenteMinimax(2).escolher_movimento(estado)

    assert acao in m.gerar_estados_sucessores(estado)

print("2. Jogadas legais: OK")


# 3. Vitória imediata

estado = criar_estado([
    (4, 3, 1),
    (3, 2, -1)
])

acao = AgenteMinimax(1).escolher_movimento(estado)

assert acao == ((4, 3), (2, 1))

m.aplicar_turno(estado, acao)

assert m.decidir_ganhador(estado) == 1

print("3. Vitória imediata: OK")


# 4. Evitar uma armadilha

estado = criar_estado([
    (4, 3, 1),
    (2, 1, -1)
])

acao = AgenteMinimax(2).escolher_movimento(estado)

assert acao == ((4, 3), (3, 4))

print("4. Evitar armadilha: OK")


# 5. Estados terminais

terminal_1 = criar_estado([(2, 1, -1)])
terminal_2 = criar_estado([(4, 3, 1)], -1)

empate = m.EstadoJogo(
    m.criar_tabuleiro(),
    1,
    m.LIMITE_SEM_PROGRESSO
)

for estado in (terminal_1, terminal_2, empate):
    assert m.decidir_ganhador(estado) is not None
    assert AgenteMinimax(2).escolher_movimento(estado) is None

print("5. Estados terminais: OK")


# 6. Preservação do estado original

estado = m.EstadoJogo(m.criar_tabuleiro(), 1)
original = deepcopy(estado.__dict__)

AgenteMinimax(3).escolher_movimento(estado)

assert estado.__dict__ == original

print("6. Estado original preservado: OK")


# 7. Perspectiva do jogador -1

estado = criar_estado([
    (3, 4, -1),
    (5, 6, 1)
], -1)

acao = AgenteMinimax(2).escolher_movimento(estado)

assert acao == ((3, 4), (4, 3))

print("7. Perspectiva do jogador -1: OK")


# 8. Todas as pontuações negativas

estado = criar_estado([
    (4, 3, 1),
    (0, 1, -1),
    (0, 5, -1)
])

sucessores = m.gerar_estados_sucessores(estado)

assert sucessores

pontuacoes = {
    acao: m.minimax(s, 0, 1)
    for acao, s in sucessores.items()
}

assert all(valor < 0 for valor in pontuacoes.values())

assert AgenteMinimax(1).escolher_movimento(estado) == max(
    pontuacoes,
    key=pontuacoes.get
)

print("8. Pontuações negativas: OK")

print("Todos os testes do AgenteMinimax passaram!")