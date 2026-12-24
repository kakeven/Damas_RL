import agente as a
import motor as m

tabuleiro = m.criar_tabuleiro()
jogador = 1


agente = a.AgenteAleatorio(42)
contagem = {}
estado = m.EstadoJogo(tabuleiro,jogador)

agente_2 = a.AgenteAleatorio(42)
contagem_2 = {}


contador =0
for i in range(1000):
    opc_1 = agente.escolher_movimento(estado)
    opc_2 = agente_2.escolher_movimento(estado)
    
    if opc_1==opc_2:
        contador+=1

print(contador)
def testar(vezes,agente,contagem,estado):
    for i in range(vezes):
        opc = agente.escolher_movimento(estado)
        if opc is not None:
            opc_tupla = tuple(opc)
        if contagem.get(opc_tupla,0) == 0:
            contagem[opc_tupla] = 1
        else:
            contagem[opc_tupla] +=1
        
    for a,b in contagem.items():
        print(a,b)
    print("Fim")

tabuleiro_vazio = [[0 for _ in range(8)] for _ in range(8)]

estado_vazio = m.EstadoJogo(tabuleiro_vazio, 1)

print(agente.escolher_movimento(estado_vazio))
