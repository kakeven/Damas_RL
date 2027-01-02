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
    

class AgenteMinimax:
    def __init__(self,profundidade: int):
        if profundidade<1:
            raise ValueError("profundidade deve ser maior que zero")
        
        self.profundidade = profundidade
    
    def escolher_movimento(self,estado:m.EstadoJogo):
        
        if m.decidir_ganhador(estado) is not None:
            return None
        
        
        sucessores = m.gerar_estados_sucessores(estado)
        
        melhor_acao = None
        melhor_valor = None
        
        for acao,estado_acao in sucessores.items():
            pontuacao_atual = m.minimax(estado_acao,self.profundidade-1,estado.jogador)
            if melhor_valor is None or pontuacao_atual > melhor_valor:
                melhor_valor = pontuacao_atual
                melhor_acao = acao
                
        return melhor_acao