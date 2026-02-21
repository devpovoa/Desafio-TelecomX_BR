import json
from pathlib import Path

import pandas as pd

from src.utils.logger import get_logger

logger = get_logger(__name__)


def load_raw_data(path: Path) -> list:
    """Carrega JSON bruto."""
    logger.info(f"Carregando dados brutos de {path}")

    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    logger.info(f"Registros carregados: {len(data)}")
    return data


def normalize_telecomx(data: list) -> pd.DataFrame:
    """Achata estrutura JSON da TelecomX."""
    logger.info("Normalizando estrutura JSON")

    df = pd.json_normalize(
        data,
        sep="_",
    )

    logger.info(f"Shape após normalização: {df.shape}")
    return df


def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """
    Realiza limpeza e padronização do dataset.

    Etapas:
    - Remove churn vazio
    - Converte Charges_Total para numérico
    - Remove registros inválidos após conversão
    """
    logger.info("Iniciando limpeza do dataframe")

    # =========================
    # 1. Limpeza do Churn
    # =========================
    df["Churn"] = df["Churn"].astype(str).str.strip()

    before = df.shape[0]
    df = df[df["Churn"] != ""].copy()
    after = df.shape[0]

    logger.info(f"Linhas removidas por churn vazio: {before - after}")

    # =========================
    # 2. Charges_Total → numérico
    # =========================
    df["account_Charges_Total"] = pd.to_numeric(
        df["account_Charges_Total"].astype(str).str.strip(),
        errors="coerce",
    )

    # =========================
    # 3. Remover NaN de Charges_Total
    # =========================
    before = df.shape[0]
    df = df.dropna(subset=["account_Charges_Total"])
    after = df.shape[0]

    logger.info(f"Linhas removidas por Charges_Total inválido: {before - after}")

    logger.info(f"Shape final após limpeza: {df.shape}")

    return df


def encode_churn(df: pd.DataFrame) -> pd.DataFrame:
    """
    Cria coluna Churn_bin a partir da coluna Churn.

    Args:
        df: DataFrame com coluna 'Churn' contendo "Yes"/"No"

    Returns:
        DataFrame com nova coluna 'Churn_bin' (0 ou 1)
    """
    logger.info("Codificando Churn para binário")

    df = df.copy()
    df["Churn_bin"] = df["Churn"].map({"Yes": 1, "No": 0})

    churn_rate = df["Churn_bin"].mean()
    logger.info(f"Taxa de churn geral: {churn_rate:.2%}")

    return df


def tenure_bucket(df: pd.DataFrame, bins: list = None) -> pd.DataFrame:
    """
    Cria coluna tenure_group a partir de customer_tenure.

    Args:
        df: DataFrame com coluna 'customer_tenure'
        bins: Lista de bins para pd.cut(). Default: [0, 6, 12, 36, float('inf')]

    Returns:
        DataFrame com nova coluna 'tenure_group'
    """
    logger.info("Criando grupos de tenure")

    df = df.copy()

    if bins is None:
        bins = [0, 6, 12, 36, float("inf")]

    labels = ["0-6 meses", "6-12 meses", "1-3 anos", "3+ anos"]

    df["tenure_group"] = pd.cut(df["customer_tenure"], bins=bins, labels=labels)

    logger.info(f"Distribuição de tenure_group:\n{df['tenure_group'].value_counts()}")

    return df


def save_interim(df: pd.DataFrame, path: Path) -> None:
    """Salva dataset intermediário em parquet."""
    path.parent.mkdir(parents=True, exist_ok=True)

    df.to_parquet(path, index=False)

    logger.info(f"Dataset interim salvo em {path}")
