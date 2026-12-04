import logging

logging.basicConfig(
    level=logging.INFO,
    #format="%(levelname)s: %(message)s"
    format="%(asctime)s - %(levelname)s - %(message)s"
)


logging.info("Pipeline started")
logging.warning("A document is missing a required field")
logging.error("Document processing failed")