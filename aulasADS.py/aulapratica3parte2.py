#AULA 3 PRATICA PARTE 2 - EXERCICIOS
# 1)
#Faça um algoritmo que receba 3 valores, representando os lados de um triangulo fornecidos pelo usuario.
#verifique se os valores formam um triangulo e classifique como:
#equilátero (3 lados iguais)
#isosceles (2 lados iguais)
#escaleno (3 lados diferentes)
#lembre-se que para formar um triangulo nenhum lado pode ser igual a zero, 
#e um lado nao pode ser maior que a soma dos outros dois. 
lado_a = int(input("Digite o primeiro lado do triangulo: "))
lado_b = int(input("Digite o segundo lado do triangulo: "))
lado_c = int(input("Digite o terceiro lado do triangulo: "))

# Verifica se é um triângulo
if (lado_a > 0 and lado_b > 0 and lado_c > 0 and
    lado_a + lado_b > lado_c and
    lado_a + lado_c > lado_b and
    lado_b + lado_c > lado_a):

    # Classificação
    if lado_a == lado_b == lado_c:
        print("Triângulo equilátero.")
    elif lado_a == lado_b or lado_a == lado_c or lado_b == lado_c:
        print("Triângulo isósceles.")
    else:
        print("Triângulo escaleno.")

else:
    print("Os valores informados não formam um triângulo.")


    #👉 Resumo rápido

#AND → todas as condições precisam ser verdadeiras

#OR → basta uma condição ser verdadeira

#NOT → inverte o valor lógico