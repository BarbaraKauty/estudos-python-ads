#Convertendo dados de entrada. 
nota = float(input("Qual a nota você recebeu na disciplina?"))
print(f"voce tirou nota {nota}")


#ultimo exercicio da aula 2 de programaçao e algoritmos. tema pedir ao usuario numero inteiro. passo a passo
x= int(input("Digite um número inteiro:  "))
y= int(input("Digite um número inteiro:  "))
res= "O resultado da soma de {} com {} é {}." .format(x, y, x+y)
print(res)  #essa aqui foi a maneira moderna, abaixo faremos de novo com maneira f-string

res= f"O resultado da soma de {x} com {y} é {x+y}."
print(res)