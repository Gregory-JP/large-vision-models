# large-vision-models

Uma pequena ferramenta/integração para analisar imagens usando a API multimodal da Groq.

Este repositório fornece:

- Uma classe `GroqVisionAnalyzer` para enviar imagens (por URL) à API da Groq e obter
  uma descrição/análise em texto.
- Uma função `setup_logging()` para configurar o logger root da aplicação com um
  `StreamHandler` que escreve em stdout.

Objetivo: servir como exemplo mínimo e reutilizável de integração multimodal com
boa configuração de logs e tratamento de variáveis de ambiente.

## Recursos principais

- Envio de imagens por URL e retorno de análise textual.
- Configuração de logging consolidada em `src/utils/logging_config.py`.
- Exceção explícita `MissingGroqApiKeyError` quando a variável de ambiente não está definida.

## Requisitos

- Python 3.11 ou superior
- Chave da API Groq (variável `GROQ_API_KEY`)

Dependências principais estão em `pyproject.toml` (ex.: `groq`, `python-dotenv`).

## Instalação rápida

No Windows (PowerShell):

```powershell
uv sync
```

Instalar extras de desenvolvimento (opcional):

```powershell
uv pip install -e ".[dev]"
```

## Configuração da chave da Groq

Crie um arquivo `.env` na raiz com:

```env
GROQ_API_KEY=sk-<sua-chave-aqui>
```

Ou defina a variável permanentemente no Windows (PowerShell):

```powershell
setx GROQ_API_KEY "sk-..."
```

Se `GROQ_API_KEY` não estiver definida, a execução levantará `MissingGroqApiKeyError`
(veja `src/utils/exceptions.py`).

## Uso

### CLI

Execute diretamente o script principal:

```powershell
uv run main.py --image-url "https://example.org/minha-imagem.jpg"
```

### Uso programático

```python
from src.utils.logging_config import setup_logging
from src.core.vision_model import GroqVisionAnalyzer

setup_logging()
analyzer = GroqVisionAnalyzer()
result = analyzer.analyze_image("https://example.org/minha-imagem.jpg")
print(result)
```

### API resumida

- Classe: `GroqVisionAnalyzer`
  - Construtor: `GroqVisionAnalyzer(model: str = GroqVisionAnalyzer.DEFAULT_MODEL)`
  - Método: `analyze_image(image_url: str, max_tokens: int = 1024, temperature: float = 0.7) -> str`

O método monta um prompt simples e usa `self.client.chat.completions.create(...)`
para obter a resposta textual da Groq.

## Logging — notas importantes

`setup_logging()` (em `src/utils/logging_config.py`) faz:

- Obtém o logger root (`logging.getLogger()`).
- Adiciona `StreamHandler(sys.stdout)` apenas se não houver handlers configurados.
- Define formato e nível do logger.
- Emite `root.info("Sistema de logging configurado com sucesso.")`.

Observações:

- `logging.basicConfig(...)` só tem efeito na primeira configuração do logging.
- Em bibliotecas, evite configurar o logger root (prefira `NullHandler`). Neste
  projeto (aplicação/exemplo) configurar o root é aceitável.

## Testes

O projeto usa `pytest`:

```powershell
pytest -q
```

## Contribuição

1. Abra uma issue com a proposta;
2. Crie um branch (`feature/...`, `fix/...`);
3. Envie um PR com descrição e testes quando aplicável.

## Troubleshooting

- `MissingGroqApiKeyError`: verifique `.env` ou variáveis de ambiente.
- Sem logs: confirme que `setup_logging()` foi chamado antes de emitir logs e que
  nenhum outro código está sobrescrevendo handlers.

## Licença

Nenhuma licença adicionada.
