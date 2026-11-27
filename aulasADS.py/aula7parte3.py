#AULA 7 PRATICA PARTE 3 - EXERCICIOS DE FIXAÇAO

#ESCREVA UM ALGORITMO QUE CRIE UMA TUPLA COM PALAVRAS. ENCONTRE DENTRO DESSA TUPLA AS VOGAIS DE CADA PALAVRA.
#FAÇA UM PRINT NA TELA COM O NOME DA PALAVRA E SUAS RESPECTIVAS VOGAIS

palavras = ('segunda','terça', 'quarta', 'quinta', 'sexta','sabado', 'domingo','feriados','férias','viagens') #aqui temos a tupla sempre tuplas com ()
for palavra in palavras: #esse primeiro laço for pega palavra
    print(f'\nPalavra: {palavra.upper()}. Vogais: ')
    for letra in palavra: # segungo laço pega a letra dentro da palavra
        if letra.lower() in 'aeiou': #aqui vamos converter tudo pra minúsculo usando o lower, método de strings
            print(letra.upper(), end='  ')
