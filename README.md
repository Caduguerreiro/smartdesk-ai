
# SmartDesk AI

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Gemini](https://img.shields.io/badge/Google-Gemini-4285F4)
![LangChain](https://img.shields.io/badge/LangChain-Framework-green)
![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_Database-orange)
![Status](https://img.shields.io/badge/Status-Em_desenvolvimento-yellow)

## Sobre o projeto

O SmartDesk AI é um sistema inteligente de automação de
atendimento e suporte técnico, desenvolvido com Inteligência
Artificial Generativa, Large Language Models (LLMs),
RAG (Retrieval-Augmented Generation) e agentes de IA.

O projeto tem como objetivo automatizar a análise de chamados,
classificar problemas técnicos, consultar uma base de conhecimento
e gerar respostas contextualizadas para auxiliar no atendimento
ao cliente e na tomada de decisão das equipes de suporte.

## Problema

Equipes de suporte técnico recebem diariamente chamados que
precisam ser analisados, classificados e direcionados.

Esse processo pode demandar tempo, gerar inconsistências
na classificação e dificultar a identificação de soluções
já documentadas.

O SmartDesk AI propõe uma solução baseada em IA para
auxiliar na automação dessas atividades.

## Objetivos

- Automatizar a classificação de chamados técnicos.
- Identificar categorias, prioridades e usuários afetados.
- Identificar a necessidade de atendimento humano.
- Recuperar informações relevantes de documentos técnicos.
- Gerar respostas fundamentadas na base de conhecimento.
- Reduzir o risco de alucinações das LLMs.
- Integrar agentes de IA com ferramentas e APIs externas.
- Automatizar fluxos de atendimento.

## Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python 3.12 | Linguagem de programação |
| Google Gemini | Modelo de linguagem generativa |
| Google Gen AI SDK | Integração com a API do Gemini |
| LangChain | Processamento e fragmentação de documentos |
| Gemini Embeddings | Representação vetorial de textos |
| ChromaDB | Banco de dados vetorial |
| Pydantic | Estruturação e validação de dados |
| Python-dotenv | Gerenciamento de variáveis de ambiente |
| Git e GitHub | Controle de versão |

### Tecnologias planejadas

- LangChain Agents
- FastAPI
- n8n
- Streamlit
- Pytest

## Funcionalidades

- [x] Configuração do ambiente de desenvolvimento.
- [x] Integração com a API do Google Gemini.
- [x] Engenharia de prompts (Prompt Engineering).
- [x] Classificação automática de chamados.
- [x] Identificação de categorias e prioridades.
- [x] Validação de respostas com Pydantic.
- [x] Carregamento de documentos técnicos.
- [x] Fragmentação de documentos (Chunking).
- [x] Geração de embeddings.
- [x] Armazenamento vetorial persistente com ChromaDB.
- [x] Busca semântica.
- [x] Pipeline RAG.
- [x] Geração de respostas com indicação de fontes.
- [ ] Agente de IA com abordagem ReAct.
- [ ] Integração com ferramentas externas.
- [ ] Desenvolvimento de API REST com FastAPI.
- [ ] Automação de fluxos com n8n.
- [ ] Interface interativa com Streamlit.
- [ ] Testes automatizados.
- [ ] Documentação final.

## Classificação inteligente de chamados

O sistema utiliza uma LLM para interpretar solicitações
de clientes e retornar informações estruturadas em JSON.

A validação dos dados é realizada utilizando Pydantic,
garantindo que a resposta siga a estrutura definida
pela aplicação.

### Exemplo de entrada

> Cinco funcionários estão sem conseguir realizar chamadas
> desde ontem. A internet está funcionando normalmente.

### Exemplo de saída

```json
{
    "categoria": "Telefonia",
    "prioridade": "Alta",
    "usuarios_afetados": 5,
    "resumo": "Cinco funcionários estão sem conseguir realizar chamadas desde ontem, com a internet funcionando normalmente.",
    "requer_atendimento_humano": true
}
```

## Pipeline RAG

O projeto utiliza Retrieval-Augmented Generation (RAG)
para gerar respostas contextualizadas a partir de uma
base de conhecimento técnico.

Essa abordagem busca reduzir alucinações e aumentar
a confiabilidade das informações geradas pela IA.

### Arquitetura do RAG

```mermaid
flowchart TD
    A[Documentos técnicos] --> B[Carregamento dos documentos]
    B --> C[Chunking com LangChain]
    C --> D[Gemini Embeddings]
    D --> E[(ChromaDB)]
    F[Solicitação do cliente] --> G[Embedding da consulta]
    G --> H[Busca semântica]
    E --> H
    H --> I[Recuperação de documentos]
    I --> J[Construção do contexto]
    F --> J
    J --> K[Google Gemini LLM]
    K --> L[Resposta contextualizada e fontes]
```

### Processamento dos documentos

Os documentos técnicos são carregados e divididos
em pequenos trechos utilizando o
RecursiveCharacterTextSplitter do LangChain.

Configurações utilizadas:

- Tamanho dos chunks: 500 caracteres.
- Sobreposição: 50 caracteres.
- Dimensão dos embeddings: 768.
- Métrica de distância: cosseno.
- Quantidade inicial de trechos recuperados: 3.

Os embeddings são armazenados de forma persistente
no ChromaDB, permitindo a reutilização dos vetores
sem a necessidade de reprocessar os documentos
a cada execução.

### Base de conhecimento

A base de conhecimento é composta por documentos
técnicos organizados nas seguintes categorias:

- Autenticação.
- Hardware.
- Internet.
- Software.
- Telefonia.

### Geração de respostas

A solicitação do cliente é convertida em um embedding
e comparada com os vetores armazenados no ChromaDB.

Os trechos recuperados são enviados ao modelo de
linguagem como contexto para a geração da resposta.

O sistema é orientado a:

- Utilizar as informações da documentação técnica.
- Considerar verificações já realizadas pelo cliente.
- Apresentar procedimentos organizados em etapas.
- Evitar a criação de informações não documentadas.
- Identificar a necessidade de atendimento humano.
- Informar as fontes consultadas.
- Reconhecer quando o contexto é insuficiente.

## Arquitetura planejada do agente de IA

A próxima etapa do projeto consiste na implementação
de um agente baseado na abordagem ReAct
(Reasoning and Acting).

O agente poderá selecionar ferramentas, executar
ações e avaliar os resultados obtidos de acordo
com a solicitação recebida.

```mermaid
flowchart TD
    A[Solicitação do cliente] --> B[Agente de IA - ReAct]
    B --> C[Ferramenta de classificação]
    B --> D[Ferramenta de consulta RAG]
    B --> E[Ferramentas e APIs externas]
    C --> F[Resultados das ferramentas]
    D --> F
    E --> F
    F --> B
    B --> G[Resposta final]
```

## Estrutura do projeto

```text
smartdesk-ai/
├── data/
│   ├── chroma_db/
│   └── knowledge_base/
│       ├── autenticacao.txt
│       ├── hardware.txt
│       ├── internet.txt
│       ├── software.txt
│       └── telefonia.txt
├── src/
│   ├── classifier.py
│   ├── document_loader.py
│   ├── embeddings.py
│   ├── llm.py
│   ├── prompts.py
│   ├── rag.py
│   ├── retriever.py
│   ├── schemas.py
│   └── vector_store.py
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

### Responsabilidade dos módulos

| Arquivo | Responsabilidade |
|---|---|
| llm.py | Comunicação com a API do Gemini |
| prompts.py | Definição dos prompts utilizados |
| schemas.py | Estruturação e validação de dados |
| classifier.py | Classificação de chamados |
| document_loader.py | Carregamento e fragmentação de documentos |
| embeddings.py | Geração de representações vetoriais |
| vector_store.py | Indexação e armazenamento dos vetores |
| retriever.py | Recuperação de documentos por busca semântica |
| rag.py | Geração de respostas contextualizadas |

## Como executar o projeto

### Pré-requisitos

- Python 3.12
- Git
- Chave de API do Google Gemini

### 1. Clonar o repositório

```bash
git clone https://github.com/Caduguerreiro/smartdesk-ai.git
cd smartdesk-ai
```

### 2. Criar o ambiente virtual

```bash
python -m venv .venv
```

### 3. Ativar o ambiente virtual

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux ou macOS:

```bash
source .venv/bin/activate
```

### 4. Instalar as dependências

```bash
python -m pip install -r requirements.txt
```

### 5. Configurar as variáveis de ambiente

Crie um arquivo chamado `.env` na raiz do projeto,
utilizando o arquivo `.env.example` como referência.

```env
GEMINI_API_KEY=sua_chave_de_api
```

A chave pode ser obtida no Google AI Studio:

https://aistudio.google.com/apikey

### 6. Indexar a base de conhecimento

```bash
python src/vector_store.py
```

O banco vetorial será criado automaticamente
na pasta `data/chroma_db/`.

### 7. Executar a classificação de chamados

```bash
python src/classifier.py
```

### 8. Executar a busca semântica

```bash
python src/retriever.py
```

### 9. Executar o pipeline RAG

```bash
python src/rag.py
```

## Testes e validações

Durante o desenvolvimento, são realizados testes
manuais para verificar o comportamento dos módulos
e a qualidade das respostas geradas.

Os principais critérios de avaliação são:

- Correção da classificação dos chamados.
- Identificação adequada da prioridade.
- Validação da estrutura JSON.
- Relevância dos documentos recuperados.
- Coerência das respostas com a documentação.
- Identificação das fontes consultadas.
- Comportamento diante de informações insuficientes.

A implementação de testes automatizados está
prevista nas próximas etapas do projeto.

## Segurança e boas práticas

- Armazenamento de credenciais em variáveis de ambiente.
- Exclusão de arquivos sensíveis do versionamento.
- Separação de responsabilidades entre módulos.
- Validação de dados com Pydantic.
- Tratamento de erros de comunicação com a API.
- Engenharia de prompts com regras de comportamento.
- Fundamentação das respostas em documentos técnicos.
- Controle de versão com Git.

## Limitações atuais

- Base de conhecimento reduzida, destinada à demonstração.
- Dependência da disponibilidade e dos limites da API do Gemini.
- Ausência de um limite de relevância na busca semântica.
- As fontes recuperadas podem não corresponder integralmente
  às fontes efetivamente utilizadas pelo modelo.
- Necessidade de ampliar os testes de confiabilidade.
- Agente de IA e automações ainda em desenvolvimento.

## Roadmap

| Etapa | Status |
|---|---|
| Configuração do ambiente e GitHub | Concluído |
| Integração com LLMs | Concluído |
| Prompt Engineering e Pydantic | Concluído |
| RAG, embeddings e ChromaDB | Implementado |
| Agente ReAct com LangChain | Em desenvolvimento |
| API REST com FastAPI | Planejado |
| Automação com n8n | Planejado |
| Interface com Streamlit | Planejado |
| Testes automatizados | Planejado |
| Documentação final | Planejado |

## Aprendizados

O desenvolvimento deste projeto permite aplicar
conhecimentos relacionados a:

- Inteligência Artificial Generativa.
- Large Language Models (LLMs).
- Prompt Engineering.
- Retrieval-Augmented Generation (RAG).
- Embeddings e bancos de dados vetoriais.
- Busca semântica.
- Integração com APIs.
- Arquitetura modular de software.
- Validação de dados.
- Versionamento de código.

## Autor

**Carlos Eduardo Guerreiro Coelho**

Estudante de Sistemas de Informação, com interesse
em Inteligência Artificial, automação de processos
e desenvolvimento de software.

GitHub: https://github.com/Caduguerreiro

## Status do projeto

Em desenvolvimento.

Projeto pessoal desenvolvido para aplicação prática
de conceitos de Inteligência Artificial Generativa,
agentes inteligentes e automação de processos.
