from pathlib import Path

from src.extraction.client import TelecomXClient
from src.utils.logger import get_logger

logger = get_logger(__name__)

URL = (
    "https://raw.githubusercontent.com/"
    "ingridcristh/challenge2-data-science/"
    "refs/heads/main/TelecomX_Data.json"
)


def run_extraction() -> None:
    logger.info("=== INÍCIO DA EXTRAÇÃO ===")

    client = TelecomXClient(URL)

    data = client.fetch_data()

    output_file = Path("data/raw/telecomx_raw.json")
    TelecomXClient.save_raw(data, output_file)

    logger.info("=== FIM DA EXTRAÇÃO ===")


if __name__ == "__main__":
    run_extraction()
