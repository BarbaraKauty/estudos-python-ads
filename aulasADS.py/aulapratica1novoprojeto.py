#Meu primeiro projeto junto a aula pratica 1 - de lógica de programaçao e algoritmo
#Desenvolva um algoritmo que solicite ao usuário o preço de um produto e um percentual de desconto a ser aplicado a ele.
#calcule e exiba o valor do desconto e o preço final do produto.

preco = float(input ("Digito o preço do produto:  "))
percentual= float(input("Digite o percentual do desconto (0 -100):  "))

desconto= preco * (percentual / 100)
final= preco - desconto
print(f" O preço do produto é {preco}. O desconto é de {percentual}%.")
print(f"O valor calculado de desconto: {desconto}. Valor final do produto: {final}")

#EXERCICIO 2 
#Escreva um programa que pergunte a quantidade de km percorridos por um carro alugado pelo usuário. 
#assim como a quantidade de dias pelos quais o carro foi alugado. Calcule o preço a pagar, sabendo que o carro custa
#R$60,00 por dia e R$0,15 por km rodado.

#“pergunte a quantidade de km percorridos”
#“pergunte a quantidade de dias pelos quais o carro foi alugado”
#Então o programa precisa de duas informações do usuário:
#Quantos km ele dirigiu?
#Quantos dias ele ficou com o carro?

km= float(input("Digite quantos km foram percorridos:  ")) #float → para números com casas decimais (km pode ser 75.3, por exemplo)
dias= int(input("Quantos dias foram percorridos?:  "))#int → para números inteiros (dias não tem “meio dia” no exercício)
#O enunciado explica as tarifas: R$ 60,00 por dia e R$ 0,15 por km rodado.
#Isso significa que você tem duas contas separadas:
#Valor pelos dias
#Valor pelos km
# Cálculos
valor_dias = dias * 60        # R$60 por dia
valor_km = km * 0.15          # R$0,15 por km rodado

# Total
total = valor_dias + valor_km

# Saída (o resultado final)
print(f"O valor total a pagar é de R${total:.2f}")

