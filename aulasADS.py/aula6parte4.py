

mochila = ['machado', 'camisa', 'bacon', 'ovos','abacate']
for item in mochila:
    for letra in item:
        print(letra, end='')


mochila = ['machado', 'camisa', 'bacon', 'ovos', 'abacate']
# Cria uma LISTA chamada mochila
# Cada item da lista é uma STRING (texto)

for item in mochila:
# Primeiro laço FOR
# Percorre cada item da lista mochila
# A cada volta, 'item' recebe uma palavra da lista

    for letra in item:
    # Segundo laço FOR (dentro do primeiro)
    # Percorre cada LETRA da palavra atual
    # Isso é possível porque string é uma sequência de caracteres

        print(letra, end='')
        # Mostra a letra na tela
        # end='' impede a quebra de linha
        # Faz as letras ficarem grudadas
       