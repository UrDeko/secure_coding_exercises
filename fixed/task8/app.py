import logging
import tempfile
from pathlib import Path


def _log_path(filename: str) -> str:
    # Use the OS/per-user temporary directory instead of hardcoded /tmp or C:\tmp
    base = Path(tempfile.gettempdir())
    base.mkdir(parents=True, exist_ok=True)
    return str(base / filename)


logger = logging.getLogger("fixed8")
logger.setLevel(logging.INFO)

# Guard against adding duplicate handlers when tests reload the module
if not logger.handlers:
    handler = logging.FileHandler(_log_path("fixed8.log"), encoding="utf-8")
    handler.setLevel(logging.INFO)
    handler.setFormatter(
        logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s")
    )
    logger.addHandler(handler)


def process_login(username, password):
    # Never log plaintext passwords; mask sensitive credentials as ***
    logger.info("login attempt: username=%s password=%s", username, "***")
    return username == "alice" and password == "alicepass"