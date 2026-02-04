# 🤖 LangChain Agent MVP

Agente de IA simples construído com **LangChain** e **Google Gemini**. Este é um MVP (Produto Mínimo Viável) em desenvolvimento.

## ✨ Funcionalidades

- 💬 Integração com Google Gemini 2.5 Flash
- 📝 Prompt templates personalizáveis
- 📊 Contagem aproximada de tokens
- 🔗 Pipeline LCEL (LangChain Expression Language)

## 🚀 Início Rápido

### Pré-requisitos

- Python 3.12+
- [uv](https://github.com/astral-sh/uv) (gerenciador de pacotes)

### Instalação

```bash
# Clone o repositório
git clone https://github.com/ErickGuimaraesFerreira/langchain-agent.git
cd langchain-agent

# Instale as dependências
uv sync
```

### Configuração

Crie um arquivo `.env` na raiz do projeto:

```env
GOOGLE_API_KEY=sua_chave_api_aqui
```

> Obtenha sua chave em: https://aistudio.google.com/apikey

### Execução

```bash
uv run code.py
```

## 📁 Estrutura

```
langchain-agent/
├── code.py          # Código principal do agente
├── .env             # Variáveis de ambiente (não versionado)
├── pyproject.toml   # Dependências do projeto
└── README.md
```

## 🛠️ Tecnologias

- [LangChain](https://python.langchain.com/) - Framework para LLMs
- [Google Gemini](https://ai.google.dev/) - Modelo de linguagem
- [python-dotenv](https://github.com/theskumar/python-dotenv) - Gerenciamento de variáveis

## 📋 Roadmap

- [ ] Modo interativo (chat)
- [ ] Histórico de conversação
- [ ] Suporte a múltiplos modelos
- [ ] Interface web com Streamlit

## 📄 Licença

MIT
