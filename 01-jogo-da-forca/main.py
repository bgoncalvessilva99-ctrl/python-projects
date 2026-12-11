import jogo as j
import fileHandler as fh


def mostrar_menu():
    print("=" * 30)
    print(" " * 7 + "JOGO DA FORCA")
    print("=" * 30)
    print("\n1 - JOGAR")
    print("2 - SCORE")
    print("3 - SAIR")
    print("-" * 30)


arquivo = 'score.txt'

if fh.existeArquivo(arquivo):
    print('Arquivo foi localizado no computador.')
else:
    print('Arquivo não existe.')
    fh.criaArquivo(arquivo)


while True:
    mostrar_menu()

    opcao = input('Escolha a opção (1/2/3): ').strip()

    if opcao == '1':
        print('Iniciar jogo!')
        j.jogar()

    elif opcao == '2':
        print('\nHISTÓRICO DE PONTUAÇÕES')
        print('-' * 30)

        dados = fh.listarArquivo(arquivo)

        if not dados:
            print('Score vazio.')
        else:
            i = 1

            for jogador in dados:
                registro = jogador.strip().split(';')

                if len(registro) == 2:
                    nome, pontuacao = registro

                    print(
                        f'{i} -> {nome}, '
                        f'Pontuação: {pontuacao}'
                    )

                    i += 1

    elif opcao == '3':
        print('Saindo do jogo. Até mais!')
        break

    else:
        print('Opção inválida. Tente outra.')

