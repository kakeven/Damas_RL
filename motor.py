def criar_tabuleiro():
    tabuleiro = [[0 for _ in range(0,8)] for _ in range(0,8)]
    pretas = -1
    brancas = 1
    
  
    #criar tabuleiro e modificar
    for linha in range(8):
        for coluna in range(8):
            if (linha+coluna)%2==1 and linha <3:
                tabuleiro[linha][coluna] = pretas
            elif (linha+coluna)%2==1 and linha> 4:
                tabuleiro[linha][coluna] = brancas

    return tabuleiro
    
 
def mostrar_tabuleiro(tabuleiro):
       #exibir somente tabuleiro
        for linha in tabuleiro:
            print(linha)
    
def validar_tabuleiro_inicial(tabuleiro):
    pecas_pretas = 0
    pecas_brancas = 0
    vazio = 0
       
    #i = linha | j = coluna    
    for i,linha in enumerate(tabuleiro):
        for j,peca in enumerate(linha):
            if peca == 1 and (i+j)%2==1:
                pecas_brancas+=1
            elif peca == -1 and (i+j)%2==1:
                pecas_pretas +=1
            elif peca ==0:
                vazio +=1
        print(pecas_brancas,pecas_pretas,vazio)
    
    valido = pecas_pretas == 12 and pecas_brancas==12 and vazio ==40
    return valido

def validar_tabuleiro(tabuleiro):
    pecas_pretas = 0
    pecas_brancas = 0
    dama_preta = 0
    dama_branca = 0
    
    if len(tabuleiro) != 8:
        return False
    #i = linha | j = coluna    
    for i,linha in enumerate(tabuleiro):
        for j,peca in enumerate(linha):
            if peca == 1 :
                pecas_brancas+=1
            elif peca == -1 :
                pecas_pretas +=1
            elif peca == 2:
                dama_branca+=1
            elif peca == -2:
                dama_preta +=1

            if (peca and (i+j)%2!=1) or peca not in [-2,-1,0,1,2]:
                return False
        if len(linha) != 8:
            return False
    if (pecas_brancas+dama_branca)>12 or (pecas_pretas+dama_preta)>12:
        return False
    return True

def localizar_pecas(tabuleiro,jogador):
    if jogador == 1:
        pecas_jogador = [1,2]
    elif jogador == -1:
        pecas_jogador = [-1,-2]
    else:
        return False

    posicoes = []
    for i,linha in enumerate(tabuleiro):
        for j,peca in enumerate(linha):
            if peca in pecas_jogador:    
                posicoes.append((i,j))

    return posicoes

def copiar_tabuleiro(tabuleiro):
    copia = []
    for linha in tabuleiro:
        copia.append(linha.copy())
    return copia
    




tabuleiro = criar_tabuleiro()



