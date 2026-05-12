from services.openai_service import llm
from logging_config import logger

from prompts.prompts import (
    PLANNER_PROMPT
)


def planner_agent(query):

    response = llm.invoke(
        f"""
        {PLANNER_PROMPT}

        Query:
        {query}
        """
    )
    logger.info(
        "Planner agent executed"
    )

    return response.content