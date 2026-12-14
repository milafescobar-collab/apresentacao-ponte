# -*- coding: utf-8 -*-

"""
Created on Fri Jul 17 15:11:22 2026
@author: AEPIT/MTE
"""
# %% ==============================================================================
# BIBLIOTECAS
# =================================================================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.io as pio
import json
import plotly.graph_objects as go


# %% ==============================================================================
# PÁGINA, CORES E TIPOGRAFIA
# =================================================================================

st.set_page_config(
    page_title="Relatório de Impacto - Ponte Salvador-Itaparica",
    page_icon="🌉",
    layout="wide"
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap');

    /* Paleta centralizada: altere apenas os códigos hexadecimais aqui */
    :root {
        --cor-fundo-pagina: #F5F7FA;
        --cor-fundo-sidebar: #1B365D;
        --cor-texto-sidebar: #FFFFFF;
        --cor-tag-filtro: #1A6B7C;
        --cor-destaque: #1B365D;
        --cor-card: #FFFFFF;
    }

    /* Tipografia global (corpo, filtros e textos) */
    html, body, [class*="css"], .stApp {
        font-family: 'Inter', sans-serif !important;
        background-color: var(--cor-fundo-pagina);
        color: #1C2833;
    }

    /* Títulos e subtítulos com destaque geométrico */
    h1, h2, h3, [data-testid="stHeading"] {
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        letter-spacing: -0.02em;
        color: var(--cor-destaque);
    }

    h3 {
        font-weight: 500 !important;
        color: #475569 !important;
    }

    /* Números dos cards st.metric */
    [data-testid="stMetricValue"] {
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        font-weight: 700;
        font-variant-numeric: tabular-nums;
        color: var(--cor-destaque);
    }

    /* Barra lateral (Sidebar) */
    [data-testid="stSidebar"] {
        background-color: var(--cor-fundo-sidebar);
    }
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] p {
        color: var(--cor-texto-sidebar) !important;
    }

    /* Caixa do multiselect na barra lateral */
    [data-testid="stSidebar"] div[data-baseweb="select"] > div {
        background-color: #F0F4F8 !important;
        border: 1px solid #33527A !important;
        border-radius: 8px !important;
    }

    /* Etiquetas (botões) selecionadas nos filtros */
    [data-testid="stSidebar"] [data-baseweb="tag"],
    [data-baseweb="tag"],
    [data-baseweb="tag"] > span {
        background: var(--cor-tag-filtro) !important;
        background-color: var(--cor-tag-filtro) !important;
        color: #FFFFFF !important;
        border-radius: 6px !important;
        border: none !important;
    }

    /* Ícone "x" dentro da etiqueta do filtro */
    [data-baseweb="tag"] svg,
    [data-baseweb="tag"] svg path {
        fill: #FFFFFF !important;
        color: #FFFFFF !important;
    }

    /* Containers com borda (efeito card branco) */
    [data-testid="stVerticalBlockBorderWrapper"] {
        background-color: var(--cor-card);
        border-radius: 10px;
        padding: 12px;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.06);
    }

    /* Abas mais legíveis e linha ativa em azul-petróleo */
    button[data-baseweb="tab"] {
        font-family: 'Inter', sans-serif !important;
        font-weight: 600;
        color: #4A5568;
    }
    button[data-baseweb="tab"][aria-selected="true"] {
        color: var(--cor-destaque) !important;
    }
    [data-baseweb="tab-highlight"] {
        background-color: var(--cor-tag-filtro) !important;
    }

    /* Aplica altura fixa SOMENTE na imagem logo após .capa-marker */
    div:has(.capa-marker) + div [data-testid="stImage"] img {
        height: 420px;
        width: 100%;
        object-fit: cover;
        border-radius: 10px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("Relatório de Impacto nas Áreas de Influência")
st.subheader("Sistema Rodoviário Ponte Salvador - Ilha de Itaparica")

# Imagem da capa (marcador isola o CSS apenas para esta imagem)
st.markdown('<span class="capa-marker"></span>', unsafe_allow_html=True)
st.image("dados/imagem_capa.jpg", width="stretch")
st.divider()

 
# %% ==============================================================================
# TEMA GLOBAL PLOTLY E FUNÇÃO AUXILIAR
# =================================================================================

pio.templates["tema_dashboard"] = go.layout.Template(
    layout=go.Layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Inter, Segoe UI, Roboto, sans-serif",
            size=13,
            color="#1C2833"
        ),
        title=dict(
            font=dict(family="Plus Jakarta Sans, Inter, sans-serif", size=15, color="#1B365D"),
            x=0,
            xanchor="left",
            pad=dict(b=10)
        ),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="left",
            x=0,
            title_text="",
            bgcolor="rgba(0,0,0,0)",
            font=dict(size=12, color="#334155")
        ),
        xaxis=dict(
            showgrid=True,
            gridcolor="#E2E8F0",
            zeroline=False,
            linecolor="#CBD5E1"
        ),
        yaxis=dict(
            showgrid=False,
            zeroline=False,
            linecolor="#CBD5E1"
        ),
        hoverlabel=dict(
            bgcolor="#FFFFFF",
            bordercolor="#CBD5E1",
            font=dict(family="Inter, Segoe UI, sans-serif", size=12, color="#1C2833")
        ),
        margin=dict(l=10, r=10, t=45, b=10)
    )
)

pio.templates.default = "tema_dashboard"


def exibir_grafico(figura, altura=None, mostrar_legenda=None):
    if altura is not None:
        figura.update_layout(height=altura)
    if mostrar_legenda is not None:
        figura.update_layout(showlegend=mostrar_legenda)
    st.plotly_chart(figura, use_container_width=True, theme=None)


# %% ==============================================================================
# DADOS
# =================================================================================

tabela = pd.read_csv("dados/df.csv",
                     encoding="latin-1",
                     sep=";")
 
# Remove possíveis espaços extras no nome das colunas
tabela.columns = tabela.columns.str.strip()

# Carregar a base de dados de coordenadas do Brasil
cod_municipios = pd.read_csv("dados/municipios.csv",
                     encoding="latin-1",
                     sep = ";")

## Filtrar apenas o estado da Bahia (Código IBGE = 29)
df_bahia = cod_municipios[cod_municipios['codigo_uf'] == 29].copy()

# Carregar o arquivo GeoJSON baixado localmente ---
with open("dados/geojs-29-mun.json", "r", encoding="utf-8") as f:
    geojson_bahia = json.load(f)

# %% ==============================================================================

# AJUSTES DF

# =================================================================================

 

## organizando tabela

tabela = tabela.dropna(subset = ["area_influencia"])

tabela["INDUSTRIAL"] = tabela["INDUSTRIAL"].fillna(0)

 

# Converter o ID do IBGE para Texto (String) para conversar com o GeoJSON

df_bahia['codigo_ibge'] = df_bahia['codigo_ibge'].astype(str)

tabela['cod_ibge'] = tabela['cod_ibge'].astype(str)

 

# %% Unindo as bases de dados

 

# Mesclar os DataFrames (Merge)

df = pd.merge(

    tabela, 

    df_bahia[['codigo_ibge', 'latitude', 'longitude']], 

    left_on='cod_ibge', 

    right_on='codigo_ibge', 

    how='left'

)

 

# Remover nulos, converter para inteiro e depois para texto:

df['Pescadores'] = df['Pescadores'].fillna(0).astype(int)

df['comunidades_quilombolas'] = df['comunidades_quilombolas'].fillna(0).astype(int)

#df['texto_mapa'] = df['municipio'] + '<br>' + df['total'].astype(str)

df['urbanizacao_perc'] = df['urbanizacao_perc'].str.replace(',', '.').astype(float)

df['quilombolas_perc'] = df['quilombolas_perc'].str.replace(',', '.').astype(float)

df['indigenas_perc'] = df['indigenas_perc'].str.replace(',', '.').astype(float)

df['analfabetismo_perc'] = df['analfabetismo_perc'].str.replace(',', '.').astype(float)

df['IDH_2010_valor'] = df['IDH_2010_valor'].str.replace(',', '.').astype(float)

df['beneficiados_PBF_perc'] = df['beneficiados_PBF_perc'].str.replace(',', '.').astype(float)

df['densidade_demografica_hab_km'] = df['densidade_demografica_hab_km'].str.replace(',', '.').astype(float)

df['PIB_per_capita_valor'] = df['PIB_per_capita_valor'].str.replace(',', '.').astype(float)

df['VAB_com_serv_2021'] = df['VAB_com_serv_2021'].str.replace(',', '.').astype(float)

df['VAB_agro_2021'] = df['VAB_agro_2021'].str.replace(',', '.').astype(float)

df['VAB_ind_2021'] = df['VAB_ind_2021'].str.replace(',', '.').astype(float)

 

 

# %% ==============================================================================

# BARRA LATERAL COM FILTROS

# =================================================================================

 

st.sidebar.header("🔍 Filtros")

 

# Filtro 1: Área de Influência

opcoes_area = sorted(df['area_influencia'].dropna().unique())

filtro_area = st.sidebar.multiselect(

    "Área de Influência:",

    options=opcoes_area,

    default=opcoes_area

)

 

# Filtro 2: Território de Identidade (atualiza de acordo com a área se desejar)

opcoes_territorio = sorted(df[df['area_influencia'].isin(filtro_area)]['territorio_identidade'].dropna().unique())

filtro_territorio = st.sidebar.multiselect(

    "Território de Identidade:",

    options=opcoes_territorio,

    default=opcoes_territorio

)

 

# Filtro 3: Municípios

opcoes_municipios = sorted(

    df[(df['area_influencia'].isin(filtro_area)) & 

       (df['territorio_identidade'].isin(filtro_territorio))]['municipio'].dropna().unique()

)

filtro_municipios = st.sidebar.multiselect(

    "Municípios:",

    options=opcoes_municipios,

    default=opcoes_municipios

)

 

# %% APLICAÇÃO DOS FILTROS

df_filtrado = df[

    (df['area_influencia'].isin(filtro_area)) &

    (df['territorio_identidade'].isin(filtro_territorio)) &

    (df['municipio'].isin(filtro_municipios))

].copy()

 

# Validação para não quebrar gráficos se todos os filtros forem desmarcados

if df_filtrado.empty:

    st.warning("⚠️ Nenhum município corresponde aos filtros selecionados. Por favor, revise a seleção na barra lateral.")

    st.stop()

 

# %% ==========================================================================

# GRÁFICOS

# =============================================================================

 

# %% 1. MAPEAMENTO DE CORES CATEGÓRICAS 

categorias_unicas = sorted(df['area_influencia'].unique())

cores = ['#e15759', '#59a14f', '#4e79a7']

mapa_de_cores = {cat: cores[i % len(cores)] for i, cat in enumerate(categorias_unicas)}

 

categorias_unicas_terrtorio = sorted(df['territorio_identidade'].unique())

cores_territorio = ['#5B2260', '#384B43', '#B85723', '#FDBD59']

mapa_cores_territorio = {cat: cores_territorio[i % len(cores_territorio)] for i, cat in enumerate(categorias_unicas_terrtorio)}

 

 

 

# ABA VISÃO GERAL =============================================================

 

# %% 2. GRÁFICO ÁREAS DE INFLUÊNCIA ===========================================

 

fig = px.choropleth_map(

    df_filtrado, 

    geojson=geojson_bahia,

    locations="codigo_ibge",

    featureidkey="properties.id",

    color="area_influencia",

    color_discrete_map=mapa_de_cores,

    labels={

        "area_influencia": "Área de influência",

        "Pescadores": "Pescadores",

        "comunidades_quilombolas": "Comunidades Quilombolas",

        "quilombolas": "População Quilombola",

        "localidades_indigenas": "Localidades Indígenas",

        "indigenas": "População Indígena",

        "territorio_identidade": "Território de Identidade"

    },

    hover_name="municipio",

    hover_data={

        "area_influencia": False,

        "codigo_ibge": False,

        "Pescadores": True,

        "comunidades_quilombolas": True,

        "quilombolas": True,

        "localidades_indigenas": True,

        "indigenas": True,

        "territorio_identidade": True

    },

    zoom=7,

    center={"lat": -12.97, "lon": -38.50},

    map_style="open-street-map",

    opacity=0.7

)

fig.update_layout(margin={"r": 0, "t": 0, "l": 0, "b": 0})

 

 

# %% 2.1 MAPA DOS TERRITÓRIOS DE IDENTIDADE

 

fig_mapa_reg = px.choropleth_map(

    df_filtrado, 

    geojson=geojson_bahia,

    locations="codigo_ibge",

    featureidkey="properties.id",

    color="territorio_identidade",

    color_discrete_map=mapa_cores_territorio,

    labels={"area_influencia": "Área de Influência",

            "territorio_identidade": "Território de Identidade",

           "populacao": "População",

           "urbanizacao":"Urbanização",

           "IDH_2010":"IDH",

           "indice_gini": "ìndice de Gini",

           "beneficiados_PBF": "Beneficiados PBF",

           "PIB_per_capita": "PIB Per Capita"},

    hover_name="municipio",

    hover_data={

        "Pescadores": False,

        "area_influencia": True,

        "codigo_ibge": False,

        "comunidades_quilombolas": False,

        "localidades_indigenas": False,

        "territorio_identidade": True,

        "populacao": True,

        "urbanizacao": True,

        "IDH_2010": True,

        "indice_gini": True,

        "beneficiados_PBF": True,

        "PIB": True,

        "PIB_per_capita": True

    },

    zoom=7,

    center={"lat": -12.97, "lon": -38.50},

    map_style="open-street-map",

    opacity=0.7

)

fig_mapa_reg.update_layout(margin={"r": 0, "t": 0, "l": 0, "b": 0})

 

 

 

# %% ABA COMUNIDADES TRADICIONAIS =============================================================

 

# %% 3.PESCADORES

 

# 3.1 GRÁFICO DE BARRAS - QUANTIDADE DE PESCADORES ============================

 

df_pescadores = df_filtrado.groupby('area_influencia', as_index=False)['Pescadores'].sum()

total_pescadores_filtrado = df_filtrado['Pescadores'].sum()

 

fig_pescadores = px.bar( 

    df_pescadores, 

    x='Pescadores',

    y='area_influencia',

    title=f'Total de pescadores: {total_pescadores_filtrado:,.0f}'.replace(',', '.'),

    orientation='h',

    color='area_influencia',

    color_discrete_map=mapa_de_cores,

    labels={'area_influencia': 'Área de influência'},

    barmode='group',

    text_auto=True,

    opacity=0.7  

)

fig_pescadores.update_layout(margin={"r": 0, "t": 20, "l": 0, "b": 0}, 

                             height=500,

                             bargap=0.0)

 

 

 

# 3.2 GRÁFICO SUNBURST PESCADORES POR CIDADE===================================

 

fig_pesc_mun = px.sunburst(

    df_filtrado, 

    path=['area_influencia', 'municipio'],

    values='Pescadores',

    color='area_influencia',

    color_discrete_map=mapa_de_cores,

    hover_data={

        'area_influencia': False,

        'Pescadores': True,

        'ARTESANAL': True,

        'INDUSTRIAL': True,

    }

)

fig_pesc_mun.update_layout(

    height= 450,

    width= 450,

    margin=dict(t=10, l=10, r=10, b=10)

)

 

 

# %% 4. COMUNIDADES QUILOMBOLAS

 

# 4.1 GRÁFICO DA QUANTIDADE DE COM. QUILOMBOLAS ===============================

 

df_quilombos = df_filtrado.groupby('area_influencia', as_index=False)['comunidades_quilombolas'].sum()

total_quilombos_filtrado = df_filtrado['comunidades_quilombolas'].sum()

 

fig_quilombos = px.bar( 

    df_quilombos, 

    x='comunidades_quilombolas', 

    y='area_influencia', 

    title=f'Total de comunidades quilombolas: {total_quilombos_filtrado:,.0f}'.replace(',', '.'),

    orientation='h',

    color='area_influencia',

    color_discrete_map=mapa_de_cores,

    labels={'area_influencia': 'Área de influência', 

            'comunidades_quilombolas': 'Total de Comunidades Quilombolas'},

    barmode='group',       

    text_auto=True,        

    opacity=0.7  

)

fig_quilombos.update_layout(margin={"r": 0, "t": 20, "l": 0, "b": 0}, 

                            height=500,

                            bargap=0.0)

 

 

 

# 4.2 GRÁFICO SUNBURST COM. QUILOMBOLAS POR CIDADE 

fig_quilombolas_mun = px.sunburst(

    df_filtrado, 

    path=['area_influencia', 'municipio'],

    values='comunidades_quilombolas',

    color='area_influencia',

    color_discrete_map=mapa_de_cores,

    hover_data={

        'area_influencia': False,

        'comunidades_quilombolas': True,

        'quilombolas_valor': True

    }

)

fig_quilombolas_mun.update_layout(

    height= 450,

    width= 450,

    margin=dict(t=5, l=5, r=5, b=5)

)

 

# %% 5.FAMÍLIAS CIGANAS

 

# 5.1 GRÁFICO DA QUANTIDADE DE FAMÍLIAS CIGANAS ===============================================

df_ciganos = df_filtrado.groupby('area_influencia', as_index=False)['familias_ciganas_MIR'].sum()

total_ciganos_filtrado = df_filtrado['familias_ciganas_MIR'].sum()

 

fig_ciganos = px.bar( 

    df_ciganos, 

    x='familias_ciganas_MIR',

    y='area_influencia',

    title=f'Total de famílias ciganas: {total_ciganos_filtrado:,.0f}'.replace(',', '.'),

    orientation='h',

    color='area_influencia',

    color_discrete_map=mapa_de_cores,

    labels={'area_influencia': 'Área de influência', 

            'familias_ciganas_MIR': 'Famílias Ciganas'},

    barmode='group',

    text_auto=True,

    opacity=0.7  

)

fig_ciganos.update_layout(margin={"r": 0, "t": 20, "l": 0, "b": 0}, 

                             height=500,

                             bargap=0.0)

 

 

# 5.2 GRÁFICO SUNBURST COM. CIGANOS POR CIDADE 

fig_ciganos_mun = px.sunburst(

    df_filtrado, 

    path=['area_influencia', 'municipio'],

    values='familias_ciganas_MIR',

    color='area_influencia',

    color_discrete_map=mapa_de_cores,

    hover_data={

        'area_influencia': False,

        'familias_ciganas_MIR': True,

        'ciganos_MIR': True

    }

)

fig_ciganos_mun.update_layout(

    height= 450,

    width= 450,

    margin=dict(t=5, l=5, r=5, b=5)

)

 

# %% 6. MAPA INTERATIVO DAS POPULAÇÕES QUILOMBOLA E CIGANA

 

# 6.1 VALORES ABSOLUTOS

# a. Configuração das variáveis a exibir

variaveis = [

    {

        "coluna": "quilombolas_valor",

        "label": "População Quilombola",

        "escala": "Plasma"

    },

    {

        "coluna": "ciganos_MIR",

        "label": "População Cigana",

        "escala": "Plasma"  

    },

    {

        "coluna": "indigenas_valor",

        "label": "População Indígena",

        "escala": "Plasma"

    }

]

 

 

fig_mapa_pop_trad = go.Figure()

 

# b. Adiciona um traço (layer) para cada variável

for idx, var in enumerate(variaveis):

    col = var["coluna"]

    visivel = True if idx == 0 else False  # Apenas o primeiro começa visível

    

    # Texto de hover personalizado por município

    hover_texto = [

        f"<b>{muni}</b><br>"

        f"Território: {terr}<br>"

        f"Área de Influência: {area}<br>"

        f"{var['label']}: {val:,}"

        for muni, terr, area, val in zip(

            df_filtrado["municipio"],

            df_filtrado["territorio_identidade"],

            df_filtrado["area_influencia"],

            df_filtrado[col]

        )

    ]

    

    fig_mapa_pop_trad.add_trace(

        go.Choroplethmap(

            geojson=geojson_bahia,

            locations=df_filtrado["codigo_ibge"],

            featureidkey="properties.id",

            z=df_filtrado[col],

            colorscale=var["escala"],

            zmin=float(df_filtrado[col].min()),

            zmax=float(df_filtrado[col].max()),

            name=var["label"],

            visible=visivel,

            text=hover_texto,

            hoverinfo="text",

            marker_opacity=0.7,

            colorbar=dict(

                title=dict(text=var["label"]),

                x=1.02,

                len=0.75

            )

        )

    )

 

# c. Monta os botões do Dropdown alternando a visibilidade

 

botoes = []

total_tracos = len(variaveis)

 

for i, var in enumerate(variaveis):

    # Vetor de visibilidade: [True, False, False], [False, True, False], etc.

    visibilidade = [j == i for j in range(total_tracos)]

    

    botoes.append(

        dict(

            method="update",

            label=var["label"],

            args=[

                {"visible": visibilidade},  # Alterna os traços

                {"title.text": f"Distribuição: {var['label']}"}  # Atualiza título opcional

            ]

        )

    )

 

# d. Configuração final de layout do mapa

fig_mapa_pop_trad.update_layout(

    title=dict(text=f"Distribuição: {variaveis[0]['label']}", x=0.05, y=0.95),

    map=dict(

        style="open-street-map",

        center={"lat": -12.97, "lon": -38.50},

        zoom=6

    ),

    updatemenus=[

        dict(

            buttons=botoes,

            direction="down",

            showactive=True,

            x=0.02,

            xanchor="left",

            y=0.98,

            yanchor="top",

            bgcolor="white",

            bordercolor="#cccccc"

        )

    ],

    margin={"r": 0, "t": 40, "l": 0, "b": 0}

)

 

 

# 6.2 VALORES RELATIVOS

 

# a. Configuração das variáveis a exibir

variaveis = [

    {

        "coluna": "quilombolas_perc",

        "label": "População Quilombola",

        "escala": "Plasma"

    },

    {

        "coluna": "indigenas_perc",

        "label": "População Indígena",

        "escala": "Plasma"

    }

]

 

 

fig_mapa_pop_trad_rel = go.Figure()

 

# b. Adiciona um traço (layer) para cada variável

for idx, var in enumerate(variaveis):

    col = var["coluna"]

    visivel = True if idx == 0 else False  # Apenas o primeiro começa visível

    

    # Texto de hover personalizado por município

    hover_texto = [

        f"<b>{muni}</b><br>"

        f"Território: {terr}<br>"

        f"Área de Influência: {area}<br>"

        f"{var['label']}: {val:,}"

        for muni, terr, area, val in zip(

            df_filtrado["municipio"],

            df_filtrado["territorio_identidade"],

            df_filtrado["area_influencia"],

            df_filtrado[col]

        )

    ]

    

    fig_mapa_pop_trad_rel.add_trace(

        go.Choroplethmap(

            geojson=geojson_bahia,

            locations=df_filtrado["codigo_ibge"],

            featureidkey="properties.id",

            z=df_filtrado[col],

            colorscale=var["escala"],

            zmin=float(df_filtrado[col].min()),

            zmax=float(df_filtrado[col].max()),

            name=var["label"],

            visible=visivel,

            text=hover_texto,

            hoverinfo="text",

            marker_opacity=0.7,

            colorbar=dict(

                title=dict(text=var["label"]),

                x=1.02,

                len=0.75

            )

        )

    )

 

# c. Monta os botões do Dropdown alternando a visibilidade

 

botoes = []

total_tracos = len(variaveis)

 

for i, var in enumerate(variaveis):

    # Vetor de visibilidade: [True, False, False], [False, True, False], etc.

    visibilidade = [j == i for j in range(total_tracos)]

    

    botoes.append(

        dict(

            method="update",

            label=var["label"],

            args=[

                {"visible": visibilidade},  # Alterna os traços

                {"title.text": f"Distribuição: {var['label']}"}  # Atualiza título opcional

            ]

        )

    )

 

# d. Configuração final de layout do mapa

fig_mapa_pop_trad_rel.update_layout(

    title=dict(text=f"Distribuição: {variaveis[0]['label']}", x=0.05, y=0.95),

    map=dict(

        style="open-street-map",

        center={"lat": -12.97, "lon": -38.50},

        zoom=6

    ),

    updatemenus=[

        dict(

            buttons=botoes,

            direction="down",

            showactive=True,

            x=0.02,

            xanchor="left",

            y=0.98,

            yanchor="top",

            bgcolor="white",

            bordercolor="#cccccc"

        )

    ],

    margin={"r": 0, "t": 40, "l": 0, "b": 0}

)

 

 

# ABA INDICADORES SOCIOECONÔMICOS =============================================

 

 

# %% 7. MAPA DENSIDADE POPULACIONAL

 

valores = df_filtrado["densidade_demografica_hab_km"].dropna()

quantis = np.quantile(valores, [0.0, 0.20, 0.40, 0.60, 0.80, 0.95, 1.0])

 

# Garante valores estritamente crescentes caso haja empates e normaliza entre 0 e 1

quantis_unicos = np.maximum.accumulate(quantis)

posicoes = (quantis_unicos - quantis_unicos.min()) / (quantis_unicos.max() - quantis_unicos.min())

posicoes = np.clip(posicoes, 0, 1)

 

# 7 cores extraídas sequencialmente da paleta Plasma

cores_plasma = ["#0d0887", "#5302a3", "#8b0aa5", "#b83289", "#db5c68", "#f48849", "#f0f921"]

escala_quantis = list(zip(posicoes, cores_plasma))

 

fig_mapa_dens_dem = px.choropleth_map(

    df_filtrado, 

    geojson=geojson_bahia,

    locations="codigo_ibge",

    featureidkey="properties.id",

    color="densidade_demografica_hab_km",

    color_continuous_scale=escala_quantis,

    labels={

        "area_influencia": "Área de Influência",

        "densidade_demografica": "Densidade Demográfica",

        "populacao": "População",

        "urbanizacao": "Urbanização",

        "IDH_2010": "IDH",

        "indice_gini": "Índice de Gini",

        "beneficiados_PBF": "Beneficiados PBF",

        "PIB_per_capita": "PIB Per Capita"

    },

    hover_name="municipio",

    hover_data={

        "Pescadores": False,

        "area_influencia": True,

        "densidade_demografica": True,

        "codigo_ibge": False,

        "comunidades_quilombolas": False,

        "localidades_indigenas": False,

        "territorio_identidade": True,

        "populacao": True,

        "urbanizacao": True,

        "IDH_2010": True,

        "indice_gini": True,

        "beneficiados_PBF": True,

        "PIB": True,

        "PIB_per_capita": True

    },

    zoom=7,

    center={"lat": -12.97, "lon": -38.50},

    map_style="open-street-map",

    opacity=0.7

)

 

fig_mapa_dens_dem.update_layout(

    margin={"r": 0, "t": 0, "l": 0, "b": 0},

    coloraxis_colorbar=dict(title="Densidade (hab./km²)")

)

 

 

 

# %% 8. TREEMAP com PIB 

fig_tm_PIB_ai = px.treemap(

    df_filtrado,

    path=['municipio', 'PIB'],

    values='PIB_valor', 

    color='area_influencia',

    color_discrete_map=mapa_de_cores,

    hover_data={'PIB': False, 'area_influencia': True}

)

fig_tm_PIB_ai.update_layout(margin=dict(t=50, l=25, r=25, b=25))

 

 

# %% 9. TREEMAP POPULAÇÃO 

total_pop_filtrada = df_filtrado['populacao_valor'].sum() if 'populacao_valor' in df_filtrado.columns else 0

 

fig_pop = px.treemap(

    df_filtrado,

    path=['municipio', 'populacao'],

    values='populacao_valor', 

    color='area_influencia',

    color_discrete_map=mapa_de_cores,

    title=f'População Selecionada: {total_pop_filtrada:,.0f}'.replace(',', '.'),

    hover_data={'area_influencia': True}

)

fig_pop.update_layout(margin=dict(t=50, l=25, r=25, b=25))

 

 

# %% 10. GRÁFICO SUNBURST ESTOQUE EMPREGOS FORMAIS 

fig_emp = px.sunburst(

    df_filtrado, 

    path=['area_influencia', 'municipio'],

    values='estoque_emprego_formal_valor',

    color='area_influencia',

    color_discrete_map=mapa_de_cores,

    hover_data={

        'area_influencia': False,

        'estoque_emprego_formal': True,

        'saldo_emp_formal': True,

        'estoque_servicos': True,

        'estoque_comercio': True,

        'estoque_industria_2025': True,

        'estoque_agro': True,

        'estoque_const.civil': True

    }

)

fig_emp.update_layout(

    height=500,

    width=700,

    margin=dict(t=10, l=10, r=10, b=10)

)

 

 

# %% 11. MAPA TX ANALFABETISMO 

 

 

fig_mapa_edu = px.choropleth_map(

    df_filtrado, 

    geojson=geojson_bahia,

    locations="codigo_ibge",

    featureidkey="properties.id",

    color="analfabetismo_perc",     

    color_continuous_scale='Plasma',

    labels={'territorio_identidade': 'Território de Identidade'},

    hover_name="municipio",

    hover_data={"area_influencia": True, "codigo_ibge": False},

    zoom=7,

    center={"lat": -12.97, "lon": -38.50},

    map_style="open-street-map",

    opacity=0.7

)

 

fig_mapa_edu.update_layout(

    height=500,

    width=700,

    margin=dict(t=10, l=10, r=10, b=10)

)

 

# %% 12. MAPA INTERATIVO DA TX PESSOAS QUE RECEBEM BPC 

fig_mapa_bpc = px.choropleth_map(

    df_filtrado, 

    geojson=geojson_bahia,

    locations="codigo_ibge",

    featureidkey="properties.id",

    color="beneficiados_PBF_perc",     

    color_continuous_scale='Plasma',

    labels={'territorio_identidade': 'Território de Identidade'},

    hover_name="municipio",

    hover_data={"area_influencia": True, "codigo_ibge": False},

    zoom=7,

    center={"lat": -12.97, "lon": -38.50},

    map_style="open-street-map",

    opacity=0.7

)

fig_mapa_bpc.update_layout(margin={"r": 0, "t": 0, "l": 0, "b": 0})

 

 

# %% 13. EMPREENDIMENTOSECONÔMICOS SOLIDÁROS

 

 

# 13.1 MAPA INTERATIVO VALOR TOTAL

# a. Configuração das variáveis a exibir

variaveis = [

    {

        "coluna": "empsol_total",

        "label": "Total",

        "escala": "Plasma"

    },

    {

        "coluna": "empsol_aprovado",

        "label": "Aprovados",

        "escala": "Plasma"  

    },

    {

        "coluna": "empsol_processo_aprovacao",

        "label": "Processo de Aprovação",

        "escala": "Plasma"

    }

]

 

 

fig_mapa_empsol = go.Figure()

 

# b. Adiciona um traço (layer) para cada variável

for idx, var in enumerate(variaveis):

    col = var["coluna"]

    visivel = True if idx == 0 else False  # Apenas o primeiro começa visível

    

    # Texto de hover personalizado por município

    hover_texto = [

        f"<b>{muni}</b><br>"

        f"Território: {terr}<br>"

        f"Área de Influência: {area}<br>"

        f"{var['label']}: {val:,}"

        for muni, terr, area, val in zip(

            df_filtrado["municipio"],

            df_filtrado["territorio_identidade"],

            df_filtrado["area_influencia"],

            df_filtrado[col]

        )

    ]

    

    fig_mapa_empsol.add_trace(

        go.Choroplethmap(

            geojson=geojson_bahia,

            locations=df_filtrado["codigo_ibge"],

            featureidkey="properties.id",

            z=df_filtrado[col],

            colorscale=var["escala"],

            zmin=float(df_filtrado[col].min()),

            zmax=float(df_filtrado[col].max()),

            name=var["label"],

            visible=visivel,

            text=hover_texto,

            hoverinfo="text",

            marker_opacity=0.7,

            colorbar=dict(

                title=dict(text=var["label"]),

                x=1.02,

                len=0.75

            )

        )

    )

 

# c. Monta os botões do Dropdown alternando a visibilidade

 

botoes = []

total_tracos = len(variaveis)

 

for i, var in enumerate(variaveis):

    # Vetor de visibilidade: [True, False, False], [False, True, False], etc.

    visibilidade = [j == i for j in range(total_tracos)]

    

    botoes.append(

        dict(

            method="update",

            label=var["label"],

            args=[

                {"visible": visibilidade},  # Alterna os traços

                {"title.text": f"Distribuição: {var['label']}"}  # Atualiza título opcional

            ]

        )

    )

 

# d. Configuração final de layout do mapa

fig_mapa_empsol.update_layout(

    title=dict(text=f"Distribuição: {variaveis[0]['label']}", x=0.05, y=0.95),

    map=dict(

        style="open-street-map",

        center={"lat": -12.97, "lon": -38.50},

        zoom=6

    ),

    updatemenus=[

        dict(

            buttons=botoes,

            direction="down",

            showactive=True,

            x=0.02,

            xanchor="left",

            y=0.98,

            yanchor="top",

            bgcolor="white",

            bordercolor="#cccccc"

        )

    ],

    margin={"r": 0, "t": 40, "l": 0, "b": 0}

)

 

 

 

 

# %% ==========================================================================

# ABAS

# =============================================================================

 

aba_vs,aba_com_trad, aba_economia, aba_educ, aba_ecosol, aba_ref = st.tabs(["🗺️ Visão Geral",

                                                                           "🌳Comunidades Tradicionais",

                                                                           "📈 Indicadores Econômicos",

                                                                           "🎓 Educação e Qualificação Profissional",

                                                                           "👩‍🔧Empreendimentos Econômicos Solidários",

                                                                           "📜 Notas estatísticas e Referências"])

 

 

# ==============================================================================

# ABA 1: VISÃO GERAL

# ==============================================================================

with aba_vs:

   

    st.subheader(" 🌍 Distribuição das Áreas de Influência")

    st.markdown("#### Recorte Geográfico")

    st.markdown(

            """

            Municípios do Estado da Bahia impactados pelo empreendimento.  

            Áreas de Influência classificadas de acordo com o Relatório de Impacto Ambiental - RIMA.  

            """)

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)

 

    st.subheader("Territórios de Identidade Afetados")

    qtd_municipios_filtrados = df_filtrado['municipio'].nunique()

    st.markdown(f"**{qtd_municipios_filtrados} Cidades selecionadas no filtro atual**")

    st.plotly_chart(fig_mapa_reg, use_container_width=True)

    st.write("---")

    

 

    col_crono, col_info = st.columns(2)

    with col_crono:

        st.subheader("🗓️ Cronograma do Empreendimento")

        st.image("dados/cronograma.jpg")

    with col_info:

        st.subheader("🚛 Integração Logística")

        st.image("dados/integracao_logistica.jpg")

    st.write("---")

 

    st.subheader("🌉 Conexões")

    st.markdown("#### Extensão total do Empreendimento")

    st.image("dados/conexao_ponte.jpg")

 

    st.markdown("#### Acessos que ligam à ponte em Salvador")

    st.image("dados/conexao_ponte_ssa.jpg")

 

    st.markdown("#### Acessos que ligam à ponte na Ilha de Itaparica")

    st.image("dados/conexao_ponte_itaparica.jpg")

 

 

# ==============================================================================

# ABA 2: COMUNIDADES TRADICIONAIS

# ==============================================================================

with aba_com_trad:

     

    st.subheader("🚣 Pescadores")

    col_pesc_1, col_pesc_2 = st.columns(2)

    with col_pesc_1:

        st.plotly_chart(fig_pescadores, use_container_width=True)

    with col_pesc_2:

        st.plotly_chart(fig_pesc_mun, use_container_width=True)

        

    st.divider()

  

    st.subheader("🏘️ Comunidades Quilombolas")

    col_quilombolas_1, col_quilombolas_2 = st.columns(2)

    with col_quilombolas_1:

        st.plotly_chart(fig_quilombos, use_container_width=True)

    with col_quilombolas_2:

        st.plotly_chart(fig_quilombolas_mun, use_container_width=True)

 

    st.divider()

 

    st.subheader("☸️ Famílias Ciganas")

    col_ciganos_1, col_ciganos_2 = st.columns(2)

    with col_ciganos_1:

        st.plotly_chart(fig_ciganos, use_container_width=True)

    with col_ciganos_2:

        st.plotly_chart(fig_ciganos_mun, use_container_width=True)

      

    st.divider()

 

    st.subheader(" Distribuição Regional das Populações Tradicionais")

    col_mapa_abs, col_mapa_rel = st.columns(2)

    with col_mapa_abs:

        st.markdown("#### População Total da Comunidade")

        st.plotly_chart(fig_mapa_pop_trad, use_container_width=True)

    with col_mapa_rel:

        st.markdown("#### Proporção da População do Município (%)")

        st.plotly_chart(fig_mapa_pop_trad_rel, use_container_width=True)

 

   

# ==============================================================================

# CONTEÚDO DA ABA 2: INDICADORES ECONÔMICOS

# ==============================================================================

with aba_economia:

 

    st.subheader("Densidade Demográfica (hab./km²)")

    st.plotly_chart(fig_mapa_dens_dem, use_container_width=True)

    

    st.subheader("População (2025)")

    st.plotly_chart(fig_pop, use_container_width=True)

 

    st.subheader("Produto Interno Bruto - PIB (2023)")

    st.plotly_chart(fig_tm_PIB_ai, use_container_width=True)

  

    

    st.subheader("Estoque de Empregos formais - RAIS 2025")

    st.plotly_chart(fig_emp, use_container_width=True)

      

# ==============================================================================

# CONTEÚDO DA ABA 3: QUALIFICAÇÃO PROFISSIONAL E DADOS DE EDUCAÇÃO

# ==============================================================================

 

 

with aba_educ:

        st.subheader("Taxa de Analfabetismo (%)")

        st.plotly_chart(fig_mapa_edu, use_container_width=True)

      

 

# ==============================================================================

# CONTEÚDO DA ABA 4: ECONOMIA SOLIDÁRIA

# ==============================================================================

 

with aba_ecosol:

        st.subheader("Distribuição de Empreendimentos Econômicos Solidários")

        total_empsol = df_filtrado['empsol_total'].sum() if 'empsol_total' in df_filtrado.columns else 0

        total_empsol_aprov = df_filtrado['empsol_aprovado'].sum() if 'empsol_aprovado' in df_filtrado.columns else 0

        total_empsol_proc_aprov = df_filtrado['empsol_processo_aprovacao'].sum() if 'empsol_processo_aprovacao' in df_filtrado.columns else 0

        st.markdown(f"**Total: {total_empsol}**")

        st.markdown(f"**Aprovados: {total_empsol_aprov}**")

        st.markdown(f"**Em Processo de Aprovação: {total_empsol_proc_aprov}**")

        st.plotly_chart(fig_mapa_empsol, use_container_width=True)

      

        

# ==============================================================================

# CONTEÚDO DA ABA 5: ESTATÍSTICAS E REFERÊNCIAS

# ==============================================================================

 

with aba_ref:

  st.subheader("📊 Notas Estatísticas (Base Geral)")

  st.markdown("<br>", unsafe_allow_html=True)

  

  info_col1, info_col2, info_col3 = st.columns(3)

  

  with info_col1:

    st.markdown("#### 🚣 Pescadores")

    st.markdown(

            f"""

            * **Total no Filtro:** {total_pescadores_filtrado:,.0f}

            * Total geral da base (74.668) representa **42,2%** da Bahia.

            """

        )

            

  with info_col2:

    st.markdown("##### ⛺ Comunidades Indígenas")

    st.markdown(

            """

            * Total de aldeias indígenas = 4 (2 em Camaçari e 2 em Camamú).  

            * Representa **1,1%** do total do estado da Bahia.

            """

        )

        

  with info_col3:

    st.markdown("##### 🏘️ Comunidades Quilombolas")

    st.markdown(

            f"""

            * **Total no Filtro:** {total_quilombos_filtrado:,.0f}

            * Total geral da base (283) representa **15,6%** da Bahia.

            """

        )

  

  st.divider()

 

 

  st.subheader(" 📌 Notas Metodológicas")

  st.markdown("### Fonte dos Dados")

  st.markdown(

            """

            * **Comunidades quilombolas e aldeias indígenas:** Censo Demográfico IBGE 2022.

            * **Comunidades Ciganas:** Dados disponibilizados pelo Ministério da Igualdade Racial (MIR).

            * **Pescadores:** Ministério da Pesca e Aquicultura (Painel Unificado do RGP).

            * **Indicadores socioeconômicos:** SEI Bahia.

            """

        )
