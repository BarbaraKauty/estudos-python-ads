#Exercicio ultimo da aula 5 de algoritmos e programaçao/
#usando try except

#def div():
    # Aqui estamos DEFININDO uma função chamada "div"
    # Função é um bloco de código que só executa quando é chamado
    # O nome "div" vem de divisão, mas poderia ser qualquer nome

    #try:
        # O try serve para "TENTAR" executar um bloco de código
        # Se acontecer algum erro dentro dele, o programa NÃO quebra
        # Em vez disso, ele pula para o except correspondente

    #    num1 = int(input("Digite um número: "))
        # input() pede um valor ao usuário (vem sempre como texto/string)
        # int() transforma esse texto em número inteiro
        # Esse valor convertido é guardado na variável num1
        # Pode dar erro se o usuário digitar algo que não seja número

    #    num2 = int(input("Digite um número: "))
        # Mesma coisa da linha de cima, mas agora guardamos em num2
        # Aqui também pode dar erro se não for número

    #    res = num1 / num2
        # Aqui acontece a divisão de num1 por num2
        # O resultado é guardado na variável res
        # Pode dar erro se num2 for 0 (divisão por zero)

    #except ZeroDivisionError:
        # Esse except é ESPECÍFICO para erro de divisão por zero
        # Ele só será executado se o usuário tentar dividir por 0

    #    print("Ops! erro de divisao por zero..")
        # Mostra uma mensagem explicando o erro para o usuário
        # Assim o programa não quebra e fica mais amigável

    #except:
        # Esse except é GENÉRICO
        # Ele captura QUALQUER outro erro que não seja divisão por zero
        # Exemplo: digitar letras em vez de números

    #    print("Algo de errado aconteceu...")
        # Mensagem genérica avisando que ocorreu algum erro

    #else:
        # O else só executa se NENHUM erro aconteceu no try
        # Ou seja: tudo deu certo, não entrou em nenhum except

    #    return res
        # Retorna o valor da divisão
        # Esse valor será enviado para quem chamou a função

    #finally:
        # O finally SEMPRE executa
        # Independente de ter dado erro ou não
        # Ele é usado normalmente para limpeza ou mensagens finais

    #    print("Executara sempre!")
        # Essa mensagem sempre aparece, não importa o que aconteça

#print(div())
# Aqui estamos CHAMANDO a função div()
# O valor que a função retornar (return res) será mostrado com print
# Se não houver return (por causa de erro), o print mostrará None


#EXEMPLO AINDA MAIS SIMPLES PRA APRENDER AQUI EMBAIXO
def pedir_numero_sorte():
    try:
        n = int(input("Digite um número de sorte: "))
        b = int(input("Digite seu segundo número de sorte: "))
        resp= n + b
        print(f"Aqui está o seu número da sorte definido! {resp} :")
    
    except:
        print("Isso não é um número.")

    finally:
        print("Programa finalizado")
# o try tenta, o except segura o erro e o finally sempre executa
pedir_numero_sorte()