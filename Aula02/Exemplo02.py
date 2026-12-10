import pandas as pd
import numpy as np


df_planilha_de_custo = pd.read_csv('./aula02/planilha_de_custos.csv')

print(df_planilha_de_custo.head())

df_planilha_de_custo['Custo Total (R$)'] = (
    df_planilha_de_custo['Preco de Compra (R$)'] +
    (df_planilha_de_custo['Preco de Compra (R$)'] * df_planilha_de_custo['Imposto (%)'] / 100) +
    df_planilha_de_custo['Frete (R$)'] +
    df_planilha_de_custo['Taxa Operacional (R$)']
)
print('\n\nExibindo os Custos dos Produtos')
print(df_planilha_de_custo[['Produto', 'Custo Total (R$)']])

# numpy
# Biblioteca p/ Trabalhar com calculos no pythom

# Array numpy - ganho de performance
array_custo_total = np.array(df_planilha_de_custo['Custo Total (R$)'])
# print(array_custo_total)

media = np.mean(array_custo_total)
mediana = np.median(array_custo_total)

print(f'Media: {media}')
print(f'Mediana: {mediana}')

q1 = np.quantile(array_custo_total, 0.25)
q2 = np.quantile(array_custo_total, 0.50)
q3 = np.quantile(array_custo_total, 0.75)

print(f'\n\nQuartis: ')
print(f'Q1: {q1}')
print(f'Q2: {q2}')
print(f'Q3: {q3}')

print('\n\nProdutos com Mais Custos')
print(df_planilha_de_custo[df_planilha_de_custo['Custo Total (R$)'] > q3])



