import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

df = pd.read_csv('fcc-forum-pageviews.csv')

# Converte a coluna "data" do tipo string para o tipo datetime
df['date'] = pd.to_datetime(df['date'])
# Define a coluna "date" como o índice do database para facilitar operações de séries temporais
df = df.set_index('date')

# Calcula o valoe correspondente ao quantil de 2.5%, que é o limite inferior
valor_minimo = df['value'].quantile(0.025)
# Calcula o valor correspondente ao quantil de 97.5%, que é o limite superior
valor_maximo = df['value'].quantile(0.975)

# Cria uma lista vazia para guardar os índices das linhas que serão mantidas
linhas_manter = []
for i in df.index:
    #  Analise se o valor da linha está dentro dos limites
    if df.loc[i, 'value'] >= valor_minimo and df.loc[i, 'value'] <= valor_maximo:
        # Se estiver dentro do limite, adiciona o índice a lista de linhas que vai manter
        linhas_manter.append(i)

# Filtra o database original e mantem apenas as linhas que estão dentro dos limites
df = df.loc[linhas_manter]

def draw_line_plot():
    
    # Configura o tamanho do gráfico
    fig, ax = plt.subplots()
    fig.set_size_inches(15, 5)
    
    # Desenha o grafico e da os nomes para ele
    ax.plot(df.index, df['value'], color='red', linewidth=1)
    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')

    fig.savefig('line_plot.png')
    return fig

def draw_bar_plot():
    
    df_bar = df.copy()
    
    # Extrai o ano e o mês do índice para criar novas colunas
    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month
    
    # Cria listas vazias para guardar os dados
    anos = []
    meses = []
    valores_medios = []
    
    # Gera uma lista com anos e meses únicos
    anos_unicos = sorted(df_bar['year'].unique())
    meses_unicos = sorted(df_bar['month'].unique())
    
    # Itera sobre os anos únicos e dentro de cada ano itera sobre cada mês único
    for ano in anos_unicos:
        for mes in meses_unicos:
            
            dados_filtrados = df_bar[(df_bar['year'] == ano) & (df_bar['month'] == mes)]
            
            # Calcula a média dos valores do mês e ano correspondentes
            if len(dados_filtrados) > 0:
                media = dados_filtrados['value'].mean()
                # Adiciona o ano, mês e média as linhas
                anos.append(ano)
                meses.append(mes)
                valores_medios.append(media)
    
    # Cria um novo data base com as listas dos dados agrupados
    dados_agrupados = pd.DataFrame({
        'year': anos,
        'month': meses, 
        'average_value': valores_medios
    })
    
    # Reorganiza o database para que os anos se tornem índice, os meses as colunas e os valores a média
    tabela_pivot = dados_agrupados.pivot(index='year', columns='month', values='average_value')
    
    # Configura o gráfico
    fig, ax = plt.subplots()
    fig.set_size_inches(12, 8)
    
    # Gera o gráfico de barras
    tabela_pivot.plot(kind='bar', ax=ax)
    ax.set_xlabel('Years')
    ax.set_ylabel('Average Page Views')
    ax.legend(title='Months', labels=['January', 'February', 'March', 'April', 'May', 'June',
                                     'July', 'August', 'September', 'October', 'November', 'December'])

    # Salva o gráfico
    fig.savefig('bar_plot.png')
    return fig

def draw_box_plot():
    
    # Cria uma cópia do database e redefine o índice para que 'date' se torne uma coluna novamente
    df_box = df.copy()
    df_box = df_box.reset_index()
    
    # Extrai da coluna "date" o ano
    df_box['year'] = df_box['date'].dt.year
    
    # Cria uma lista com a abreviação dos meses
    nomes_meses = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                   'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    
    # Cria uma coluna "month" vazia e adicioa as abreviações dos meses
    df_box['month'] = ''
    for i in range(len(df_box)):
        numero_mes = df_box.loc[i, 'date'].month
        df_box.loc[i, 'month'] = nomes_meses[numero_mes - 1]

    # Define a ordem dos meses para o gráfico
    month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                   'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

    # Cria uma figura com dois gráficos lado a lado
    fig, axes = plt.subplots(1, 2)
    fig.set_size_inches(15, 6)

    # Gera o primeiro gráfico
    sns.boxplot(x='year', y='value', data=df_box, ax=axes[0])
    axes[0].set_title('Year-wise Box Plot (Trend)')
    axes[0].set_xlabel('Year')
    axes[0].set_ylabel('Page Views')

    # Cria o segundo gráfico
    sns.boxplot(x='month', y='value', data=df_box, order=month_order, ax=axes[1])
    axes[1].set_title('Month-wise Box Plot (Seasonality)')
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Page Views')

    # Salva a figura com os dois gráficos
    fig.savefig('box_plot.png')
    return fig