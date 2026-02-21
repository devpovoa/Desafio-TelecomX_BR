from pathlib import Path

import requests

from src.utils.logger import get_logger

logger = get_logger(__name__)


class TelecomXClient:
    """Cliente responsável por buscar dados da Telecom X."""

    def __init__(self, url: str, timeout: int = 30):
        self.url = url
        self.timeout = timeout

    def fetch_data(self) -> dict:
        """Faz requisição HTTP e retorna JSON."""
        logger.info("Iniciando requisição para API TelecomX")

        try:
            response = requests.get(self.url, timeout=self.timeout)
            response.raise_for_status()
            logger.info("Requisição concluída com sucesso")
            return response.json()

        except requests.RequestException as e:
            logger.error(f"Erro na requisição: {e}")
            raise

    @staticmethod
    def save_raw(data: dict, output_path: Path) -> None:
        """Salva o JSON bruto."""
        output_path.parent.mkdir(parents=True, exist_ok=True)

        import json

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        logger.info(f"Dados brutos salvos em: {output_path}")
