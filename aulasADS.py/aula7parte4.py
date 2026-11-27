#aula 7 pratica parte 4 exercicio 2
#CRIE UM JOGO DE PEDRA, PAPEL OU TESOURA.
# VOCE DEVERÁ JOGAR CONTRA O COMPUTADOR
#VOCE IRÁ SEMPRE ESCOLHER UMA DAS OPÇOES: 1 - PEDRA, 2-PAPEL, 3- TESOURA
#O COMPUTADOR IRÁ SEMPRE SORTEAR UM NÚMERO DE 1 ATÉ 3 PARA JOGAR
# ARMAZENE TODOS OS RESULTADOS EM UMA LISTA E, NO FINAL, APRESENTE O VENCEDOR
#ENCERRE O PROGRAMA AO DIGITAR ZERO!

import random  # importa a biblioteca random, que permite gerar números aleatórios (usado para a jogada do computador)

# função para validar entrada do usuário
def valida_int(pergunta, min, max):
    x = int(input(pergunta))  # pede um número ao usuário e converte para inteiro
    while((x < min) or (x > max)):  # enquanto o número estiver fora do intervalo permitido
        x = int(input(pergunta))    # pede novamente
    return x  # retorna o número válido digitado pelo usuário

# função que define quem venceu a rodada
def vencedor(jogador1, jogador2):
    global v1, v2, empate  # acessa as variáveis globais para atualizar o placar
    if jogador1 == 1:  # se o jogador escolheu PEDRA
        if jogador2 == 1:  # se o computador escolheu PEDRA
            empate += 1  # aumenta o contador de empates
        elif jogador2 == 2:  # se o computador escolheu PAPEL
            v2 += 1  # vitória do computador
        elif jogador2 == 3:  # se o computador escolheu TESOURA
            v1 += 1  # vitória do jogador

    elif jogador1 == 2:  # se o jogador escolheu PAPEL
        if jogador2 == 1:  # computador escolheu PEDRA
            v1 += 1  # vitória do jogador
        elif jogador2 == 2:  # computador escolheu PAPEL
            empate += 1  # empate
        elif jogador2 == 3:  # computador escolheu TESOURA
            v2 += 1  # vitória do computador

    elif jogador1 == 3:  # se o jogador escolheu TESOURA
        if jogador2 == 1:  # computador escolheu PEDRA
            v2 += 1  # vitória do computador
        elif jogador2 == 2:  # computador escolheu PAPEL
            v1 += 1  # vitória do jogador
        elif jogador2 == 3:  # computador escolheu TESOURA
            empate += 1  # empate

    resultados = [v1, v2, empate]  # cria uma lista com os resultados atualizados
    return resultados  # retorna a lista de resultados

# ----------------- PROGRAMA PRINCIPAL -----------------

print('JOKENPO')  # imprime o título do jogo
print('1 - Pedra')  # opções para o jogador
print('2 - Papel')
print('3 - Tesoura')

jogadas = []  # lista para armazenar todas as jogadas do jogo
resultados = []  # lista para armazenar o placar final a cada rodada
v1 = 0  # contador de vitórias do jogador 1
v2 = 0  # contador de vitórias do computador
empate = 0  # contador de empates

while True:  # laço principal que repete o jogo até o jogador digitar 0
    j1 = valida_int('Escolha sua jogada: ', 0, 3)  # solicita a jogada do jogador e valida
    if not j1:  # se o jogador digitar 0, encerra o laço
        break
    j2 = random.randint(1,3)  # computador escolhe um número aleatório de 1 a 3
    jogadas.append([j1, j2])  # adiciona a jogada (jogador e computador) na lista de jogadas
    resultados = vencedor(j1, j2)  # atualiza o placar chamando a função vencedor

# ----------------- MOSTRAR TODAS AS JOGADAS -----------------
for jogada in jogadas:  # percorre cada jogada armazenada
   for dado in jogada:  # percorre cada valor da jogada (jogador e computador)
      print(dado, end=' ')  # imprime os valores lado a lado sem pular linha
   print()  # pula uma linha para separar as jogadas

# ----------------- MOSTRAR RESULTADOS FINAIS -----------------
print(f'Número de vitórias do jogador 1: {resultados[0]}')  # mostra vitórias do jogador
print(f'Número de vitórias do jogador 2: {resultados[1]}')  # mostra vitórias do computador
print(f'Número de empates: {resultados[2]}')  # mostra número de empates


#FLUXOGRAMA DO CÓDIGO ACIMA PRA ENTENDER MELHOR
#INÍCIO
#   │
#   ▼
#IMPRIME MENU (1-Pedra, 2-Papel, 3-Tesoura, 0-Sair)
#  │
#   ▼
#LOOP INFINITO:
#   │
#   ├─> PEDIDO DE JOGADA (0 a 3)
#   │       │
#   │       ├─> SE DIGITOU 0 → SAIR DO LOOP
#   │       │
#   │       └─> SE NÃO, continua
#   │
#   ├─> COMPUTADOR ESCOLHE ALEATORIAMENTE (1 a 3)
#   │
#   ├─> ARMAZENA JOGADA NA LISTA
#   │
#   ├─> CHAMA FUNÇÃO VENCEDOR
#   │       │
#   │       ├─> COMPARA JOGADOR VS COMPUTADOR
#   │       ├─> ATUALIZA CONTADORES (v1, v2, empate)
#   │       └─> RETORNA RESULTADOS
#   │
#   └─> REPETE LOOP
#   │
#FIM DO LOOP
#   │
#IMPRIME TODAS AS JOGADAS
#IMPRIME RESULTADOS FINAIS (Vitórias do Jogador, Computador e Empates)
#   │
#FIM
