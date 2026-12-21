# Damas RL

Projeto de estudo e desenvolvimento de um agente inteligente para **damas brasileiras (8×8)**, utilizando Python, busca em árvores e aprendizado por reforço.

O objetivo é construir o motor do jogo e os agentes desde os fundamentos, compreendendo os algoritmos, as estruturas de dados e as decisões de engenharia envolvidas. O agente final aprenderá a avaliar posições por meio de **TD(0) com aproximação linear**.

> **Status:** motor de regras em desenvolvimento. A etapa de inteligência artificial ainda não foi iniciada.

## Estado atual

Progresso em 21/12/2026: 6 de 41 sessões concluídas; sessão 07 em andamento.

### Motor do jogo

- [x] Tabuleiro 8×8 com representação numérica.
- [x] Validação estrutural e localização de peças.
- [x] Representação do estado, alternância de turnos, histórico e cópias independentes.
- [x] Movimentação simples de peças comuns e damas.
- [x] Capturas de peças comuns e damas.
- [x] Busca em profundidade (DFS) para sequências de captura.
- [x] Seleção de capturas majoritárias.
- [x] Registro das peças capturadas por ramo, mantendo-as no tabuleiro durante a busca.
- [x] Função de promoção de peças.
- [x] Geração de ações válidas para peças comuns.
- [ ] Aplicação de jogadas completas, com remoção das capturadas e promoção ao final.
- [ ] Integração dos movimentos simples de damas à geração global de ações.
- [ ] Detecção de vitória, empate e estados terminais.
- [ ] Validação de regressão do motor completo.

### Agentes e aprendizado

- [ ] Agente aleatório.
- [ ] Função de avaliação heurística.
- [ ] Minimax e poda alfa-beta.
- [ ] Modelagem do ambiente de aprendizado e das recompensas.
- [ ] Agente TD(0) com função de avaliação linear.
- [ ] Simulação e treinamento contra adversários de referência.
- [ ] Persistência dos pesos, avaliação experimental e análise dos resultados.

## Representação do jogo

O tabuleiro é uma matriz de inteiros. As linhas e colunas são indexadas de 0 a 7.

| Valor | Significado |
|---:|---|
| 0 | Casa vazia |
| 1 | Peça comum do jogador 1 |
| -1 | Peça comum do jogador -1 |
| 2 | Dama do jogador 1 |
| -2 | Dama do jogador -1 |

O jogador 1 avança em direção à linha 0; o jogador -1, à linha 7. Uma ação é representada pelo trajeto completo, incluindo origem e destinos consecutivos:

```python
[(5, 2), (3, 4), (1, 6)]
```

Os geradores de capturas individuais retornam pares no formato `(destino, coordenada_do_adversario)`. A DFS utiliza essas informações para explorar os caminhos possíveis.

### Regras e busca de capturas

A captura é obrigatória e, quando houver alternativas, devem ser escolhidas as sequências com o maior número de peças capturadas.

A DFS explora cada possibilidade recursivamente, utilizando uma cópia independente do tabuleiro e um conjunto de coordenadas já capturadas por ramo. As peças capturadas permanecem como obstáculos até o fim da jogada, conforme a regra brasileira.

A busca retorna somente os trajetos válidos completos; a execução definitiva da jogada, incluindo remoção de peças e promoção, está em desenvolvimento.

## Arquitetura planejada

```mermaid
flowchart TD
    A[Motor de damas] --> B[Agente aleatório]
    A --> C[Agente Minimax]
    A --> D[Agente TD]
    B --> E[Simulador de partidas]
    C --> E
    D --> E
    E --> F[Avaliação de desempenho]
```

| Componente | Responsabilidade | Estado |
|---|---|---|
| Motor | Gerenciar regras, estados e ações válidas | Em desenvolvimento |
| Agente aleatório | Sortear ações legais | Planejado |
| Minimax | Avaliar estados futuros com busca e poda alfa-beta | Planejado |
| Agente TD | Aprender pesos de uma avaliação linear | Planejado |
| Simulador | Automatizar partidas e treinamento | Planejado |
| Avaliação | Comparar agentes, métricas e evolução | Planejado |

A aproximação linear utilizará características do estado, como material e mobilidade, em uma função de valor parametrizada por pesos. O TD(0) atualizará esses pesos a partir das transições e recompensas, sem armazenar uma tabela de todas as posições possíveis.

## Tecnologias

| Tecnologia | Finalidade | Estado |
|---|---|---|
| Python | Implementação do motor e dos algoritmos | Em uso |
| unittest | Testes unitários e de regressão | Em uso |
| Git | Versionamento | Em uso |
| NumPy | Operações numéricas e vetores de características | Planejado |
| Matplotlib | Gráficos de desempenho | Planejado |
| JSON / NumPy | Persistência dos parâmetros | Planejado |

## Testes

A suíte atual reúne **49 testes unitários e de regressão**, cobrindo promoção, movimentação, capturas, DFS, isolamento dos estados, captura majoritária e ações de peças comuns.

Os 49 testes foram aprovados na execução local relatada até 21/12/2026. Esse resultado se refere às funcionalidades já implementadas e não representa uma validação de todas as regras do motor.

Para executar a suíte, no diretório de `motor.py`:

```bash
python testes_motor.py
```

Ou, com Python unittest:

```bash
python -m unittest -v testes_motor
```

## Roadmap de desenvolvimento

O projeto segue 41 sessões de aproximadamente 90 minutos (61h30 planejadas), que podem ser distribuídas em mais dias conforme a complexidade dos exercícios.

| Sessões | Etapa | Entrega |
|---|---|---|
| 01–08 | Regras e estruturas de dados | Motor testado |
| 09–15 | IA clássica e busca | Agentes aleatório e Minimax |
| 16–21 | Fundamentos de RL | Estados, políticas e recompensas |
| 22–30 | TD Learning | Agente linear treinável |
| 31–37 | Treinamento | Experimentos reproduzíveis |
| 38–41 | Avaliação | Métricas, gráficos e documentação |

## Critérios de conclusão

- Motor capaz de executar partidas completas de damas brasileiras.
- Agentes autônomos, com ações sempre legais.
- Persistência e carregamento dos parâmetros aprendidos.
- Avaliação separada do treinamento, com 1.000 partidas por adversário, lados equilibrados e sementes registradas.
- Comparação de desempenho contra o agente aleatório, Minimax e uma versão não treinada do agente TD.
- Análise de taxa de vitória, empate, derrota, tempo de decisão e evolução do aprendizado.

Superar o agente aleatório e demonstrar evolução são objetivos experimentais, não resultados já obtidos. Vencer o Minimax não é condição para concluir o projeto.

## Fora do escopo da versão 1

- Interface gráfica, aplicações web ou mobile e multiplayer online.
- Hospedagem e banco de dados externo.
- Redes neurais profundas e LLMs.
- Self-play (reservado para uma versão posterior).

## Autoria e metodologia

Desenvolvimento do motor e estudo dos algoritmos: **Kauã Keven da Silva Benicio**.

O ChatGPT atua como mentor técnico, oferecendo explicações, questionamentos, revisão de código e auxílio na depuração. Os casos de teste automatizados e a padronização da suíte atual foram elaborados pelo ChatGPT; Kauã integrou os testes ao projeto e informou os resultados das execuções locais.

O projeto prioriza a aprendizagem de fundamentos, a implementação progressiva, a corretude das regras e a validação experimental.

## Referência de regras

- [Regras oficiais de jogo de damas — Confederação Brasileira de Jogo de Damas](https://midiasstoragesec.blob.core.windows.net/001/2019/04/cbjd-regras-damas-010113.pdf)
