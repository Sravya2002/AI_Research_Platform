from langchain_chroma import (
    Chroma
)

from services.embedding_service import (
    embeddings
)

from logging_config import logger

CHROMA_PATH = "chroma_db"


def create_vector_store(
    chunks,
    collection_name="default_collection"
):

    vector_store = Chroma.from_texts(
        texts=chunks,
        embedding=embeddings,
        persist_directory=CHROMA_PATH,
        collection_name=collection_name
    )

    logger.info(
        f"ChromaDB vector store created for collection: {collection_name}"
    )

    return vector_store


def load_vector_store(
    collection_name="default_collection"
):

    logger.info(
        f"Loading ChromaDB collection: {collection_name}"
    )

    return Chroma(
        persist_directory=CHROMA_PATH,
        embedding_function=embeddings,
        collection_name=collection_name
    )