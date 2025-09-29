def calcula_compra(preco, quantidade):
    return preco * quantidade

def calcula_total(lista_compras: list):
    total = 0
    for item in lista_compras:
        total += item[4]

    return total

def calcula_fechamento(cliente_atendidos):
    total = 0
    for compra in cliente_atendidos:
        total += compra[1]

    return total