# Guardrails Demo

Projeto simples em Python que demonstra a validação de respostas geradas por uma LLM (via OpenRouter) utilizando regras de *guardrails* baseadas em expressões regulares antes de exibi-las ao usuário.

## Pré-requisitos

- Python 3 instalado
- Uma chave de API do [OpenRouter](https://openrouter.ai/)

## Como configurar

1. Crie e ative um ambiente virtual (opcional caso já exista a pasta `venv`):

```bash
python3 -m venv venv
source venv/bin/activate
```

2. Instale as dependências necessárias:

```bash
pip install requests python-dotenv
```

3. Crie o arquivo `.env` a partir do `.env.example` e adicione sua chave da API:

```bash
cp .env.example .env
```

Edite o `.env`:

```env
OPENROUTER_API_KEY=sua-chave-da-api
```

## Como executar

Com o ambiente virtual ativado, execute:

```bash
python main.py
```

Digite sua pergunta no terminal para interagir com o modelo. O monitor de guardrails exibirá se a resposta foi `APPROVED` ou `BLOCKED` de acordo com as regras definidas em `guardrails.py`.

Para encerrar o programa, digite `exit` ou `quit`.

## Estrutura do projeto

- `main.py`: Loop principal do chat no terminal, chamada à API do OpenRouter e exibição do status dos guardrails.
- `guardrails.py`: Regras de validação (`RULES`) e função `validate_output` para detectar conteúdo sensível, proibido, informações internas ou palavras bloqueadas.
- `helpers.py`: Funções auxiliares para montar a requisição (`wrap_request`) e extrair o texto da resposta (`unwrap_response`).
- `.env.example`: Modelo de arquivo de variáveis de ambiente.
