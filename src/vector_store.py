from pathlib import Path

import chromadb

from document_loader import load_documents, split_documents
from embeddings import generate_embedding


BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "chroma_db"

COLLECTION_NAME = "smartdesk_knowledge"

client = chromadb.PersistentClient(
    path=str(DB_PATH)
)


def get_collection():

    return client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=None,
        metadata={"hnsw:space": "cosine"}
    )


def index_documents():

    documents = load_documents()
    chunks = split_documents(documents)

    if not chunks:
        raise ValueError("Nenhum documento encontrado.")

    collection = get_collection()

    print(f"Documentos carregados: {len(documents)}")
    print(f"Chunks encontrados: {len(chunks)}")

    ids = []
    texts = []
    embeddings = []
    metadatas = []

    for index, chunk in enumerate(chunks, start=1):

        print(
            f"Gerando embedding {index}/{len(chunks)}"
            f" - {chunk.metadata['source']}"
        )

        embedding = generate_embedding(
            chunk.page_content,
            task_type="RETRIEVAL_DOCUMENT"
        )

        ids.append(f"chunk_{index}")
        texts.append(chunk.page_content)
        embeddings.append(embedding)
        metadatas.append(chunk.metadata)

    collection.upsert(
        ids=ids,
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas
    )

    # Remove registros antigos que não existem mais na base.
    existing_ids = collection.get()["ids"]
    obsolete_ids = list(set(existing_ids) - set(ids))

    if obsolete_ids:
        collection.delete(ids=obsolete_ids)

    print("\nIndexação concluída com sucesso!")
    print(f"Total de registros: {collection.count()}")
    print(f"Banco vetorial: {DB_PATH}")


if __name__ == "__main__":
    index_documents()
