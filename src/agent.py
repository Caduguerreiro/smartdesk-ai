import os
import uuid

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.errors import GraphRecursionError

from prompts import AGENT_PROMPT
from tools import TOOLS


load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Chave da API do Gemini não encontrada.")


model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=api_key,
    temperature=0
)


memory = InMemorySaver()


agent = create_agent(
    model=model,
    tools=TOOLS,
    system_prompt=AGENT_PROMPT,
    checkpointer=memory
)


def run_agent(message: str, thread_id: str) -> dict:

    if not message.strip():
        raise ValueError("A mensagem não pode estar vazia.")

    if not thread_id.strip():
        raise ValueError("O identificador da conversa é obrigatório.")

    config = {
        "configurable": {
            "thread_id": thread_id
        },
        "recursion_limit": 15
    }

    previous_state = agent.get_state(config)

    previous_messages = len(
        previous_state.values.get("messages", [])
    )

    result = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": message
                }
            ]
        },
        config=config
    )

    new_messages = result["messages"][previous_messages:]

    executed_tools = [
        item.name
        for item in new_messages
        if item.type == "tool"
    ]

    return {
        "thread_id": thread_id,
        "resposta": result["messages"][-1].text,
        "ferramentas_executadas": executed_tools
    }


if __name__ == "__main__":

    thread_id = str(uuid.uuid4())

    print("=" * 50)
    print("SmartDesk AI - Agente Inteligente")
    print("=" * 50)

    print(f"\nSessão: {thread_id}")
    print("Digite 'sair' para encerrar.")
    print("Digite 'nova' para iniciar outra conversa.")

    while True:

        try:

            message = input("\nVocê: ").strip()

            if message.lower() == "sair":
                print("\nAtendimento encerrado.")
                break

            if message.lower() == "nova":
                thread_id = str(uuid.uuid4())
                print("\nNova conversa iniciada.")
                continue

            if not message:
                print("Digite uma solicitação válida.")
                continue

            result = run_agent(
                message,
                thread_id
            )

            print("\nFerramentas executadas:")

            if result["ferramentas_executadas"]:

                for name in result["ferramentas_executadas"]:
                    print(f"- {name}")

            else:
                print("- Nenhuma ferramenta")

            print("\nSmartDesk AI:")
            print(result["resposta"])

        except ValueError as error:

            print(f"\nEntrada inválida: {error}")

        except GraphRecursionError:

            print("\nO agente atingiu o limite de execução.")
            print("Inicie uma nova conversa ou reformule a solicitação.")

        except KeyboardInterrupt:

            print("\nAtendimento encerrado.")
            break

        except Exception as error:

            print(
                "\nNão foi possível processar a solicitação."
            )

            print(f"Tipo do erro: {type(error).__name__}")
