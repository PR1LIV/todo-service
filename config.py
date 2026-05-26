import logging
import seqlog


def setup_logging():

    seqlog.log_to_seq(
        server_url="http://localhost:5341",
        api_key=None,
        level=logging.INFO,
        batch_size=10,
        auto_flush_timeout=1
    )

    logger = logging.getLogger()

    logger.setLevel(logging.INFO)

    return logger