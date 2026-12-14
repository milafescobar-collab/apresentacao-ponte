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
