from view.menu import menu_caixa
from view.menu import menu_atendimento
from view.menu import menu_carrinho
from view.produtos_view import exibe_produto
from service.produtos import carregar_produtos
from service.produtos import salvar_produtos
from service.produtos import busca_produto
from utils.calculo_compras import calcula_compra
from view.produtos_view import nota_fiscal
from utils.data import retorna_data_atual
from utils.calculo_compras import calcula_total
from utils.calculo_compras import calcula_fechamento
from view.produtos_view import fechamento_caixa
from view.produtos_view import exibe_prod_sem_estoque
from service.produtos import adiciona_lista_sem_estoque

def iniciar_sistema():
    contador_clientes = 0
    clientes_atendidos = []
    df, lista_produtos = carregar_produtos()
    data_abertura = retorna_data_atual()
    path = "data/produtos.csv"
    produtos_sem_estoque = []
    while True:
        menu_caixa()

        while True:
            try:
                opcao = int(input("Digite uma opção(1-2): "))
                if opcao not in [1,2]:
                    print("Opção inválida! Escolha de 1 a 2")
                    continue
                break
            except ValueError:
                print("A opção escolhida deve ser um valor numérico")
            
        match opcao:
            case 1:
                contador_clientes = exibir_menu_atendimento(contador_clientes, lista_produtos, clientes_atendidos)
            case 2:
                data_fechamento = retorna_data_atual()
                salvar_produtos(lista_produtos, df, path)
                total_fechamento = calcula_fechamento(clientes_atendidos)
                fechamento_caixa(clientes_atendidos, data_abertura, data_fechamento, total_fechamento)
                adiciona_lista_sem_estoque(lista_produtos, produtos_sem_estoque)
                exibe_prod_sem_estoque(produtos_sem_estoque)
                break


def exibir_menu_atendimento(contador_clientes, lista_produtos, clientes_atendidos):
    while True:
        contador_clientes += 1
        menu_atendimento(contador_clientes)

        while True:
            try:
                opcao = int(input("Digite uma opção(1-2): "))
                if opcao not in [1,2]:
                    print("Opção inválida! Escolha de 1 a 2")
                    continue
                break
            except ValueError:
                print("A opção escolhida deve ser um valor numérico")
            
        match opcao:
            case 1:
                atendimento(contador_clientes, lista_produtos, clientes_atendidos)
            case 2:
                return contador_clientes

def atendimento(contador_clientes, lista_produtos,clientes_atendidos):
    lista_compras = []
    data_atual = retorna_data_atual()

    while True:
        menu_carrinho()
        while True:
            try:
                opcao = int(input("Digite uma opção(1-2): "))
                if opcao not in [1,2]:
                    print("Opção inválida! Escolha de 1 a 2")
                    continue
                break
            except ValueError:
                print("A opção escolhida deve ser um valor numérico")

        match opcao:
            case 1:
                adicionar_item(lista_compras, lista_produtos)
            case 2:
                total_compras = calcula_total(lista_compras)
                nota_fiscal(contador_clientes, data_atual, lista_compras, total_compras)
                
                if len(lista_compras) > 0:
                    cliente = "Cliente " + str(contador_clientes)
                    dados_compra = [cliente, total_compras]
                    clientes_atendidos.append(dados_compra)
                return 

def adicionar_item(lista_compras, lista_produtos):
    while True:
        while True:
            try:
                id = int(input("Digite o ID do produto desejado (1-5): "))
                if id < 1 or id > 5:
                    print("Opção inválida! Digite um número entre 1 e 5.")
                    continue
                break  
            except ValueError:
                print("Digite um valor numérico inteiro.")

        if all(produto[0] != id for produto in lista_produtos):
            print("Produto não encontrado")
            break

        produto = busca_produto(id, lista_produtos) 
        index = lista_produtos.index(produto)
        exibe_produto(produto)

        quantidade = int(input("Digite a quantidade desejada: "))

        if quantidade <= 0:
            print("Erro: quantidade deve ser maior que zero")
            continue
        
        produto_comprado = produto.copy()
        produto_comprado[2] = quantidade
        total = calcula_compra(produto_comprado[3], produto_comprado[2])

        produto_comprado.append(total)
        lista_compras.append(produto_comprado)
        lista_produtos[index][2] -= quantidade

        return lista_compras
            
        
