import streamlit as st
import os

import logging_config
from logging_config import logger

from utils.query_validator import (
    is_valid_query
)

from utils.query_classifier import (
    classify_query
)

from services.document_service import (
    extract_text
)

from utils.helper import (
    split_text
)

from services.chroma_service import (
    create_vector_store
)

from workflows.research_workflow import (
    app
)

# -----------------------------------
# UPLOAD FOLDER
# -----------------------------------

UPLOAD_FOLDER = "uploads"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)

# -----------------------------------
# STREAMLIT CONFIG
# -----------------------------------

st.set_page_config(
    page_title="AI Research Platform",
    layout="wide"
)

# -----------------------------------
# SESSION STATE
# -----------------------------------

if "processed_file" not in st.session_state:

    st.session_state.processed_file = None

# -----------------------------------
# TITLE
# -----------------------------------

st.title(
    "AI Research & Decision Intelligence Platform"
)

# -----------------------------------
# SIDEBAR
# -----------------------------------

st.sidebar.header(
    "Upload Documents"
)

uploaded_file = st.sidebar.file_uploader(
    "Upload PDF/DOCX/TXT"
)

# -----------------------------------
# FILE PROCESSING
# -----------------------------------

if uploaded_file:

    current_file_name = uploaded_file.name

    # -----------------------------------
    # PROCESS ONLY NEW FILE
    # -----------------------------------

    if (
        st.session_state.processed_file
        != current_file_name
    ):

        file_path = os.path.join(
            UPLOAD_FOLDER,
            uploaded_file.name
        )

        with open(file_path, "wb") as f:

            f.write(
                uploaded_file.getbuffer()
            )

        logger.info(
            "=" * 80
        )

        logger.info(
            f"NEW FILE UPLOADED: {uploaded_file.name}"
        )

        logger.info(
            "=" * 80
        )

        # -----------------------------
        # TEXT EXTRACTION
        # -----------------------------

        with st.spinner(
            "Extracting document..."
        ):

            text = extract_text(file_path)

            logger.info(
                "Document text extracted successfully"
            )

        # -----------------------------
        # CHUNKING
        # -----------------------------

        with st.spinner(
            "Chunking text..."
        ):

            chunks = split_text(text)

            logger.info(
                f"Chunking completed. Total chunks: {len(chunks)}"
            )

        # -----------------------------
        # VECTOR STORE
        # -----------------------------

        with st.spinner(
            "Creating vector embeddings..."
        ):

            collection_name = uploaded_file.name.replace(
                ".", "_"
            )

            create_vector_store(
                chunks,
                collection_name
            )

            logger.info(
                "Embeddings stored in ChromaDB"
            )

        # -----------------------------
        # SAVE PROCESSED FILE
        # -----------------------------

        st.session_state.processed_file = (
            current_file_name
        )

        st.sidebar.success(
            "Document processed successfully"
        )

    else:

        st.sidebar.info(
            f"Using existing processed file: {current_file_name}"
        )

# -----------------------------------
# QUERY INPUT
# -----------------------------------

query = st.text_area(
    "Enter Research Query",
    height=150
)

# -----------------------------------
# BUTTONS
# -----------------------------------

col1, col2 = st.columns(2)

with col1:

    run_button = st.button(
        "Run AI Research"
    )

with col2:

    stop_button = st.button(
        "Stop Execution"
    )

# -----------------------------------
# STOP EXECUTION
# -----------------------------------

if stop_button:

    logger.warning(
        "Workflow execution stopped by user"
    )

    st.warning(
        "Execution stopped."
    )

    st.stop()

# -----------------------------------
# RUN QUERY
# -----------------------------------

if run_button:

    if not query:

        logger.warning(
            "Empty query entered"
        )

        st.warning(
            "Please enter a query"
        )

        st.stop()

    if not is_valid_query(query):

        logger.warning(
            f"Invalid query entered: {query}"
        )

        st.error(
            "Please enter a meaningful query."
        )

        st.stop()

    response_type = classify_query(query)

    logger.info(
        "\n" + "=" * 80
    )

    logger.info(
        "NEW QUERY EXECUTION"
    )

    logger.info(
        "=" * 80
    )

    logger.info(
        f"NEW QUERY: {query}"
    )

    logger.info(
        f"Query classified as: {response_type}"
    )

    with st.spinner(
        "AI agents researching..."
    ):

        try:

            result = app.invoke(
                {
                    "query": query,
                    "response_type": response_type,
                    "collection_name": st.session_state.processed_file.replace(".", "_")
                }
            )

            logger.info(
                "LangGraph workflow executed successfully"
            )

        except Exception as e:

            logger.exception(
                f"Application error: {str(e)}"
            )

            st.error(str(e))

            st.stop()

    # -----------------------------------
    # RESEARCH OUTPUT
    # -----------------------------------

    if response_type == "research":

        st.subheader(
            "Research Plan"
        )

        st.write(
            result["plan"]
        )

        st.subheader(
            "Analysis"
        )

        st.write(
            result["analysis"]
        )

        st.subheader(
            "Validation"
        )

        st.write(
            result["validation"]
        )

        st.subheader(
            "Final Report"
        )

        st.write(
            result["report"]
        )

    # -----------------------------------
    # SIMPLE OUTPUT
    # -----------------------------------

    else:

        st.subheader(
            "Response"
        )

        st.write(
            result["report"]
        )

    logger.info(
        f"QUERY COMPLETED: {query}"
    )

    logger.info(
        "=" * 80
    )

    logger.info(
        "QUERY EXECUTION COMPLETED"
    )

    logger.info(
        "=" * 80 + "\n"
    )