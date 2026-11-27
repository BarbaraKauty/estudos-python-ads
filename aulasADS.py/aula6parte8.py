#AULA 6 PARTE 8 - LISTA COM DICIONÁRIOS

games = []
game1 = { 'nome': 'Super Mario',
         'videogame': 'Super Nintendo',
         'ano': 1990}

game2 = { 'nome': 'Zelda Oacrina of Time',
         'videogame': 'Nintendo 64',
         'ano': 1998
         }

game3 = { 'nome': 'Pokemon Yellow',
         'videogame': 'Game boy',
          'ano': 1999}

games = [game1, game2, game3]
print(games)

#Dicionário com listas

games = {'nome': ['Super Mario', 'Zelda Ocarina of Time', 'Pokemon Yellow'],
                  'videogame': ['super nintendo', 'Nintendo 64', 'Game Boy'],
                'ano': [1990, 1998, 1999]
}
print(games)