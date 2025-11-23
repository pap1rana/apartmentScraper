import logging
import sys


def get_logger(name: str) -> logging.Logger:
    """
    Create and configure a logger that logs to stdout.

    - Level: INFO by default (can be changed later)
    - Format: timestamp - logger_name - level - message
    """
    logger = logging.getLogger(name)

    if logger.handlers:
        # Logger already configured
        return logger

    logger.setLevel(logging.INFO)

    handler = logging.StreamHandler(sys.stdout)
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    handler.setFormatter(formatter)

    logger.addHandler(handler)

    return logger
