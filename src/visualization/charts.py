"""
Módulo de visualização para análise de churn.
Contém funções para gráficos estáticos (Matplotlib/Seaborn) e interativos (Plotly).
"""

import matplotlib.pyplot as plt
import pandas as pd
import plotly.express as px
import seaborn as sns

from src.utils.logger import get_logger

logger = get_logger(__name__)

# Configuração de estilos
sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)


def plot_churn_static(df: pd.DataFrame, column: str, show: bool = True) -> pd.DataFrame:
    """
    Cria gráfico estático (Matplotlib/Seaborn) de taxa de churn por categoria.

    Args:
        df: DataFrame com colunas 'Churn_bin' e a coluna especificada
        column: Nome da coluna categórica para análise
        show: Se True, exibe o gráfico; senão apenas retorna os dados

    Returns:
        DataFrame com taxa de churn por categoria
    """
    logger.info(f"Gerando gráfico estático para: {column}")

    temp = (
        df.groupby(column)["Churn_bin"]
        .mean()
        .sort_values(ascending=False)
        .reset_index()
    )

    if show:
        plt.figure(figsize=(10, 6))
        sns.barplot(data=temp, x=column, y="Churn_bin", palette="coolwarm")
        plt.title(
            f"Taxa de Churn por {column} (Estático)", fontsize=14, fontweight="bold"
        )
        plt.ylabel("Taxa de Churn", fontsize=12)
        plt.xlabel(column, fontsize=12)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

    return temp


def plot_churn_interactive(
    df: pd.DataFrame, column: str, show: bool = True
) -> pd.DataFrame:
    """
    Cria gráfico interativo (Plotly) de taxa de churn por categoria.

    Args:
        df: DataFrame com colunas 'Churn_bin' e a coluna especificada
        column: Nome da coluna categórica para análise
        show: Se True, exibe o gráfico; senão apenas retorna os dados

    Returns:
        DataFrame com taxa de churn por categoria
    """
    logger.info(f"Gerando gráfico interativo para: {column}")

    temp = (
        df.groupby(column)["Churn_bin"]
        .mean()
        .sort_values(ascending=False)
        .reset_index()
    )

    if show:
        fig = px.bar(
            temp,
            x=column,
            y="Churn_bin",
            title=f"Taxa de Churn por {column} (Interativo)",
            labels={"Churn_bin": "Taxa de Churn", column: column},
            text="Churn_bin",
            color="Churn_bin",
            color_continuous_scale="RdYlBu",
        )
        fig.update_traces(texttemplate="%{text:.2%}", textposition="outside")
        fig.show()

    return temp


def plot_churn_distribution_static(df: pd.DataFrame, show: bool = True) -> None:
    """
    Cria gráfico estático de distribuição de Churn.

    Args:
        df: DataFrame com coluna 'Churn'
        show: Se True, exibe o gráfico
    """
    logger.info("Gerando gráfico de distribuição de Churn (estático)")

    if show:
        plt.figure(figsize=(8, 6))
        sns.countplot(data=df, x="Churn", order=["No", "Yes"], palette="Set2")
        plt.title("Distribuição de Churn - Estático", fontsize=14, fontweight="bold")
        plt.ylabel("Quantidade de Clientes", fontsize=12)
        plt.xlabel("Churn", fontsize=12)
        plt.tight_layout()
        plt.show()


def plot_tenure_distribution_interactive(df: pd.DataFrame, show: bool = True) -> None:
    """
    Cria gráfico interativo (Plotly) de distribuição de Tenure vs Churn.

    Args:
        df: DataFrame com colunas 'customer_tenure' e 'Churn'
        show: Se True, exibe o gráfico
    """
    logger.info("Gerando histogram de Tenure vs Churn (interativo)")

    if show:
        fig = px.histogram(
            df,
            x="customer_tenure",
            color="Churn",
            nbins=50,
            marginal="box",
            barmode="overlay",
            title="Distribuição do Tenure vs Churn (Interativo)",
        )
        fig.update_layout(
            xaxis_title="Meses de Relacionamento", yaxis_title="Quantidade de Clientes"
        )
        fig.show()


def plot_contract_internet_crosstab(
    df: pd.DataFrame, show: bool = True
) -> pd.DataFrame:
    """
    Cria análise de interação entre Contrato e Tipo de Internet.

    Args:
        df: DataFrame com 'internet_InternetService', 'account_Contract', 'Churn_bin'
        show: Se True, exibe a tabela

    Returns:
        DataFrame com crosstab normalizado
    """
    logger.info("Gerando crosstab: Contrato × InternetService")

    cross = pd.crosstab(
        [df["internet_InternetService"], df["account_Contract"]],
        df["Churn_bin"],
        normalize="index",
    ).round(3)

    if show:
        print(cross)

    return cross


def plot_demographics_interactive(
    df: pd.DataFrame, demographics_features: list
) -> None:
    """
    Cria gráficos interativos para variáveis demográficas.

    Args:
        df: DataFrame com as colunas demográficas
        demographics_features: Lista de colunas para análise
    """
    n_features = len(demographics_features)
    logger.info(f"Análise de {n_features} variáveis demográficas")

    for col in demographics_features:
        if col in df.columns:
            plot_churn_interactive(df, col, show=True)
        else:
            logger.warning(f"Coluna {col} não encontrada no DataFrame")


def create_drivers_summary(df: pd.DataFrame) -> pd.DataFrame:
    """
    Cria tabela resumida dos principais drivers de churn.

    Args:
        df: DataFrame com todas as features necessárias

    Returns:
        DataFrame com resumo dos drivers
    """
    logger.info("Criando resumo dos drivers de churn")

    drivers_summary = pd.DataFrame(
        {
            "Feature": [
                "Contract",
                "InternetService",
                "PaymentMethod",
                "SeniorCitizen",
                "Tenure",
            ],
            "High Risk Segment": [
                "Month-to-month",
                "Fiber optic",
                "Electronic check",
                "SeniorCitizen=1",
                "Tenure < 12 meses",
            ],
            "Churn Rate": [
                df[df["account_Contract"] == "Month-to-month"]["Churn_bin"].mean(),
                df[df["internet_InternetService"] == "Fiber optic"]["Churn_bin"].mean(),
                df[df["account_PaymentMethod"] == "Electronic check"][
                    "Churn_bin"
                ].mean(),
                df[df["customer_SeniorCitizen"] == 1]["Churn_bin"].mean(),
                df[df["customer_tenure"] < 12]["Churn_bin"].mean(),
            ],
        }
    )

    return drivers_summary
