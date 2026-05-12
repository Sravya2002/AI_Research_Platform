import os

from docx import Document

import PyPDF2

from azure.ai.formrecognizer import (
    DocumentAnalysisClient
)

from azure.core.credentials import (
    AzureKeyCredential
)

from config import (
    AZURE_DOC_INTELLIGENCE_ENDPOINT,
    AZURE_DOC_INTELLIGENCE_KEY
)

from logging_config import logger

client = DocumentAnalysisClient(
    endpoint=AZURE_DOC_INTELLIGENCE_ENDPOINT,
    credential=AzureKeyCredential(
        AZURE_DOC_INTELLIGENCE_KEY
    )
)


def extract_text(file_path):

    file_extension = os.path.splitext(
        file_path
    )[1].lower()

    # -----------------------------------
    # TXT FILE
    # -----------------------------------

    if file_extension == ".txt":

        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as f:

            text = f.read()

        logger.info(
            "TXT document extracted successfully"
        )

        return text

    # -----------------------------------
    # DOCX FILE
    # -----------------------------------

    elif file_extension == ".docx":

        doc = Document(file_path)

        text = "\n".join(
            [
                para.text
                for para in doc.paragraphs
            ]
        )

        logger.info(
            "DOCX document extracted successfully"
        )

        return text

    # -----------------------------------
    # PDF FILE
    # -----------------------------------

    elif file_extension == ".pdf":

        text = ""

        try:

            pdf_reader = PyPDF2.PdfReader(
                file_path
            )

            for page in pdf_reader.pages:

                extracted = page.extract_text()

                if extracted:

                    text += extracted + "\n"

            if text.strip():

                logger.info(
                    "PDF extracted using PyPDF2"
                )

                return text

        except Exception as e:

            logger.warning(
                f"PyPDF2 failed: {str(e)}"
            )

        # -----------------------------------
        # FALLBACK TO AZURE OCR
        # -----------------------------------

        with open(file_path, "rb") as f:

            poller = client.begin_analyze_document(
                "prebuilt-document",
                document=f
            )

            result = poller.result()

        for page in result.pages:

            for line in page.lines:

                text += line.content + "\n"

        logger.info(
            "PDF extracted using Azure OCR"
        )

        return text

    # -----------------------------------
    # UNSUPPORTED FILE
    # -----------------------------------

    else:

        raise Exception(
            "Unsupported file format"
        )