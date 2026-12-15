import logging

logging.basicConfig(
    filename="error_log.txt",
    level=logging.ERROR,
    format="%(asctime)s - %(message)s",
)


def log_error(message):
    logging.error(message)