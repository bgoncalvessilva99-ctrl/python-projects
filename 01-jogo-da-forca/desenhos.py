def imprimir_palavra_secreta(palavra, acertos):
    adivinha = ""

    for letra in palavra:
        if letra in acertos:
            adivinha += letra
        else:
            adivinha += '\u2588'

    print(f'\nADIVINHE ({len(palavra)} letras):')

    for letra in adivinha:
        print(f'{letra} ', end='')

    print()

    return adivinha


def desenhar_forca(erros):

    # Sistema de pontuação
    pontuacoes = {
        0: 1000,
        1: 800,
        2: 600,
        3: 400,
        4: 200,
        5: 100,
        6: 0
    }

    score = pontuacoes.get(erros, 0)

    # Estrutura da forca
    print("\nX==:==")
    print("X  :  ")

    # Cabeça
    if erros >= 1:
        print("X  O")
    else:
        print("X")

    # Tronco e braços
    if erros == 2:
        print("X  |")
    elif erros == 3:
        print("X /|")
    elif erros >= 4:
        print("X /|\\")
    else:
        print("X")

    # Pernas
    if erros == 5:
        print("X /")
    elif erros >= 6:
        print("X / \\")
    else:
        print("X")

    # Base da forca
    print("X")
    print("=======")

    return score
