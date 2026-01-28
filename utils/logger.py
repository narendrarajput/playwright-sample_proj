import logging


def setup_logger():
    log = logging.getLogger("automation")
    log.setLevel(logging.DEBUG)

    if not log.handlers:
        ch = logging.StreamHandler()
        ch.setLevel(logging.DEBUG)
        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(name)s - %(message)s"
        )
        ch.setFormatter(formatter)
        log.addHandler(ch)

    return log
