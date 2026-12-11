from random import randrange

def display_board(board):
    """Exibe o tabuleiro atual no formato exato solicitado."""
    print("+-------+-------+-------+")
    for row in range(3):
        print("|       |       |       |")
        print(f"|   {board[row][0]}   |   {board[row][1]}   |   {board[row][2]}   |")
        print("|       |       |       |")
        print("+-------+-------+-------+")

def enter_move(board):
    """Aceita o movimento do usuário, valida a entrada e atualiza o tabuleiro."""
    while True:
        try:
            move = int(input("Digite seu movimento: "))
            if move < 1 or move > 9:
                print("Número inválido. Digite um número entre 1 e 9.")
                continue

            # Mapeia o número de 1 a 9 para as coordenadas [linha][coluna]
            row = (move - 1) // 3
            col = (move - 1) % 3

            # Verifica se o quadrado está livre (não contém 'X' nem 'O')
            if isinstance(board[row][col], int):
                board[row][col] = 'O'
                break
            else:
                print("Este campo já está ocupado. Escolha outro.")
        except ValueError:
            print("Entrada inválida. Por favor, insira um número inteiro.")

def make_list_of_free_fields(board):
    """Varre o tabuleiro e retorna uma lista de tuplas (linha, coluna) com os campos livres."""
    free_fields = []
    for row in range(3):
        for col in range(3):
            if isinstance(board[row][col], int):
                free_fields.append((row, col))
    return free_fields

def victory_for(board, sign):
    """Verifica se o sinal ('X' ou 'O') venceu o jogo."""
    # Verifica linhas e colunas
    for i in range(3):
        if all(board[i][j] == sign for j in range(3)) or all(board[j][i] == sign for j in range(3)):
            return True

    # Verifica diagonais
    if all(board[i][i] == sign for i in range(3)) or all(board[i][2 - i] == sign for i in range(3)):
        return True

    return False

def draw_move(board):
    """O computador faz um movimento aleatório nos quadrados livres disponíveis."""
    free_fields = make_list_of_free_fields(board)
    if free_fields:
        # Escolhe aleatoriamente um dos quadrados livres
        index = randrange(len(free_fields))
        row, col = free_fields[index]
        board[row][col] = 'X'

# Inicialização do Tabuleiro (números de 1 a 9)
board = [[3 * j + i + 1 for i in range(3)] for j in range(3)]

# O computador coloca o primeiro 'X' no meio do quadro (posição 5 -> linha 1, coluna 1)
board[1][1] = 'X'

# Loop principal do jogo
human_turn = True  # Define de quem é a vez (computador já jogou o primeiro)

while True:
    display_board(board)

    if human_turn:
        enter_move(board)
        if victory_for(board, 'O'):
            display_board(board)
            print("Você ganhou!")
            break
        human_turn = False
    else:
        draw_move(board)
        if victory_for(board, 'X'):
            display_board(board)
            print("O computador ganhou!")
            break
        human_turn = True

    # Verifica se houve empate (nenhum campo livre restante)
    if not make_list_of_free_fields(board):
        display_board(board)
        print("Empate!")
        break
