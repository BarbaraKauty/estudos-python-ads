#primeira aula prática com exercicios. EXPRESSOES ALGÉBRICAS
#Escreva as seguintes expressoes algébricas em linguagem Python:
#a) O somatório dos 5 primeiros números inteiros e positivos:
#b) A média entre, 23, 19, 31
#c) O número de vezes que 73 cabe em 403
#d) A sobra quando 403 é dividido por 73
#e) 2 elevado a 10² potencia 
#f) O valor absoluto da diferença entre 54 e 57
#g) O menor valor entre 34, 29, 31

print(1 + 2 + 3 + 4 +5) #QUESTAO A )

print((23 + 19 + 31) /3 ) #para calcular a média, nós somamos os números e dividimos pela quantidade.
#lembrando sempre de seguir as ordens de prioridade, tudo que está em parentese é contado primeiro!!! QUESTAO B)

print(403 // 73) #na QUESTAO C) nó apenas dividmos 403 por 73 e o resultado é quanto cabe!
#lembrando que // serve pra fazer a divisao apenas com numero inteiro, sem quebrar 5.1, fica exatos 5 com //

print(403 % 73) #pra saber quanto sobra é só colocar módulo (%) que é o resto da divisao de qaunto da 403 dividido(/) por 73
#QUESTAO D) solucionada. 

print( 2**10) #QUESTAO E) para elevar um numero é só lembrar dois sinais de potencia (**) 5**20 3**10 etc...

print(abs (54 - 57)) #QUESTAO F) 54 menos 57 da -3, fica negativo, só que quando pedimos o valor absoluto
#usamos abs() para que o valor que esteja negativo se torne absoluto. logo 54 - 57 fica como (3)

print(min (34, 29, 31)) #QUESTAO G) A funçao MIN (min) pega o menor valor do que estiver entre parenteses

#AGORA ABAIXO EXERCICIOS DE ATRIBUIÇAO
#Escreva as expressoes em python para 
#a) atribuir o valor inteiro 3 a variável a
#b) atribuir o valor 4 a variavel b
#c) atribuir a variavel c e o valor da expressao a*a + b *b

a=3
b=4
c= a * a + b * b # a ordem é mulplicaçao * primeiro quando nao a parenteses 
print(c)
#3 * 3 = 9 Agora resolvemos cada multiplicação:
#4 * 4 = 16
#9 + 16 = 25 E só depois fazemos a soma:
#ordem 1) parentes. / 2)multiplicaçao e divisao. / 3)soma e subtracao

#EXERCICIO COM STRING
#Execute as seguintes atribuiçoes
#s1 = "ant"
#s2 = "bat"
#s3 = "cod"

s1="ant"
s2="bat"
s3="cod"
#agora vamos utilizar operador de mais + e de multiplicaçao * para criar algumas saídas:

res=s1 + s2 + s3 #(aqui somamos para ficar com o nome das 3 variaveis juntas ant bat e cod)
print(res)

res= 10* s1 #aqui apenas pedimos para multiplicar 10 vezes a variavel chamada s1, que vai receber o nome ant 10 vezes repetidos
print(res)

res= (s1 + ' ') + 2 * (s2 + ' ') + 3 * (s3 + ' ')
print(res)

