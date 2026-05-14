# Autor: Anthony Erick
# Projeto: Análise de Vendas de Excel

# Import do pandas
import pandas as pd

# Ler a planilha do Excel
planilha = pd.read_excel('vendas.xlsx')

# Agrupar os registros por nome
resultado = planilha.groupby(["ID_Produto", "Nome_Produto"])["Quantidade_Vendida"].sum()

# Loop para exibir os resultados
for (ID_Produto, Nome_Produto), Quantidade_Vendida in resultado.items():
    print(f"ID do Produto: {ID_Produto}, Nome do Produto: {Nome_Produto}, Quantidade vendida: {Quantidade_Vendida}")