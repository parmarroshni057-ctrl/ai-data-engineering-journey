documents = [
    {"file_name": "invoice.pdf", "status": "processed"},
    "invalid_record",
    {"file_name": "report.pdf", "status": "pending"},
    123,
    {"file_name": "contract.pdf"}
]

for document in documents:
    if isinstance(document, dict):
        print("Valid dictionary")
    else:
        print("Invalid record type")


file_names = ["invoice.pdf", "   ", 123]

for file_name in file_names:
    if not isinstance(file_name, str):
        print("Invalid filename")
    elif file_name.strip() == "":
        print("Filename cannot be empty")
    else:
        print("Valid filename")
