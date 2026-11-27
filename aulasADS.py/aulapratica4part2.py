#AULA PRATICA 4 PARTE 2 
#Escreva um algoritmo que leia um valor e que imprima a quantidade de células necessárias 
#para pagar esse mesmo valor. Para simplificar:
#vamos trabalhar apenas com valores inteiros e com cédulas de R$100, 50, 20, 10, 5 e 1

valor= int(input("Digite um valor em R$: ")) # Pede para o usuário digitar, converte para número inteiro (int) e guarda na variável 'valor'

while True: # Inicia um loop infinito. Ele só vai parar quando encontrar um comando 'break'.
    if valor >=100: # Verifica: O valor atual é maior ou igual a 100?
        cont100= valor // 100 # Faz a divisão inteira. Ex: 250 // 100 dá 2. Guarda quantas notas de 100 cabem.
        valor = valor - cont100 * 100 # Atualiza o valor restante. Subtrai o que já "pagamos" com as notas de 100.
        print(f"Cédulas de 100: {cont100}") # Mostra na tela quantas notas de 100 foram usadas.
        if not valor: # Truque do Python: Se 'valor' for 0, isso vira Verdadeiro. Significa: "Se não sobrou nada..."
            break # ...para o loop imediatamente (encerra o programa).

    if valor >= 50: 
        cont50 = valor // 50
        valor = valor - cont50 *50
        print(f"cédulas de 50: {cont50}")
        if not valor:
            break

    if valor >= 20:
        cont20 = valor // 20
        valor = valor - cont20 *20
        print(f"cédulas de 20: {cont20}")
        if not valor:
            break

    if valor >= 10:
        cont10 = valor // 10
        valor = valor - cont10 *10
        print(f"cédulas de 10: {cont10}")
        if not valor:
            break


    if valor >= 5:
        cont5 = valor // 5
        valor = valor - cont5 *5
        print(f"cédulas de 5: {cont5}")
        if not valor:
            break

    if valor:
        cont1= valor
        print(f"cédulas de 1: {cont1}")
        break

#VERSAO MAIS PRATICA E REDUZIDA USANDO O FOR
# 1. LISTA: Criamos uma lista com todas as notas disponíveis.
# Se precisar adicionar uma nota de 200, basta colocar '200' no começo dessa lista.
cedulas = [100, 50, 20, 10, 5, 1] 

valor = int(input("Digite um valor em R$: "))

# 2. LOOP: O 'for' vai passar por CADA item da lista 'cedulas', um por um.
# Na primeira volta, 'cedula' vale 100. Na segunda, vale 50, etc.
for cedula in cedulas:
    
    quantidade = valor // cedula  # 3. DIVISÃO: Descobre quantas notas daquele valor cabem.
    
    valor = valor % cedula        # 4. RESTO: O operador '%' pega o que SOBROU da divisão.
                                  # Isso substitui aquela conta: valor = valor - (quantidade * cedula)
    
    if quantidade > 0:            # 5. VERIFICAÇÃO: Só imprime se usarmos pelo menos 1 nota dessa.
        print(f"Cédulas de {cedula}: {quantidade}")
   