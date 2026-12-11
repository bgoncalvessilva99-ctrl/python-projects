# Jogo da Velha em Python

## Sobre o projeto

Projeto acadêmico desenvolvido durante a graduação em
Análise e Desenvolvimento de Sistemas (ADS), com o
objetivo de aplicar conceitos de lógica de programação,
matrizes, funções e estruturas de dados em Python.

O projeto consiste em um Jogo da Velha executado pelo
terminal, no qual o usuário disputa partidas contra
o computador.

## Tecnologias utilizadas

- Python
- PyCharm
- Biblioteca random
- Git e GitHub

## Funcionalidades

- Tabuleiro interativo 3x3.
- Partidas entre jogador e computador.
- Movimentos aleatórios do computador.
- Validação das entradas do usuário.
- Controle de posições disponíveis.
- Identificação de posições ocupadas.
- Verificação de vitória por linhas, colunas e diagonais.
- Identificação de empate.
- Tratamento de exceções.

## Regras do jogo

- O computador utiliza o símbolo X.
- O jogador utiliza o símbolo O.
- O computador inicia na posição central.
- O jogador escolhe uma posição entre 1 e 9.
- Vence quem completar uma linha, coluna ou diagonal.
- Caso todas as posições sejam preenchidas sem um
  vencedor, a partida termina empatada.

## Estrutura do projeto

| Arquivo | Responsabilidade |
|---|---|
| main.py | Lógica, funções e execução do jogo |
| README.md | Documentação do projeto |

## Demonstração

![Jogo da Velha em execução](demonstracao.png)

## Testes funcionais

- Inicialização correta do tabuleiro.
- Validação de entradas inválidas.
- Validação de posições ocupadas.
- Execução de movimentos válidos.
- Identificação de vitória do jogador.
- Identificação de vitória do computador.
- Identificação de empate.

Todos os cenários foram testados no PyCharm.

## Como executar

1. Baixe ou clone o repositório.
2. Acesse a pasta 02-jogo-da-velha.
3. Execute o comando:

```bash
python main.py
```

Não é necessário instalar bibliotecas externas.

## Conhecimentos aplicados

- Lógica de programação.
- Matrizes bidimensionais.
- Funções e parâmetros.
- Listas e tuplas.
- List comprehension.
- Expressões geradoras.
- Estruturas condicionais e de repetição.
- Tratamento de exceções.
- Validação de dados.
- Documentação de funções.

## Melhorias futuras

- Níveis de dificuldade.
- Sistema de pontuação.
- Histórico de partidas.
- Modo multiplayer local.
- Implementação do algoritmo Minimax.
- Interface gráfica.

## Autor

Bruno Gonçalves da Silva

Estudante de Análise e Desenvolvimento de Sistemas,
com foco em Business Intelligence e Análise de Dados.
