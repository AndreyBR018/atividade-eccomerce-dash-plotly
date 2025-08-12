import pandas as pd
import plotly.express as px
import plotly.figure_factory as ff
import plotly.graph_objects as go
from dash import Dash, dcc, html

# Carrega os dados
df = pd.read_csv('ecommerce_estatistica.csv')

# Inicializa app Dash
app = Dash(__name__)
app.title = "Dashboard E-commerce"

# =============================
# Criando os gráficos em Plotly
# =============================

# Histograma
fig_hist = px.histogram(
    df,
    x='Preço',
    nbins=20,
    title='Distribuição de Preço',
    marginal="box"
)
fig_hist.update_layout(xaxis_title="Preço", yaxis_title="Frequência")

# Dispersão com linha de tendência
fig_scatter = px.scatter(
    df,
    x='Preço',
    y='N_Avaliações',
    title='Relação entre Preço e Avaliação',
    trendline="ols"
)
fig_scatter.update_layout(xaxis_title="Preço", yaxis_title="Avaliação")

# Mapa de Calor (Correlação)
df_corr = df.select_dtypes(include=['number']).corr()
fig_heatmap = go.Figure(data=go.Heatmap(
    z=df_corr.values,
    x=df_corr.columns,
    y=df_corr.columns,
    colorscale='RdBu',
    zmin=-1, zmax=1
))
fig_heatmap.update_layout(title="Mapa de Calor - Correlação entre Variáveis Numéricas")

# Barras (corrigido)
genero_counts = df['Gênero'].value_counts().reset_index()
genero_counts.columns = ['Gênero', 'Quantidade']

fig_bar = px.bar(
    genero_counts,
    x='Gênero',
    y='Quantidade',
    labels={'Gênero': 'Gênero', 'Quantidade': 'Quantidade'},
    title='Quantidade de Produtos por Gênero'
)

# Pizza
fig_pie = px.pie(
    df,
    names='Gênero',
    title='Distribuição de Produtos por Gênero',
    hole=0.3
)

# Densidade
fig_density = ff.create_distplot(
    [df['Preço']],
    ['Preço'],
    show_hist=False
)
fig_density.update_layout(
    title='Densidade de Preço',
    xaxis_title="Preço",
    yaxis_title="Densidade"
)

# Regressão Linear (igual ao scatter com trendline)
fig_regression = fig_scatter

# =============================
# Layout do app
# =============================
app.layout = html.Div([
    html.H1("📊 Dashboard E-commerce", style={'textAlign': 'center'}),

    dcc.Tabs([
        dcc.Tab(label='Histograma', children=[dcc.Graph(figure=fig_hist)]),
        dcc.Tab(label='Dispersão', children=[dcc.Graph(figure=fig_scatter)]),
        dcc.Tab(label='Mapa de Calor', children=[dcc.Graph(figure=fig_heatmap)]),
        dcc.Tab(label='Barras', children=[dcc.Graph(figure=fig_bar)]),
        dcc.Tab(label='Pizza', children=[dcc.Graph(figure=fig_pie)]),
        dcc.Tab(label='Densidade', children=[dcc.Graph(figure=fig_density)]),
        dcc.Tab(label='Regressão Linear', children=[dcc.Graph(figure=fig_regression)])
    ])
])

if __name__ == '__main__':
    app.run(debug=True)
