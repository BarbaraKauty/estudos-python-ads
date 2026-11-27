#Aula 4 parte 2 - Tema estrutura usando for (para)
#for i in range(6): #ele vai fazer 6 vezes começando ao 0,1,2,3,4,5 e vai parar no 5
 #   print(i) 

#for a in range(10, 0, -2): #aqui ele começa no 10, e termina em 0, e começa a subtrair o 10
    # logo a sequencia será 10, 8, 6, 4 e 2 porque pediu pra ir subtraindo de 2 em 2
#    print(a)


#ABAIXO VAMOS FAZER UMA VARREDURA DE STRING 
#frase= "Lógica de programaçao e Algoritmos" #frase em string pra fazermos a varredura
#for i in range(0, len(frase), 1):  
#     range(0, len(frase), 1) significa:
#     0 -> início (primeira posição da string)
#     len(frase) -> fim (número total de caracteres da string)
#     1 -> passo (vamos avançar 1 posição por vez)
#    ou seja: i vai assumir 0,1,2,... até len(frase)-1
#       print(frase[i])  
#     frase[i] pega o caractere que está na posição i da string
#     print imprime **um caractere por vez** na tela

#ULTIMO EXERCICIO AULA 4 TEÓRICA
#Escreva um algoritmo que calcule a média dos números pares de 1 até 100 inclusos.
#Implemente o laço usando for.

#soma = 0        # vai guardar a soma dos números pares
#contador = 0   # vai contar quantos números pares existem

#for i in range(1, 101):      # percorre os números de 1 até 100
#    if i % 2 == 0:           # verifica se o número é par
#        soma = soma + i     # soma o número par
#       contador = contador + 1  # conta mais um número par

#media = soma / contador     # calcula a média

#print("Média dos números pares:", media)


#ESTRUTURA DE REPETICÁO ANINHADA - ULTIMO TEMA DA AULA 4
#Escreva um algoritmo em python que calcule a tabuada de todos os números de 1 até 10.
#e para cada número vamos calcular a tabuada multiplicando pelo intervalo de 1 até 10.

#método usando duas vezes while
#tabuada=1
#while tabuada <=10:
#    print(f"TABUADA DO {tabuada}:")
#    i = 1
#    while i <=10:
#        print(f"{tabuada} x {i} = {tabuada *i}")
#        i += 1
#        tabuada += 1

#AGORA USANDO 2 FOR 
#for tabuada in range (1,11,1):
#    print(f"tabuada do {tabuada}")
#    for i in range (1,11,1):
#     print(f"{tabuada} x {i} = {tabuada * i}")

#while e for metodo
tabuada = 2

while tabuada <= 2:
    print(f"Tabuada do {tabuada}:")     # Dentro do while
    for i in range(2, 22, 2):           # Dentro do while
        print(f"{tabuada} x {i} = {tabuada * i}")

    tabuada += 2