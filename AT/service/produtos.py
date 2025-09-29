from utils.csv_utils import ler_csv
from utils.csv_utils import converte_para_lista
from utils.csv_utils import converte_para_df
from utils.csv_utils import salvar_csv

def carregar_produtos(path="data/produtos.csv"):
    df = ler_csv(path)
    lista_produtos = converte_para_lista(df)
    return df, lista_produtos

def salvar_produtos(lista_produtos, df, csv):
    novo_df = converte_para_df(lista_produtos, df)
    salvar_csv(novo_df, csv)

def busca_produto(id, lista_produtos):
    return next(produto for produto in lista_produtos if produto[0] == id)

def adiciona_lista_sem_estoque(lista_produtos, produtos_sem_estoque):
    for produto in lista_produtos:
        if produto[2] <= 0:
            produtos_sem_estoque.append(produto)

