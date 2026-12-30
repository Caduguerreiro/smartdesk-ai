from embeddings import generate_embedding
from vector_store import get_collection


def search_documents(
    query: str,
    top_k: int = 3
) -> list[dict]:

    if not query.strip():
        raise ValueError("A consulta não pode estar vazia.")

    if top_k < 1:
        raise ValueError("top_k deve ser maior que zero.")

    collection = get_collection()

    if collection.count() == 0:
        raise ValueError("A base de conhecimento está vazia.")

    query_embedding = generate_embedding(
        query,
        task_type="RETRIEVAL_QUERY"
    )

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, collection.count()),
        include=[
            "documents",
            "metadatas",
            "distances"
        ]
    )

    documents = []

    for index, text in enumerate(results["documents"][0]):

        documents.append({
            "conteudo": text,
            "fonte": results["metadatas"][0][index]["source"],
            "distancia": results["distances"][0][index]
        })

    return documents


if __name__ == "__main__":

    query = input("Descreva o problema: ")

    try:

        documents = search_documents(query)

        print("\nDocumentos recuperados:")

        for index, document in enumerate(documents, start=1):

            print(f"\n--- Resultado {index} ---")
            print(f"Fonte: {document['fonte']}")
            print(f"Distância: {document['distancia']:.4f}")
            print(document["conteudo"])

    except ValueError as error:

        print(f"Erro: {error}")
