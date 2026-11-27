def organizar_bolsa(bolsa):
    bolsa = list(bolsa)
    # Converte a tupla em lista

    bolsa.append("perfume")
    # Adiciona no final

    bolsa.insert(3, "espelho")
    # Insere em posição específica

    bolsa.remove("teste")
    # Remove um item

    return bolsa
    # Devolve a lista pronta


def exibir_itens_bolsa(bolsa):
    print("Itens da bolsa:")
    for item in bolsa:
        print(f"- {item}")


bolsa = ("batom", "celular", "carteira", "óculos", "teste", "carteira", "chaves")

bolsa = organizar_bolsa(bolsa)
# A bolsa agora já está organizada

exibir_itens_bolsa(bolsa)
