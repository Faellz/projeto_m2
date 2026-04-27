import streamlit as st
import pandas as pd
import psycopg2
import plotly.express as px

# -------------------------
# Configuração da página
# -------------------------
st.set_page_config(
    page_title="Dashboard Market Share",
    layout="wide"
)

st.title("📊 Dashboard Comercial")

# -------------------------
# Conexão banco
# -------------------------
@st.cache_data
def load_data():

    conn = psycopg2.connect(
        dbname="projeto_m2",
        user="postgres",
        password="159632",
        host="localhost",
        port="5432"
    )

    query = """
        SELECT *
        FROM silver.vendas
    """

    df = pd.read_sql(query, conn)
    conn.close()

    return df


df = load_data()

# -------------------------
# Sidebar filtros
# -------------------------
st.sidebar.header("Filtros")

brick = st.sidebar.multiselect(
    "Brick",
    df["brick"].unique(),
    default=df["brick"].unique()
)

categoria = st.sidebar.multiselect(
    "Categoria",
    df["categoria"].unique(),
    default=df["categoria"].unique()
)

empresa = st.sidebar.multiselect(
    "Empresa",
    df["empresa"].unique(),
    default=df["empresa"].unique()
)

# filtro dataframe
df = df[
    (df["brick"].isin(brick)) &
    (df["categoria"].isin(categoria)) &
    (df["empresa"].isin(empresa))
]

# -------------------------
# KPIs
# -------------------------
receita_total = df["valor_total"].sum()

market_share = (
    df[df["empresa"] == "Clamed"]["valor_total"].sum()
    / receita_total
) * 100

top_brick = (
    df.groupby("brick")["valor_total"]
    .sum()
    .idxmax()
)

preco_clamed = df[df["empresa"] == "Clamed"]["preco_unitario"].mean()
preco_concorr = df[df["empresa"] != "Clamed"]["preco_unitario"].mean()

gap_preco = preco_clamed - preco_concorr

col1, col2, col3, col4 = st.columns(4)

col1.metric("Receita Total", f"R$ {receita_total:,.2f}")
col2.metric("Market Share", f"{market_share:.2f}%")
col3.metric("Top Brick", top_brick)
col4.metric("Gap Preço Médio", f"R$ {gap_preco:.2f}")

# -------------------------
# Linha do tempo
# -------------------------
st.subheader("📈 Evolução de Receita")

linha = df.groupby(
    ["mes", "empresa"]
)["valor_total"].sum().reset_index()

fig = px.line(
    linha,
    x="mes",
    y="valor_total",
    color="empresa",
    markers=True
)

st.plotly_chart(fig, use_container_width=True)

# -------------------------
# Treemap
# -------------------------
st.subheader("🌳 Receita por Brick")

tree = df.groupby("brick")["valor_total"].sum().reset_index()

fig2 = px.treemap(
    tree,
    path=["brick"],
    values="valor_total"
)

st.plotly_chart(fig2, use_container_width=True)

# -------------------------
# Ranking categorias
# -------------------------
st.subheader("🏆 Ranking Categorias")

rank = df.groupby("categoria")["valor_total"].sum().reset_index()

fig3 = px.bar(
    rank.sort_values("valor_total", ascending=False),
    x="categoria",
    y="valor_total"
)

st.plotly_chart(fig3, use_container_width=True)