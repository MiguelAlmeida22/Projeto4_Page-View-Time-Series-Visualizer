import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

df = pd.read_csv('fcc-forum-pageviews.csv')
df['date'] = pd.to_datetime(df['date'])
df = df.set_index('date')

valor_minimo = df['value'].quantile(0.025)
valor_maximo = df['value'].quantile(0.975)

linhas_manter = []
for i in df.index:
    if df.loc[i, 'value'] >= valor_minimo and df.loc[i, 'value'] <= valor_maximo:
        linhas_manter.append(i)

df = df.loc[linhas_manter]

def draw_line_plot():
    
    fig, ax = plt.subplots()
    fig.set_size_inches(15, 5)
    
    ax.plot(df.index, df['value'], color='red', linewidth=1)
    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')

    fig.savefig('line_plot.png')
    return fig

def draw_bar_plot():
    
    df_bar = df.copy()
    
    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month
    
    anos = []
    meses = []
    valores_medios = []
    
    anos_unicos = sorted(df_bar['year'].unique())
    meses_unicos = sorted(df_bar['month'].unique())
    
    for ano in anos_unicos:
        for mes in meses_unicos:

            dados_filtrados = df_bar[(df_bar['year'] == ano) & (df_bar['month'] == mes)]
            
            if len(dados_filtrados) > 0:
                media = dados_filtrados['value'].mean()
                anos.append(ano)
                meses.append(mes)
                valores_medios.append(media)
    
    dados_agrupados = pd.DataFrame({
        'year': anos,
        'month': meses, 
        'average_value': valores_medios
    })
    
    tabela_pivot = dados_agrupados.pivot(index='year', columns='month', values='average_value')
    
    fig, ax = plt.subplots()
    fig.set_size_inches(12, 8)
    
    tabela_pivot.plot(kind='bar', ax=ax)
    ax.set_xlabel('Years')
    ax.set_ylabel('Average Page Views')
    ax.legend(title='Months', labels=['January', 'February', 'March', 'April', 'May', 'June',
                                     'July', 'August', 'September', 'October', 'November', 'December'])

    fig.savefig('bar_plot.png')
    return fig

def draw_box_plot():
    
    df_box = df.copy()
    df_box = df_box.reset_index()
    
    df_box['year'] = df_box['date'].dt.year
    
    nomes_meses = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                   'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    
    df_box['month'] = ''
    for i in range(len(df_box)):
        numero_mes = df_box.loc[i, 'date'].month
        df_box.loc[i, 'month'] = nomes_meses[numero_mes - 1]

    month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                   'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

    fig, axes = plt.subplots(1, 2)
    fig.set_size_inches(15, 6)

    sns.boxplot(x='year', y='value', data=df_box, ax=axes[0])
    axes[0].set_title('Year-wise Box Plot (Trend)')
    axes[0].set_xlabel('Year')
    axes[0].set_ylabel('Page Views')

    sns.boxplot(x='month', y='value', data=df_box, order=month_order, ax=axes[1])
    axes[1].set_title('Month-wise Box Plot (Seasonality)')
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Page Views')

    fig.savefig('box_plot.png')
    return fig