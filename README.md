# TelecomX Churn Analysis

[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Status: Active](https://img.shields.io/badge/status-active-brightgreen)]()
[![Alura + ONE](https://img.shields.io/badge/Challenge-Alura%20%2B%20ONE-orange)]()

### 🛠️ Tech Stack Badges

[![Pandas](https://img.shields.io/badge/Pandas-3.0-blue?logo=pandas)](https://pandas.pydata.org/)
[![NumPy](https://img.shields.io/badge/NumPy-2.4-blue?logo=numpy)](https://numpy.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-3.10-blue)](https://matplotlib.org/)
[![Seaborn](https://img.shields.io/badge/Seaborn-0.13-blue)](https://seaborn.pydata.org/)
[![Plotly](https://img.shields.io/badge/Plotly-6.5-blue)](https://plotly.com/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Lab-orange?logo=jupyter)](https://jupyter.org/)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-ML-green?logo=scikit-learn)](https://scikit-learn.org/)

> **Pipeline ETL profissional para análise e previsão de churn de clientes da TelecomX.**  
> Automatiza extração, transformação e visualização de dados com arquitetura modular e robusta, preparando datasets para modelagem de ML.

> **Projeto:** Desafio do Challenger Alura + Programa ONE  
> **Objetivo:** Compreender padrões de evasão de clientes através de análise exploratória, identificando fatores que influenciam cancelamento de serviços.

---

## 🏆 Desafio Alura + Programa ONE

Este projeto faz parte do **Challenger da Alura + Programa ONE**, desenvolvido como análise de casos reais de dados corporativos.

### 📋 Checklist de Conclusão

| # | Etapa | Status | Descrição |
|---|-------|--------|-----------|
| 1 | Exploração dos Dados | ✅ | Análise de colunas, tipos e dicionário de dados |
| 2 | Qualidade de Dados | ✅ | Identificação de valores ausentes, duplicados e inconsistências |
| 3 | Limpeza de Dados | ✅ | Tratamento e correção de anomalias encontradas |
| 4 | Transformação EDA | ✅ | Cálculo de métricas descritivas e variáveis derivadas |
| 5 | Padronização | ✅ | Conversão de textuais para binários, tradução de colunas |
| 6 | Análise Descritiva | ✅ | Estatísticas (média, mediana, desvio padrão, distribuições) |
| 7 | Análise de Churn | ✅ | Taxa geral de evasão e proporções |
| 8 | Churn por Categorias | ✅ | Análise por gênero, contrato, pagamento, etc |
| 9 | Churn por Numéricas | ✅ | Impacto de gastos totais, tempo, cobranças |
| 10 | Correlação & Insights | ✅ | Matriz de correlação e fatores ligados à evasão |
| 11 | Relatório Final | ✅ | Conclusões, recomendações e estratégias de retenção |

---

## 🛠️ Stack Tecnológico

| Camada | Tecnologias |
|--------|-------------|
| **Dados** | Pandas 3.0, NumPy 2.4, Narwhals 2.16 |
| **Visualização** | Matplotlib 3.10, Seaborn 0.13, Plotly 6.5 |
| **Notebooks** | JupyterLab 4.5, IPython 9.10, NBConvert 7.17 |
| **Logging & Config** | Python JSON Logger 4.0, PyYAML 6.0 |
| **Utilitários** | Requests 2.32, Dateutil 2.9, Jsonschema 4.26 |

---

## 📌 Objetivos

- ✅ Automatizar ingestão e limpeza de dados brutos
- ✅ Padronizar transformações e normalizações
- ✅ Disponibilizar dados prontos para modelagem
- ✅ Gerar visualizações e insights de churn
- ✅ Manter arquitetura modular e reutilizável

---

## 📂 Estrutura do Projeto

```
├── data/                      # Gestão de dados em 3 níveis
│   ├── raw/                   # ⚠️  Dados brutos (JSON) - nunca alterar
│   ├── interim/               # 🔄 Dados parcialmente processados
│   └── processed/             # ✅ Dados finais prontos para análise
│
├── src/                       # Código-fonte (pacote Python)
│   ├── extraction/            # 📥 Extração: JSON → Interim
│   ├── transformation/        # 🧹 Limpeza, normalização de features
│   ├── visualization/         # 📊 Gráficos e relatórios
│   └── utils/                 # 🛠️  Logger, helpers compartilhados
│
├── notebooks/                 # 📓 Análise exploratória
│   └── 01_eda_churn.ipynb     # EDA com visualizações
│
├── Makefile                   # Scripts de automação
├── pyproject.toml             # Configuração Poetry
├── requirements.txt           # Dependências pip
└── README.md                  # Este arquivo
```

---

## 🏗️ Arquitetura do Pipeline

```mermaid
graph LR
    A["📥 Dados Brutos<br/>(telecomx_raw.json)"] --> B["🔄 Extraction<br/>(src/extraction)"]
    B --> C["💾 Data Interim<br/>(data/interim/)"]
    C --> D["🔧 Transformation<br/>(src/transformation)"]
    D --> E["🧹 Normalization<br/>(normalize.py)"]
    E --> F["✨ Dados Processados<br/>(data/processed/)"]
    F --> G["📊 Visualization<br/>(src/visualization)"]
    F --> H["📓 EDA Notebooks<br/>(notebooks/)"]
    G --> I["📈 Relatórios<br/>(reports/)"]
    H --> I
```

### Fluxo de Dados & Responsáveis

| Etapa | Descrição | Entrada | Saída | Ferramentas |
|-------|-----------|---------|-------|-----------|
| **Extraction** | Ingerir dados brutos | JSON | Parquet | `client.py`, Pandas |
| **Transformation** | Limpeza e validação | Parquet | CSV limpo | Pandas, Narwhals |
| **Normalization** | Escalagem de features | CSV | CSV normalizado | Scikit-learn, Pandas |
| **Visualization** | Análise exploratória | Dados processados | Gráficos + Relatórios | Matplotlib, Seaborn, Plotly |

---

## ⚡ Quick Start

```bash
# 1. Clonar e navegar
git clone https://github.com/devpovoa/telecomx-churn.git
cd telecomx-churn

# 2. Criar ambiente virtual
python -m venv .venv && source .venv/bin/activate

# 3. Instalar dependências
pip install -r requirements.txt

# 4. Executar pipeline
python -m src.extraction.main      # Extrai dados
python -m src.transformation.main  # Transforma dados
python -m src.visualization.charts # Gera gráficos

# 5. Abrir análise interativa
jupyter notebook notebooks/01_eda_churn.ipynb
```

---

## Principais Descobertas

Com base na análise exploratória realizada, foram identificados padrões críticos de churn:

- **Taxa de Evasão:** Proporção significativa de clientes cancelando serviços
- **Contrato:** Clientes com contratos mês a mês têm taxa de churn muito maior
- **Tempo de Contato:** Novos clientes (< 6 meses) apresentam maior risco de cancelamento
- **Faturas:** Métodos de pagamento eletrônico correlacionam com menor churn
- **Serviços Adicionais:** Clientes sem internet ou seguro têm propensão menor a sair
- **Correlações:** Identificadas relações significativas entre variáveis e evasão

💼 **Recomendações:** Investir em retenção de novos clientes, oferecer contratos anuais com descontos, e promover serviços complementares.


## 🎓 Como Reproduzir a Análise do Challenge

Este projeto inclui toda a análise exploratória desenvolvida durante o Challenger. Para reproduzir:

1. **Explore os dados brutos:** `data/raw/telecomx_raw.json`
2. **Execute o notebook:** `jupyter notebook notebooks/01_eda_churn.ipynb`
3. **Verifique as transformações:** `src/transformation/normalize.py`
4. **Visualize os gráficos gerados:** `reports/` ou explore com `src/visualization/charts.py`

O notebook contém todas as 11 etapas do challenge com explicações e insights detalhados.

---

## 📊 Formato de Dados

**Entrada (Raw JSON):**
```json
{"customer_id": "001", "age": 45, "tenure": 24, "monthly_charges": 99.50, "churn": false}
```

**Saída (Processed CSV):**
```csv
customer_id,age_group,tenure_months,normalized_charges,has_churned
001,40-50,24,0.85,0
```
---

## 📄 Licença

MIT © 2026 — Veja [LICENSE](LICENSE) para detalhes completos.

---