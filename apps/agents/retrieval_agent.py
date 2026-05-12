from logging_config import logger

from services.chroma_service import (
    load_vector_store
)


def retrieval_agent(
    query,
    collection_name
):

    vector_store = load_vector_store(
        collection_name
    )

    docs = vector_store.similarity_search(
        query,
        k=5
    )

    context = "\n".join(
        [doc.page_content for doc in docs]
    )

    logger.info(
        "Retrieval agent fetched chunks"
    )

    return context