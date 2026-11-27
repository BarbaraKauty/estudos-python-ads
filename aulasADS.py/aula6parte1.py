#Inicio da aula 6 de lógica de programaçao e algoritmos.
#criaçao de uma tupla
#a tupla é imutável, depois de criálas, nao pode mudar nada. ela nao permite que nada seja alterado

#mochila=("Machado", "camisa", "Bacon", "abacate")
#print(mochila)
#print(mochila[0])

#Exercicio desempacotamento de parametros em funçoes
#suponha que vocë quer realizar o somatório de diversos valores, porém náo sabe quantos valores seráo somados. poder ser 2, 10 ou 1000.
#como criar uma funçao capaz de receber um número táo variável de parametros?

# Criando uma lista vazia para armazenar as notas dos alunos
notas = []  # Lista vazia que vai guardar os números digitados pelo usuário

# Laço para pedir ao usuário 5 notas
for i in range(5):  # 'i' vai de 0 a 4, repetindo o laço 5 vezes
    nota = float(input("Digite a nota do aluno: "))  # Pede ao usuário uma nota e converte para número decimal
    notas.append(nota)  # Adiciona a nota digitada na lista 'notas'

# Função para calcular a média das notas
def calcular_media(lista):  # Define uma função chamada 'calcular_media' que recebe uma lista
    soma = 0  # Cria variável 'soma' para guardar a soma dos números
    for n in lista:  # Percorre cada número da lista
        soma += n  # Adiciona cada número à variável 'soma'
    media = soma / len(lista)  # Calcula a média dividindo a soma pelo total de elementos da lista
    return media  # Retorna o valor da média para quem chamou a função

# Chamando a função para calcular a média
media_alunos = calcular_media(notas)  # Chama a função e guarda o resultado na variável 'media_alunos'

# Verifica se o aluno está aprovado ou reprovado
if media_alunos >= 7:  # Se a média for maior ou igual a 7
    print("Aprovado")  # Mostra "Aprovado" na tela
else:  # Caso contrário
    print("Reprovado")  # Mostra "Reprovado" na tela

# Mostra a média calculada
print(f"A média das notas é: {media_alunos}")  # Mostra na tela o valor da média usando f-string

    