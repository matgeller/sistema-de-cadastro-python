from pacotes.Defs import dado

arquivo = 'pessoas.txt'

if not dado.arquivoExiste(arquivo):
    dado.criarArquivo(arquivo)

while True:
    resposta = dado.menu(['Ver pessoas cadastradas', 'Cadastrar nova pessoa', 'Sair do Sistema'])

    if resposta == 1:
        dado.lerArquivo(arquivo)

    elif resposta == 2:
        dado.escreva('NOVO CADASTRO')
        nome = str(input('Nome: '))
        idade = dado.leiaint('Idade: ')
        dado.cadastrar(arquivo, nome, idade)

    elif resposta == 3:
        print('Saindo do sistema...')
        break

    else:
        print('ERRO! Digite uma opção válida')