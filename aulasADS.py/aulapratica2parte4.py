#aula 3 continuacao pratica - tema - expressoes lógicas e algebra booleana, exercicios

#Um aluno para passar de ano precisa ser aprovado em todas as matérias que está cursando. 
#assuma que a média para a aprovaçao é a partir de 7 e que o aluno cursa 3 matérias somente. 
#Escreva um algoritmo que leia a nota final do aluno em cada matéria e informe, na tela, se ele passou de ano ou nao.

matematica= int (input("Digite sua nota em matemática: ")) # Lê a nota de matemática, converte para inteiro e armazena na variável 'matematica'
portugues= int (input ("Digite sua nota em portugues: "))# Lê a nota de português, converte para inteiro e armazena na variável 'portugues'
ingles= int (input("Digite sua nota em ingles: ")) # Lê a nota de inglês, converte para inteiro e armazena na variável 'ingles'

# A linha abaixo verifica, ao mesmo tempo, se as três notas são maiores ou iguais a 7.
# O operador lógico 'and' exige que TODAS as condições sejam verdadeiras para entrar no bloco do if.
if (matematica >=7) and (portugues >=7) and (ingles >=7):
   print("Parabéns, você foi aprovado! ") # Executado se TODAS as notas forem >= 7
else:
   print("Você foi reprovado. ")# Executado se QUALQUER UMA das notas for menor que 7