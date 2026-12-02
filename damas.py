from colorama import init, Fore, Back, Style

global P1
global P2
global tabuleiro
global espaco

P1=(Fore.BLUE +'O' + Style.RESET_ALL)
P2=(Fore.YELLOW + 'O' + Style.RESET_ALL)
espaco='[ ]'
tabuleiro = [[' ' for _ in range(0,9)] for _ in range(0,9)]

def fazer_tabuleiro():
    
    for linha in range(0,8,1):
       
        for coluna in range(0,8,1):
            
            if linha<3: #azuis
                if ((linha+coluna)%2==1) :
                    tabuleiro[linha][coluna]=f'[{P1}]'
                else:
                    tabuleiro[linha][coluna]=espaco

            if linha==3 or linha==4: 
                 tabuleiro[linha][coluna]=espaco
            
            if linha>4: #amarelas
                if ((linha+coluna)%2==1) and linha>4:
                    tabuleiro[linha][coluna]=f'[{P2}]'
                else:
                    tabuleiro[linha][coluna]=espaco

def mostrar_tabuleiro():
    print("  0  1  2  3  4  5  6  7 ")
    for i,linha in enumerate(tabuleiro):
        if i<=7:
            print(f"{i}"+''.join(linha))   
        if i>7:
            print(''.join(linha))

def jogador1():
    PECA1=f'[{P1}]'
    PECA2=f'[{P2}]'
    pontos=0
    #escolher peça
    while True:
        print(f"Vez do Jogador 1 {PECA1}")
        linha_Peca=int(input('Digite a linha: '))
        coluna_Peca=int(input('Digite a coluna: '))
        

        if tabuleiro[linha_Peca][coluna_Peca] == PECA1:
            peca_S = tabuleiro[linha_Peca][coluna_Peca]   
            break
        else:
            print('Está vazio ou essa peça não é sua')    
            continue
        
    #colocar peça
        
    while True:
        print(f"Vez do Jogador 1 {PECA1}")
        print('escolha onde colocar a peca')
        linha_d=int(input('Digite a linha:'))
        coluna_d=int(input('Digite coluna: '))
        
        
        #apenas mexer
        if tabuleiro[linha_d][coluna_d] == espaco and linha_d== linha_Peca+1 and (coluna_d==coluna_Peca-1 or coluna_d== coluna_Peca+1) :
            tabuleiro[linha_d][coluna_d] = peca_S
            tabuleiro[linha_Peca][coluna_Peca]=espaco
            mostrar_tabuleiro()
            break

        #pegar uma peca a direita
        elif  tabuleiro[linha_d][coluna_d] == espaco and linha_d== linha_Peca+2 and (coluna_d==coluna_Peca-2 or coluna_d== coluna_Peca+2) and tabuleiro[linha_Peca+1][coluna_Peca+1] == PECA2 :
            tabuleiro[linha_d][coluna_d] = peca_S
            tabuleiro[linha_Peca][coluna_Peca]=espaco
            tabuleiro[linha_Peca+1][coluna_Peca+1]=espaco
            pontos+=1
            mostrar_tabuleiro()
            break

        #pegar uma peca a esquerda
        elif  tabuleiro[linha_d][coluna_d] == espaco and linha_d== linha_Peca+2 and (coluna_d==coluna_Peca-2 or coluna_d== coluna_Peca+2) and tabuleiro[linha_Peca+1][coluna_Peca-1] == PECA2 :
            tabuleiro[linha_d][coluna_d] = peca_S
            tabuleiro[linha_Peca][coluna_Peca]=espaco
            tabuleiro[linha_Peca+1][coluna_Peca-1]=espaco
            pontos+=1
            mostrar_tabuleiro()
            break

        else:
            print('digite um espaço correto\n')
            continue
    

def jogador2():
    
    PECA1=f'[{P1}]'
    PECA2=f'[{P2}]'
    pontos=0
    #escolher peça
    while True:
        print(f"Vez do Jogador 2 {PECA2}")
        linha_Peca=int(input('Digite a linha: '))
        coluna_Peca=int(input('Digite a coluna: '))
        

        if tabuleiro[linha_Peca][coluna_Peca] == PECA2:
            peca_S = tabuleiro[linha_Peca][coluna_Peca]   
            break
        else:
            print('Está vazio ou essa peça não é sua')    
            continue
        
    #colocar peça
        
    while True:
        print(f"Vez do Jogador 2 {PECA2}")
        print('escolha onde colocar a peca')
        linha_d=int(input('Digite a linha:'))
        coluna_d=int(input('Digite coluna: '))
        
        
        #apenas mexer
        if tabuleiro[linha_d][coluna_d] == espaco and linha_d== linha_Peca-1 and (coluna_d==coluna_Peca+1 or coluna_d== coluna_Peca-1) :
            tabuleiro[linha_d][coluna_d] = peca_S
            tabuleiro[linha_Peca][coluna_Peca]=espaco
            mostrar_tabuleiro()
            break

        #pegar uma peca a direita
        elif  tabuleiro[linha_d][coluna_d] == espaco and linha_d== linha_Peca-2 and (coluna_d==coluna_Peca-2 or coluna_d== coluna_Peca+2) and tabuleiro[linha_Peca-1][coluna_Peca+1] == PECA1 :
            tabuleiro[linha_d][coluna_d] = peca_S
            tabuleiro[linha_Peca][coluna_Peca]=espaco
            tabuleiro[linha_Peca-1][coluna_Peca+1]=espaco
            pontos+=1
            mostrar_tabuleiro()
            break

        #pegar uma peca a esquerda
        elif  tabuleiro[linha_d][coluna_d] == espaco and linha_d== linha_Peca-2 and (coluna_d==coluna_Peca-2 or coluna_d== coluna_Peca+2) and tabuleiro[linha_Peca-1][coluna_Peca-1] == PECA1 :
            tabuleiro[linha_d][coluna_d] = peca_S
            tabuleiro[linha_Peca][coluna_Peca]=espaco
            tabuleiro[linha_Peca-1][coluna_Peca-1]=espaco
            pontos+=1
            mostrar_tabuleiro()
            break

        else:
            print('digite um espaço correto\n')
            continue
    


fazer_tabuleiro()
mostrar_tabuleiro()
while True:
    jogador1()
    jogador2()