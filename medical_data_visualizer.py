import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 1
df = pd.read_csv("medical_examination.csv")
#li o arquivo fornecido

# 2
df['overweight'] = (df['weight'] / ((df['height'] / 100) ** 2) > 25).astype(int)
#usei a parte de calculo da formula, de dividir o peso pela altura, transformada em metros e ao quadrado, o fim da formula "astype(int)" é para transformar valor de 1 a 0, conforme pedido no enunciado do exercicio

# 3
df['cholesterol'] = (df['cholesterol'] > 1).astype(int)
df['gluc'] = (df['gluc'] > 1).astype(int)
#fiz a normalização da glicose e colesterol: 1 é normal, 2 ou 3 anormal


# 4
def draw_cat_plot():
    # 5
    df_cat = pd.melt(df, id_vars=['cardio'], value_vars=['cholesterol', 'gluc', 'smoke', 'alco', 'active', 'overweight'])
#transformei as colunas em formato longo com o .melt
    # 6
    df_cat = df_cat.groupby(['cardio', 'variable', 'value']).size().reset_index(name='total')
    #agrupei por cardio, variável e valor, depois conta quantas vezes aparecem. Após isso, renoemia a coluna
    # 7
    g = sns.catplot(x='variable', y='total', hue='value', col='cardio', data=df_cat, kind='bar')
    fig = g.fig
#criei o gráfico de barras com seaborn
    # 8
    fig.savefig('catplot.png')
    return fig
#salvei o gráfico e retorna

# 10
def draw_heat_map():
    # 11
    df_heat = df[
        (df['ap_lo'] <= df['ap_hi']) & 
        (df['height'] >= df['height'].quantile(0.025)) & 
        (df['height'] <= df['height'].quantile(0.975)) & 
        (df['weight'] >= df['weight'].quantile(0.025)) & 
        (df['weight'] <= df['weight'].quantile(0.975))
    ]
#limpei dados incorretos e outliers
    # 12
    corr = df_heat.corr()
#calcula a correlação entre as variaveis
    # 13
    mask = np.triu(np.ones_like(corr, dtype=bool))
#criei uma máscara para não mostrar a correlação entre as variaveis
    # 14
    fig, ax = plt.subplots(figsize=(10, 8))
#criei o figura com matplotlib
    # 15
    sns.heatmap(corr, mask=mask, annot=True, fmt='.1f', square=True, cbar_kws={"shrink": .5})
#criei o gráfico de calor com seaborn
    # 16
    fig.savefig('heatmap.png')
    return fig
#salvei o gráfico e retorna