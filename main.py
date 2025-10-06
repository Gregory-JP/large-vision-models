"""Ponto de entrada principal da aplicação."""

import argparse
import logging

from src.core.vision_model import GroqVisionAnalyzer
from src.utils.logging_config import setup_logging

logger = logging.getLogger(__name__)


def main() -> None:
    """Ponto de entrada principal da aplicação."""
    setup_logging()

    parser = argparse.ArgumentParser(
        description="Analisa uma imagem usando a API da Groq a partir de uma URL.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("--image-url", type=str, required=True, help="A URL da imagem.")

    args = parser.parse_args()

    try:
        logger.info("Iniciando o processo de análise de imagem.")
        analyzer = GroqVisionAnalyzer()
        result = analyzer.analyze_image(image_url=args.image_url)

        logger.info("Análise concluída com sucesso.")
        logger.info("Resultado da análise: %s", result)

    except ValueError as e:
        logger.critical("Erro de configuração: %s", e)
    except (RuntimeError, OSError) as e:
        logger.critical(
            "Falha inesperada na execução do script: %s. Verifique os logs de erro.",
            e,
        )


if __name__ == "__main__":
    main()

# uv run main.py --image-url "https://cdn.britannica.com/71/99571-050-DFF0A6E5/Statue-of-Liberty-Island-New-York.jpg"
