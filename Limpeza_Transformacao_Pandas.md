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
