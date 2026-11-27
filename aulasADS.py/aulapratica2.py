#Aula 3 de lógica e algoritmo - tema condicao simples - exercicios praticos
#desenvolva um programa que leia dois valores numéricos inteiros e compare se o primeiro é maior do que o segundo
#utilizando uma condicional simples. caso seja resultado verdadeiro:


# Leitura dos valores
a = int(input("Digite o primeiro número: "))#input() → pede o número para o usuário
b = int(input("Digite o segundo número: "))#transforma em número inteiro

# Condicional simples
if a > b: #compara se o primeiro é maior
    print(a, "é maior do que", b) #Se for verdadeiro → imprime - Se for falso → não acontece nada (porque é condição simples)
    #lembrando de sempre dar o espaçamento do print, pra ficar dentro do if!!
if a < b:
    print(b, "é menor que", a)