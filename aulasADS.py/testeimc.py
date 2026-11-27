# Função que calcula IMC e retorna o valor

def calcular_imc(peso, altura): # cria a função 'calcular_imc' que recebe dois valores: peso e altura
    imc = peso / (altura ** 2)  # calcula o IMC usando a fórmula: peso dividido pela altura ao quadrado
    return imc  # devolve o IMC para usar depois

# Função que recebe o IMC e retorna a classificação
def classificar_imc(imc):  # cria a função 'classificar_imc' que recebe o IMC como parâmetro
    if imc < 18.5:   # verifica se o IMC é menor que 18.5
        return "Abaixo do peso" # se sim, devolve a classificação "Abaixo do peso"
    elif imc < 25:  # se não, verifica se o IMC é menor que 25
        return "Peso normal"  # se sim, devolve "Peso normal"
    elif imc < 30:  # se não, verifica se o IMC é menor que 30
        return "Sobrepeso" # se sim, devolve "Sobrepeso"
    else:  # se nenhuma das condições acima for verdadeira
        return "Obesidade"  # devolve "Obesidade"

# Usando as funções para uma pessoa
peso = 63.80
altura = 1.65

imc_da_pessoa = calcular_imc(peso, altura)  # aqui guardamos o valor do IMC
classificacao = classificar_imc(imc_da_pessoa)  # usamos o IMC para saber a classificação

print("IMC:", round(imc_da_pessoa, 2))
print("Classificação:", classificacao)
