"""Exceções personalizadas para utilitários do projeto Large Vision Models.

Este módulo define exceções específicas usadas para lidar com erros comuns,
como variáveis de ambiente ausentes.
"""


class MissingGroqApiKeyError(Exception):
    """Exceção levantada quando a variável \

    de ambiente GROQ_API_KEY não está definida.
    """

    def __init__(
        self,
        message: str = "A variável de ambiente GROQ_API_KEY não foi definida.",
    ) -> None:
        """Inicializa a exceção com uma mensagem personalizada."""
        super().__init__(message)
