#EXERCICIO 2 - DA AULA PRATICA 5, PARTE 2
#Suponha que voce é um colecionador de jogos de videogame. 
# Escreva um algoritmo que permita cadastrar esses jogos 
# informando o nome e a qual videogame ele pertence
#Para isso, crie um menu de opçoes contendo: 
# cadastrar novo item, listar tudo que foi cadastrado e sair.




def existeArquivo(nomeArquivo):
    try:
        a= open(nomeArquivo, 'rt')
        a.close()
    except FileNotFoundError:
        return False
    else:
        return True

def criarArquivo(nomeArquivo):
    try:
        a= open(nomeArquivo, 'wt+')
        a.close()
    except FileNotFoundError:
        print("erro na criaçao do arquivo")
    else:
        print(f"Arquivo {nomeArquivo} criado com sucesso! \n")
def cadastrarJogo(nomeArquivo, nomeJogo, nomeVideogame):
    try:
        a= open(nomeArquivo, 'at')
    except:
        print("Erro ao abrir o arquivo")
    else:
        a.write(f"{nomeJogo}; {nomeVideogame}\n")
    finally:
        a.close()

def ListarArquivo(nomeArquivo):
    try:
        a= open(nomeArquivo, 'rt')
    except:
        print("erro ao ler o arquivo..")
    else:
        print(a.read())
    finally:
        a.close()
#programa principal
arquivo= "games.txt"
if existeArquivo(arquivo):
     print("Ärquivo localizado no computador")
else:
     print("Arquivo ixexistente")
     criarArquivo(arquivo)


#abaixo o inicio do menu: 
while True:
    print("MENU")
    print(" 1 - Cadastrar novo item")
    print(" 2 -Listar cadastros")
    print(" 3 -Sair)")
#agora uma leitura de opçoes, forçando o usuarioa  digitar 1 2 ou 3
    op = int(input("Digite a opção desejada (1, 2 ou 3): "))

    if (op==1):
         print("Öpçao de cadastrar novo item...\n")
         nomeJogo= input("Nome do jogo: ")
         nomeVideogame= input("Nome do videogame: ")
         cadastrarJogo (arquivo, nomeJogo, nomeVideogame)
    elif (op ==2):
          print("Öpçao de listar selecionada...\n")
          ListarArquivo(arquivo)
    elif (op ==3):
         print("Encerrando o programa...")
         break
 #fim do menu criado acima, agor avamos começar com a manipulaçao de arquivos!


    
#VERSAO ABAIXO DO MESMO CÓDIGO TOD COMENTADO PARA ENTENDERMOS

# EXERCICIO 2 - DA AULA PRATICA 5, PARTE 2
# Comentários: servem apenas para explicar o código, o Python ignora

# Suponha que voce é um colecionador de jogos de videogame.
# Escreva um algoritmo que permita cadastrar esses jogos
# informando o nome e a qual videogame ele pertence
# Para isso, crie um menu de opçoes contendo:
# cadastrar novo item, listar tudo que foi cadastrado e sair.


def existeArquivo(nomeArquivo):
    # Define uma função que verifica se um arquivo existe
    # nomeArquivo é o nome do arquivo que será verificado

    try:
        # O try tenta executar algo que pode dar erro
        a = open(nomeArquivo, 'rt')
        # Tenta abrir o arquivo no modo leitura de texto (read text)

        a.close()
        # Fecha o arquivo se conseguiu abrir

    except FileNotFoundError:
        # Se o arquivo NÃO existir, esse erro acontece
        return False
        # Retorna False (arquivo não existe)

    else:
        # Se deu tudo certo e o arquivo existe
        return True
        # Retorna True (arquivo existe)


def criarArquivo(nomeArquivo):
    # Função para criar um arquivo novo

    try:
        a = open(nomeArquivo, 'wt+')
        # Abre o arquivo no modo escrita
        # wt+ cria o arquivo se ele não existir

        a.close()
        # Fecha o arquivo após criar

    except FileNotFoundError:
        # Se der algum erro ao criar
        print("erro na criação do arquivo")

    else:
        # Se criou corretamente
        print(f"Arquivo {nomeArquivo} criado com sucesso!\n")


def cadastrarJogo(nomeArquivo, nomeJogo, nomeVideogame):
    # Função para salvar um jogo dentro do arquivo
    # Recebe o nome do arquivo, o nome do jogo e o videogame

    try:
        a = open(nomeArquivo, 'at')
        # Abre o arquivo no modo acrescentar (append text)
        # Não apaga o que já existe, só adiciona

    except:
        # Se der erro ao abrir
        print("Erro ao abrir o arquivo")

    else:
        a.write(f"{nomeJogo}; {nomeVideogame}\n")
        # Escreve no arquivo:
        # nome do jogo ; nome do videogame
        # \n pula para a próxima linha

    finally:
        a.close()
        # Fecha o arquivo SEMPRE (dando erro ou não)


def ListarArquivo(nomeArquivo):
    # Função para mostrar tudo que está dentro do arquivo

    try:
        a = open(nomeArquivo, 'rt')
        # Abre o arquivo para leitura

    except:
        # Se der erro
        print("erro ao ler o arquivo..")

    else:
        print(a.read())
        # Lê TODO o conteúdo do arquivo e mostra na tela

    finally:
        a.close()
        # Fecha o arquivo


# ---------------- PROGRAMA PRINCIPAL ----------------

arquivo = "games.txt"
# Variável que guarda o nome do arquivo

if existeArquivo(arquivo):
    # Chama a função existeArquivo
    # Se retornar True

    print("Arquivo localizado no computador")

else:
    # Se o arquivo não existir

    print("Arquivo inexistente")
    criarArquivo(arquivo)
    # Cria o arquivo


# ---------------- MENU ----------------

while True:
    # Loop infinito: o menu vai repetir até o usuário sair

    print("MENU")
    print(" 1 - Cadastrar novo item")
    print(" 2 - Listar cadastros")
    print(" 3 - Sair")

    # Aqui o professor usou uma função que valida números
    # MAS ela não está criada neste código
    # Por isso o seu programa deu erro

    op = valida_int("Digite a opção desejada: ", 1, 3)
    # Lê a opção do usuário (1, 2 ou 3)

    if op == 1:
        # Se o usuário escolher 1

        print("Opção de cadastrar novo item...\n")

        nomeJogo = input("Nome do jogo: ")
        # Pede o nome do jogo

        nomeVideogame = input("Nome do videogame: ")
        # Pede o nome do videogame

        cadastrarJogo(arquivo, nomeJogo, nomeVideogame)
        # Chama a função para salvar no arquivo

    elif op == 2:
        # Se o usuário escolher 2

        print("Opção de listar selecionada...\n")

        ListarArquivo(arquivo)
        # Mostra tudo que está salvo no arquivo

    elif op == 3:
        # Se o usuário escolher 3

        print("Encerrando o programa...")
        break
        # Sai do while e encerra o programa

# Fim do menu


