# Função que calcula o total gasto no mercado
def iraomercado(gasolina, lanche, companhia):  # aqui você recebe os preços
    total = gasolina + lanche + companhia       # soma todos os valores
    return total                                # devolve o total para usar depois

# Função que classifica o gasto
def classificando(total):                        # recebe o total gasto
    if total < 50:                               # se total menor que 50
        return "barato"                          # devolve "barato"
    elif total < 100:                            # se total menor que 100
        return "médio"                           # devolve "médio"
    else:                                        # se não for nenhum dos casos acima
        return "caro"                            # devolve "caro"

# -----------------------------
# AQUI COMEÇA O PROGRAMA PRINCIPAL
# -----------------------------

# 1️⃣ Escolha os valores de cada item e preencha aqui
gasolina =25  # por exemplo: 25
lanche =15    # por exemplo: 15
companhia =30  # por exemplo: 30

# 2️⃣ Chame a função iraomercado e guarde o total
total_gasto = iraomercado(gasolina, lanche, companhia)

# 3️⃣ Chame a função classificando para saber se foi barato, médio ou caro
classe = classificando(total_gasto)

# 4️⃣ Mostre os resultados na tela
print("Total gasto:", total_gasto)
print("Classificação do gasto:", classe)
