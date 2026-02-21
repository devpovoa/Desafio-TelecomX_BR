from pathlib import Path

from src.transformation.normalize import clean_dataframe  # ← IMPORTANTE
from src.transformation.normalize import load_raw_data, normalize_telecomx, save_interim
from src.utils.logger import get_logger

logger = get_logger(__name__)


def run_transformation() -> None:
    logger.info("=== INÍCIO DA TRANSFORMAÇÃO ===")

    raw_path = Path("data/raw/telecomx_raw.json")
    interim_path = Path("data/interim/telecomx_interim.parquet")

    data = load_raw_data(raw_path)

    df = normalize_telecomx(data)

    df = clean_dataframe(df)

    save_interim(df, interim_path)

    logger.info("=== FIM DA TRANSFORMAÇÃO ===")


if __name__ == "__main__":
    run_transformation()
