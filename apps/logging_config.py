import logging
import os
import warnings

from datetime import datetime

# -----------------------------------
# LOG DIRECTORY
# -----------------------------------

LOG_DIR = "apps/logs"

os.makedirs(
    LOG_DIR,
    exist_ok=True
)

# -----------------------------------
# UNIQUE LOG FILE PER RUN
# -----------------------------------

timestamp = datetime.now().strftime(
    "%Y-%m-%d_%H-%M-%S"
)

LOG_FILE = os.path.join(
    LOG_DIR,
    f"{timestamp}.log"
)

# -----------------------------------
# REMOVE WARNINGS
# -----------------------------------

warnings.filterwarnings("ignore")

logging.captureWarnings(True)

# -----------------------------------
# ENV VARIABLES
# -----------------------------------

os.environ["TRANSFORMERS_VERBOSITY"] = "error"

os.environ["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1"

os.environ["TOKENIZERS_PARALLELISM"] = "false"

os.environ["HF_HUB_DISABLE_PROGRESS_BARS"] = "1"

os.environ["HF_HUB_VERBOSITY"] = "error"

os.environ["TRANSFORMERS_NO_ADVISORY_WARNINGS"] = "true"

os.environ["DISABLE_TQDM"] = "1"

# -----------------------------------
# REMOVE OLD HANDLERS
# IMPORTANT FOR STREAMLIT RERUNS
# -----------------------------------

for handler in logging.root.handlers[:]:

    logging.root.removeHandler(handler)

# -----------------------------------
# CONFIGURE LOGGING
# -----------------------------------

logging.basicConfig(
    level=logging.INFO,

    format=(
        "%(asctime)s | "
        "%(levelname)s | "
        "%(message)s"
    ),

    handlers=[

        logging.FileHandler(
            LOG_FILE,
            encoding="utf-8"
        ),

        logging.StreamHandler()
    ]
)

# -----------------------------------
# REDUCE THIRD-PARTY LOGS
# -----------------------------------

logging.getLogger(
    "transformers"
).setLevel(logging.CRITICAL)

logging.getLogger(
    "sentence_transformers"
).setLevel(logging.CRITICAL)

logging.getLogger(
    "huggingface_hub"
).setLevel(logging.CRITICAL)

logging.getLogger(
    "urllib3"
).setLevel(logging.CRITICAL)

logging.getLogger(
    "httpx"
).setLevel(logging.CRITICAL)

logging.getLogger(
    "httpcore"
).setLevel(logging.CRITICAL)

logging.getLogger(
    "chromadb"
).setLevel(logging.CRITICAL)

logging.getLogger(
    "langchain"
).setLevel(logging.CRITICAL)

# -----------------------------------
# CUSTOM LOGGER
# -----------------------------------

logger = logging.getLogger(
    "AIResearchPlatform"
)

logger.info(
    "=" * 80
)

logger.info(
    "NEW APPLICATION SESSION STARTED"
)

logger.info(
    f"LOG FILE: {LOG_FILE}"
)

logger.info(
    "=" * 80
)