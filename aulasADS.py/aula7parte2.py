#EXERCICIOS DE FIXAÇAO AULA PRATICA 7 PARTE 2
#Dada uma lista contendo as notas de alunos em uma disciplina, escreva uma expressao para: 
#notas = [9,7,7,10,3,9,6,6,2]
# a- encontrar quantos alunos tiraram nota 7
# b- alterar a último nota para 4
# c- encontrar a maior nota
# d - ordenar  alista de notas
# e - a média das notas

notas = [9,7,7,10,3,9,6,6,2]
print(notas.count(7)) #resultado será 2 é uma funcao para saber quantas vezes o numero 7 esta aparencendo na lista

notas[-1] = 4 #para alterar o último numero da lista
print(notas)

print(max(notas)) #para encontrar a maior nota, ou seja o maior numero dentro dessa lista, que é o 10

notas.sort()
print(notas) #aqui a funçao sort ordena a lista de notas deixando na ordem 2,3,6,6,7,7,9,9,10

print(sum(notas) / len(notas)) #aqui estamos usando a funçao sum para somar todos os numero depois dividimos / e usamos len que significa tamanho 
#ou seja a soma dividida pelo tamanho dá a média das notas