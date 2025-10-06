"""Módulo para interagir com a API multimodal da Groq para análise de imagens."""

import logging
import os

from dotenv import load_dotenv
from groq import Groq

from utils.exceptions import MissingGroqApiKeyError

# Obtém uma instância do logger específica para este módulo.
# Ele herdará a configuração definida no ponto de entrada da aplicação.
logger = logging.getLogger(__name__)


class GroqVisionAnalyzer:
    """Uma classe para analisar imagens usando a API multimodal da Groq."""

    DEFAULT_MODEL = "meta-llama/llama-4-scout-17b-16e-instruct"

    def __init__(self, model: str = DEFAULT_MODEL) -> None:
        """Inicializa o analisador de visão."""
        load_dotenv()

        self.model = model
        api_key = os.environ.get("GROQ_API_KEY")

        if not api_key:
            raise MissingGroqApiKeyError

        self.client = Groq(api_key=api_key)
        logger.info("Cliente Groq inicializado com o modelo: %s", self.model)

    def analyze_image(
        self,
        image_url: str,
        max_tokens: int = 1024,
        temperature: float = 0.7,
    ) -> str:
        """Envia uma imagem e um prompt para a API da Groq e retorna a análise."""
        prompt = "O que há nesta imagem? Forneça uma descrição detalhada."

        try:
            messages = [
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {
                            "type": "image_url",
                            "image_url": {"url": image_url},
                        },
                    ],
                },
            ]
            completion = self.client.chat.completions.create(
                model=self.model,
                messages=messages,  # type: ignore[arg-type]
                temperature=temperature,
                max_completion_tokens=max_tokens,
                top_p=1,
                stream=False,
                stop=None,
            )
            return completion.choices[0].message.content or "Nenhuma resposta recebida."
        except Exception as _:
            logger.exception("Erro ao chamar a API da Groq")
            raise
