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


def save_interim(df: pd.DataFrame, path: Path) -> None:
    """Salva dataset intermediário em parquet."""
    path.parent.mkdir(parents=True, exist_ok=True)

    df.to_parquet(path, index=False)

    logger.info(f"Dataset interim salvo em {path}")
