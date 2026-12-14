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

    /* Abas mais legíveis e linha da aba ativa em azul-petróleo */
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
