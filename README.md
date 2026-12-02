# Agente inteligente para jogo de damas

## 1. Objetivo

Desenvolver um agente capaz de aprender a jogar damas por meio de aprendizado por reforço (Reinforcement Learning — RL), utilizando partidas simuladas para melhorar progressivamente sua capacidade de tomada de decisão.

O foco é implementar os algoritmos de aprendizado e tomada de decisão, evitando depender excessivamente de bibliotecas prontas.

## 2. Tecnologias

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem principal |
| NumPy | Operações matriciais e numéricas |
| Colorama | Visualização no terminal |
| Matplotlib | Gráficos de desempenho |
| Pytest | Testes automatizados |
| JSON / NumPy | Persistência do aprendizado |
| Git | Versionamento |

## 3. Escopo funcional

### Motor do jogo

- [ ] Tabuleiro 8×8.
- [ ] Movimentação e validação de peças.
- [ ] Captura obrigatória e consecutiva.
- [ ] Promoção para dama.
- [ ] Condições de vitória e empate.
- [ ] Listagem de jogadas válidas.

### Agentes adversários

- [ ] Agente aleatório.
- [ ] Algoritmo Minimax.
- [ ] Poda alfa-beta.

### Aprendizado por reforço

- [ ] Representação dos estados.
- [ ] Definição das ações.
- [ ] Sistema de recompensas.
- [ ] Implementação do TD Learning.
- [ ] Treinamento automatizado.
- [ ] Salvamento e carregamento do aprendizado.

### Avaliação

- [ ] Comparação entre agentes.
- [ ] Taxas de vitória, derrota e empate.
- [ ] Gráfico de evolução do aprendizado.
- [ ] Tempo médio de decisão.
- [ ] Documentação dos resultados.

## 4. Arquitetura do sistema

```mermaid
flowchart TD
    A[Motor de damas] <--> B[Agente aleatório]
    A <--> C[Agente Minimax]
    A <--> D[Agente RL]
    B --> E[Simulador de partidas]
    C --> E
    D --> E
    E --> F[Avaliação de desempenho]
```

| Componente | Responsabilidade |
|---|---|
| Motor de damas | Gerenciar tabuleiro, regras, estados e ações válidas. |
| Agente aleatório | Selecionar jogadas válidas aleatoriamente. |
| Agente Minimax | Selecionar jogadas por busca em árvore com poda alfa-beta. |
| Agente RL | Aprender a avaliar posições e selecionar jogadas. |
| Simulador | Automatizar partidas de treinamento e avaliação. |
| Avaliação | Calcular métricas e gerar gráficos de desempenho. |

## 5. Cronograma estimado

| Etapa | Prazo |
|---|---:|
| Motor do jogo | 3 dias |
| Testes e correções | 2 dias |
| Agente aleatório | 1 dia |
| Minimax e poda alfa-beta | 3 dias |
| Aprendizado por reforço | 7 dias |
| Treinamento e avaliação | 3 dias |
| Documentação | 1 dia |
| **Total** | **20 dias** |

## 6. Fora do escopo

- Interface gráfica.
- Aplicativo web ou mobile.
- Multiplayer online.
- Banco de dados externo.
- Hospedagem.
- Redes neurais profundas.
- Integração com outros jogos.
- Utilização de LLMs.

## 7. Critérios de conclusão

| Critério | Meta |
|---|---|
| Motor do jogo | Todas as regras da variante escolhida funcionando. |
| Autonomia | Agentes jogando partidas completas sem intervenção humana. |
| Aprendizado | Persistência dos parâmetros aprendidos. |
| Avaliação | 1.000 partidas de teste contra cada adversário. |
| Desempenho | Superar consistentemente o agente aleatório. |
| Evolução | Demonstrar melhoria em relação ao agente não treinado. |
| Documentação | README com arquitetura, algoritmos e resultados. |

Vencer o Minimax não será uma exigência para concluir o projeto.

## 8. Conhecimentos desenvolvidos

| Área | Intensidade estimada (1–5) |
|---|---:|
| Algoritmos e lógica | 5 |
| Inteligência artificial | 5 |
| Estruturas de dados | 5 |
| Engenharia de software | 4 |
| Matemática computacional | 4 |
| Probabilidade e estatística | 4 |
| Tratamento de dados | 1 |

## 9. Limites técnicos e decisões iniciais

- Variante: damas brasileiras (8×8), adotada provisoriamente.
- Método de aprendizado: TD Learning.
- Prazo estimado: 20 dias.
- O TD Learning utilizará uma função de avaliação parametrizada, evitando armazenar individualmente todas as configurações possíveis do tabuleiro.

> **Regra principal:** nenhuma funcionalidade nova será adicionada antes da conclusão deste escopo. Ideias adicionais ficam reservadas para uma versão 2.
