# INÍCIO DA AULA 8 - ÚLTIMA AULA PRÁTICA DA DISCIPLINA DE LÓGICA DE PROGRAMAÇÃO E ALGORITMO - PARTE 1
# Comentário apenas informativo, não é executado pelo Python

# aprendendo sobre match-case
# Comentário explicando o conteúdo da aula

# ESCREVA UM ALGORITMO EM PYTHON EM QUE O USUÁRIO ESCOLHE SE ELE QUER COMPRAR MAÇAS, LARANJAS OU BANANAS.
# Comentário com o enunciado do exercício

# DEVERÁ SER APRESENTADO, NA TELA, UM MENU COM A OPÇÃO 1 PARA MAÇA, 2 PARA LARANJA E 3 PARA BANANA
# Explicação do que o programa deve mostrar

# Depois de escolhida a fruta, deve-se digitar quantas unidades se quer comprar.
# Explicação da próxima etapa do programa

# O algoritmo deve calcular o preço total a pagar pelo produto escolhido e mostrá-lo na tela
# Explica o cálculo que será feito

# Considere que uma maça custa R$2,30; uma laranja, R$3,60; e uma banana, R$1,85
# Valores fixos usados no cálculo

# abaixo vamos fazer com a versão usando if elif e else, como nas aulas anteriores
# Esse trecho está comentado, então NÃO será executado

# AGORA VAMOS USAR MATCH-CASE
# Indica que agora será usada outra estrutura de decisão

print('Escolha o que deseja comprar: ')
# Exibe uma mensagem na tela pedindo para escolher o produto

print('1 - Maça')
# Mostra a opção 1 no menu

print('2- Laranja')
# Mostra a opção 2 no menu

print('3 - Banana')
# Mostra a opção 3 no menu

produto = int(input('Qual sua escolha?'))
# Pede ao usuário que escolha uma opção
# input() lê o valor digitado (texto)
# int() converte esse valor para número inteiro
# O valor é guardado na variável "produto"

qtd = int(input('Quantas unidades? '))
# Pede a quantidade de frutas
# Converte o valor digitado para inteiro
# Armazena na variável "qtd"

match (produto):
    # Inicia a estrutura match-case
    # Ela compara o valor da variável "produto"

    case 1:
       # Se o usuário escolheu 1 (Maça)
       pagar = qtd * 2.30
       # Calcula o valor total multiplicando a quantidade pelo preço da maçã
       print(f'Voce comprou {qtd} maças. Total à pagar: {pagar}')
       # Mostra a quantidade comprada e o valor total

    case 2:
        # Se o usuário escolheu 2 (Laranja)
        pagar = qtd * 3.6
        # Calcula o valor total das laranjas
        print(f'Voce comprou {qtd} laranjas. Total à pagar: {pagar}')
        # Exibe o resultado na tela

    case 3:
        # Se o usuário escolheu 3 (Banana)
        pagar = qtd * 1.85
        # Calcula o valor total das bananas
        print(f'Voce comprou {qtd} bananas. Total à pagar: {pagar}')
        # Mostra a mensagem final

    case _:
        # Caso o usuário digite qualquer valor diferente de 1, 2 ou 3
        print('Produto inexistente!')
        # Mostra uma mensagem de erro
