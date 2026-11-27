#APRENDENDO INICIO - SOBRE RETORNO DE VALORES EM FUNÇOES - FUNÇAO RETURN

#def nome_da_funcao(parametros):
    # código que faz algo
#    return valor  # devolve o valor e encerra a função

#def inicia a funçao
# nome_da_funçao é o nome que voce escolhe
#(parametros) sáo os dados que a funçao recebe (pode ser vazio)
#a linha do código dentro da funçao deve ter um espaço a mais que a linha do def (identaçao)
#returno vem dentro da funçao, coma  mesma identaçao do código
#Você pode ter vários return em diferentes condições, mas só um deles será executado


def dobro(a):          # Cria uma função chamada 'dobro' que recebe um número 'a'
    return a * 2       # Calcula o dobro de 'n' e devolve esse valor para quem chamou a função

x = dobro(10)           # Chama a função 'dobro' passando 10, a função devolve 2, que é guardado em 'x'
y = x + 3              # Soma 3 ao valor que veio da função (10), resultado é 13 e guarda em 'y'
print(y)               # Mostra na tela o valor de 'y', que é 13


def soma3(x=0, y=0, z=0):      # Cria uma função chamada 'soma3' que recebe 3 números. Se não passar nenhum valor, cada um vale 0 por padrão
    res = x + y + z             # Soma os três números recebidos e guarda o resultado na variável 'res'
    return res                   # Devolve o valor de 'res' para quem chamou a função

retornado = soma3(2, 2, 2)     # Chama a função 'soma3' passando 2, 2 e 2; a função devolve 6, que é guardado na variável 'retornado'
print(retornado)                # Mostra na tela o valor de 'retornado', que é 6


#EXERCICIO; escreva uma funçao para validar uma string. Essa funçao recebe como parâmetro a string, o número mínimo e máximo de caracteres.
#Retorne verdadeiro se o tamanho da string estiver entre os valores de mínimo e máximo, e falso, caso contrário.

def valida_string(pergunta, min, max):        # Cria uma função chamada 'valida_string' que recebe: 
                                              # 'pergunta' (mensagem que será mostrada ao usuário), 
                                              # 'min' (tamanho mínimo) e 'max' (tamanho máximo)

    s1 = input(pergunta)                      # Mostra a pergunta na tela e guarda o que o usuário digitou na variável 's1'
    tam = len(s1)                             # Calcula o tamanho da string digitada e guarda em 'tam'

    while ((tam < min) or (tam > max)):       # Enquanto o tamanho da string for menor que min ou maior que max, repete: (ISSO É UM LAÇO)
        s1 = input(pergunta)                  # Pergunta novamente ao usuário
        tam = len(s1)                         # Atualiza o tamanho da nova string digitada

    return s1                                 # Quando o tamanho estiver entre min e max, devolve a string digitada para quem chamou a função

x = valida_string("Digite uma string: ", 10, 30)   # Chama a função 'valida_string' com pergunta "Digite uma string: ", tamanho mínimo 10 e máximo 30
                                                    # O valor digitado e validado será guardado na variável 'x'

print("Você digitou a string: {}. \n Dado válido. Encerrando o programa...".format(x))  # Mostra na tela a string que o usuário digitou e confirma que é válida


#um exemplo mais básico de como funciona return e como usar ele de novo depois
def criar_mensagem(nome):                     # Cria uma função chamada 'criar_mensagem' que recebe um parâmetro 'nome'
    mensagem = "Olá, " + nome + "!"           # Dentro da função, cria uma string juntando "Olá, " com o nome recebido e adiciona "!" no final
    return mensagem                            # Envia o valor da variável 'mensagem' para fora da função, para quem chamou

x = criar_mensagem("Rafa")                    # Chama a função passando o nome "Rafa"; o return devolve "Olá, Rafa!" e guarda em 'x'
print(x)                                      # Mostra na tela o valor que veio da função, que é "Olá, Rafa!"

y = x + " Seja bem-vinda!"                    # Pega o valor que veio da função (x = "Olá, Rafa!") e adiciona mais texto, formando "Olá, Rafa! Seja bem-vinda!"
print(y)                                      # Mostra na tela a nova mensagem combinada: "Olá, Rafa! Seja bem-vinda!"

# Chamando a função de novo com outro nome e usando o return diretamente dentro do print
print(criar_mensagem("Ana").upper())          # Chama a função passando "Ana", devolve "Olá, Ana!", e transforma toda a string em maiúsculas antes de imprimir

#obs: o .upper() é um método de string.
#Transforma todas as letras da string em maiúsculas.