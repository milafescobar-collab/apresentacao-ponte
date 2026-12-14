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

    /* Etiquetas (tags) selecionadas nos filtros */
    [data-testid="stSidebar"] .stMultiSelect [data-baseweb="tag"],
    [data-testid="stSidebar"] span[data-baseweb="tag"] {
        background-color: var(--cor-tag-filtro) !important;
        color: #FFFFFF !important;
        border-radius: 6px !important;
        border: none !important;
    }

    /* Ícone "x" dentro da etiqueta do filtro */
    [data-testid="stSidebar"] [data-baseweb="tag"] svg {
        fill: #E2F1F4 !important;
    }

    /* Containers com borda (efeito card branco) */
    [data-testid="stVerticalBlockBorderWrapper"] {
        background-color: var(--cor-card);
        border-radius: 10px;
        padding: 12px;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.06);
    }

    /* Abas mais legíveis */
    button[data-baseweb="tab"] {
        font-family: 'Inter', sans-serif !important;
        font-weight: 600;
        color: #4A5568;
    }
    button[data-baseweb="tab"][aria-selected="true"] {
        color: var(--cor-destaque) !important;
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
            size=12,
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
            font=dict(size=11, color="#334155")
        ),
        xaxis=dict(
            showgrid=True,
            gridcolor="#E2E8F0",
            zeroline=False,
            linecolor="#CBD5E1",
            automargin=True,
            title_standoff=14
        ),
        yaxis=dict(
            showgrid=False,
            zeroline=False,
            linecolor="#CBD5E1",
            automargin=True,
            title_standoff=14
        ),
        hoverlabel=dict(
            bgcolor="#FFFFFF",
            bordercolor="#CBD5E1",
            font=dict(family="Inter, Segoe UI, sans-serif", size=12, color="#1C2833")
        ),
        margin=dict(l=20, r=20, t=55, b=45, autoexpand=True)
    )
)

pio.templates.default = "tema_dashboard"


def exibir_grafico(figura, altura=None, mostrar_legenda=None):
    layout_extra = dict(margin=dict(autoexpand=True))
    if altura is not None:
        layout_extra["height"] = altura
    if mostrar_legenda is not None:
        layout_extra["showlegend"] = mostrar_legenda
    figura.update_layout(**layout_extra)
    figura.update_xaxes(automargin=True)
    figura.update_yaxes(automargin=True)
    st.plotly_chart(figura, use_container_width=True, theme=None)


# %% ==============================================================================
# DADOS
# =================================================================================

tabela = pd.read_csv(
    "dados/df.csv",
    encoding="latin-1",
    sep=";"
)

# Remove possíveis espaços extras no nome das colunas
tabela.columns = tabela.columns.str.strip()

# Carregar a base de dados de coordenadas do Brasil
cod_municipios = pd.read_csv(
    "dados/municipios.csv",
    encoding="latin-1",
    sep=";"
)

# Filtrar apenas o estado da Bahia (Código IBGE = 29)
df_bahia = cod_municipios[cod_municipios['codigo_uf'] == 29].copy()

# Carregar o arquivo GeoJSON baixado localmente
with open("dados/geojs-29-mun.json", "r", encoding="utf-8") as f:
    geojson_bahia = json.load(f)


# AJUSTES DF

tabela = tabela.dropna(subset=["area_influencia"])
tabela["INDUSTRIAL"] = tabela["INDUSTRIAL"].fillna(0)

# Converter o ID do IBGE para Texto (String) para conversar com o GeoJSON
df_bahia['codigo_ibge'] = df_bahia['codigo_ibge'].astype(str)
tabela['cod_ibge'] = tabela['cod_ibge'].astype(str)

# Mesclar os DataFrames (Merge)
df = pd.merge(
    tabela,
    df_bahia[['codigo_ibge', 'latitude', 'longitude']],
    left_on='cod_ibge',
    right_on='codigo_ibge',
    how='left'
)

# Remover nulos e converter tipos numéricos
df['Pescadores'] = df['Pescadores'].fillna(0).astype(int)
df['comunidades_quilombolas'] = df['comunidades_quilombolas'].fillna(0).astype(int)

colunas_decimais = [
    'urbanizacao_perc', 'quilombolas_perc', 'indigenas_perc',
    'analfabetismo_perc', 'IDH_2010_valor', 'beneficiados_PBF_perc',
    'densidade_demografica_hab_km', 'PIB_per_capita_valor',
    'VAB_com_serv_2021', 'VAB_agro_2021', 'VAB_ind_2021'
]
for col in colunas_decimais:
    df[col] = df[col].astype(str).str.replace(',', '.').astype(float)

# %% CARREGAMENTO E LIMPEZA DOS DADOS DO CADSOL

df_cadsol = pd.read_csv(
    "dados/cadsol.csv",
    encoding="latin-1",
    sep=";"
)

df_cadsol = df_cadsol.rename(columns={
    "Cod_ibge": "codigo_ibge",
    "Município": "municipio",
    "Status do Processo": "status_processo",
    "Quantas se identificam como mulheres?": "mulheres",
    "Quantos se identificam como homens?": "homens",
    "Quantos se identificam com outros gêneros?": "outros_generos",
    "Quantidade de participantes (sócios(as) Total)": "total_socios",
    "Forma de Organização": "forma_organizacao",
    "Selecione o ramo de atuação do empreendimento": "ramo_atuacao"
})

df_cadsol["codigo_ibge"] = df_cadsol["codigo_ibge"].astype(str).str.strip()
df_cadsol["ramo_atuacao"] = df_cadsol["ramo_atuacao"].fillna("Não informado")
for c in ["mulheres", "homens", "outros_generos", "total_socios"]:
    df_cadsol[c] = df_cadsol[c].fillna(0).astype(int)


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

# Filtro 2: Território de Identidade
opcoes_territorio = sorted(
    df[df['area_influencia'].isin(filtro_area)]['territorio_identidade'].dropna().unique()
)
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

# %% 2. GRÁFICO ÁREAS DE INFLUÊNCIA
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
fig.update_layout(margin={"r": 0, "t": 35, "l": 0, "b": 0}, height=460, legend_title_text="")


# %% 2.1 MAPA DOS TERRITÓRIOS DE IDENTIDADE
fig_mapa_reg = px.choropleth_map(
    df_filtrado,
    geojson=geojson_bahia,
    locations="codigo_ibge",
    featureidkey="properties.id",
    color="territorio_identidade",
    color_discrete_map=mapa_cores_territorio,
    labels={
        "area_influencia": "Área de Influência",
        "territorio_identidade": "Território de Identidade",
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
fig_mapa_reg.update_layout(margin={"r": 0, "t": 35, "l": 0, "b": 0}, height=460, legend_title_text="")


# %% ABA COMUNIDADES TRADICIONAIS =============================================

# %% 3. PESCADORES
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
    labels={'area_influencia': ''},
    barmode='group',
    text_auto=True,
    opacity=0.85
)
fig_pescadores.update_traces(cliponaxis=False)
fig_pescadores.update_layout(
    margin={"r": 30, "t": 45, "l": 20, "b": 45, "autoexpand": True},
    height=420,
    bargap=0.25,
    showlegend=False
)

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
fig_pesc_mun.update_layout(height=420, margin=dict(t=10, l=10, r=10, b=10))


# %% 4. COMUNIDADES QUILOMBOLAS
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
    labels={
        'area_influencia': '',
        'comunidades_quilombolas': 'Total de Comunidades Quilombolas'
    },
    barmode='group',
    text_auto=True,
    opacity=0.85
)
fig_quilombos.update_traces(cliponaxis=False)
fig_quilombos.update_layout(
    margin={"r": 30, "t": 45, "l": 20, "b": 45, "autoexpand": True},
    height=420,
    bargap=0.25,
    showlegend=False
)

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
fig_quilombolas_mun.update_layout(height=420, margin=dict(t=10, l=10, r=10, b=10))


# %% 5. FAMÍLIAS CIGANAS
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
    labels={
        'area_influencia': '',
        'familias_ciganas_MIR': 'Famílias Ciganas'
    },
    barmode='group',
    text_auto=True,
    opacity=0.85
)
fig_ciganos.update_traces(cliponaxis=False)
fig_ciganos.update_layout(
    margin={"r": 30, "t": 45, "l": 20, "b": 45, "autoexpand": True},
    height=420,
    bargap=0.25,
    showlegend=False
)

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
fig_ciganos_mun.update_layout(height=420, margin=dict(t=10, l=10, r=10, b=10))


# %% 6. MAPA INTERATIVO DAS POPULAÇÕES TRADICIONAIS

# 6.1 VALORES ABSOLUTOS
variaveis_abs = [
    {"coluna": "quilombolas_valor", "label": "População Quilombola", "escala": "Plasma"},
    {"coluna": "ciganos_MIR", "label": "População Cigana", "escala": "Plasma"},
    {"coluna": "indigenas_valor", "label": "População Indígena", "escala": "Plasma"}
]

fig_mapa_pop_trad = go.Figure()

for idx, var in enumerate(variaveis_abs):
    col = var["coluna"]
    visivel = (idx == 0)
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
            colorbar=dict(title=dict(text=var["label"]), x=1.02, len=0.75)
        )
    )

botoes_abs = [
    dict(
        method="update",
        label=var["label"],
        args=[
            {"visible": [j == i for j in range(len(variaveis_abs))]},
            {"title.text": f"Distribuição: {var['label']}"}
        ]
    )
    for i, var in enumerate(variaveis_abs)
]

fig_mapa_pop_trad.update_layout(
    title=dict(text=f"Distribuição: {variaveis_abs[0]['label']}", x=0.02, y=0.97),
    height=460,
    map=dict(style="open-street-map", center={"lat": -12.97, "lon": -38.50}, zoom=6),
    updatemenus=[
        dict(
            buttons=botoes_abs,
            direction="down",
            showactive=True,
            x=0.02,
            xanchor="left",
            y=0.96,
            yanchor="top",
            bgcolor="#FFFFFF",
            bordercolor="#CBD5E1",
            font=dict(size=12, color="#1C2833")
        )
    ],
    margin={"r": 0, "t": 45, "l": 0, "b": 0}
)


# 6.2 VALORES RELATIVOS
variaveis_rel = [
    {"coluna": "quilombolas_perc", "label": "População Quilombola", "escala": "Plasma"},
    {"coluna": "indigenas_perc", "label": "População Indígena", "escala": "Plasma"}
]

fig_mapa_pop_trad_rel = go.Figure()

for idx, var in enumerate(variaveis_rel):
    col = var["coluna"]
    visivel = (idx == 0)
    hover_texto = [
        f"<b>{muni}</b><br>"
        f"Território: {terr}<br>"
        f"Área de Influência: {area}<br>"
        f"{var['label']}: {val:,}%"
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
            colorbar=dict(title=dict(text=var["label"]), x=1.02, len=0.75)
        )
    )

botoes_rel = [
    dict(
        method="update",
        label=var["label"],
        args=[
            {"visible": [j == i for j in range(len(variaveis_rel))]},
            {"title.text": f"Distribuição: {var['label']}"}
        ]
    )
    for i, var in enumerate(variaveis_rel)
]

fig_mapa_pop_trad_rel.update_layout(
    title=dict(text=f"Distribuição: {variaveis_rel[0]['label']}", x=0.02, y=0.97),
    height=460,
    map=dict(style="open-street-map", center={"lat": -12.97, "lon": -38.50}, zoom=6),
    updatemenus=[
        dict(
            buttons=botoes_rel,
            direction="down",
            showactive=True,
            x=0.02,
            xanchor="left",
            y=0.96,
            yanchor="top",
            bgcolor="#FFFFFF",
            bordercolor="#CBD5E1",
            font=dict(size=12, color="#1C2833")
        )
    ],
    margin={"r": 0, "t": 45, "l": 0, "b": 0}
)


# ABA INDICADORES SOCIOECONÔMICOS =============================================

# %% 7. MAPA DENSIDADE POPULACIONAL
valores = df_filtrado["densidade_demografica_hab_km"].dropna()
cores_plasma = ["#0d0887", "#5302a3", "#8b0aa5", "#b83289", "#db5c68", "#f48849", "#f0f921"]

if len(valores) > 1 and valores.max() > valores.min():
    quantis = np.quantile(valores, [0.0, 0.20, 0.40, 0.60, 0.80, 0.95, 1.0])
    quantis_unicos = np.maximum.accumulate(quantis)
    posicoes = (quantis_unicos - quantis_unicos.min()) / (quantis_unicos.max() - quantis_unicos.min())
    posicoes = np.clip(posicoes, 0, 1)
    escala_quantis = list(zip(posicoes, cores_plasma))
else:
    escala_quantis = "Plasma"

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
    margin={"r": 0, "t": 10, "l": 0, "b": 0},
    height=450,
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
fig_tm_PIB_ai.update_layout(height=450, margin=dict(t=20, l=10, r=10, b=10))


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
fig_pop.update_layout(height=450, margin=dict(t=45, l=10, r=10, b=10))


# %% 10. VAB
var_vab = [
    {"coluna": "VAB_com_serv_2021", "label": "VAB Comércio e Serviços", "escala": "Plasma"},
    {"coluna": "VAB_agro_2021", "label": "VAB Agropecuária", "escala": "Plasma"},
    {"coluna": "VAB_ind_2021", "label": "VAB Indústria", "escala": "Plasma"}
]

fig_vab = go.Figure()

for idx, var in enumerate(var_vab):
    col = var["coluna"]
    visivel = (idx == 0)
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

    fig_vab.add_trace(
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
            colorbar=dict(title=dict(text=var["label"]), x=1.02, len=0.75)
        )
    )

botoes_vab = [
    dict(
        method="update",
        label=var["label"],
        args=[
            {"visible": [j == i for j in range(len(var_vab))]},
            {"title.text": f"Distribuição: {var['label']}"}
        ]
    )
    for i, var in enumerate(var_vab)
]

fig_vab.update_layout(
    title=dict(text=f"Distribuição: {var_vab[0]['label']}", x=0.02, y=0.97),
    height=460,
    map=dict(style="open-street-map", center={"lat": -12.97, "lon": -38.50}, zoom=6),
    updatemenus=[
        dict(
            buttons=botoes_vab,
            direction="down",
            showactive=True,
            x=0.02,
            xanchor="left",
            y=0.96,
            yanchor="top",
            bgcolor="#FFFFFF",
            bordercolor="#CBD5E1",
            font=dict(size=12, color="#1C2833")
        )
    ],
    margin={"r": 0, "t": 45, "l": 0, "b": 0}
)


# %% 11. EMPREGO FORMAL: ESTOQUE, SALDO E SETORES
df_emp = df_filtrado.copy()
df_emp["taxa_cresc_emp"] = np.where(
    df_emp["estoque_emprego_formal_valor"] > 0,
    (df_emp["saldo_emp_formal_valor"] / df_emp["estoque_emprego_formal_valor"]) * 100,
    0
)

# 11.1 GRÁFICO DE DISPERSÃO (PORTE x DINAMISMO RELATIVO)
fig_disp_emp = px.scatter(
    df_emp,
    x="estoque_emprego_formal_valor",
    y="taxa_cresc_emp",
    size="populacao_valor",
    color="area_influencia",
    color_discrete_map=mapa_de_cores,
    hover_name="municipio",
    log_x=True,
    labels={
        "estoque_emprego_formal_valor": "Estoque de Empregos Formais (escala log)",
        "taxa_cresc_emp": "Variação Relativa: Saldo / Estoque (%)",
        "area_influencia": ""
    },
    hover_data={
        "estoque_emprego_formal": True,
        "saldo_emp_formal": True,
        "taxa_cresc_emp": ":.2f",
        "estoque_emprego_formal_valor": False,
        "populacao_valor": False
    }
)
fig_disp_emp.add_hline(
