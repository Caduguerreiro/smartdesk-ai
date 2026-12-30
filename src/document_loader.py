from pathlib import Path

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


BASE_DIR = Path(__file__).resolve().parent.parent
KNOWLEDGE_BASE = BASE_DIR / "data" / "knowledge_base"


def load_documents() -> list[Document]:

    documents = []

    for file in sorted(KNOWLEDGE_BASE.glob("*.txt")):

        content = file.read_text(encoding="utf-8")

        document = Document(
            page_content=content,
            metadata={"source": file.name}
        )

        documents.append(document)

    return documents


def split_documents(
    documents: list[Document]
) -> list[Document]:

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
        separators=["\n\n", "\n", " ", ""]
    )

    return splitter.split_documents(documents)


if __name__ == "__main__":

    documents = load_documents()
    chunks = split_documents(documents)

    print(f"Documentos carregados: {len(documents)}")
    print(f"Chunks gerados: {len(chunks)}")

    for index, chunk in enumerate(chunks, start=1):

        print(f"\n--- Chunk {index} ---")
        print(f"Fonte: {chunk.metadata['source']}")
        print(chunk.page_content)
