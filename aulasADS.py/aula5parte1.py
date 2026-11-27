#INICIO DA AULA 5 - PARTE 1 
#APRENDENDO SOBRE CRIAR FUNÇAO USANDO DEF

def mostrar(texto):
    print(texto)

mostrar("Oi, eu consegui entender!")

def criando(texto): #texto é a caixinha (parâmetro)
    print(texto) #print(texto) escreve na tela o conteúdo da caixinha
criando ("aqui eu estou chamando a funçao que criei") 
#Quando chama criando(...), você passa o conteúdo que quer colocar na caixinha


def sub(x, y): #Cria uma função chamada sub que recebe duas caixinhas: x e y
    res= x- y #Faz a conta de subtração: pega o valor de x e tira o valor de y
    print(res) #Mostra o resultado na tela
sub(100, 50) #aqui eu coloquei os numero que queria subtrair, e posso sempre alterar

#Cada vez que você quiser subtrair outros números, é só trocar 100 e 50.
#x e y são caixinhas: a função faz a conta com o que estiver dentro delas.

def mult(a,b,c):
    resp= a * b * c
    print(resp)
mult(45,50,7)

def soma3(x=0, y=0, z=0): #Se não passar algum número, ele vale 0. cada padráo vai ficar 0
    resp= x + y + z
    print(resp)
soma3(1,2,3)
soma3(10)