from tabulate import tabulate

def exibe_produto(produto):
    print(f'''
ID: {produto[0]} 
Nome: {produto[1]}
Quantidade em estoque: {produto[2]}
Preço unitário: {produto[3]}
''')
    
def produto_carrinho(produto, preco_total):
    print(f'''
ID: {produto[0]} 
Nome: {produto[1]}
Quantidade no carrinho: {produto[2]}
Preço unitário: {produto[3]}
Preço total: {preco_total}
''')
    
def nota_fiscal(num_cliente, data_compra, lista_compras, total_compras):
    cabecalho = ["Item", "Produto", "Quant.", "Preço", "Total"]
    total_itens = len(lista_compras)
    print(f'''
===========================
        Nota fiscal
===========================
          
Cliente {num_cliente}
Data: {data_compra}

{tabulate(lista_compras, headers=cabecalho, tablefmt='grid')}

Itens: {total_itens}
Total: {total_compras}
''')
    
def fechamento_caixa(clientes_atendidos, data_abertura, data_fechamento, total):
    cabecalho = ['Clientes', "Total"]

    print(f'''
Fechamento do caixa
Data de abertura: {data_abertura}
Data de fechamento: {data_fechamento}

{tabulate(clientes_atendidos, headers=cabecalho, tablefmt="grid")}      

Total de vendas: {total}
''')
    
def exibe_prod_sem_estoque(produtos_sem_estoque):
    print('Produtos sem estoque')
    for produto in produtos_sem_estoque:
        print(produto[1])