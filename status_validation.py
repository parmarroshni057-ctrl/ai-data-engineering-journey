allowed_statuses = ["processed", "pending", "failed"]

status = 123

clean_status = status.strip().lower()

print(clean_status)

if status.strip().lower() in allowed_statuses:
    print("Valid status")
else:
    print("Invalid status")


if not isinstance(status, str):
    print("Invalid status type")

elif status.strip().lower() not in allowed_statuses:
    print("Invalid status value")

else:
    print("Valid status")