import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="Combustíveis vs. IPCA | DataViz",
    page_icon="⛽",
    layout="wide",
)

st.title("⛽ Combustíveis (Gasolina e Etanol) vs. Inflação (IPCA)")
st.caption(
    "Análise interativa da série histórica (2004–2021) — Base tratada ANP & IBGE"
)


@st.cache_data
def carregar_dados():
  df_venda = pd.read_csv("data/tbl_combustivel_media_venda.csv", sep=";")
  df_norm = pd.read_csv("data/tbl_combustivel_preco_normalizado.csv", sep=";")
  df_ipca = pd.read_csv("data/tbl_consolidado_ipca.csv", sep=";")

  df_norm["Periodo"] = pd.to_datetime(
      df_norm["Ano"].astype(str)
      + "-"
      + df_norm["Mes"].astype(str).str.zfill(2)
      + "-01"
  )
  return df_venda, df_norm, df_ipca


try:
  df_venda, df_norm, df_ipca = carregar_dados()
except FileNotFoundError as e:
  st.error(f"Arquivo não encontrado em 'data/': {e}")
  st.stop()

# --- Barra Lateral (Filtros) ---
st.sidebar.header("Filtros")

produtos_disponiveis = sorted(df_venda["Produto"].dropna().unique().tolist())
produtos_sel = st.sidebar.multiselect(
    "Combustível",
    options=produtos_disponiveis,
    default=produtos_disponiveis,
)

ano_min = int(df_venda["Ano"].min())
ano_max = int(df_venda["Ano"].max())
ano_range = st.sidebar.slider(
    "Período (Ano)",
    min_value=ano_min,
    max_value=ano_max,
    value=(ano_min, ano_max),
)

if not produtos_sel:
  st.warning("Selecione pelo menos um combustível na barra lateral.")
  st.stop()

df_venda_f = df_venda[
    (df_venda["Produto"].isin(produtos_sel))
    & (df_venda["Ano"].between(ano_range[0], ano_range[1]))
].copy()

df_norm_f = df_norm[
    (df_norm["Produto"].isin(produtos_sel))
    & (df_norm["Ano"].between(ano_range[0], ano_range[1]))
].copy()

df_ipca_f = df_ipca[df_ipca["Ano"].between(ano_range[0], ano_range[1])].copy()

# --- KPIs Executivos ---
col1, col2, col3, col4 = st.columns(4)

for idx, prod in enumerate(produtos_sel[:2]):
  sub = df_venda_f[df_venda_f["Produto"] == prod].sort_values("Ano")
  if len(sub) >= 2:
    v_ini = sub.iloc[0]["Valor"]
    v_fim = sub.iloc[-1]["Valor"]
    var_pct = ((v_fim - v_ini) / v_ini) * 100
    target_col = col1 if idx == 0 else col2
    target_col.metric(
        label=f"{prod.title()} (Último Ano: {int(sub.iloc[-1]['Ano'])})",
        value=f"R$ {v_fim:.2f}",
        delta=f"{var_pct:+.1f}% no período",
    )

ipca_ultimo = df_ipca_f.sort_values("Ano").iloc[-1] if not df_ipca_f.empty else None
if ipca_ultimo is not None:
  col3.metric(
      label=f"IPCA 12m ({int(ipca_ultimo['Ano'])})",
      value=f"{ipca_ultimo['IPCA_Acumulado12Meses']:.2f}%",
  )

# Paridade Etanol / Gasolina no último período disponível na base normalizada
df_paridade_base = df_norm[
    (df_norm["Produto"].isin(["ETANOL", "GASOLINA"]))
    & (df_norm["Ano"].between(ano_range[0], ano_range[1]))
]
if not df_paridade_base.empty:
  ult_periodo = df_paridade_base["Periodo"].max()
  p_et = df_paridade_base[
      (df_paridade_base["Periodo"] == ult_periodo)
      & (df_paridade_base["Produto"] == "ETANOL")
  ]["ValorMedioVenda"]
  p_gas = df_paridade_base[
      (df_paridade_base["Periodo"] == ult_periodo)
      & (df_paridade_base["Produto"] == "GASOLINA")
  ]["ValorMedioVenda"]
  if not p_et.empty and not p_gas.empty and p_gas.iloc[0] > 0:
    paridade = (p_et.iloc[0] / p_gas.iloc[0]) * 100
    col4.metric(
        label=f"Paridade Etanol/Gasolina ({ult_periodo.strftime('%m/%Y')})",
        value=f"{paridade:.1f}%",
        help="Referência clássica de ~70% para vantagem econômica do etanol.",
    )

st.divider()

# --- Abas Principais ---
tab1, tab2, tab3 = st.tabs([
    "📈 Série Histórica & IPCA",
    "📊 Normalização vs. Inflação",
    "📋 Dados Tratados",
])

with tab1:
  c_esq, c_dir = st.columns([2, 1])

  with c_esq:
    fig_preco = px.line(
        df_venda_f.sort_values(["Ano", "Produto"]),
        x="Ano",
        y="Valor",
        color="Produto",
        markers=True,
        title="Preço Médio Anual de Venda (R$)",
        labels={"Valor": "Preço Médio (R$)", "Ano": "Ano"},
    )
    fig_preco.update_layout(hovermode="x unified")
    st.plotly_chart(fig_preco, use_container_width=True)

  with c_dir:
    fig_ipca = px.bar(
        df_ipca_f.sort_values("Ano"),
        x="Ano",
        y="IPCA_Acumulado12Meses",
        title="IPCA Acumulado em 12 Meses (%)",
        labels={"IPCA_Acumulado12Meses": "IPCA 12m (%)", "Ano": "Ano"},
    )
    st.plotly_chart(fig_ipca, use_container_width=True)

with tab2:
  st.subheader("Evolução Normalizada (Base 2004) vs. Índice Normalizado")
  prod_norm_sel = st.selectbox(
      "Selecione o combustível para comparar com a inflação normalizada",
      options=produtos_sel,
  )
  df_one = df_norm_f[df_norm_f["Produto"] == prod_norm_sel].sort_values(
      "Periodo"
  )

  fig_norm = go.Figure()
  fig_norm.add_trace(
      go.Scatter(
          x=df_one["Periodo"],
          y=df_one["PrecoNormalizado"],
          mode="lines",
          name=f"Preço Normalizado ({prod_norm_sel})",
      )
  )
  fig_norm.add_trace(
      go.Scatter(
          x=df_one["Periodo"],
          y=df_one["IndiceNormalizado"],
          mode="lines",
          name="Índice Normalizado (IPCA / Base)",
      )
  )
  fig_norm.update_layout(
      title=f"{prod_norm_sel.title()} — Preço Normalizado vs. Índice Normalizado",
      xaxis_title="Período",
      yaxis_title="Índice Base (2004 = 1,0)",
      hovermode="x unified",
  )
  st.plotly_chart(fig_norm, use_container_width=True)

with tab3:
  st.subheader("Base Normalizada Filtrada")
  st.dataframe(df_norm_f, use_container_width=True)
  st.download_button(
      label="⬇️ Baixar base normalizada filtrada (CSV)",
      data=df_norm_f.drop(columns=["Periodo"]).to_csv(sep=";", index=False).encode("utf-8-sig"),
      file_name="combustivel_normalizado_filtrado.csv",
      mime="text/csv",
  )