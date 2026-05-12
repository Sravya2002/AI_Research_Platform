from services.openai_service import llm
from logging_config import logger
from prompts.prompts import (
    ANALYSIS_PROMPT
)


def analysis_agent(query, context):

    response = llm.invoke(
        f"""
        {ANALYSIS_PROMPT}

        Query:
        {query}

        Context:
        {context}
        """
    )
    logger.info(
        "Analysis agent completed"
    )

    return response.content