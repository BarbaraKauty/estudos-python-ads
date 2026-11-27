#AULA 5 FINAL - TEMA EXCEÇOES - TRY
#O try é uma estrutura do python, uma palvra reservada dessa linguagem que serve para tratamentos de erros.

#esse é um código SEM try
#x= int(input ("Digite um número: "))
#print(x)
#Se o usuário digitar abc por exemplo, O programa quebra e para tudo, porque "abc" não pode virar número.

#AGORA O CÓDIGO USANDO try - excepet
try:                                      # Diz ao Python: tente executar o código abaixo
    x = int(input("Digite um número: "))  # Tenta transformar o que o usuário digitou em número inteiro
    print(x)                              # Se der certo, imprime o número
except:                                   # Se acontecer QUALQUER erro no try
    print("Você digitou algo inválido")   # Mostra essa mensagem ao invés de quebrar o programa



i = 0                                      # Cria uma variável 'i' e inicia com 0 (contador de tentativas)
while True:                               # Cria um loop infinito (só para quando usar 'break')
    try:                                  # Diz ao Python: tente executar o código abaixo
        nome = input("Por favor digite o seu nome: ")  
                                          # Pede para o usuário digitar o nome e guarda na variável 'nome'
        
        ind = int(input("Digite um índice do seu nome digitado: "))  
                                          # Pede um número, tenta converter para inteiro e guarda em 'ind'
        
        print(nome[ind])                  # Mostra na tela a letra do nome que está na posição 'ind'
        
        break                             # Encerra o while se tudo deu certo (sem erro)

    except ValueError:                    # Executa se der erro ao converter para inteiro (ex: digitou letra)
        print("Oops! Nome inválido. Tente novamente...")  
                                          # Mostra mensagem avisando que houve erro de valor

    except IndexError:                    # Executa se o índice não existir no nome (ex: número maior que o tamanho)
        print("Oops! Índice inválido. Tente novamente...")  
                                          # Mostra mensagem avisando que o índice está fora do nome

    finally:                              # Executa SEMPRE, dando erro ou não
        print(f"Tentativa {i}")           # Mostra o número da tentativa atual
        i += 1                            # Soma 1 ao contador de tentativas
