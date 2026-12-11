def existeArquivo(nomeArquivo):
    try:
        with open(nomeArquivo, 'rt', encoding='utf-8'):
            return True

    except FileNotFoundError:
        return False


def abrirArquivoLeitura(nomeArquivo):
    try:
        arquivo = open(nomeArquivo, 'r', encoding='utf-8')

        print(f'Arquivo {nomeArquivo} aberto com sucesso!\n')

        return arquivo

    except OSError:
        print('Não foi possível abrir para leitura.')
        return None


def criaArquivo(nomeArquivo):
    try:
        with open(nomeArquivo, 'a', encoding='utf-8'):
            pass

        print(f'Arquivo {nomeArquivo} criado com sucesso!\n')

    except OSError:
        print('Erro na criação do arquivo.')


def listarArquivo(nomeArquivo):
    try:
        with open(nomeArquivo, 'rt', encoding='utf-8') as arquivo:
            return arquivo.readlines()

    except OSError:
        print('Erro ao ler o arquivo.')
        return []


def inserir_score(nomeArquivo, nomeJogador, score):
    try:
        with open(nomeArquivo, 'at', encoding='utf-8') as arquivo:
            arquivo.write(f'{nomeJogador};{score}\n')

    except OSError:
        print('Erro ao salvar a pontuação.')
