from pathlib import Path

import pandas as pd

from src.extraction.client import TelecomXClient
from src.utils.logger import get_logger

logger = get_logger(__name__)

URL = (
    "https://raw.githubusercontent.com/"
    "ingridcristh/challenge2-data-science/"
    "refs/heads/main/TelecomX_Data.json"
)


def load_data(file_path: str | Path, format: str = "auto") -> pd.DataFrame:
    """
    Carrega dados com fallback: Parquet → CSV → erro.

    Args:
        file_path: Caminho do arquivo
        format: "auto" tenta Parquet primeiro, "parquet", "csv" ou "json"

    Returns:
        DataFrame carregado
    """
    file_path = Path(file_path)

    try:
        if format == "auto":
            # Tenta Parquet primeiro
            if file_path.suffix == ".parquet":
                logger.info(f"Carregando Parquet: {file_path}")
                df = pd.read_parquet(file_path)
                logger.info(f"Dados carregados com sucesso. Shape: {df.shape}")
                return df

            # Se não for parquet, tenta CSV
            csv_path = file_path.with_suffix(".csv")
            if csv_path.exists():
                logger.warning(
                    f"Parquet não encontrado, usando CSV fallback: {csv_path}"
                )
                df = pd.read_csv(csv_path)
                logger.info(f"Dados carregados com sucesso. Shape: {df.shape}")
                return df

            raise FileNotFoundError(f"Nem Parquet nem CSV encontrado para {file_path}")

        elif format == "parquet":
            logger.info(f"Carregando Parquet: {file_path}")
            df = pd.read_parquet(file_path)
            logger.info(f"Dados carregados com sucesso. Shape: {df.shape}")
            return df

        elif format == "csv":
            logger.info(f"Carregando CSV: {file_path}")
            df = pd.read_csv(file_path)
            logger.info(f"Dados carregados com sucesso. Shape: {df.shape}")
            return df

        elif format == "json":
            logger.info(f"Carregando JSON: {file_path}")
            df = pd.read_json(file_path)
            logger.info(f"Dados carregados com sucesso. Shape: {df.shape}")
            return df

        else:
            raise ValueError(f"Formato desconhecido: {format}")

    except Exception as e:
        logger.error(f"Erro ao carregar dados: {str(e)}")
        raise


def run_extraction() -> None:
    logger.info("=== INÍCIO DA EXTRAÇÃO ===")

    client = TelecomXClient(URL)

    data = client.fetch_data()

    output_file = Path("data/raw/telecomx_raw.json")
    TelecomXClient.save_raw(data, output_file)

    logger.info("=== FIM DA EXTRAÇÃO ===")


if __name__ == "__main__":
    run_extraction()
