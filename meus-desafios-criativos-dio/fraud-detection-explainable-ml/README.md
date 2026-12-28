# 🛡️ Detecção de Fraudes em Cartões de Crédito com Machine Learning Explicável (XAI)

Pipeline completo de detecção de fraudes em transações de cartão de crédito usando `creditcard.csv` (carregado via URL pública, sem subir o dataset no GitHub), com foco em **classes desbalanceadas**, **métricas orientadas a negócio** e **explicabilidade (SHAP)**.

## 1. O Problema do Desbalanceamento e a Métrica Ideal
Em bases bancárias reais, cerca de **0,17%** das transações são fraudes. Um modelo ingênuo que prevê "não é fraude" para tudo atinge ~99,83% de acurácia e não detecta golpes. Por isso, o foco da avaliação é:
- **Recall (Sensibilidade):** fração de fraudes reais capturadas.
- **Precisão:** fração dos alertas de fraude que realmente são fraudes.
- **F1-Score:** equilíbrio entre Recall e Precisão na classe minoritária.
- **PR-AUC:** resumo robusto da curva Precisão-Recall em cenários desbalanceados.

## 2. Preparação dos Dados
- Transformação logarítmica (`np.log1p`) em `Amount` para reduzir o efeito de valores extremos.
- Padronização (`StandardScaler`) de `Time` e `Log_Amount` **dentro de `ColumnTransformer` + `Pipeline`**, evitando vazamento de dados no treino/teste.
- Divisão estratificada (`stratify=y`, 80/20).

## 3. Comparação de Modelos (Classe Minoritária - Fraude)
Modelo	Recall (0.50)	Precisão (0.50)	F1-Score (0.50)	PR-AUC	ROC-AUC
0	Regressão Logística	0.9184	0.0602	0.1129	0.7113	0.9712
1	Random Forest	0.7551	0.9487	0.8409	0.8650	0.9530
2	XGBoost	0.8367	0.8817	0.8586	0.8800	0.9682
*(Resultado `fraud_detection.ipynb` com as saídas salvas.)*

## 4. Limiar de Decisão, GridSearchCV e SHAP
- **Ajuste de Limiar:** comparação prática entre `0.50` e `0.30` para ampliar a captura de fraudes (*Recall*).
- **Busca de Hiperparâmetros:** `GridSearchCV` com `StratifiedKFold` e `scoring="recall"` sobre o `Pipeline` de Regressão Logística.
- **Explicabilidade:** `summary_plot` e `waterfall` via `SHAP` (`TreeExplainer`) no XGBoost sobre amostra de 1.000 registros de teste.

## 5. O que Mudei em Relação ao que a Expert Fez
- Encapsulei o pré-processamento (`ColumnTransformer` + `StandardScaler`) dentro de `Pipeline` para evitar vazamento de escala antes do split.
- Adicionei comparação explícita de limiares (`0.50` vs `0.30`) e `GridSearchCV` otimizando `recall`.
- Calculei SHAP sobre os atributos já transformados pelo `Pipeline` do XGBoost, com guarda para caso não haja fraude nos primeiros 1.000 registros da amostra.

## Estrutura do Projeto
```text
cinthia-marcelino/
└── meus-desafios-criativos-dio/
    └── fraud-detection-explainable-ml/
        ├── README.md
        ├── requirements.txt
        └── fraud_detection.ipynb
```

## Como Executar
```bash
pip install -r requirements.txt
jupyter notebook fraud_detection.ipynb
```
Execute todas as células do início ao fim e salve o notebook **com os outputs** (tabelas, curva ROC, curva Precisão-Recall e gráficos SHAP).
