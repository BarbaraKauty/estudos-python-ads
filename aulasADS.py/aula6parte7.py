#APRENDENDO SOBRE DICIONÁRIO

# Tupla: ('laptop', 'smartfone', 'carregador')
#Lista: ['laptop', 'smartfone', 'carregador']
# Dicionário: {'laptop' 1, 'smartfone' 2, 'carregador'3}

# ================================
# EXEMPLO COMPLETO DE LISTA, TUPLA E DICIONÁRIO EM PYTHON
# ================================

# -------- LISTA --------
# Lista é uma coleção de dados que PODE ser alterada (adicionar, remover, mudar valores)

lista_nomes = ["Ana", "Bruno", "Carlos"]  
# Criamos uma lista chamada lista_nomes com três nomes dentro

print(lista_nomes)  
# Mostra toda a lista na tela

print(lista_nomes[0])  
# Mostra o primeiro elemento da lista (posição 0)

lista_nomes.append("Daniela")  
# Adiciona o nome "Daniela" ao final da lista

print(lista_nomes)  
# Mostra a lista atualizada após adicionar um novo nome

lista_nomes[1] = "Beatriz"  
# Altera o nome que está na posição 1 (Bruno vira Beatriz)

print(lista_nomes)  
# Mostra a lista depois da alteração

# -------- TUPLA --------
# Tupla é uma coleção de dados que NÃO pode ser alterada depois de criada

tupla_cidades = ("São Paulo", "Rio de Janeiro", "Curitiba")  
# Criamos uma tupla com nomes de cidades

print(tupla_cidades)  
# Mostra toda a tupla na tela

print(tupla_cidades[2])  
# Mostra o elemento da posição 2 da tupla

# OBS: Não é possível alterar uma tupla
# Exemplo que daria erro:
# tupla_cidades[0] = "Belo Horizonte"

# -------- DICIONÁRIO --------
# Dicionário guarda dados em formato de chave e valor

aluno = {
    "nome": "Maria",  
    # A chave "nome" guarda o valor "Maria"

    "idade": 20,  
    # A chave "idade" guarda o valor 20

    "curso": "ADS"  
    # A chave "curso" guarda o valor "ADS"
}

print(aluno)  
# Mostra todo o dicionário

print(aluno["nome"])  
# Mostra apenas o valor da chave "nome"

aluno["idade"] = 21  
# Altera o valor da idade de 20 para 21

print(aluno)  
# Mostra o dicionário após a alteração

aluno["cidade"] = "Recife"  
# Adiciona uma nova chave chamada "cidade" com o valor "Recife"

print(aluno)  
# Mostra o dicionário final com a nova informação
