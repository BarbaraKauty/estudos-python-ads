#escreva uma rotina que crie uma borda ao redor de uma palavra, para destaca-lá como sendo um titulo.
#a rotina deve receber como parametro a palavra a ser destacada. o tamanho da caixa de texto deverá ser adaptavel.
# de acordo com o tamanho da palavra

#def borda (s1):
#    tam= len(s1)
#    if tam:
#        print('+','-' * tam, '+')
#        print('|', s1, '|')
#        print('+','-' * tam, '+')

#borda("Olá, mundo!")
#borda("Lógica de programaçao e algoritmo")

#ENTENDENDO SOBRE ESCOPO DE VARIÁVEIS PELA PRIMEIRA VEZ
#exemplo 1 global
#numero = 50   # variável criada FORA da função (global)

#def mostrar():
#    print(numero)   # consigo usar aqui dentro

#mostrar()
#print(numero)       # consigo usar aqui fora também

altura= 1.65 #variável global!
def exibir():
    print(altura)
exibir() #chamando a variavel que esta fora da funçao def

 #variável local!
def exibir():
    altura=2.0 #variavel dentro da funçao def, quando a funçao acabar, a variável some
    print(altura)
exibir() #chamando a variavel altura que esta dentro do local da funcao def

def mostrar():
    cor= "azul" # variável LOCAL (criada dentro da função)
    print(cor)  # funciona aqui dentro
mostrar()


x = 10  # variável GLOBAL
def func():
    x = 5   # variável LOCAL (mesmo nome!)
    print(x)
func()
print(x)


x = 10  # variável GLOBAL
def func():
    global x   # aviso pro Python: quero mexer na variável GLOBAL
    x = 5      # agora estou mudando a GLOBAL, não criando LOCAL
    print(x)
func()
print(x)


x = 30  # GLOBAL
def func():
    global x  # diz: "vou usar a GLOBAL, não criar LOCAL"
    x = 50     # agora muda a GLOBAL
    print(x)
func()      # imprime 5
print(x)    # imprime 5 → a GLOBAL mudou

#A linha global x diz para Python:“Essa variável dentro da função não é LOCAL, é a GLOBAL lá de fora”
#Então qualquer mudança vai afetar fora também

#Sem global → variáveis dentro da função não mexem nas de fora (LOCAL)
#Com global → variáveis dentro da função mexem nas de fora (GLOBAL)

a=20
def teste():
    global a #Quando você escreve global a, você está dizendo para o Python:
    #“Ei, Python! Eu NÃO quero criar uma nova variável a dentro da função.
     #Eu quero usar a mesma variável a que está fora da função.”
    a=100
    print(a)
teste()
print(a)  #Quando você usa global dentro da função, qualquer alteração feita nela muda o valor da variável de fora também.