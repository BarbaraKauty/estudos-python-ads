#AULA 4 INICIO - TEMA ESTRUTURA DE REPETIÇAO!

#x=1  # cria a variável x e guarda o valor 1 nela
#print(x) # mostra o valor atual de x na tela (vai mostrar 1)
#x= x+1 # soma 1 ao valor de x (x passa a valer 2)
#print(x)# mostra o novo valor de x (vai mostrar 2)
#x= x + 1 # soma 1 novamente ao valor de x (x passa a valer 3)
#print(x)# mostra o valor 3
#x= x+1
#print(x)# e assim por diante já é uma forma de estrutura de repetiçao, porque já mostra que seria 
#muito mais simples se desse pra repitir usando while por exemplo. e se a gente precisasse fazer isso até 1000?

#ESTRUTURA DE REPETIÇAO USANDO O WHILE (ENQUANTO UMA CONDIÇAO FOR VERDADEIRA CONTINUA REPETINDO)
#x=560 # cria a variável x e atribui o valor 560 a ela
#while (x<=600): # # enquanto o valor de x for menor ou igual a 600, continua executando o bloco de código
    #print(x) # imprime o valor de x na tela (vai imprimir 560, depois 561, e assim por diante)
    #x = x +1 # soma 1 ao valor de x a cada repetição (x vai de 560 a 561, depois para 562, e assim por diante)
    #se nao tivesse isso aqui, entraria em loop infinito daria bug um laço sem fim, ISSO É MUITO IMPORTANTE!
    #Quando x chega a 601, a condição x <= 600 não é mais verdadeira. Então, o loop para de executar.
          #Isso é o que impede o programa de entrar em um loop infinito! ele fica no loop apenas até chegar
          #na condiçao verdadeira que é o numero 600


#exercicio com variável coontadora (acrescentam valores constantes)
#escreva um algoritmo que imprima na tela somente valores dentro de um intervalo especificado pelo usuário.
#e que sejam números pares
#inicial= int(input("Qual valor deseja iniciar a contagem:  ")) # Pede para o usuário digitar o número inicial da contagem e transforma o que ele digitou em um número inteiro
#final= int(input("Qual valor deseja encerrar a contagem:  "))
#x=inicial # Cria a variável x e atribui a ela o valor inicial para começar a contagem

#while (x <= final):  #Enquanto o valor de x for menor ou igual ao valor final, o código dentro do while será repetido
#  if(x % 2 ==0): #massete para verificar se o número é par.
   # Se o resto da divisão de x por 2 for 0, significa que x é um número par
#   print(x)    # Mostra o valor de x na tela, ou seja, imprime os números pares
 #  x = x + 1  # Soma 1 no valor de x para avançar na contagem e evitar o loop infinito

#EXERCICIO - ESCREVA UM ALGORITMO QUE CALCULE A SUA MÉDIA DE NOTAS EM DETERMINADA DISCIPLINA 
#VAMOS ASSUMIR QUE A MÉDIA FINAL É DADA PELA MÉDIA ARITMÉTICA DE CINCO NOTAS DIGITADAS  
#USANDO VARIAVEL ACUMULADORA E CONTADORA (ACULAM TOTAIS)

#soma = 0
#cont = 1

#while cont <= 5:
#    x = float(input(f"Digite a {cont}ª nota: "))
#    soma = soma + x
#    cont = cont + 1

#media = soma / 5
#print(f"Média final: {media}")


#EXERCICIO - VALIDANDO DADOS DE ENTRADA
#crie um algoritmo que receba um valor do tipo inteiro via teclado.
#no entanto o programda só deve aceitar, obrigatoriamente, valores inteiros e positivos.
#qualquer valor negativo ou igual a zero, o programa deve rejeitar e um novo valor deve ser solicitado

#x = int (input("Digite um valor maior do que zero:  ")) # Solicita ao usuário que digite um valor. O valor digitado é convertido para inteiro com 'int()' e armazenado na variável 'x'.
#while (x<=0): # Inicia um laço (while) que continua enquanto 'x' for menor ou igual a zero.
#    x= int(input("Digite um valor maior do que zero:  "))  # Se 'x' for menor ou igual a zero, o programa pede ao usuário para digitar novamente um valor maior que zero.
#print(f"Voce digitou {x}, encerrando o programa...")  # Quando o valor de 'x' for maior que zero, o laço é interrompido e o programa imprime o valor digitado, finalizando a execução.

#EXERCICIO APRENDENDO INSTRUÇAO BREAK (INTERROMPER O PROGRAMA)
#Escreva um algoritmo que fique recebendo frases ou palavras digitadas pelo usuario.
#encerre o algoritmo quando a palavra "sair" for digitada

#while True: # O laço while True cria um loop infinito que só será interrompido pelo comando break.
#    entrada= input("Me diga algo legal, ou digite 'sair' para encerrarmos: ") # Solicita uma entrada do usuário e armazena na variável 'entrada'.
#    if entrada == 'sair': # Verifica se o que o usuário digitou foi exatamente 'sair'.
#     print("programa foi encerrado! ") # Se o usuário digitou 'sair', imprime a mensagem de encerramento.
#     break# O comando break interrompe o laço, encerrando o programa.
#     # Caso contrário, imprime a mensagem com a entrada do usuário e continua o laço.
#    print(f"comando recebido, {entrada} continue conversando comigo:")

#EXERCICIO USANDO ITERAÇAO CONTINUE:
#escreva um algoritmo que realize um login em um sistema
#O usuário deve informar seu nome e senha

# Dados de login corretos
#nome_correto = "usuario"
#senha_correta = "1234"

# Laço para o usuário tentar fazer login
#while True:  # Enquanto o usuário não acertar o login e a senha, ele continuará tentando
#    nome = input("Digite seu nome: ")
#    senha = input("Digite sua senha: ")

    # Verifica se o nome e a senha estão corretos
#    if nome != nome_correto or senha != senha_correta:  # Se o nome ou senha estiverem errados
#        print("Nome ou senha incorretos, tente novamente.")
#        continue  # Se o login falhar, volta para o começo do laço, pedindo nome e senha novamente
#    else:
#        print("Bem-vindo ao nosso sistema!")  # Se o login estiver correto
#        break  # Interrompe o laço, permitindo o acesso ao sistema


#EXERCICIO ENTENDENDO TRUTHY E FALSEY 
nome="barbara"
 # Aqui, estamos inicializando a variável 'nome' com uma string vazia. Uma string vazia é considerada **falsy** (equivalente a False) em Python.
nome= input("Digite seu nome: ")
# Aqui o programa pede para o usuário digitar o nome. O valor digitado pelo usuário será armazenado na variável 'nome'. Agora, 'nome' contém a entrada do usuário.
valor= int (input("Digite um número qualquer:  "))
# O programa pede para o usuário digitar um número. O input retorna uma string, e 'int()' converte essa string em um número inteiro. O número digitado é armazenado na variável 'valor'.
if valor: # Agora, o código entra em uma estrutura condicional (if/else) para verificar se o número digitado é "truthy" ou "falsy".
    # O Python avalia o valor de 'valor' aqui. Qualquer número diferente de 0 será considerado **truthy** (equivalente a True). Se 'valor' for 0, será considerado **falsy** (equivalente a False).
    print("voce digitou um valor diferente de zero")
    # Se 'valor' for diferente de 0 (ou seja, truthy), este código será executado e a mensagem será exibida.
else:
    print("voce digitou 0")
     # Se 'valor' for 0 (falsy), este código será executado e a mensagem "Você digitou 0" será exibida.

     

