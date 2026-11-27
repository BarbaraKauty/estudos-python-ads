#Crie uma variável de string (ou seja de texto) que receba uma frase qualquer. Crie uma segunda variável 
#agora contendo a metade da string digitada. E imprima na tela apenas os dois últimos caracteres da segunda variável do tipo string

#esse aqui é o jeito que eu fiz
s1=("Eu estou amando a experiência de programar.")
s2len=s1
tamanho= len(s1) #funcao para saber quanto tem no texto da variavel s1
print(tamanho)

s3=(s1[17:43]) #isso aqui vai mostrar da metade do texto s1 até o final dele
print(s3)

s3=(s1[41:43])
print(s3)


#esse aqui é o modo do chat gpt
# Variável de string com uma frase qualquer
s1 = "Eu estou amando a experiência de programar."

# 1. Descobrir o tamanho total da frase
tamanho = len(s1)

# 2. Calcular a metade do tamanho
meio = tamanho // 2

# 3. Criar a segunda variável contendo a metade da frase
s2 = s1[:meio]

# 4. Pegar os dois últimos caracteres da metade da frase
ultimos = s2[-2:]

# 5. Mostrar o resultado final
print("Frase inteira:", s1)
print("Metade da frase:", s2)
print("Dois últimos caracteres da metade:", ultimos)

#ESSE AQUI É O MODO QUE O PROFESSOR FEZ NO VIDEO:
frase= input("Digite uma frase:  ")
tam = len(frase)

frase2= frase[:int(tam/2)]
print(frase2[-2:])
