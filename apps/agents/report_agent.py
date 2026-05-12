from services.openai_service import llm

from prompts.prompts import (
    REPORT_PROMPT
)

from logging_config import logger


def report_agent(content, response_type):

    # -----------------------------
    # SIMPLE RESPONSE
    # -----------------------------

    if response_type == "simple":

        prompt = f"""
        Answer the user query directly
        in 3-5 concise lines only.

        Content:
        {content}
        """

    # -----------------------------
    # SUMMARY RESPONSE
    # -----------------------------

    elif response_type == "summary":

        prompt = f"""
        Give a short summary in concise format.

        Content:
        {content}
        """

    # -----------------------------
    # DETAILED RESEARCH
    # -----------------------------

    else:

        prompt = f"""
        {REPORT_PROMPT}

        Generate:
        - Executive Summary
        - Key Findings
        - Risks
        - Conclusion

        Content:
        {content}
        """

    response = llm.invoke(prompt)

    logger.info(
        "Final response generated"
    )

    return response.content