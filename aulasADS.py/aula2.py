s1 = "lógica de programaçao"
s1 = s1 + " E algoritmos" #concatenaçao
print(s1)

s1 = "A" + '-' * 20 + "B" #repetiçao com concatenaçao. pedi pra multiplicar 20 vezes o traço - e ele juntos os 3 textos, A + - 20 VEZES + B
print(s1)

nome = "Ana"
idade = 25
altura = 1.68

print("Meu nome é %s, tenho %d anos e minha altura é %.2f metros." % (nome, idade, altura))

#%s será substituído por nome

#%d será substituído por idade

#%.2f é o %f (decimal) formatado para mostrar 2 casas decimais

#O % fora da string indica que as variáveis estão sendo passadas para substituir os marcadores

nota_do_cabelo = 5.6
s1 = "A nota do seu cabelo é %f no nosso salao de beleza" % nota_do_cabelo
print(s1)
#criei uma variável chamada nota_de_cabelo. atribui o valor de 5.6 a essa variável. e usei %f que significa
#que eu criei uma variável de valor d eponto flutuando %f o F é float E NO FINAL EU CHAMEI essa variável

nota_das_unhas = 8.5
s1 = "A nota da sua unha é %.2f e a do seu cabelo foi de %f" % (nota_das_unhas, nota_do_cabelo)
print(s1)

nota = 8.5
disciplina = "Algoritmos"
s1 = "Voce tioru {} na disciplina de {}".format(nota, disciplina)
print (s1)

nota = 10 #o método f-string é esse aqui, ele é o mais moderno e prático, e oque será mais utilizado
media = 8.5 #eu criei 3 variavéis e apenas chamei elas usando f e chaves
disciplina = "Lógica de p"
s1 = f"A sua nota é {nota} e sua média final é {media} na disciplina de {disciplina}"
print(s1)

profissao = "programadora"
salario = 5350
idade = 29
experiencia = 5
meuteste = f"Minha profissao é {profissao}, e eu ganho {int(salario)}, tendo {idade} anos. E {experiencia} anos de experiencia."
print(meuteste)

meutestee= "apenas teste de contagem pra tentar pegar apenas as palavras do índice do 0 terminando no 10"
print(meutestee[0:20]) # nao esquecer que precisa ser assim [ : ] prqa funcionar!
#podemos descobrir o tamanho da cadeia de caracteres com uma funçao chamada len.

testedelen= "esse é um teste para descobrir como funciona a funçao length (len)"
tamanho= len (testedelen)
print (tamanho) #criei uma variavel chamada teste de len, usei a funcao len chamando o nome dessa avriavel e dei print
#resultado deu que tem 66 caracters no texto que escrevi dentro da variavel testedelen