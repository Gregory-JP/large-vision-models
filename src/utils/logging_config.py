"""Configuração do sistema de logging para a aplicação."""

import logging
import sys


def setup_logging(level: int = logging.INFO) -> None:
    """Configura o sistema de logging para a aplicação.

    Esta função centraliza a configuração do logger, definindo o formato,
    o nível e o handler de saída para os logs.

    Args:
        level (int): O nível mínimo de log a ser capturado
        (ex: logging.INFO, logging.DEBUG).

    """
    root = logging.getLogger()
    # Só adiciona um handler se ainda não houver
    # (evita múltiplos handlers em chamadas repetidas)

    if not root.handlers:
        handler = logging.StreamHandler(sys.stdout)
        handler.setFormatter(
            logging.Formatter("%(asctime)s - %(levelname)s - [%(name)s] - %(message)s"),
        )
        root.addHandler(handler)

    root.setLevel(level)
    root.info("Sistema de logging configurado com sucesso.")
