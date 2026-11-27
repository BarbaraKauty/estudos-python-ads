#relembrando diferença e funçao de while e for

#x = 1           # 1. INÍCIO: Cria a variável 'x' e define seu valor inicial como 1.

#while(x < 6):   # 2. CONDIÇÃO: Verifica: "O valor de x é menor que 6?".
                #    Se for SIM (True), ele entra no bloco abaixo.
                #    Se for NÃO (False), ele encerra o loop.

 #   print(x)    # 3. AÇÃO: Mostra o valor atual de 'x' na tela.

#   x = x + 1   # 4. INCREMENTO: Soma 1 ao valor atual de 'x'.
                #    (Se x era 1, vira 2. Se era 2, vira 3, etc.)
                #    Após essa linha, o código volta para o passo 2 (o while).


#for i in range(1,6,1): #Esse código faz exatamente a mesma contagem (de 1 a 5) que o seu código anterior, mas de uma forma mais compacta e própria do Python.
  # 1. Configura o intervalo: (INÍCIO, FIM, PASSO)
#  print(i) # 2. Mostra o valor atual de 'i' na tela

#PRIMEIRO EXERCICIO AULA PRATICA 4 PARTE 1
#Realize a sequencia de print com for e while
# a- inteiros de 3 até 12, com 12 incluso
# b- inteiros de 0 até 9, incluindo 9, com passo de 2

#for i in range(3,13,1):
#    print(i)

#x=0
#while (x<13):
#    print(x)
#    x= x + 2

#ESCREVA UM ALGORITMO QUE MOSTRE NA TELA, QUATRO PRODUTOS A SEREM COMPRADOS EM UMA LANCHONETE
# COXINHA 5
# PASTEL 7 
# CAFÉ 4
# SUCO 6
print("MENU DE OPÇOES")
print("1 - COXINHA R$5,00")
print("2 - PASTEL R$7,00")
print("3 - CAFÉ R$4,00")
print("4 -SUCO R$6,00")
print("5 - Sair")

total= 0
while True:
   op= int(input("Quais itens gostaria de consumir: "))

   if (op==1):
      qtd= int(input("Quantas unidades deseja comprar:  "))
      total = total + qtd * 5.00

   elif(op==2):
       qtd= int(input("Quantas unidades deseja comprar:  "))
       total = total + qtd * 7.00

   elif(op==3):
        qtd= int(input("Quantas unidades deseja comprar:  "))
        total = total + qtd * 4.00

   elif(op==4):
       qtd= int(input("Quantas unidades deseja comprar:  "))
       total = total + qtd * 6.00

   elif(op==5):
       break
    
   else:
      print("Nenhuma das opçoes foi válida, tente novamente: ")
print(f"Total a pagar R${total}: ")

