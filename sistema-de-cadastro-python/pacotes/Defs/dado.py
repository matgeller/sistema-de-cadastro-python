def leiaint(msg):
   while True:
       try: #Tenta receber o input digitado transformando em inteiro.
           n = int(input(msg))

       except (ValueError, TypeError): #Caso o usuário digite qualquer coisa que não seja um num inteiro
           print('ERRO! por favor, digite um numero inteiro.')
           continue #Volta pro loop

       except (KeyboardInterrupt): #Se o usuário não digitar nada ou interromper o programa
           print('\nUsuário preferiu não digitar esse número.')
           return 0 #retorna o 0 se o usuiario não digitar nada

       else:
           return n #retorn o n se o usuario digitar corretamente

def escreva(texto):
    tam = 45
    print('—'*tam)
    print(f'{texto:^{tam}}')
    print('—'*tam)


def linha(tam=45):
    print('—'*tam)


def menu(lista):
    escreva('MENU PRINCIPAL')
    c = 1
    for item in lista:
        print(f'{c} - {item}')
        c += 1
    linha()
    opc = leiaint('Sua Opção: ')
    return opc


def arquivoExiste(nome):
    try:
        a = open(nome, 'rt') #rt para ler arquivo de texto
        a.close() #Para tentar abrir o arquivo e fechar
    except FileNotFoundError:
        return False #Caso ele não exista
    else:
        return True


def criarArquivo(nome):
    try:
        a = open(nome, 'wt+') #wt para abrir o arquivo de texto e o + para criar caso não exista
        a.close()
    except:
        print('Erro ao criar o arquivo.')
    else:
        print(f'Arquivo {nome} criado com sucesso.')


def lerArquivo(nome):
    try:
        with open(nome, 'rt') as a:
            escreva('PESSOAS CADASTRADAS')
            linhas = a.readlines()

            if len(linhas) == 0:
                print('Nenhuma pessoa cadastrada ainda.')
            else:
                for linha_arquivo in linhas:
                    nome, idade = linha_arquivo.strip().split(',')
                    print(f'{nome:<30}{idade:>3} anos')

    except FileNotFoundError:
        print('Erro ao ler o arquivo.')


def cadastrar(arquivo, nome='Desconhecido', idade=0):
    try:
        a = open(arquivo, 'at') #at para abrir o arquivo
    except:
        print('Erro ao abrir o arquivo.')
    else:
        try:
            a.write(f'{nome},{idade}\n') #Para escrever o que tem dentro do arquivo
        except:
            print('Erro ao escrever os dados do arquivo.')
        else:
            print(f'Novo registro de {nome} adicionado com sucesso!')
            a.close()