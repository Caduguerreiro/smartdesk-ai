# SmartDesk AI

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Gemini](https://img.shields.io/badge/Google-Gemini-4285F4)
![LangChain](https://img.shields.io/badge/LangChain-Framework-green)
![LangGraph](https://img.shields.io/badge/LangGraph-Agents-purple)
![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_Database-orange)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57)
![FastAPI](https://img.shields.io/badge/FastAPI-REST_API-009688)
![n8n](https://img.shields.io/badge/n8n-Workflow_Automation-EA4B71)
![Status](https://img.shields.io/badge/Status-Em_desenvolvimento-yellow)

## Sobre o projeto

O SmartDesk AI é um sistema inteligente de automação de atendimento e suporte técnico, desenvolvido utilizando Inteligência Artificial Generativa, Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), agentes inteligentes e automação de processos.

O sistema é capaz de interpretar solicitações de clientes, classificar chamados, consultar uma base de conhecimento, gerar respostas contextualizadas, registrar chamados, consultar protocolos e manter o contexto de uma conversa.

Além disso, disponibiliza uma API REST para integração com aplicações externas e utiliza a plataforma n8n para automatizar o processo de triagem e direcionamento de chamados.

O projeto simula um ambiente corporativo de suporte técnico, aplicando conceitos modernos de Inteligência Artificial, Engenharia de Software e integração de sistemas.

---

## Problema

Equipes de suporte técnico frequentemente precisam lidar com grandes volumes de solicitações, muitas delas repetitivas.

A classificação manual dos chamados, a identificação de prioridades e a busca por soluções podem aumentar o tempo de atendimento e comprometer a eficiência operacional.

O SmartDesk AI busca auxiliar nesse processo por meio da automação inteligente, oferecendo suporte à tomada de decisão e reduzindo atividades operacionais repetitivas.

---

## Objetivos

- Automatizar a triagem de chamados.
- Identificar categorias e níveis de prioridade.
- Identificar a quantidade de usuários afetados.
- Gerar respostas fundamentadas em uma base de conhecimento.
- Utilizar agentes inteligentes capazes de selecionar ferramentas.
- Manter o contexto das conversas.
- Registrar e consultar chamados.
- Integrar serviços por meio de APIs REST.
- Implementar mecanismos de autenticação e autorização.
- Automatizar processos utilizando n8n.
- Reduzir tarefas repetitivas no atendimento técnico.

---

## Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem principal |
| Google Gemini | Modelo de linguagem generativa |
| Google GenAI SDK | Comunicação com os modelos Gemini |
| LangChain | Desenvolvimento de agentes e ferramentas |
| LangGraph | Orquestração e gerenciamento do estado do agente |
| ChromaDB | Armazenamento e recuperação vetorial |
| Embeddings | Representação semântica dos documentos |
| Pydantic | Validação e estruturação de dados |
| SQLite | Persistência de chamados |
| FastAPI | Desenvolvimento da API REST |
| Uvicorn | Servidor ASGI |
| Swagger/OpenAPI | Documentação interativa da API |
| n8n | Automação e integração de processos |
| Webhooks | Recebimento de solicitações externas |
| Node.js e npm | Ambiente de execução do n8n |
| Python-dotenv | Gerenciamento de variáveis de ambiente |
| Git | Controle de versão |
| GitHub | Versionamento e documentação do projeto |

---

## Funcionalidades

- [x] Integração com modelos de linguagem Gemini.
- [x] Engenharia de prompts.
- [x] Classificação inteligente de chamados.
- [x] Respostas estruturadas com Pydantic.
- [x] Identificação de prioridades.
- [x] Identificação de usuários afetados.
- [x] Base de conhecimento técnico.
- [x] Processamento e fragmentação de documentos.
- [x] Geração de embeddings.
- [x] Armazenamento vetorial com ChromaDB.
- [x] Recuperação semântica de documentos.
- [x] Pipeline RAG.
- [x] Agente inteligente baseado no padrão ReAct.
- [x] Seleção dinâmica de ferramentas.
- [x] Registro de chamados.
- [x] Consulta de protocolos.
- [x] Persistência de dados com SQLite.
- [x] Memória conversacional.
- [x] API REST com FastAPI.
- [x] Documentação interativa com Swagger.
- [x] Autenticação por chave de API.
- [x] Controle de autorização.
- [x] Testes de permissões.
- [x] Integração com n8n.
- [x] Recebimento de solicitações via Webhook.
- [x] Validação de mensagens.
- [x] Roteamento automático por prioridade.
- [x] Tratamento de exceções.
- [ ] Interface visual com Streamlit.
- [ ] Ampliação dos testes automatizados.
- [ ] Deploy na nuvem.

---

## Arquitetura geral

```mermaid
flowchart TD
    A[Usuario ou aplicacao externa] --> B[API REST - FastAPI]
    A --> C[Webhook - n8n]

    C --> D[Validacao da mensagem]
    D --> B

    B --> E[Autenticacao e autorizacao]

    E --> F[Agente inteligente ReAct]
    E --> G[Classificador]
    E --> H[Pipeline RAG]

    F --> I[Memoria conversacional]
    F --> J[Ferramentas]

    J --> G
    J --> H
    J --> K[SQLite]

    G --> L[Google Gemini]

    H --> M[Embeddings]
    M --> N[ChromaDB]
    N --> O[Documentos recuperados]
    O --> L

    L --> P[Resposta estruturada]

    B --> Q[Resposta HTTP]
    Q --> R[Roteamento n8n]
```

---

## Classificação inteligente de chamados

O módulo de classificação utiliza um modelo de linguagem generativa para interpretar solicitações de suporte técnico e retornar informações estruturadas.

A classificação identifica:

- Categoria do problema.
- Nível de prioridade.
- Quantidade de usuários afetados.
- Resumo da solicitação.
- Necessidade de atendimento humano.

A estrutura da resposta é validada utilizando Pydantic.

### Exemplo de solicitação

```text
Cinco funcionários não conseguem realizar chamadas.
A internet funciona normalmente.
```

### Exemplo de resposta

```json
{
  "categoria": "Telefonia",
  "prioridade": "Alta",
  "usuarios_afetados": 5,
  "resumo": "Cinco funcionários não conseguem realizar chamadas, apesar de a internet funcionar normalmente.",
  "requer_atendimento_humano": true
}
```

### Níveis de prioridade

| Prioridade | Descrição |
|---|---|
| Crítica | Operações essenciais indisponíveis ou impacto generalizado |
| Alta | Problemas relevantes com impacto significativo |
| Média | Problemas que prejudicam parcialmente as atividades |
| Baixa | Solicitações de menor impacto operacional |

A classificação considera o contexto, a quantidade de usuários afetados e o impacto operacional informado.

---

## Engenharia de Prompts

O projeto utiliza prompts especializados para diferentes responsabilidades.

### Prompt de classificação

Responsável por orientar o modelo na interpretação dos chamados e na geração de respostas estruturadas.

### Prompt RAG

Responsável por orientar a geração de respostas fundamentadas nos documentos recuperados da base de conhecimento.

### Prompt do agente

Responsável por orientar o comportamento do agente, incluindo:

- Seleção de ferramentas.
- Interpretação das solicitações.
- Utilização do contexto conversacional.
- Respeito às regras de autorização.
- Identificação de informações insuficientes.
- Encaminhamento para atendimento humano.
- Redução de respostas sem fundamentação.

---

## Retrieval-Augmented Generation (RAG)

O SmartDesk AI utiliza a arquitetura RAG para fornecer respostas fundamentadas em uma base de conhecimento técnico.

Essa abordagem combina recuperação de informações com geração de linguagem natural, permitindo que o modelo utilize documentos relevantes como contexto.

### Base de conhecimento

A base de conhecimento contém documentos relacionados aos seguintes temas:

- Telefonia.
- Internet e conectividade.
- Hardware.
- Software.
- Autenticação.

Os documentos apresentam procedimentos técnicos, orientações e possíveis soluções para problemas recorrentes.

### Processamento dos documentos

Os documentos são carregados e divididos em fragmentos utilizando o RecursiveCharacterTextSplitter.

A fragmentação facilita a recuperação de informações relevantes e reduz a quantidade de contexto enviado ao modelo.

Configuração utilizada:

| Parâmetro | Valor |
|---|---|
| Chunk size | 500 caracteres |
| Chunk overlap | 50 caracteres |
| Dimensão dos embeddings | 768 |
| Métrica de similaridade | Cosseno |

### Embeddings

Os fragmentos são convertidos em representações vetoriais utilizando um modelo de embeddings do Google Gemini.

Modelo utilizado:

```text
gemini-embedding-001
```

Os vetores permitem realizar buscas por similaridade semântica, considerando o significado das solicitações.

### Banco de dados vetorial

O ChromaDB é utilizado para armazenar os embeddings e os metadados dos documentos.

A coleção vetorial é persistida localmente, permitindo reutilizar os documentos indexados.

### Pipeline RAG

```mermaid
flowchart TD
    A[Documentos tecnicos] --> B[Carregamento]
    B --> C[Fragmentacao]
    C --> D[Geracao de embeddings]
    D --> E[ChromaDB]

    F[Pergunta do usuario] --> G[Embedding da pergunta]
    G --> H[Busca semantica]

    E --> H

    H --> I[Documentos relevantes]
    I --> J[Construcao do contexto]
    J --> K[Google Gemini]
    K --> L[Resposta fundamentada]
```

### Exemplo de utilização

Solicitação:

```text
Cinco funcionários não conseguem realizar chamadas.
A internet funciona normalmente. O que podemos verificar?
```

O sistema recupera documentos relacionados à telefonia e utiliza os procedimentos encontrados para gerar orientações técnicas.

As respostas podem incluir:

- Verificação do registro SIP.
- Verificação da situação do número.
- Reinicialização do aplicativo.
- Realização de chamadas de teste.
- Encaminhamento para atendimento especializado.

O sistema considera as verificações já realizadas pelo usuário, evitando recomendar procedimentos desnecessários.

---

## Agente inteligente ReAct

O SmartDesk AI utiliza um agente inteligente desenvolvido com LangChain e LangGraph.

A abordagem ReAct combina a interpretação das solicitações com a execução de ferramentas, permitindo que o agente selecione ações de acordo com a necessidade do usuário.

O agente pode utilizar uma ferramenta, combinar diferentes ferramentas ou responder diretamente quando nenhuma ferramenta for necessária.

### Ferramentas disponíveis

| Ferramenta | Responsabilidade |
|---|---|
| Classificação | Interpretar e classificar chamados |
| Consulta à base de conhecimento | Recuperar informações técnicas utilizando RAG |
| Registro de chamados | Persistir solicitações no SQLite |
| Consulta de chamados | Recuperar informações de protocolos registrados |

### Fluxo de execução

```mermaid
flowchart TD
    A[Mensagem do usuario] --> B[Agente inteligente]
    B --> C{Necessita de ferramenta?}

    C -->|Nao| D[Resposta direta]
    C -->|Sim| E[Selecao de ferramenta]

    E --> F[Classificacao]
    E --> G[Consulta RAG]
    E --> H[Registro autorizado]
    E --> I[Consulta de protocolo]

    F --> J[Resultado da ferramenta]
    G --> J
    H --> J
    I --> J

    J --> B
    D --> K[Resposta final]
```

### Exemplos de comportamento

| Solicitação | Comportamento esperado |
|---|---|
| Olá, tudo bem? | Resposta direta |
| Classifique este chamado | Utilização do classificador |
| Como resolver um problema de telefonia? | Consulta à base de conhecimento |
| Classifique o problema e sugira uma solução | Combinação de ferramentas |
| Registre um chamado | Verificação de autorização |
| Consulte o protocolo informado | Consulta ao banco de dados |

---

## Memória conversacional

O agente possui memória conversacional para manter o contexto das interações.

Cada conversa é identificada por um `thread_id`, permitindo associar mensagens à mesma sessão.

A memória é gerenciada por meio do mecanismo de checkpoint do LangGraph, utilizando InMemorySaver.

### Exemplo

Usuário:

```text
Cinco funcionários não conseguem realizar chamadas.
```

Agente:

```text
O problema foi identificado como uma solicitação de telefonia.
```

Usuário:

```text
Quantos funcionários estão sendo afetados?
```

Agente:

```text
Cinco funcionários estão sendo afetados pelo problema.
```

A memória permite responder considerando informações apresentadas anteriormente.

Na implementação atual, a memória é mantida durante a execução da aplicação e não é persistida após a reinicialização do processo.

---

## Persistência de chamados

O SQLite é utilizado para armazenar os chamados registrados pelo sistema.

Cada chamado possui um identificador único que funciona como protocolo de atendimento.

### Estrutura dos chamados

| Campo | Descrição |
|---|---|
| id | Identificador do chamado |
| descricao | Solicitação original |
| categoria | Categoria identificada |
| prioridade | Prioridade identificada |
| usuarios_afetados | Quantidade de usuários afetados |
| resumo | Resumo da solicitação |
| requer_atendimento_humano | Necessidade de atendimento especializado |
| status | Situação do chamado |
| criado_em | Data e horário de criação |

### Operações disponíveis

- Inicialização do banco de dados.
- Registro de chamados.
- Listagem de chamados.
- Consulta individual por protocolo.

O arquivo do banco de dados é criado localmente:

```text
data/smartdesk.db
```

Os dados locais não são disponibilizados no repositório.

---

## API REST

O projeto disponibiliza uma API REST desenvolvida com FastAPI.

A API permite que aplicações externas utilizem as funcionalidades do SmartDesk AI sem depender diretamente dos módulos Python.

### Endpoints

| Método | Endpoint | Descrição |
|---|---|---|
| GET | / | Informações da aplicação |
| GET | /health | Verificação de disponibilidade |
| POST | /chat | Interação com o agente inteligente |
| POST | /classify | Classificação de chamados |
| POST | /rag | Consulta à base de conhecimento |
| GET | /tickets | Listagem de chamados |
| GET | /tickets/{id} | Consulta de chamado por protocolo |

### Documentação interativa

A documentação da API é disponibilizada automaticamente por meio do Swagger/OpenAPI.

Após iniciar a aplicação, acesse:

```text
http://127.0.0.1:8000/docs
```

A documentação permite visualizar os endpoints, consultar os modelos de dados, configurar a autenticação e realizar requisições.

### Exemplo de classificação

```http
POST /classify
Content-Type: application/json
```

Corpo da requisição:

```json
{
  "message": "Cinco funcionarios nao conseguem realizar chamadas."
}
```

### Exemplo de interação com o agente

```http
POST /chat
Content-Type: application/json
```

Corpo da requisição:

```json
{
  "message": "Cinco funcionarios nao conseguem realizar chamadas.",
  "thread_id": "3fa85f64-5717-4562-b3fc-2c963f66afa6"
}
```

O identificador da conversa deve ser reutilizado nas próximas interações da mesma sessão.

### Exemplo de resposta

```json
{
  "thread_id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
  "resposta": "O problema foi identificado como uma solicitacao de telefonia.",
  "ferramentas_executadas": [
    "classify_ticket_tool"
  ]
}
```

Os exemplos são ilustrativos. As respostas podem variar de acordo com o contexto e o comportamento do modelo.

---

## Autenticação e autorização

O SmartDesk AI possui mecanismos de segurança para controlar o acesso às funcionalidades da aplicação.

### Autenticação

A autenticação da API utiliza uma chave configurada por meio de variável de ambiente.

```text
SMARTDESK_API_KEY
```

A chave deve ser enviada no cabeçalho HTTP definido no módulo de segurança da aplicação.

O Swagger disponibiliza a opção Authorize para configurar a autenticação durante os testes.

### Autorização

A autorização controla a execução de operações que podem modificar os dados do sistema.

O projeto possui uma camada de permissões para auxiliar no controle das ferramentas disponíveis ao agente.

Operações de escrita, como o registro de chamados, devem respeitar as regras de autorização implementadas.

### Boas práticas implementadas

- Separação das credenciais do código-fonte.
- Utilização de variáveis de ambiente.
- Validação dos dados recebidos.
- Controle de acesso à API.
- Controle de autorização das ferramentas.
- Consultas SQL parametrizadas.
- Tratamento de exceções.
- Respostas de erro estruturadas.
- Exclusão de arquivos sensíveis do versionamento.

A implementação atual representa uma camada inicial de segurança e não substitui os mecanismos necessários em um ambiente de produção.

---

## Automação de processos com n8n

O SmartDesk AI possui uma integração com a plataforma n8n para automatizar o processo de triagem e direcionamento de chamados de suporte técnico.

A automação utiliza a API REST desenvolvida com FastAPI para realizar a classificação inteligente das solicitações.

Essa integração permite conectar o sistema a diferentes aplicações e serviços externos.

### Workflow de triagem de chamados

![Workflow n8n](docs/images/workflow-n8n.png)

### Funcionalidades da automação

- Recebimento de solicitações via Webhook.
- Validação das mensagens recebidas.
- Comunicação autenticada com a API REST.
- Classificação inteligente utilizando IA generativa.
- Roteamento automático por prioridade.
- Definição do direcionamento de atendimento.
- Retorno de respostas estruturadas em JSON.
- Tratamento de mensagens inválidas.
- Tratamento de indisponibilidade da API.
- Tratamento de prioridades inesperadas.

### Arquitetura do workflow

```mermaid
flowchart TD
    A[Webhook] --> B{Mensagem valida?}

    B -->|Nao| C[Resposta de Erro - HTTP 400]
    B -->|Sim| D[HTTP Request - FastAPI]

    D -->|Erro| E[Erro na API - HTTP 502]
    D -->|Sucesso| F{Switch - Prioridade}

    F -->|Critica| G[Atendimento Critico]
    F -->|Alta| H[Atendimento Alta]
    F -->|Media| I[Atendimento Media]
    F -->|Baixa| J[Atendimento Baixa]
    F -->|Fallback| K[Prioridade Invalida - HTTP 502]

    G --> L[Resposta de Sucesso - HTTP 200]
    H --> L
    I --> L
    J --> L
```

### Nós utilizados

| Nó | Responsabilidade |
|---|---|
| Webhook | Receber solicitações externas |
| IF | Validar a mensagem recebida |
| HTTP Request | Consultar a API REST |
| Switch | Direcionar chamados por prioridade |
| Edit Fields | Estruturar os dados de atendimento |
| Respond to Webhook | Retornar respostas HTTP |

### Recebimento das solicitações

O workflow inicia por meio de um Webhook configurado para receber requisições HTTP POST.

Caminho configurado:

```text
smartdesk-ticket
```

A mensagem recebida é encaminhada para o nó IF, responsável por verificar se o campo `message` contém um texto válido e não vazio.

Solicitações inválidas são direcionadas para uma resposta HTTP 400.

### Integração com a API

Após a validação, o nó HTTP Request envia a solicitação para o endpoint de classificação do SmartDesk AI.

```text
POST http://127.0.0.1:8000/classify
```

A comunicação utiliza uma credencial Header Auth configurada no n8n.

O conteúdo da mensagem é recuperado dinamicamente por meio da expressão:

```javascript
{{ $json.body.message.trim() }}
```

A API retorna a classificação estruturada, que é encaminhada para o nó Switch.

### Roteamento automático

O Switch analisa o campo `prioridade` retornado pela API e direciona o chamado para o fluxo correspondente.

| Prioridade | Direcionamento |
|---|---|
| Crítica | Atendimento Crítico |
| Alta | Atendimento Alta |
| Média | Atendimento Média |
| Baixa | Atendimento Baixa |
| Desconhecida | Prioridade Inválida |

Cada fluxo organiza as informações relacionadas ao direcionamento do atendimento.

Os quatro caminhos válidos convergem para um único nó de resposta de sucesso.

### Tratamento de exceções

A automação possui mecanismos para tratar diferentes cenários de falha.

| Código HTTP | Descrição |
|---|---|
| 200 | Classificação realizada com sucesso |
| 400 | Mensagem inválida ou vazia |
| 502 | Falha na comunicação ou processamento da API |
| 502 | Prioridade retornada não reconhecida |

#### Mensagem inválida

```json
{
  "sucesso": false,
  "erro": "Mensagem invalida.",
  "detalhes": "O campo message deve ser um texto nao vazio."
}
```

#### Falha na API

```json
{
  "sucesso": false,
  "erro": "Falha no processamento do chamado.",
  "detalhes": "Nao foi possivel concluir a classificacao."
}
```

#### Prioridade inesperada

```json
{
  "sucesso": false,
  "erro": "Prioridade invalida.",
  "detalhes": "A classificacao retornou uma prioridade nao reconhecida."
}
```

### Importação do workflow

O arquivo de configuração da automação está disponível em:

```text
workflows/smartdesk-triagem.json
```

O arquivo permite importar a estrutura do workflow para outra instalação do n8n.

As credenciais devem ser configuradas novamente no ambiente de destino.

### Limitações da automação

Na versão atual, o workflow realiza a classificação, a triagem e a definição do direcionamento dos chamados.

O encaminhamento representa um direcionamento lógico dentro da automação.

O envio de notificações reais para equipes de suporte, a integração com plataformas externas de atendimento e a criação automática de chamados pelo workflow poderão ser implementados futuramente.

---

## Estrutura do projeto

```text
smartdesk-ai/
│
├── data/
│   ├── knowledge_base/
│   │   ├── autenticacao.txt
│   │   ├── hardware.txt
│   │   ├── internet.txt
│   │   ├── software.txt
│   │   └── telefonia.txt
│   │
│   ├── chroma_db/
│   └── smartdesk.db
│
├── docs/
│   └── images/
│       └── workflow-n8n.png
│
├── src/
│   ├── agent.py
│   ├── api.py
│   ├── api_schemas.py
│   ├── classifier.py
│   ├── database.py
│   ├── document_loader.py
│   ├── embeddings.py
│   ├── llm.py
│   ├── permissions.py
│   ├── prompts.py
│   ├── rag.py
│   ├── retriever.py
│   ├── schemas.py
│   ├── security.py
│   ├── tools.py
│   └── vector_store.py
│
├── tests/
│   └── test_permissions.py
│
├── workflows/
│   └── smartdesk-triagem.json
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

Os diretórios e arquivos de persistência local, como `chroma_db` e `smartdesk.db`, são gerados durante a execução e não precisam estar presentes no repositório.

### Responsabilidade dos módulos

| Arquivo | Responsabilidade |
|---|---|
| agent.py | Configuração e execução do agente |
| api.py | Endpoints da API REST |
| api_schemas.py | Modelos de requisição e resposta |
| classifier.py | Classificação inteligente |
| database.py | Persistência de chamados |
| document_loader.py | Carregamento e fragmentação de documentos |
| embeddings.py | Geração de embeddings |
| llm.py | Comunicação com o modelo generativo |
| permissions.py | Controle de permissões |
| prompts.py | Prompts especializados |
| rag.py | Pipeline RAG |
| retriever.py | Recuperação semântica |
| schemas.py | Estruturas de dados |
| security.py | Autenticação da API |
| tools.py | Ferramentas utilizadas pelo agente |
| vector_store.py | Gerenciamento do banco vetorial |

---

## Instalação e configuração

### Pré-requisitos

- Python 3.12.
- Git.
- Chave de API do Google Gemini.
- Node.js e npm compatíveis com a versão do n8n.
- n8n para execução da automação.

### 1. Clonar o repositório

```bash
git clone https://github.com/Caduguerreiro/smartdesk-ai.git
```

```bash
cd smartdesk-ai
```

### 2. Criar o ambiente virtual

```bash
python -m venv .venv
```

### 3. Ativar o ambiente virtual

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Caso o PowerShell bloqueie a execução do script:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Em seguida:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux ou macOS:

```bash
source .venv/bin/activate
```

### 4. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 5. Configurar as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto utilizando o arquivo `.env.example` como referência.

```env
GEMINI_API_KEY=sua_chave_gemini
GEMINI_MODEL=gemini-3.5-flash-lite
GEMINI_EMBEDDING_MODEL=gemini-embedding-001
SMARTDESK_API_KEY=sua_chave_smartdesk
```

A chave do Google Gemini pode ser obtida no Google AI Studio:

https://aistudio.google.com/

Os modelos configurados devem estar disponíveis para a conta utilizada.

Para gerar uma chave aleatória para a API do SmartDesk AI:

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Adicione a chave gerada ao arquivo `.env`.

Nunca disponibilize o arquivo `.env` no GitHub.

### 6. Inicializar o banco vetorial

```bash
python src/vector_store.py
```

Esse comando realiza a indexação dos documentos da base de conhecimento.

### 7. Inicializar o banco de chamados

```bash
python src/database.py
```

---

## Executando o projeto

### Classificador de chamados

```bash
python src/classifier.py
```

### Recuperação de documentos

```bash
python src/retriever.py
```

### Pipeline RAG

```bash
python src/rag.py
```

### Agente inteligente

```bash
python src/agent.py
```

### API REST

Na raiz do projeto, execute:

```bash
python -m uvicorn api:app --app-dir src --host 127.0.0.1 --port 8000 --reload
```

A API estará disponível em:

```text
http://127.0.0.1:8000
```

Documentação Swagger:

```text
http://127.0.0.1:8000/docs
```

O parâmetro `--reload` é utilizado para facilitar o desenvolvimento local.

---

## Executando a automação com n8n

### 1. Verificar o Node.js e o npm

```bash
node -v
```

```bash
npm -v
```

### 2. Instalar o n8n

```bash
npm install -g n8n
```

### 3. Iniciar o n8n

```bash
n8n start
```

Acesse:

```text
http://localhost:5678
```

Na primeira execução, configure a conta de administrador local.

### 4. Importar o workflow

Na interface do n8n, crie ou importe um workflow utilizando o arquivo:

```text
workflows/smartdesk-triagem.json
```

### 5. Configurar a autenticação

No nó HTTP Request:

- Authentication: Generic Credential Type.
- Generic Auth Type: Header Auth.
- Header Auth: credencial configurada localmente.

Utilize o nome do cabeçalho definido em `src/security.py` e o valor da variável `SMARTDESK_API_KEY`.

### 6. Iniciar a API FastAPI

Em outro terminal, com o ambiente virtual ativado:

```bash
python -m uvicorn api:app --app-dir src --host 127.0.0.1 --port 8000 --reload
```

O n8n e o FastAPI devem permanecer em execução durante os testes de integração.

### 7. Executar o workflow

Na interface do n8n, clique em Execute para disponibilizar temporariamente o Webhook de teste.

Endpoint:

```text
POST http://localhost:5678/webhook-test/smartdesk-ticket
```

### 8. Enviar uma solicitação

Exemplo utilizando PowerShell:

```powershell
Invoke-RestMethod `
  -Uri "http://localhost:5678/webhook-test/smartdesk-ticket" `
  -Method Post `
  -ContentType "application/json" `
  -Body '{"message":"Cinco funcionarios nao conseguem realizar chamadas. A internet funciona normalmente."}'
```

O workflow deverá validar a mensagem, consultar a API, identificar a prioridade, direcionar o atendimento e retornar a resposta estruturada.

No modo de teste, é necessário executar novamente o workflow antes de cada requisição.

### Webhook de produção

Após publicar o workflow, o endpoint de produção normalmente utiliza o seguinte caminho:

```text
http://localhost:5678/webhook/smartdesk-ticket
```

Antes de disponibilizar esse endpoint externamente, é necessário configurar autenticação, proteção de acesso e outras medidas de segurança.

---

## Testes e validação

Durante o desenvolvimento, foram realizados testes manuais e automatizados para verificar o funcionamento dos componentes.

### Classificação inteligente

- [x] Identificação da categoria.
- [x] Identificação da prioridade.
- [x] Identificação de usuários afetados.
- [x] Geração de resumo.
- [x] Identificação da necessidade de atendimento humano.
- [x] Validação da estrutura da resposta.

### Pipeline RAG

- [x] Carregamento de documentos.
- [x] Fragmentação dos documentos.
- [x] Geração de embeddings.
- [x] Indexação vetorial.
- [x] Recuperação semântica.
- [x] Geração de respostas contextualizadas.
- [x] Tratamento de informações insuficientes.

### Agente inteligente

- [x] Resposta sem utilização de ferramentas.
- [x] Utilização isolada do classificador.
- [x] Utilização isolada do RAG.
- [x] Combinação de ferramentas.
- [x] Registro de chamados.
- [x] Consulta de protocolos.
- [x] Memória conversacional.
- [x] Controle de permissões.

### API REST

- [x] Disponibilidade da aplicação.
- [x] Classificação de chamados.
- [x] Consulta à base de conhecimento.
- [x] Comunicação com o agente.
- [x] Listagem de chamados.
- [x] Consulta de protocolos.
- [x] Autenticação.
- [x] Tratamento de requisições inválidas.

### Automação n8n

| Cenário | Resultado esperado | Status |
|---|---|---|
| Chamado crítico | Direcionamento crítico | Validado |
| Chamado de prioridade alta | Direcionamento de prioridade alta | Validado |
| Chamado de prioridade média | Direcionamento de prioridade média | Validado |
| Chamado de prioridade baixa | Direcionamento de prioridade baixa | Validado |
| Mensagem válida | HTTP 200 | Validado |
| Mensagem vazia | HTTP 400 | Validado |
| API indisponível | HTTP 502 | Validado |
| Prioridade inesperada | HTTP 502 | Validado |

O cenário de prioridade inesperada foi validado utilizando dados simulados no n8n, sem modificar o classificador Python.

### Testes automatizados

O diretório `tests` contém testes relacionados ao controle de permissões.

A ampliação da cobertura automatizada dos demais componentes faz parte das próximas etapas do projeto.

---

## Segurança

O projeto adota práticas iniciais de segurança para reduzir riscos relacionados ao acesso indevido, exposição de credenciais e execução de operações não autorizadas.

Entre as medidas implementadas estão:

- Autenticação por chave de API.
- Controle de autorização.
- Validação de entradas.
- Validação de respostas estruturadas.
- Separação entre configuração e código-fonte.
- Consultas SQL parametrizadas.
- Tratamento de exceções.
- Orientações de segurança nos prompts.
- Exclusão de credenciais e bancos locais do Git.
- Utilização do gerenciamento de credenciais do n8n.

As chaves de API devem ser armazenadas exclusivamente em ambientes apropriados e substituídas caso sejam expostas.

Os prompts auxiliam no controle do comportamento do modelo, mas não representam, isoladamente, uma barreira de segurança.

---

## Limitações atuais

- A base de conhecimento possui um conjunto inicial de documentos.
- As respostas dependem da qualidade dos documentos recuperados.
- Modelos generativos podem apresentar respostas inconsistentes.
- A classificação automática pode necessitar de revisão humana.
- As fontes recuperadas não representam necessariamente todas as fontes efetivamente utilizadas na resposta.
- A memória conversacional não possui persistência após a reinicialização.
- O SQLite é utilizado como banco de dados local.
- A integração depende da disponibilidade dos serviços Gemini.
- O workflow n8n ainda não envia notificações reais para equipes externas.
- O Webhook de desenvolvimento não possui autenticação própria.
- A cobertura de testes automatizados ainda está em expansão.
- O projeto ainda não foi disponibilizado em ambiente de produção.

---

## Diferenciais do projeto

O SmartDesk AI reúne diferentes conceitos e tecnologias em uma única solução de automação inteligente.

- Inteligência Artificial Generativa aplicada a problemas reais.
- Engenharia de prompts.
- Respostas estruturadas.
- Recuperação semântica de informações.
- Arquitetura RAG.
- Agentes inteligentes ReAct.
- Seleção dinâmica de ferramentas.
- Memória conversacional.
- Persistência de dados.
- Desenvolvimento de APIs REST.
- Autenticação e autorização.
- Integração entre sistemas.
- Automação de processos com n8n.
- Tratamento de exceções.
- Versionamento e documentação.

---

## Roadmap

### Etapa 1 - Estruturação do projeto

- [x] Configuração do ambiente Python.
- [x] Criação do repositório Git.
- [x] Organização dos módulos.

### Etapa 2 - Inteligência Artificial Generativa

- [x] Integração com Google Gemini.
- [x] Engenharia de prompts.
- [x] Comunicação com o modelo de linguagem.

### Etapa 3 - Classificação inteligente

- [x] Classificação de chamados.
- [x] Identificação de prioridades.
- [x] Validação de respostas com Pydantic.

### Etapa 4 - RAG

- [x] Base de conhecimento.
- [x] Processamento de documentos.
- [x] Geração de embeddings.
- [x] ChromaDB.
- [x] Recuperação semântica.
- [x] Geração de respostas contextualizadas.

### Etapa 5 - Agente inteligente

- [x] Agente ReAct.
- [x] Desenvolvimento de ferramentas.
- [x] Seleção dinâmica de ferramentas.
- [x] Persistência de chamados.
- [x] Consulta de protocolos.
- [x] Memória conversacional.

### Etapa 6 - API REST e segurança

- [x] Desenvolvimento com FastAPI.
- [x] Documentação Swagger.
- [x] Autenticação.
- [x] Controle de autorização.
- [x] Testes de permissões.

### Etapa 7 - Automação com n8n

- [x] Configuração do n8n.
- [x] Criação do Webhook.
- [x] Validação de solicitações.
- [x] Integração com a API REST.
- [x] Roteamento por prioridade.
- [x] Direcionamento de atendimento.
- [x] Respostas HTTP.
- [x] Tratamento de falhas da API.
- [x] Tratamento de prioridades inesperadas.
- [x] Testes de integração.
- [x] Exportação do workflow.
- [x] Documentação da automação.

### Etapa 8 - Interface visual

- [ ] Desenvolvimento com Streamlit.
- [ ] Interface de chat.
- [ ] Gestão de chamados.
- [ ] Consulta de protocolos.
- [ ] Dashboard de indicadores.
- [ ] Integração visual com o workflow n8n.

### Etapa 9 - Qualidade de software

- [ ] Ampliação dos testes unitários.
- [ ] Testes automatizados de integração.
- [ ] Avaliação das respostas geradas.
- [ ] Melhorias de segurança.
- [ ] Refatoração e otimização.

### Etapa 10 - Deploy e apresentação

- [ ] Configuração do ambiente de produção.
- [ ] Deploy da aplicação.
- [ ] Monitoramento.
- [ ] Demonstração em vídeo.
- [ ] Apresentação do projeto no LinkedIn.

---

## Conhecimentos aplicados

O desenvolvimento deste projeto envolve conhecimentos relacionados a:

- Programação em Python.
- Inteligência Artificial Generativa.
- Large Language Models.
- Prompt Engineering.
- Retrieval-Augmented Generation.
- Embeddings.
- Bancos de dados vetoriais.
- Agentes inteligentes.
- ReAct.
- LangChain e LangGraph.
- Bancos de dados relacionais.
- APIs REST.
- Integração de sistemas.
- Automação de processos.
- Webhooks.
- Autenticação e autorização.
- Tratamento de exceções.
- Testes de software.
- Engenharia de Software.
- Git e GitHub.

---

## Autor

**Carlos Eduardo Guerreiro Coelho**

Estudante de Sistemas de Informação, com interesse em Inteligência Artificial, automação de processos, agentes inteligentes, análise de dados e desenvolvimento de software.

GitHub: https://github.com/Caduguerreiro

---

## Status do projeto

Em desenvolvimento.

Projeto pessoal desenvolvido para aplicação prática de conceitos de Inteligência Artificial Generativa, agentes inteligentes, desenvolvimento de APIs, segurança de aplicações e automação de processos.
