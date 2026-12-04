import json
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("Pipeline started")

try:
    with open("document_etl.json", "r", encoding="utf-8") as file:
        documents = json.load(file)

except FileNotFoundError:
    logging.critical("Source file not found")
    raise

except json.JSONDecodeError:
    logging.critical("Invalid JSON format")
    raise

valid_documents = []
rejected_documents = []

for document in documents:
    if not isinstance(document, dict):
        logging.warning("Invalid record type: %s", type(document))
        rejected_documents.append(document)
        continue
    try:
        file_name = document["file_name"]
        status = document["status"]

        valid_documents.append(document)

    except KeyError as error:
        logging.warning("Missing field: %s", error)

        rejected_documents.append({
            "document": document,
            "reason": f"Missing required field: {error}"
        })

with open("valid_documents.json", "w", encoding="utf-8") as valid_file:
    json.dump(valid_documents, valid_file, indent=4)

with open("rejected_documents.json", "w", encoding="utf-8") as rejected_file:
    json.dump(rejected_documents, rejected_file, indent=4)

valid_count = len(valid_documents)
rejected_count = len(rejected_documents)

logging.info("Valid Count: %s", valid_count)
logging.info("Rejected Count: %s", rejected_count)
logging.info("Pipeline completed")