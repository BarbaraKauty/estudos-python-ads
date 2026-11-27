#INICIO AULA PRATICA DA AULA 5 - PARTE 1

#Docstrings - sao strings inseridas dentro do nosso código Python que explicam o funcionamento dele
# a string (ou seja, texto) é colocada na primeira linha da definiçao de uma funçao.

#exemplo vamos criar uma docstring disso aqui abaixo:
#def soma(x=0, y=0, z=0):
#    """
  #  Faz a soma de até três números inteiros ou floats.
    
   # Argumentos:
   # x, y, z -- números a serem somados (padrão é 0)
   # """
 #   return x + y + z

#print(soma(3, 2))
#help(soma)

#EXERCICIO 1 
# Escreva uma funçao que calcule o fatorial de um número recebido como parâmetro e retorne o seu resultado
#Faça uma validaçao dos dados por meio de uma outra funçao, permitindo que somente valores positivos sejam aceitos
#crie o help da sua funçao



def valida_int(pergunta, min, max):
    x= int(input(pergunta))
    while((x < min) or (x > max)):
        x = int(input(pergunta))
    return x

def fatorial(num):
    """
    Funçao que calulca a fatorial de um número inteiro.
    """

    fat = 1
    if num ==0: 
        return fat
    for i in range (1, num + 1, 1):
        fat *= i
    return fat


x= valida_int("Digite um valor para calcularmos a fatorial: ", 0, 99999)
print(f"{x}! = {fatorial(x)}")
help(fatorial)
    

#ABAIXO O MESMO CÓDIGO COMENTADO PRA SE LEMBRAR PRA QUE SERVE CADA COISINHA
# --- PARTE 1: ENSINANDO O COMPUTADOR (FUNÇÕES) ---

# 'def' serve para "definir" (ensinar) um comando novo que não existe no Python.
# Esse comando se chama 'valida_int' e ele precisa de 3 informações para funcionar.
def valida_int(pergunta, min, max):
    # 'input' mostra o texto na tela e espera você digitar.
    # 'int' serve para dizer ao Python: "O que ela digitar é um número inteiro, não apenas um texto".
    # 'x =' é o nome da "caixinha" (variável) onde vamos guardar esse número.
    x = int(input(pergunta))
    
    # 'while' significa "ENQUANTO". É um vigia que não deixa o programa seguir se o valor estiver errado.
    # Ele confere: "Enquanto o número (x) for menor que o mínimo OU o número (x) for maior que o máximo..."
    while((x < min) or (x > max)):
        # Se entrar aqui, o vigia pede para digitar de novo até você acertar.
        x = int(input(pergunta))
        
    # 'return' serve para o comando "entregar" o resultado final para quem pediu.
    return x

# Aqui estamos ensinando outro comando: 'fatorial'. Ele precisa de um número ('num') para trabalhar.
def fatorial(num):
    """
    Isso aqui entre aspas é a Docstring. É o "manual de instruções" desse comando.
    """

    # Criamos uma caixinha chamada 'fat' começando com o valor 1 (porque vamos multiplicar).
    fat = 1
    
    # 'if' significa "SE". É uma condição.
    # "Se o número que você digitou for igual a 0..."
    if num == 0: 
        # O resultado do fatorial de 0 é sempre 1. Então ele já "entrega" (return) o resultado 1 aqui.
        return fat
    
    # 'for' é uma máquina de repetição automática.
    # 'i' é um contador que vai mudando de valor a cada volta.
    # 'range(1, num + 1, 1)' diz: "Comece no 1, vá até o número escolhido, pulando de 1 em 1".
    for i in range (1, num + 1, 1):
        # 'fat *= i' é o cálculo: "O novo valor de fat é o valor antigo multiplicado pelo contador i".
        # Exemplo: se i for 2, ele faz 1x2. Se depois i for 3, ele faz 2x3... e assim vai.
        fat *= i
        
    # Quando a máquina de repetição (for) termina, o 'return' entrega o valor final da conta.
    return fat


# --- PARTE 2: EXECUTANDO O PROGRAMA (ONDE A MÁGICA ACONTECE) ---

# Aqui chamamos o comando que ensinamos lá em cima. 
# O resultado que ele "entregar" (return) vai ser guardado nessa nova caixinha 'x'.
x = valida_int("Digite um valor para calcularmos a fatorial: ", 0, 99999)

# 'print' mostra o resultado na tela.
# O 'f' antes das aspas serve para podermos colocar as caixinhas {x} e {fatorial(x)} direto no texto.
print(f"{x}! = {fatorial(x)}")

# 'help' é um comando do próprio Python que lê aquele "manual de instruções" (docstring) que escrevemos.
help(fatorial)
