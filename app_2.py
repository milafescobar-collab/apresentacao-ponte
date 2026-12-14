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

# Limpeza de projetos_pmq
df["projetos_pmq"] = df["projetos_pmq"].fillna(0).astype(int)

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
fig_disp_emp.add_hline(y=0, line_dash="dash", line_color="#94A3B8", annotation_text="Estabilidade (0%)")
fig_disp_emp.update_layout(
    height=460,
    legend_title_text="",
    xaxis=dict(automargin=True, title_standoff=14),
    yaxis=dict(automargin=True, title_standoff=14),
    margin=dict(l=20, r=20, t=65, b=55, autoexpand=True)
)

# 11.2 BARRAS DIVERGENTES DE SALDO (MAIORES POSITIVOS + TODOS OS NEGATIVOS)
df_pos = df_emp[df_emp["saldo_emp_formal_valor"] > 0].nlargest(10, "saldo_emp_formal_valor")
df_neg = df_emp[df_emp["saldo_emp_formal_valor"] < 0].nsmallest(10, "saldo_emp_formal_valor")
df_saldo_destaque = pd.concat([df_neg, df_pos]).sort_values("saldo_emp_formal_valor")
df_saldo_destaque["direcao"] = np.where(df_saldo_destaque["saldo_emp_formal_valor"] >= 0, "Positivo", "Negativo")

fig_saldo_div = px.bar(
    df_saldo_destaque,
    x="saldo_emp_formal_valor",
    y="municipio",
    color="direcao",
    orientation="h",
    text_auto=True,
    color_discrete_map={"Positivo": "#1A6B7C", "Negativo": "#C0392B"},
    labels={
        "saldo_emp_formal_valor": "Saldo de Empregos Formais",
        "municipio": "",
        "direcao": ""
    },
    hover_data={"estoque_emprego_formal": True, "area_influencia": True, "direcao": False}
)
fig_saldo_div.update_traces(cliponaxis=False)
fig_saldo_div.add_vline(x=0, line_color="#475569", line_width=1)
fig_saldo_div.update_layout(
    height=460,
    showlegend=True,
    legend_title_text="",
    xaxis=dict(automargin=True, title_standoff=14),
    yaxis=dict(automargin=True, ticksuffix="  "),
    margin=dict(l=20, r=35, t=50, b=55, autoexpand=True)
)

# 11.3 COMPOSIÇÃO SETORIAL DO ESTOQUE (100% EMPILHADA POR ÁREA DE INFLUÊNCIA)
mapa_setores = {
    "estoque_servicos_valor": "Serviços",
    "estoque_comercio_valor": "Comércio",
    "estoque_industria_valor": "Indústria",
    "estoque_const.civil_valor": "Construção Civil",
    "estoque_agro_valor": "Agropecuária"
}
df_setores = df_emp.groupby("area_influencia", as_index=False)[list(mapa_setores.keys())].sum()
df_setores = df_setores.rename(columns=mapa_setores)
cols_setores = list(mapa_setores.values())

df_setores["total_set"] = df_setores[cols_setores].sum(axis=1)
for c in cols_setores:
    df_setores[c] = np.where(df_setores["total_set"] > 0, df_setores[c] / df_setores["total_set"] * 100, 0)

df_setores_long = df_setores.melt(
    id_vars="area_influencia",
    value_vars=cols_setores,
    var_name="Setor",
    value_name="Participação (%)"
)

fig_setores = px.bar(
    df_setores_long,
    x="Participação (%)",
    y="area_influencia",
    color="Setor",
    orientation="h",
    text=df_setores_long["Participação (%)"].map(lambda v: f"{v:.1f}%" if v >= 5 else ""),
    color_discrete_sequence=["#1B365D", "#1A6B7C", "#2E86AB", "#F59E0B", "#59A14F"],
    labels={"area_influencia": "", "Setor": ""}
)
fig_setores.update_layout(
    barmode="stack",
    xaxis_range=[0, 100],
    height=340,
    legend_title_text="",
    margin=dict(l=20, r=20, t=50, b=45, autoexpand=True)
)


# %% 12. EDUCAÇÃO

# 12.1 MAPA TX ANALFABETISMO
fig_mapa_edu = px.choropleth_map(
    df_filtrado,
    geojson=geojson_bahia,
    locations="codigo_ibge",
    featureidkey="properties.id",
    color="analfabetismo_perc",
    color_continuous_scale='Plasma',
    labels={
        'territorio_identidade': 'Território de Identidade',
        'area_influencia': 'Área de Influência',
        'analfabetismo': 'Analfabetismo (%)'
    },
    hover_name="municipio",
    hover_data={
        "area_influencia": True,
        "codigo_ibge": False,
        "territorio_identidade": True,
        "analfabetismo": True,
    },
    zoom=7,
    center={"lat": -12.97, "lon": -38.50},
    map_style="open-street-map",
    opacity=0.7
)
fig_mapa_edu.update_layout(height=460, margin=dict(t=10, l=0, r=0, b=0))


# 12.2 MAPA IDEB ENSINO MÉDIO
fig_mapa_ideb = px.choropleth_map(
    df_filtrado,
    geojson=geojson_bahia,
    locations="codigo_ibge",
    featureidkey="properties.id",
    color="IDEB_ensino_medio",
    color_continuous_scale='Plasma',
    labels={
        'territorio_identidade': 'Território de Identidade',
        'area_influencia': 'Área de Influência',
        'IDEB_ensino_medio': 'IDEB Ensino Médio'
    },
    hover_name="municipio",
    hover_data={
        "area_influencia": True,
        "codigo_ibge": False,
        "territorio_identidade": True,
        "IDEB_ensino_medio": True,
    },
    zoom=7,
    center={"lat": -12.97, "lon": -38.50},
    map_style="open-street-map",
    opacity=0.7
)
fig_mapa_ideb.update_layout(height=460, margin=dict(t=10, l=0, r=0, b=0))


# 12.3 PROGRAMA MANOEL QUERINO

# Quantidade de cursos por município
df["qtd_cursos_pmq"] = df["cursos"].fillna("").apply(
    lambda x: len([c.strip() for c in str(x).split("\n") if c.strip()])
)

# Padronização leve de grafia nos nomes dos cursos
correcoes_cursos = {
    "Cuidador de Idoso": "Cuidador de Idosos",
    "Auxiliar administrativo": "Auxiliar Administrativo",
    "Energia Solar Fotovaltaica": "Energia Solar Fotovoltaica",
    "Recpcionista": "Recepcionista",
    "Design Gráco com IA": "Design Gráfico com IA",
    "Informatica": "Informática",
    "Social Midia": "Social Media",
}

# Explode a coluna de cursos para contagem real por curso e por município
df_pmq_cursos = (
    df_filtrado[["codigo_ibge", "municipio", "area_influencia", "territorio_identidade", "projetos_pmq", "cursos"]]
    .dropna(subset=["cursos"])
    .assign(curso=lambda d: d["cursos"].str.split("\n"))
    .explode("curso")
)
df_pmq_cursos["curso"] = df_pmq_cursos["curso"].str.strip().replace(correcoes_cursos)
df_pmq_cursos = df_pmq_cursos[df_pmq_cursos["curso"] != ""]

# 12.3.1 Mapa de Projetos PMQ
fig_mapa_pmq = px.choropleth_map(
    df_filtrado,
    geojson=geojson_bahia,
    locations="codigo_ibge",
    featureidkey="properties.id",
    color="projetos_pmq",
    color_continuous_scale=[[0.0, "#E2E8F0"], [0.05, "#93C5FD"], [0.5, "#1A6B7C"], [1.0, "#1B365D"]],
    labels={
        "projetos_pmq": "Projetos PMQ",
        "qtd_cursos_pmq": "Qtd. de Cursos",
        "area_influencia": "Área de Influência",
        "territorio_identidade": "Território de Identidade"
    },
    hover_name="municipio",
    hover_data={
        "codigo_ibge": False,
        "projetos_pmq": True,
        "qtd_cursos_pmq": True,
        "area_influencia": True,
        "territorio_identidade": True
    },
    zoom=7,
    center={"lat": -12.97, "lon": -38.50},
    map_style="open-street-map",
    opacity=0.8
)
fig_mapa_pmq.update_layout(height=440, margin=dict(t=10, l=0, r=0, b=0))

# 12.3.2 Ranking de Projetos por Município (apenas municípios atendidos)
df_pmq_mun = df_filtrado[df_filtrado["projetos_pmq"] > 0].sort_values("projetos_pmq", ascending=True)
fig_pmq_mun = px.bar(
    df_pmq_mun,
    x="projetos_pmq",
    y="municipio",
    color="area_influencia",
    color_discrete_map=mapa_de_cores,
    orientation="h",
    text_auto=True,
    labels={"projetos_pmq": "Quantidade de Projetos PMQ", "municipio": "", "area_influencia": ""},
    hover_data={"qtd_cursos_pmq": True, "territorio_identidade": True}
)
fig_pmq_mun.update_traces(cliponaxis=False)
fig_pmq_mun.update_layout(
    height=440,
    legend_title_text="",
    yaxis=dict(automargin=True, ticksuffix="  "),
    margin=dict(l=20, r=30, t=45, b=45, autoexpand=True)
)

# 12.3.3. Top 12 Cursos mais ofertados (em nº de municípios)
df_top_cursos = (
    df_pmq_cursos.groupby("curso", as_index=False)["municipio"]
    .nunique()
    .rename(columns={"municipio": "qtd_municipios"})
    .nlargest(12, "qtd_municipios")
    .sort_values("qtd_municipios", ascending=True)
)
fig_top_cursos = px.bar(
    df_top_cursos,
    x="qtd_municipios",
    y="curso",
    orientation="h",
    text_auto=True,
    color_discrete_sequence=["#1A6B7C"],
    labels={"qtd_municipios": "Municípios com Oferta", "curso": ""}
)
fig_top_cursos.update_traces(cliponaxis=False)
fig_top_cursos.update_layout(
    height=420,
    showlegend=False,
    yaxis=dict(automargin=True, ticksuffix="  "),
    margin=dict(l=20, r=30, t=20, b=45, autoexpand=True)
)

# %% 13. MAPA INTERATIVO DA TX PESSOAS NO PBF
fig_mapa_pbf = px.choropleth_map(
    df_filtrado,
    geojson=geojson_bahia,
    locations="codigo_ibge",
    featureidkey="properties.id",
    color="beneficiados_PBF_perc",
    color_continuous_scale='Plasma',
    labels={
        'territorio_identidade': 'Território de Identidade',
        'area_influencia': 'Área de Influência',
        'beneficiados_PBF_perc': 'Beneficiados PBF (%)'
    },
    hover_name="municipio",
    hover_data={"area_influencia": True, "codigo_ibge": False},
    zoom=7,
    center={"lat": -12.97, "lon": -38.50},
    map_style="open-street-map",
    opacity=0.7
)
fig_mapa_pbf.update_layout(height=460, margin=dict(t=10, l=0, r=0, b=0))


# %% 14. EMPREENDIMENTOS ECONÔMICOS SOLIDÁRIOS

# 14.1 MAPA EMP.SOL.
variaveis_empsol = [
    {"coluna": "empsol_total", "label": "Total", "escala": "Plasma"},
    {"coluna": "empsol_aprovado", "label": "Aprovados", "escala": "Plasma"},
    {"coluna": "empsol_processo_aprovacao", "label": "Processo de Aprovação", "escala": "Plasma"}
]

fig_mapa_empsol = go.Figure()

for idx, var in enumerate(variaveis_empsol):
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
            colorbar=dict(title=dict(text=var["label"]), x=1.02, len=0.75)
        )
    )

botoes_empsol = [
    dict(
        method="update",
        label=var["label"],
        args=[
            {"visible": [j == i for j in range(len(variaveis_empsol))]},
            {"title.text": f"Distribuição: {var['label']}"}
        ]
    )
    for i, var in enumerate(variaveis_empsol)
]

fig_mapa_empsol.update_layout(
    title=dict(text=f"Distribuição: {variaveis_empsol[0]['label']}", x=0.02, y=0.97),
    height=500,
    map=dict(style="open-street-map", center={"lat": -12.97, "lon": -38.50}, zoom=6),
    updatemenus=[
        dict(
            buttons=botoes_empsol,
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

# 14.2 DF CADSOL
cadsol_filtrado = df_cadsol[df_cadsol["codigo_ibge"].isin(df_filtrado["codigo_ibge"])].copy()

# GRÁFICO A: FORMA DE ORGANIZAÇÃO x STATUS
df_org = cadsol_filtrado.groupby(["forma_organizacao", "status_processo"], as_index=False).size()
fig_org = px.bar(
    df_org,
    x="size",
    y="forma_organizacao",
    color="status_processo",
    orientation="h",
    text_auto=True,
    color_discrete_map={"Aprovado": "#1A6B7C", "Em processo de aprovação": "#94A3B8"},
    labels={"size": "Qtd. de Empreendimentos", "forma_organizacao": "", "status_processo": ""}
)
fig_org.update_traces(cliponaxis=False)
fig_org.update_layout(
    yaxis={"categoryorder": "total ascending", "automargin": True},
    xaxis={"automargin": True, "title_standoff": 14},
    height=380,
    legend_title_text="",
    margin=dict(l=20, r=30, t=50, b=45, autoexpand=True)
)

# GRÁFICO B: GÊNERO POR RAMO DE ATUAÇÃO
df_gen_ramo = cadsol_filtrado.groupby("ramo_atuacao", as_index=False)[["mulheres", "homens", "outros_generos"]].sum()
df_gen_ramo["soma_g"] = df_gen_ramo[["mulheres", "homens", "outros_generos"]].sum(axis=1)
df_gen_ramo = df_gen_ramo[df_gen_ramo["soma_g"] > 0]

for col in ["mulheres", "homens", "outros_generos"]:
    df_gen_ramo[col] = (df_gen_ramo[col] / df_gen_ramo["soma_g"]) * 100

df_gen_long = df_gen_ramo.melt(
    id_vars="ramo_atuacao",
    value_vars=["mulheres", "homens", "outros_generos"],
    var_name="Gênero",
    value_name="Percentual"
)
df_gen_long["Gênero"] = df_gen_long["Gênero"].replace({
    "mulheres": "Mulheres",
    "homens": "Homens",
    "outros_generos": "Outros gêneros"
})

fig_gen_ramo = px.bar(
    df_gen_long,
    x="Percentual",
    y="ramo_atuacao",
    color="Gênero",
    orientation="h",
    color_discrete_map={"Mulheres": "#1A6B7C", "Homens": "#1B365D", "Outros gêneros": "#F59E0B"},
    labels={"Percentual": "Participação (%)", "ramo_atuacao": "", "Gênero": ""}
)
fig_gen_ramo.update_layout(
    barmode="stack",
    xaxis_range=[0, 100],
    height=420,
    legend_title_text="",
    margin=dict(l=20, r=20, t=50, b=45, autoexpand=True)
)


# %% ==========================================================================
# ABAS
# =============================================================================

aba_vs, aba_com_trad, aba_economia, aba_educ, aba_ecosol, aba_ref = st.tabs([
    "🗺️ Visão Geral",
    "🌳 Comunidades Tradicionais",
    "📈 Indicadores Econômicos",
    "🎓 Educação e Qualificação",
    "👩‍🔧 Economia Solidária",
    "📜 Notas e Referências"
])


# ==============================================================================
# ABA 1: VISÃO GERAL
# ==============================================================================
with aba_vs:
    qtd_municipios_filtrados = df_filtrado['municipio'].nunique()

    k1, k2, k3, k4, k5 = st.columns(5)
    k1.metric("Municípios no Filtro", f"{qtd_municipios_filtrados}")
    k2.metric("População Total", f"{total_pop_filtrada:,.0f}".replace(",", "."))
    k3.metric("Pescadores", f"{total_pescadores_filtrado:,.0f}".replace(",", "."))
    k4.metric("Comunidades Quilombolas", f"{total_quilombos_filtrado:,.0f}".replace(",", "."))
    k5.metric("Famílias Ciganas", f"{total_ciganos_filtrado:,.0f}".replace(",", "."))

    st.write("")

    col_mapa1, col_mapa2 = st.columns(2)
    with col_mapa1:
        with st.container(border=True):
            st.subheader("🌍 Áreas de Influência (RIMA)")
            st.caption("Municípios do Estado da Bahia impactados pelo empreendimento segundo o RIMA.")
            exibir_grafico(fig)

    with col_mapa2:
        with st.container(border=True):
            st.subheader("📍 Territórios de Identidade")
            st.caption(f"Recorte atual: {qtd_municipios_filtrados} municípios selecionados no filtro.")
            exibir_grafico(fig_mapa_reg)

    st.divider()

    col_crono, col_info = st.columns(2)
    with col_crono:
        with st.container(border=True):
            st.subheader("🗓️ Cronograma do Empreendimento")
            st.image("dados/cronograma.jpg", width=450)
    with col_info:
        with st.container(border=True):
            st.subheader("🚛 Integração Logística")
            st.image("dados/integracao_logistica.jpg", width="stretch")

    st.divider()

    with st.container(border=True):
        st.subheader("🌉 Conexões do Empreendimento")
        st.markdown("**Extensão total do Empreendimento**")
        st.image("dados/conexao_ponte.jpg", width="stretch")

        col_ssa, col_itap = st.columns(2)
        with col_ssa:
            st.markdown("**Acessos que ligam à ponte em Salvador**")
            st.image("dados/conexao_ponte_ssa.jpg", width="stretch")
        with col_itap:
            st.markdown("**Acessos que ligam à ponte na Ilha de Itaparica**")
            st.image("dados/conexao_ponte_itaparica.jpg", width="stretch")


# ==============================================================================
# ABA 2: COMUNIDADES TRADICIONAIS
# ==============================================================================
with aba_com_trad:
    with st.container(border=True):
        st.subheader("🚣 Pescadores")
        col_pesc_1, col_pesc_2 = st.columns([1.1, 1])
        with col_pesc_1:
            exibir_grafico(fig_pescadores)
        with col_pesc_2:
            exibir_grafico(fig_pesc_mun)

    with st.container(border=True):
        st.subheader("🏘️ Comunidades Quilombolas")
        col_quil_1, col_quil_2 = st.columns([1.1, 1])
        with col_quil_1:
            exibir_grafico(fig_quilombos)
        with col_quil_2:
            exibir_grafico(fig_quilombolas_mun)

    with st.container(border=True):
        st.subheader("☸️ Famílias Ciganas")
        col_cig_1, col_cig_2 = st.columns([1.1, 1])
        with col_cig_1:
            exibir_grafico(fig_ciganos)
        with col_cig_2:
            exibir_grafico(fig_ciganos_mun)

    with st.container(border=True):
        st.subheader("🗺️ Distribuição Regional das Populações Tradicionais")
        col_mapa_abs, col_mapa_rel = st.columns(2)
        with col_mapa_abs:
            st.markdown("**População Total da Comunidade**")
            exibir_grafico(fig_mapa_pop_trad)
        with col_mapa_rel:
            st.markdown("**Proporção da População do Município (%)**")
            exibir_grafico(fig_mapa_pop_trad_rel)


# ==============================================================================
# ABA 3: INDICADORES ECONÔMICOS
# ==============================================================================
with aba_economia:
    with st.container(border=True):
        st.subheader("Densidade Demográfica (hab./km²)")
        exibir_grafico(fig_mapa_dens_dem)

    linha1_col1, linha1_col2 = st.columns(2)
    with linha1_col1:
        with st.container(border=True):
            st.subheader("População (2025)")
            exibir_grafico(fig_pop)
    with linha1_col2:
        with st.container(border=True):
            st.subheader("Produto Interno Bruto - PIB (2023)")
            exibir_grafico(fig_tm_PIB_ai)

    with st.container(border=True):
        st.subheader("Beneficiários no Programa Bolsa Família")
        exibir_grafico(fig_mapa_pbf)

    st.write("")

    st.subheader("🛠️ Mundo do Trabalho")
    a1, a2 = st.columns(2)
    a1.metric(
        "Taxa de Informalidade Bahia (PNADC - 3º trim/2026)",
        "51,2%",
        delta="3ª maior taxa | BR: 37,5%",
        delta_color="off"
    )
    a2.metric(
        "Taxa de Subutilização da Força de Trabalho Bahia (PNADC - 3º trim/2026)",
        "23,6%",
        delta="2ª maior taxa | BR: 13%",
        delta_color="off"
    )
    st.write("")

    with st.container(border=True):
        st.subheader("Valor Agregado Bruto - % (2021)")
        exibir_grafico(fig_vab)

    # Faixa de KPIs de Emprego Formal
    tot_est = df_emp["estoque_emprego_formal_valor"].sum()
    tot_saldo = df_emp["saldo_emp_formal_valor"].sum()
    qtd_neg = (df_emp["saldo_emp_formal_valor"] < 0).sum()
    taxa_geral = (tot_saldo / tot_est * 100) if tot_est > 0 else 0

    e1, e2, e3, e4 = st.columns(4)
    e1.metric("Estoque de Empregos Formais", f"{tot_est:,.0f}".replace(",", "."))
    e2.metric("Saldo Líquido", f"{tot_saldo:+,.0f}".replace(",", "."))
    e3.metric("Variação Relativa (Saldo/Estoque)", f"{taxa_geral:+.2f}%".replace(".", ","))
    e4.metric("Municípios com Saldo Negativo", f"{qtd_neg} de {len(df_emp)}")

    st.write("")

    # Linha: Saldo Divergente + Quadrantes de Dinamismo
    col_e1, col_e2 = st.columns(2)
    with col_e1:
        with st.container(border=True):
            st.subheader("Saldo de Empregos: Maiores Altas e Quedas")
            excluir_ssa = st.toggle("Ocultar Salvador para ver demais municípios", value=False)
            if excluir_ssa:
                df_sem_ssa = df_saldo_destaque[df_saldo_destaque["municipio"] != "Salvador"]
                fig_saldo_sem_ssa = px.bar(
                    df_sem_ssa,
                    x="saldo_emp_formal_valor",
                    y="municipio",
                    color="direcao",
                    orientation="h",
                    text_auto=True,
                    color_discrete_map={"Positivo": "#1A6B7C", "Negativo": "#C0392B"},
                    labels={"saldo_emp_formal_valor": "Saldo de Empregos Formais", "municipio": "", "direcao": ""}
                )
                fig_saldo_sem_ssa.update_traces(cliponaxis=False)
                fig_saldo_sem_ssa.add_vline(x=0, line_color="#475569", line_width=1)
                fig_saldo_sem_ssa.update_layout(
                    legend_title_text="",
                    xaxis=dict(automargin=True, title_standoff=14),
                    yaxis=dict(automargin=True, ticksuffix="  "),
                    margin=dict(l=20, r=35, t=50, b=55, autoexpand=True)
                )
                exibir_grafico(fig_saldo_sem_ssa, altura=460)
            else:
                exibir_grafico(fig_saldo_div, altura=460)

    with col_e2:
        with st.container(border=True):
            st.subheader("Porte vs. Ritmo de Crescimento (%)")
            exibir_grafico(fig_disp_emp, altura=460)

    # Linha: Composição Setorial
    with st.container(border=True):
        st.subheader("Estrutura Setorial do Emprego Formal por Área de Influência (%)")
        exibir_grafico(fig_setores, altura=340)


# ==============================================================================
# ABA 4: EDUCAÇÃO E QUALIFICAÇÃO PROFISSIONAL
# ==============================================================================
with aba_educ:
    media_analf = df_filtrado['analfabetismo_perc'].mean()
    max_analf_row = df_filtrado.loc[df_filtrado['analfabetismo_perc'].idxmax()]
    min_analf_row = df_filtrado.loc[df_filtrado['analfabetismo_perc'].idxmin()]

    e1, e2, e3 = st.columns(3)
    e1.metric("Média de Analfabetismo (Filtro)", f"{media_analf:.1f}%".replace(".", ","))
    e2.metric("Maior Taxa", f"{max_analf_row['analfabetismo_perc']:.1f}%".replace(".", ","), max_analf_row['municipio'])
    e3.metric("Menor Taxa", f"{min_analf_row['analfabetismo_perc']:.1f}%".replace(".", ","), min_analf_row['municipio'])

    st.write("")

    col_edu, col_ideb = st.columns(2)
    with col_edu:
        with st.container(border=True):
            st.subheader("Taxa de Analfabetismo (%)")
            exibir_grafico(fig_mapa_edu)
    with col_ideb:
        with st.container(border=True):
            st.subheader("IDEB Ensino Médio")
            exibir_grafico(fig_mapa_ideb)

    st.divider()
    st.subheader("🎓 Programa Manuel Querino de Qualificação Social e Profissional (PMQ)")

    total_proj_pmq = int(df_filtrado["projetos_pmq"].sum())
    mun_atendidos = int((df_filtrado["projetos_pmq"] > 0).sum())
    total_mun_filtro = len(df_filtrado)
    total_ofertas = len(df_pmq_cursos)
    cursos_unicos = df_pmq_cursos["curso"].nunique()

    p1, p2, p3, p4 = st.columns(4)
    p1.metric("Projetos PMQ", f"{total_proj_pmq}")
    p2.metric(
        "Municípios Atendidos",
        f"{mun_atendidos} de {total_mun_filtro}",
        delta=f"{mun_atendidos / total_mun_filtro * 100:.1f}% de cobertura".replace(".", ","),
        delta_color="off"
    )
    p3.metric("Ofertas de Cursos", f"{total_ofertas}")
    p4.metric("Cursos Distintos", f"{cursos_unicos}")

    st.write("")

    col_pmq1, col_pmq2 = st.columns(2)
    with col_pmq1:
        with st.container(border=True):
            st.subheader("Cobertura Territorial dos Projetos PMQ")
            st.caption("Municípios em cinza não possuem projetos PMQ registrados no recorte.")
            exibir_grafico(fig_mapa_pmq)
    with col_pmq2:
        with st.container(border=True):
            st.subheader("Projetos por Município Atendido")
            exibir_grafico(fig_pmq_mun)

    col_pmq3, col_pmq4 = st.columns([1.15, 1])
    with col_pmq3:
        with st.container(border=True):
            st.subheader("Cursos Mais Ofertados (Top 12)")
            exibir_grafico(fig_top_cursos)

    with col_pmq4:
        with st.container(border=True):
            st.subheader("Consulta de Cursos por Município")
            modo_consulta = st.radio(
                "Consultar por:",
                ["Município", "Curso"],
                horizontal=True,
                key="pmq_modo"
            )
            if df_pmq_cursos.empty:
                st.info("Nenhum curso PMQ registrado nos municípios filtrados.")
            elif modo_consulta == "Município":
                mun_sel = st.selectbox(
                    "Selecione o município:",
                    sorted(df_pmq_cursos["municipio"].unique()),
                    key="pmq_mun_sel"
                )
                cursos_mun = df_pmq_cursos[df_pmq_cursos["municipio"] == mun_sel][["curso"]].sort_values("curso")
                st.caption(f"{len(cursos_mun)} curso(s) ofertado(s) em **{mun_sel}**:")
                st.dataframe(cursos_mun.rename(columns={"curso": "Cursos Ofertados"}), hide_index=True, use_container_width=True, height=280)
            else:
                curso_sel = st.selectbox(
                    "Selecione o curso:",
                    sorted(df_pmq_cursos["curso"].unique()),
                    key="pmq_curso_sel"
                )
                muns_curso = df_pmq_cursos[df_pmq_cursos["curso"] == curso_sel][["municipio", "area_influencia", "territorio_identidade"]].sort_values("municipio")
                st.caption(f"Ofertado em **{len(muns_curso)}** município(s):")
                st.dataframe(
                    muns_curso.rename(columns={
                        "municipio": "Município",
                        "area_influencia": "Área de Influência",
                        "territorio_identidade": "Território"
                    }),
                    hide_index=True,
                    use_container_width=True,
                    height=280
                )


# ==============================================================================
# ABA 5: ECONOMIA SOLIDÁRIA
# ==============================================================================
with aba_ecosol:
    total_ees = len(cadsol_filtrado)
    aprovados = (cadsol_filtrado["status_processo"] == "Aprovado").sum()
    total_socios = cadsol_filtrado["total_socios"].sum()
    soma_gen = cadsol_filtrado[["mulheres", "homens", "outros_generos"]].sum().sum()
    perc_mulheres = (cadsol_filtrado["mulheres"].sum() / soma_gen * 100) if soma_gen > 0 else 0

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Empreendimentos (EES)", f"{total_ees}")
    m2.metric("Aprovados", f"{aprovados}", f"{aprovados/total_ees*100:.0f}% do total" if total_ees else "0%", delta_color="off")
    m3.metric("Total de Sócios(as)", f"{total_socios:,.0f}".replace(",", "."))
    m4.metric("Participação Feminina", f"{perc_mulheres:.1f}%".replace(".", ","))

    st.write("")

    with st.container(border=True):
        st.subheader("Distribuição de Empreendimentos Econômicos Solidários")
        exibir_grafico(fig_mapa_empsol)
    st.write("")

    with st.container(border=True):
        st.subheader("Forma de Organização e Status")
        exibir_grafico(fig_org, altura=420)

    c3, c4 = st.columns(2)
    with c3:
        with st.container(border=True):
            st.subheader("Ramo de Atuação")
            metrica = st.radio(
                "Visualizar por:",
                ["Qtd. de Empreendimentos", "Total de Sócios(as)"],
                horizontal=True
            )
            if metrica == "Qtd. de Empreendimentos":
                df_ramo = cadsol_filtrado.groupby("ramo_atuacao", as_index=False).size().rename(columns={"size": "Valor"})
            else:
                df_ramo = cadsol_filtrado.groupby("ramo_atuacao", as_index=False)["total_socios"].sum().rename(columns={"total_socios": "Valor"})

            fig_ramo = px.bar(
                df_ramo.sort_values("Valor"),
                x="Valor",
                y="ramo_atuacao",
                orientation="h",
                text_auto=True,
                color_discrete_sequence=["#1B365D"],
                labels={"Valor": metrica, "ramo_atuacao": ""}
            )
            fig_ramo.update_traces(cliponaxis=False)
            fig_ramo.update_layout(margin=dict(l=20, r=30, t=30, b=45, autoexpand=True))
            exibir_grafico(fig_ramo, altura=370, mostrar_legenda=False)

    with c4:
        with st.container(border=True):
            st.subheader("Composição de Gênero por Ramo (%)")
            exibir_grafico(fig_gen_ramo, altura=420)
            st.caption("Nota: percentuais calculados sobre os participantes com gênero declarado no CADSOL.")


# ==============================================================================
# ABA 6: NOTAS ESTATÍSTICAS E REFERÊNCIAS
# ==============================================================================
with aba_ref:
    st.subheader("📊 Notas Estatísticas (Base Geral)")
    info_col1, info_col2, info_col3 = st.columns(3)

    with info_col1:
        with st.container(border=True):
            st.markdown("#### 🚣 Pescadores")
            st.markdown(
                f"""
                * **Total no Filtro:** {total_pescadores_filtrado:,.0f}
                * Total geral da base (74.668) representa **42,2%** da Bahia.
                """.replace(",", ".")
            )

    with info_col2:
        with st.container(border=True):
            st.markdown("#### ⛺ Comunidades Indígenas")
            st.markdown(
                """
                * Total de aldeias indígenas: **4** (2 em Camaçari e 2 em Camamu).
                * Representa **1,1%** do total do estado da Bahia.
                """
            )

    with info_col3:
        with st.container(border=True):
            st.markdown("#### 🏘️ Comunidades Quilombolas")
            st.markdown(
                f"""
                * **Total no Filtro:** {total_quilombos_filtrado:,.0f}
                * Total geral da base (283) representa **15,6%** da Bahia.
                """.replace(",", ".")
            )

    st.divider()

    with st.container(border=True):
        st.subheader("📌 Notas Metodológicas e Fontes")
        st.markdown(
            """
            * **Comunidades quilombolas e aldeias indígenas:** Censo Demográfico IBGE 2022.
            * **Comunidades ciganas:** Dados disponibilizados pelo Ministério da Igualdade Racial (MIR).
            * **Pescadores:** Ministério da Pesca e Aquicultura (Painel Unificado do RGP).
            * **Indicadores socioeconômicos:** SEI Bahia.
            """
        )
