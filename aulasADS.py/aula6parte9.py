#LISTA COM DICIONÁRIO FORMA DINAMICA

game = {}  # Cria um dicionário vazio chamado 'game'. Esse dicionário vai armazenar as informações de um único jogo.
games = []  # Cria uma lista vazia chamada 'games'. Essa lista vai armazenar todos os jogos (cada jogo é um dicionário).

for i in range(3):  # Inicia um loop que vai se repetir 3 vezes. 'i' será 0, 1 e 2. Cada repetição representa a entrada de um jogo.
    game['nome'] = input('Qual o nome do Jogo? ')  
    # Pede para o usuário digitar o nome do jogo.
    # O valor digitado pelo usuário é armazenado no dicionário 'game' na chave 'nome'.

    game['videogame'] = input('Para qual videogame ele foi lançado? ')  
    # Pede para o usuário digitar para qual videogame o jogo foi lançado.
    # Armazena no dicionário 'game' na chave 'videogame'.

    game['ano'] = input('Qual o ano de lançamento')  
    # Pede para o usuário digitar o ano de lançamento do jogo.
    # Armazena no dicionário 'game' na chave 'ano'.

    games.append(game.copy())  
    # Adiciona uma **cópia do dicionário 'game'** na lista 'games'.
    # Usamos 'copy()' porque se não usássemos, todas as entradas na lista apontariam para o mesmo dicionário.
    # Com 'copy()', cada jogo na lista é independente.

print('-' * 20)  
# Imprime uma linha de 20 traços para separar visualmente a entrada de dados da saída.
# O '*' aqui multiplica a string '-' 20 vezes.

for jogos in games:  # Loop para percorrer cada dicionário dentro da lista 'games'. Cada dicionário representa um jogo.
    for chave, valor in jogos.items():  
        # 'jogos.items()' retorna cada par chave:valor do dicionário.
        # 'chave' vai receber o nome da chave ('nome', 'videogame', 'ano')
        # 'valor' vai receber o valor correspondente digitado pelo usuário.
        
        print(f'O campo {chave} tem o {valor}.')  
        # Imprime uma frase mostrando a chave e o valor do jogo.
        # Exemplo: "O campo nome tem o Super Mario."
#dicas importantes pra fixar 
#o for i in range(3) é um loop de repetiçao controlado pelo numero 3, podemos mudar para quantos jogos quisermos.
# sempre que voce quer guardar uma copia independente de um dicionario, use copy(). caso contrário, todas as entradas da lista seriam iguais no final.
#jogos.items() é a forma mais prática de pegar chave e valor juntos ara percorrer um dicionário