# Limpeza e Transformação de Dados com Pandas

Este é um conjunto de dados público brasileiro de e-commerce com pedidos realizados na [Olist Store](http://www.olist.com/) . O conjunto de dados contém informações de 100 mil pedidos feitos entre 2016 e 2018 em diversos marketplaces no Brasil. Suas funcionalidades permitem visualizar um pedido sob múltiplas perspectivas: desde o status do pedido, preço, pagamento e desempenho do frete até a localização do cliente, atributos do produto e, por fim, avaliações escritas pelos clientes. Também disponibilizamos um conjunto de dados de geolocalização que relaciona CEPs brasileiros a coordenadas de latitude e longitude.

Link: [https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

## Objetivos

Ao final desta aula o aluno será capaz de:

- Ler um arquivo CSV;
- Conhecer a estrutura do DataFrame;
- Renomear colunas;
- Identificar valores nulos;
- Remover duplicados;
- Converter tipos de dados;
- Padronizar textos;
- Criar novas colunas;
- Salvar uma nova base tratada.

---

# Competências Desenvolvidas

- Leitura de arquivos CSV (`read_csv`)
- Inspeção da estrutura (`head`, `info`, `describe`)
- Limpeza de nomes de colunas (`str.strip`)
- Tratamento de valores ausentes (`isnull`)
- Remoção de duplicidades (`drop_duplicates`)
- Conversão de tipos (`to_datetime`, `to_numeric`)
- Padronização de textos (`str.lower`, `str.upper`, `str.title`)
- Engenharia de atributos de datas (`.dt`)
- Criação de novas colunas
- Exportação da base tratada (`to_csv`)

---
# PRÁTICA

## 1. Importando a biblioteca

```python
import pandas as pd
```

## 2. Lendo o arquivo

```python
df = pd.read_csv(
    "olist_dataset",
    sep=";",
    low_memory=False
)
```

## 3. Visualizando os primeiros registros

```python
df.head()
# ou
df.sample(5)
```

**Objetivo:** conhecer a estrutura da base.

## 4. Verificando o tamanho da base

```python
df.shape
```

## 5. Verificando os nomes das colunas

```python
df.columns
```

## 6. Removendo espaços dos nomes das colunas

```python
df.columns = df.columns.str.strip()
```

## 7. Informações gerais da base

```python
df.info()
```

## 8. Estatísticas das colunas numéricas

```python
df.describe()
```

## 9. Verificando valores nulos

```python
df.isnull().sum()
```

Ou:

```python
(df.isnull().mean() * 100).round(2)
```

## 10. Removendo registros duplicados

```python
df.shape

df = df.drop_duplicates()

df.shape
```

## 11. Convertendo datas

```python
df["data da compra"] = pd.to_datetime(
    df["data da compra"],
    errors="coerce"
)
```

## 12. Criando novas colunas de data

```python
df["ano"] = df["data da compra"].dt.year
df["mes"] = df["data da compra"].dt.month
df["dia"] = df["data da compra"].dt.day
df["dia_semana"] = df["data da compra"].dt.day_name()
```

## 13. Padronizando textos

```python
df["cidade do cliente"] = (
    df["cidade do cliente"]
    .str.strip()
    .str.title()
)

df["estado do cliente"] = (
    df["estado do cliente"]
    .str.upper()
)

df["status do pedido"] = (
    df["status do pedido"]
    .str.lower()
)
```

## 14. Convertendo colunas numéricas

```python
df["preço"] = pd.to_numeric(
    df["preço"],
    errors="coerce"
)

df["valor do pagamento"] = pd.to_numeric(
    df["valor do pagamento"],
    errors="coerce"
)
```

## 15. Verificando novamente os tipos

```python
df.info()
```

## 16. Criando uma coluna de Valor Total

```python
df["valor total"] = (
    df["preço"] +
    df["valor do frete"]
)
```

## 17. Criando uma classificação de avaliação

```python
df["classificacao"] = "Regular"

df.loc[df["nota da avaliação"] >= 4, "classificacao"] = "Boa"
df.loc[df["nota da avaliação"] == 5, "classificacao"] = "Excelente"
```

## 18. Conferindo o resultado

```python
df.head()
```

## 19. Salvando a nova base

```python
df.to_csv(
    "olist_tratado.csv",
    sep=";",
    index=False
)
```

---

---

# Exercícios

1. Quantos pedidos existem por estado?
2. Qual cidade possui mais pedidos?
3. Qual o preço médio dos produtos?
4. Qual o valor médio do frete?
5. Qual a nota média das avaliações?
6. Quantos pedidos existem por mês?
7. Qual status de pedido é mais frequente?
8. Qual categoria de produto vende mais?
9. Qual vendedor realizou mais vendas?
10. Crie uma coluna **Faixa de Preço** com:

- Até R\$ 50
- R\$ 50 a R\$ 100
- Acima de R\$ 100
