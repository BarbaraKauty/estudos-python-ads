#EXERCICIO - AULA 3 PRATICA PARTE 3 - FAZENDO A PRIMEIRA CALCULADORA SIMPLES IMPORTANTE


#escreva um algoritmo que leia dois valores numéricos e que pergunte ao usuário qual operaçao ele deseja realizar:
#adiçao (+), subtraçao (-), multiplicaçao (*), divisao (/).
#exiba na tela o resultado da operacao desejada

print("CALCULADORA")
print("ADIÇAO +")
print("SUBTRAÇAO -")
print("MULTIPLICAÇAO *")
print("DIVISAO /")
print("Pressione qualquer outra tecla para sair:  ")

operador= input("Qual operaçao deseja realizar? ")
x= int (input("Digite o primeiro valor:  "))
y= int (input("Digite o segundo valor:  "))
if (operador== "+"):
    res= x + y
    print(f"Resultado:  {x} + {y} = {res}")


elif (operador== "-"):
    res= x - y
    print(f"Resultado:  {x} - {y} = {res}")


elif (operador== "*"):
    res= x * y
    print(f"Resultado:  {x} * {y} = {res}")

elif (operador== "/"):
    res= x / y
    print(f"Resultado:  {x} / {y} = {res}")
else:
    print("Encerrando o programa")



