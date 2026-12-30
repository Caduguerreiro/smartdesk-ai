# SmartDesk AI

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Gemini](https://img.shields.io/badge/Google-Gemini-4285F4)
![LangChain](https://img.shields.io/badge/LangChain-Framework-green)
![LangGraph](https://img.shields.io/badge/LangGraph-Agents-purple)
![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_Database-orange)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57)
![Status](https://img.shields.io/badge/Status-Em_desenvolvimento-yellow)

## Sobre o projeto

O SmartDesk AI é um sistema inteligente de automação de
atendimento e suporte técnico, desenvolvido com Inteligência
Artificial Generativa, Large Language Models (LLMs),
Retrieval-Augmented Generation (RAG) e agentes de IA.

O sistema é capaz de interpretar solicitações de clientes,
classificar chamados, consultar uma base de conhecimento,
gerar respostas contextualizadas, registrar chamados,
consultar protocolos e manter o contexto de uma conversa.

A proposta é integrar inteligência artificial a sistemas
tradicionais, permitindo que um agente não apenas gere
respostas, mas também execute ações por meio de ferramentas.

## Problema

Equipes de suporte técnico recebem diariamente chamados
que precisam ser analisados, classificados e direcionados.

Esse processo pode demandar tempo, gerar inconsistências
e dificultar a identificação de soluções já documentadas.

O SmartDesk AI propõe uma solução baseada em IA para
auxiliar na automação dessas atividades.

## Objetivos

- Automatizar a classificação de chamados técnicos.
- Identificar categorias, prioridades e usuários afetados.
- Recuperar informações relevantes de documentos técnicos.
- Gerar respostas fundamentadas na base de conhecimento.
- Reduzir o risco de alucinações das LLMs.
- Implementar agentes com seleção dinâmica de ferramentas.
- Registrar e consultar chamados em banco de dados.
- Manter o contexto durante o atendimento.
- Integrar agentes de IA com APIs e sistemas externos.
- Automatizar fluxos de atendimento.

## Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python 3.12 | Linguagem de programação |
| Google Gemini | Modelo de linguagem generativa |
| Google Gen AI SDK | Integração com a API do Gemini |
| LangChain | Construção de agentes e processamento de documentos |
| LangGraph | Orquestração do agente e memória conversacional |
| Gemini Embeddings | Representação vetorial de textos |
| ChromaDB | Banco de dados vetorial |
| SQLite | Persistência de chamados |
| Pydantic | Estruturação e validação de dados |
| Python-dotenv | Gerenciamento de variáveis de ambiente |
| Git e GitHub | Controle de versão |

### Tecnologias planejadas

- FastAPI
- Uvicorn
- n8n
- Streamlit
- Pytest

## Funcionalidades

- [x] Integração com a API do Google Gemini.
- [x] Engenharia de prompts.
- [x] Classificação automática de chamados.
- [x] Validação de respostas com Pydantic.
- [x] Carregamento e fragmentação de documentos.
- [x] Geração de embeddings.
- [x] Armazenamento vetorial com ChromaDB.
- [x] Busca semântica.
- [x] Pipeline RAG.
- [x] Geração de respostas com indicação de fontes.
- [x] Agente de IA com abordagem ReAct.
- [x] Tool Calling.
- [x] Seleção dinâmica de ferramentas.
- [x] Persistência de chamados com SQLite.
- [x] Registro automático de chamados mediante solicitação.
- [x] Consulta de chamados por protocolo.
- [x] Memória conversacional de curto prazo.
- [x] Separação de contextos por sessão.
- [x] Guardrails baseados em prompts.
- [x] Tratamento básico de erros.
- [ ] API REST com FastAPI.
- [ ] Integração com sistemas externos.
- [ ] Automação de fluxos com n8n.
- [ ] Interface interativa com Streamlit.
- [ ] Testes automatizados.
- [ ] Documentação final.

## Arquitetura do sistema

```mermaid
flowchart TD
    A[Solicitação do cliente] --> B[Agente ReAct]
    B <--> M[Memória conversacional]
    B --> C[Classificação de chamados]
    B --> D[Consulta à base de conhecimento]
    B --> E[Registro de chamados]
    B --> F[Consulta de protocolos]
    C --> G[Gemini e Pydantic]
    D --> H[Pipeline RAG]
    H <--> I[(ChromaDB)]
    E --> G
    E --> J[(SQLite)]
    F --> J
    G --> K[Resultados das ferramentas]
    H --> K
    J --> K
    K --> B
    B --> L[Resposta final]
```

## Classificação inteligente de chamados

O sistema utiliza uma LLM para interpretar solicitações
de clientes e retornar informações estruturadas em JSON.

A validação dos dados é realizada utilizando Pydantic.

### Exemplo de entrada

> Cinco funcionários estão sem conseguir realizar chamadas
> desde ontem. A internet está funcionando normalmente.

### Exemplo de saída

```json
{
    "categoria": "Telefonia",
    "prioridade": "Alta",
    "usuarios_afetados": 5,
    "resumo": "Cinco funcionários estão sem conseguir realizar chamadas.",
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
    A[Documentos técnicos] --> B[Carregamento]
    B --> C[Chunking com LangChain]
    C --> D[Gemini Embeddings]
    D --> E[(ChromaDB)]
    F[Solicitação do cliente] --> G[Embedding da consulta]
    G --> H[Busca semântica]
    E --> H
    H --> I[Recuperação de documentos]
    I --> J[Construção do contexto]
    F --> J
    J --> K[Google Gemini]
    K --> L[Resposta contextualizada e fontes]
```

### Configurações utilizadas

- Tamanho dos chunks: 500 caracteres.
- Sobreposição: 50 caracteres.
- Dimensão dos embeddings: 768.
- Métrica de distância: cosseno.
- Quantidade inicial de trechos recuperados: 3.

### Base de conhecimento

A documentação técnica está organizada nas categorias:

- Autenticação.
- Hardware.
- Internet.
- Software.
- Telefonia.

## Agente de IA com ReAct

O SmartDesk AI utiliza um agente construído com LangChain
e LangGraph, seguindo a abordagem ReAct
(Reasoning and Acting).

O agente interpreta a solicitação, seleciona ferramentas,
observa os resultados obtidos e determina se precisa
executar novas ações antes de apresentar a resposta final.

```mermaid
flowchart TD
    A[Solicitação] --> B[Agente de IA]
    B --> C{Necessita de ferramenta?}
    C -->|Sim| D[Selecionar ferramenta]
    D --> E[Executar ferramenta]
    E --> F[Observar resultado]
    F --> B
    C -->|Não| G[Resposta final]
```

### Tool Calling

As funcionalidades do sistema são disponibilizadas ao
agente por meio de ferramentas definidas com o
decorador `@tool` do LangChain.

| Ferramenta | Responsabilidade |
|---|---|
| classify_ticket_tool | Classificar chamados técnicos |
| search_knowledge_base_tool | Consultar documentação utilizando RAG |
| create_ticket_tool | Classificar e registrar chamados |
| get_ticket_tool | Consultar chamados por protocolo |

O modelo pode selecionar uma ou mais ferramentas
de acordo com a necessidade da solicitação.

## Persistência de chamados

O SQLite é utilizado para armazenar os chamados
registrados pelo agente.

Cada chamado possui um identificador único utilizado
como número de protocolo.

### Estrutura da tabela tickets

| Campo | Tipo |
|---|---|
| id | INTEGER |
| descricao | TEXT |
| categoria | TEXT |
| prioridade | TEXT |
| usuarios_afetados | INTEGER |
| resumo | TEXT |
| requer_atendimento_humano | INTEGER |
| status | TEXT |
| criado_em | DATETIME |

Os registros permanecem disponíveis mesmo após
o encerramento da aplicação.

## Memória conversacional

O agente utiliza o InMemorySaver do LangGraph para
armazenar o estado das conversas durante a execução.

Cada conversa possui um identificador único
(thread_id), permitindo separar os contextos
de diferentes sessões.

A memória permite:

- Recuperar informações apresentadas anteriormente.
- Interpretar confirmações do usuário.
- Manter o contexto técnico durante o atendimento.
- Recuperar protocolos mencionados na conversa.
- Evitar solicitações repetidas de informações.

A memória é temporária e permanece disponível
enquanto o processo da aplicação estiver ativo.

## Exemplo de atendimento

Exemplo ilustrativo de uma conversa com o agente:

**Cliente:**

Meu computador não está ligando.

**SmartDesk AI:**

Verifique o cabo de alimentação e a conexão com
a tomada. Deseja registrar um chamado de suporte?

**Cliente:**

Sim, pode registrar.

**Ferramenta executada:**

`create_ticket_tool`

**SmartDesk AI:**

Seu chamado foi registrado com sucesso.

- Protocolo: 1
- Categoria: Hardware
- Status: Aberto

**Cliente:**

Qual é o status dele?

**Ferramenta executada:**

`get_ticket_tool`

**SmartDesk AI:**

O chamado de protocolo 1 encontra-se aberto.

## Guardrails e boas práticas

O agente possui instruções de comportamento destinadas
a reduzir ações indevidas e respostas inconsistentes.

- Não inventar procedimentos técnicos.
- Não inventar números de protocolo.
- Não solicitar senhas ou credenciais confidenciais.
- Não prometer prazos sem confirmação.
- Solicitar autorização para registrar chamados.
- Evitar registros duplicados.
- Confirmar ações somente após o retorno das ferramentas.
- Reconhecer quando a documentação é insuficiente.
- Limitar a quantidade de etapas de execução do agente.
- Utilizar consultas SQL parametrizadas.
- Armazenar credenciais em variáveis de ambiente.
- Excluir bancos de dados locais e credenciais do Git.

As restrições de comportamento baseadas em prompts
não substituem controles determinísticos de segurança.

## Estrutura do projeto

```text
smartdesk-ai/
├── data/
│   ├── chroma_db/
│   ├── knowledge_base/
│   │   ├── autenticacao.txt
│   │   ├── hardware.txt
│   │   ├── internet.txt
│   │   ├── software.txt
│   │   └── telefonia.txt
│   └── smartdesk.db
├── src/
│   ├── agent.py
│   ├── classifier.py
│   ├── database.py
│   ├── document_loader.py
│   ├── embeddings.py
│   ├── llm.py
│   ├── prompts.py
│   ├── rag.py
│   ├── retriever.py
│   ├── schemas.py
│   ├── tools.py
│   └── vector_store.py
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

Os arquivos de banco de dados são gerados localmente
durante a execução e não são versionados.

### Responsabilidade dos módulos

| Arquivo | Responsabilidade |
|---|---|
| agent.py | Orquestração do agente e memória conversacional |
| classifier.py | Classificação de chamados |
| database.py | Persistência e consulta de chamados |
| document_loader.py | Carregamento e fragmentação de documentos |
| embeddings.py | Geração de embeddings |
| llm.py | Comunicação com a API do Gemini |
| prompts.py | Definição dos prompts |
| rag.py | Geração de respostas contextualizadas |
| retriever.py | Busca semântica |
| schemas.py | Validação e estruturação de dados |
| tools.py | Ferramentas disponíveis para o agente |
| vector_store.py | Indexação e armazenamento vetorial |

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

Crie um arquivo `.env` na raiz do projeto utilizando
o `.env.example` como referência.

```env
GEMINI_API_KEY=sua_chave_de_api
```

A chave pode ser obtida no Google AI Studio:

https://aistudio.google.com/apikey

### 6. Indexar a base de conhecimento

```bash
python src/vector_store.py
```

### 7. Inicializar o banco de dados

```bash
python src/database.py
```

### 8. Executar o agente

```bash
python src/agent.py
```

### Comandos disponíveis durante o atendimento

| Comando | Função |
|---|---|
| nova | Inicia uma nova conversa |
| sair | Encerra o atendimento |

### Executar módulos individualmente

```bash
python src/classifier.py
python src/retriever.py
python src/rag.py
python src/tools.py
```

## Testes e validações

Foram realizados testes manuais durante
o desenvolvimento do sistema.

### Seleção de ferramentas

- Classificação isolada de chamados.
- Consulta isolada à documentação.
- Utilização combinada de ferramentas.
- Conversas sem necessidade de ferramentas.
- Solicitações fora da base de conhecimento.

### Persistência de chamados

- Registro de novos chamados.
- Consulta de protocolos existentes.
- Consulta de protocolos inexistentes.
- Comportamento diante de solicitações sem autorização.
- Registro combinado com orientação técnica.

### Memória conversacional

- Recuperação do contexto anterior.
- Abertura de chamados utilizando informações anteriores.
- Recuperação de protocolos pelo contexto.
- Separação de sessões.
- Tratamento de entradas vazias.
- Encerramento do atendimento.

Os testes automatizados serão implementados
nas próximas etapas do projeto.

## Limitações atuais

- Base de conhecimento reduzida para demonstração.
- Dependência da disponibilidade da API do Gemini.
- Ausência de limite de relevância na busca semântica.
- Fontes recuperadas não necessariamente correspondem
  a todas as fontes efetivamente utilizadas pelo modelo.
- Memória conversacional temporária.
- Crescimento do histórico e do consumo de tokens.
- Ausência de autenticação e autorização de usuários.
- Prevenção de duplicidades baseada em instruções.
- Necessidade de controles determinísticos de segurança.
- Ausência de testes automatizados.

O sistema é um protótipo de portfólio e ainda
não está preparado para utilização em produção.

## Roadmap

| Etapa | Status |
|---|---|
| Configuração do ambiente e GitHub | Concluído |
| Integração com LLMs | Concluído |
| Prompt Engineering e Pydantic | Concluído |
| RAG, embeddings e ChromaDB | Concluído |
| Agente ReAct com LangChain | Concluído |
| API REST com FastAPI | Próxima etapa |
| Automação com n8n | Planejado |
| Interface com Streamlit | Planejado |
| Testes automatizados | Planejado |
| Documentação final | Planejado |

## Aprendizados

- Inteligência Artificial Generativa.
- Large Language Models (LLMs).
- Prompt Engineering.
- Retrieval-Augmented Generation (RAG).
- Embeddings e bancos de dados vetoriais.
- Busca semântica.
- Agentes de IA com abordagem ReAct.
- Tool Calling.
- LangChain e LangGraph.
- Memória conversacional.
- Persistência de dados com SQLite.
- Guardrails para agentes de IA.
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
