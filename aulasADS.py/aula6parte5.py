#crie uma situaçao na qual voce deve realizar o cadastro de uma lista de compras em um sistema.
#cada produto comprado deverá ser registrado com seu nome, quantidade e valor unitário

item = []  # Cria uma lista vazia chamada item, que vai armazenar temporariamente os dados de um produto
mercado = []  # Cria uma lista vazia chamada mercado, que vai armazenar todas as listas de produtos

for i in range(3):  # Laço que vai se repetir 3 vezes, permitindo cadastrar 3 produtos
    item.append(input('Digite o nome do item: '))  # input() pede ao usuário o nome do item, append() adiciona esse valor ao final da lista item
    item.append(int(input('Digite a quantidade do item: ')))  # input() pede a quantidade, int() converte para número inteiro, append() adiciona ao final da lista item
    item.append(float(input('Digite o valor: ')))  # input() pede o valor, float() converte para número decimal, append() adiciona ao final da lista item
    mercado.append(item[:])  # append() adiciona uma CÓPIA da lista item ao final da lista mercado; usamos item[:] para copiar os valores e não apagar depois
    item.clear()  # clear() limpa a lista item, para que ela possa ser usada novamente na próxima volta do laço

print(mercado)  # Mostra na tela a lista mercado, que contém todas as listas de produtos cadastradas

#outra opçao abaixo mais simples e mais fácil do mesmo exercicio

for i in range(3):
    nome = input('Digite o nome do item: ')
    qtd = int(input('Digite a quantidade: '))
    valor = float(input('Digite o valor: '))
    mercado.append([nome, qtd, valor])
print(mercado)