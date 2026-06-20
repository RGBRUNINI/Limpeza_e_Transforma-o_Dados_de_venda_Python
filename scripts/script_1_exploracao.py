# explorar os dados de vendas

'''
'ID do pedido', 
' status do pedido', 
' cidade do cliente',
' estado do cliente', 
' ID do item do pedido', 
' preço', 
' frete',
' nome da categoria do produto',
' cidade do vendedor',
' estado do vendedor', 
' tipo de pagamento', 
' valor do pagamento',
' pontuação da avaliação', 
' título do comentário da avaliação',
' mensagem do comentário da avaliação'
'''


# importar bibliotecas

import pandas as pd

# lendo o arquivo df

df = pd.read_csv(r'dados\não_processados\olist_dataset.csv', sep=";")

# print(df.head())

# print(df.sample(15))

# print(df.shape)

# print(df.columns)

# --- tirar o espaço do nome das colunas ---

df.columns = df.columns.str.strip().str.replace(" ","_")

# print(df.columns)

# print(df.info())

# print(df.isnull().sum())

# --- Mudança de tipos de colunas 

df["preço"] = pd.to_numeric(
    df["preço"],
    errors="coerce"
)

df["frete"] = pd.to_numeric(
    df["frete"],
    errors="coerce"
)
df["valor_do_pagamento"] = pd.to_numeric(
    df["valor_do_pagamento"],
    errors="coerce"
)


# criar coluna de valor total
df["valor_total"] = (
    (df["preço"] * df["ID_do_item_do_pedido"]) +
    df["frete"]
)


print(df.info())

print(df.describe())
