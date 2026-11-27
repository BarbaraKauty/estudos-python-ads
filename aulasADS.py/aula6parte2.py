#aula 6 - tema tulipas e listas

def exibir_itens_bolsa(bolsa):
    # Cria uma FUNÇÃO chamada exibir_itens_bolsa
    # Função serve para organizar o código e reutilizar depois
    # Ela recebe um parâmetro chamado 'bolsa' (a tupla com os itens)

    """
    Função responsável por exibir os itens armazenados na bolsa.
    """
    # Isso é uma docstring
    # Serve para explicar o que a função faz
    # É muito usado em códigos profissionais

    print("Itens da bolsa:")
    # Mostra um texto na tela para avisar o que será exibido

    for item in bolsa:
        # Cria um laço de repetição
        # Ele passa por CADA item dentro da tupla 'bolsa'
        # A cada volta, o item atual é guardado na variável 'item'

        print(f"- {item}")
        # Mostra o item atual na tela
        # O f-string serve para juntar texto com variável de forma moderna


bolsa = ("batom", "celular", "carteira", "óculos", "teste", "carteira", "chaves")
# Aqui criamos uma TUPLA chamada bolsa
# Ela guarda vários itens
# Usamos tupla porque os itens não precisam ser alterados

exibir_itens_bolsa(bolsa)
# Aqui chamamos a função
# Estamos passando a tupla 'bolsa' para a função
# Isso faz o código dentro da função ser executado


