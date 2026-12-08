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


estado = criar_tabuleiro()
# mostrar_tabuleiro(estado)
print(validar_tabuleiro_inicial(estado))