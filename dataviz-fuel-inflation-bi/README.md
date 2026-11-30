# ⛽ Análise Interativa: Preços de Combustíveis (Gasolina e Etanol) vs. Inflação (IPCA)

## 🎯 Sobre o Projeto
Este projeto apresenta uma solução completa de **Engenharia e Visualização Interativa de Dados** voltada para a análise histórica dos preços médios de venda da **Gasolina e do Etanol** no Brasil frente à inflação oficial (**IPCA**), cobrindo o período de **2004 a 2021**.

O objetivo é demonstrar como os preços nominais dos combustíveis evoluíram e em quais momentos descolaram da inflação acumulada, oferecendo duas interfaces interativas de exploração para diferentes perfis de uso:
1. **Aplicação Web Interativa (`app.py`):** Desenvolvida em **Streamlit** e **Plotly** para consumo executivo via navegador.
2. **Notebook Interativo (`dashboard_combustiveis_ipca.ipynb`):** Desenvolvido em **Jupyter Notebook** com **ipywidgets** e **Plotly** para exploração analítica célula a célula.

---

## 🏗️ Arquitetura e Pipeline de Construção

### 1. Coleta, Limpeza e Normalização (ETL no KNIME)
A preparação das bases originais (série histórica da **ANP** e índice **IPCA/IBGE**) foi estruturada no **KNIME Analytics Platform** (`LeituraTratamentoDataSet.knwf`), contemplando[cite: 1]:
* **Padronização temporal:** Conversão de meses textuais abreviados para formato numérico via tabela De/Para e filtro de fechamento anual (mês 12) para o IPCA acumulado[cite: 1].
* **Tratamento numérico:** Conversão de campos textuais com vírgula decimal para formato numérico (`PrecoNormalizado`, `IndiceNormalizado`, `IPCA_Acumulado12Meses`)[cite: 1].
* **Normalização em Base Única (Maio/2004 = 1,0):** Para comparar valores monetários ao longo de quase duas décadas sem distorção inflacionária, os preços e índices foram normalizados a partir do início da série (05/2004), gerando três tabelas consolidadas (separador `;`)[cite: 1]:
  * `data/tbl_combustivel_media_venda.csv`: Média anual de venda por combustível (`Produto`, `Ano`, `Valor`)[cite: 1].
  * `data/tbl_consolidado_ipca.csv`: Série anual do IPCA acumulado em 12 meses (`Ano`, `IPCA_Acumulado12Meses`)[cite: 1].
  * `data/tbl_combustivel_preco_normalizado.csv`: Série mensal com valores nominais, índices e métricas normalizadas (`PrecoNormalizado` e `IndiceNormalizado`)[cite: 1].

### 2. Camada de Visualização Interativa (Python + Plotly)
A partir das bases tratadas, foram construídas duas versões do painel com a mesma lógica analítica:
* **Filtros Dinâmicos:** Seleção múltipla de combustível (`ETANOL`, `GASOLINA`), recorte por intervalo de anos e seleção de combustível para comparação direta com o índice normalizado.
* **KPIs Executivos:** Preço médio do último ano selecionado, variação percentual acumulada no período, IPCA 12m do último ano e cálculo automático da **Paridade Etanol/Gasolina (%)** (referência de ~70% para vantagem econômica do etanol).
* **Visões Gráficas:**
  * Evolução do preço médio anual de venda (`R$`) por combustível.
  * Histórico anual do IPCA acumulado em 12 meses (`%`).
  * Curva comparativa mensal entre `PrecoNormalizado` e `IndiceNormalizado` (Base 2004 = 1,0).
  * Tabela auditável dos dados filtrados (com exportação em CSV no app Streamlit).

---

## 📂 Estrutura de Pastas

```text
predictive-fuel-price-brazil/
├── data/
│   ├── tbl_combustivel_media_venda.csv
│   ├── tbl_combustivel_preco_normalizado.csv
│   └── tbl_consolidado_ipca.csv
├── etl_knime/
│   └── LeituraTratamentoDataSet.knwf
├── dashboard_combustiveis_ipca.ipynb   # Painel interativo no Jupyter (ipywidgets + Plotly)
├── app.py                              # Aplicação web interativa (Streamlit + Plotly)
├── requirements.txt                    # Dependências do projeto
└── README.md                           # Documentação técnica e de negócio