from tabuleiro import tabuleiro_capturas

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
        print(" ".join(f"[{peca:2}]" for peca in linha))
        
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
    
def gerar_chave_estado(tabuleiro, jogador):
    posicoes = []
    for linha in tabuleiro:
        posicoes.append(tuple(linha))
    return (jogador,tuple(posicoes))

def posicao_valida(linha, coluna):
    return 0 <= linha < 8 and 0 <= coluna < 8

def gerar_movimentos_validos(tabuleiro, linha, coluna, jogador):
    movimentos = []
    direcao = -jogador
    movimento_vertical = linha+direcao
    direita = coluna +1
    esquerda = coluna -1
    if posicao_valida(linha,coluna) is False:
        return []
    
    if tabuleiro[linha][coluna] != jogador:
        return []
    
    if posicao_valida(movimento_vertical,direita) and tabuleiro[movimento_vertical][direita] == 0:
        movimentos.append((movimento_vertical,direita))
    
    if posicao_valida(movimento_vertical,esquerda) and tabuleiro[movimento_vertical][esquerda] == 0 :
        movimentos.append((movimento_vertical,esquerda))
    
    return movimentos

def gerar_capturas_validas(tabuleiro, linha, coluna, jogador):
    destinos = []
    direcao = -jogador
    frente = linha+direcao
    tras = linha - direcao
    direita = coluna + 1
    esquerda = coluna - 1
    
    if posicao_valida(linha,coluna) is False:
            return []

    if tabuleiro[linha][coluna] != jogador:
            return []
    
    #diagonal superior direita
    if posicao_valida(frente+direcao,direita+1) and tabuleiro[frente][direita]*jogador<0 and  tabuleiro[frente+direcao][direita+1] == 0:
        destinos.append((frente+direcao,direita+1))
    
    #diagonal superior esquerda
    if posicao_valida(frente+direcao,esquerda-1) and tabuleiro[frente][esquerda]*jogador<0 and  tabuleiro[frente+direcao][esquerda-1] == 0:
        destinos.append((frente+direcao,esquerda-1))
    
    #diagonal inferior direita
    if posicao_valida(tras-direcao,direita+1) and tabuleiro[tras][direita]*jogador<0 and  tabuleiro[tras-direcao][direita+1] == 0:
        destinos.append((tras-direcao,direita+1))
    
    #diagonal inferior esquerda
    if posicao_valida(tras-direcao,esquerda-1) and tabuleiro[tras][esquerda]*jogador<0 and  tabuleiro[tras-direcao][esquerda-1] == 0:
            destinos.append((tras-direcao,esquerda-1))
    
    
    
    return destinos

def aplicar_jogada(tabuleiro, origem, destino):
    linha_origem,coluna_origem = origem
    linha_destino,coluna_destino = destino
    
    peca = tabuleiro[linha_origem][coluna_origem]
    
    linha_capturada = (linha_origem + linha_destino) // 2
    coluna_capturada = (coluna_origem + coluna_destino) // 2
    if abs(linha_destino - linha_origem) == 2:
        tabuleiro[linha_capturada][coluna_capturada] = 0
    
    tabuleiro[linha_origem][coluna_origem] = 0
    
    tabuleiro[linha_destino][coluna_destino] = peca
    
def gerar_capturas_multiplas(tabuleiro, linha, coluna, jogador, trajeto = None):
    caminhos = []
    copias_tabuleiro = []
    movimentos = gerar_capturas_validas(tabuleiro,linha,coluna,jogador)
    qtd_mov = len(movimentos)
    resultados = []
    if trajeto is None:
        trajeto = [(linha, coluna)]

    if not movimentos:
        if len(trajeto) > 1:
            return [trajeto]
        return []
        
    
    
    for i in range(qtd_mov):
        caminhos.append(trajeto + [movimentos[i]])
        copias_tabuleiro.append(copiar_tabuleiro(tabuleiro))
        
    
    for i,caminho in enumerate(caminhos):
        
        l,c = caminho[-1]
        aplicar_jogada(copias_tabuleiro[i],(linha,coluna),(l,c)) #aplico a jogado  e em seguida gero novamente os caminhos
        resultado = gerar_capturas_multiplas(copias_tabuleiro[i],l,c,jogador,trajeto=caminho)
        resultados.extend(resultado)
    return resultados

resultados = gerar_capturas_multiplas

def filtrar_capturas_maximas(caminhos):
    maiores = []
    tamanho = 0
    for caminho in caminhos:
        if len(caminho)>tamanho:
            maiores = []
            tamanho = len(caminho)
            maiores.append(caminho)
        elif len(caminho)==tamanho:
            maiores.append(caminho)
            
    return maiores

def gerar_acoes_validas(tabuleiro, jogador):
    pecas_origem = localizar_pecas(tabuleiro,jogador)
    capturas = []
    movimentos = []
    if not pecas_origem:
        pecas_origem = []
    
    for linha,coluna in pecas_origem:
        origem = (linha,coluna)
        capturas.extend(gerar_capturas_multiplas(tabuleiro,linha,coluna,jogador))
        destinos= gerar_movimentos_validos(tabuleiro,linha,coluna,jogador)

        for destino in destinos:
            movimentos.append([origem,destino])

    if capturas:
        capturas = filtrar_capturas_maximas(capturas)
        return capturas
    
    print(f"capturas: {capturas}")
    print(f"movimentos: {movimentos}")
    
    return movimentos
    
    
    
    
    
tabuleiro = criar_tabuleiro()
jogador_1 = 1
jogador_2 = -1


class EstadoJogo():
    def __init__(self, tabuleiro:list,jogador:int,contador:int = 0):
        self.tabuleiro = copiar_tabuleiro(tabuleiro)
        self.jogador = jogador
        self.historico:dict  = {}
        self.contador = contador

    def alternar_turno(self):
        self.jogador *= -1
    
    def registrar_estado(self):
        chave = gerar_chave_estado(self.tabuleiro,self.jogador)
        if chave in self.historico:
            self.historico[chave] += 1
        else: 
            self.historico[chave] = 1
            
    def copiar_estado(self):
        estado = EstadoJogo(self.tabuleiro,self.jogador)
        estado.historico = self.historico.copy()
        estado.contador = self.contador
        return estado
    
   

