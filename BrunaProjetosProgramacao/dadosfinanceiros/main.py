# Automatização de Análise Financeira

# 1- pegar cada base de dados
# 2- para cada base, calcular o faturamento total
# 3- pegar e comparar cada faturamento
# 4- fazer ranking de vendas
# 5- enviar email com os resultados e enviar pro setor responsavel

import pandas as pd

base = pd.read_excel("Loja Salvador.xlsx")
print(base)