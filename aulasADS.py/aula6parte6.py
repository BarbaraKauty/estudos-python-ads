#USANDO DICIONÁRIO + LISTA + LOOP

# Lista que vai armazenar todos os produtos cadastrados
mercado = []  # lista vazia para guardar os dicionários de cada produto

# Laço para cadastrar 3 produtos
for i in range(3):  # repete 3 vezes, permitindo cadastrar 3 produtos
    produto = {}  # cria um dicionário vazio para armazenar dados do produto

    produto["nome"] = input("Digite o nome do produto: ")  # adiciona a chave "nome" com o valor digitado pelo usuário
    produto["quantidade"] = int(input("Digite a quantidade: "))  # adiciona a chave "quantidade" com valor convertido para inteiro
    produto["preco"] = float(input("Digite o preço: "))  # adiciona a chave "preco" com valor convertido para float

    mercado.append(produto)  # adiciona o dicionário completo na lista mercado

# Mostrar todos os produtos cadastrados
print("\nProdutos cadastrados:")  # imprime título
for produto in mercado:  # percorre cada dicionário dentro da lista mercado
    print(f"Nome: {produto['nome']}, Quantidade: {produto['quantidade']}, Preço: {produto['preco']}")
    # imprime os valores do dicionário usando as chaves
