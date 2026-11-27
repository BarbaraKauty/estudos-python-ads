#Aula 3 de lógica e algoritmo - tema condicao composta (else/se náo) - exercicios praticos

rafa= int(input("Digite um valor inteiro: "))
peixoto= int(input("Digite um segundo valor inteiro: "))

if (rafa >= peixoto): #se essa condicao for verdadeira ai sim executo o primeiro if, se for falsa a segunda else
    print("O primeiro valor é maior que o segundo")
else:
    print("O segundo valor é maior que o segundo")


#segundo exercicio
#desenvolva um programa que leia um valor inteiro e descubra se ele é par ou ímpar
a= int(input("Digite um valor inteiro"))
if (a % 2 == 0): #lembrando esse simbolo % é de resto da divisao. e esse == é de igual igual
    print("o número é par!")
else:
    print("o numero é impar!")
    
#IMPORTANTE E TEM Q GRAVAR: VERIFICAR SE É PAR OU ÍMPAR:
#se pegarmos qualquer número inteiro e dividirmos por 2 e pegarmos o resto dessa divisao
#o resto dessa divisao sera sempre 0 ou 1 (zero ou um)
#SE O NÚMERO FOR (PAR) O RESTO DA DIVISAO É SEMPRE ZERO 0
#SE O NUMERO FOR (ÍMPAR) O RESTO DA DIVISAO É SEMPRE UM 1
     