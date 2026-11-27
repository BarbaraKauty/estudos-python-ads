#aula 7 - pratica - exercicios 3
#Crie um programa para ler o nome, o ano de nascimento e sexo de diferentes pessoas
#amazene os dados em um dicionário com listas
#ao encerrar o cadastro, apresente:
 #o total de cadastros efetuados
#a média das idades das pessoas
#uma lista de mulheres com menos de 30 anos
#uma lista de homens com idade acima da média

from datetime import date  # para pegar o ano atual e calcular idade automaticamente

cadastro = {'nome': [], 'sexo': [], 'ano': []}  # dicionário com listas para armazenar os dados

while True:
    terminar = input('Deseja cadastrar uma pessoa? [S/N]: ')
    if terminar.upper() == 'N':  # se digitar N, encerra o cadastro
        break
    if terminar.upper() != 'S':  # se digitar algo diferente de S ou N, pede novamente
        print('Digite S para SIM ou N para NÃO')
        continue

    nome = input('Qual o nome? ')  # pede o nome
    sexo = input('Qual o sexo? [M/F]: ').upper()  # pede o sexo e transforma em maiúsculo
    ano = int(input('Qual o ano de nascimento? '))  # pede o ano de nascimento

    # adiciona os dados no dicionário
    cadastro['nome'].append(nome)
    cadastro['sexo'].append(sexo)
    cadastro['ano'].append(ano)

# ----------------- Processamento dos dados -----------------
total_cadastros = len(cadastro['nome'])  # total de pessoas cadastradas
ano_atual = date.today().year  # pega o ano atual
idades = [ano_atual - ano for ano in cadastro['ano']]  # calcula idade de cada pessoa
media_idade = sum(idades) / total_cadastros  # média de idade

# lista de mulheres com menos de 30 anos
mulheres_menos_30 = [cadastro['nome'][i] for i in range(total_cadastros)
                     if cadastro['sexo'][i] == 'F' and idades[i] < 30]

# lista de homens com idade acima da média
homens_acima_media = [cadastro['nome'][i] for i in range(total_cadastros)
                      if cadastro['sexo'][i] == 'M' and idades[i] > media_idade]

# ----------------- Resultados -----------------
print(f'\nTotal de cadastros efetuados: {total_cadastros}')
print(f'Média das idades: {media_idade:.1f} anos')
print(f'Mulheres com menos de 30 anos: {mulheres_menos_30}')
print(f'Homens com idade acima da média: {homens_acima_media}')
