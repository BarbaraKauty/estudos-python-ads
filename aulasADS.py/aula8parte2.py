# aula 8 parte 2 - AINDA APRENDENDO SOBRE MATCH-CASE
# Comentário informativo sobre a aula

# Checagem de tipo de um dado
# O objetivo do código é descobrir qual é o tipo de cada dado

def checagem_tipo(dado):
    # Define uma função chamada "checagem_tipo"
    # Ela recebe um parâmetro chamado "dado"

    match dado:
        # Inicia o match-case
        # O Python vai comparar o valor e o tipo da variável "dado"

        case str(dado):
            # Se o dado for do tipo string (texto)
            print("String:", dado)
            # Mostra na tela que é uma string e o valor do dado

        case int(dado):
            # Se o dado for do tipo inteiro (número sem decimal)
            print("Inteiro:", dado)
            # Mostra que é um número inteiro

        case float(dado):
            # Se o dado for do tipo float (número com decimal)
            print("Float:", dado)
            # Mostra que é um número decimal

        case _:
            # Caso o dado não seja nenhum dos tipos acima
            print("Tipo desconhecido de dado")
            # Mostra uma mensagem padrão

dados = ["Python", 42, 3.14, 23, "C"]
# Cria uma lista chamada "dados"
# Ela contém strings, inteiros e floats

for dado in dados:
    # Laço de repetição for
    # Vai percorrer cada item da lista "dados"

    checagem_tipo(dado)
    # Chama a função "checagem_tipo"
    # Passa o valor atual da lista para a função
