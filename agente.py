import random
import motor as m

class AgenteAleatorio:
    def __init__(self,seed=None):
        self.gerador = random.Random(seed)
    
    def escolher_movimento(self,estado:m.EstadoJogo):
        opcoes = m.gerar_acoes_validas(estado.tabuleiro,estado.jogador)
        if opcoes:
            return self.gerador.choice(opcoes)
        return None