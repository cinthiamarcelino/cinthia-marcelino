# 🛡️ Detecção de Fraudes em Cartões de Crédito com Machine Learning Explicável (XAI)

## 🎯 Sobre o Projeto
Este projeto apresenta um pipeline completo de **Ciência de Dados** voltado para a detecção de fraudes em transações de cartões de crédito. Além da construção de modelos preditivos, o foco principal é resolver o desafio real de **classes altamente desbalanceadas** e garantir **transparência e explicabilidade** nas decisões do algoritmo utilizando **SHAP** (*SHapley Additive exPlanations*).

---

## 1. O Problema do Desbalanceamento e a Métrica Ideal
Em bases reais de detecção de fraudes bancárias, apenas cerca de **0,17%** das transações representam fraudes reais.

* **O problema da acurácia:** Um modelo ingênuo que preveja "não é fraude" para absolutamente todas as transações atinge **99,83% de acurácia**, mas falha em detectar 100% dos golpes, sendo completamente inútil para a instituição financeira.
* **Métricas foco:**
  * **Recall (Sensibilidade):** Mede a capacidade de encontrar todas as fraudes reais (essencial para evitar prejuízos).
  * **Precisão:** Mede quantos dos alertas gerados eram de fato fraudes (essencial para evitar bloqueios indevidos de clientes legítimos).
  * **PR-AUC (*Area Under the Precision-Recall Curve*):** Métrica robusta para avaliar modelos em cenários altamente desbalanceados.

---

## 2. Preparação dos Dados e Engenharia de Atributos
* **Transformação Logarítmica:** Aplicação de `np.log1p` na coluna `Amount` para suavizar a cauda longa de valores monetários discrepantes.
* **Padronização:** Utilização do `StandardScaler` nas colunas de tempo (`Time`) e valor transformado (`Log_Amount`).
* **Estratificação:** A divisão entre treino (80%) e teste (20%) utilizou `stratify=y` para assegurar que a proporção exata de fraudes fosse mantida em ambos os subconjuntos.
* **Balanceamento no Treino:** Uso de `class_weight='balanced'` (Regressão Logística e Random Forest) e `scale_pos_weight` (XGBoost) para penalizar erros na classe minoritária.

---

## 3. Comparação de Modelos (Classe Minoritária - Fraude)

| Modelo | Recall | Precisão | F1-Score | PR-AUC |
| :--- | :---: | :---: | :---: | :---: |
| **Regressão Logística** | `--` | `--` | `--` | `--` |
| **Random Forest** | `--` | `--` | `--` | `--` |
| **XGBoost** | `--` | `--` | `--` | `--` |

*(Substitua os traços pelos valores exibidos no `classification_report` e no `PR-AUC` após executar o código)*

---

## 4. Limiar de Decisão e Explicabilidade (SHAP)
* **Ajuste de Limiar (*Threshold Tuning*):** Modificar o limiar de classificação de `0.50` para patamares inferiores (ex: `0.30`) permite flexibilizar o modelo para capturar mais fraudes, aumentando o *Recall* conforme o apetite de risco do negócio.
* **Explicabilidade com SHAP:** O uso da biblioteca `SHAP` (`TreeExplainer`) revelou que variáveis específicas geradas por PCA (como `V14`, `V12` e `V10`) exercem o peso mais crítico na tomada de decisão do algoritmo **XGBoost**.
  * `summary_plot`: Visão global da importância e direção de impacto das variáveis.
  * `waterfall`: Auditoria individual de uma transação fraudulenta específica.

---

## 🛠️ Stack Tecnológico
* **Linguagem:** Python
* **Manipulação de Dados:** Pandas, NumPy
* **Visualização:** Matplotlib, Seaborn
* **Machine Learning:** Scikit-Learn, XGBoost
* **Explicabilidade (XAI):** SHAP

---

## 🚀 Como Executar
1. Instale as dependências:
   ```bash
   pip install -r requirements.txt