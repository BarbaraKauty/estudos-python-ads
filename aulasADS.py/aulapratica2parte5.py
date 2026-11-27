#aula 3 continuacao pratica - tema - condiçao aninhadas (if com if) e multipla escolha ELIF 
#escreva um algoritmo em python em que o usuário escolhe se quer comprar maças, laranja ou bananas.
#deverá ser apresentado na tela um menu com as opçoes: 1 para maça, 2 para laranja, e 4 para banana
#após isso deve-se digitar quantas unidades quer comprar.
#o algoritmo deve calcular o preço total a pagar do produto escolhido e mostra-lo na tela
#considere que UMA MAÇA CUSTA R$2,30, UMA LARANJA R$3,60 E UMA BANANA R$1,85

print("Escolha oque deseja comprar: ")
print("1 - maça")
print("2 - laranja")
print("3 - banana")
produto= int(input("Qual sua escolha? "))
quantidade= int(input("Quantas unidades? "))
if(produto ==1): #produto é maça // se for essa opçao de if, ele vai ignorar todo resto abaixo!
    pagar= quantidade * 2.30
    print( f"vocë comprou {quantidade} maças. Total a pagar{pagar}")
else: #aqui todo resto esta dentro desse else, é muito importante manter tudo alinhado a direita com espaços certos
    if (produto == 2): #produto é laranja
        pagar= quantidade * 3.60
        print(f"vocë comprou {quantidade} lanranja. Total a pagar{pagar}")
    else:
        if (produto ==3): #produto é banana
            pagar= quantidade * 1.85
            print(f"vocë comprou {quantidade} bananas. Total a pagar {pagar}")
        else:
            print("Produto inexistente")
     

     #abaixo vamos apresentar o jeito mais pratico onde podemos usar muitas condicionais opçoes ilimitadas
     #usando a condiçao elif

     #exemplo 1 

idade = int(input("Digite sua idade: ")) #O programa pergunta sua idade e escolhe apenas um dos blocos.
#Ele testa de cima para baixo e para no primeiro que for verdadeiro.

if idade < 12:
    print("Você é uma criança.")
elif idade < 18:
    print("Você é um adolescente.")
elif idade < 60:
    print("Você é um adulto.")
else:
    print("Você é um idoso.")

#EXEMPLO 2 — Menu de um restaurante

print("Escolha uma opção:")
print("1 - Pizza")
print("2 - Hambúrguer")
print("3 - Salada")

opcao = int(input("Digite o número da sua escolha: "))

if opcao == 1:
    print("Você escolheu Pizza!")
elif opcao == 2:
    print("Você escolheu Hambúrguer!")
elif opcao == 3:
    print("Você escolheu Salada!")
else:
    print("Opção inválida.")

#EXEMPLO 3 - CONCEITO DA NOTA
nota = float(input("Digite sua nota final: "))

if nota >= 90:
    print("Conceito A")
elif nota >= 80:
    print("Conceito B")
elif nota >= 70:
    print("Conceito C")
else:
    print("Conceito D")