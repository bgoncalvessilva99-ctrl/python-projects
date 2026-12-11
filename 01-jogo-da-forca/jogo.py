import desenhos as d
import fileHandler as fH
from random import choice


def jogar():

    # Carregamento do banco de palavras
    lista_palavras = []

    arquivo = fH.abrirArquivoLeitura('palavras.txt')

    if arquivo is None:
        return

    with arquivo:
        for linha in arquivo:
            palavra = linha.strip().lower()

            if palavra:
                lista_palavras.append(palavra)

    if not lista_palavras:
        print('O banco de palavras está vazio.')
        return

    # Sorteio da palavra
    palavra_sorteada = choice(lista_palavras)

    for x in range(50):
        print()

    digitadas = []
    acertos = []
    erros = 0
    score = 1000

    # Identificação do jogador
    nome = input('Quem está jogando? ').strip()

    while not nome or ';' in nome:
        print('Digite um nome válido, sem ponto e vírgula.')
        nome = input('Quem está jogando? ').strip()

    # Início da partida
    while True:

        adivinha = d.imprimir_palavra_secreta(
            palavra_sorteada, acertos
        )

        # Condição de vitória
        if adivinha == palavra_sorteada:
            print('Parabéns! Você acertou!')
            break

        # Entrada do jogador
        tentativa = input(
            '\nDigite uma letra: '
        ).lower().strip()

        # Validação da tentativa
        if len(tentativa) != 1 or not tentativa.isalpha():
            print('Digite apenas uma letra válida!')
            continue

        # Verificação de letras repetidas
        if tentativa in digitadas:
            print('Você já usou esta letra!')
            continue

        digitadas.append(tentativa)

        # Verificação de acertos e erros
        if tentativa in palavra_sorteada:
            acertos.append(tentativa)
            print('Você acertou uma letra!')

        else:
            erros += 1
            print('Você errou!')

        # Atualização da forca e da pontuação
        score = d.desenhar_forca(erros)

        print(f'Letras utilizadas: {", ".join(digitadas)}')
        print(f'Tentativas restantes: {6 - erros}')

        # Condição de derrota
        if erros == 6:
            print('Enforcado!')
            print(f'A palavra correta era {palavra_sorteada}.')
            break

    # Resultado final
    print('-' * 30)
    print(f'Jogador: {nome}')
    print(f'Pontuação final: {score}')
    print('-' * 30)

    # Armazenamento da pontuação
    fH.inserir_score('score.txt', nome, score)




























































