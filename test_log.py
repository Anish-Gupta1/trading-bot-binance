from bot.logging_config import setup_logger
import logging

setup_logger()

logger = logging.getLogger(__name__)

logger.info("Testing logging")

print("done")