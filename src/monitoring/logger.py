import logging
from pathlib import Path


# Find the project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Create the logs directory
LOG_DIR = PROJECT_ROOT / "logs"
LOG_DIR.mkdir(exist_ok=True)

# Define the log file location
LOG_FILE = LOG_DIR / "itops360.log"


def setup_logger():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler(LOG_FILE),
            logging.StreamHandler()
        ]
    )

    return logging.getLogger("ITOps360")
