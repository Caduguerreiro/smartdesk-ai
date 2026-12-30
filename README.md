
# SmartDesk AI

Agente inteligente de suporte técnico e automação de chamados,
desenvolvido com inteligência artificial generativa.

## Objetivo

Desenvolver um agente de IA capaz de interpretar solicitações,
consultar uma base de conhecimento, utilizar ferramentas externas
e automatizar processos de atendimento técnico.

## Tecnologias planejadas

- Python 3.12
- Google Gemini API
- LangChain
- LangGraph
- FastAPI
- ChromaDB
- SQLite
- n8n
- Streamlit
- Pytest

## Funcionalidades planejadas

- Classificação automática de chamados.
- Consulta à documentação utilizando RAG.
- Agente com abordagem ReAct.
- Integração com APIs REST.
- Automação de fluxos com n8n.
- Testes e validação das respostas.

## Status

Em desenvolvimento.


## Integração com inteligência artificial

O projeto utiliza a API do Google Gemini para comunicação
com modelos de linguagem (LLMs).

### Funcionalidades implementadas

- Integração com a API do Gemini.
- Carregamento de variáveis de ambiente.
- Configuração dinâmica do modelo de IA.
- Função reutilizável para geração de respostas.
- Gerenciamento de dependências com requirements.txt.

### Executar o teste de integração

1. Instale as dependências:

   pip install -r requirements.txt

2. Crie um arquivo .env com base no .env.example.
3. Configure sua chave de API do Gemini.
4. Execute:

   python src/llm.py
