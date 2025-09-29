import pandas as pd

def ler_csv(csv):
    try:
        return pd.read_csv(csv, encoding="utf-8", index_col=None)
    except:
        raise("Arquivo não encontrado")

def salvar_csv(df, csv):
    df.to_csv(csv, index=False)

def converte_para_df(dados, df):
    df_novo = pd.DataFrame(dados, columns=df.columns).reset_index(drop=True)
    return df_novo

def converte_para_lista(df):
    return df.values.tolist()