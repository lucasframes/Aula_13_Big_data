import pandas as pd

df_vendas = pd.read_excel('./aula02/vendas_roupas.xlsx')
print(df_vendas.head(10))

print('\n\nTotal de unidades vendidas')
print(f'Total: R$ {df_vendas['Unidades Vendidas'].sum()}')

print('\n\nMedia dos preços')
print(f'Valor: R$ {round(df_vendas['Preco por Unidade (R$)'].mean(), 2)}')

print('\n\nMaior faturamento')
print(f'Valor: R$ {df_vendas['Faturamento Total (R$)'].max()}')

print('\n\nMenor faturamento')
print(f'Valor: R$ {df_vendas['Faturamento Total (R$)'].min()}')

print('\n\nProdutos com baixa satifacao')
print(df_vendas[df_vendas['Satisfacao'] == "BAIXO"])

print('\n\nProdutos de faturamento acima da media')
media =  df_vendas['Faturamento Total (R$)'].mean()
print(df_vendas[df_vendas['Faturamento Total (R$)'] > media])


