#AULA PRATICA 4 PARTE 3
# #EXERCICIO 3 AULA PRATICA 4 
# UM CINEMA COBRA PREÇOS DIFERENTES PARA OS INGRESSOS, DE ACORDO COM A IDADE DA PESSOA.
# SE A PESSOA TIVER MENOS DE 3 ANOS DE IDADE É GRATUITO
# SE TIVER ENTRE 3 E 12 CUSTARÁ 15
# SE TIVER MAIS DE 12 CUSTARA 30
# #Escreva um laço em que vocë pergunte a idade ao usuario e entao informe o preço
# #encerre o laço com break se o usuario digitar 0
# #após encerrar o laço apresente na tela total de pessoas e valores dos ingressos e a media de idade 

total= 0
dinheiro=0
acc_idades=0

while True:
    idade = int(input("Qual sua idade?: "))
    if idade ==0:
      break
    total += 1
    if idade < 3:
       ingresso= 0
    else:
       if idade > 12:
          ingresso = 30
       else:
          ingresso = 15

    dinheiro += ingresso

if total >0:
 media = acc_idades / total
print(f"total de pessoas: {total}")
print(f"total arrecadado: {dinheiro}")
print(f"Media arrecadada: {media}")