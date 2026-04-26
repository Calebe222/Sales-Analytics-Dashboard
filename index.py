import dash
from dash import html, dcc, Input, Output, State
import dash_bootstrap_components as dbc
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from dash_bootstrap_templates import ThemeSwitchAIO

# ========== Inicialização do App ========== #
# Adicionando Font Awesome para que os ícones (className='fa fa-...') funcionem
FONT_AWESOME = "https://use.fontawesome.com/releases/v5.15.4/css/all.css"

app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP, FONT_AWESOME])
server = app.server
app.config.suppress_callback_exceptions = True

# ========== Styles & Configs ============ #
tab_card = {'height': '100%'}

main_config = {
    "hovermode": "x unified",
    "legend": {"yanchor":"top", "y":0.9, "xanchor":"left", "x":0.1, "title": {"text": None}, "font" :{"color":"white"}, "bgcolor": "rgba(0,0,0,0.5)"},
    "margin": {"l":10, "r":10, "t":10, "b":10}
}

config_graph={"displayModeBar": False, "showTips": False}

template_theme1 = "flatly"
template_theme2 = "darkly"
url_theme1 = dbc.themes.FLATLY
url_theme2 = dbc.themes.DARKLY

# ===== Lendo e Limpando os Dados ====== #
df = pd.read_csv('dataset_asimov.csv')
df_cru = df.copy()

# Mapeamento de meses (evita o erro de Type que tivemos antes)
meses_map = {
    'Jan': 1, 'Fev': 2, 'Mar': 3, 'Abr': 4, 'Mai': 5, 'Jun': 6,
    'Jul': 7, 'Ago': 8, 'Set': 9, 'Out': 10, 'Nov': 11, 'Dez': 12
}
df['Mês'] = df['Mês'].map(meses_map)

# Limpeza de strings e conversão para números
df['Valor Pago'] = df['Valor Pago'].astype(str).str.replace('R$', '').str.replace(' ', '').astype(int)
df['Status de Pagamento'] = df['Status de Pagamento'].map({'Pago': 1, 'Não pago': 0})
df['Chamadas Realizadas'] = df['Chamadas Realizadas'].astype(int)
df['Dia'] = df['Dia'].astype(int)

# Criando opções para os filtros
options_month = [{'label': 'Ano todo', 'value': 0}]
for i, j in zip(df_cru['Mês'].unique(), df['Mês'].unique()):
    options_month.append({'label': i, 'value': j})
options_month = sorted(options_month, key=lambda x: x['value']) 

options_team = [{'label': 'Todas Equipes', 'value': 0}]
for i in df['Equipe'].unique():
    options_team.append({'label': i, 'value': i})

# ========= Funções Auxiliares ========= #
def month_filter(month):
    return df['Mês'].isin(df['Mês'].unique()) if month == 0 else df['Mês'].isin([month])

def team_filter(team):
    return df['Equipe'].isin(df['Equipe'].unique()) if team == 0 else df['Equipe'].isin([team])

def convert_to_text(month):
    months = ["Ano Todo", "Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", 
              "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]
    return months[month]

# ========= Layout do Dashboard =========== #
app.layout = dbc.Container(children=[
    # Linha 1
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    dbc.Row([
                        dbc.Col([ html.Legend("Sales Analytics") ], sm=8),
                        dbc.Col([ html.I(className='fa fa-balance-scale', style={'font-size': '250%'}) ], sm=4, align="center")
                    ]),
                    dbc.Row([
                        dbc.Col([
                            ThemeSwitchAIO(aio_id="theme", themes=[url_theme1, url_theme2]),
                            html.Legend("Asimov Academy")
                        ])
                    ], style={'margin-top': '10px'}),
                    dbc.Row([
                        dbc.Button("Visite o Site", href="https://asimov.academy/", target="_blank")
                    ], style={'margin-top': '10px'})
                ])
            ], style=tab_card)
        ], sm=4, lg=2),

        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.Legend('Top Consultores por Equipe'),
                    dbc.Row([
                        dbc.Col([ dcc.Graph(id='graph1', className='dbc', config=config_graph) ], sm=12, md=7),
                        dbc.Col([ dcc.Graph(id='graph2', className='dbc', config=config_graph) ], sm=12, lg=5)
                    ])
                ])
            ], style=tab_card)
        ], sm=12, lg=7),

        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5('Escolha o Mês'),
                    dbc.RadioItems(
                        id="radio-month", options=options_month, value=0, inline=True,
                        labelCheckedClassName="text-success", inputCheckedClassName="border-success bg-success",
                    ),
                    html.Div(id='month-select', style={'text-align': 'center', 'margin-top': '30px'})
                ])
            ], style=tab_card)
        ], sm=12, lg=3)
    ], className='g-2 my-auto', style={'margin-top': '7px'}),

    # Linha 2
    dbc.Row([
        dbc.Col([
            dbc.Card([dbc.CardBody([dcc.Graph(id='graph3', config=config_graph)])], style=tab_card, className='mb-2'),
            dbc.Card([dbc.CardBody([dcc.Graph(id='graph4', config=config_graph)])], style=tab_card)
        ], sm=12, lg=5),
        dbc.Col([
            dbc.Row([
                dbc.Col([dbc.Card([dbc.CardBody([dcc.Graph(id='graph5', config=config_graph)])], style=tab_card)], sm=6),
                dbc.Col([dbc.Card([dbc.CardBody([dcc.Graph(id='graph6', config=config_graph)])], style=tab_card)], sm=6)
            ], className='g-2'),
            dbc.Card([dcc.Graph(id='graph7', config=config_graph)], style={'margin-top': '7px'})
        ], sm=12, lg=4),
        dbc.Col([
            dbc.Card([dcc.Graph(id='graph8', config=config_graph)], style=tab_card)
        ], sm=12, lg=3)
    ], className='g-2 my-auto', style={'margin-top': '7px'}),

    # Linha 3
    dbc.Row([
        dbc.Col([dbc.Card([dbc.CardBody([html.H4('Propaganda'), dcc.Graph(id='graph9', config=config_graph)])], style=tab_card)], lg=2),
        dbc.Col([dbc.Card([dbc.CardBody([html.H4("Vendas por Mês"), dcc.Graph(id='graph10', config=config_graph)])], style=tab_card)], lg=5),
        dbc.Col([dbc.Card([dbc.CardBody([dcc.Graph(id='graph11', config=config_graph)])], style=tab_card)], lg=3),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5('Equipe'),
                    dbc.RadioItems(
                        id="radio-team", options=options_team, value=0, inline=True,
                        labelCheckedClassName="text-warning", inputCheckedClassName="border-warning bg-warning",
                    ),
                    html.Div(id='team-select', style={'text-align': 'center', 'margin-top': '30px'})
                ])
            ], style=tab_card)
        ], lg=2),
    ], className='g-2 my-auto', style={'margin-top': '7px'})
], fluid=True)

# ======== Callbacks ========== #

@app.callback(
    Output('graph1', 'figure'), Output('graph2', 'figure'), Output('month-select', 'children'),
    Input('radio-month', 'value'), Input(ThemeSwitchAIO.ids.switch("theme"), "value")
)
def update_graph1(month, toggle):
    template = template_theme1 if toggle else template_theme2
    mask = month_filter(month)
    df_filtered = df.loc[mask].groupby(['Equipe', 'Consultor'])['Valor Pago'].sum().sort_values(ascending=False).groupby('Equipe').head(1).reset_index()
    
    fig1 = px.bar(df_filtered, x='Consultor', y='Valor Pago', text_auto=True, template=template)
    fig2 = px.pie(df_filtered, values='Valor Pago', names='Consultor', hole=.6, template=template)
    
    fig1.update_layout(main_config, height=200)
    fig2.update_layout(main_config, height=200, showlegend=False)
    
    return fig1, fig2, html.H1(convert_to_text(month))

@app.callback(
    Output('graph3', 'figure'), Input('radio-team', 'value'), Input(ThemeSwitchAIO.ids.switch("theme"), "value")
)
def update_graph3(team, toggle):
    template = template_theme1 if toggle else template_theme2
    df_filtered = df.loc[team_filter(team)].groupby('Dia')['Chamadas Realizadas'].sum().reset_index()
    fig = px.area(df_filtered, x='Dia', y='Chamadas Realizadas', template=template, title="Chamadas/Dia")
    fig.update_layout(main_config, height=180)
    return fig

@app.callback(
    Output('graph4', 'figure'), Input('radio-team', 'value'), Input(ThemeSwitchAIO.ids.switch("theme"), "value")
)
def update_graph4(team, toggle):
    template = template_theme1 if toggle else template_theme2
    df_filtered = df.loc[team_filter(team)].groupby('Mês')['Chamadas Realizadas'].sum().reset_index()
    fig = px.line(df_filtered, x='Mês', y='Chamadas Realizadas', template=template, title="Chamadas/Mês")
    fig.update_layout(main_config, height=180)
    return fig

@app.callback(
    Output('graph5', 'figure'), Output('graph6', 'figure'),
    Input('radio-month', 'value'), Input(ThemeSwitchAIO.ids.switch("theme"), "value")
)
def update_indicators(month, toggle):
    template = template_theme1 if toggle else template_theme2
    df_m = df.loc[month_filter(month)]
    df_c = df_m.groupby('Consultor')['Valor Pago'].sum().sort_values(ascending=False).reset_index()
    df_e = df_m.groupby('Equipe')['Valor Pago'].sum().sort_values(ascending=False).reset_index()

    fig5 = go.Figure(go.Indicator(mode='number+delta', title={"text": f"{df_c.iloc[0,0]} - Top"}, value=df_c.iloc[0,1], number={'prefix':"R$"}, delta={'reference': df_c['Valor Pago'].mean(), 'relative': True}))
    fig6 = go.Figure(go.Indicator(mode='number+delta', title={"text": f"{df_e.iloc[0,0]} - Equipe"}, value=df_e.iloc[0,1], number={'prefix':"R$"}, delta={'reference': df_e['Valor Pago'].mean(), 'relative': True}))
    
    for f in [fig5, fig6]: f.update_layout(main_config, height=200, template=template)
    return fig5, fig6

@app.callback(Output('graph7', 'figure'), Input(ThemeSwitchAIO.ids.switch("theme"), "value"))
def update_graph7(toggle):
    template = template_theme1 if toggle else template_theme2
    df_filtered = df.groupby(['Mês', 'Equipe'])['Valor Pago'].sum().reset_index()
    fig = px.line(df_filtered, x="Mês", y="Valor Pago", color="Equipe", template=template)
    fig.update_layout(main_config, height=190)
    return fig

@app.callback(Output('graph8', 'figure'), Input('radio-month', 'value'), Input(ThemeSwitchAIO.ids.switch("theme"), "value"))
def update_graph8(month, toggle):
    template = template_theme1 if toggle else template_theme2
    df_filtered = df.loc[month_filter(month)].groupby('Equipe')['Valor Pago'].sum().reset_index()
    fig = px.bar(df_filtered, y='Equipe', x='Valor Pago', orientation='h', text_auto=True, template=template)
    fig.update_layout(main_config, height=360)
    return fig

@app.callback(Output('graph9', 'figure'), [Input('radio-month', 'value'), Input('radio-team', 'value'), Input(ThemeSwitchAIO.ids.switch("theme"), "value")])
def update_graph9(month, team, toggle):
    template = template_theme1 if toggle else template_theme2
    mask = month_filter(month) & team_filter(team)
    df_filtered = df.loc[mask].groupby('Meio de Propaganda')['Valor Pago'].sum().reset_index()
    fig = px.pie(df_filtered, names='Meio de Propaganda', values='Valor Pago', hole=.7, template=template)
    fig.update_layout(main_config, height=150, showlegend=False)
    return fig

@app.callback(Output('graph10', 'figure'), Input('radio-team', 'value'), Input(ThemeSwitchAIO.ids.switch("theme"), "value"))
def update_graph10(team, toggle):
    template = template_theme1 if toggle else template_theme2
    df_filtered = df.loc[team_filter(team)].groupby(['Meio de Propaganda', 'Mês'])['Valor Pago'].sum().reset_index()
    fig = px.line(df_filtered, x="Mês", y="Valor Pago", color="Meio de Propaganda", template=template)
    fig.update_layout(main_config, height=200, showlegend=False)
    return fig

@app.callback(Output('graph11', 'figure'), Output('team-select', 'children'), [Input('radio-month', 'value'), Input('radio-team', 'value'), Input(ThemeSwitchAIO.ids.switch("theme"), "value")])
def update_graph11(month, team, toggle):
    template = template_theme1 if toggle else template_theme2
    mask = month_filter(month) & team_filter(team)
    valor = df.loc[mask, 'Valor Pago'].sum()
    fig = go.Figure(go.Indicator(mode='number', value=valor, number={'prefix': "R$"}, title={"text": "Total Pago"}))
    fig.update_layout(main_config, height=300, template=template)
    return fig, html.H1("Todas Equipes" if team == 0 else team)

# Rodando o servidor
if __name__ == '__main__':
    app.run(debug=True)