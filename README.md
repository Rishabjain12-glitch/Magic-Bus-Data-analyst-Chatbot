# Local Document QA

A lightweight retrieval-augmented generation application for asking questions about uploaded PDF, Excel, CSV, and text files. Inference and embeddings run locally through Ollama, so uploaded documents do not need to be sent to a hosted language-model API.

## Features

- Multi-file upload through Streamlit
- Local Phi-3 or TinyLlama generation
- Local `nomic-embed-text` embeddings
- LlamaIndex vector retrieval with configurable chunking
- Session-based chat history
- Designed for CPU-only Windows systems with limited memory

## Prerequisites

1. Install [Ollama](https://ollama.com/).
2. Pull the required models:

```bash
ollama pull phi3
ollama pull tinyllama
ollama pull nomic-embed-text
```

## Run locally

```bash
git clone https://github.com/Rishabjain12-glitch/Magic-Bus-Data-analyst-Chatbot.git
cd Magic-Bus-Data-analyst-Chatbot
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

On Windows, activate the environment with `.venv\\Scripts\\activate`.

## Limitations

The index is rebuilt from uploaded files when the application reruns, and responses depend on the selected local model. This repository is a compact prototype rather than a production document-management system.
