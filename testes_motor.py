from motor import gerar_capturas_multiplas,filtrar_capturas_maximas,copiar_tabuleiro,gerar_acoes_validas

def testar_capturas_multiplas():
    tabuleiro = [[0] * 8 for _ in range(8)]
    tabuleiro[5][2] = 1

    # 1. Nenhuma captura
    assert gerar_capturas_multiplas(tabuleiro, 5, 2, 1) == []

    # 2. Captura simples
    tabuleiro[4][3] = -1
    assert gerar_capturas_multiplas(tabuleiro, 5, 2, 1) == [
        [(5, 2), (3, 4)]
    ]

    # 3. Captura dupla
    tabuleiro[2][5] = -1
    assert gerar_capturas_multiplas(tabuleiro, 5, 2, 1) == [
        [(5, 2), (3, 4), (1, 6)]
    ]

    # 4. Ramificações
    tabuleiro[4][1] = -1
    original = copiar_tabuleiro(tabuleiro)

    caminhos = gerar_capturas_multiplas(tabuleiro, 5, 2, 1)

    assert sorted(caminhos) == sorted([
        [(5, 2), (3, 4), (1, 6)],
        [(5, 2), (3, 0)]
    ])

    # 5. Preservação do tabuleiro
    assert tabuleiro == original

    # 6. Mudança de direção
    tabuleiro = [[0] * 8 for _ in range(8)]
    tabuleiro[5][2] = 1
    tabuleiro[4][3] = -1
    tabuleiro[4][5] = -1

    assert gerar_capturas_multiplas(tabuleiro, 5, 2, 1) == [
        [(5, 2), (3, 4), (5, 6)]
    ]

    print("Capturas múltiplas: 6/6 testes aprovados!")


def testar_filtrar_capturas_maximas():
    a = [(5, 2), (3, 4)]
    b = [(5, 2), (3, 4), (1, 6)]
    c = [(6, 1), (4, 3), (2, 5)]

    # Lista vazia
    assert filtrar_capturas_maximas([]) == []

    # Caminho único
    assert filtrar_capturas_maximas([a]) == [a]

    # Caminho majoritário
    assert filtrar_capturas_maximas([a, b]) == [b]

    # Empate
    assert filtrar_capturas_maximas([a, b, c]) == [b, c]

    # Independência da ordem
    assert filtrar_capturas_maximas([b, a]) == [b]

    print("Captura majoritária: 5/5 testes aprovados!")

testar_capturas_multiplas()
testar_filtrar_capturas_maximas()


tabuleiro = [[0] * 8 for _ in range(8)]

# 1. Jogador sem peças
assert gerar_acoes_validas(tabuleiro, 1) == []

# 2. Jogador com movimentos simples
tabuleiro[5][2] = 1

assert sorted(gerar_acoes_validas(tabuleiro, 1)) == sorted([
    [(5, 2), (4, 1)],
    [(5, 2), (4, 3)]
])

# 3. Jogador com uma peça sem movimentos
tabuleiro[4][1] = 1
tabuleiro[4][3] = 1
tabuleiro[3][0] = 1
tabuleiro[3][2] = 1
tabuleiro[3][4] = 1

assert gerar_acoes_validas(tabuleiro, -1) == []

print("Todos os testes passaram!")

tabuleiro = [[0] * 8 for _ in range(8)]
tabuleiro[6][1] = -1
tabuleiro[7][0] = 1
tabuleiro[7][2] = 1

assert gerar_acoes_validas(tabuleiro, -1) == []