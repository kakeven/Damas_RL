import copy


LIMITE_SEM_PROGRESSO = 40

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

def mover_peca(tabuleiro, origem, destino):
    l,c = origem
    peca = tabuleiro[l][c]
    tabuleiro[l][c] = 0
    
    l,c = destino
    tabuleiro[l][c] = peca

def promover_peca(tabuleiro, linha, coluna):
    peca = tabuleiro[linha][coluna]
    
    if linha == 0 and peca==1:
        tabuleiro[linha][coluna] = 2
    elif linha ==7 and peca ==-1 :
        tabuleiro[linha][coluna] = -2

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

def gerar_capturas_validas(tabuleiro, linha, coluna, jogador, capturadas = None):
    destinos = []
    direcao = -jogador
    frente = linha+direcao
    tras = linha - direcao
    direita = coluna + 1
    esquerda = coluna - 1
    
    if capturadas is None:
        capturadas = set()
    
    if posicao_valida(linha,coluna) is False:
            return []

    if tabuleiro[linha][coluna] != jogador:
            return []
    
    #diagonal superior direita
    if posicao_valida(frente+direcao,direita+1) and tabuleiro[frente][direita]*jogador<0 and  tabuleiro[frente+direcao][direita+1] == 0 and (frente,direita) not in capturadas:
        destinos.append(((frente+direcao,direita+1),(frente,direita)))
        
    #diagonal superior esquerda
    if posicao_valida(frente+direcao,esquerda-1) and tabuleiro[frente][esquerda]*jogador<0 and  tabuleiro[frente+direcao][esquerda-1] == 0 and (frente,esquerda) not in capturadas:
        destinos.append(((frente+direcao,esquerda-1),(frente,esquerda)))
        
    #diagonal inferior direita
    if posicao_valida(tras-direcao,direita+1) and tabuleiro[tras][direita]*jogador<0 and  tabuleiro[tras-direcao][direita+1] == 0 and (tras,direita) not in capturadas:
        destinos.append(((tras-direcao,direita+1),(tras,direita)))
        
    #diagonal inferior esquerda
    if posicao_valida(tras-direcao,esquerda-1) and tabuleiro[tras][esquerda]*jogador<0 and  tabuleiro[tras-direcao][esquerda-1] == 0 and (tras,esquerda) not in capturadas:
        destinos.append(((tras-direcao,esquerda-1),(tras,esquerda)))
        
    
    
    return destinos

def aplicar_jogada(tabuleiro, trajeto):
    
    tam = len(trajeto)
    peca_linha,peca_coluna = trajeto[0]
    fim_linha,fim_coluna = trajeto[-1] 
    valor_peca = tabuleiro[peca_linha][peca_coluna]
    
    capturadas = set()
    
    for i in range(tam-1):
        l_origem,c_origem = trajeto[i]
        l_destino,c_destino = trajeto[i+1]
        
        if l_origem > l_destino:
            avanco_linha = -1
        else:
            avanco_linha = 1
            
        if c_origem > c_destino:
            avanco_coluna = -1
        else: 
            avanco_coluna = 1
        
        l = l_origem + avanco_linha
        c = c_origem + avanco_coluna
        
        while (l,c) != trajeto[i+1]:
            
            if valor_peca*tabuleiro[l][c]<0:
                capturadas.add((l,c))
            
            
            
            l+=avanco_linha
            c+=avanco_coluna
        
        mover_peca(tabuleiro,trajeto[i],trajeto[i+1])
    
    
    for captura in capturadas:
        l,c = captura
        tabuleiro[l][c] = 0
        
    promover_peca(tabuleiro,fim_linha,fim_coluna)
    
    return valor_peca,len(capturadas)
      
def gerar_capturas_multiplas(tabuleiro, linha, coluna, jogador, trajeto = None,capturadas = None):
    caminhos = []
    copias_tabuleiro = []
    if capturadas is None:
            capturadas = set()
    
    if 2 == abs(tabuleiro[linha][coluna]):
        movimentos = gerar_capturas_dama(tabuleiro,linha,coluna,capturadas)
    else:
        movimentos = gerar_capturas_validas(tabuleiro,linha,coluna,jogador,capturadas)
    
    qtd_mov = len(movimentos)
    resultados = []
    if trajeto is None:
        trajeto = [(linha, coluna)]

    if not movimentos:
        if len(trajeto) > 1:
            return [trajeto]
        return []
        
    
    
    for i in range(qtd_mov):
        destino,adversario = movimentos[i]
        
        caminhos.append(trajeto + [destino])
        copias_tabuleiro.append(copiar_tabuleiro(tabuleiro))
        
    
    for i,caminho in enumerate(caminhos):
        destino, adversario = movimentos[i]
        novas_capturas = capturadas.copy()
        novas_capturas.add(adversario)
        l,c = destino
        mover_peca(copias_tabuleiro[i],(linha,coluna),(l,c)) #aplico a jogado  e em seguida gero novamente os caminhos
        resultado = gerar_capturas_multiplas(copias_tabuleiro[i],l,c,jogador,trajeto=caminho,capturadas=novas_capturas)
        resultados.extend(resultado)
    return resultados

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

def gerar_movimentos_dama(tabuleiro, linha, coluna):
    diagonais = [(-1, -1), (-1, 1), (1, -1), (1, 1)]
    movimentos = []
    for diagonal in diagonais:
        l,c = diagonal
        
        linha_atual = linha
        coluna_atual = coluna
        
        linha_atual += l
        coluna_atual += c
        
        print(diagonal)
        while posicao_valida(linha_atual,coluna_atual):
            if tabuleiro[linha_atual][coluna_atual] != 0:
                break
            
            movimentos.append((linha_atual,coluna_atual))
            
            linha_atual +=l
            coluna_atual +=c
        
    return movimentos

def gerar_acoes_validas(tabuleiro, jogador):
    pecas_origem = localizar_pecas(tabuleiro,jogador)
    capturas = []
    movimentos = []
    if not pecas_origem:
        pecas_origem = []
    
    for linha,coluna in pecas_origem:
        origem = (linha,coluna)
        capturas.extend(gerar_capturas_multiplas(tabuleiro,linha,coluna,jogador))
        if abs(tabuleiro[linha][coluna]) == 2:
            destinos = gerar_movimentos_dama(tabuleiro,linha,coluna)
        else:
            destinos= gerar_movimentos_validos(tabuleiro,linha,coluna,jogador)

        for destino in destinos:
            movimentos.append([origem,destino])

    if capturas:
        capturas = filtrar_capturas_maximas(capturas)
        return capturas
    
    return movimentos
            
def gerar_capturas_dama(tabuleiro, linha, coluna,capturadas=None):
    diagonais = [(-1, -1), (-1, 1), (1, -1), (1, 1)]
    capturas = []
    
    if capturadas is None:
        capturadas = set()
    peca = tabuleiro[linha][coluna]
    
    
    for diagonal in diagonais:
        passou = False
        
        l,c = diagonal
        
        linha_atual = linha
        coluna_atual = coluna
        
        linha_atual += l
        coluna_atual += c
        

        while posicao_valida(linha_atual,coluna_atual):
            
            if (linha_atual,coluna_atual) in capturadas:
                break
            
            if peca*tabuleiro[linha_atual][coluna_atual]> 0:
                break
            
            if peca*tabuleiro[linha_atual][coluna_atual] < 0:
                peca_adv = (linha_atual,coluna_atual)
                if passou is True:
                    break
                
                passou = True
                linha_atual +=l
                coluna_atual +=c
                continue
            
           
            if passou and tabuleiro[linha_atual][coluna_atual] == 0:
                capturas.append(((linha_atual,coluna_atual),peca_adv))
            linha_atual +=l
            coluna_atual +=c
        
    return capturas


class EstadoJogo():
    def __init__(self, tabuleiro:list,jogador:int,contador:int = 0):
        self.tabuleiro = copiar_tabuleiro(tabuleiro)
        self.jogador = jogador
        self.ocorrencias_estado:dict  = {}
        self.contador = contador
        
        self.registrar_estado()

    def alternar_turno(self):
        self.jogador *= -1
    
    def registrar_estado(self):
        chave = gerar_chave_estado(self.tabuleiro,self.jogador)
        if chave in self.ocorrencias_estado:
            self.ocorrencias_estado[chave] += 1
        else: 
            self.ocorrencias_estado[chave] = 1
            
    def copiar_estado(self):
        estado = EstadoJogo(self.tabuleiro,self.jogador)
        estado.ocorrencias_estado = self.ocorrencias_estado.copy()
        estado.contador = self.contador
        return estado
    
   
def verificar_repeticao(estado: EstadoJogo):
    chave = gerar_chave_estado(estado.tabuleiro,estado.jogador)
    repeticao = estado.ocorrencias_estado.get(chave,0)
    if repeticao >=3:
        return True
    else:
        return False
    
def decidir_ganhador(estado:EstadoJogo):
    if not gerar_acoes_validas(estado.tabuleiro,estado.jogador):
        return estado.jogador * -1
    elif verificar_repeticao(estado) or estado.contador >= LIMITE_SEM_PROGRESSO:
        return 0 
    else:
        return None
    
def aplicar_turno(estado: EstadoJogo, trajeto):
    peca,qtd_captura=aplicar_jogada(estado.tabuleiro,trajeto)
    
    if abs(peca) == 2 and qtd_captura==0:
        estado.contador +=1
    else:
        estado.contador = 0
    
    estado.alternar_turno()
    estado.registrar_estado()

def gerar_estados_sucessores(estado: EstadoJogo):
    if decidir_ganhador(estado) is not None:
       return {}
    
    sucessores = {}
    acoes = gerar_acoes_validas(estado.tabuleiro,estado.jogador)
    
    
    for acao in acoes:
        copia = copy.deepcopy(estado)
        aplicar_turno(copia,acao)
        acao = tuple(acao)
        
        sucessores[acao] = copia
    
    return sucessores

def analisar_estado(estado:EstadoJogo, jogador: int):
    tabuleiro = estado.tabuleiro
    peso_dama = 3
    peso_acao = 0.1
    pecas = 0
    damas = 0
    adversario = jogador*-1
    
    for linha in tabuleiro:
        pecas+= linha.count(jogador)-linha.count(adversario)
        damas += linha.count(jogador*2) - linha.count(adversario*2)


    damas = damas*peso_dama
    
    acoes = len(gerar_acoes_validas(estado.tabuleiro,jogador)) - len(gerar_acoes_validas(estado.tabuleiro,adversario))
    acoes = acoes *peso_acao
    
    total = pecas+damas+acoes
    
    return total
    

def minimax(estado: EstadoJogo, profundidade: int, jogador_agente: int):
    lista = []
    vitoria = 1000
    derrota = -1000
    
    resultado = decidir_ganhador(estado)
    
    if resultado == jogador_agente:
        return vitoria
    elif resultado == jogador_agente*-1:
        return derrota
    elif resultado == 0:
        return 0
    
    if profundidade == 0:
        return analisar_estado(estado, jogador_agente)
    
    acoes = gerar_estados_sucessores(estado)
    
    for acao in acoes.values():
        lista.append(minimax(acao,profundidade-1,jogador_agente))
    
    if estado.jogador == jogador_agente:
        return max(lista)
    else: 
        return min(lista)
    
from copy import deepcopy

tabuleiro = [[0] * 8 for _ in range(8)]
tabuleiro[2][1] = 1
tabuleiro[0][3] = -1

estado = EstadoJogo(tabuleiro, 1)

# Limite de profundidade
assert minimax(estado, 0, 1) == analisar_estado(estado, 1)

# Preservação do estado original
original = deepcopy(estado.__dict__)

minimax(estado, 4, 1)

assert estado.__dict__ == original

# Empate
estado.contador = LIMITE_SEM_PROGRESSO

assert minimax(estado, 3, 1) == 0
assert minimax(estado, 3, -1) == 0

# Estado terminal na profundidade zero
tabuleiro = [[0] * 8 for _ in range(8)]
tabuleiro[0][3] = -1

estado = EstadoJogo(tabuleiro, 1)

assert minimax(estado, 0, 1) == -1000
assert minimax(estado, 0, -1) == 1000

print("Todos os testes passaram!")