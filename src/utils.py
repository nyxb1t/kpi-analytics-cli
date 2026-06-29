import logging
import os


def setup_logger():
    """
    Configures the application logger.
    """

    os.makedirs("../logs", exist_ok=True)

    logging.basicConfig(
        filename="../logs/app.log",
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        datefmt="%d-%m-%Y %H:%M:%S"
    )

    return logging.getLogger()