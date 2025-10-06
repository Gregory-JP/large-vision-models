"""Testes unitários para a classe GroqVisionAnalyzer no módulo vision_model.py."""

import re
from unittest.mock import MagicMock, patch

import pytest

from src.core.vision_model import GroqVisionAnalyzer, MissingGroqApiKeyError


@patch("src.core.vision_model.load_dotenv")
def test_initialization_fails_without_api_key(monkeypatch: pytest.MonkeyPatch):
    """Testa se a classe levanta um ValueError \

    se a GROQ_API_KEY não estiver definida.
    """
    # Garante que a variável de ambiente não existe durante este teste
    monkeypatch.delenv("GROQ_API_KEY", raising=False)

    with pytest.raises(
        MissingGroqApiKeyError,
        match=re.escape("A variável de ambiente GROQ_API_KEY não foi definida."),
    ):
        GroqVisionAnalyzer()


@patch("src.core.vision_model.Groq")
def test_analyze_image_success(
    mock_groq_class: MagicMock,
    monkeypatch: pytest.MonkeyPatch,
):
    """Testa o caminho de sucesso do método analyze_image, mockando a chamada à API."""
    monkeypatch.setenv("GROQ_API_KEY", "fake-api-key")
    analyzer = GroqVisionAnalyzer()  # Agora o patch já está ativo!
    # 1. Configuração do Mock
    # Criamos um objeto de resposta simulado que
    # imita a estrutura da resposta real da API
    mock_response = MagicMock()
    mock_response.choices[
        0
    ].message.content = "This is a mock description of the image."

    # Configuramos a instância mockada do cliente para retornar nossa resposta simulada
    mock_groq_client = mock_groq_class.return_value
    mock_groq_client.chat.completions.create.return_value = mock_response

    # 2. Execução
    image_url = "http://example.com/image.jpg"
    result = analyzer.analyze_image(image_url=image_url)

    # 3. Verificação (Asserts)
    # Verifica se o método da API foi chamado uma vez
    mock_groq_client.chat.completions.create.assert_called_once()

    # Pega os argumentos com os quais o método
    # foi chamado para uma verificação detalhada
    _, call_kwargs = mock_groq_client.chat.completions.create.call_args

    # Verifica se os argumentos da chamada estão corretos
    assert call_kwargs["model"] == analyzer.model
    sent_messages = call_kwargs["messages"]
    assert sent_messages[0]["content"][1]["image_url"]["url"] == image_url

    # Verifica se o resultado retornado é o esperado
    assert result == "This is a mock description of the image."


@patch("src.core.vision_model.Groq")
def test_analyze_image_api_error(
    mock_groq_class: MagicMock,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Testa se o método propaga a exceção em caso de erro na API."""
    # Instanciamos o analyzer aqui dentro, com o patch ativo
    monkeypatch.setenv("GROQ_API_KEY", "fake-api-key")
    analyzer = GroqVisionAnalyzer()

    # Configuração do Mock para simular um erro
    mock_groq_client = mock_groq_class.return_value
    mock_groq_client.chat.completions.create.side_effect = Exception(
        "API Communication Error",
    )

    # Execução e Verificação
    with pytest.raises(Exception, match="API Communication Error"):
        analyzer.analyze_image(image_url="http://example.com/image.jpg")
