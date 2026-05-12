from services.openai_service import llm
from logging_config import logger
from prompts.prompts import (
    VALIDATION_PROMPT
)


def validation_agent(answer, context):

    response = llm.invoke(
        f"""
        {VALIDATION_PROMPT}

        Answer:
        {answer}

        Context:
        {context}
        """
    )
    logger.info(
        "Validation completed"
    )

    return response.content 